"""Offline service protection, reviewed tenant boundaries and positive ad exports."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from routing_rules.checks.ad_projection import check_loss_report
from routing_rules.clients.guarded import protected_deny_lists
from routing_rules.extensions import protection, release, validity
from routing_rules.extensions.inputs import LOCK
from routing_rules.extensions.policy import ORDER
from routing_rules.extensions.reports import service_conflicts
from routing_rules.security.ad_guards import AD_PROFILES, REGIONS, TAG_PREFIX


SPECS={s['id']:s for s in LOCK['blocklists']}


class AdReport(unittest.TestCase):
    def test_exact_child_cannot_be_replayed_as_a_suffix(self):
        name='one.example.org'
        changes={'part':({('domain_suffix','example.org')},{('domain',name)},set())}
        record=dict(shard='part',kind='domain_suffix',value='example.org',includes_children=True,
                    apex_retained=False,preserved_children=[],preserved_exact_children=[name])
        check_loss_report({'removed':[record],'suffix_losses':1},changes)
        for invalid in (dict(record,preserved_exact_children=[]),
                        dict(record,preserved_exact_children=[],preserved_children=[name]),
                        dict(record,preserved_children=[name])):
            with self.assertRaisesRegex(ValueError,'exception report'):
                check_loss_report({'removed':[invalid],'suffix_losses':1},changes)
        changes['part'][1].add(('domain_suffix',name))
        check_loss_report({'removed':[dict(record,preserved_children=[name])],'suffix_losses':1},changes)

    def test_report_follows_actual_predicates_including_unchanged_shards(self):
        changes={'stable':(set(),set(),set()),
                 'guarded':({('domain_suffix','example.org')},
                            {('domain','example.org'),('domain_suffix','ads.example.org')},
                            {'example.org'})}
        record=dict(shard='guarded',kind='domain_suffix',value='example.org',includes_children=True,
                    apex_retained=True,preserved_children=['ads.example.org'])
        check_loss_report({'removed':[record],'suffix_losses':1},changes)
        for row in ([],[record,record],[dict(record,shard='stable')],
                    [dict(record,apex_retained=False)],[dict(record,preserved_children=[])]):
            with self.subTest(row=row),self.assertRaisesRegex(ValueError,'exception report'):
                check_loss_report({'removed':row,'suffix_losses':1},changes)
        with self.assertRaisesRegex(ValueError,'exception report'):
            check_loss_report({'removed':[record],'suffix_losses':0},changes)


class ServiceProtection(unittest.TestCase):
    def setUp(self):
        def service(*zones,probe):
            return {('domain_suffix',v) for v in zones},{'family':'development','probe':probe}
        services={
            'mesh-ddns':service('ddns.net','duckdns.org','other.example.org',probe='unit-test.ddns.net'),
            'dev-github':service('github.io','github.com',probe='github.com'),
            'dev-gitlab':service('gitlab.io',probe='gitlab.io'),
            'other':service('team.gitlab.io',probe='login.account.github.io'),
        }
        with (tempfile.TemporaryDirectory() as tmp,
              patch.object(protection,'tags',return_value=dict.fromkeys(protection.SHARED,())),
              patch.object(protection,'cidrs',return_value=()),
              patch.object(protection,'game_keys',return_value=())):
            (Path(tmp)/'geoip.dat').write_bytes(b'')
            core=SimpleNamespace(dist=Path(tmp),rows=lambda k: {('domain','api.team.github.io')})
            self.guard=protection.Protect(core,services,None)

    def parsed(self,spec,names):
        lines=['||'+h+'^' for h in names]
        return protection.parse_list({**spec,'count':len(lines)},lines,self.guard)

    def test_only_strict_tenant_children_on_reviewed_sources(self):
        tenants={'unit.ddns.net','nested.unit.duckdns.org','project.github.io','project.gitlab.io'}
        roots={'ddns.net','duckdns.org','github.io','gitlab.io'}
        anchors={'unit-test.ddns.net','login.account.github.io','account.github.io',
                 'api.team.github.io','team.github.io'}
        other={'projects.github.com','child.other.example.org','nested.team.gitlab.io'}
        outside={'otherddns.net','github.io.example.org'}
        all_names=tenants|roots|anchors|other|outside
        for key in ('threat-mini','threat-medium'):
            rows,stats=self.parsed(SPECS[key],all_names)
            self.assertEqual(rows,{('domain_suffix',h) for h in tenants|outside})
            self.assertEqual(stats['kept_ddns'],2)
            self.assertEqual(stats['kept_pages'],2)
            self.assertEqual(stats['held_root'],len(roots))
            self.assertEqual(stats['held_anchor'],len(anchors))
            self.assertEqual(stats['held_service'],len(other))
        for spec in (SPECS['global-pro'],SPECS['cn-app-lite'],
                     {**SPECS['threat-mini'],'origin':'other'},
                     {**SPECS['threat-mini'],'file':'adblock/another.txt'}):
            rows,stats=self.parsed(spec,all_names)
            self.assertEqual(rows,{('domain_suffix',h) for h in outside})
            self.assertFalse({'kept_ddns','kept_pages'}.intersection(stats))

    def test_secondary_use_overrides_tenant_permission(self):
        self.guard.add({('domain_suffix','github.io')},service='another')
        rows,stats=self.parsed(SPECS['threat-mini'],['project.github.io','other.example.com'])
        self.assertEqual(rows,{('domain_suffix','other.example.com')})
        self.assertEqual(stats['held_service'],1)

    def test_exact_phishing_keeps_its_source_exceptions(self):
        allowed='safe.duckdns.org'
        accepted=['unit.duckdns.org','unit.github.io']+['sample%d.example.org'%i for i in range(8)]
        names=accepted+['github.io',allowed,'child.'+allowed]
        spec={**SPECS['phishing-active'],'count':len(names),'exceptions':{'count':1}}
        rows,stats=protection.active_phishing(spec,names,[allowed],self.guard)
        self.assertEqual(rows,{('domain',v) for v in accepted})
        self.assertEqual(stats['kept_ddns'],1)
        self.assertEqual(stats['kept_pages'],1)
        self.assertEqual(stats['held_root'],1)
        self.assertEqual(stats['source_exceptions'],2)

    def test_report_separates_held_from_retained_and_uses_pre_union_counts(self):
        groups={}
        for key in ('threat-mini','threat-medium'):
            rows,stats=self.parsed(SPECS[key],['child.github.io','child.github.io','github.io'])
            self.assertEqual(len(rows),1)
            groups[key]={'stats':stats}
        groups['phishing-active']={'stats':{'review_held':1}}
        report=service_conflicts(groups)
        self.assertEqual(report['threat-mini']['kept_pages'],2)
        self.assertEqual(report['threat-mini']['held_root'],1)
        self.assertEqual(sum(report['phishing-active'].values()),0)
        groups['threat-mini']['stats']['protected_domain']+=1
        with self.assertRaisesRegex(ValueError,'Unclassified'):
            service_conflicts(groups)


class PositiveLists(unittest.TestCase):
    def test_consumer_refuses_self_consistent_index_without_guard_plan(self):
        # Build complete selector metadata to exercise the real consumer validator.
        groups={}
        for key in ORDER:
            spec=release.SERVICES.get(key,{'family':'filter','policy':'reject'})
            family=spec['family']
            policy=spec.get('policy','direct' if family=='mainland' else 'proxy')
            ranges=key in ('im-telegram-dc','gateway-threat-ipv4','doh-ip')
            group={'policy':policy,'family':family,'segment':spec.get('segment'),'enabled':False,
                   'part':'ranges' if ranges else 'names','count':1,'srs_bytes':1,
                   'attribution':release.attribution(key)}
            group['choices']=release.directions(key,group)
            tag=key+'-001'
            paths={'sing-box':'sing-box/'+tag+'.json','srs':'sing-box/'+tag+'.srs',
                   'mrs':'mrs/'+tag+('.ipcidr.mrs' if ranges else '.domain.mrs')}
            files={k:{'path':p,'bytes':1,'sha256':sha256(p.encode()).hexdigest()} for k,p in paths.items()}
            group['shards']=[{'id':tag,'part':group['part'],'count':1,'files':files}]
            if key in validity.LIMITS or key=='balanced-combined':
                group['validity']=validity.lifetime(key,'2026-12-21T00:00:00Z')
            groups[key]=group
        guards=[]
        for region in REGIONS:
            tag=TAG_PREFIX+region
            paths={'sing-box':'sing-box/'+tag+'.json','srs':'sing-box/'+tag+'.srs',
                   'mrs':'mrs/'+tag+'.domain.mrs'}
            files={k:{'path':p,'bytes':1,'sha256':sha256(p.encode()).hexdigest()} for k,p in paths.items()}
            guards.append({'id':tag,'part':'names','count':1,'files':files})
        groups['balanced-combined'].update(ad_guards=guards,ad_guard_for=sorted(AD_PROFILES))
        index={'scope':'sidecar','schema':1,'enabled':False,'adg_filter_bytes':0,'source_commit':'1'*40,
               'shard_limit_bytes':release.LIMIT,'core':{'canonical_tag':'rules-202612210000-0123456789ab'},
               'presets':release.PRESETS,'exclusive':[list(v) for v in release.EXCLUSIVE],
               'aliases':release.ALIASES,'platform_before_region':release.REGIONS,'groups':groups}
        index.update(release.identity(index))
        release.validate_index(index)
        for field in ('ad_guards','ad_guard_for'):
            bad=deepcopy(index)
            bad['groups']['balanced-combined'].pop(field)
            bad.update(release.identity(bad))
            with self.subTest(field=field),self.assertRaises(ValueError):
                release.validate_index(bad)

    def test_rolling_ad_paths_do_not_depend_on_overlap(self):
        from routing_rules.clients.feeds import read
        from routing_rules.clients.subscriptions import CLIENTS, catalog
        from routing_rules.extensions.build import compile_part

        def compile_stub(exe,mode,data,path):
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)

        with (tempfile.TemporaryDirectory() as temp, patch('routing_rules.extensions.build.tool'),
              patch('routing_rules.extensions.build.compile_file',compile_stub)):
            urls={}
            for overlap in (False,True):
                root=Path(temp).resolve()/str(overlap)
                portable=root.parent/('portable-'+str(overlap))
                guard=[]
                for region in REGIONS:
                    row=compile_part((root,portable,TAG_PREFIX+region,{('domain',region+'.example.org')},'reject'))
                    row.pop('archive')
                    guard.append(row)
                groups={}
                for key in AD_PROFILES|{'threat-mini'}:
                    rows={('domain_suffix','risk.example.org')}
                    if overlap and key in AD_PROFILES:
                        rows.add(('domain','cn.example.org'))
                    part=compile_part((root,portable,key+'-001',rows,'reject'))
                    groups[key]={'family':'filter','policy':'reject','shards':[part]}
                groups['balanced-combined'].update(ad_guards=guard,ad_guard_for=sorted(AD_PROFILES))
                native={p:p.read_bytes() for p in root.rglob('*') if p.is_file()}
                catalog(root,'test',groups,portable=portable)
                self.assertTrue(all(p.read_bytes()==raw for p,raw in native.items()))
                for client in CLIENTS:
                    for item in read(root/'subscriptions'/(client+'.json'))['groups']:
                        self.assertEqual(item['files'],item['common'])
                        path,=item['files']
                        self.assertEqual(path.startswith('shared/'),item['id'] in AD_PROFILES)
                        self.assertEqual(path,urls.setdefault((client,item['id']),path))
                        if not overlap:
                            self.assertEqual((root/path).read_bytes(),(root/path.removeprefix('shared/')).read_bytes())
                for key in AD_PROFILES:
                    data=read(root/'shared/sing-box'/(key+'-001.json'))
                    self.assertEqual(data['rules'],[{'domain_suffix':['risk.example.org']}])

    def test_export_requires_two_independent_verified_predicates(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp).resolve()
            (root/'sing-box').mkdir()
            groups={k:{'family':'filter','policy':'reject','shards':[]}
                    for k in AD_PROFILES|{'threat-mini'}}
            guards=[]
            for region in REGIONS:
                key=TAG_PREFIX+region
                raw=json.dumps({'version':3,'rules':[{'domain':[region+'.example.org']}]}).encode()
                path='sing-box/'+key+'.json'
                (root/path).write_bytes(raw)
                files={'sing-box':{'path':path,'bytes':len(raw),'sha256':sha256(raw).hexdigest()}}
                for fmt,name in [('srs','sing-box/'+key+'.srs'),('mrs','mrs/'+key+'.domain.mrs')]:
                    files[fmt]={'path':name,'bytes':1,'sha256':sha256(name.encode()).hexdigest()}
                guards.append({'id':key,'part':'names','count':1,'files':files})
            groups['balanced-combined'].update(ad_guards=guards,ad_guard_for=sorted(AD_PROFILES))
            self.assertEqual(protected_deny_lists(root,groups)[0],{})
            broken=deepcopy(groups)
            broken['balanced-combined']['ad_guards'].pop()
            with self.assertRaises(ValueError):
                protected_deny_lists(root,broken)
            (root/path).write_bytes(raw.replace(b'world',b'other'))
            with self.assertRaisesRegex(ValueError,'digest'):
                protected_deny_lists(root,groups)

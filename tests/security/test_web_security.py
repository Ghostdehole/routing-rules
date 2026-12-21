"""Offline controls and evidence regression. No network, no browser or endpoint telemetry."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import io
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import Mock, patch

from routing_rules.clients.feeds import read
import routing_rules.clients.native as native
from routing_rules.security.security_events import review
from routing_rules.security.security_match import compare, local_bytes, verified_data
from routing_rules.security.web_access import parse, records, PRE_AD, services, filter_ads, check_blockers
from routing_rules.security.web_controls import check_catalog, controls, is_control, selector_ids, protected, safe

ROOT = Path(__file__).resolve().parents[2]


class SiteEvidence(unittest.TestCase):
    def test_evidence_scope(self):
        self.assertEqual({h for h,t in records().items() if t=='asset'},PRE_AD)
        self.assertIn('static.wisweb.com',services())
        self.assertNotIn('cdn.bootcdn.net', records())
        for name in ('collector.40017.cn','40017.cn','download.downza.cn'):
            self.assertNotIn(name,records())
        obj=read(ROOT/'policies/cn-web.json')
        for key,val in [('host','*.anything.org'), ('roles',{'script':True}),
                        ('source','https://example.org/path'),('mode','permit')]:
            doc=deepcopy(obj)
            doc['records'][0][key]=val
            with self.assertRaises(ValueError):
                parse(doc)
        obj['records']=[r for r in obj['records'] if r['mode']!='asset']
        with self.assertRaises(ValueError):
            parse(obj)

    def test_ad_scope_only(self):
        keep={('domain','unrelated.example.org'),('domain_suffix','40017.cn')}
        self.assertEqual(filter_ads(keep|{('domain',services()[0])},'ads'),keep)
        with self.assertRaises(ValueError):
            check_blockers('threat-mini',keep,PRE_AD)
        with self.assertRaises(ValueError):
            filter_ads({('domain_suffix',services()[0].split('.',1)[1])},'ads')
        for name in ('threat-mini','phishing-active','bypass-strict'):
            with self.assertRaises(ValueError):
                filter_ads({('domain',services()[0])},name)


class ControlCatalog(unittest.TestCase):
    def setUp(self):
        self.data=read(ROOT/'policies/optional-controls.json')
        self.catalog=Mock()
        self.catalog.entries.side_effect=lambda category:{
            key:[(3,category+'.optional-'+key+'.example.org'),(3,'login.'+category+'.example.org'),
                 (3,'pay.weixin.qq.com'),(3,'static.wisweb.com')] for key in ('ads','telemetry')}

    def test_all_controls_present_once_and_disabled(self):
        rows = [dict(id=k, label=label, domains=terms, ips=[], aliases=aliases, outbound='inherit')
                for k,(_,label,terms,aliases) in zip(selector_ids(),controls(self.catalog))]
        check_catalog(self.catalog,[],rows)
        for trial in ([],rows[:-1],rows[::-1],rows+[rows[0]],[dict(rows[0],outbound='direct')]+rows[1:],
                      [dict(rows[0],domains=[])]+rows[1:]):
            with self.assertRaises(ValueError):
                check_catalog(self.catalog,[],trial)
        with self.assertRaises(ValueError):
            check_catalog(self.catalog,rows[:1],rows)

    def test_pinned_ip_logging_scope(self):
        stat=next(f for f in self.data['families'] if f['key']=='stat')
        spec=next(x for x in stat['groups'] if x['key']=='logger')
        self.assertEqual(spec['sources'],['phishindex'])
        self.assertFalse(set(spec)&{'tags','suffix'})
        self.assertEqual(len(spec['full']),51)
        raw=('\n'.join(spec['full'])+'\n').encode('ascii')
        self.assertEqual(sha256(raw).hexdigest(),'32dc93ccd6e2613686ed28ffadc574cfef3cba4e4cde616c84c9f81f68b65137')
        terms=ROOT/'licenses/PhishIndex-MIT.txt'
        self.assertEqual(sha256(terms.read_bytes()).hexdigest(),'6c896defc9d46fd705074d34a3bf617f78699459c0d3f458dcfed6dcf70aef24')
        self.assertIn(terms.name,(ROOT/'NOTICES.txt').read_text(encoding='utf8'))

    def test_desktop_controls_never_become_whole_platform_blocks(self):
        families={'desk','store','addon'}
        specs=[g for family in self.data['families'] if family['key'] in families for g in family['groups']]
        self.assertEqual(len(specs),34)
        self.assertTrue(all('full' in g and not {'suffix','tags'} & set(g) for g in specs))
        hosts={host for g in specs for host in g['full']}
        self.assertTrue({'dg.fireemulator.com','perplexity-ai.online','api.fourtiz.com',
                         'bizhi.shanhutech.cn','gojunkclean.cn','dc.kantu365.com'} <= hosts)
        self.assertTrue(hosts.isdisjoint({'wps.cn','www.wps.cn','gstarcad.com','360.cn','tilda.ws',
              'windowsupdate.com','hp.com','github.com','perplexity.ai','pages.dev','gotocdn.com',
              'microsoft.com','apps.microsoft.com','servicewechat.com','supabase.com','qq.com'}))
        self.assertTrue({'PfOptDeskReader','PfOptStoreVault','PfOptAddonWallet'} <= set(selector_ids()))

    def test_no_automatic_suffixes(self):
        ids=selector_ids()
        self.assertEqual(len(ids),len(set(ids)))
        self.assertTrue(all(is_control(k) for k in ids))
        self.assertFalse(any(is_control(k) for k in ('PfOpt','PfOptOne','PfGoogle','PfOptA123')))
        self.assertTrue({'PfOptQihooHome','PfOptNavZip','PfOptStatBaidu','PfOptPuaDown',
                         'PfOptDepotZol','PfOptMobileAdjust','PfOptAlertClone'}<=set(ids))
        rows=list(controls(self.catalog))
        self.assertEqual(len(rows),len(ids))
        names=[term for _,_,terms,_ in rows for term in terms]
        self.assertEqual(len(set(names)),len(names))
        self.assertIn('full:www.360.cn',names)
        self.assertIn('full:haozip.2345.com',names)
        self.assertIn('full:download.downza.cn',names)
        self.assertTrue(all(term.startswith('full:') for term in names if '.optional-' in term))
        self.assertFalse(any('login.' in term or term.endswith('.weixin.qq.com') or
                             term=='full:static.wisweb.com' for term in names))

    def test_public_services_are_protected(self):
        bad=['game.qq.com','weixin.qq.com','a.tenpay.com','a.gov.cn','portal.edu.cn',
             'dns.google','update.windowsupdate.com','www.huorong.cn','*.example.org',
             'https://example.org','127.0.0.1','10.0.0.1','site.local','x.invalid']
        reserved=protected()
        self.assertFalse(any(safe(h,reserved) for h in bad))
        for key,val in [('full',['p.weixin.qq.com']),('suffix',['2345.com']),
                        ('suffix',['360.cn']),('sources',['nonexistent']),
                        ('tags',['foo@cn']),('full',['x.org','x.org'])]:
            trial=deepcopy(self.data)
            trial['families'][0]['groups'][0][key]=val
            with self.assertRaises(ValueError):
                list(controls(self.catalog,trial))

    def test_cosmetic_scope(self):
        rules=[s for s in (ROOT/'templates/download-buttons.ubo.txt').read_text(encoding='utf8').splitlines()
               if s and not s.startswith('!')]
        self.assertEqual(len(rules),2)
        portals=next(g for g in self.data['families'] if g['key']=='depot')
        sites={h for g in portals['groups'] for k in ('full','suffix') for h in g.get(k,[])}
        for rule in rules:
            scopes,selector=rule.split('##')
            self.assertTrue(set(scopes.split(','))<=sites)
            self.assertNotIn('script',selector)
        expr=re.search(r':has-text\(/(.*)/\)$',rules[0])[1]
        for sample in ('高速下载','安全高速下载','  极速下载（推荐）','高速下载 (需安装下载器)','下载器下载'):
            self.assertRegex(sample,expr)
        for sample in ('普通下载','官网下载','原版下载','立即下载','高速下载器评测','迅雷下载','介绍高速下载'):
            self.assertNotRegex(sample,expr)
            self.assertNotIn('"'+sample+'"',rules[1])


class LocalEvents(unittest.TestCase):
    def test_published_audit_only_contains_aggregate_data(self):
        info=read(ROOT/'sources/security-audit.json')
        self.assertEqual(info['scope'],'aggregate-only')
        self.assertEqual(info['votes'],0)
        self.assertFalse(info['default_enabled'] or info['website_visits'])
        self.assertEqual({r['source'] for r in info['sources']},
                         {'talos','volexity','mstic','eset','nrd','nocoin'})
        for record in info['sources']:
            self.assertRegex(record['commit'],'^[a-f0-9]{40}$')
            self.assertRegex(record['license_sha256'],'^[a-f0-9]{64}$')
            self.assertIn(record['commit'],record['terms'])
            stats=record['counts']
            self.assertEqual(stats.get('documents',1),len(record['files']))
            self.assertTrue(all(0<=i<=stats['unique'] for i in stats['matches'].values()))
            for item in record['files']:
                self.assertIn(set(item),({'path','git_blob'},{'path','sha256'}))
                self.assertNotRegex(item['path'],r'(^/|\.\.|:|\?|#|\\)')
                key='sha256' if 'sha256' in item else 'git_blob'
                self.assertRegex(item[key],r'^[a-f0-9]{64}$' if key=='sha256' else r'^[a-f0-9]{40}$')

    def test_aliases_and_no_autoblock(self):
        data=review(io.StringIO('厂商,域名,类别\n火绒,Example.ORG.,恶意网址拦截\nHuorong,example.org,unknown\n'
                                'Microsoft,example.org,phishing\nDefender,example.org,钓鱼\n'))
        self.assertFalse(data['auto_block'])
        self.assertEqual(data['hosts'],[{'host':'example.org','reports':4,'issuers':['huorong','microsoft'],
                                        'categories':['phishing','unknown']}])

    def test_refuse_private_or_malformed(self):
        for col in ('https://example.com/?token=SECRET','com','10.10.0.1','a.home','a.internal',
                    'a.local','a.lan','admin@example.org','*.example.org','x.org,more','a.org/path',
                    'ß.org','K.org','abc.org-','a.example'):
            with self.assertRaises(ValueError) as error:
                review(io.StringIO('vendor,host,category\neset,'+col+',tracker\n'))
            self.assertNotIn('SECRET',str(error.exception))
        for row in ['unlisted,example.org,malware','eset,example.org,my secrets']:
            with self.assertRaises(ValueError):
                review(io.StringIO('vendor,host,category\n'+row))
        with self.assertRaises(ValueError):
            review(io.StringIO('vendor,host,category,process\n'))


class OfflineMatcher(unittest.TestCase):
    def test_guard_file_names_digest_and_exact_domains(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            (root/'sing-box').mkdir()
            def save(rules):
                data=json.dumps({'version':3,'rules':rules}).encode()
                (root/path).write_bytes(data)
                return {'path':path,'bytes':len(data),'sha256':sha256(data).hexdigest()}
            valid=[{'domain':['login.example.org']}]
            for zone in ('cn','world'):
                path='sing-box/ad-guard-'+zone+'.json'
                ref=save(valid)
                self.assertEqual(verified_data(root,ref),valid)
                with self.assertRaises(ValueError):
                    verified_data(root,{**ref,'sha256':'0'*64})
                for rules in ([{'domain_suffix':['example.org']}], [{'domain':['*.example.org']}],
                              [{'domain':[]}], [{'domain':['login.example.org']*2}],
                              [{'domain':['a.example.org'],'invert':True}], valid*2):
                    with self.subTest(rules=rules),self.assertRaises(ValueError):
                        verified_data(root,save(rules))
            for name in ('ad-guard-xx.json','ad-guard-cn-001.json','ad-guard-world.json.bak',
                         '../ad-guard-cn.json','unreviewed.json'):
                with self.subTest(name=name),self.assertRaisesRegex(ValueError,'Unexpected filter file'):
                    verified_data(root,{**ref,'path':'sing-box/'+name})

    def test_compare_without_network_or_live_activation(self):
        from routing_rules.extensions.validity import lifetime
        rows='vendor,host,category\n'
        samples=['news.example.org','child.news.example.org','parent.example.org','unlisted.example.org',
                 'child.parent.example.org','other.example.org']
        report=review(io.StringIO(rows+''.join('huorong,'+h+',unknown\n' for h in samples)))
        groupdata={'phishing-active':('domain','news.example.org'),
                   'global-pro':('domain_suffix','example.org'),
                   'fraud':('domain_suffix','parent.example.org')}
        stamp=datetime(2026,12,16,8,tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as tmp, patch('routing_rules.extensions.release.validate_index') as validator, \
                patch('socket.getaddrinfo',side_effect=AssertionError('network access')), \
                patch('socket.socket',side_effect=AssertionError('network access')):
            root=Path(tmp).resolve()
            (root/'sing-box').mkdir()
            groups={'doh-ip':{'family':'filter','part':'ranges'}}
            for k,(typ,host) in groupdata.items():
                data=json.dumps({'version':3,'rules':[{typ:[host]}]}).encode()
                file='sing-box/'+k+'-001.json'
                (root/file).write_bytes(data)
                info={'bytes':len(data),'path':file,'sha256':sha256(data).hexdigest()}
                groups[k]={'family':'filter','part':'names','shards':[{'count':1,'files':{'sing-box':info}}]}
            guards=[]
            for region,host in [('cn',samples[2]),('world',samples[5])]:
                path='sing-box/ad-guard-'+region+'.json'
                raw=json.dumps({'version':3,'rules':[{'domain':[host]}]}).encode()
                (root/path).write_bytes(raw)
                ref={'path':path,'bytes':len(raw),'sha256':sha256(raw).hexdigest()}
                guards.append({'count':1,'files':{'sing-box':ref}})
            groups['balanced-combined']={'family':'filter','part':'names','shards':[],'ad_guards':guards}
            groups['phishing-active']['validity']=lifetime('phishing-active','2026-12-13T00:00:00Z')
            encoded=json.dumps({'tag':'preview','groups':groups}).encode()
            (root/'index.json').write_bytes(encoded)
            digest=sha256(encoded).hexdigest()
            out=compare(report,root,digest,stamp)
            validator.assert_called_once()
            self.assertFalse(out['auto_block'])
            self.assertFalse(out['offline']['represents_router_state'])
            self.assertEqual(out['offline']['skipped_ip_filters'],['doh-ip'])
            hits={r['host']:r for r in out['hosts']}
            self.assertEqual(hits[samples[0]]['stale_filters'],['phishing-active'])
            self.assertEqual(hits[samples[0]]['candidate_filters'],['global-pro'])
            self.assertEqual(hits[samples[1]]['stale_filters'],[])
            self.assertEqual(hits[samples[2]]['candidate_filters'],['fraud'])
            self.assertEqual(hits[samples[3]]['candidate_filters'],['global-pro'])
            self.assertEqual(hits[samples[4]]['candidate_filters'],['fraud','global-pro'])
            self.assertEqual(hits[samples[5]]['candidate_filters'],[])
            with self.assertRaises(ValueError):
                compare(report,root,'0'*64,stamp)
            (root/file).write_bytes(data[:-1]+b'\n')
            with self.assertRaises(ValueError):
                compare(report,root,digest,stamp)
            with self.assertRaises(ValueError):
                local_bytes(Path('//example.org/alerts.csv'),40)


class NativeReceipts(unittest.TestCase):
    def test_fanout_and_corruption(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            def fake(*args):
                Path(args[-2]).write_bytes(b'compiled test data')
            with (patch.object(native,'CACHE',root/'cache'),patch.object(native,'run',side_effect=fake) as run,
                  patch.object(native,'fingerprint',return_value='fake')):
                def compile_one(i):
                    out=root/f'{i}.srs'
                    native.compile_file('test','srs',b'same input',out)
                    return out.read_bytes()
                with ThreadPoolExecutor(5) as pool:
                    self.assertEqual(list(pool.map(compile_one,range(10))),[b'compiled test data']*10)
                self.assertEqual(run.call_count,1)
                next((root/'cache').glob('*/*')).write_bytes(b'corrupt')
                self.assertEqual(compile_one(10),b'compiled test data')
                self.assertEqual(run.call_count,2)


if __name__=='__main__':
    unittest.main()

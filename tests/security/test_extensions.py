"""Offline failures and positive cases for optional releases and isolation."""
from collections import Counter
from copy import deepcopy
import ipaddress
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, Mock

from routing_rules.extensions.cli import pairs, export_selection
from routing_rules.extensions import build, catalog, inputs, policy, release, reports, safety, testing
from routing_rules.extensions.protection import parse_list, PrefixGuard, active_phishing
from routing_rules.clients.feeds import read, compact, write
from routing_rules.delivery.router_package import check_sizes
from routing_rules.checks.route_dns_consistency import directions, check, validate_cases, CHECKS
from routing_rules.policy.routing import render
from routing_rules.policy.slots import insert, rule, indexed, activate, SLOTS
from routing_rules.core.telegram_proof import dc_proof, union_hash

ROOT = Path(__file__).resolve().parents[2]


class ActivePhishingTests(unittest.TestCase):
    def test_shared_host_hold_is_one_exact_record_in_one_input(self):
        guard = Mock()
        guard.overlaps.return_value = False
        spec = dict(id='phishing-active',origin='pd',file='dns/content_active.txt',
                    count=5,exceptions={'count':1})
        host = 'store.steamchina.queniuam.com'
        raw = [host,'specific.'+host,'one.example.org','two.example.org','three.example.org']
        actual, stats = active_phishing(spec,raw,['example.net'],guard)
        self.assertEqual(actual,{('domain',v) for v in raw[1:]})
        self.assertEqual(stats['review_held'],1)
        for change in [dict(file='other.txt'),dict(origin='different'),dict(id='different')]:
            actual, stats = active_phishing({**spec,**change},raw,['example.net'],guard)
            self.assertIn(('domain',host),actual)
            self.assertNotIn('review_held',stats)

    def test_hoster_hold_precedes_suffix_reduction(self):
        guard = Mock()
        guard.overlaps.return_value = False
        spec = dict(id='badware-hoster',origin='hagezi',file='adblock/hoster.txt',
                    format='abp',count=5)
        names = ['126.com','specific.126.com','one.example.org','two.example.org','three.example.org']
        raw = ['||'+h+'^' for h in names]
        actual, stats = parse_list(spec,raw,guard)
        self.assertEqual(actual,{('domain_suffix',v) for v in names[1:]})
        self.assertEqual(stats['review_held'],1)
        for change in [dict(file='other.txt'),dict(origin='different'),dict(id='threat-mini')]:
            actual, stats = parse_list({**spec,**change},raw,guard)
            self.assertIn(('domain_suffix','126.com'),actual)
            self.assertNotIn('review_held',stats)

    def test_exceptions_and_exact_only(self):
        good = ['host%d.example.org'%i for i in range(9)]
        guard = Mock()
        guard.overlaps.side_effect = lambda h: h=='service.example.org'
        spec = dict(id='phishing-active',count=12,exceptions={'count':2})
        raw = good + ['service.example.org','account.example.net','updates.microsoft']
        actual, stats = active_phishing(spec,raw,['.microsoft','example.net'],guard)
        self.assertEqual(actual,{('domain',v) for v in good})
        self.assertEqual(stats['source_exceptions'],2)
        self.assertEqual(stats['protected_domain'],1)
        for invalid in ['https://host.example.org/c','*.example.org','127.0.0.1','foo.local']:
            with self.assertRaises(ValueError):
                active_phishing(spec,raw+[invalid],['.microsoft','example.net'],guard)
        for invalid in [[],['*.example.org'],['example.net',None],{}]:
            with self.assertRaises(ValueError):
                active_phishing(spec,raw,invalid,guard)
        self.assertEqual(build.attribution('phishing-active')['inputs'],
                         ['pd/dns/content_active.txt','pd/allow/allowlist.json'])


def sample():
    p={'options':{'block_foreign_quic':False},'order':[],'final':'default','dns_final':'remote'}
    for i,(k,out) in enumerate([('PfWechat','direct'),('PfAdsSafe','reject'),
                               ('PfGoogleConnectivity','default'),('PfGoogle','hy2'),('PfDomesticRegion','direct')],1):
        p['order'].append(dict(rule(k,'names',k+'.srs',out,p),priority=i))
    return p


class GitDataTests(unittest.TestCase):
    def test_hagezi_regular_blobs_ignore_executable_bit_only(self):
        tree = dict(tree=[dict(type=t,mode=m,sha='b'*40,path='adblock/'+p)
                          for t,m,p in [('blob','100755','fake.txt'),('blob','100644','pro.txt'),
                                       ('blob','120000','link'),('commit','160000','submodule'),
                                       ('tree','040000','dir'),('tree','100755','badtype')]])
        self.assertEqual(set(inputs.data_blobs(tree,'fixture')),{'adblock/fake.txt','adblock/pro.txt'})
        with self.assertRaises(ValueError):
            inputs.data_blobs(dict(tree,truncated=True),'fixture')
        with self.assertRaises(ValueError):
            inputs.data_blobs(dict(tree=tree['tree']*2),'fixture')


class DnsTests(unittest.TestCase):
    def setUp(self):
        self.p=sample()
        self.config=render(self.p)

    def test_pair_including_hy2(self):
        self.assertEqual(directions(self.config,self.p),
            [('PfWechat','adg'),('PfAdsSafe','reject'),('PfGoogleConnectivity','remote'),
             ('PfGoogle','remote'),('PfDomesticRegion','adg')])

    def test_proxy_host_accidentally_sent_to_adg(self):
        target=next(r for r in self.config['dns']['rules'] if r.get('server')=='remote')
        target['server']='adg'
        with self.assertRaisesRegex(ValueError,'route_dns_consistency'):
            directions(self.config,self.p)

    def test_dns_only_reordering(self):
        dns=self.config['dns']['rules']
        dns[0],dns[-4]=dns[-4],dns[0]
        with self.assertRaises(ValueError):
            directions(self.config,self.p)

    def test_detour_loss(self):
        self.config['dns']['servers'][1]['detour']='direct'
        with self.assertRaises(ValueError):
            directions(self.config,self.p)

    def test_implicit_direct_retry(self):
        self.config['dns']['rules'][-3]['server']='adg'
        with self.assertRaises(ValueError):
            directions(self.config,self.p)

    def test_consistent_but_wrong_google_direction(self):
        next(r for r in self.p['order'] if r['id']=='PfGoogleConnectivity').update({'outbound':'direct','dns':'adg'})
        m=Mock()
        m.evaluate.return_value=('PfGoogleConnectivity','direct')
        m.dataset.side_effect=lambda key, part: Mock(matches=Mock(return_value=key=='PfGoogleConnectivity'))
        # The mock represents only this service. Fixture order is not policy order.
        checks=sorted(CHECKS,key=lambda c:'connectivitycheck.gstatic.com' not in c['hosts'])
        with self.assertRaisesRegex(ValueError,'connectivitycheck.*PfGoogleConnectivity=direct PfGoogleConnectivity=adg'):
            check(self.p,render(self.p),m,checks)

    def test_default_leak(self):
        self.config['dns']['final']='adg'
        with self.assertRaises(ValueError):
            directions(self.config,self.p)

    def test_conditional_route_does_not_cover_dns_population(self):
        self.config['route']['rules'][3]['invert']=True
        with self.assertRaisesRegex(ValueError,'conditional route'):
            directions(self.config,self.p)

    def test_alternate_before_domestic_failure(self):
        rows=self.config['dns']['rules']
        rows[:]=rows[-3:]+rows[:-3]
        with self.assertRaisesRegex(ValueError,'shadows'):
            directions(self.config,self.p)

    def test_wrong_nxdomain_predicate(self):
        row=next(r for r in self.config['dns']['rules'] if r.get('response_rcode')=='NXDOMAIN')
        row['rule_set']=['PfWechat-names']
        with self.assertRaisesRegex(ValueError,'answer diverges'):
            directions(self.config,self.p)

    def test_required_sentinels_cannot_be_deleted_or_reclassified(self):
        validate_cases(CHECKS)
        altered=deepcopy(CHECKS)
        next(c for c in altered if 'chatgpt.com' in c['hosts'])['direction']='direct'
        for data in (altered,[],CHECKS+CHECKS):
            with self.assertRaisesRegex(ValueError,'sentinel'):
                validate_cases(data)

    def test_unrecognized_unbounded_dns_rule(self):
        self.config['dns']['rules'].insert(0,{'action':'route','server':'adg'})
        with self.assertRaises(ValueError):
            directions(self.config,self.p)


class RegistryTests(unittest.TestCase):
    def test_license_files_and_inventory(self):
        records=inputs.check_files()
        self.assertEqual(len(inputs.LOCK['blocklists']),28)
        self.assertIn(('pd','allow/allowlist.json'), records)
        self.assertTrue(all(len(item['sha256'])==64 for item in records.values()))
        for name in ('Misaka-CC-BY-SA-4.0','Loyalsoldier-CC-BY-SA-4.0','AWAvenue-GPL-3.0'):
            self.assertGreater((ROOT/('licenses/'+name+'.txt')).stat().st_size,10000)
        self.assertEqual(set(inputs.SOURCES),{'dlc','awa','hagezi','pd'})

    def test_license_drift(self):
        with self.assertRaisesRegex(ValueError,'terms'):
            inputs.terms('awa','AWAvenue-Ads-Rule.txt',b'! License: noncommercial\n||test.test^')
        with self.assertRaises(ValueError):
            inputs.terms('hagezi','README.md',b'Modified grant')
        with self.assertRaises(ValueError):
            inputs.terms('dlc','data/example',b'# Copyright. No redistribution.\nexample.com')

    def test_boundaries(self):
        for ok in (75,100,160):
            catalog.stable('ok',ok,100)
        for bad in (0,74,161):
            with self.assertRaises(ValueError):
                catalog.stable('invalid',bad,100)

    def test_protect_parent_and_child_not_sibling(self):
        roots={'stun.weixin.qq.com'}
        stems={'stun.weixin.qq.com','weixin.qq.com','qq.com','com'}
        entries={('domain_suffix',s) for s in ['one.stun.weixin.qq.com','qq.com','x.qq.com']}
        self.assertEqual(safety.raw_collisions(entries,roots,stems,[]),{'one.stun.weixin.qq.com','qq.com'})

    def test_no_raw_address_overlap(self):
        rows={('ipv4','1.1.1.0/24'),('ipv6','2606:4700:4700::/48')}
        ips=[ipaddress.ip_address(v) for v in ('1.1.1.1','2606:4700:4700::1111')]
        self.assertEqual(len(safety.raw_collisions(rows,set(),set(),ips)),2)

    def test_ip_exclusions_and_collapse(self):
        guard=Mock()
        guard.ip=PrefixGuard([ipaddress.ip_network(s) for s in ('1.1.1.0/24','8.8.8.8/32')])
        raw=['1.1.1.1','8.8.8.8','192.168.42.55','2001:db8::1','100.64.0.1','8.8.4.8','8.8.4.9']
        rows,counts=parse_list({'format':'ip','id':'fixture','count':len(raw)},raw,guard)
        self.assertEqual(rows,{('ipv4','8.8.4.8/31')})
        self.assertEqual(counts['protected_ip'],2)
        self.assertEqual(counts['not_public_v4'],3)

    def test_doh_ip_empty_header_is_not_an_address(self):
        spec = dict(next(x for x in inputs.LOCK['blocklists'] if x['id']=='doh-ip'), count=1)
        guard = Mock()
        guard.ip = PrefixGuard([])
        body = ['||8.8.4.4^']
        plain, _ = parse_list(spec, body, guard)
        rows, counts = parse_list(spec, ['||^', *body], guard)
        self.assertEqual(rows, plain)
        self.assertEqual(rows, {('ipv4', '8.8.4.4/32')})
        self.assertEqual(counts['source_rows'], 1)
        self.assertEqual(counts['empty_doh_ip_header'], 1)
        for bad in (['||^'], ['||^','||^',*body], [*body,'||^'], ['@@||^',*body],
                    ['||0.0.0.0/0^',*body], ['||*^',*body], ['||example.org^',*body]):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                parse_list(spec, bad, guard)
        for override in ({'id':'other'}, {'file':'other'}, {'origin':'other'}, {'format':'abp'}):
            with self.subTest(override=override), self.assertRaises(ValueError):
                parse_list({**spec, **override}, ['||^', *body], guard)
        with self.assertRaises(ValueError):
            parse_list(dict(spec, count=2), ['||^', *body], guard)

    def test_allowlist_and_wildcard(self):
        guard=Mock()
        guard.overlaps.return_value=False
        case={'origin':'awa','id':'test','format':'abp','count':2}
        with self.assertRaises(ValueError):
            parse_list(case,['||bad.test^','@@||keep.bad.test^'],guard)
        rows,counts=parse_list(case,['||bad.test^','*-ad.unknown.test*'],guard)
        self.assertEqual(counts['unsupported_wildcards'],1)
        self.assertEqual(rows,{('domain_suffix','bad.test')})

    def test_same_origin_is_not_independent(self):
        self.assertEqual({s['origin'] for s in inputs.LOCK['blocklists'] if s['id'] in
                          ('global-pro','threat-mini','doh-names','native-apple')},{'hagezi'})
        self.assertEqual(len(read(ROOT/'sources/extension-review.json')['edges']),21)

    def test_per_pack_license_scope(self):
        combo=build.attribution('balanced-combined')
        self.assertEqual(len(combo['inputs']),3)
        self.assertEqual(set(combo['terms']),{'awa','hagezi'})
        self.assertEqual(combo['extra_independent_votes'],0)
        self.assertEqual(build.attribution('im-telegram-dc')['core_groups'],['PfTelegram'])
        self.assertEqual(build.attribution('games-xbox-download-cn')['terms']['dlc']['license'],'MIT')
        reviewed=set('/'.join(row) for row in inputs.check_files())
        for key in policy.ORDER:
            ref=build.attribution(key)
            self.assertTrue(set(ref['inputs'])<=reviewed)
            self.assertTrue((ROOT/ref['notice']).is_file())

    def test_starter_presets_and_academic_access(self):
        types={k:('direct' if s['family']=='mainland' else s.get('policy','proxy'))
               for k,s in catalog.SERVICES.items()}
        for key,want in [('starter-cn','direct'),('starter-global','proxy')]:
            values=catalog.PRESETS[key]
            self.assertEqual(len(values),len(set(values)))
            self.assertEqual({types[v] for v in values},{want})
        for k,s in catalog.SERVICES.items():
            choices=build.directions(k,dict(s,policy=types[k]))
            if s['family']=='academic':
                self.assertEqual(choices,['default','hy2','direct'])
            if s['family'] in ('ai','cloud','messaging','development','media','region'):
                self.assertNotIn('direct',choices)

    def test_no_unreviewed_expansion(self):
        ignored=Counter()
        data=[['include:unknown'],['stats.example','@ads'],['test.cn'],['full:auth.test'],
              ['regexp:foo'],['game.test','@cn'],['steam.test'],['telemetry.test','@telemetry']]
        self.assertEqual(set(catalog.parse_community(data,'proxy',ignored)),
                         {('domain','auth.test'),('domain_suffix','steam.test')})
        self.assertEqual(sum(ignored.values()),6)

    def test_no_broadening_of_apex(self):
        v={('domain','a.test'),('domain','d.a.test'),('domain_suffix','example.test'),
           ('domain','x.example.test')}
        self.assertEqual(catalog.minimized(v),v-{('domain','x.example.test')})

    def test_telegram_interval_widening(self):
        a=ipaddress.ip_network
        self.assertEqual(union_hash([a('91.108.8.0/22'),a('91.108.12.0/22')]),
                         union_hash([a('91.108.8.0/21')]))
        with self.assertRaises(ValueError):
            dc_proof(b'0.0.0.0/0\n::/0\n',[])

    def test_all_game_families(self):
        packs=catalog.SERVICES
        for key in ('psn','psn-download','xbox','xbox-download-cn','nintendo-eshop','epic','ea',
                    'battlenet','battlenet-cn','riot','ubisoft','mihoyo-cn','hoyoverse',
                    'ace-cn','wegame-cn','netease-cn','taptap-cn','wanmei-cn','steam-china',
                    'steam-login','steam-community','steam-store','steam-download','steam-download-cn'):
            self.assertIn('games-'+key,packs)
        self.assertNotIn('games-psn-download-cn',packs)
        self.assertEqual(packs['games-xbox-download-cn']['exact'],['assets1.xboxlive.cn','assets2.xboxlive.cn'])
        for key in ('im-telegram','im-telegram-dc','im-signal','im-whatsapp','im-discord-voice','im-line'):
            self.assertEqual(packs[key]['policy'],'proxy')
        self.assertTrue(all(not s.get('core_ip') or s['id']=='im-telegram-dc' for s in packs.values()))


class SlotsAndBudgetTests(unittest.TestCase):
    def test_core_limits(self):
        mb=1<<20
        check_sizes(12*mb,mb,4,[4*mb]*4)
        for args in [(12*mb+1,1,1,[1]),(7,1,1,[4*mb+1]),(20,mb+1,1,[2]),(1,1,1,[4*mb]*5)]:
            with self.assertRaises(ValueError):
                check_sizes(*args)

    def test_deterministic_chunks(self):
        entries={('domain',str(n)+'.test') for n in range(build.SHARD_ROWS+1)}
        shards=list(build.chunks(entries))
        self.assertEqual(list(map(len,shards)),[build.SHARD_ROWS,1])
        self.assertEqual(sum(shards,[]),sorted(entries))

    def test_disabled_and_conflicting(self):
        groups={k:{'choices':['reject']} for k in ('global-pro','global-pro-plus','balanced-combined','threat-mini')}
        self.assertEqual(policy.choices_for(groups),{})
        self.assertEqual(policy.choices_for(groups,presets=['balanced']),{'balanced-combined':'reject'})
        for pair in [('global-pro','global-pro-plus'),('balanced-combined','threat-mini')]:
            with self.assertRaises(ValueError):
                policy.choices_for(groups,dict.fromkeys(pair,'reject'))
        with self.assertRaises(ValueError):
            policy.choices_for(groups,{'global-pro':'direct'})

    def test_selectors_cannot_be_duplicated(self):
        with self.assertRaises(ValueError):
            pairs(['games-steam-download=default','games-steam-download=direct'])

    def test_same_service_different_egress(self):
        # PfSignal is selectable only in full catalogs. Keep the router slots unchanged.
        self.assertEqual(set(policy.ALIASES)|set(policy.REGIONS),
                         {s['id'] for s in SLOTS if s['id'].startswith('Pf')} | {'PfSignal'})
        for key,alias in policy.ALIASES.items():
            with self.assertRaisesRegex(ValueError,'Conflicting choices'):
                policy.slot_overrides({}, {}, {alias:'default'}, {key:'hy2'})

    def test_single_platform_before_corresponding_region(self):
        p={'optional_slots':[{'id':'PfViu','before':'PfOverseasRegion'}]}
        groups={'media-hk':{'shards':[{'id':'media-hk-001'}]}}
        mixed=policy.slot_overrides(p,groups,{'media-hk':'default'},{'PfViu':'hy2'})
        self.assertEqual(mixed['optional_slots'][0]['before'],'media-hk-001')
        self.assertEqual(p['optional_slots'][0]['before'],'PfOverseasRegion')

    def test_removed_pack_or_sudden_drop_rejected(self):
        previous={'groups':{'a':{'count':100}}}
        with self.assertRaises(ValueError):
            reports.previous({},previous)
        with self.assertRaises(ValueError):
            reports.previous({'a':{'count':55}},previous)

    def test_slot_fail_closed(self):
        self.assertEqual(len(SLOTS),27)
        self.assertIn('PfAppleUpdate',{s['id'] for s in SLOTS})
        p=sample()
        with self.assertRaises(ValueError):
            insert(p,[(('nonexistent','names'),p['order'][0])])
        with self.assertRaises(ValueError):
            activate({**p,'optional_slots':[]},{'PfWechat':'reject'})

    def test_active_directory_untouched(self):
        with tempfile.TemporaryDirectory() as td:
            dest=Path(td)
            marker=dest/'working'
            marker.write_bytes(b'good')
            with self.assertRaises(ValueError):
                export_selection(None,None,dest,None,None,None,False,True)
            self.assertEqual(marker.read_bytes(),b'good')

    def test_reject_modified_prior(self):
        data={'core':{'canonical_tag':'rules-202612120001-123456789abc'},'choice':False}
        data.update(release.identity(data))
        self.assertTrue(release.matches_prior(data))
        data['choice']=True
        self.assertFalse(release.matches_prior(data))

    def test_index_covers_every_choice(self):
        d={'core':{'canonical_tag':'rules-202612120001-123456789abc'},'groups':{'x':{'enabled':False}}}
        a=release.identity(d)
        d['groups']['x']['enabled']=True
        self.assertNotEqual(release.identity(d),a)


if __name__=='__main__':
    unittest.main()

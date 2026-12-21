"""Offline regression tests. Production binary artifacts are built by official tools."""
from copy import deepcopy
from pathlib import Path
import unittest
from tempfile import TemporaryDirectory

from routing_rules.delivery.bundle import budget
from routing_rules.clients.feeds import write
from routing_rules.clients.native import check_mrs, split_matchers
from routing_rules.policy.protected_services import PRECEDENCE, wechat, terms
from routing_rules.delivery.reports import guard_groups, upstream_guard, MIN_SIZE
from routing_rules.delivery.router_package import ARCHIVE, build_archive, validate_archive
from routing_rules.policy.routing import policy, render, FINAL, EARLY_IP, FRONT, PLATFORM_FRONT, LOCAL_SERVICE, REGIONS, NETWORK
from routing_rules.policy.scenarios import merge, qualify_ads, SCENES


def fixture():
    ids=set((*FINAL,*EARLY_IP,*FRONT,*PLATFORM_FRONT,*LOCAL_SERVICE,*REGIONS,'PfSteam',
             'PfAdsSafe','PfDomesticRegion','academic-ieee','academic-global','academic-license',
             'rtc-world-reject','ads-cn-extra','PfGoogle','PfGooglePlay','PfYoutube',
             'rtc-world','firefox-canary','dns-public-world','dns-public-cn','cn-ip','ex-one','ex-two'))
    direct_ids={'PfWechat','rtc-cn','local-net','PfLocalDirect','education-direct',
                'PfEducationBistu','PfEducationChaoxing','PfDomesticRegion','ex-one','ex-two'}
    groups=[]
    for key in sorted(ids):
        outbound='direct' if key in direct_ids else 'default'
        if key=='PfAdsSafe':
            outbound='reject'
        g={'id':key,'outbound':outbound,'has_names':True,'files':{'srs':key+'.srs'}}
        if key.startswith('Pf'):
            g['position']='before_proxyfront'
        else:
            g['has_ranges']=True
        groups.append(g)
    scenes={'ex-one':{'action':'direct'},'ex-two':{'action':'direct'}}
    return groups,scenes,{'stun-turn-ports':'stun.srs','dot-doq':'dns.srs','udp-443':'quic.srs'}


class RoutingPolicy(unittest.TestCase):
    def test_platforms_never_preempt_filtering_or_their_own_children(self):
        from routing_rules.checks.route_dns_consistency import check_ad_order
        for extra in (False, True):
            rows=policy(*fixture(),options={'extra_ads':extra})['order']
            check_ad_order(rows)
            names=[r['id'] for r in rows if r['part']=='names']
            anchor=names.index('PfAdsSafe')
            self.assertLess(names.index('education-direct'),anchor)
            for key in ('PfGoogleConnectivity','PfMicrosoftCopilot','PfAppleIntelligence',
                        'PfSteamDownloadCn','PfSteamDownloadWorld','PfSteamStore','PfSteamCommunity'):
                with self.subTest(key=key,extra=extra):
                    self.assertGreater(names.index(key),anchor)
                    if key.startswith('PfSteam'):
                        self.assertLess(names.index(key),names.index('PfSteam'))
                    svc=next(r for r in rows if r['id']==key and r['part']=='names')
                    # Isolate each boundary. Moving the worldwide rule alone in
                    # the complete program also inverts the two download rules.
                    for deny in (r for r in rows if r['id'] in ('PfAdsSafe','ads-cn-extra')
                                 and r['part']=='names'):
                        with self.assertRaisesRegex(ValueError,'Unsafe advertising precedence'):
                            check_ad_order([svc,deny])
            self.assertLess(names.index('PfSteamDownloadCn'),names.index('PfSteamDownloadWorld'))

    def test_no_early_campus_or_registry_match(self):
        from routing_rules.checks.route_dns_consistency import check_ad_order
        groups,scenes,ts=fixture()
        for key in ('PfEducationBistu','PfWechat'):
            next(g for g in groups if g['id']==key)['has_ranges']=True
        groups.insert(0, dict(id='PfGoogleRegistryTld',position='before_proxyfront',
                             outbound='inherit',has_names=True,files={'srs':'tld.srs'}))
        p=policy(groups,scenes,ts,overrides={'PfGoogleRegistryTld':'default'})
        rows=p['order']
        check_ad_order(rows)
        def pos(k,part='names'):
            return next(i for i,r in enumerate(rows) if (r['id'],r['part'])==(k,part))
        self.assertLess(pos('PfWechat'),pos('education-direct','ranges'))
        self.assertLess(pos('stun-turn-ports','transport'),pos('PfLocalDirect'))
        self.assertLess(pos('PfGoogle'),pos('PfGoogleRegistryTld'))
        self.assertLess(pos('PfGoogleRegistryTld'),pos('PfDomainsCn'))
        i,j=pos('PfWechat'),pos('PfEducationBistu','ranges')
        rows[i],rows[j]=rows[j],rows[i]
        with self.assertRaisesRegex(ValueError,'Campus address'):
            check_ad_order(rows)

    def test_do_not_depend_on_object_order(self):
        groups,scenes,ts=fixture()
        self.assertEqual(policy(groups,scenes,ts),policy(groups,dict(reversed(list(scenes.items()))),ts))

    def test_reject_unknown_and_unsafe_overrides(self):
        for args in ({'overrides':{'PfWechat':'default'}},{'options':{'extra_ads':'false'}},
                     {'options':{'unknown':False}},{'overrides':{'missing':'direct'}}):
            with self.subTest(args=args),self.assertRaises(ValueError):
                policy(*fixture(),**args)

    def test_fallback_and_bootstrap(self):
        projected=render(policy(*fixture()))
        self.assertEqual('remote',projected['dns']['final'])
        self.assertEqual('proxy',projected['route']['final'])
        self.assertEqual('remote',projected['route']['default_domain_resolver'])
        for entry in projected['dns']['servers']:
            if entry['tag']=='adg':
                self.assertEqual(('127.0.0.1',3053),(entry['server'],entry['server_port']))
            else:
                self.assertEqual('proxy',entry['detour'])
        self.assertFalse(any(not r.get('rule_set') and r.get('server')=='adg' for r in projected['dns']['rules']))
        self.assertFalse(any(x.endswith('-ranges') for r in projected['dns']['rules'] for x in r.get('rule_set',[])))

    def test_quic_guards_only_foreign_decisions(self):
        profile=policy(*fixture(),{'block_foreign_quic':True})
        rows=profile['order']
        self.assertTrue(any(r.get('reject_udp443') for r in rows))
        self.assertFalse(any(r.get('reject_udp443') for r in rows if r['outbound']=='direct'))
        for r in render(profile)['route']['rules']:
            if r.get('port')==443:
                self.assertEqual(r['network'],'udp')
                self.assertTrue(r['rule_set'])
        self.assertEqual(profile['router']['ipv6'],'preserve')

    def test_ports_separate_and_adg_untouched(self):
        base=policy(*fixture())
        ids=[r['id'] for r in base['order']]
        self.assertTrue(ids.index('rtc-cn')<ids.index('stun-turn-ports')<ids.index('cn-ip'))
        self.assertNotIn('ads-cn-extra',ids)
        self.assertEqual('untouched',base['router']['adg_filters'])
        self.assertNotIn(443, NETWORK['ports']['stun_turn'])
        strict=policy(*fixture(),{'reject_foreign_stun':True})
        self.assertEqual('reject',next(x['outbound'] for x in strict['order'] if x['id']=='rtc-world-reject'))

    def test_wechat_evidence(self):
        entries=wechat()
        self.assertIn(('domain_suffix','servicewechat.com'),entries)
        self.assertIn(('domain','dns.weixin.qq.com'),entries)
        self.assertNotIn(('ipv4','101.32.104.4/32'),entries)
        for v in ('10.1.2.3','1.1.1.0/24'):
            with self.assertRaises(ValueError):
                terms({'ip':[v]})

    def test_precise_deny_intersection(self):
        geo={('domain_suffix','app.cn'),('domain','ads.vendor.cn'),('domain_suffix','pay.test.cn')}
        self.assertEqual(
            {('domain_suffix','ads.app.cn'),('domain','ads.vendor.cn')},
            qualify_ads({'ads.app.cn','vendor.cn','test.cn','lonely.cn'},geo,
                         {'api.pay.test.cn'},{'cn'},set()))
        self.assertEqual(set(),qualify_ads({'ads.app.cn'},geo,{'app.cn'},{'cn'},set()))
        self.assertEqual(set(),qualify_ads({'ads.app.cn'},geo,set(),{'cn'},{('domain_suffix','app.cn')}))

    def test_unique_labels(self):
        ids=[row['id'] for row in SCENES['groups']]
        self.assertEqual(len(ids),len(set(ids)))
        self.assertTrue({'game-mihoyo-cn','mirrors-cn','gov-city-cn','non-mainland'}<=set(ids))

    def test_address_merge_preserves_boundary(self):
        self.assertEqual(merge({('ipv4','10.1.0.0/25'),('ipv4','10.1.0.128/25'),
                                ('ipv6','2001:db8::/128')}),{('ipv4','10.1.0.0/24'),('ipv6','2001:db8::/128')})

    def test_nonportable_predicate_cannot_be_flattened(self):
        with self.assertRaises(ValueError):
            split_matchers({'rules':[{'domain':['a.com'],'port':[443]}]})
        rows=split_matchers({'rules':[{'domain':['a.example']},{'domain_suffix':['b.example']},
                                     {'domain_keyword':['must-stay-a-keyword']}]})
        self.assertEqual({'a.example','+.b.example'},rows['domain'])
        self.assertEqual({'DOMAIN-KEYWORD,must-stay-a-keyword'},rows['residual'])

    def test_roundtrip_checks(self):
        check_mrs('ipcidr',['10.1.0.0/25','10.1.0.128/25'],['10.1.0.0/24'])
        check_mrs('domain',['+.example.com','a.example.com'],['+.example.com'])
        with self.assertRaises(ValueError):
            check_mrs('domain',['example.com'],['+.example.com'])
        with self.assertRaises(ValueError):
            check_mrs('ipcidr',['10.1.0.0/25'],['10.1.0.0/24'])


class NoPublish(unittest.TestCase):
    def test_upstream_drop(self):
        from routing_rules.core.supplement import REGIONAL_REFERENCE
        metrics={k:{'rows':n,'addresses':str(a)} for k,(n,a) in REGIONAL_REFERENCE.items()}
        baseline={'sources':{k:{'size':2*v} for k,v in MIN_SIZE.items()},
                  'cn_supplement':{'ip_inputs':metrics},
                  'geoip_tags':['cn','us'],'geosite_tags':['cn']}
        upstream_guard(baseline,baseline)
        candidate=deepcopy(baseline)
        candidate['sources']['ads-cn.txt']['size']=MIN_SIZE['ads-cn.txt']
        with self.assertRaisesRegex(ValueError,'ads-cn'):
            upstream_guard(candidate,baseline)
        with self.assertRaisesRegex(ValueError,'Forbidden'):
            upstream_guard({**baseline,'geoip_tags':['CN','CN-WITHOUT-BGP','US']},baseline)

    def test_size_guard(self):
        current={str(i):300 for i in range(1150)}
        guard_groups(current,current)
        with self.assertRaises(ValueError):
            guard_groups({**current,'12':2},current)
        with self.assertRaises(ValueError):
            guard_groups(current,{'removed':3})
        with self.assertRaises(ValueError):
            guard_groups({},{})

    def test_release_limits(self):
        with TemporaryDirectory() as tmp:
            write(Path(tmp)/'entry','x')
            with self.assertRaises(ValueError):
                budget(Path(tmp),reserve=PRECEDENCE['limits']['max_release_files'])

    def test_router_archive_corruption_and_wrong_version(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            base=root/'clients'
            for path in ('policy.json','dns.json','sing-box.json','options.json',
                         'strict.json','strict-policy.json','NOTICES.txt'):
                write(base/path,'test data\n')
            archive=build_archive(base,root,'release-a')
            manifest={'router':archive,'canonical_tag':'release-a'}
            self.assertEqual(1,archive['objects'])
            self.assertEqual(7,len(validate_archive(root/ARCHIVE,manifest)))
            with self.assertRaisesRegex(ValueError,'Mixed release'):
                validate_archive(root/ARCHIVE,{**manifest,'canonical_tag':'release-b'})
            (root/ARCHIVE).write_bytes((root/ARCHIVE).read_bytes()[:-12])
            with self.assertRaisesRegex(ValueError,'damaged'):
                validate_archive(root/ARCHIVE,manifest)

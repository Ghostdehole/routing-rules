import re
import unittest
from routing_rules.clients.guarded import subtract
from routing_rules.core.sources import ROOT
from routing_rules.security.guard_evidence import inventory,exact_host,reviewed_assets,load
from routing_rules.security.guard_evidence import endpoint_region,SERVICE_SCOPES,collectors
from routing_rules.security.ad_review import delta,predicates
from routing_rules.security.ad_guards import regions,AD_PROFILES


class Review(unittest.TestCase):
    def test_telemetry_self_links_cannot_bypass_optional_filters(self):
        def as_service(host):
            return endpoint_region({'group':'self-link','hosts':[host],'url':'https://'+host+'/'})
        for name in ('collect.my.moomoo.com','collect.sg.moomoo.com','eventgw.twilio.com'):
            for host in (name,'child.'+name):
                with self.subTest(host=host), self.assertRaisesRegex(ValueError,'Invalid service evidence'):
                    as_service(host)
        for host in ('login.my.moomoo.com','recollect.sg.moomoo.com','sdkgw.us1.twilio.com'):
            self.assertEqual(as_service(host),'world')

    def test_review_uses_dns_case_without_widening_an_exact_block(self):
        match=predicates({('domain','Pay.Example'),('domain_suffix','AD.Example')})
        self.assertEqual(match('PAY.EXAMPLE'),('domain','pay.example'))
        self.assertIsNone(match('x.PAY.EXAMPLE'))
        self.assertEqual(match('x.AD.example'),('domain_suffix','ad.example'))
        self.assertIsNone(match('notad.EXAMPLE'))

    def test_scoped_service_evidence_cannot_expand(self):
        sources=load('policies/essential-endpoints.json')['evidence']
        rows={x['group']:x for x in sources if x['group'] in SERVICE_SCOPES}
        self.assertEqual(rows.keys(),SERVICE_SCOPES.keys())
        for group,row in rows.items():
            with self.subTest(group=group):
                region=endpoint_region(row)
                self.assertTrue(set(row['hosts'])<=regions()[region])
                for bad in ({'hosts':['different.example.org']},
                            {'hosts':row['hosts']+['other.example.org']},
                            {'url':row['url'].split('?')[0]+'/unreviewed'},
                            {'url':row['url']+'?unreviewed=1'},
                            {'url':'https://example.org/guide'}):
                    with self.assertRaises(ValueError):
                        endpoint_region({**row,**bad})
        self.assertIn('tpns.tencent.com',regions()['cn'])
        self.assertIn('tpns.sgp.tencent.com',regions()['world'])
        self.assertNotIn('oss-cn-hangzhou.aliyuncs.com',inventory())
        self.assertNotIn('other.tpns.tencent.com',inventory())

    def test_zoho_analytics_requires_the_reviewed_workspace_document(self):
        group = 'zoho-analytics-workspaces'
        url = 'https://www.zoho.com/analytics/help/zohoanalytics-ip-address.html'
        hosts = {'analytics.zoho.com', 'analytics.zoho.eu', 'analytics.zoho.in'}
        self.assertEqual(SERVICE_SCOPES[group], ('world', url, frozenset(hosts)))
        row, = (r for r in load('policies/essential-endpoints.json')['evidence'] if r['group'] == group)
        self.assertEqual((row['url'], set(row['hosts'])), (url, hosts))
        self.assertEqual(endpoint_region(row), 'world')
        for change in ({'group': 'zoho-copy'}, {'hosts': sorted(hosts)[:-1]},
                       {'hosts': sorted(hosts) + ['analytics.zoho.eu']},
                       {'url': url + '?extra=1'}, {'url': url + '#copy'},
                       {'url': url.replace('www.zoho.com/', 'www.zoho.com.example.org/')},
                       {'url': url.replace('zohoanalytics-ip-address.html', 'index.html')}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                endpoint_region({**row, **change})
        for host in sorted(hosts):
            parent = host.partition('.')[2]
            collector = 'pagesense-hb-collect.' + parent
            with self.subTest(host=host):
                self.assertFalse(exact_host(host))
                self.assertEqual(inventory()[host]['evidence'], ['policies/essential-endpoints.json#' + group])
                for link in ('https://' + host + '/', 'https://docs.github.com/', url):
                    with self.assertRaises(ValueError):
                        endpoint_region({'group': 'self-link', 'url': link, 'hosts': [host]})
                # A broad synthetic ad hit must still reject the parent, sibling and child.
                # The same helper checks route, DNS, Mini, Medium, phishing and positive lists.
                self.check_guard(host, group, collector)
                for other in (parent, 'sub.' + host, 'not' + host, collector,
                              'analytics.zoho.jp', host + '.example.org', 'analytics.' + host):
                    self.assertNotIn(other, inventory())
                    with self.assertRaises(ValueError):
                        endpoint_region({**row, 'hosts': sorted((hosts - {host}) | {other})})
        for name in ('analytics.other.com', 'analytics.zoho.net', 'nested.analytics.zoho.eu',
                     'analytics.zoho.com.example.org', 'analytics.tiktok.com'):
            self.assertFalse(exact_host(name), name)

    def test_zoho_document_does_not_override_collector_or_exclusion_lists(self):
        from unittest.mock import patch
        from routing_rules.security import guard_evidence as evidence

        row, = (r for r in load('policies/essential-endpoints.json')['evidence']
                if r['group'] == 'zoho-analytics-workspaces')
        host = 'analytics.zoho.eu'
        for blocked in ('collectors', 'reserved_telemetry'):
            with self.subTest(blocked=blocked), patch.object(evidence, blocked, return_value={host}):
                with self.assertRaises(ValueError):
                    endpoint_region(row)
        with patch.object(evidence, 'NEVER_GUARD', evidence.NEVER_GUARD | {host}):
            with self.assertRaises(ValueError):
                endpoint_region(row)

    def test_aliyun_httpdns_management_preserves_resolver_and_filter_choices(self):
        from routing_rules.mainland.policy import DomainSet
        from routing_rules.policy.replay import Matcher
        from routing_rules.security.ad_guards import eligible, pack_guards

        host = 'httpdns-api.aliyuncs.com'
        group = 'aliyun-httpdns-management'
        url = 'https://help.aliyun.com/zh/document_detail/435292.html'
        row, = (r for r in load('policies/essential-endpoints.json')['evidence'] if r['group'] == group)
        self.assertEqual((endpoint_region(row), row['url'], row['hosts']), ('cn', url, [host]))
        self.check_guard(host, group, 'httpdns-sc.aliyuncs.com')
        others = ('aliyuncs.com', 'sub.' + host, 'httpdns-sc.aliyuncs.com',
                  'doh.ptqy.gitv.tv', 'httpdns.cctv.com', 'httpdns.danuoyi.tbcache.com', 'httpdns.zybang.com')
        for other in others:
            self.assertNotIn(other, inventory())
            with self.assertRaises(ValueError):
                endpoint_region({**row, 'hosts': [other]})
        # Use both installed shards, including spillover. Excluding an ad must
        # preserve either selected exit and DNS, never force DIRECT.
        matcher = Matcher(None, [])
        guard_files = {}
        for region, hosts in eligible(set(), pack_guards(regions())).items():
            key = 'ad-guard-' + region
            matcher.cache[key, 'names'] = DomainSet(('domain', h) for h in hosts)
            guard_files[key] = key + '.srs'
        owner = 'httpdns-cn'
        matcher.cache[owner, 'names'] = DomainSet([('domain_suffix', host)])
        for profile in ('global-pro', 'balanced-combined'):
            key = profile + '-001'
            matcher.cache[key, 'names'] = DomainSet(('domain_suffix', h) for h in (host, *others[2:]))
            ad = dict(id=key, part='names', outbound='reject', dns='reject', exclude_ad_hosts=guard_files)
            for outbound, route, resolver in (('direct', 'direct', 'adg'), ('default', 'proxy', 'remote')):
                service = dict(id=owner, part='names', outbound=outbound, dns=resolver)
                program = {'order': [ad, service]}
                for dns, expected in ((False, route), (True, resolver)):
                    self.assertEqual(matcher.evaluate(program, host, dns=dns), (owner, expected))
                    for other in others[1:]:
                        self.assertEqual(matcher.evaluate(program, other, dns=dns), (key, 'reject'), other)
                    for control in ('doh-names', 'bypass-strict'):
                        self.assertNotIn(control, AD_PROFILES)
                        matcher.cache[control, 'names'] = DomainSet([('domain', host)])
                        deny = dict(id=control, part='names', outbound='reject', dns='reject')
                        self.assertEqual(matcher.evaluate({'order': [deny, ad, service]}, host, dns=dns),
                                         (control, 'reject'))

    def test_service_hosts_are_exact_and_keep_security_decisions(self):
        for host, group, sibling in (
            ('us14.admin.mailchimp.com', 'mailchimp-us14-admin', 'us15.admin.mailchimp.com'),
            ('assets.adobe.com', 'adobe-cloud-assets', 'tracker.adobe.com'),
            ('secure.na2.adobesign.com', 'adobe-sign-na2', 'tracker.na2.adobesign.com'),
            ('dc-genai-access-provisioning-api.adobe.io', 'acrobat-ai-access', 'acds-events.adobe.io'),
            ('app.marketo.com', 'marketo-salesforce', 'tracker.marketo.com'),
            ('sdkgw.us1.twilio.com', 'twilio-video-signaling', 'log.us1.twilio.com'),
            ('amplitude.zendesk.com', 'amplitude-help', 'other.zendesk.com'),
            ('gethelp.amplitude.com', 'amplitude-help', 'api2.amplitude.com'),
            ('www.planning-analytics.cloud.ibm.com', 'ibm-planning-workspace', 'other.planning-analytics.cloud.ibm.com'),
            ('fr-api.xmpush.global.xiaomi.com', 'mi-push-global', 'register.xmpush.global.xiaomi.com'),
            ('idmb-api.xmpush.global.xiaomi.com', 'mi-push-global', 'register.xmpush.global.xiaomi.com'),
            ('ru-api.xmpush.global.xiaomi.com', 'mi-push-global', 'register.xmpush.global.xiaomi.com'),
            ('open.snssdk.com', 'toutiao-auth', 'log.snssdk.com'),
            ('shouji.sogou.com', 'sogou-input', 'ads.sogou.com'),
            ('honorsearch-drcn.hiboard.hihonorcloud.com', 'honor-content', 'other.hiboard.hihonorcloud.com'),
            ('live-api.immomo.com', 'momo-live-guide', 'log.immomo.com'),
        ):
            with self.subTest(host=host):
                self.check_guard(host, group, sibling)

    def check_guard(self, host, evidence_group, sibling):
        from routing_rules.mainland.policy import DomainSet
        from routing_rules.policy.replay import Matcher
        from routing_rules.security.ad_guards import eligible, suffix_match

        parent=host.partition('.')[2]
        child='test.'+host
        region=inventory()[host]['region']
        self.assertIn(host,regions()[region])
        self.assertFalse(suffix_match(host))
        self.assertIn('policies/essential-endpoints.json#'+evidence_group,inventory()[host]['evidence'])
        # A synthetic parent-wide ad hit exercises both sides of the exact exception.
        matcher=Matcher(None,[])
        guard='ad-guard-'+region
        matcher.cache[guard,'names']=DomainSet(('domain',h) for h in regions()[region])
        ads='balanced-combined-001'
        matcher.cache[ads,'names']=DomainSet([('domain_suffix',parent)])
        ad=dict(id=ads,part='names',outbound='reject',dns='reject',exclude_ad_hosts={guard:'guard.srs'})
        for dns,action in ((False,'proxy'),(True,'remote')):
            self.assertEqual(matcher.evaluate({'order':[ad]},host,dns=dns),('Final',action))
            # The Amplitude product homepage has its own separate approval.
            if parent == 'amplitude.com':
                self.assertEqual(matcher.evaluate({'order':[ad]},parent,dns=dns),('Final',action))
            else:
                self.assertEqual(matcher.evaluate({'order':[ad]},parent,dns=dns),(ads,'reject'))
            for other in (child,sibling,'not'+host):
                self.assertEqual(matcher.evaluate({'order':[ad]},other,dns=dns),(ads,'reject'),other)
            for group in ('phishing-active','threat-mini','threat-medium'):
                self.assertNotIn(group,AD_PROFILES)
                key=group+'-001'
                kind='domain' if group=='phishing-active' else 'domain_suffix'
                matcher.cache[key,'names']=DomainSet([(kind,host)])
                deny=dict(id=key,part='names',outbound='reject',dns='reject')
                self.assertEqual(matcher.evaluate({'order':[deny,ad]},host,dns=dns),(key,'reject'))
        for threat in (('domain',host),('domain_suffix',host),('domain_suffix',parent)):
            self.assertNotIn(host,eligible({threat},regions())[region])
        # Positive-only clients must restore a TIF child absorbed by the PRO suffix.
        raw={('domain_suffix',host),('domain',sibling)}
        safe,removed=subtract(raw,set(inventory()),{('domain_suffix',child)})
        self.assertEqual(removed,{('domain_suffix',host)})
        self.assertEqual(safe,{('domain_suffix',child),('domain',sibling)})

    def test_service_exceptions_retain_narrow_collection_branches(self):
        parents={'amplitude.com','tpns.tencent.com','tpns.sgp.tencent.com'}
        raw={('domain_suffix',h) for h in parents}
        guards=set(inventory())
        safe,removed=subtract(raw,guards,{('domain_suffix','bad.tpns.tencent.com')})
        self.assertEqual(removed,raw)
        hit=predicates(safe)
        for name in parents|{'docs.amplitude.com','app.amplitude.com'}:
            self.assertFalse(hit(name))
        for name in ('log.tpns.tencent.com','stat.tpns.sgp.tencent.com','guid.tpns.sgp.tencent.com',
                     'api.amplitude.com','api-sr.eu.amplitude.com','api-secure.amplitude.com',
                     'sr-client-cfg.amplitude.com','bad.tpns.tencent.com'):
            self.assertTrue(hit(name),name)
            self.assertTrue(hit('sub.'+name))
        for name in collectors():
            self.assertFalse(exact_host(name))
            self.assertFalse(exact_host('nested.'+name))
            self.assertNotIn(name,guards)
        self.assertTrue(all(predicates(raw)(name) for _,name in safe))
        self.assertEqual(subtract(set(),guards),(set(),set()))
        with self.assertRaises(ValueError):
            subtract(raw,guards,{('domain_suffix','tpns.tencent.com')})

    def test_approved_sources_can_be_traced(self):
        document=(ROOT/'docs/allowlist-sources.md').read_text(encoding='utf8')
        links=re.findall(r'^\| \[[^\]\n]+\]\((https://[^)\n]+)\) \|',document,re.M)
        self.assertEqual(len(links),len(set(links)))
        self.assertIn(f'首列列出 {len(links)} 个不同网址',document)
        for filename,section,field in (('asset-evidence','pages','source'),
                                       ('essential-endpoints','evidence','url'),
                                       ('search-services','services','source'),
                                       ('ad-suffixes','domain_suffix','source')):
            inputs=load('policies/'+filename+'.json')[section]
            self.assertFalse({row[field] for row in inputs}-set(links))

    def test_evidence_is_positive_and_exact(self):
        hosts=inventory()
        self.assertGreaterEqual(len(hosts),800)
        self.assertEqual(set(hosts),set().union(*regions().values()))
        self.assertTrue(all(x['evidence'] for x in hosts.values()))
        self.assertTrue({'iproyal.com','docs.sentry.io','pay.weixin.qq.com','www.lib.pku.edu.cn',
                         'files.oaiusercontent.com','humb.apple.com','app.amplitude.com'}<=hosts.keys())
        for h in ('ad.google.com','cm.bilibili.com','ads.service.com','log-upload.mihoyo.com',
                  'domain.test','telemetry.office.com','ingest.us.sentry.io','unit-test.ddns.net'):
            self.assertNotIn(h,hosts)

    def test_unlisted_children_not_widened_or_mapped_to_direct(self):
        hosts={'docs.sentry.io','login.sample.com','ok.example.com'}
        src={('domain_suffix','sentry.io'),('domain_suffix','sample.com'),
             ('domain','ok.example.com'),('domain','ads.sample.com'),('domain','badexample.com')}
        chosen,edits=subtract(src,hosts)
        self.assertEqual(len(edits),3)
        hit=predicates(chosen)
        for h in hosts:
            self.assertFalse(hit(h))
        for h in ('a.ingest.sentry.io','a.ingest.us.sentry.io','ads.sample.com','badexample.com'):
            self.assertTrue(hit(h))
        for k,v in chosen:
            self.assertTrue(predicates(src)(v))
        self.assertEqual(subtract({('domain','keep.com')},hosts),({('domain','keep.com')},set()))
        with self.assertRaises(ValueError):
            subtract({('domain_regex','login')},hosts)

    def test_asset_roles_and_excluded_trackers(self):
        for region,hosts in {'cn':['piccache.cnki.net','wx.gtimg.com','gw.alipayobjects.com',
                                    'imimage.meeting.tencent.com','recordimg.meeting.tencent.com'],
                             'world':['static.figma.com','store.fastly.steamstatic.com','aadcdn.msauth.net',
                                      'production.cloudfront.docker.com','cdn.registry.gitlab-static.net',
                                      'pkg-containers.githubusercontent.com']}.items():
            self.assertTrue(set(hosts)<=regions()[region])
        for h in ('rum.meeting.tencent.com','report.meeting.tencent.com','storage.googleapis.com',
                  's3.amazonaws.com','notify.bugsnag.com'):
            self.assertNotIn(h,inventory())
        for host in ('hm.baidu.com','www.googletagmanager.com','cm.bilibili.com',
                     'telemetry.office.com','*.steamstatic.com','static.cloudflareinsights.com'):
            doc={'scope':'reviewed-exact-assets-only','schema':1,'observed_on':'2026-12-17',
                 'pages':[{'region':'cn','source':'https://www.bilibili.com/','assets':{host:['script']}}]}
            with self.subTest(host=host),self.assertRaises(ValueError):
                list(reviewed_assets(doc))

    def test_public_endpoints_do_not_admit_collectors(self):
        self.assertTrue({'images.pinduoduo.com','file.elecfans.com','open.work.weixin.qq.com',
                         'account.tencent.com','img10.360buyimg.com'}<=regions()['cn'])
        self.assertTrue({'docs.bugsnag.com','app.bugsnag.com','www.bugsnag.com','is1-ssl.mzstatic.com',
                         's.mzstatic.com','accounts.firefox.com','sfu.voip.signal.org',
                         'content.dropboxapi.com','api.offload.docker.com'}<=regions()['world'])
        for h in ('metrics.mzstatic.com','static-ssl.mediav.com','kunyu.csdn.net',
                  'datarouter.ol.epicgames.com','notify.bugsnag.com','sessions.bugsnag.com',
                  'build.bugsnag.com','rum.meeting.tencent.com'):
            self.assertFalse(exact_host(h),h)
            self.assertNotIn(h,inventory())
        for name,row in inventory().items():
            for entry in row['evidence']:
                if entry.startswith('universities/campus-references.json#'):
                    self.assertTrue(name.endswith('.edu.cn'))
                    self.assertIn(entry.rsplit('/',1)[1],('official','library','teaching','learning'))

    def test_positive_only_reinstates_telemetry_and_absorbed_threats(self):
        # The merged input has already collapsed the malicious child.
        raw={('domain_suffix','bugsnag.com'),('domain_suffix','elsewhere.org')}
        threat={('domain_suffix','compromised.bugsnag.com'),('domain_suffix','other.net')}
        services={'bugsnag.com','docs.bugsnag.com','www.bugsnag.com','app.bugsnag.com','api.bugsnag.com'}
        self.assertTrue(services<=regions()['world'])
        safe,removed=subtract(raw,services,threat)
        self.assertEqual(removed,{('domain_suffix','bugsnag.com')})
        hit=predicates(safe)
        for prefix in ('notify','sessions','build','otlp','project.otlp','compromised','child.compromised'):
            self.assertTrue(hit(prefix+'.bugsnag.com'))
        for h in services|{'other.net'}:
            self.assertFalse(hit(h))
        with self.assertRaises(ValueError):
            subtract(raw,{'app.bugsnag.com'},{('domain_suffix','bugsnag.com')})

    def test_guard_projection_requires_descendants_of_ingestion_branches(self):
        from routing_rules.checks.ad_projection import verify_collector_coverage
        raw={('domain_suffix','bugsnag.com')}
        safe,_=subtract(raw,{'bugsnag.com'})
        verify_collector_coverage(raw,safe)
        verify_collector_coverage({('domain','bugsnag.com')},set())
        safe.remove(('domain_suffix','otlp.bugsnag.com'))
        for incomplete in (safe,safe|{('domain','otlp.bugsnag.com')}):
            with self.assertRaisesRegex(ValueError,'otlp'):
                verify_collector_coverage(raw,incomplete)

    def test_console_guards_keep_collection_and_unapproved_ancestors_blocked(self):
        from routing_rules.checks.ad_projection import verify_apex_coverage,verify_collector_coverage
        raw={('domain_suffix',k) for k in ('honeybadger.io','crownpeak.com','statcounter.com','amplitude.com')}
        hosts=set(inventory())
        safe,removed=subtract(raw,hosts)
        self.assertEqual(removed,raw)
        verify_apex_coverage(raw,safe,hosts)
        verify_collector_coverage(raw,safe)
        hit=predicates(safe)
        for h in ('honeybadger.io','www.honeybadger.io','app.honeybadger.io','eu-app.honeybadger.io',
                  'status.honeybadger.io','docs.honeybadger.io','developer.crownpeak.com','support.crownpeak.com',
                  'www.crownpeak.com','gs.statcounter.com','amplitude.com'):
            self.assertIn(h,hosts)
            self.assertFalse(hit(h),h)
        for h in ('api.honeybadger.io','eu-api.honeybadger.io','js.honeybadger.io','echidna.honeybadger.io',
                  'wco.crownpeak.com','profile-api.amplitude.com','c.statcounter.com','secure.statcounter.com'):
            self.assertFalse(exact_host(h))
            self.assertTrue(hit(h))
            self.assertTrue(hit('child.'+h))
        for h in ('crownpeak.com','statcounter.com'):
            self.assertEqual(hit(h),('domain',h))
            with self.assertRaisesRegex(ValueError,'parent decision'):
                verify_apex_coverage(raw,safe-{('domain',h)},hosts)
        self.assertFalse(hit('notcrownpeak.com'))
        self.assertEqual(subtract(safe,hosts),(safe,set()))
        self.assertEqual(subtract(set(),hosts),(set(),set()))
        self.assertTrue(all(predicates(raw)(name) for _,name in safe))

    def test_crownpeak_script_recovered_only_from_a_removed_parent_suffix(self):
        from routing_rules.checks.ad_projection import verify_collector_coverage
        from routing_rules.clients.guarded import loss_rows
        hosts=set(inventory())
        raw={('domain_suffix','crownpeak.com')}
        script=('domain_suffix','snippet.omm.crownpeak.com')
        wco=('domain_suffix','wco.crownpeak.com')
        apex=('domain','crownpeak.com')
        safe,removed=subtract(raw,hosts)
        self.assertEqual(safe,{apex,wco,script})
        row,=loss_rows('part',raw,safe,removed)
        self.assertEqual(row['preserved_children'],[script[1],wco[1]])
        self.assertTrue(predicates(safe)('child.'+script[1]))
        self.assertIsNone(predicates(safe)('other.omm.crownpeak.com'))
        with self.assertRaisesRegex(ValueError,'snippet'):
            verify_collector_coverage(raw,safe-{script})
        for source in (set(),{apex},{wco},{('domain',script[1])}):
            self.assertEqual(subtract(source,hosts),(source,set()))
        self.assertEqual(subtract(raw,set()),(raw,set()))

    def test_multiple_protected_descendants_keep_only_exact_unapproved_parents(self):
        from routing_rules.checks.ad_projection import verify_apex_coverage
        raw={('domain_suffix','vendor.org'),('domain_suffix','images.vendor.org'),
             ('domain','cdn.images.vendor.org'),('domain','private.vendor.org')}
        hosts={'cdn.images.vendor.org','docs.vendor.org'}
        safe,_=subtract(raw,hosts)
        self.assertEqual(safe,{('domain','vendor.org'),('domain','images.vendor.org'),('domain','private.vendor.org')})
        verify_apex_coverage(raw,safe,hosts)
        extra,_=subtract(raw,hosts|{'vendor.org'})
        self.assertEqual(extra,safe-{('domain','vendor.org')})
        with self.assertRaisesRegex(ValueError,'parent decision'):
            verify_apex_coverage(raw,safe,hosts|{'vendor.org'})

    def test_review_threshold_and_delta(self):
        old={'ad_review':{'hosts':100,'corrected':{'global-pro':['before.com']}}}
        def current(count):
            return {'hosts':count,'corrected':{'global-pro':['after.com']}}
        with self.assertRaises(ValueError):
            delta(current(89),old)
        self.assertEqual(delta(current(90),old)['global-pro'],{'added':['after.com'],'gone':['before.com']})
        self.assertEqual(delta(current(100),None),{'global-pro':None})
        self.assertNotIn('phishing-active',AD_PROFILES)

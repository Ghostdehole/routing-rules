import unittest
from routing_rules.clients.guarded import subtract
from routing_rules.security.guard_evidence import inventory,exact_host,reviewed_assets
from routing_rules.security.ad_review import delta,predicates
from routing_rules.security.ad_guards import regions,AD_PROFILES


class Review(unittest.TestCase):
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

    def test_review_threshold_and_delta(self):
        old={'ad_review':{'hosts':100,'corrected':{'global-pro':['before.com']}}}
        def current(count):
            return {'hosts':count,'corrected':{'global-pro':['after.com']}}
        with self.assertRaises(ValueError):
            delta(current(89),old)
        self.assertEqual(delta(current(90),old)['global-pro'],{'added':['after.com'],'gone':['before.com']})
        self.assertEqual(delta(current(100),None),{'global-pro':None})
        self.assertNotIn('phishing-active',AD_PROFILES)

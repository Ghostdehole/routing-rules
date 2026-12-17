import re
import unittest
from routing_rules.clients.guarded import subtract
from routing_rules.core.sources import ROOT
from routing_rules.security.guard_evidence import inventory,exact_host,reviewed_assets,load
from routing_rules.security.ad_review import delta,predicates
from routing_rules.security.ad_guards import regions,AD_PROFILES


class Review(unittest.TestCase):
    def test_approved_sources_can_be_traced(self):
        links=re.findall(r'^\| \[.*?\]\((https://[^)]+)\) \|',
                         (ROOT/'docs/allowlist-sources.md').read_text(encoding='utf8'),re.M)
        self.assertEqual(len(links),len(set(links)))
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
        safe,removed=subtract(raw,{'docs.bugsnag.com','www.bugsnag.com','app.bugsnag.com'},threat)
        self.assertEqual(removed,{('domain_suffix','bugsnag.com')})
        hit=predicates(safe)
        for prefix in ('notify','sessions','build','compromised','child.compromised'):
            self.assertTrue(hit(prefix+'.bugsnag.com'))
        for h in ('docs.bugsnag.com','app.bugsnag.com','www.bugsnag.com','other.net'):
            self.assertFalse(hit(h))
        with self.assertRaises(ValueError):
            subtract(raw,{'app.bugsnag.com'},{('domain_suffix','bugsnag.com')})

    def test_review_threshold_and_delta(self):
        old={'ad_review':{'hosts':100,'corrected':{'global-pro':['before.com']}}}
        def current(count):
            return {'hosts':count,'corrected':{'global-pro':['after.com']}}
        with self.assertRaises(ValueError):
            delta(current(89),old)
        self.assertEqual(delta(current(90),old)['global-pro'],{'added':['after.com'],'gone':['before.com']})
        self.assertEqual(delta(current(100),None),{'global-pro':None})
        self.assertNotIn('phishing-active',AD_PROFILES)

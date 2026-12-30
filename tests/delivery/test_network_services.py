"""Changed service groups must be reviewable without network or real accounts."""
from unittest import TestCase

from routing_rules.checks import network_services as net, public_services as public
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy.protected_services import NETWORK_HOSTS, LIGHT_INK, overseas_terms
from routing_rules.extensions.protection import APP_THREAT_HOSTS


class ServiceInventory(TestCase):
    def setUp(self):
        self.rows = public.load_cases()
        self.cases = {r["host"]: r for r in self.rows}

    def test_evidence_and_whole_generations(self):
        self.assertTrue(net.check_inventory(self.rows))
        keys = NETWORK_HOSTS | LIGHT_INK | {net.MOONLIGHT_STUN, "shadowlaunch.com"}
        old = [r for r in self.rows if r["host"] not in keys]
        self.assertFalse(net.check_inventory(old, allow_previous=True))
        with self.assertRaises(ValueError):
            net.check_inventory(old)
        for h in keys:
            with self.subTest(host=h), self.assertRaises(ValueError):
                net.check_inventory([r for r in self.rows if r["host"] != h], allow_previous=True)
        with self.assertRaises(ValueError):
            net.check_inventory([dict(r, evidence="https://example.org/") if r["host"] == "api.box.com"
                                 else r for r in self.rows])

    def test_shared_services_are_not_silently_retired(self):
        # These witnesses are independent of the production policy. Removing
        # a service test requires a review even if the global count grows.
        shared = frozenset("""
            app.box.com upload.app.box.com lightink.zhendong.ltd api.lightink.zhendong.ltd
            stun.moonlight-stream.org init.gc.apple.com cl2.apple.com cl3.apple.com cl4.apple.com
            gs-loc-cn.apple.com gs-loc.apple.com gspe19-cn-ssl.ls.apple.com static.gc.apple.com
            icloud-content.com icloud-content.com.cn register.apple.com mesu.apple.com
            updates-http.cdn-apple.com ocsp.apple.com guzzoni.apple.com gdmf.apple.com
            time-macos.apple.com ntp.aliyun.com 0.cn.pool.ntp.org pool.ntp.org www.googleapis.com
            oauth2.googleapis.com www.dropbox.com notify.dropboxapi.com api.dropboxapi.com
            content.dropboxapi.com 1drv.ms dav.jianguoyun.com d.pcs.baidu.com openapi.baidu.com
            book.douban.com api.douban.com epdg.epc.att.net www.ysjf.com public.ysjf.com
            openapi.aliyundrive.com www.alipan.com gspe1-ssl.ls.apple.com shadowlaunch.com
        """.split())
        self.assertFalse(shared & NETWORK_HOSTS)
        self.assertEqual(shared - self.cases.keys(), set())
        self.assertTrue(all(self.cases[h]["expect"] != "observe" for h in shared))

    def test_preview_range_and_security_boundaries(self):
        hosts = {"account.box.com", "api.box.com", "cdn01.boxcdn.net", "public.boxcloud.com",
                 "dl.boxcloud.com", "upload.box.com", "ios.conntest.moonlight-stream.org"}
        hosts.update(f"dl{i}.boxcloud.com" for i in range(2, 21))
        self.assertEqual(hosts, NETWORK_HOSTS)
        self.assertTrue(hosts | LIGHT_INK <= APP_THREAT_HOSTS)
        # Positive additions cannot be parent domains or cover adjacent download shards.
        names = DomainSet(overseas_terms())
        for h in ("box.com", "app.box.com", "upload.app.box.com", "dl1.boxcloud.com",
                  "dl21.boxcloud.com", "dl02.boxcloud.com", "cdn02.boxcdn.net", "api.box.com.invalid",
                  "tenant.app.box.com", "stun.moonlight-stream.org", "child.ios.conntest.moonlight-stream.org"):
            self.assertFalse(names.matches(h, net.suffixes(h)), h)
        for h, layer in (("app.box.com", "short-links"), ("upload.app.box.com", "short-links"),
                         ("shadowlaunch.com", "bypass-strict")):
            case = self.cases[h]
            self.assertEqual(case["strict_filter"], layer)
            public.accept(case, "heavy-strict", layer + "-001", "reject")
            for profile, reason in (("preset", layer), ("balanced-strict", layer), ("desktop", layer),
                                    ("heavy-strict", "phishing-active"), ("heavy-strict", "threat-mini")):
                with self.subTest(host=h, profile=profile, group=reason), self.assertRaises(ValueError):
                    public.accept(case, profile, reason + "-001", "reject")
            with self.assertRaises(ValueError):
                public.validate(dict(case, strict_filter="unreviewed"))

    def test_strict_stun_is_not_an_ad_exception(self):
        case = self.cases[net.MOONLIGHT_STUN]
        public.accept(case, "desktop", "rtc-world", "proxy")
        public.accept(case, "strict", "rtc-world-reject", "reject")
        for profile, key, choice in (("desktop", "Final", "proxy"), ("strict", "rtc-world", "proxy"),
                                     ("heavy-strict", "threat-medium-001", "reject"),
                                     ("baseline", "rtc-world-reject", "reject")):
            with self.assertRaises(ValueError):
                public.accept(case, profile, key, choice)


class Fixture:
    def dataset(self, name, part):
        return DomainSet(("domain", h) for h in (LIGHT_INK if name == "PfDomesticRegion" else {net.MOONLIGHT_STUN}))

    def evaluate(self, program, *, dns=False, host="", port=443, ip="", udp=False):
        if ip.startswith(("1.1.", "2606:4700:4700:")):
            key, action = "dns-public-world", "reject"
        elif host in LIGHT_INK:
            key, action = "PfDomesticRegion", "direct"
        elif host in net.GAME:
            key, action = "apple-cn", "direct"
        elif host in net.EPDG or host in net.CN_TIME:
            key, action = "domestic", "direct"
        elif host == net.MOONLIGHT_STUN:
            key, action = "rtc-world", "proxy"
        elif host == "stun.weixin.qq.com":
            key, action = "PfWechat", "direct"
        else:
            key, action = "PfApple", "proxy"
        if (host, port, udp, dns) == program:
            return "wrong", "reject"
        return key, public.DNS[action] if dns else action


class TransportProbes(TestCase):
    def test_independent_dns_and_udp_probes(self):
        net.check_transports(Fixture(), (), "preset")
        for host, port in [(h, 123) for h in net.APPLE_TIME + net.CN_TIME] + [
                (h, p) for h in net.EPDG + net.FOREIGN_EPDG for p in (500, 4500)] + [
                (net.MOONLIGHT_STUN, 3478), ("stun.weixin.qq.com", 3478)]:
            for fault in ((host, port, True, False), (host, 443, False, True)):
                with self.subTest(fault=fault), self.assertRaisesRegex(ValueError, "UDP|DNS"):
                    net.check_transports(Fixture(), fault, "preset")

import unittest
import re
from routing_rules.clients.subscriptions import resolve,shared_terms,surge_alternatives


class SharedRules(unittest.TestCase):
    def test_fallbacks_never_change_router_inventory(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from routing_rules.delivery.router_package import logical_files
        with TemporaryDirectory() as folder:
            root=Path(folder)
            for prefix in ('sing-box','network','split','shared/sing-box','shared/split'):
                (root/prefix).mkdir(parents=True)
                (root/prefix/'example.srs').touch()
            (root/'security/terminal').mkdir(parents=True)
            for name in ('miit-fraud-android','hp-media-windows'):
                (root/'security/terminal'/(name+'.srs')).touch()
            self.assertEqual({n for n in logical_files(root) if n.endswith('.srs')},
                             {'sing-box/example.srs','network/example.srs','split/example.srs'})
            (root/'security/terminal/unexpected.srs').touch()
            self.assertIn('security/terminal/unexpected.srs',logical_files(root))

    def test_large_expansion_is_exact_including_leading_zeroes(self):
        rows,missing,count=shared_terms({('domain_regex',r'(^|\.)host[0-9]{3,4}\.example$')})
        self.assertEqual(count,11000)
        self.assertFalse(missing)
        self.assertEqual(rows,{('domain_suffix','host'+str(n).zfill(d)+'.example')
                                for d in (3,4) for n in range(10**d)})

    def test_infinite_never_widened_or_guessed(self):
        pattern=r'^server[0-9]+\.example$'
        chosen,missing,_=shared_terms({('domain_regex',pattern),('domain','real.example')})
        self.assertEqual(chosen,{('domain','real.example')})
        self.assertEqual(missing[0]['value'],pattern)
        self.assertEqual(surge_alternatives(missing),([],missing))
        with self.assertRaises(ValueError):
            shared_terms({('domain_regex',pattern)})

    def test_surge_excludes_parent_and_empty_prefix(self):
        def check(pattern,samples):
            wildcard,missing=surge_alternatives([{'value':pattern}])
            self.assertFalse(missing)
            def match(p,s):
                return bool(re.fullmatch(re.escape(p).replace(r'\*','.*').replace(r'\?','.'),s))
            for s in samples:
                self.assertEqual(any(match(p,s) for p in wildcard),bool(re.search(pattern,s)),s)
        check(r'^.+-mihayo\.akamaized\.net$',['a-mihayo.akamaized.net','-mihayo.akamaized.net','b.a-mihayo.akamaized.net','a.akamaized.net'])
        check(r'.+\.awsdns-cn-[0-9][a-e0-9]\.cn$',['awsdns-cn-01.cn','x.awsdns-cn-01.cn','a.b.awsdns-cn-0c.cn','x.awsdns-cn-0x.cn'])
        check(r'(^|\.)apiproxy-device-prod-nlb-.+\.amazonaws\.com$',['apiproxy-device-prod-nlb-x.amazonaws.com','apiproxy-device-prod-nlb-.amazonaws.com','x.apiproxy-device-prod-nlb-a.x.amazonaws.com'])

    def test_mrs_keeps_all_files_and_does_not_duplicate_text(self):
        files={'mrs-domain':'a','mrs-ipcidr':'b','mrs-residual':'c','classical':'d'}
        self.assertEqual(resolve(files,'mrs'),['a','b','c'])
        self.assertEqual(resolve(files,'surge'),['d'])

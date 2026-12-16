"""Independent counts of published match scope, without enabling a filter."""
from pathlib import Path
import tempfile
import unittest

from routing_rules.extensions.catalog import COMBINED
from routing_rules.extensions.overlap import minimize, read_sets, summarize
from routing_rules.clients.feeds import digest


class FilterOverlapTests(unittest.TestCase):
    def setUp(self):
        self.groups = [
            ('global-pro','names',{('domain_suffix','track.example.org')}),
            ('threat-mini','names',{('domain','exact.example.org')}),
            ('cn-app-lite','names',{('domain_suffix','ads.track.example.org')}),
            (COMBINED,'names',{('domain','exact.example.org'),('domain_suffix','track.example.org')}),
            ('phishing-active','names',{('domain','img.track.example.org'),
                                        ('domain','nottrack.example.org'),
                                        ('domain','www.exact.example.org'),
                                        ('domain','exact.example.org')}),
            ('global-pro-plus','names',{('domain_suffix','exact.example.org')}),
            ('net1','ranges',{('ipv4','192.0.2.0/25'),('ipv4','192.0.2.128/25')}),
            ('net2','ranges',{('ipv4','192.0.2.32/27')})]

    def test_nested_suffixes_exact_names_and_overlapping_prefixes(self):
        r=summarize(self.groups)
        self.assertEqual(r,summarize(reversed(self.groups)))
        self.assertEqual((r['domain_groups'],r['ip_groups']),(6,2))
        self.assertEqual((r['raw_domains'],r['distinct_domains']),(10,7))
        self.assertEqual((r['suffixes'],r['exact']),(2,1))
        self.assertEqual((r['raw_prefixes'],r['prefixes'],r['addresses']),(3,1,256))
        self.assertEqual(r['union_conditions'],4)
        profile=r['groups']
        self.assertEqual(profile['phishing-active']['outside_reference'],2)
        self.assertEqual(profile['global-pro-plus']['outside_reference'],1)
        self.assertEqual(profile['cn-app-lite']['outside_reference'],0)
        self.assertTrue(profile['global-pro-plus']['exclusive_with_reference'])
        self.assertFalse(profile['phishing-active']['exclusive_with_reference'])
        self.assertNotIn('outside_reference',profile['net1'])
        self.assertEqual(profile['net2']['addresses'],32)

    def test_reference_must_represent_component_union(self):
        self.groups[3][2].discard(('domain','exact.example.org'))
        with self.assertRaisesRegex(ValueError,'Combined coverage'):
            summarize(self.groups)

    def test_never_merge_networks_and_domain_conditions(self):
        for invalid in [('ranges','domain'),('names','domain_keyword'),('names','ipv4')]:
            part,kind=invalid
            with self.assertRaisesRegex(ValueError,'scope'):
                summarize(self.groups+[('other',part,{(kind,'192.0.2.0/24')})])
        self.assertEqual(minimize(set(),{'a.example.org','example.org'}),
                         (set(),{'a.example.org','example.org'}))

    def test_only_unique_verified_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            f=root/'one.json'
            f.write_text('{"rules":[{"domain":["one.example.org"]}]}',encoding='utf-8')
            shard={'count':1,'files':{'sing-box':{'path':f.name,'sha256':digest(f)}}}
            meta={'count':1,'part':'names','family':'filter','policy':'reject',
                  'enabled':False,'shards':[shard]}
            def read(**changes):
                return list(read_sets(root,{'one':dict(meta,**changes)}))
            self.assertEqual(read(),[('one','names',{('domain','one.example.org')})])
            for bad in [dict(shards=[shard,shard],count=2),dict(count=2),
                        dict(policy='direct'),dict(enabled=True)]:
                with self.assertRaises(ValueError):
                    read(**bad)
            f.write_text('{}',encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'Changed filter'):
                read()


if __name__=='__main__':
    unittest.main()

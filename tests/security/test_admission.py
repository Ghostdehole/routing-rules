"""No domain added to default blocking solely by mirrors of the same origin."""
import hashlib
import json
import unittest
from routing_rules.core.admission import approved, restrict, boundary


def doc(suffixes,exact=()):
    return {'version':3,'rules':[{'domain_suffix':list(suffixes)},{'domain':list(exact)}]}


def compare(current,prior,records=()):
    raw=json.dumps(prior).encode()
    return restrict(current,{},raw,{'size':len(raw),'sha256':hashlib.sha256(raw).hexdigest()},records)


def record():
    return {'kind':'domain','value':'ads.test','reviewed_on':'2026-12-14','reason':'sample',
            'evidence':[{'url':'https://a.test/list','original_family':'first','independence_reason':'sample'},
                        {'url':'https://b.test/list','original_family':'second','independence_reason':'sample'}]}


class AdAdmission(unittest.TestCase):
    def test_small_addition_goes_to_review(self):
        selected,counts,raw=compare(doc(['a.test','new.test']),doc(['a.test','gone.test']))
        self.assertEqual(boundary(selected),(set(),{'a.test'}))
        self.assertEqual(counts['admission']['pending'],1)
        self.assertEqual(json.loads(raw),[['domain_suffix','new.test']])

    def test_old_exact_host_cannot_turn_into_new_suffix(self):
        selected,_,_=compare(doc(['ads.test']),doc([],['ads.test']))
        self.assertEqual(boundary(selected),({'ads.test'},set()))

    def test_old_hosts_below_broader_parent(self):
        selected,_,_=compare(doc(['ads.test']),doc(['a.ads.test'],['b.ads.test']))
        self.assertEqual(boundary(selected),({'b.ads.test'},{'a.ads.test'}))

    def test_new_subdomains_within_old_suffix_match(self):
        selected,counts,_=compare(doc(['a.ads.test'],['b.ads.test']),doc(['ads.test']))
        self.assertEqual(boundary(selected),({'b.ads.test'},{'a.ads.test'}))
        self.assertEqual(counts['admission']['pending'],0)

    def test_manual_review_cannot_bypass_current_protections(self):
        selected,_,_=compare(doc([]),doc([]),[record()])
        self.assertEqual(boundary(selected),(set(),set()))
        selected,_,_=compare(doc(['ads.test']),doc([]),[record()])
        self.assertEqual(boundary(selected),({'ads.test'},set()))

    def test_two_mirrors_never_authorize(self):
        for field in ('original_family','url'):
            item=record()
            item['evidence'][1][field]=item['evidence'][0][field]
            with self.assertRaises(ValueError):
                approved([item])

    def test_baseline_damage(self):
        with self.assertRaisesRegex(ValueError,'verification'):
            restrict(doc([]),{},b'{}',{'size':2,'sha256':'a'*64},[])

    def test_ip_reviews_remain_separate(self):
        p=doc([])
        p['rules'].append({'ip_cidr':['192.0.2.1/32']})
        selected,_,_=compare(p,doc([]))
        self.assertEqual(selected['rules'][-1],p['rules'][-1])

"""No domain added to default blocking solely by mirrors of the same origin."""
import hashlib
import json
import unittest
from unittest.mock import patch
from routing_rules.core.admission import approved, restrict, boundary
from routing_rules.core import advertising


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
    def test_review_pending_does_not_admit_or_block_delivery(self):
        login = 'app.marketo.com'
        child = 'tracker.' + login
        prior = json.dumps(doc([child, 'ads.example.org'])).encode()
        receipt = {'size':len(prior), 'sha256':hashlib.sha256(prior).hexdigest()}
        proposal = doc([login, 'ads.example.org'])
        with patch.object(advertising, '_proposal', return_value=(proposal, {})):
            selected,stats,pending=advertising.build_reviewed_ads({},[],prior,receipt,[])
            self.assertEqual(boundary(selected), (set(), {child, 'ads.example.org'}))
            self.assertEqual(stats['admission']['pending'], 1)
            self.assertEqual(json.loads(pending), [['domain_suffix', login]])
            with self.assertRaisesRegex(ValueError, 'conflicts with'):
                advertising.build_ads({},[])
            with self.assertRaisesRegex(ValueError, 'conflicts with'):
                advertising.build_reviewed_ads({},[],prior,receipt,
                    [dict(record(),kind='domain_suffix',value=login)])
            with self.assertRaisesRegex(ValueError, 'failed verification'):
                advertising.build_reviewed_ads({},[],prior+b' ',receipt,[])

    def test_present_or_reintroduced_blocker_still_stops_release(self):
        bad = 'app.marketo.com'
        for prior in (doc([bad]), doc([], [bad]), doc(['marketo.com'])):
            old = json.dumps(prior).encode()
            receipt = {'size':len(old), 'sha256':hashlib.sha256(old).hexdigest()}
            with self.subTest(prior=prior), patch.object(advertising, '_proposal',
                    return_value=(doc(['marketo.com']), {})):
                with self.assertRaisesRegex(ValueError, 'conflicts with|restored a protected'):
                    advertising.build_reviewed_ads({},[],old,receipt,[])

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

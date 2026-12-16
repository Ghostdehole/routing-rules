from datetime import timedelta
import unittest

from routing_rules.extensions.validity import LIMITS, lifetime, utc, active, validate, header
from routing_rules.extensions.catalog import COMBINED


class ExpiryTests(unittest.TestCase):
    def setUp(self):
        stamp='2026-12-14T02:55:00Z'
        self.at=utc(stamp)
        self.groups={k:{'validity':lifetime(k,stamp)} for k in [*LIMITS,COMBINED]}
        self.groups['games-psn']={}
        self.picks={'gateway-threat-ipv4':'reject',COMBINED:'reject','games-psn':'hy2'}

    def test_before_due(self):
        validate(self.groups)
        self.assertEqual(active(self.groups,self.picks,self.at),(self.picks,{}))

    def test_phishing_expiry_does_not_disable_balanced(self):
        picks={'phishing-active':'reject',COMBINED:'reject'}
        self.assertEqual(self.groups['phishing-active']['validity']['timestamp_basis'],'last_file_commit')
        self.assertEqual(active(self.groups,picks,self.at+timedelta(hours=48)),
                         ({COMBINED:'reject'},{'phishing-active':'expired',COMBINED:'refresh_due'}))

    def test_due_not_expired(self):
        choices,warnings=active(self.groups,self.picks,self.at+timedelta(hours=8))
        self.assertEqual(choices,self.picks)
        self.assertEqual(warnings[COMBINED],'refresh_due')

    def test_disable_gateway_before_domains(self):
        choices,warnings=active(self.groups,self.picks,self.at+timedelta(hours=48))
        self.assertIn(COMBINED,choices)
        self.assertNotIn('gateway-threat-ipv4',choices)
        self.assertEqual(warnings['gateway-threat-ipv4'],'expired')

    def test_fallback_keeps_only_non_threat_components(self):
        choices,warnings=active(self.groups,self.picks,self.at+timedelta(hours=72))
        self.assertEqual(choices,{'games-psn':'hy2','global-pro':'reject','cn-app-lite':'reject'})
        self.assertEqual(warnings[COMBINED],'expired')
        self.assertIn(COMBINED,self.picks)

    def test_clock_reset(self):
        choices,warnings=active(self.groups,self.picks,self.at-timedelta(days=1))
        self.assertEqual(warnings[COMBINED],'clock_before_source')
        self.assertIn('games-psn',choices)
        self.assertNotIn('gateway-threat-ipv4',choices)

    def test_no_synthetic_extension_on_rebuild(self):
        self.groups['threat-mini']['validity']['expires_utc']='2099-01-01T00:00:00Z'
        with self.assertRaises(ValueError):
            validate(self.groups)

    def test_modified_header_and_malformed_or_duplicate(self):
        good='! Last modified: 14 Dec 2026 02:55 UTC\n! Expires: 8 hours\n'
        self.assertEqual(utc(header(good)),self.at)
        for val in ('',good+good,good.replace('UTC','PDT'),good.replace('8 hours','8 weeks')):
            with self.assertRaises(ValueError):
                header(val)

"""Do not use a carrier name or a shared IP allocation as a blanket exception."""
import unittest
from unittest.mock import Mock

from routing_rules.checks.carriers import verify, witnesses
from routing_rules.checks.route_dns_consistency import CHECKS
from routing_rules.security.ad_guards import eligible, regions, suffix_match


class CarrierTests(unittest.TestCase):
    def test_selected_service_and_international_boundaries(self):
        assignments = {host: row['direction'] for row in CHECKS for host in row['hosts']}
        for host in ('login.10086.cn', 'uac.10010.com', 'login.189.cn', 'm.10099.com.cn',
                     'onekey.cmpassport.com', 'enrichgw.10010.com', 'msv6.wosms.cn', 'hs.wosms.cn',
                     'cloud.189.cn', 'yun.139.com'):
            self.assertEqual(assignments[host], 'direct', host)
        for host in ('speedtest.hk.chinamobile.com', 'cuniq.sg', 'chinatelecomglobal.com'):
            self.assertEqual(assignments[host], 'proxy', host)

    def test_number_login_exceptions_are_exact_and_threats_win(self):
        guard = regions()
        for host in ('enrichgw.10010.com', 'msv6.wosms.cn', 'hs.wosms.cn'):
            parent = host.split('.', 1)[1]
            self.assertIn(host, guard['cn'])
            for other in (parent, 'ad.' + host, host + '.invalid'):
                self.assertNotIn(other, guard['cn'])
                self.assertFalse(suffix_match(other))
            for threat in (('domain', host), ('domain_suffix', parent)):
                self.assertNotIn(host, eligible([threat], guard)['cn'])
        for host in ('auth.wosms.cn', 'wosms.cn', 'sub.hs.wosms.cn', 'ahs.wosms.cn', 'smartad.10010.com', 'log1.cmpassport.com',
                     'zzhc.vnet.cn', 'fxltsbl.com'):
            self.assertNotIn(host, guard['cn'])
            self.assertFalse(suffix_match(host))

    def test_suffix_exact_tld_and_international_attribute(self):
        records = {(2, 'unicom'), (3, 'portal.test'), (2, 'foreign.test')}
        inputs = set(witnesses(records, {(2, 'foreign.test')}))
        self.assertEqual(inputs, {
            ('unicom', 'rr-witness.unicom', 'direct'), ('portal.test', 'portal.test', 'direct'),
            ('foreign.test', 'foreign.test', 'proxy'), ('foreign.test', 'rr-witness.foreign.test', 'proxy')})
        for rows in (set(), {(0, 'wild')}, {(1, '.*')}):
            with self.assertRaises(ValueError):
                list(witnesses(rows, set()))

    def test_fallback_wrong_direction_and_sibling_are_independent_failures(self):
        for bad in ('fallback', 'direction', 'sibling', 'resolver'):
            def replay(program, host, dns=False):
                if host.endswith('.invalid') and bad != 'sibling':
                    return ('Final', 'remote' if dns else 'proxy')
                key = 'Final' if bad == 'fallback' else 'Service'
                if bad == 'direction' or (bad == 'resolver' and dns):
                    return key, 'remote' if dns else 'proxy'
                return key, 'adg' if dns else 'direct'
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                verify({}, Mock(evaluate=replay), 'demo', {(3, 'test.invalid.org')}, set())

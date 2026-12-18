"""A real application supplies an address as well as a hostname."""
import ipaddress
import unittest

from routing_rules.checks.route_dns_consistency import check_address_fallbacks
from routing_rules.core.address_space import AddressSpace
from routing_rules.policy.replay import DomainSet, Matcher


class AddressFallbacks(unittest.TestCase):
    def setUp(self):
        self.m = Matcher(None, [])
        self.program = {'order': [
            {'id': 'service', 'part': 'names', 'outbound': 'default'},
            {'id': 'cn-ip', 'part': 'ranges', 'outbound': 'direct'},
            {'id': 'non-mainland', 'part': 'ranges', 'outbound': 'default'},
        ]}
        self.m.cache['service', 'names'] = DomainSet([('domain', 'media.example')])
        for name, nets in [('cn-ip', ['114.114.0.0/16', '2400:3200::/32']),
                           ('non-mainland', ['8.8.0.0/16', '2001:4860::/32'])]:
            self.m.cache[name, 'ranges'] = AddressSpace(map(ipaddress.ip_network, nets))
        self.samples = [dict(host='media.example', winner='service', route='proxy')]

    def test_only_known_names_keep_their_service(self):
        check_address_fallbacks(self.program, self.m, self.samples)
        self.assertEqual(self.m.evaluate(self.program, host='other.example', ip='114.114.0.1'),
                         ('cn-ip', 'direct'))

    def test_detects_shadowing_even_if_action_is_unchanged(self):
        for position in (1, 2):
            with self.subTest(position=position):
                rules = self.program['order'].copy()
                rules.insert(0, rules.pop(position))
                with self.assertRaisesRegex(ValueError, 'media.example'):
                    check_address_fallbacks({'order': rules}, self.m, self.samples)

    def test_missing_ipv6_control_cannot_pass(self):
        self.m.cache['cn-ip', 'ranges'] = AddressSpace([ipaddress.ip_network('114.114.0.0/16')])
        with self.assertRaisesRegex(ValueError, 'IPv6 control for cn-ip'):
            check_address_fallbacks(self.program, self.m, self.samples)

    def test_dedicated_address_is_not_a_fallback_control(self):
        self.m.cache['special', 'ranges'] = self.m.cache['non-mainland', 'ranges']
        self.program['order'].insert(0, dict(id='special', part='ranges', outbound='default'))
        with self.assertRaisesRegex(ValueError, 'IPv4 control for non-mainland'):
            check_address_fallbacks(self.program, self.m, self.samples)

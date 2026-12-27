"""Regressions for positive GeoIP groups and dual-stack country evidence."""
import gzip
import ipaddress
import json
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from routing_rules.checks.country_check import verify_countries, verify_supplement
from routing_rules.core import supplement
from routing_rules.core.build import country_baselines
from routing_rules.core.geo import build_ip, cidrs
from routing_rules.delivery import reports
from tests.wire_fixtures import field, prefix


def record(name, network):
    net = ipaddress.ip_network(network)
    return field(1, name.encode('ascii')) + prefix(net.network_address, net.prefixlen)


class GeoIPRecords(unittest.TestCase):
    def test_invalid_cidr_cannot_turn_into_a_positive_route(self):
        for size in (4, 16):
            address = field(1, bytes(size))
            mask = b'\x10\x01'
            for body in (address, mask, address + b'\x10\x00', address + address + mask,
                         address + mask + mask, address + field(2, b'\x01'),
                         b'\x08\x04' + mask, address + b'\x10\x81\x01'):
                with self.subTest(size=size, body=body), self.assertRaises(ValueError):
                    list(cidrs(field(2, body)))
        for network in ('0.0.0.0/32', '::/128'):
            body = record('PRIVATE', network) + b'\x18\x00'
            self.assertEqual(list(cidrs(body)), [ipaddress.ip_network(network)])

    def test_second_label_cannot_smuggle_an_unannounced_group_into_cn(self):
        ambiguous = record('CN', '192.0.2.0/24') + field(1, b'CN-WITHOUT-BGP')
        private = record('PRIVATE', '10.0.0.0/8')
        with self.assertRaises(ValueError):
            country_baselines(field(1, ambiguous) + field(1, private))

    def test_live_build_requires_dual_stack_exclusions_outside_exported_groups(self):
        raw = field(1, record('CN', '192.0.2.0/28')) + field(1, record('PRIVATE', '10.0.0.0/8'))
        v4 = record('CN-WITHOUT-BGP', '192.0.2.64/26')
        both = v4 + prefix(ipaddress.ip_address('2001:db8::'), 48)
        for invalid in (b'', field(1, v4), field(1, both + b'\x18\x01')):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                country_baselines(raw + invalid, exclusions=[])
        excluded = []
        groups = country_baselines(raw + field(1, both), exclusions=excluded)
        self.assertEqual(set(groups), {'cn', 'private'})
        self.assertEqual(list(map(str, excluded)), ['192.0.2.64/26', '2001:db8::/48'])

    def test_collapsed_default_route_and_empty_or_prohibited_groups_never_compile(self):
        for key, values in (('cn', ['0.0.0.0/1', '128.0.0.0/1']), ('private', ['::/0']),
                            ('provider', []), ('cn-without-bgp', ['192.0.2.0/24'])):
            extra = {'cn': [ipaddress.ip_network('198.51.100.0/24')]}
            extra[key] = map(ipaddress.ip_network, values)
            with self.subTest(key=key), patch('routing_rules.core.geo.compile_ip') as compiler:
                with self.assertRaises(ValueError):
                    build_ip(gzip.compress(b''), extra)
                compiler.assert_not_called()


class CountryBoundaries(unittest.TestCase):
    def test_clipping_keeps_both_families_and_independent_providers(self):
        expected = {}
        rows = []
        for base in map(ipaddress.ip_address, ('192.0.2.0', '2001:db8::')):
            for i, country in enumerate(('US', 'HK', 'MO', 'TW')):
                start = base + 8*i
                rows.append(f'{start},{start+7},{country}\n')
                for offset in range(8):
                    destination = 'CN' if offset in (0, 3, 4, 7) else country
                    expected.setdefault(destination, set()).add(start + offset)
        raw = gzip.compress(''.join(rows).encode('ascii'))
        # Use one-shot iterables to exercise the clipping and export passes.
        extra = {name: (ipaddress.ip_network(ip) for ip in expected['CN'])
                 for name in ('cn', 'provider')}
        with patch('routing_rules.core.geo.compile_ip', return_value=b'') as compiler:
            _, _, source_count, removed = build_ip(raw, extra)
        self.assertEqual(source_count, 8)
        self.assertEqual(removed, {code: {'ipv4_addresses': '4', 'ipv6_addresses': '4'}
                                   for code in ('US', 'HK', 'MO', 'TW')})
        groups = compiler.call_args.args[0]
        expected['PROVIDER'] = expected['CN']
        self.assertEqual({key: {ip for net in nets for ip in ipaddress.ip_network(net)}
                          for key, nets in groups.items()}, expected)

    def test_verifier_rejects_inversion_and_unannounced_groups_independently(self):
        cn = [ipaddress.ip_network('192.0.2.2/31')]
        data = {'cn': record('CN', '192.0.2.2/31'), 'us': record('US', '192.0.2.0/31')}
        removed = {'US': {'ipv4_addresses': '2'}}
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'country.csv.gz'
            path.write_bytes(gzip.compress(b'192.0.2.0,192.0.2.3,US\n'))
            self.assertEqual(verify_countries(path, data, cn, removed), 2)
            for key in ('cn', 'us', 'cn-without-bgp'):
                invalid = data[key] + b'\x18\x01' if key in data else record(key, '192.0.2.0/31')
                with self.subTest(key=key), self.assertRaises(ValueError):
                    verify_countries(path, {**data, key: invalid}, cn, removed)

    def test_per_country_totals_cannot_hide_overlapping_source_ranges(self):
        cn = [ipaddress.ip_network('192.0.2.2/31')]
        data = {'cn': record('CN', '192.0.2.2/31'), 'us': record('US', '192.0.2.0/31'),
                'hk': record('HK', '192.0.2.1/32')}
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'country.csv.gz'
            path.write_bytes(gzip.compress(b'192.0.2.0,192.0.2.1,US\n192.0.2.1,192.0.2.1,HK\n'))
            with self.assertRaisesRegex(ValueError, 'overlapping'):
                verify_countries(path, data, cn, {})


class RegionalEvidence(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.sources = {
            'apnic.txt': ('apnic|CN|ipv4|192.0.2.3|10|20260101|allocated\n'
                          'apnic|CN|ipv6|2001:db8::|124|20260101|assigned\n'
                          'apnic|HK|ipv4|192.0.2.16|4|20260101|allocated\n'
                          'apnic|CN|ipv6|2001:db8::20|124|20260101|reserved\n'),
            'china.txt': '192.0.2.0/29\n192.0.2.8/30\n192.0.2.16/30\n192.0.2.0/29\n',
            'china6.txt': '2001:db8::4/126\n2001:db8::8/125\n2001:db8::20/124\n',
        }
        for name, content in self.sources.items():
            (self.root / name).write_text(content, encoding='ascii')
        reference = {
            'apnic.txt:ipv4': (1, 10), 'apnic.txt:ipv6': (1, 16),
            'china.txt:ipv4': (3, 16), 'china6.txt:ipv6': (3, 28),
            'intersection:ipv4': (1, 9), 'intersection:ipv6': (1, 12),
        }
        for key, value in (('CACHE', self.root), ('REGIONAL_REFERENCE', reference)):
            override = patch.object(supplement, key, value)
            override.start()
            self.addCleanup(override.stop)

    def test_exact_apnic_bgp_intersection_minus_existing_routes(self):
        baseline = map(ipaddress.ip_network, ('192.0.2.4/31', '192.0.2.8/31',
                                               '2001:db8::6/127', '2001:db8::8/126'))
        actual = supplement.extra_prefixes(baseline)
        self.assertEqual(actual, ['192.0.2.3/32', '192.0.2.6/31', '192.0.2.10/31',
                                  '2001:db8::4/127', '2001:db8::c/126'])

    def test_exclusion_wins_over_dual_evidence_even_for_a_whole_family(self):
        forbidden = list(map(ipaddress.ip_network, ('192.0.2.4/30', '192.0.2.4/31',
                                                    '192.0.2.10/31', '2001:db8::/124')))
        metrics, proof = {}, {}
        result = supplement.extra_prefixes([], metrics, exclusions=forbidden, accounting=proof)
        self.assertEqual(result, ['192.0.2.3/32', '192.0.2.8/31'])
        self.assertEqual(proof, {
            'ipv4': {'source_addresses': '6', 'candidate_addresses': '9',
                     'removed_addresses': '6', 'retained_addresses': '3'},
            'ipv6': {'source_addresses': '16', 'candidate_addresses': '12',
                     'removed_addresses': '12', 'retained_addresses': '0'},
        })
        report = {'ip_inputs': metrics, 'without_bgp': proof, 'extra_ipv4': 2, 'extra_ipv6': 0}
        supplement.check_exclusion_metrics(report, {})
        supplement.check_exclusion_metrics(report, report)
        for key in ('source_addresses', 'removed_addresses', 'candidate_addresses', 'retained_addresses'):
            invalid = deepcopy(report)
            invalid['without_bgp']['ipv6'][key] = '1'
            with self.subTest(key=key), self.assertRaises(ValueError):
                supplement.check_exclusion_metrics(invalid, report)
        with self.assertRaises(ValueError):
            supplement.check_exclusion_metrics({**report, 'extra_ipv6': 1})
        with self.assertRaises(ValueError):
            supplement.check_exclusion_metrics({'ip_inputs': metrics}, report)
        with self.assertRaisesRegex(ValueError, 'conflicts'):
            supplement.extra_prefixes([forbidden[0]], exclusions=forbidden)
        with self.assertRaisesRegex(ValueError, 'Missing'):
            supplement.extra_prefixes([], exclusions=forbidden[:-1])

    def test_fully_excluded_both_families_still_require_positive_input_metrics(self):
        metrics, proof = {}, {}
        blocked = map(ipaddress.ip_network, ('192.0.2.0/28', '2001:db8::/124'))
        self.assertEqual(supplement.extra_prefixes([], metrics, exclusions=blocked, accounting=proof), [])
        report = {'ip_inputs': metrics, 'without_bgp': proof, 'extra_ipv4': 0, 'extra_ipv6': 0}
        supplement.check_exclusion_metrics(report)
        for family in ('ipv4', 'ipv6'):
            self.assertGreater(int(metrics['intersection:' + family]['addresses']), 0)
            self.assertEqual(proof[family]['retained_addresses'], '0')

    def test_new_release_must_supply_accounting_even_when_previous_has_none(self):
        metrics = {}
        supplement.extra_prefixes([], metrics)
        legacy = {'sources': {k: {'size': n} for k, n in reports.MIN_SIZE.items()},
                  'geosite_tags': [], 'geoip_tags': ['cn'], 'cn_supplement': {'ip_inputs': metrics}}
        with patch.object(reports, 'read', return_value=legacy), \
                patch.object(reports, 'verified_release', return_value=('prior', legacy)):
            with self.assertRaisesRegex(ValueError, 'CN-WITHOUT-BGP accounting'):
                reports.compare(self.root, self.root, 'candidate', {}, {}, {}, {})

    def test_education_merge_and_compiled_rules_cannot_reintroduce_excluded_addresses(self):
        forbidden = list(map(ipaddress.ip_network, ('192.0.2.1/32', '2001:db8::/64')))
        good = {'rules': [{'domain_suffix': ['example.org']}, {'ip_cidr': ['192.0.2.0/32']}]}
        bad = {'rules': [{'ip_cidr': ['192.0.2.0/31']}]}
        with self.assertRaisesRegex(ValueError, 'CN-WITHOUT-BGP'):
            verify_supplement(bad, 'rules.srs', 'unused', forbidden)

        def decompile(args, **kwargs):
            Path(args[args.index('-o') + 1]).write_text(json.dumps(decoded), encoding='ascii')

        with patch('routing_rules.checks.country_check.subprocess.run', side_effect=decompile):
            decoded = {'rules': [{'ip_cidr': '192.0.2.0/32'}]}
            verify_supplement(good, 'rules.srs', 'sing-box', forbidden)
            for decoded in (bad, {'rules': [{'ip_cidr': '192.0.2.0/32', 'invert': True}]},
                            {'rules': [*good['rules'], {'type': 'logical', 'rules': bad['rules']}]},
                            {'rules': [{'ip_cidr': '2001:db8::1/128'}]}):
                with self.subTest(decoded=decoded), self.assertRaises(ValueError):
                    verify_supplement(good, 'rules.srs', 'sing-box', forbidden)

    def test_invalid_records_cannot_hide_behind_unchanged_union_sizes(self):
        for name, old, new in (
                ('apnic.txt', '|10|', '|1_0|'),
                ('apnic.txt', '2001:db8::|', '2001:db8::%eth0|'),
                ('apnic.txt', 'reserved', 'reserved\napnic|CN|ipv4|192.0.2.3|10'),
                ('china.txt', '192.0.2.8/30', '192.0.2.8/0.0.0.3'),
                ('china6.txt', '2001:db8::8/125', '2001:db8::8%eth0/125')):
            with self.subTest(name=name, value=new):
                path = self.root / name
                path.write_text(self.sources[name].replace(old, new), encoding='ascii')
                with self.assertRaises(ValueError):
                    supplement.extra_prefixes([])
                path.write_text(self.sources[name], encoding='ascii')

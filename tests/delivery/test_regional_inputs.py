"""Each CN supplement needs usable material from both input families."""
import ipaddress
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

from routing_rules.core import supplement as regional
from routing_rules.delivery.reports import MIN_SIZE, upstream_guard


class RegionalInputs(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.cache = Path(folder.name)
        self.apnic = ('apnic|CN|ipv4|192.0.2.0|256|20260101|allocated\n'
                      'apnic|CN|ipv6|2001:db8::|48|20260101|assigned\n')
        (self.cache/'apnic.txt').write_text(self.apnic)
        (self.cache/'china.txt').write_text('192.0.2.0/25\n192.0.2.128/25\n192.0.3.0/24\n')
        (self.cache/'china6.txt').write_text('2001:db8::/49\n2001:db8:2::/48\n')
        reference = {
            'apnic.txt:ipv4': (1, 256), 'apnic.txt:ipv6': (1, 1 << 80),
            'china.txt:ipv4': (3, 512), 'china6.txt:ipv6': (2, 3 << 79),
            'intersection:ipv4': (1, 256), 'intersection:ipv6': (1, 1 << 79),
        }
        for key, value in (('CACHE', self.cache), ('REGIONAL_REFERENCE', reference)):
            change = patch.object(regional, key, value)
            change.start()
            self.addCleanup(change.stop)

    def test_baseline_is_subtracted_only_after_agreement(self):
        data = {}
        actual = regional.extra_prefixes([ipaddress.ip_network('192.0.2.0/25')], data)
        self.assertEqual(actual, ['192.0.2.128/25', '2001:db8::/49'])
        self.assertEqual(data['intersection:ipv6'], {'rows':1, 'addresses':str(1 << 79)})
        self.assertEqual(data['china.txt:ipv4']['rows'], 3)

    def test_single_family_missing_repeated_wrong_or_disjoint(self):
        for bad in ('# no data published today\n', '2001:db8::/49\n'*80,
                    '192.0.2.0/24\n', '::/0\n', '2001:db8::/128\n2001:db8::1/128\n',
                    '2001:db8:1::/49\n2001:db8:2::/48\n'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                (self.cache/'china6.txt').write_text(bad)
                regional.extra_prefixes([])

    def test_apnic_single_family_missing_or_mislabeled(self):
        for line in self.apnic.splitlines() + [self.apnic.replace('ipv6', 'ipv4')]:
            with self.subTest(line=line), self.assertRaises(ValueError):
                (self.cache/'apnic.txt').write_text(line)
                regional.extra_prefixes([])

    def test_publisher_checks_rows_and_union_separately_in_all_groups(self):
        metrics = {}
        regional.extra_prefixes([], metrics)
        initial = {'sources':{k:{'size':n} for k,n in MIN_SIZE.items()},
                   'geosite_tags':[], 'geoip_tags':[], 'cn_supplement':{}}
        current = {**initial, 'cn_supplement':{'ip_inputs':metrics}}
        upstream_guard(current, initial)
        upstream_guard(current, current)
        with self.assertRaises(ValueError):
            upstream_guard(initial, current)
        empty = {k:v for k,v in initial.items() if k != 'cn_supplement'}
        with self.assertRaises(ValueError):
            upstream_guard(empty, empty)
        for key in metrics:
            for field in ('rows', 'addresses'):
                previous = deepcopy(current)
                row = previous['cn_supplement']['ip_inputs'][key]
                row[field] = row[field]*2 if field == 'rows' else str(int(row[field])*2)
                with self.subTest(key=key, field=field), self.assertRaisesRegex(ValueError, key):
                    upstream_guard(current, previous)
        incomplete = deepcopy(current)
        incomplete['sources']['china6.txt']['size'] = 26
        with self.assertRaisesRegex(ValueError, 'china6.txt'):
            upstream_guard(incomplete, current)


class IndependentEvidence(unittest.TestCase):
    def test_only_scoped_first_party_reference(self):
        records = json.loads((regional.ROOT/'domains/independent-evidence.json').read_bytes())
        self.assertIn('ustclug.org', regional.independent_domains(records))
        good = records['ustclug.org']
        for bad in (None, '', {}, good['source'], {**good,'source':''},
                    {**good,'source':'https://raw.githubusercontent.com/felixonmars/domains'},
                    {**good,'source':'https://lug.ustc.edu.cn.invalid/wiki/lug/services/'},
                    {**good,'source':'https://ustclug.org/services/'},
                    {**good,'source':'https://example.org@lug.ustc.edu.cn/services/'},
                    {**good,'institution':'github.com','source':'https://github.com/mirror/'},
                    {**good,'subject':'other.org'}, {**good,'scope':'host'},
                    {**good,'basis':'  '}, {**good,'recorded_on':'2026-13-34'}):
            with self.subTest(row=bad), self.assertRaises(ValueError):
                regional.independent_domains({'ustclug.org':bad})
        with self.assertRaises(ValueError):
            regional.independent_domains({})

"""MT3600BE downloads the full fallback plan before selecting live rules."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from routing_rules.checks.extension_binaries import router_capacity, verify
from routing_rules.extensions.validity import active, lifetime, utc
from routing_rules.security.ad_guards import AD_PROFILES

MIB = 1 << 20
ADS = ('balanced-combined', 'global-pro', 'cn-app-lite')
PHISH = 'phishing-active'


def guard(name):
    paths = {'sing-box': f'sing-box/{name}.json', 'srs': f'sing-box/{name}.srs',
             'mrs': f'mrs/{name}.domain.mrs'}
    files = {k: dict(path=p, bytes=MIB, sha256=sha256(p.encode()).hexdigest())
             for k, p in paths.items()}
    return dict(id=name, part='names', count=2048, files=files)


def set_shards(groups, key, sizes):
    shards = [dict(id=f'{key}-{i:03d}', files={'srs': {'bytes': n}})
              for i, n in enumerate(sizes, 1)]
    groups.setdefault(key, {}).update(shards=shards, srs_bytes=sum(sizes))


def edition():
    groups = {}
    for key, count in zip((*ADS, PHISH), (3, 1, 1, 6)):
        set_shards(groups, key, [2 * MIB] * count)
    groups[ADS[0]].update(ad_guard_for=sorted(AD_PROFILES),
                          ad_guards=[guard('ad-guard-cn'), guard('ad-guard-world')])
    for key in (ADS[0], PHISH):
        groups[key]['validity'] = lifetime(key, '2026-12-01T00:00:00Z')
    return groups


class RouterCapacity(TestCase):
    def test_independent_budgets_at_limit_before_and_after_expiry(self):
        groups = edition()
        for key in ('global-pro-plus', 'threat-mini', 'native-huawei'):
            set_shards(groups, key, [MIB] * 64)
        both = {ADS[0], PHISH}
        for day, enabled, expected in ((1, {ADS[0]}, {ADS[0]}), (1, {PHISH}, {PHISH}),
                                       (1, both, both), (3, both, {ADS[0]}),
                                       (4, both, set(ADS[1:])), (4, {PHISH}, set())):
            now = utc(f'2026-12-{day:02d}T00:00:00Z')
            selected, _ = active(groups, dict.fromkeys(enabled, 'reject'), now)
            self.assertEqual(set(selected), expected)
        # The same sealed files must fit at every instant, even at 12 + 12 MiB.
        router_capacity(groups)

    def test_one_byte_over_in_any_staged_group(self):
        for key in (*ADS, PHISH):
            groups = edition()
            # One profile cannot borrow the other's unused capacity.
            set_shards(groups, ADS[0] if key == PHISH else PHISH, [4])
            sizes = [2 * MIB] * len(groups[key]['shards'])
            sizes[0] += 1
            set_shards(groups, key, sizes)
            profile = 'phishing' if key == PHISH else 'filters'
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, profile + ' exceeds'):
                router_capacity(groups)

    def test_both_guards_count_toward_filters_only(self):
        for i in (0, 1):
            groups = edition()
            row = groups[ADS[0]]['ad_guards'][i]
            row['files']['srs']['bytes'] += 1
            with self.subTest(i=i), self.assertRaisesRegex(ValueError, 'filters exceeds'):
                router_capacity(groups)
            row['files']['srs']['bytes'] = 3
            with self.assertRaisesRegex(ValueError, 'SRS size'):
                router_capacity(groups)
            row['files']['srs']['bytes'] = MIB
            row['count'] += 1
            with self.assertRaisesRegex(ValueError, 'guard metadata'):
                router_capacity(groups)

    def test_per_group_not_aggregate_shard_limit(self):
        groups = edition()
        for key in (*ADS, PHISH):
            set_shards(groups, key, [4] * 32)
        router_capacity(groups)
        for key in (*ADS, PHISH):
            for n in (0, 33):
                set_shards(groups, key, [4] * n)
                with self.subTest(key=key, n=n), self.assertRaisesRegex(ValueError, key):
                    router_capacity(groups)
            set_shards(groups, key, [4] * 32)

    def test_srs_size_and_declared_total(self):
        groups = edition()
        set_shards(groups, PHISH, [3 * MIB] * 4)
        router_capacity(groups)
        for n in (3, 4.5, 3 * MIB + 1):
            set_shards(groups, PHISH, [n])
            with self.subTest(n=n), self.assertRaisesRegex(ValueError, 'SRS size'):
                router_capacity(groups)
        groups = edition()
        groups['global-pro']['srs_bytes'] -= 1
        with self.assertRaisesRegex(ValueError, 'total mismatch'):
            router_capacity(groups)

    def test_workflow_entry_checks_raw_index_and_capacity_before_decoding(self):
        groups = edition()
        set_shards(groups, PHISH, [4] * 33)
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            index = root / 'index.json'
            raw = json.dumps({'groups': groups}).encode().ljust(MIB)
            index.write_bytes(raw)
            with self.assertRaisesRegex(ValueError, PHISH):
                verify(root)
            index.write_bytes(raw + b'\n')
            with self.assertRaisesRegex(ValueError, 'index exceeds'):
                verify(root)

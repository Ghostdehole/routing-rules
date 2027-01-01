"""Offline regression cases for exact advertising rules and independent threats."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from routing_rules.clients.feeds import curated_rows
from routing_rules.clients.guarded import subtract
from routing_rules.core import advertising
from routing_rules.extensions import protection
from routing_rules.extensions.inputs import LOCK
from routing_rules.extensions.overlap import summarize
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy.protected_services import wechat
from routing_rules.policy.replay import Matcher
from routing_rules.policy.scenarios import qualify_ads
from routing_rules.security.ad_guards import BILI_ROLES, bili_rows, eligible
from routing_rules.security.ad_review import predicates
from routing_rules.security.web_access import filter_ads


SPECS = {s['id']: s for s in LOCK['blocklists']}


class NoServiceOverlap:
    @staticmethod
    def overlaps(host):
        return False


def feed(key, names):
    spec = {**SPECS[key], 'count': len(names)}
    return protection.parse_list(spec, ['||' + h + '^' for h in names], NoServiceOverlap())[0]


class AdvertisingScope(unittest.TestCase):
    def test_core_sources_narrow_before_deduplication(self):
        parent = 'dataflow.biliapi.com'
        child = 'ads.' + parent
        accepted = {('domain', parent), ('domain_suffix', child), ('domain_suffix', 'ads.sample.org')}
        names = {parent, child, 'safe.sample.org', 'ads.sample.org', 'cms.iproyal.com', 'pay.weixin.qq.com'}
        allowed = {'safe.sample.org', 'pay.weixin.qq.com'}
        geo = {('domain_suffix', h) for h in names}
        extra = qualify_ads(names, geo, allowed, {'com', 'org'}, set())
        self.assertEqual(filter_ads(extra, 'ads-cn-extra'), accepted)
        # Keep the production input-size checks active while supplying only
        # these shared matches. Unrelated synthetic GeoSite rows cannot qualify.
        with TemporaryDirectory() as directory:
            cache = Path(directory)
            light = names | {'api.bilibili.com'} | {f'light{i}.example.org' for i in range(20000)}
            (cache / 'ads-light.txt').write_text(
                ''.join('||' + h + '^\n' for h in light) + '@@||safe.sample.org^\n', encoding='utf8')
            terms = [(2, h) for h in names] + [(3, 'api.bilibili.com')]
            terms.extend((2, f'geo{i}.example.org') for i in range(50000))
            with patch.object(advertising, 'CACHE', cache), patch.object(advertising, 'domains', return_value=terms):
                compiled, _ = advertising.build_ads({'category-ads-all': b''}, [])
            self.assertEqual(curated_rows(compiled), accepted)

    def test_shared_iqiyi_images_do_not_excuse_other_ads_or_threats(self):
        from routing_rules.security.ad_guards import regions
        from routing_rules.security.guard_evidence import inventory

        target = 'static-s.iqiyi.com'
        self.assertIn('policies/asset-evidence.json#www.iqiyi.com', inventory()[target]['evidence'])
        forbidden = {'ad.' + target, 'ad.iqiyi.com', 'cm.bilibili.com'}
        other_ads = {('domain', h) for h in forbidden}
        for group in ('ads', 'ads-cn-extra'):
            with self.subTest(group=group):
                self.assertEqual(filter_ads(other_ads | {('domain', target)}, group), other_ads)
                with self.assertRaises(ValueError):
                    filter_ads({('domain_suffix', 'iqiyi.com')}, group)
        protected = regions()
        self.assertIn(target, protected['cn'])
        self.assertTrue(forbidden.isdisjoint(protected['cn']))
        for threat in [('domain', target), ('domain_suffix', 'iqiyi.com')]:
            self.assertNotIn(target, eligible([threat], protected)['cn'])

    def test_reviewed_hosts_stay_exact_in_every_ad_layer(self):
        names = set(BILI_ROLES)
        explicit = 'ads.dataflow.biliapi.com'
        raw = {('domain_suffix', h) for h in names | {explicit}}
        expected = bili_rows() | {('domain_suffix', explicit)}
        for key in ('ads', 'ads-cn-extra'):
            with self.subTest(group=key):
                self.assertEqual(filter_ads(raw, key), expected)
                with self.assertRaises(ValueError):
                    filter_ads({('domain_suffix', 'biliapi.com')}, key)
        for key in ('global-pro', 'global-pro-plus', 'cn-app-lite', 'popup', 'native-apple'):
            with self.subTest(group=key):
                self.assertEqual(feed(key, names | {explicit}), expected)
                with self.assertRaises(ValueError):
                    feed(key, {'biliapi.com'})
        # Independent threat intelligence keeps the source's original scope.
        for key in ('threat-mini', 'threat-medium', 'fraud'):
            self.assertEqual(feed(key, names), {('domain_suffix', h) for h in names})

    def test_combined_preserves_exact_ad_and_independent_threat_scopes(self):
        sources = {
            'global-pro': ['dataflow.biliapi.com', 'iproyal.com', 'sample.org'],
            'cn-app-lite': ['dataflow.biliapi.com', 'apm-misaka.biliapi.net', 'cms.iproyal.com'],
            'threat-mini': ['apm-misaka.biliapi.net', 'risk.iproyal.com', 'risk.sample.org'],
        }
        with TemporaryDirectory() as directory:
            root = Path(directory)
            specs = []
            for key, names in sources.items():
                spec = {**SPECS[key], 'count': len(names)}
                specs.append(spec)
                path = root / spec['origin'] / spec['file']
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(''.join('||' + h + '^\n' for h in names), encoding='utf8')
            with patch.object(protection, 'LOCK', {'blocklists': specs}):
                packs = {k: rows for k, rows, _ in protection.block_sets(root, NoServiceOverlap())}
        summarize((k, 'names', rows) for k, rows in packs.items())
        combined = packs['balanced-combined']
        self.assertIn(('domain', 'dataflow.biliapi.com'), combined)
        self.assertNotIn(('domain', 'apm-misaka.biliapi.net'), combined)
        threats = packs['threat-mini']
        guards = eligible(threats, {'world': {'cms.iproyal.com', 'risk.iproyal.com', 'docs.sample.org'}})
        self.assertEqual(guards['world'], {'cms.iproyal.com', 'docs.sample.org'})
        positive, _ = subtract(combined, guards['world'], threats)
        for rows in (combined, positive):
            hit = predicates(rows)
            for h in ('dataflow.biliapi.com', 'sub.apm-misaka.biliapi.net',
                      'risk.iproyal.com', 'sub.risk.iproyal.com', 'risk.sample.org'):
                self.assertTrue(hit(h), h)
            for h in ('sub.dataflow.biliapi.com', 'cms.iproyal.com', 'notiproyal.com'):
                self.assertFalse(hit(h), h)
        self.assertFalse(predicates(positive)('docs.sample.org'))

    def test_first_route_and_dns_keep_wechat_and_phishing_independent(self):
        matcher = Matcher(None, [])
        program = {'order': []}

        def add(key, rows, action, **conditions):
            matcher.cache[key, 'names'] = DomainSet(rows)
            dns = {'direct': 'adg', 'reject': 'reject', 'default': 'remote'}[action]
            program['order'].append(dict(id=key, part='names', outbound=action, dns=dns, **conditions))

        add('PfWechat', {(k, v) for k, v in wechat() if k.startswith('domain')}, 'direct')
        # Synthetic collisions only. WeChat remains first, and an advertising
        # exception must never neutralize an independent phishing decision.
        spec = {**SPECS['phishing-active'], 'count': 2, 'exceptions': {'count': 1}}
        phishing, _ = protection.active_phishing(
            spec, ['iproyal.com', 'pay.weixin.qq.com'], ['unrelated.example.org'], NoServiceOverlap())
        add('phishing-active-001', phishing, 'reject')
        matcher.cache['ad-guard-world', 'names'] = DomainSet(
            {('domain', 'iproyal.com'), ('domain', 'docs.sentry.io')})
        add('balanced-combined-001', feed('global-pro', {'iproyal.com', 'dataflow.biliapi.com', 'sentry.io'}),
            'reject', exclude_ad_hosts={'ad-guard-world': 'ad-guard-world.srs'})
        add('ads-cn-extra', bili_rows(), 'reject')
        add('PfBilibili', {('domain_suffix', h) for h in ('bilibili.com', 'biliapi.com', 'biliapi.net')},
            'direct')
        add('PfWorld', {('domain_suffix', 'iproyal.com'), ('domain_suffix', 'sentry.io')}, 'default')
        cases = {
            'pay.weixin.qq.com': ('PfWechat', 'direct', 'adg'),
            'iproyal.com': ('phishing-active-001', 'reject', 'reject'),
            'cms.iproyal.com': ('PfWorld', 'proxy', 'remote'),
            'img.cms.iproyal.com': ('PfWorld', 'proxy', 'remote'),
            'docs.sentry.io': ('PfWorld', 'proxy', 'remote'),
            'sub.docs.sentry.io': ('balanced-combined-001', 'reject', 'reject'),
            'cm.bilibili.com': ('ads-cn-extra', 'reject', 'reject'),
            'dataflow.biliapi.com': ('balanced-combined-001', 'reject', 'reject'),
            'notcm.bilibili.com': ('PfBilibili', 'direct', 'adg'),
        }
        for h in ('passport.bilibili.com', 'pay.bilibili.com', 'api.bilibili.com',
                  *('video.' + name for name in BILI_ROLES)):
            cases[h] = ('PfBilibili', 'direct', 'adg')
        for host, (owner, route, dns) in cases.items():
            with self.subTest(host=host):
                self.assertEqual(matcher.evaluate(program, host=host), (owner, route))
                self.assertEqual(matcher.evaluate(program, host=host, dns=True), (owner, dns))

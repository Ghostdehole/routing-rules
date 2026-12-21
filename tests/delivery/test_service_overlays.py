"""Regional names shared by core rules and opt-in service packs."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from routing_rules.checks.route_dns_consistency import CHECKS, directions
from routing_rules.extensions.catalog import SERVICES
from routing_rules.extensions.policy import ORDER, client_templates, overlay
from routing_rules.mainland.policy import DomainSet
from routing_rules.policy.replay import Matcher
from routing_rules.policy.routing import render
from routing_rules.policy.scenarios import SCENES
from routing_rules.policy.slots import rule
from routing_rules.security.ad_guards import AD_PROFILES


class RegionalOverlays(unittest.TestCase):
    def test_broad_packs_do_not_take_over_specific_routes(self):
        # Keep the other slots disabled. Neither specific exception is an
        # extension here, so a competing optional pack cannot mask a regression.
        base = {'options': {'block_foreign_quic': True}, 'order': [],
                'final': 'default', 'dns_final': 'remote'}
        matcher = Matcher(None, [])
        for key, action, kind, host in (
                ('PfGoogleConnectivity', 'default', 'domain', 'clients3.google.com'),
                ('PfSteamDownloadCn', 'direct', 'domain', 'alibaba.cdn.steampipe.steamcontent.com'),
                ('PfSteamDownloadWorld', 'default', 'domain_suffix', 'steamcontent.com'),
                ('PfBilibiliIntl', 'default', 'domain_suffix', 'bilibili.tv'),
                ('PfIqiyiIntl', 'default', 'domain_suffix', 'international.iqiyi.com'),
                ('video-cn', 'direct', 'domain_suffix', 'iqiyi.com')):
            base['order'].append(rule(key, 'names', key+'.srs', action, base))
            matcher.cache[key, 'names'] = DomainSet([(kind, host)])
        groups = {k: {'part': 'names', 'policy': 'reject', 'choices': ['reject'], 'shards': []}
                  for k in ORDER}
        choices = {'cn-video': 'direct', 'games-steam-download': 'hy2'}
        for key, action in choices.items():
            name = key+'-001'
            shard = {'id': name, 'part': 'names', 'files': {'srs': {'path': name+'.srs'}}}
            groups[key].update(policy=SERVICES[key].get('policy', 'direct'), choices=[action], shards=[shard])
        matcher.cache['games-steam-download-001', 'names'] = matcher.cache['PfSteamDownloadWorld', 'names']
        matcher.cache['cn-video-001', 'names'] = DomainSet(
            ('domain_suffix', s) for s in SERVICES['cn-video']['suffix'])
        program = overlay(base, groups, choices)
        directions(render(program), program)
        for host, winner, route, dns, udp in (
                ('alibaba.cdn.steampipe.steamcontent.com', 'PfSteamDownloadCn', 'direct', 'adg', 'direct'),
                ('cache1-lax1.steamcontent.com', 'games-steam-download-001', 'proxy', 'remote', 'reject'),
                ('international.iqiyi.com', 'PfIqiyiIntl', 'proxy', 'remote', 'reject'),
                ('www.international.iqiyi.com', 'PfIqiyiIntl', 'proxy', 'remote', 'reject'),
                ('www.iqiyi.com', 'cn-video-001', 'direct', 'adg', 'direct'),
                ('notinternational.iqiyi.com', 'cn-video-001', 'direct', 'adg', 'direct'),
                ('international.iqiyi.com.example.invalid', 'Final', 'proxy', 'remote', 'proxy')):
            with self.subTest(host=host):
                self.assertEqual(matcher.evaluate(program, host=host), (winner, route))
                self.assertEqual(matcher.evaluate(program, host=host, dns=True), (winner, dns))
                self.assertEqual(matcher.evaluate(program, host=host, udp=True), (winner, udp))

    def test_manual_import_preserves_order_and_raw_matchers(self):
        expected = {'games-steam-download': ('PfSteamDownloadCn', 'PfSteamDownloadWorld', 'PROXY'),
                    'cn-video': ('PfIqiyiIntl', 'video-cn', 'DIRECT')}
        groups = {k: dict(part='names', policy='reject', choices=['reject'], shards=[]) for k in ORDER}
        for key, (_, _, action) in expected.items():
            name = key+'-001'
            shard = dict(id=name, part='names', files={'mrs': {'path': 'mrs/'+name+'.domain.mrs'}},
                         archive={'classical': {'path': 'classical/'+name+'.list'}})
            choices = ['default', 'hy2', 'direct'] if action=='PROXY' else ['direct']
            groups[key].update(policy=action.lower(), choices=choices, shards=[shard])
        guards = []
        for name in ('ad-guard-cn', 'ad-guard-world'):
            paths = {'sing-box': 'sing-box/'+name+'.json', 'srs': 'sing-box/'+name+'.srs',
                     'mrs': 'mrs/'+name+'.domain.mrs'}
            files = {k: dict(path=p, bytes=10, sha256=sha256(p.encode()).hexdigest()) for k,p in paths.items()}
            guards.append(dict(id=name, part='names', count=1, files=files))
        groups['balanced-combined'].update(ad_guard_for=sorted(AD_PROFILES), ad_guards=guards)
        with TemporaryDirectory() as temp:
            root = Path(temp)
            client_templates(root, groups)
            plan = json.loads((root/'selections.json').read_bytes())
            slots = {s['id']: s['before'] for s in plan['order']}
            self.assertIn('PfLocalDirect', (root/'examples/balanced-combined.conf').read_text(encoding='utf8'))
            for key, (after, before, action) in expected.items():
                lines = (root/'examples'/(key+'.conf')).read_text(encoding='utf8').splitlines()
                self.assertIn(f'after {after} and immediately before {before}', lines[1])
                self.assertIn('routing and DNS', lines[1])
                self.assertEqual(slots[key], before)
                self.assertEqual(lines[2:], [f'RULE-SET,classical/{key}-001.list,{action}'])
                self.assertEqual(plan['snippets'][key], lines[2:])

    def test_aliexpress_retains_regional_route(self):
        global_shop = next(g for g in SCENES['groups'] if g['id']=='shopping-global')
        self.assertNotIn('aliexpress.com', global_shop['suffix'])
        self.assertTrue({'amazon.com', 'ebay.com', 'shopify.com'} <= set(global_shop['suffix']))
        targets = {h: c['direction'] for c in CHECKS for h in c['hosts']}
        for host in ('aliexpress.com', 'www.aliexpress.com'):
            self.assertEqual(targets[host], 'direct')

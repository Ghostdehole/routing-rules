"""Cross-check the ordered exports, their independent subscriptions and policy variants."""
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from routing_rules.checks.subscriptions import verify_ordered_lists
from routing_rules.clients.feeds import client_group, compact, read, write
from routing_rules.clients.portable import BASE, generate
from routing_rules.clients.subscriptions import CLIENTS, surge_alternatives
from routing_rules.policy.replay import replay_programs
from routing_rules.policy.routing import STRICT_OPTIONS, policy, render
from routing_rules.policy.scenarios import public_dns_action
from tests.delivery.test_delivery import fixture


class DeliveredProfiles(unittest.TestCase):
    def test_replay_uses_delivered_profiles_and_distinct_ads_matrix(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            args = fixture()
            for source, target, opts in (('policy', 'sing-box', {}),
                                         ('strict-policy', 'strict', STRICT_OPTIONS)):
                program = policy(*args, options=opts)
                write(root / (source + '.json'), compact(program))
                write(root / (target + '.json'), compact(render(program)))
            matrix = replay_programs(root, *args)
            for key, strict, ads in (('default', False, False), ('strict', True, False),
                                     ('extra-ads', False, True), ('strict-extra-ads', True, True)):
                options = matrix[key]['options']
                self.assertEqual((options['block_foreign_quic'], options['reject_foreign_stun'],
                                  options['extra_ads']), (strict, strict, ads))
                self.assertEqual(any(r['id'] == 'ads-cn-extra' for r in matrix[key]['order']), ads)
            self.assertEqual(matrix['strict'], read(root / 'strict-policy.json'))
            write(root / 'strict.json', compact(render(matrix['strict-extra-ads'])))
            with self.assertRaisesRegex(ValueError, 'strict'):
                replay_programs(root, *args)
            write(root / 'strict-policy.json', compact(matrix['strict-extra-ads']))
            with self.assertRaisesRegex(ValueError, 'strict'):
                replay_programs(root, *args)

    def test_public_dns_profiles_include_names_ips_and_port_guard(self):
        for blocked in (True, False):
            profile = policy(*fixture(), options={'block_encrypted_dns': blocked})
            for key, unblocked in (('dns-public-cn', 'direct'), ('dns-public-world', 'default')):
                action = 'reject' if blocked else unblocked
                self.assertEqual(public_dns_action(key, blocked), action)
                rules = [r for r in profile['order'] if r['id'] == key]
                self.assertEqual([(r['part'], r['outbound']) for r in rules],
                                 [('names', action), ('ranges', action)])
                self.assertEqual(rules[0]['dns'], {'reject':'reject', 'direct':'adg', 'default':'remote'}[action])
            self.assertEqual(next(r['outbound'] for r in profile['order'] if r['id'] == 'dot-doq'),
                             'reject' if blocked else 'default')


class PortableLists(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = self.root = Path(temp.name)
        groups, order, subscriptions = [], [], []
        for key, action, entries in (
                ('dns-public-cn', 'reject', {('domain','doh.pub'), ('ipv4','223.5.5.5/32')}),
                ('dns-public-world', 'reject', {('domain','dns.google'), ('ipv4','8.8.8.8/32')}),
                ('game-mihoyo-cn', 'direct', {('domain','ys.mihoyo.com'), ('ipv4','192.0.2.3/32'),
                                              ('domain_regex',r'^.+-mihayo\.akamaized\.net$')}),
                ('World', 'default', {('domain_suffix','akamaized.net')})):
            files = client_group(root, key, entries, action)
            if any(k == 'ipv4' for k, _ in entries):
                files['srs-names'] = 'split/' + key + '.names.srs'
            groups.append(dict(id=key, outbound=action, files=files))
            for part in (('names', 'ranges') if 'srs-names' in files else ('names',)):
                order.append(dict(id=key, part=part, outbound=action, priority=len(order)+1))
            if key == 'game-mihoyo-cn':
                path = 'surge/' + key + '.list'
                write(root / path, 'DOMAIN,ys.mihoyo.com\nDOMAIN-WILDCARD,?*-mihayo.akamaized.net\n'
                      'IP-CIDR,192.0.2.3/32\n')
            else:
                path = files['classical']
            subscriptions.append(dict(id=key, action=action, files=[path]))
        write(root / 'policy.json', compact({'order': order}))
        generate(root, groups, {'order': order}, {})
        for client in CLIENTS:
            rows = subscriptions
            if client == 'quantumult-x':
                rows = [dict(r, files=['quantumult-x/' + r['id'] + '.list']) for r in subscriptions]
            write(root / 'subscriptions' / (client + '.json'), compact({'groups':rows}))

    def test_surge_first_hit_and_mixed_address_split(self):
        verify_ordered_lists(self.root)
        text = (self.root / 'surge/rules.conf').read_text()
        def winner(host):
            for row in text.splitlines():
                if not row.startswith('RULE-SET,'):
                    continue
                _, url, action, *_ = row.split(',')
                for line in (self.root / url.removeprefix(BASE)).read_text().splitlines():
                    kind, value = line.split(',', 1)
                    pattern = re.escape(value).replace(r'\?', '.').replace(r'\*', '.*')
                    if ((kind == 'DOMAIN' and host == value) or
                            (kind == 'DOMAIN-SUFFIX' and (host == value or host.endswith('.'+value))) or
                            (kind == 'DOMAIN-WILDCARD' and re.fullmatch(pattern,host))):
                        return action
            return 'PROXY'
        for name in ('a-mihayo.akamaized.net','b.a-mihayo.akamaized.net'):
            self.assertEqual(winner(name), 'DIRECT')
        for name in ('-mihayo.akamaized.net','a-mihayo.akamaized.net.invalid','akamaized.net'):
            self.assertEqual(winner(name), 'PROXY')
        self.assertNotIn('.surge.list', (self.root / 'shadowrocket/rules.conf').read_text())
        self.assertNotIn('IP-CIDR', (self.root / 'portable/game-mihoyo-cn.names.surge.list').read_text())
        self.assertIn('game-mihoyo-cn.ranges.list,DIRECT,no-resolve', text)
        self.assertFalse(surge_alternatives([{'kind':'domain','value':r'^.+-mihayo\.akamaized\.net$'}])[0])
        write(self.root / 'surge/rules.conf', text.replace('.surge.list', '.list'))
        with self.assertRaisesRegex(ValueError, 'Surge'):
            verify_ordered_lists(self.root)

    def test_single_group_dns_and_ordered_template_cannot_diverge(self):
        for filename in ('quantumult-x/dns-public-world.list','portable/dns-public-world.names.qx.list',
                         'quantumult-x/rules.conf'):
            with self.subTest(filename=filename):
                path = self.root / filename
                old = path.read_text()
                self.assertIn('reject', old)
                write(path, old.replace('reject','proxy'))
                with self.assertRaisesRegex(ValueError, 'DNS'):
                    verify_ordered_lists(self.root)
                write(path, old)
        target = self.root / 'subscriptions/sing-box.json'
        write(target, target.read_text().replace('"reject"','"default"'))
        with self.assertRaisesRegex(ValueError, 'recommendation'):
            verify_ordered_lists(self.root)

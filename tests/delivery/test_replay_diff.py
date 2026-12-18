import unittest
from collections import Counter
from unittest.mock import Mock

from routing_rules.delivery.replay_diff import decisions, delta, platform_samples


def sample(group='web', action='proxy', test='platform', profile='default', **query):
    return dict(profile=profile, test=test, query=dict(host='example.org', **query),
                actual=action, expected=action, winner=group)


def snapshot(*rows):
    counts = dict(schema=2, tested=len(rows), wechat=0, by_profile=dict(Counter(r['profile'] for r in rows)))
    return dict(counts, cases=list(rows)), {'regression': counts}


class ReplayComparison(unittest.TestCase):
    def test_unchanged_override_is_not_a_new_rejection(self):
        src = Mock()
        src.choose.return_value = ('network', 'default')
        rec, stats = snapshot(sample('doh', 'reject'))
        changed, offsets = platform_samples(src, src, rec)
        self.assertFalse(changed)
        self.assertEqual(offsets[0]['effective'], ('doh', 'reject'))
        old = decisions(rec, stats)
        self.assertFalse(delta(old, old)['changed'])

    def test_group_move_is_separate_from_effective_action(self):
        a, b = Mock(), Mock()
        a.choose.return_value = ('parent', 'direct')
        b.choose.return_value = ('child', 'direct')
        rec, _ = snapshot(sample('child', 'direct'))
        changed, offsets = platform_samples(a, b, rec)
        self.assertEqual(changed[0]['previous'], ('parent', 'direct'))
        self.assertFalse(offsets)
        event = delta(decisions(*snapshot(sample('parent', 'direct'))),
                      decisions(*snapshot(sample('child', 'direct'))))
        self.assertEqual(len(event['changed']), 1)
        self.assertEqual(event['action_changes'], 0)

    def test_query_profile_and_full_transport_are_preserved(self):
        before = decisions(*snapshot(sample(), sample(test='duplicate'),
                                     sample('remote', 'remote', 'dns', dns=True),
                                     sample(udp=True), sample(profile='strict', udp=True),
                                     sample(port=3478, udp=True), sample(ip='192.0.2.2')))
        after = decisions(*snapshot(sample(), sample('remote', 'remote', 'dns', dns=True),
                                    sample(udp=True), sample('quic', 'reject', profile='strict', udp=True),
                                    sample(udp=True, port=3478), sample(ip='192.0.2.3')))
        event = delta(before, after)
        self.assertEqual((event['compared'], event['dns_compared'], event['action_changes']), (5, 1, 1))
        self.assertEqual(event['changed'][0]['profile'], 'strict')
        self.assertEqual(event['added'][0]['query']['ip'], '192.0.2.3')
        self.assertEqual(event['removed'][0]['query']['ip'], '192.0.2.2')

    def test_do_not_merge_contradictory_or_unverified_cases(self):
        for rows in [(sample(), sample('other', 'direct')), (sample(dns=True),),
                     (sample(udp=1),), (dict(sample(), expected='direct'),)]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                decisions(*snapshot(*rows))

    def test_require_matching_coverage(self):
        rec, stats = snapshot(sample())
        for damaged in (dict(rec, tested=2), dict(rec, cases=[]), dict(rec, by_profile={'strict': 1})):
            with self.assertRaises(ValueError):
                decisions(damaged, stats)

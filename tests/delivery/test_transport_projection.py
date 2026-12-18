"""Mutation tests for the rules that hostname-only replay cannot observe."""
from copy import deepcopy
from itertools import product
import unittest

from routing_rules.checks.route_dns_consistency import directions
from routing_rules.policy.routing import policy, render
from tests.delivery.test_delivery import fixture


class TransportProjection(unittest.TestCase):
    def test_transport_matrix(self):
        switches=('reject_foreign_stun','block_encrypted_dns','block_foreign_quic','firefox_canary')
        for values in product((False,True),repeat=len(switches)):
            options=dict(zip(switches,values))
            with self.subTest(**options):
                p=policy(*fixture(),options=options)
                directions(render(p),p)

    def test_deleted_misplaced_or_weakened_predicates(self):
        for strict in (False,True):
            p=policy(*fixture(),options={'reject_foreign_stun':strict,'block_foreign_quic':True})
            base=render(p)
            for key,value in [('protocol','stun'),('port',443)]:
                i=next(i for i,r in enumerate(base['route']['rules']) if r.get(key)==value)
                for mutation in ('remove','duplicate','before-wechat','after-fallback','action','invert'):
                    with self.subTest(strict=strict,predicate=key,mutation=mutation):
                        cfg=deepcopy(base)
                        rows=cfg['route']['rules']
                        if mutation=='remove':
                            rows.pop(i)
                        elif mutation=='duplicate':
                            rows.insert(i,deepcopy(rows[i]))
                        elif mutation=='before-wechat':
                            rows.insert(2,rows.pop(i))
                        elif mutation=='after-fallback':
                            rows.append(rows.pop(i))
                        elif mutation=='action':
                            if rows[i]['action']=='reject':
                                rows[i].update(action='route',outbound='proxy')
                            else:
                                rows[i].pop('outbound')
                                rows[i]['action']='reject'
                        else:
                            rows[i]['invert']=True
                        with self.assertRaises(ValueError):
                            directions(cfg,p)

    def test_synchronized_policy_and_json_mutations(self):
        base=policy(*fixture())
        for key,mutation in [
            ('stun-protocol',{'outbound':'reject'}),
            ('stun-turn-ports',{'outbound':'direct'}),
            ('dot-doq',{'file':'stun.srs'}),
            ('PfWechat',{'reject_udp443':True}),
            ('PfAdsSafe',{'outbound':'direct','dns':'adg'}),
        ]:
            with self.subTest(key=key):
                p=deepcopy(base)
                next(r for r in p['order'] if r['id']==key).update(mutation)
                with self.assertRaises(ValueError):
                    directions(render(p),p)
        p=deepcopy(base)
        p['order']=[r for r in p['order'] if r['part']!='protocol']
        with self.assertRaises(ValueError):
            directions(render(p),p)
        p=policy(*fixture(),options={'block_foreign_quic':True})
        next(r for r in p['order'] if r['id']=='PfYoutube').pop('reject_udp443')
        with self.assertRaisesRegex(ValueError,'QUIC predicate'):
            directions(render(p),p)

    def test_locked_choices_cannot_be_silently_removed(self):
        for key in ('PfWechat','rtc-cn','local-net','PfLocalDirect','education-direct',
                    'PfEducationBistu','PfEducationChaoxing'):
            with self.subTest(key=key),self.assertRaisesRegex(ValueError,'protected service'):
                policy(*fixture(),overrides={key:'inherit'})
        for choice in ('direct','default','hy2'):
            with self.subTest(choice=choice),self.assertRaises(ValueError):
                policy(*fixture(),overrides={'PfAdsSafe':choice})

    def test_reject_is_a_terminal_action_not_a_server_or_exit(self):
        p=policy(*fixture())
        for section in ('route','dns'):
            cfg=render(p)
            row=next(r for r in cfg[section]['rules'] if 'PfAdsSafe-names' in r.get('rule_set',[]))
            row.pop('rcode',None)
            row['action']='route'
            row['server' if section=='dns' else 'outbound']='reject'
            with self.subTest(section=section),self.assertRaises(ValueError):
                directions(cfg,p)

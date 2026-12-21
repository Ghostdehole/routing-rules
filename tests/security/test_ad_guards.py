"""Positive and negative witnesses for exact ad guards and local media controls."""
from copy import deepcopy
from hashlib import sha256
import unittest

from routing_rules.security.ad_guards import AD_PROFILES, BILI_ROLES, REGIONS, TAG_PREFIX, eligible, regions, validate, bili_rows
from routing_rules.clients.feeds import read
from routing_rules.checks.route_dns_consistency import directions
from routing_rules.policy.routing import render
from routing_rules.policy.slots import activate
from routing_rules.extensions.policy import ORDER, overlay, slot_overrides
from routing_rules.core.sources import ROOT
from routing_rules.security.web_access import filter_ads


class AdGuards(unittest.TestCase):
    def test_no_suffix_or_free_pass(self):
        source=read(ROOT/'policies/ad-guards.json')
        for v in ('*.bilibili.com','.bilibili.com','bili*','a-.cn','1.2.3.4','com.cn',
                  'cloudfront.net','cm.bilibili.com','www.bilibili.com','dns.google'):
            d=deepcopy(source)
            d['world']['iproyal'].append(v)
            with self.subTest(host=v), self.assertRaises(ValueError):
                validate(d)
        self.assertEqual(regions()['world'].intersection({'iproyal.com','www.iproyal.com',
                         'different.iproyal.com'}),{'iproyal.com','www.iproyal.com'})
        self.assertTrue(regions()['cn'].isdisjoint(regions()['world']))

    def test_security_wins(self):
        self.assertFalse(AD_PROFILES.intersection({'phishing-active','threat-mini','threat-medium',
            'bypass-strict','fraud','badware-hoster','doh-names'}))
        direct={'cn':{'login.test.cn','www.test.cn'},'world':{'www.test.org','www.foo.test.org'}}
        self.assertEqual(eligible({('domain','login.test.cn'),('domain_suffix','test.org')},direct),
                         {'cn':{'www.test.cn'},'world':set()})
        self.assertEqual(eligible({('domain','test.org')},direct),direct)
        with self.assertRaises(ValueError):
            eligible({('domain_keyword','test.org')},direct)

    def test_bilibili_and_mixed_hosts(self):
        negative=bili_rows()
        self.assertTrue(negative)
        self.assertEqual({k for k,h in negative},{'domain'})
        self.assertIn(('domain','cm.bilibili.com'),negative)
        self.assertFalse(set(BILI_ROLES)&regions()['cn'])
        self.assertEqual(filter_ads(negative|{('domain','iproyal.com'),('domain','www.bilibili.com')},
                                    'ads-cn-extra'),negative)
        with self.assertRaises(ValueError):
            filter_ads({('domain_suffix','bilibili.com')},'ads')
        for d in ('api.bilibili.com','passport.bilibili.com','pay.bilibili.com','data.bilibili.com'):
            self.assertIn(d,regions()['cn'])
        data=read(ROOT/'policies/bilibili-ads.json')
        data['hosts'][0]['references']=data['hosts'][0]['references'][:1]
        with self.assertRaises(ValueError):
            bili_rows(data)

    def test_guard_on_both_projections_or_fail(self):
        refs={TAG_PREFIX+k:'extensions/sing-box/'+TAG_PREFIX+k+'.srs' for k in REGIONS}
        row={'id':'balanced-combined-001','part':'names','dns':'reject','outbound':'reject',
             'file':'ads.srs','exclude_ad_hosts':refs}
        p={'order':[dict(row,id='phishing-active-001',file='phishing.srs'),row],
           'dns_final':'remote','final':'default'}
        del p['order'][0]['exclude_ad_hosts']
        cfg=render(p)
        directions(cfg,p)
        for key,i in [('route',3),('dns',1)]:
            bad=deepcopy(cfg)
            bad[key]['rules'][i]['rules'][1]['invert']=False
            with self.assertRaises(ValueError):
                directions(bad,p)
            bad=deepcopy(cfg)
            bad[key]['rules'][i]={'rule_set':['balanced-combined-001-names'],'action':'reject'}
            with self.assertRaises(ValueError):
                directions(bad,p)
        p['order'][0]['exclude_ad_hosts']=refs
        with self.assertRaises(ValueError):
            directions(render(p),p)

    def test_first_match_order_is_verified_even_if_dns_and_route_both_move(self):
        def entry(key,mode='reject'):
            return {'id':key,'outbound':mode,'part':'names','file':key+'.srs',
                    'dns':{'reject':'reject','direct':'adg'}[mode]}
        guard=entry('global-pro-001')
        guard['exclude_ad_hosts']={TAG_PREFIX+k:TAG_PREFIX+k+'.srs' for k in REGIONS}
        rows=[entry('PfWechat','direct'),entry('PfOptQihooHome'),entry('threat-mini-001'),guard,
              entry('ads-cn-extra'),entry('PfAdsSafe'),entry('PfDomainsCn','direct')]
        p={'order':rows,'dns_final':'remote','final':'default'}
        directions(render(p),p)
        for i in range(len(rows)-1):
            moved=deepcopy(p)
            moved['order'][i:i+2]=reversed(moved['order'][i:i+2])
            with self.subTest(earlier=rows[i]['id']),self.assertRaisesRegex(ValueError,'precedence'):
                directions(render(moved),moved)
        for k in ('ad-guard-cn','ad-guard-world'):
            bad={**p,'order':[entry(k,'direct'),*rows]}
            with self.assertRaises(ValueError):
                directions(render(bad),bad)
        for field in ('route','dns'):
            cfg=render(p)
            i=2 if field=='route' else 0
            rules=cfg[field]['rules']
            rules[i],rules[i+1]=rules[i+1],rules[i]
            with self.assertRaises(ValueError):
                directions(cfg,p)

    def test_slot_and_overlay_order_with_and_without_preinstalled_extra_ads(self):
        groups={}
        for k in ORDER:
            groups[k]={'part':'names','policy':'reject','family':'filter','choices':['reject'],
                       'shards':[{'id':k+'-001','part':'names','files':{'srs':{'path':k+'.srs'}}}]}
        guards=[]
        for region in REGIONS:
            key=TAG_PREFIX+region
            files={fmt:{'path':path,'bytes':1,'sha256':sha256(path.encode()).hexdigest()}
                   for fmt,path in [('srs','sing-box/'+key+'.srs'),('sing-box','sing-box/'+key+'.json'),
                                    ('mrs','mrs/'+key+'.domain.mrs')]}
            guards.append({'id':key,'part':'names','count':1,'files':files})
        groups['balanced-combined'].update(ad_guards=guards,ad_guard_for=sorted(AD_PROFILES))
        picks=dict.fromkeys(('global-pro','phishing-active','threat-mini'),'reject')
        choices={'ads-cn-extra':'reject','PfOptQihooHome':'reject'}
        slots=[{'id':key,'before':'PfAdsSafe','file':key+'.srs','part':'names','choices':['reject']}
               for key in choices]
        expected=['PfOptQihooHome','phishing-active-001','threat-mini-001','global-pro-001',
                  'ads-cn-extra','PfAdsSafe']
        for extra in (False,True):
            p={'dns_final':'remote','final':'default','optional_slots':slots,
               'options':{'block_foreign_quic':False},'order':[
                   {'id':'PfAdsSafe','file':'ads.srs','part':'names','outbound':'reject','dns':'reject'}]}
            if extra:
                p=activate(p,{'ads-cn-extra':'reject'})
            simple=activate(p,choices)
            self.assertEqual([r['id'] for r in simple['order']],[expected[0],*expected[-2:]])
            for selected in (picks,dict(reversed(picks.items()))):
                m=overlay(p,groups,selected)
                active=activate(slot_overrides(m,groups,selected,choices),choices)
                self.assertEqual([r['id'] for r in active['order']],expected)
                directions(render(active),active)
        for invalid in (None,[],guards[:1],guards[::-1],guards*2):
            broken=deepcopy(groups)
            if invalid is None:
                del broken['balanced-combined']['ad_guards']
            else:
                broken['balanced-combined']['ad_guards']=invalid
            for key in AD_PROFILES:
                with self.subTest(consumer=key,case=invalid),self.assertRaises(ValueError):
                    overlay(p,broken,{key:'reject'})
        for field,value in [('path','sing-box/wrong.srs'),('bytes',0),('sha256','broken')]:
            broken=deepcopy(groups)
            broken['balanced-combined']['ad_guards'][0]['files']['srs'][field]=value
            with self.assertRaises(ValueError):
                overlay(p,broken,picks)

    def test_browser_filters_are_host_and_path_limited(self):
        rules=(ROOT/'templates/bilibili.ubo.txt').read_text(encoding='utf8').splitlines()
        self.assertGreaterEqual(sum('##' in row for row in rules),6)
        for r in rules:
            if not r or r.startswith('!') or '##' in r:
                continue
            self.assertIn('domain=bilibili.com',r)
            self.assertTrue(r.startswith(('||cm.bilibili.com/cm/','||api.bilibili.com/x/v2/dm/ad^')))

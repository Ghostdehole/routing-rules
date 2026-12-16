"""Positive and negative witnesses for exact ad guards and local media controls."""
from copy import deepcopy
import unittest

from routing_rules.security.ad_guards import AD_PROFILES, BILI_ROLES, REGIONS, TAG_PREFIX, eligible, regions, validate, bili_rows
from routing_rules.clients.feeds import read
from routing_rules.checks.route_dns_consistency import directions
from routing_rules.policy.routing import render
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
        for suffix in ('iproyal.com','bilibili.com'):
            with self.assertRaises(ValueError):
                filter_ads({('domain_suffix',suffix)},'ads')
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
        p={'order':[row,dict(row,id='phishing-active-001',file='phishing.srs')],
           'dns_final':'remote','final':'default'}
        del p['order'][1]['exclude_ad_hosts']
        cfg=render(p)
        directions(cfg,p)
        for key,i in [('route',2),('dns',0)]:
            bad=deepcopy(cfg)
            bad[key]['rules'][i]['rules'][1]['invert']=False
            with self.assertRaises(ValueError):
                directions(bad,p)
            bad=deepcopy(cfg)
            bad[key]['rules'][i]={'rule_set':['balanced-combined-001-names'],'action':'reject'}
            with self.assertRaises(ValueError):
                directions(bad,p)
        p['order'][1]['exclude_ad_hosts']=refs
        with self.assertRaises(ValueError):
            directions(render(p),p)

    def test_browser_filters_are_host_and_path_limited(self):
        rules=(ROOT/'templates/bilibili.ubo.txt').read_text(encoding='utf8').splitlines()
        self.assertGreaterEqual(sum('##' in row for row in rules),6)
        for r in rules:
            if not r or r.startswith('!') or '##' in r:
                continue
            self.assertIn('domain=bilibili.com',r)
            self.assertTrue(r.startswith(('||cm.bilibili.com/cm/','||api.bilibili.com/x/v2/dm/ad^')))

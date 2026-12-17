"""The exception must survive all advertising formats, never the threat union."""
from copy import deepcopy
from unittest import TestCase

from routing_rules.clients.feeds import read
from routing_rules.core.sources import ROOT
from routing_rules.extensions.protection import parse_list, minimal_hosts
from routing_rules.security.ad_guards import ad_suffixes, suffix_match, validate_suffixes
from routing_rules.security.ad_review import predicates
from routing_rules.security.web_access import filter_ads


class IgnoreNone:
    @staticmethod
    def overlaps(host):
        return False


class Suffixes(TestCase):
    def test_same_dns_tree_only(self):
        self.assertIn('iproyal.com',ad_suffixes())
        for h in ('iproyal.com','cms.iproyal.com','api.iproyal.com','IMG.CMS.IPRoyal.Com.'):
            self.assertTrue(suffix_match(h), h)
        for h in ('notiproyal.com','iproyal.com.example.org','iproyal.net','cm.bilibili.com'):
            self.assertFalse(suffix_match(h), h)
        for g in ('ads','ads-cn-extra'):
            keep={('domain','cm.bilibili.com'),('domain_suffix','notiproyal.com'),
                  ('domain','iproyal.com.example.org')}
            self.assertEqual(filter_ads(keep|{('domain_suffix','iproyal.com'),
                              ('domain_suffix','cdn.iproyal.com'),('domain','cms.iproyal.com')},g), keep)

    def test_only_reviewed_suffixes(self):
        doc=read(ROOT/'policies/ad-suffixes.json')
        for h in ('com','*.iproyal.com','github.io','bilibili.com','iproyal.com.evil.org'):
            d=deepcopy(doc)
            d['domain_suffix'][0]['name']=h
            with self.assertRaises(ValueError):
                validate_suffixes(d)
        d=deepcopy(doc)
        d['domain_suffix'].append(d['domain_suffix'][0])
        with self.assertRaises(ValueError):
            validate_suffixes(d)

    def test_subtract_before_threat_union(self):
        names=['iproyal.com','cms.iproyal.com','a.b.iproyal.com','notiproyal.com','iproyal.com.example.org']
        lines=['||'+h+'^' for h in names]
        def feed(key,records):
            return parse_list({'format':'abp','id':key,'count':len(records),'origin':'hagezi'},records,IgnoreNone())
        for key in ('global-pro','global-pro-plus','cn-app-lite','popup','native-apple'):
            filtered,counts=feed(key,lines)
            self.assertEqual(filtered,{('domain_suffix',h) for h in names[3:]})
            self.assertEqual(counts['ad_suffix_excluded'],3)
        for key in ('threat-mini','threat-medium','badware-hoster','fraud','bypass-strict','doh-names'):
            threat,counts=feed(key,['||compromised.iproyal.com^'])
            self.assertNotIn('ad_suffix_excluded',counts)
            merged=predicates(('domain_suffix',v) for v in minimal_hosts({h for _,h in filtered|threat}))
            self.assertTrue(merged('compromised.iproyal.com'))
            self.assertTrue(merged('www.compromised.iproyal.com'))
            self.assertFalse(merged('cms.iproyal.com'))
            self.assertTrue(merged('notiproyal.com'))

    def test_strict_pack_holds_only_reviewed_parent(self):
        spec={'id':'bypass-strict','file':'adblock/doh-vpn-proxy-bypass.txt',
              'origin':'hagezi','format':'abp','count':4}
        lines=['||iproyal.com^','||resolver.iproyal.com^','||notiproyal.com^','||iproyal.com.example.org^']
        rows,stats=parse_list(spec,lines,IgnoreNone())
        self.assertEqual(stats['review_held'],1)
        match=predicates(rows)
        for h in ('iproyal.com','cms.iproyal.com','cdn-apid.iproyal.com'):
            self.assertFalse(match(h))
        for h in ('resolver.iproyal.com','notiproyal.com','iproyal.com.example.org'):
            self.assertTrue(match(h))
        for change in ({'origin':'other'},{'file':'other.txt'},{'id':'doh-names'},{'id':'threat-mini'}):
            rows,stats=parse_list({**spec,**change},lines,IgnoreNone())
            self.assertTrue(predicates(rows)('cms.iproyal.com'))
            self.assertNotIn('review_held',stats)

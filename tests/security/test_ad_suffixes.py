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
    def test_guard_report_shows_inventory_headroom_before_threat_removals(self):
        from routing_rules.extensions.reports import guard_capacity
        inventory={i:{'region':'cn'} for i in range(2044)}
        inventory[2044]={'region':'world'}
        self.assertIn('国内 2,044 个，cn 片 2,044/2,048',guard_capacity(inventory))
        self.assertIn('海外 1 个，world 片 1/2,048',guard_capacity(inventory))
        self.assertIn('跨片存放 0 个，共余 2,051 个位置',guard_capacity(inventory))

    def test_packed_guards_never_lose_hosts_or_override_threats(self):
        from routing_rules.security.ad_guards import GUARD_LIMIT, pack_guards, eligible
        from routing_rules.extensions.reports import guard_capacity
        for src,dst in [('cn','world'), ('world','cn')]:
            large={f'entry{i:04}.example.org' for i in range(GUARD_LIMIT)}
            small={f'other{i:04}.example.org' for i in range(GUARD_LIMIT-1)}
            groups={src:large, dst:small}
            self.assertEqual(pack_guards(groups),groups)
            large.add('z.moved.example.org')
            packed=pack_guards(groups)
            self.assertNotIn('z.moved.example.org',small)
            self.assertEqual(packed[dst],small|{'z.moved.example.org'})
            self.assertEqual(len(packed[src]),GUARD_LIMIT)
            self.assertEqual(set.union(*packed.values()),large|small)
            self.assertEqual(packed,pack_guards({dst:sorted(small),src:sorted(large,reverse=True)}))
            safe=eligible([('domain_suffix','moved.example.org')],packed)
            self.assertEqual(safe[dst],small)
            report=guard_capacity({h:{'region':k} for k,v in groups.items() for h in v})
            self.assertIn('跨片存放 1 个，共余 0 个位置',report)
            with self.assertRaisesRegex(ValueError,'capacity'):
                pack_guards({src:large,dst:small|{'one.too.many'}})
            with self.assertRaisesRegex(ValueError,'Duplicate'):
                pack_guards({src:large,dst:{'z.moved.example.org'}})

    def test_extension_report_renders_the_same_approved_suffixes(self):
        from routing_rules.extensions.reports import format_report, previous

        groups={name:dict(count=1, stats={}, shards=[], srs_bytes=1, policy='reject')
                for name in ('phishing-active','badware-hoster','bypass-strict')}
        index=dict(groups=groups,core=dict(canonical_tag='test',feed_tag='test'),
                   ad_review=dict(checked_service_terms=1,corrected={'global-pro':[]},unverified=0))
        report=dict(summary=dict(packs=3,shards=3,max_bytes=dict(srs=1),ad_guards={},
                                 combined=dict(count=1,srs_bytes=1)), slots=[],extensions=[],
                    controls={},before={},profiles={},native={'sing-box':{}},specific_before_region=0,
                    coexisting_slots=0,telegram=dict(compared_direct_groups=[]),
                    filter_coverage=dict(domain_groups=0,raw_domains=0,distinct_domains=0,suffixes=0,
                                         exact=0,ip_groups=0,raw_prefixes=0,prefixes=0,
                                         addresses=0,union_conditions=0,groups={}))
        md=format_report(report,index,previous(groups,None))
        self.assertIn(f'{len(ad_suffixes())} 个经审核的广告例外后缀',md)
        for name in ad_suffixes():
            self.assertIn(f'`{name}`',md)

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

    def test_scope_cannot_be_inferred_from_one_host_or_parent(self):
        doc=read(ROOT/'policies/ad-suffixes.json')
        for key,value in [('source','https://docs.example.net/'),('region','world'),
                          ('witness','*.qq.com'),('name','meeting.qq.com'),('action','direct')]:
            d=deepcopy(doc)
            next(x for x in d['domain_suffix'] if x['name']=='sso.meeting.qq.com')[key]=value
            with self.subTest(change=key),self.assertRaises(ValueError):
                validate_suffixes(d)
        for host in ('metrics.mzstatic.com','ads.meeting.qq.com','apple.com','qq.com',
                     'metrics.apple.com','notify.bugsnag.com','delivery.mp.microsoft.com'):
            self.assertFalse(suffix_match(host))
        for key in ('ads','ads-cn-extra'):
            with self.assertRaises(ValueError):
                filter_ads({('domain_suffix','meeting.qq.com')},key)

    def test_all_scopes_are_label_bounded_and_only_applied_before_threat_union(self):
        for name in ad_suffixes():
            inside={name,'auth.'+name,'cdn.account.'+name}
            outside={'not'+name,name+'.example.org'}
            self.assertTrue(all(suffix_match(h.upper()+'.') for h in inside))
            self.assertFalse(any(map(suffix_match,outside)))
            expected={('domain_suffix',h) for h in outside}
            lines=['||'+h+'^' for h in sorted(inside|outside)]
            for key in ('ads','ads-cn-extra'):
                for kind in ('domain','domain_suffix'):
                    self.assertEqual(filter_ads(expected|{(kind,h) for h in inside},key),expected)
            for key in ('global-pro','global-pro-plus','cn-app-lite','native-apple','popup'):
                rows,_=parse_list({'format':'abp','id':key,'count':len(lines),'origin':'hagezi'},
                                   lines,IgnoreNone())
                self.assertEqual(rows,expected)
            for key in ('threat-mini','threat-medium','fraud','badware-hoster'):
                rows,_=parse_list({'format':'abp','id':key,'count':1,'origin':'hagezi'},
                                   ['||compromised.'+name+'^'],IgnoreNone())
                self.assertEqual(rows,{('domain_suffix','compromised.'+name)})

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

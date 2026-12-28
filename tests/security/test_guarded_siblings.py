"""Positive Plus exports may recover an existing denial, never create one."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from routing_rules.checks.ad_projection import check_loss_report, verify_pro_branches
from routing_rules.clients.feeds import compact, write
from routing_rules.clients.guarded import loss_rows, pro_branches, subtract
from routing_rules.security.ad_review import predicates


class GuardedSiblings(TestCase):
    def test_recover_only_pro_terms_below_the_removed_plus_suffix(self):
        with TemporaryDirectory() as folder:
            root=Path(folder)
            def shard(key,**terms):
                path='sing-box/'+key+'.json'
                write(root/path,compact({'version':3,'rules':[{k:v} for k,v in terms.items()]}))
                return {'files':{'sing-box':{'path':path}}}

            groups={
                'global-pro':{'shards':[
                    shard('global-pro-001',domain_suffix=['abrtp1.marketo.com','app.marketo.com',
                          'login.marketo.com','notmarketo.com','x.notmarketo.com','example.net']),
                    shard('global-pro-002',domain=['one.marketo.com','auth.login.marketo.com'],
                          domain_suffix=['auth.wosms.cn','unrelated.example.net'])]},
                'global-pro-plus':{'shards':[
                    shard('global-pro-plus-001',domain_suffix=['marketo.com','other.example.org']),
                    shard('global-pro-plus-002',domain_suffix=['wosms.cn'],domain=['example.net'])]}}
            hosts={'app.marketo.com','auth.login.marketo.com','msv6.wosms.cn','example.net'}
            branches=pro_branches(root,groups,hosts)
            self.assertEqual(set(branches),{'marketo.com','wosms.cn'})
            raw={('domain_suffix','marketo.com'),('domain_suffix','other.example.org')}
            exported,removed=subtract(raw,hosts,branches=branches)
            self.assertEqual(removed,{('domain_suffix','marketo.com')})
            self.assertEqual(exported,{('domain','marketo.com'),('domain','one.marketo.com'),
                ('domain_suffix','abrtp1.marketo.com'),('domain_suffix','other.example.org')})
            hit=predicates(exported)
            self.assertTrue(hit('child.abrtp1.marketo.com'))
            for h in hosts|{'child.one.marketo.com','auth.wosms.cn','other.marketo.com'}:
                self.assertIsNone(hit(h))
            self.assertEqual(subtract({('domain_suffix','wosms.cn'),('domain','example.net')},
                hosts,branches=branches)[0],{('domain','wosms.cn'),('domain_suffix','auth.wosms.cn')})
            # The unguarded input and all other profiles retain their old behavior.
            self.assertEqual(subtract(raw,set(),branches=branches)[0],raw)
            self.assertNotIn(('domain_suffix','abrtp1.marketo.com'),subtract(raw,hosts)[0])

    def test_loss_report_tracks_only_restored_terms_by_kind(self):
        raw={('domain_suffix','example.org'),('domain','www.example.org'),
             ('domain','a.example.org'),('domain_suffix','b.example.org')}
        source={(kind,name+'.example.org') for kind in ('domain','domain_suffix')
                for name in ('a','b','both','www')}
        source.update({('domain','one.example.org'),('domain_suffix','ads.www.example.org')})
        safe,removed=subtract(raw,{'www.example.org'},branches={'example.org':source})
        # A prior literal or suffix must not hide the other matcher of the same name.
        rows=list(loss_rows('part',raw,safe,removed))
        self.assertEqual(rows,[
            dict(shard='part',kind='domain',value='www.example.org',includes_children=False,
                 apex_retained=False,preserved_children=[]),
            dict(shard='part',kind='domain_suffix',value='example.org',includes_children=True,
                 apex_retained=True,preserved_children=['a.example.org','ads.www.example.org',
                                                        'both.example.org'],
                 preserved_exact_children=['b.example.org','both.example.org','one.example.org'])])
        changes={'part':(removed,safe-raw,{'example.org'})}
        check_loss_report(dict(removed=rows,suffix_losses=1),changes)
        widened=dict(rows[1],preserved_children=rows[1]['preserved_children']+['one.example.org'],
                     preserved_exact_children=['b.example.org','both.example.org'])
        with self.assertRaisesRegex(ValueError,'Advertising exception report'):
            check_loss_report(dict(removed=[rows[0],widened],suffix_losses=1),changes)
        hit=predicates(safe)
        self.assertTrue(hit('one.example.org'))
        self.assertIsNone(hit('child.one.example.org'))
        self.assertIsNone(hit('www.example.org'))

    def test_suffix_only_report_keeps_legacy_shape(self):
        raw={('domain_suffix','example.org')}
        branches={'example.org':{('domain_suffix','ads.example.org')}}
        safe,removed=subtract(raw,{'www.example.org'},branches=branches)
        self.assertEqual(list(loss_rows('part',raw,safe,removed)),[
            dict(shard='part',kind='domain_suffix',value='example.org',includes_children=True,
                 apex_retained=True,preserved_children=['ads.example.org'])])

    def test_declared_collector_and_threat_branches_survive(self):
        raw={('domain_suffix','bugsnag.com')}
        hosts={'docs.bugsnag.com'}
        threat={('domain_suffix','risk.bugsnag.com')}
        candidates={'bugsnag.com':{('domain_suffix','extra.bugsnag.com'),
                    ('domain_suffix','notify.bugsnag.com'),('domain_suffix','docs.bugsnag.com')}}
        result,_=subtract(raw,hosts,threat,branches=candidates)
        self.assertEqual(result,subtract(raw,hosts,threat)[0]|{('domain_suffix','extra.bugsnag.com')})
        for h in ('notify.bugsnag.com','risk.bugsnag.com','extra.bugsnag.com'):
            self.assertTrue(predicates(result)('child.'+h))
        self.assertIsNone(predicates(result)('docs.bugsnag.com'))

    def test_reject_unrelated_or_broadened_input(self):
        for term in [('domain_suffix','badexample.org'),('domain_suffix','example.org'),
                     ('domain_regex','x.example.org')]:
            with self.subTest(term=term), self.assertRaisesRegex(ValueError,'PRO child'):
                subtract({('domain_suffix','example.org')},{'www.example.org'},
                         branches={'example.org':{term}})

    def test_independent_audit_checks_shard_scope_guards_and_matcher_kind(self):
        hosts={'www.example.org','login.nested.example.org'}
        exact=('domain','one.example.org')
        suffix=('domain_suffix','a.example.org')
        previous=('domain_suffix','known.example.org')
        source={exact,suffix,previous,('domain_suffix','nested.example.org'),
                ('domain','www.example.org'),('domain_suffix','elsewhere.org')}
        def check(added):
            verify_pro_branches(iter(source),hosts,{'part':({'example.org'},added,added|{previous})})
        check({exact,suffix})
        for changed in [{exact},{suffix,('domain_suffix',exact[1])},
                        {exact,suffix,('domain','www.example.org')},
                        {exact,suffix,('domain_suffix','nested.example.org')},
                        {exact,suffix,('domain_suffix','elsewhere.org')},
                        {exact,suffix,('domain','invented.example.org')}]:
            with self.subTest(changed=changed), self.assertRaises(ValueError):
                check(changed)
        with self.assertRaises(ValueError):
            verify_pro_branches([suffix],hosts,{'a':({'example.org'},set(),set()),
                                                'b':({'other.org'},{suffix},{suffix})})

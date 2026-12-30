import unittest

from routing_rules.core.category_order import collection, mainland_only, order_children, sort_platforms


class PlatformOrder(unittest.TestCase):
    def test_github_follows_gemini_only_on_equal_weight_in_the_same_slot(self):
        positions = {'before_world': 0, 'before_proxyfront': 1}
        rows = [dict(id=key, position='before_proxyfront', rank=rank) for key, rank in (
            ('PfGithub', 3), ('PfGoogleGemini', 3), ('PfAppleDev', 3),
            ('PfSteam', 2), ('PfAzure', 4))]
        rows.append(dict(id='PfOverseasRegion', position='before_world', rank=5))
        sort_platforms(rows, positions)
        self.assertEqual([r['id'] for r in rows], [
            'PfOverseasRegion', 'PfSteam', 'PfAppleDev', 'PfGoogleGemini', 'PfGithub', 'PfAzure'])

    def test_blocked_domain_aggregates_are_not_individual_platforms(self):
        for tag in ('gfw', 'greatfire-analyzer', 'category-ai-cn', 'geolocation-!cn', 'tld-cn'):
            self.assertTrue(collection(tag), tag)
        for tag in ('greatfire', 'threads', 'huggingface', 'xai', 'googlefcm'):
            self.assertFalse(collection(tag), tag)

    def test_cn_attributes_survive_redundant_name_compaction(self):
        pki = {(3, 'ocsp.apple.com'), (3, 'crl.apple.com')}
        general = {(2, 'apple.com')}
        self.assertTrue(mainland_only(pki, pki, set(), general, set()))
        self.assertFalse(mainland_only(pki, {(3, 'ocsp.apple.com')}, set(), general, set()))
        self.assertFalse(mainland_only(pki, {(2, 'apple.com')}, set(), general, set()))
        self.assertFalse(mainland_only(pki, set(), set(), pki, pki))
        self.assertTrue(mainland_only(pki, set(), pki, set(), set()))

    def order(self, ids, graph, late=()):
        rows = [dict(id='Pf'+key, outbound='default' if key in ('Adobe','Parent') else 'inherit',
                     position='before_world' if key == 'Early' else 'before_proxyfront')
                for key in ids]
        index = {key:'Pf'+key for key in ids}
        index['Alias'] = 'PfAdobe'
        def includes(tag):
            for child in graph.get(tag, []):
                yield child.split('@')[0], child.split('@')[1:]
        return [r['id'][2:] for r in order_children(rows, index, includes, late)]

    def test_nested_compact_parent_and_coalesced_names(self):
        ids = ['Early','Adobe','Other','Parent','Activation','Osu','Login']
        graph = {'Adobe':['Alias','Activation'], 'Parent':['Osu','Activation'],
                 'Activation':['Login'], 'Other':['Activation@cn']}
        expected = ['Early','Login','Activation','Adobe','Other','Osu','Parent']
        self.assertEqual(self.order(ids, graph), expected)
        self.assertEqual(self.order(expected, graph), expected)

    def test_preserve_explicit_order_and_filtered_includes(self):
        ids = ['Early','Adobe','Other','Parent','Activation','Osu','Login']
        graph = {'Early':['Osu'], 'Adobe':['Activation@cn','Parent','Login','untracked']}
        self.assertEqual(self.order(ids, graph, ['PfLogin']), ids)

    def test_reject_duplicate_or_cyclic_input(self):
        with self.assertRaisesRegex(ValueError, 'Cyclic'):
            self.order(['One','Two'], {'One':['Two'],'Two':['One']})
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.order(['One','One'], {})

"""Offline regression for the single reviewed Ministry copy and its original ledger."""
from copy import deepcopy
from datetime import date
from hashlib import sha256
import json
import unittest
from unittest.mock import patch

from routing_rules.security import miit


TODAY = date(2026, 12, 30)
SUPERVISION = 'https://www.miit.gov.cn/jgsj/xgj/fwjd/art/2026/art_33ba2590eb024b3d886723feb6f22a2a.html'
PDF = '/cms_files/filemanager/1226211233/attach/202611/8f1e1fe2cdde4f19b9c7d5583814ff11.pdf'


def offline(*args, **kwargs):
    raise TimeoutError


def fingerprint(ledger):
    return sha256(miit.encode(ledger).encode('utf8')).hexdigest()


def rights_index(item):
    def index(url, family, get):
        if family != 'rights':
            raise TimeoutError
        return {miit.key(item): item}
    return index


class ReviewedMinistryCopy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.conflict, = json.loads(miit.BASE.with_name('discrepancies.json').read_bytes())
        cls.seed = miit.refresh(today=date(2026, 12, 29), get=offline)
        cls.eighth, = [n for n in cls.seed['notices'] if n['article'] == cls.conflict['primary']]
        cls.seed['pending'] = [dict(article=SUPERVISION, family='rights', date='2026-12-04',
                                    batches=[8], reason='replacement-needs-review')]
        # A later batch keeps the historical dispute separate from today's head check.
        cls.seed['notices'].append(dict(
            article='https://wap.miit.gov.cn/jgsj/xgj/fwjd/art/2026/art_' + '9' * 32 + '.html',
            attachment='https://wap.miit.gov.cn/cms_files/filemanager/123/attach/202612/' + '9' * 32 + '.pdf',
            date='2026-12-29', family='rights', batches=[9], sha256='9' * 64,
            rows=[dict(number=1, page=1, kind='rights', batch=9, product='app', issues=['privacy'])]))
        cls.seed['status']['rights'].update(last_verified='2026-12-26', mode='partial', added=1)

    def setUp(self):
        self.ledger = deepcopy(self.seed)
        self.review, = deepcopy(miit.COPY_REVIEWS)
        self.review['ledger_sha256'] = fingerprint(self.ledger)

    def pending(self):
        with patch.object(miit, 'COPY_REVIEWS', [self.review]):
            return miit.unresolved(self.ledger, miit.baseline(self.ledger, TODAY))

    def assert_unresolved(self):
        try:
            actual = self.pending()
        except ValueError:
            return
        self.assertEqual(actual, {miit.key(e): e for e in self.ledger['pending']})

    def test_production_decision_is_pinned_to_one_known_document_and_ledger(self):
        self.assertEqual(miit.COPY_REVIEWS, [dict(
            ledger_sha256='0eed0e13ccae6b832520ce215ed47f47fc0215f8765078ffae61ea37b4999113',
            primary=self.eighth['article'], article=SUPERVISION, attachment='https://www.miit.gov.cn' + PDF,
            sha256='b23434f462ab6004c92a700ee1ee007e0a4c40a7f7cae89f65d276d0c0fbbf58',
            family='rights', date='2026-12-04', batches=[8], count=34)])
        self.assertEqual(self.eighth['attachment'], 'https://wap.miit.gov.cn' + PDF)
        self.assertNotEqual(self.conflict['other_sha256'], self.eighth['sha256'])
        self.assertNotEqual(self.review['ledger_sha256'], miit.COPY_REVIEWS[0]['ledger_sha256'])
        # The actual receipt must not authorize this otherwise matching test fixture.
        result = miit.refresh(self.ledger, today=TODAY, get=offline)
        self.assertEqual(result['pending'], self.ledger['pending'])

    def test_review_preserves_rows_and_an_outage_does_not_advance_verification(self):
        self.assertEqual(self.pending(), {})
        with patch.object(miit, 'COPY_REVIEWS', [self.review]):
            result = miit.refresh(self.ledger, today=TODAY, get=offline)
        self.assertEqual(self.ledger, self.seed)
        self.assertEqual(result['pending'], [])
        self.assertEqual(result['notices'], self.seed['notices'])
        kept, = [r for r in result['notices'] if r['article'] == self.eighth['article']]
        self.assertEqual(kept['rows'][17]['number'], 18)
        self.assertNotIn('company', kept['rows'][17])
        self.assertEqual(miit.terminal(result), miit.terminal(self.seed))
        self.assertEqual(result['status']['rights']['mode'], 'retained')
        self.assertEqual(result['status']['rights']['last_verified'], '2026-12-26')

    def test_latest_batch_still_requires_its_own_fresh_check(self):
        latest = self.ledger['notices'][-1]
        item = {k: latest[k] for k in ('article', 'family', 'date', 'batches')}

        with (patch.object(miit, 'COPY_REVIEWS', [self.review]), patch.object(miit, 'latest', rights_index(item)),
              patch.object(miit, 'download', return_value=(
                  latest['attachment'], latest['sha256'], b'', len(latest['rows']))) as download):
            result = miit.refresh(self.ledger, today=TODAY, get=offline)
        download.assert_called_once_with(item, offline)
        self.assertEqual(result['pending'], [])
        self.assertEqual(result['status']['rights']['mode'], 'verified')
        self.assertEqual(result['status']['rights']['last_verified'], TODAY.isoformat())
        self.assertEqual(result['notices'], self.seed['notices'])

    def test_a_new_download_from_the_same_mirror_still_requires_review(self):
        # Make batch eight the index head so the refresh rechecks it after resolving the old record.
        self.ledger['notices'].pop()
        self.review['ledger_sha256'] = fingerprint(self.ledger)
        item = {k: v for k, v in self.ledger['pending'][0].items() if k != 'reason'}
        with (patch.object(miit, 'COPY_REVIEWS', [self.review]), patch.object(miit, 'latest', rights_index(item)),
              patch.object(miit, 'download', return_value=(
                  self.review['attachment'], self.review['sha256'], b'', self.review['count'])) as download):
            result = miit.refresh(self.ledger, today=TODAY, get=offline)
        download.assert_called_once_with(item, offline)
        self.assertEqual(result['pending'], self.seed['pending'])
        self.assertEqual(result['notices'], self.ledger['notices'])
        self.assertEqual(result['status']['rights']['mode'], 'retained')

    def test_identical_mirror_in_a_later_or_otherwise_different_ledger_stays_pending(self):
        for field in ('as_of', 'status', 'notices', 'pending'):
            with self.subTest(field=field):
                self.ledger = deepcopy(self.seed)
                if field == 'as_of':
                    self.ledger['as_of'] = TODAY.isoformat()
                elif field == 'status':
                    self.ledger['status']['fraud']['discovered'] += 1
                elif field == 'notices':
                    self.ledger['notices'][-1]['rows'][0]['version'] = '2'
                else:
                    self.ledger['pending'].append(dict(self.seed['pending'][0], batches=[7]))
                self.assert_unresolved()

    def test_wrong_pending_entry_even_with_an_updated_fixture_hash(self):
        for change in (dict(article=self.conflict['original']), dict(article=self.eighth['article']),
                       dict(date='2026-12-05'), dict(family='fraud', batches=[4]), dict(batches=[7]),
                       dict(reason='source-or-table-unavailable'), dict(reason='backlog')):
            with self.subTest(change=change):
                self.ledger['pending'] = [dict(self.seed['pending'][0], **change)]
                self.review['ledger_sha256'] = fingerprint(self.ledger)
                self.assert_unresolved()

    def test_damaged_historical_notice_is_not_a_new_maintainer_decision(self):
        # baseline() seeds this identity from reviewed.json. That must not silently
        # clear the old copy dispute when the incoming ledger no longer matches.
        for change in ('missing', 'digest', 'row-18'):
            with self.subTest(change=change):
                self.ledger = deepcopy(self.seed)
                notices = self.ledger['notices']
                prior, = [n for n in notices if n['article'] == self.eighth['article']]
                if change == 'missing':
                    notices.remove(prior)
                elif change == 'digest':
                    prior['sha256'] = self.conflict['other_sha256']
                else:
                    prior['rows'][17]['company'] = '测试主体'
                self.assert_unresolved()

    def test_duplicate_cannot_be_hidden_by_resolving_the_first_entry(self):
        self.ledger['pending'] *= 2
        self.review['ledger_sha256'] = fingerprint(self.ledger)
        with self.assertRaises(ValueError):
            self.pending()

    def test_insecure_pending_url_is_rejected_even_when_receipt_matches(self):
        article = SUPERVISION.replace('https:', 'http:')
        self.ledger['pending'][0]['article'] = article
        self.review.update(article=article, ledger_sha256=fingerprint(self.ledger))
        self.assert_unresolved()

    def test_bad_review_fields_and_other_pdf_never_match(self):
        original = self.review.copy()
        url = original['attachment']
        for key, wrong in (
            ('ledger_sha256', '0' * 64), ('primary', self.conflict['original']),
            ('article', self.conflict['original']), ('article', SUPERVISION.replace('https:', 'http:')),
            ('attachment', self.eighth['attachment']), ('attachment', self.conflict['other_pdf']),
            ('attachment', url.replace('https:', 'http:')), ('attachment', url + '?copy=1'),
            ('attachment', url.replace('/202611/', '/202610/')), ('sha256', self.conflict['other_sha256']),
            ('date', '2026-12-05'), ('family', 'fraud'), ('batches', [7]), ('batches', [8.0]),
            ('count', 33), ('count', 34.0),
        ):
            with self.subTest(field=key, value=wrong):
                self.review = {**original, key: wrong}
                self.assert_unresolved()
        for key in original:
            with self.subTest(missing=key):
                self.review = {k: v for k, v in original.items() if k != key}
                self.assert_unresolved()

import unittest
from datetime import date
from http.client import IncompleteRead
from pathlib import Path
from unittest.mock import patch
from tempfile import TemporaryDirectory
import copy
import json
from routing_rules.security import miit
from routing_rules.security.miit_source import latest, matches, trusted, CHANNELS, ARTICLE, ATTACHMENT, Reader
from routing_rules.security.miit_tables import facts
from routing_rules.clients.terminal import payload, audit_index

TODAY = date(2026,12,16)


def unavailable(*a, **kw):
    raise TimeoutError


def fake_row(n=1,name='应用',pkg='org.example.app'):
    return [str(n),name,'某某技术有限公司',pkg]


class Ministry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = miit.refresh(get=unavailable,today=TODAY)

    def test_primary_documents_and_conflict(self):
        data = self.data
        self.assertEqual(audit_index(data)['notice_rows'],dict(rights=524,fraud=129,disposition=25))
        self.assertEqual({(x['family'],x['date'][:4],n) for x in data['notices'] for n in x['batches']},
                         {('rights',year,n) for year in ('2025','2026') for n in range(1,9)} |
                         {('fraud','2026',n) for n in range(1,5)})
        self.assertEqual(len({x['sha256'] for x in data['notices']}),19)
        result = miit.terminal(data)
        self.assertEqual(len(result),36)
        self.assertTrue(set(result).isdisjoint(miit.RESERVED))
        recent = data['notices'][-1]
        self.assertEqual(recent['rows'][12]['store_id'],'6792501308')
        self.assertNotIn('android',recent['rows'][12])
        self.assertEqual(recent['rows'][15]['name'],'语达')
        self.assertEqual(recent['rows'][23]['name'],'飞鸽远程控制')
        self.assertEqual(recent['rows'][26+8]['android'],'com.best_collection.best_collection_im_mobile')
        self.assertTrue(set(result).isdisjoint(
            {r['android'] for r in recent['rows'] if r['kind']=='disposition'}))
        conflict, = json.loads(miit.BASE.with_name('discrepancies.json').read_bytes())
        notice, = [n for n in data['notices'] if n['date']==conflict['date']]
        self.assertEqual(conflict['primary'],notice['article'])
        self.assertNotIn('company',notice['rows'][17])
        self.assertNotEqual(notice['sha256'],conflict['other_sha256'])
        self.assertTrue(trusted(conflict['other_pdf'],ATTACHMENT))

    def test_layouts_and_gaps(self):
        entries = facts([[['序号','应用名称','主体','来源','版本','所涉问题'],
                         ['1','一','某某','应用','1.0','违规收集个人信息']],
                         [['','','科技有限公司','商店','','信息窗口点击乱跳转']]],'rights',[1])
        self.assertEqual(entries[0]['company'],'某某科技有限公司')
        self.assertEqual(entries[0]['issues'],['privacy','window-redirect'])
        start = ['序号','APP名称','所属企业','包名']
        self.assertRaises(ValueError,facts,[[start,fake_row(2)]],'fraud',[1])
        self.assertRaises(ValueError,facts,[[start,fake_row(pkg='a.example/cmd')]],'fraud',[1])
        self.assertRaises(ValueError,facts,[[start,fake_row()]],'fraud',[1,2])
        self.assertRaises(ValueError,facts,[[start,fake_row()]],'rights',[1])

    def test_aged_records_never_become_a_match_all(self):
        data = {**self.data,'as_of':'2028-01-01'}
        self.assertEqual(miit.terminal(data),[])
        self.assertEqual(json.loads(payload('package_name',[])['.json'])['rules'],[])
        self.assertEqual(payload('package_name',[])['.yaml'],'payload: []\n')
        bad = copy.deepcopy(self.data)
        bad['notices'][-1]['rows'][0]['android']='com.tencent.mm'
        self.assertNotIn('com.tencent.mm',miit.terminal(bad))
        bad['notices'][-1]['rows'][0]['domain']='example.org'
        self.assertRaises(ValueError,miit.terminal,bad)

    def test_source_restrictions(self):
        for s in ('http://www.miit.gov.cn/x','https://www.miit.gov.cn:443/x',
                  'https://www.miit.gov.cn.fake.example/file.pdf','https://localhost/a',
                  'https://www.miit.gov.cn/private','file:///tmp/file'):
            self.assertFalse(trusted(s,ARTICLE))
            self.assertRaises(ValueError,Reader(),s)
        self.assertRaises(ValueError,latest,CHANNELS['rights'][0],'rights',lambda *a,**kw:b'<html/>')

    def test_chinese_batches_and_combined_titles(self):
        for number, expected in (('十',[10]), ('十一',[11]), ('十二',[12]), ('二十',[20]),
                                 ('三十一',[31]), ('九十九',[99]), ('11',[11]),
                                 ('十一、十二',[11,12]), ('十一、第十二',[11,12]), ('十一批、第十二',[11,12]),
                                 ('十十',[]), ('一百',[]), ('0',[]), ('十一、十一',[])):
            title = f'关于涉诈情况突出APP的通报（2026年第{number}批，总第99批）'
            with self.subTest(number=number):
                self.assertEqual(matches('fraud',title),expected)
        page = ('<li><a title="关于侵害用户权益行为的APP通报（第十一批）" '
                f'href="{self.data["notices"][0]["article"]}">公告</a><span>2026-12-18</span></li>')
        result = latest(CHANNELS['rights'][0],'rights',lambda *a:page.encode())
        self.assertIn(('rights','2026',(11,)),result)

    @staticmethod
    def fraud_index(*entries):
        def read(url,family,get):
            if family!='fraud':
                raise TimeoutError
            return {miit.key(x):x for x in entries}
        return read

    def test_interrupted_index_and_attachment_retain_the_verified_baseline(self):
        def interrupted(*a, **kw):
            raise IncompleteRead(b'partial',100)
        today = date(2026,12,17)
        old = self.data['notices'][-1]
        item = {k:old[k] for k in ('article','date','family','batches')}
        result = miit.refresh(self.data,today=today,get=interrupted)
        self.assertEqual(result['notices'],self.data['notices'])
        self.assertEqual(result['status']['fraud']['mode'],'retained')
        with patch.object(miit,'latest',self.fraud_index(item)):
            with patch.object(miit,'download',interrupted):
                result = miit.refresh(self.data,today=today,get=unavailable)
            self.assertEqual(result['pending'][0]['reason'],'source-or-table-unavailable')
            self.assertEqual(result['status']['fraud']['last_verified'],'2026-12-16')
            count = sum(r['kind']=='fraud' for r in old['rows'])
            with patch.object(miit,'download',return_value=(old['attachment'],old['sha256'],b'',count)):
                recovered = miit.refresh(result,today=today,get=unavailable)
            self.assertEqual(recovered['pending'],[])
            self.assertEqual(recovered['status']['fraud']['mode'],'verified')
        reader = Reader()
        with patch.object(reader.opener,'open') as call:
            response = call.return_value.__enter__.return_value
            response.status, response.headers = 200, {'Content-Length':'100'}
            response.read.return_value = b'short'
            self.assertRaisesRegex(ValueError,'incomplete',reader,CHANNELS['fraud'][0])

    def test_unresolved_replacement_survives_outage_and_new_batch_until_reviewed(self):
        today = date(2026,12,17)
        old = self.data['notices'][-1]
        item = {k:old[k] for k in ('article','date','family','batches')}
        count = sum(r['kind']=='fraud' for r in old['rows'])
        def run(data):
            return miit.refresh(data,get=unavailable,today=today,
                                parse=lambda *a:facts([[['序号','APP名称','所属企业','包名'],fake_row()]],
                                                       'fraud',a[2]))
        with patch.object(miit,'latest',self.fraud_index(item)):
            for digest,declared in [(old['sha256'],999),('f'*64,count)]:
                with patch.object(miit,'download',return_value=(old['attachment'],digest,b'',declared)):
                    changed = run(self.data)
                self.assertEqual(changed['pending'][0]['reason'],'replacement-needs-review')
        with TemporaryDirectory() as folder:
            saved = Path(folder)/'records.json'
            saved.write_text(miit.encode(changed),encoding='utf8')
            restored = miit.records_at(saved)
            self.assertEqual(restored['pending'],changed['pending'])
            saved.write_text(miit.encode({**changed,'pending':changed['pending']*2}),encoding='utf8')
            with self.assertRaisesRegex(ValueError,'Duplicate pending'):
                miit.records_at(saved)
        outage = run(restored)
        self.assertEqual(outage['pending'],changed['pending'])
        with (patch.object(miit,'latest',self.fraud_index(item)),
              patch.object(miit,'download',return_value=(old['attachment'],old['sha256'],b'',count))):
            self.assertEqual(run(outage)['pending'],changed['pending'])
        newest = dict(item,date=today.isoformat(),batches=[5])
        with (patch.object(miit,'latest',self.fraud_index(newest)),
              patch.object(miit,'download',return_value=(old['attachment'],'e'*64,b'',1))):
            advanced = run(outage)
            self.assertEqual(advanced['status']['fraud']['mode'],'partial')
            self.assertEqual(advanced['pending'],changed['pending'])
            self.assertEqual(advanced['status']['fraud']['last_verified'],'2026-12-16')
        with TemporaryDirectory() as folder:
            updated = copy.deepcopy(self.data['notices'])
            updated[-1]['sha256'] = 'f'*64
            reviewed = Path(folder)/'reviewed.json'
            reviewed.write_text(json.dumps(updated),encoding='utf8')
            with patch.object(miit,'BASE',reviewed):
                self.assertEqual(run(advanced)['pending'],[])

    def test_missing_preceding_batch_is_not_reported_as_verified(self):
        today = date(2026,12,18)
        item = dict(family='fraud',date='2026-12-18',batches=[6],article=self.data['notices'][-1]['article'])
        with (patch.object(miit,'latest',self.fraud_index(item)), patch.object(miit,'download') as download):
            blocked = miit.refresh(self.data,get=unavailable,today=today)
            download.assert_not_called()
        self.assertEqual(blocked['pending'][0]['reason'],'missing-earlier-batch')
        self.assertEqual(blocked['status']['fraud']['mode'],'retained')
        self.assertEqual(miit.terminal(blocked),miit.terminal(self.data))
        fifth = dict(item,batches=[5],date='2026-12-17')
        def parse(blob, family, batches):
            return facts([[['序号','APP名称','所属企业','包名'],fake_row()]],family,batches)
        with (patch.object(miit,'latest',self.fraud_index(item,fifth)),
              patch.object(miit,'download',return_value=(self.data['notices'][-1]['attachment'],'d'*64,b'',1))):
            recovered = miit.refresh(blocked,get=unavailable,today=today,parse=parse)
        self.assertEqual(recovered['pending'],[])
        self.assertEqual(recovered['status']['fraud']['added'],2)
        self.assertEqual(recovered['status']['fraud']['mode'],'verified')

    def test_incremental_refresh_outage_and_tamper(self):
        fake = 'https://www.miit.gov.cn/jgsj/waj/gzdt/art/2026/art_'+'f'*32+'.html'
        attachment = '/cms_files/filemanager/123/attach/202612/'+'a'*32+'.pdf'
        title = '关于涉诈情况突出APP的通报（2026年第五批）'
        def read(url,**kw):
            if url in CHANNELS['fraud']:
                return f'<li><a title="{title}" href="{fake}">通报</a><span>2026-12-17</span></li>'.encode()
            if url == fake:
                return f'<h1>{title}</h1>2026-12-17 显示，1款APP<a href="{attachment}">'.encode()
            if trusted(url,ATTACHMENT):
                return b'%PDF-fake'
            raise OSError
        def parse(blob,family,batches):
            return facts([[['序号','APP名称','所属企业','包名'],fake_row()]],family,batches)
        today = date(2026,12,17)
        data = miit.refresh(self.data,get=read,parse=parse,today=today)
        self.assertIn('org.example.app',miit.terminal(data))
        self.assertEqual(data['status']['fraud']['added'],1)
        self.assertEqual(data['status']['rights']['last_verified'],'2026-12-16')
        self.assertEqual(data['status']['fraud']['last_verified'],'2026-12-17')
        for get in (read,unavailable):
            prev = miit.refresh(data,get=get,today=today)
            self.assertEqual(prev['notices'],data['notices'])
        def replace(url, **kw):
            return b'%PDF-other' if url.endswith('.pdf') else read(url,**kw)
        prev = miit.refresh(data,get=replace,today=today)
        self.assertEqual(prev['notices'],data['notices'])
        self.assertEqual(prev['pending'][0]['reason'],'replacement-needs-review')
        prev = miit.refresh(self.data,get=read,today=today,parse=lambda *args:[])
        self.assertEqual(prev['notices'],self.data['notices'])
        self.assertEqual(prev['status']['fraud']['mode'],'retained')

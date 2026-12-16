import unittest
from datetime import date
from pathlib import Path
import copy
import json
from routing_rules.security import miit
from routing_rules.security.miit_source import latest, trusted, CHANNELS, ARTICLE, ATTACHMENT, Reader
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

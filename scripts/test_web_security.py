"""Offline controls and evidence regression. No network, no browser or endpoint telemetry."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import io
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import Mock, patch

from feeds import read
import native
from security_events import review
from web_access import parse, records, PRE_AD, services, filter_ads, check_blockers
from web_controls import controls, is_control, selector_ids, protected, safe

ROOT = Path(__file__).resolve().parents[1]


class SiteEvidence(unittest.TestCase):
    def test_evidence_scope(self):
        self.assertEqual({h for h,t in records().items() if t=='asset'},PRE_AD)
        self.assertIn('static.wisweb.com',services())
        self.assertNotIn('cdn.bootcdn.net', records())
        for name in ('collector.40017.cn','40017.cn','download.downza.cn'):
            self.assertNotIn(name,records())
        obj=read(ROOT/'policies/cn-web.json')
        for key,val in [('host','*.anything.org'), ('roles',{'script':True}),
                        ('source','https://example.org/path'),('mode','permit')]:
            doc=deepcopy(obj)
            doc['records'][0][key]=val
            with self.assertRaises(ValueError):
                parse(doc)
        obj['records']=[r for r in obj['records'] if r['mode']!='asset']
        with self.assertRaises(ValueError):
            parse(obj)

    def test_ad_scope_only(self):
        keep={('domain','unrelated.example.org'),('domain_suffix','40017.cn')}
        self.assertEqual(filter_ads(keep|{('domain',services()[0])},'unit'),keep)
        with self.assertRaises(ValueError):
            check_blockers('threat-mini',keep,PRE_AD)
        with self.assertRaises(ValueError):
            filter_ads({('domain_suffix',services()[0].split('.',1)[1])},'unit')


class ControlCatalog(unittest.TestCase):
    def setUp(self):
        self.data=read(ROOT/'policies/optional-controls.json')
        self.catalog=Mock()
        self.catalog.entries.side_effect=lambda category:{
            key:[(3,category+'.optional-'+key+'.example.org'),(3,'login.'+category+'.example.org'),
                 (3,'pay.weixin.qq.com'),(3,'static.wisweb.com')] for key in ('ads','telemetry')}

    def test_no_automatic_suffixes(self):
        ids=selector_ids()
        self.assertEqual(len(ids),len(set(ids)))
        self.assertTrue(all(is_control(k) for k in ids))
        self.assertFalse(any(is_control(k) for k in ('PfOpt','PfOptOne','PfGoogle','PfOptA123')))
        self.assertTrue({'PfOptQihooHome','PfOptNavZip','PfOptStatBaidu','PfOptPuaDown',
                         'PfOptDepotZol','PfOptMobileAdjust','PfOptAlertClone'}<=set(ids))
        rows=list(controls(self.catalog))
        self.assertEqual(len(rows),len(ids))
        names=[term for _,_,terms,_ in rows for term in terms]
        self.assertEqual(len(set(names)),len(names))
        self.assertIn('full:www.360.cn',names)
        self.assertIn('full:haozip.2345.com',names)
        self.assertIn('full:download.downza.cn',names)
        self.assertTrue(all(term.startswith('full:') for term in names if '.optional-' in term))
        self.assertFalse(any('login.' in term or term.endswith('.weixin.qq.com') or
                             term=='full:static.wisweb.com' for term in names))

    def test_public_services_are_protected(self):
        bad=['game.qq.com','weixin.qq.com','a.tenpay.com','a.gov.cn','portal.edu.cn',
             'dns.google','update.windowsupdate.com','www.huorong.cn','*.example.org',
             'https://example.org','127.0.0.1','10.0.0.1','site.local','x.invalid']
        reserved=protected()
        self.assertFalse(any(safe(h,reserved) for h in bad))
        for key,val in [('full',['p.weixin.qq.com']),('suffix',['2345.com']),
                        ('suffix',['360.cn']),('sources',['nonexistent']),
                        ('tags',['foo@cn']),('full',['x.org','x.org'])]:
            trial=deepcopy(self.data)
            trial['families'][0]['groups'][0][key]=val
            with self.assertRaises(ValueError):
                list(controls(self.catalog,trial))

    def test_cosmetic_scope(self):
        rules=[s for s in (ROOT/'templates/download-buttons.ubo.txt').read_text(encoding='utf8').splitlines()
               if s and not s.startswith('!')]
        self.assertEqual(len(rules),2)
        portals=next(g for g in self.data['families'] if g['key']=='depot')
        sites={h for g in portals['groups'] for k in ('full','suffix') for h in g.get(k,[])}
        for rule in rules:
            scopes,selector=rule.split('##')
            self.assertTrue(set(scopes.split(','))<=sites)
            self.assertNotIn('script',selector)
        expr=re.search(r':has-text\(/(.*)/\)$',rules[0])[1]
        for sample in ('高速下载','安全高速下载','  极速下载（推荐）','高速下载 (需安装下载器)','下载器下载'):
            self.assertRegex(sample,expr)
        for sample in ('普通下载','官网下载','原版下载','立即下载','高速下载器评测','迅雷下载','介绍高速下载'):
            self.assertNotRegex(sample,expr)
            self.assertNotIn('"'+sample+'"',rules[1])


class LocalEvents(unittest.TestCase):
    def test_aliases_and_no_autoblock(self):
        data=review(io.StringIO('厂商,域名,类别\n火绒,Example.ORG.,恶意网址拦截\nHuorong,example.org,unknown\n'
                                'Microsoft,example.org,phishing\nDefender,example.org,钓鱼\n'))
        self.assertFalse(data['auto_block'])
        self.assertEqual(data['hosts'],[{'host':'example.org','reports':4,'issuers':['huorong','microsoft'],
                                        'categories':['phishing','unknown']}])

    def test_refuse_private_or_malformed(self):
        for col in ('https://example.com/?token=SECRET','com','10.10.0.1','a.home','a.internal',
                    'a.local','a.lan','admin@example.org','*.example.org','x.org,more','a.org/path'):
            with self.assertRaises(ValueError) as error:
                review(io.StringIO('vendor,host,category\neset,'+col+',tracker\n'))
            self.assertNotIn('SECRET',str(error.exception))
        for row in ['unlisted,example.org,malware','eset,example.org,my secrets']:
            with self.assertRaises(ValueError):
                review(io.StringIO('vendor,host,category\n'+row))
        with self.assertRaises(ValueError):
            review(io.StringIO('vendor,host,category,process\n'))


class NativeReceipts(unittest.TestCase):
    def test_fanout_and_corruption(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)
            def fake(*args):
                Path(args[-2]).write_bytes(b'compiled test data')
            with (patch.object(native,'CACHE',root/'cache'),patch.object(native,'run',side_effect=fake) as run,
                  patch.object(native,'fingerprint',return_value='fake')):
                def compile_one(i):
                    out=root/f'{i}.srs'
                    native.compile_file('test','srs',b'same input',out)
                    return out.read_bytes()
                with ThreadPoolExecutor(5) as pool:
                    self.assertEqual(list(pool.map(compile_one,range(10))),[b'compiled test data']*10)
                self.assertEqual(run.call_count,1)
                next((root/'cache').glob('*/*')).write_bytes(b'corrupt')
                self.assertEqual(compile_one(10),b'compiled test data')
                self.assertEqual(run.call_count,2)


if __name__=='__main__':
    unittest.main()

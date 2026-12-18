from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest

from routing_rules.clients.feeds import read
from routing_rules.core.sources import sha, ROOT
from routing_rules.security.allowlists.inputs import collect_one, sources, address
from routing_rules.security.allowlists.review import compare
from routing_rules.security.allowlists.syntax import parse
from routing_rules.security.guard_evidence import inventory
from routing_rules.security.search_services import samples, POLICY


class PublicAllowlist(unittest.TestCase):
    def setUp(self):
        directory=TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.cache=Path(directory.name)
        self.raw=b"news.qq.com\nhelp.qq.com\nshop.qq.com\n"
        self.license=b"reviewed"
        self.s={'host':'github','project':'sample/source','id':'sample-source',
                'family':'same','license_path':'LICENSE','license':'MIT',
                'license_sha256':sha(self.license),'reviewed':'1'*40,'mode':'daily',
                'files':[{'path':'hosts.txt','syntax':'host','purpose':'review',
                          'sha256':sha(self.raw),'bytes':len(self.raw),'names':3}]}
        self.review={'evidence':{'news.qq.com':{}},'unverified':[
            {'host':'help.qq.com','threat_mini':True}],'excluded_by_threat_mini':[]}

    def pull(self,license=None,body=None,source=None):
        order=[]
        def fetch(url):
            order.append(url)
            if url.endswith('commits/HEAD'):
                return json.dumps({'sha':'2'*40}).encode()
            new='2'*40 in url
            if url.endswith('/LICENSE'):
                return license if new and license is not None else self.license
            return body if new and body is not None else self.raw
        return collect_one(source or self.s,self.cache,live=True,offline=False,get=fetch),order

    def test_provenance_and_frozen_offline_only(self):
        reg=sources()
        self.assertTrue({'github','gitlab'} <= {s['host'] for s in reg})
        self.assertEqual(len({s['family'] for s in reg if s['id'].startswith('adguardteam-')}),1)
        a=next(s for s in reg if s['mode']=='archive')
        receipt=collect_one(a,self.cache,live=True,offline=False,get=lambda _:self.fail('archive fetched'))
        self.assertEqual(receipt['status'],'archive')
        receipt['files'][0]['keys'][0]='0'*64
        with self.assertRaises(ValueError):
            compare([receipt],self.review,[a])
        with self.assertRaises(ValueError):
            address(a,'0'*40,'../escape')

    def test_syntax_never_executes_or_elevates_browser_exceptions(self):
        names,stats=parse(b'@@||WX.QQ.com^|\n@@|wx.qq.com^\n@@||wx.qq.com^$important\n'
                         b'@@||wx.qq.com^$domain=qq.com\n@@||a.qq.com/path\n'
                         b'@@||*.qq.com^\n||qq.com^\n@@||example.org^\n@@||1.2.3.4^','exception')
        self.assertEqual(names,{'wx.qq.com'})
        self.assertEqual(stats,{'duplicates':2,'unsupported':4,'invalid':2})
        self.assertEqual(parse(br'/^pay\.qq\.com$/','literal-regex')[0],{'pay.qq.com'})
        self.assertFalse(parse(br'/^.*\.qq\.com$/','literal-regex')[0])
        self.assertFalse(parse(b'xyz.invalid\nsub.example.org\nip.local\nlocalhost','host')[0])
        for b in (b'<html>oops',b'',b'abc\0'):
            with self.assertRaises(ValueError):
                parse(b,'host')

    def test_license_and_outage(self):
        report,order=self.pull(license=b'new terms')
        self.assertEqual([report['status'],report['files'],len(order)],['license-review',[],2])
        self.assertTrue(order[-1].endswith('/LICENSE'))
        down=lambda url: (_ for _ in ()).throw(OSError('offline'))
        self.assertEqual(collect_one(self.s,self.cache,live=True,offline=False,get=down)['status'],
                         'unavailable')
        result,order=self.pull(body=b'help.qq.com\n')
        self.assertEqual(result['status'],'fallback')
        self.assertEqual(result['revision'],self.s['reviewed'])
        self.assertEqual(collect_one(self.s,self.cache,live=True,offline=False,get=down),result)
        self.assertEqual(collect_one(self.s,self.cache,live=False,offline=True,get=down)['status'],'reviewed')
        (self.cache/sha(self.raw)).write_bytes(b'edited')
        with self.assertRaises(ValueError):
            collect_one(self.s,self.cache,live=False,offline=True,get=down)

    def test_mirror_dedup_and_no_new_permissions(self):
        records=[]
        regs=[]
        for i,(family,body,kind) in enumerate([
                ('a',self.raw,'review'),('b',b'\n'+self.raw,'review'),
                ('a',self.raw+b'mail.qq.com\n','review'),('c',self.raw+b'contact.qq.com\n','observe')]):
            s=deepcopy(self.s)
            s.update(id=str(i),family=family)
            s['files'][0]['purpose']=kind
            regs.append(s)
            records.append(self.pull(body=body,source=s)[0])
        report=compare(records,self.review,regs)
        self.assertEqual(report['summary']['automatic_promotions'],0)
        self.assertEqual(report['summary']['distinct_lists'],3)
        self.assertEqual(report['summary']['exact_names'],5)
        self.assertEqual(report['matches']['help.qq.com'],
                         {'review':['a'],'observe_only':['c'],'status':'threat'})
        self.assertNotIn('shop.qq.com',json.dumps(report))
        self.assertNotIn('keys',json.dumps(report))
        records[1]['family']='new'
        with self.assertRaises(ValueError):
            compare(records,self.review,regs)

    def test_intersecting_mirrors_do_not_manufacture_independent_votes(self):
        regs,records=[],[]
        for i,(family,body,purpose) in enumerate([
                ('a',self.raw,'review'), ('b',b'\n'+self.raw,'observe'),
                ('b',self.raw+b'other.qq.com\n','review'),
                ('c',self.raw+b'other.qq.com\n','review'),
                ('d',self.raw+b'another.qq.com\n','review')]):
            s=deepcopy(self.s)
            s.update(id=str(i),family=family)
            s['files'][0]['purpose']=purpose
            regs.append(s)
            records.append(self.pull(body=body,source=s)[0])
        for order in ([0,1,2,3,4],[4,3,2,1,0],[1,3,0,4,2]):
            report=compare([records[i] for i in order],self.review,[regs[i] for i in order])
            self.assertEqual(report['matches']['help.qq.com'],
                             {'review':['a','d'],'observe_only':[],'status':'threat'})
            self.assertEqual(report['summary']['multi_family_leads'],0)
            self.assertEqual(report['summary']['automatic_promotions'],0)
        self.review['unverified'][0]['threat_mini']=False
        self.assertEqual(compare(records,self.review,regs)['summary']['multi_family_leads'],1)

    def test_search_positive_and_negative_hosts(self):
        normal,observe=samples()
        guard=inventory()
        self.assertTrue(normal.keys()<=guard.keys())
        self.assertEqual(normal['www.bing.com'][1],'proxy')
        self.assertEqual(normal['cn.bing.com'][1],'direct')
        self.assertTrue({'app.meiqia.com','gs.statcounter.com'}<=guard.keys())
        self.assertFalse(guard.keys() & (observe | {'hao.360.com','c.statcounter.com','api.meiqia.com',
                         'www.googleadservices.com','analytics.amplitude.com','cm.bilibili.com','sider.ai'}))
        for host in ('cm.bilibili.com','bilibili.com','hao.360.com','sugs.m.sm.cn','*.qq.com'):
            doc=read(ROOT/POLICY)
            doc['services'][0]['hosts'].append(host)
            with self.assertRaises(ValueError):
                samples(doc)

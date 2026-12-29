"""Compatibility, scope and corruption tests. No network and no device changes."""
from hashlib import sha256
import io
from pathlib import Path
import tarfile
import tempfile
import unittest

from routing_rules.checks.check_native import expand, member_hash, unpack
from routing_rules.clients.cloud_geo import ANCHORS, as_source, providers_for, required, validate_bindings
from routing_rules.clients.feeds import compact, write
from routing_rules.delivery.router_package import ARCHIVE, build_archive, validate_archive


class Native(unittest.TestCase):
    def test_aliases_do_not_create_routes(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            clients=root/'clients'
            for path in ('policy.json','dns.json','sing-box.json','options.json',
                         'strict.json','strict-policy.json','NOTICES.txt'):
                write(clients/path,'test data\n')
            binary=clients/'sing-box/Sample.srs'
            write(binary,'SRS-test-only')
            h=sha256(binary.read_bytes()).hexdigest()
            table={'geosite-label'+str(i):h for i in range(1100)}
            a=build_archive(clients,root,'x',table)
            meta={'canonical_tag':'x','router':a,'native':{
                'selectors':len(table),'selectors_sha256':sha256(compact(table).encode()).hexdigest()}}
            self.assertEqual(2,a['objects'])
            self.assertEqual(8,len(validate_archive(root/ARCHIVE,meta)))
            with self.assertRaises(ValueError):
                validate_archive(root/ARCHIVE,{**meta,'native':{}})
            for k,v in (('geoip-cn-without-bgp',h),('geosite-../a',h),('geoip-cn','0'*64),
                        ('geoip-cn',sha256(b'test data\n').hexdigest()),('geosite-X',h)):
                with self.subTest(k=k),self.assertRaises(ValueError):
                    build_archive(clients,root,'x',{**table,k:v})
            with self.assertRaises(ValueError):
                validate_bindings(table,{'sing-box/Sample.srs':h},must=['geoip-cn'])

    def test_two_lists_one_attribute_and_known_anchors(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            write(root/'policy.json',compact([{'domains':['geosite:alpha@!cn','full:a.io'],'ips':['geoip:beta']}]))
            write(root/'catalog.json',compact([{'domains':['geosite:alpha@cn'],'ips':['203.0.113.0/24']}]))
            self.assertEqual(required(root),ANCHORS|{'geosite-alpha@!cn','geosite-alpha@cn','geoip-beta'})
            self.assertIn('geosite-github', required(root))

    def test_projection_is_an_or_and_detects_membership_change(self):
        raw={('domain_suffix','example.org'),('domain','foo.invalid'),('domain_regex','^a$')}
        source=as_source(raw)
        self.assertEqual(expand(source),raw)
        self.assertEqual(member_hash(raw),member_hash(expand(source)))
        self.assertNotEqual(member_hash(raw),member_hash({('domain','example.org')}))
        with self.assertRaises(ValueError):
            expand({'rules':[{'domain':'a.invalid','ip_cidr':'192.0.2.0/24'}]})
        self.assertEqual(expand({'rules':[{'domain':'b.invalid'}]}),{('domain','b.invalid')})

    def test_residual_is_never_mislabeled_binary(self):
        records={'geosite-example':{'providers':{
            'domain':{'file':'a.domain.mrs'},'residual':{'file':'a.residual.list'}}}}
        p=providers_for(records)['rule-providers']
        self.assertEqual('mrs',p['geosite-example.domain']['format'])
        self.assertEqual('classical',p['geosite-example.residual']['behavior'])
        self.assertEqual('text',p['geosite-example.residual']['format'])

    def test_archive_traversal_and_duplicate_fail_before_activation(self):
        for names in (['../file'],['file','file'],['file']):
            with tempfile.TemporaryDirectory() as d,self.subTest(names=names):
                root=Path(d)
                with tarfile.open(root/'a.gz','w:gz') as tar:
                    for k in ['SHA256SUMS',*names]:
                        meta=tarfile.TarInfo(k)
                        meta.size=1
                        tar.addfile(meta,io.BytesIO(b'x'))
                with self.assertRaises(ValueError):
                    unpack(root/'a.gz',root/'out')
                self.assertFalse((root/'file').exists())

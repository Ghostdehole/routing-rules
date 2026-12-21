"""Malformed payloads must fail even if the enclosing client configuration parses."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from routing_rules.checks.provider_files import check_native_files, check_payload, read_binary
from routing_rules.clients.feeds import compact, digest, read, write
from routing_rules.clients.native import run
from routing_rules.clients.portable import BASE
from routing_rules.clients.render_templates import TEMPLATES, render_templates
from routing_rules.delivery.toolchain import tool


class LockedTemplates(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / 'feeds'
        self.out = self.root.parent / 'locked'
        self.list = 'portable/Example.names.surge.list'
        self.yaml = 'classical-yaml/Example.yaml'
        write(self.root / self.list, 'DOMAIN-WILDCARD,?*-cdn.example\n')
        write(self.root / self.yaml, 'payload:\n  - "DOMAIN,cdn.example"\n')
        for filename in TEMPLATES:
            if filename.endswith('.conf'):
                raw = '[Rule]\nRULE-SET,' + BASE + self.list + ',DIRECT\nFINAL,PROXY\n'
            else:
                raw = compact({'rule-providers':{'Example':{
                    'url':BASE+self.yaml, 'path':'./providers/Example.yaml', 'type':'http'}}}) + '\n'
            write(self.root / filename, raw)
        self.seal()

    def seal(self):
        sums = self.root / 'SHA256SUMS'
        write(sums, ''.join(digest(self.root / n) + '  ' + n + '\n'
                           for n in (*TEMPLATES, self.list, self.yaml)))
        files, bulk = digest(sums), 'a' * 64
        revision = sha256((files + bulk).encode()).hexdigest()[:16]
        tag = 'rules-202612202206-' + 'b' * 12
        self.feed = 'feeds-' + tag[6:] + '-' + revision
        self.prefix = BASE.removesuffix('feeds/') + self.feed + '/'
        write(self.root / 'index.json', compact({
            'schema':1, 'canonical_tag':tag, 'feed_tag':self.feed, 'stable':BASE,
            'pinned':self.prefix, 'client_checksums_sha256':files,'data_checksums_sha256':bulk}))

    def test_pin_all_children_cache_and_preserve_rolling(self):
        receipt = render_templates(self.root, self.out, index_sha256=digest(self.root / 'index.json'))
        self.assertEqual(len(receipt['outputs']), 8)
        self.assertEqual(set(receipt['verified_sources']), {*TEMPLATES, self.list, self.yaml})
        for name in TEMPLATES:
            data = (self.out / name).read_text()
            self.assertNotIn(BASE, data)
            self.assertIn(self.prefix, data)
            if name.endswith('.yaml'):
                path = read(self.out / name)['rule-providers']['Example']['path']
                self.assertEqual(path, './providers/' + self.feed + '/Example.yaml')
        other = render_templates(self.root, self.out.parent / 'rolling', 'rolling')
        self.assertEqual(other['verified_sources'], receipt['verified_sources'])
        self.assertTrue(all(other['outputs'][p] == digest(self.root / p) for p in TEMPLATES))

    def test_wrong_index_or_child_prevents_any_output(self):
        with self.assertRaisesRegex(ValueError, 'receipt'):
            render_templates(self.root, self.out, index_sha256='f' * 64)
        write(self.root / self.yaml, 'payload: []\n')
        with self.assertRaisesRegex(ValueError, 'checksum'):
            render_templates(self.root, self.out)
        self.assertFalse(self.out.exists())

    def test_nested_or_foreign_sources_rejected_even_when_sealed(self):
        for link in (BASE + '../elsewhere.list', BASE + 'surge/rules.conf', 'https://example.org/r.list'):
            with self.subTest(link=link):
                write(self.root / 'surge/rules.conf', 'RULE-SET,' + link + ',DIRECT\n')
                self.seal()
                with self.assertRaisesRegex(ValueError, 'child URL'):
                    render_templates(self.root, self.out)
        write(self.root / 'surge/rules.conf', 'RULE-SET,' + BASE + self.list + ',DIRECT\n')
        write(self.root / self.list, 'RULE-SET,' + BASE + 'classical/Other.list,DIRECT\n')
        self.seal()
        with self.assertRaisesRegex(ValueError, 'another URL'):
            render_templates(self.root, self.out)
        self.assertFalse(self.out.exists())


class ProviderReadback(unittest.TestCase):
    def test_classical_yaml_invalid_shape_missing_extra_or_duplicate(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'g.yaml'
            wanted = {'DOMAIN,ok.example'}
            valid = 'payload:\n  - "DOMAIN,ok.example"\n'
            write(path, valid)
            check_payload(path, wanted)
            for raw in ('[broken\nyaml', 'payload:\n', valid.replace('ok.', 'other.'),
                        valid + '  - "DOMAIN,ok.example"\n', valid + '  - "IP-CIDR,192.0.2.1/32"\n'):
                write(path, raw)
                with self.subTest(raw=raw), self.assertRaises(ValueError):
                    check_payload(path, wanted)

    def test_text_file_wrong_companion_and_unknown_providers(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            source = {'rules':[{'domain_keyword':['example']}], 'version':3}
            write(root / 'sing-box/g.json', compact(source))
            provider = dict(type='file', behavior='classical', format='text', path='./mrs/g.residual.list')
            descriptor = {'g-residual': provider}
            path = root / provider['path']
            write(path,'DOMAIN-KEYWORD,example\n')
            check_native_files(root, ['g'], descriptor, root)
            with self.assertRaisesRegex(ValueError, 'unbound'):
                check_native_files(root, ['g'], {**descriptor,'other':provider}, root)
            with self.assertRaisesRegex(ValueError, 'inconsistent'):
                check_native_files(root, ['g'], {'g-residual':dict(provider,path='./mrs/x.list')}, root)
            write(path,'UNKNOWN,example\n')
            with self.assertRaisesRegex(ValueError, 'Residual'):
                check_native_files(root, ['g'], descriptor, root)

    def test_binary_decoder_must_preserve_apex_and_prefix_union(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / 'g.mrs'
            path.write_bytes(b'fixture-content')
            for mode, wanted, wrong in (('domain', {'+.example.org'}, 'example.org'),
                                        ('ipcidr', {'192.0.2.0/25'}, '192.0.2.0/24')):
                with self.subTest(mode=mode), patch('routing_rules.checks.provider_files.run',
                        side_effect=lambda *cmd: write(cmd[-1], wrong+'\n')):
                    with self.assertRaisesRegex(ValueError, 'MRS changed'):
                        read_binary(path, mode, wanted, root)

    @unittest.skipUnless(tool('mihomo').is_file(), 'Mihomo runs in the pinned client verification job')
    def test_real_decoder_rejects_unreadable_or_swapped_provider(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            raw, binary = root / 'input.txt', root / 'g.mrs'
            write(raw, '+.example.org\n')
            run(tool('mihomo'), 'convert-ruleset', 'domain', 'text', raw, binary, cwd=root)
            read_binary(binary, 'domain', {'+.example.org'}, root)
            with self.assertRaises(ValueError):
                read_binary(binary, 'domain', {'different.example.org'}, root)
            binary.write_bytes(b'not-an-mrs-file')
            with self.assertRaises((RuntimeError, ValueError)):
                read_binary(binary, 'domain', {'+.example.org'}, root)

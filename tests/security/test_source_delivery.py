"""The extension source archive must reproduce the local exact-host evidence offline."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
from types import SimpleNamespace
import unittest

from routing_rules.clients.feeds import compact, digest, write
from routing_rules.extensions import build, catalog, protection, release
from routing_rules.security.guard_evidence import inventory


class SourceDelivery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        work = Path(temp.name)
        source, cls.direct = work/'source', work/'direct'
        cls.archive = work/'source.tar.gz'
        keys = set(protection.IMPORTANT) | {'fixture-game','unused','PfGithub'}
        keys.update(k for s in catalog.DECLARATIONS for k in s.get('core',[])+s.get('core_ip',[]))
        cls.core = SimpleNamespace(clients=work/'clients', dist=work/'dist', by_id={})
        write(cls.core.clients/'index.json', compact({'feed_tag':'fixture'}))
        for key in keys:
            path = 'sing-box/'+key+'.json'
            cls.core.by_id[key] = {'files':{'sing-box':path}}
            write(cls.core.clients/path, '{"rules":[]}')
        write(cls.core.dist/'NOTICES.txt', 'Fixture core notices\n')
        receipt = {}
        for origin, spec in build.LOCK['origins'].items():
            name = origin+'/LICENSE'
            path = source/'inputs'/name
            path.parent.mkdir(parents=True)
            shutil.copyfile(build.ROOT/spec['file'], path)
            receipt[name] = {'sha256':digest(path)}
            path = source/'inputs'/origin/'README.md'
            write(path, 'Fixture distribution notice')
            receipt[origin+'/README.md'] = {'sha256':digest(path)}
        for (origin,name),spec in release.check_files().items():
            path = source/'inputs'/origin/name
            count = spec['count'] if name.startswith('data/category-games-') else 1
            write(path, 'example.org\n'*count)
            receipt[origin+'/'+name] = {'sha256':digest(path)}
        write(source/'sources.json', compact({'files':receipt}))
        build.source_disclosure(source, cls.core, 'a'*40)
        build.notices(cls.direct, cls.core, 'a'*40)
        shutil.copyfile(source/'sources.json', cls.direct/'upstream.json')
        build.archive(source, cls.archive)
        cls.records = release.check_archive(cls.archive)

    def test_archived_build_reproduces_every_host_and_its_evidence(self):
        release.check_source_disclosure(self.records, self.direct, self.core)
        self.assertIn('core/sing-box/fixture-game.json', self.records)
        self.assertIn('core/sing-box/PfGithub.json', self.records)
        self.assertIn('build/routing_rules/policy/github_actions.py', self.records)
        self.assertIn('build/docs/github-actions-storage.md', self.records)
        self.assertNotIn('core/sing-box/unused.json', self.records)
        # Run only the code just packed by this test, isolated from the checkout and PYTHONPATH.
        with tempfile.TemporaryDirectory() as temp:
            with tarfile.open(self.archive, 'r:gz') as archive:
                for item in archive:
                    if item.name.startswith('build/'):
                        dest = Path(temp)/item.name
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        dest.write_bytes(archive.extractfile(item).read())
            command = """
import json, os, sys
sys.path.insert(0, os.getcwd())
from routing_rules.security.guard_evidence import inventory
print(json.dumps(inventory(), sort_keys=True))
"""
            result = subprocess.check_output([sys.executable, '-I', '-S', '-B', '-c', command],
                                             cwd=Path(temp)/'build', timeout=60)
            self.assertEqual(json.loads(result), inventory())

    def test_valid_inner_checksums_cannot_hide_omitted_or_replaced_evidence(self):
        for member in ('build/universities/campus-references.json', 'build/universities/roster.json',
                       'build/universities/roster-source.json', 'build/docs/allowlist-sources.md',
                       'build/docs/security.md', 'build/policies/essential-endpoints.json',
                       'build/routing_rules/security/guard_evidence.py', 'CORE-NOTICES.txt',
                       'sources.json', 'inputs/dlc/LICENSE', 'licenses/V2Fly.txt',
                       'build/licenses/V2Fly.txt', 'core/sing-box/fixture-game.json',
                       'inputs/dlc/README.md', 'inputs/dlc/data/category-games-cn'):
            with self.subTest(member=member):
                self.assertIn(member, self.records)
                changed = self.records.copy()
                del changed[member]
                with self.assertRaisesRegex(ValueError, 'source disclosure'):
                    release.check_source_disclosure(changed, self.direct, self.core)
                changed[member] = '0'*64
                with self.assertRaisesRegex(ValueError, 'source disclosure'):
                    release.check_source_disclosure(changed, self.direct, self.core)

    def test_updated_receipt_cannot_authorize_a_replaced_license(self):
        direct = self.direct.parent/'altered'
        direct.mkdir()
        shutil.copyfile(self.direct/'NOTICES.txt', direct/'NOTICES.txt')
        receipt = json.loads((self.direct/'upstream.json').read_bytes())
        receipt['files']['dlc/LICENSE']['sha256'] = '0'*64
        write(direct/'upstream.json', compact(receipt))
        changed = {**self.records, 'inputs/dlc/LICENSE':'0'*64, 'sources.json':digest(direct/'upstream.json')}
        with self.assertRaisesRegex(ValueError, 'source license'):
            release.check_source_disclosure(changed, direct, self.core)

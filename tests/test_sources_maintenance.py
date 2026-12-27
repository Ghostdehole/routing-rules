"""Replay core acquisition failures without network access or a persistent cache."""
from hashlib import sha1
from io import BytesIO
import gzip
import json
from pathlib import Path
import tarfile
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from urllib.error import HTTPError

from routing_rules.core import inputs, sources


REV = 'a' * 40
URL = 'https://example.org/data'
TAG = '202612252203'
RELEASE = f'https://github.com/Loyalsoldier/v2ray-rules-dat/releases/download/{TAG}/'
LICENSE = (inputs.ROOT / 'licenses/V2Fly.txt').read_bytes()


def response(data, status=200, length=None, url=URL):
    stream = BytesIO(data)
    stream.status = status
    stream.headers = {'Content-Length': str(len(data) if length is None else length)}
    stream.geturl = lambda: url
    return stream


def archive(rev=REV, license_data=LICENSE, duplicate=False):
    result = BytesIO()
    with tarfile.open(fileobj=result, mode='w:gz') as tar:
        def add(path, data):
            member = tarfile.TarInfo(f'domain-list-community-{rev}/{path}')
            member.size = len(data)
            tar.addfile(member, BytesIO(data))
        add('LICENSE', license_data)
        for n in range(1000):
            add(f'data/label{n}', b'example.org\n')
        if duplicate:
            add('data/label0', b'different.example.org\n')
    return result.getvalue()


class SourceMaintenance(TestCase):
    def setUp(self):
        self.cache = Path(self.enterContext(TemporaryDirectory()))
        for module in (inputs, sources):
            self.enterContext(patch.object(module, 'CACHE', self.cache))
        self.enterContext(patch.dict(sources.sources, clear=True))
        self.sleep = self.enterContext(patch.object(sources.time, 'sleep'))
        self.open = self.enterContext(patch.object(sources, 'urlopen'))

    def test_registry_files_use_same_revision_and_keep_original_receipt(self):
        repo='gaoyifan/china-operator-ip'
        raw=f'https://raw.githubusercontent.com/{repo}/{REV}/china.txt'
        api=f'https://api.github.com/repos/{repo}/contents/china.txt?ref={REV}'
        def busy(url,code):
            return HTTPError(url,code,'temporary',{'Retry-After':'2'},None)
        self.open.side_effect=[busy(raw,503),busy(api,429),response(b'prefix',url=api)]
        self.assertEqual(sources.get('china.txt',raw),b'prefix')
        reqs=[c.args[0] for c in self.open.call_args_list]
        self.assertEqual([req.full_url for req in reqs],[raw,api,api])
        self.assertEqual(reqs[1].get_header('Accept'),'application/vnd.github.raw+json')
        self.assertEqual(sources.sources['china.txt'],{'url':raw,'sha256':sources.sha(b'prefix'),'size':6})
        self.assertEqual((self.cache/'china.txt').read_bytes(),b'prefix')
        for unsafe in [raw+'#x',raw+'?ref=main',raw.replace(REV,'main'),raw.replace('/china','/../china'),
                       raw.replace('china.txt','%2e%2e/china.txt'), raw.replace(repo,'third/party')]:
            self.assertIsNone(sources.pinned_github_contents(unsafe,sources.core_repositories()))
        self.open.side_effect=[busy(raw,502),response(b'wrong',url=api.replace(REV,'master'))]
        with self.assertRaisesRegex(ValueError,'redirect'):
            sources.get('other',raw)
        self.assertFalse((self.cache/'other').exists())
        self.assertNotIn('other',sources.sources)

    def test_partial_empty_and_inconsistent_bodies_never_enter_cache(self):
        partial = response(b'a')
        partial.headers['Content-Range'] = 'bytes 0-0/9'
        for stream in [partial, response(b'a', 206), response(b''), response(b'ab', length=1),
                       response(b'  <!DOCTYPE html>'), response(b'a', length=sources.MAX_SOURCE+1),
                       response(b'a', length='x'), response(b'a', url='http://example.org/data')]:
            with self.subTest(stream=stream), self.assertRaises(ValueError):
                self.open.return_value = stream
                sources.get('input', URL)
        self.assertEqual(list(self.cache.iterdir()), [])
        self.assertEqual(sources.sources, {})

    def test_chunked_size_limit_and_compressed_input_bound(self):
        with patch.object(sources,'MAX_SOURCE',3):
            for data in (b'', b'abcd', b'abc'):
                stream = response(data)
                stream.headers.clear()
                self.open.return_value = stream
                if len(data)==3:
                    self.assertEqual(sources.get('input', URL),data)
                else:
                    with self.assertRaises(ValueError):
                        sources.get('input', URL)
        with self.assertRaises(ValueError):
            sources.unpack(gzip.compress(b'abcd'), 3)

    def test_reserved_paths_and_redirected_revisions(self):
        for name in ('../data','sources.json','SOURCE-TAGS.json'):
            with self.assertRaises(ValueError):
                sources.get(name,URL)
        self.open.assert_not_called()
        self.open.return_value = response(b'different')
        with self.assertRaisesRegex(ValueError,'redirect'):
            sources.get('input',f'https://raw.githubusercontent.com/org/repo/{REV}/data')

    def test_short_body_retries_same_source_and_records_only_complete_data(self):
        self.open.side_effect = [response(b'a', length=3), response(b'abc')]
        self.assertEqual(sources.get('input', URL), b'abc')
        self.assertEqual([call.args[0].full_url for call in self.open.call_args_list], [URL, URL])
        self.sleep.assert_called_once_with(1)
        self.assertEqual(sources.sources['input'], {'size':3, 'sha256':sources.sha(b'abc'), 'url':URL})

    def test_archive_bound_to_commit_and_reviewed_license(self):
        for data, rev in [(archive(), 'main'), (archive(), 'b' * 40),
                          (archive(license_data=b'changed'), REV), (archive(duplicate=True), REV)]:
            with self.subTest(rev=rev), self.assertRaises(ValueError):
                inputs.derive_labels(data, rev)
        self.assertFalse((self.cache / 'source-tags.json').exists())

    @staticmethod
    def release():
        data = b'geosite'
        checksum = (sources.sha(data) + '  geosite.dat\n').encode()
        assets = [{'name':name, 'browser_download_url':RELEASE+name, 'size':len(body),
                   'digest':'sha256:'+sources.sha(body)}
                  for name,body in [('geosite.dat',data),('geosite.dat.sha256sum',checksum)]]
        return {'tag_name':TAG, 'draft':False, 'prerelease':False, 'assets':assets,
                'published_at':'2026-12-25T22:04:36Z'}, data, checksum

    def test_release_assets_cannot_mix_repositories_or_tags(self):
        for url in (URL, RELEASE.replace(TAG, 'latest')+'geosite.dat'):
            release, data, checksum = self.release()
            release['assets'][0]['browser_download_url'] = url
            api = 'https://api.github.com/repos/Loyalsoldier/v2ray-rules-dat/releases/latest'
            self.open.side_effect = [response(json.dumps(release).encode(),url=api), response(data), response(checksum)]
            with self.assertRaises(ValueError):
                sources.geosite()
            self.assertEqual(self.open.call_count, 1)
            self.open.reset_mock()

    def simulate_batch(self, *, commit=REV, invalid=None):
        release, data, checksum = self.release()
        payload = archive()
        csv = b'example'
        page = sha1(csv).hexdigest() + '</dd></dl> href="https://download.db-ip.com/free/dbip-country-lite-2026-12.csv.gz"'
        def serve(request, timeout):
            url = request.full_url
            if url.endswith('/releases/latest'):
                body = json.dumps(release).encode()
            elif url.startswith(RELEASE):
                body = data if url.endswith('.dat') else checksum
            elif url.startswith('https://db-ip.com/'):
                body = page.encode()
            elif url.endswith('.csv.gz'):
                body = gzip.compress(csv)
            elif '/commits/' in url:
                body = json.dumps({'sha':REV}).encode()
            elif '/commits?' in url:
                body = json.dumps([{'sha':commit}]).encode()
            elif 'codeload.github.com' in url:
                body = payload
            elif '/Loyalsoldier/geoip/' in url and url.endswith(('LICENSE','LICENSE-GPL')):
                name = 'GPL-3.0' if url.endswith('-GPL') else 'CC-BY-SA-4.0'
                body = (inputs.ROOT/f'licenses/Loyalsoldier-{name}.txt').read_bytes()
            elif url.endswith('/README.md'):
                body = b'CC-BY-SA-4.0 and GPL-3.0'
            elif url.endswith('/anti-AD/'+REV+'/LICENSE'):
                body = (inputs.ROOT/'licenses/anti-AD-MIT.txt').read_bytes()
            elif url.endswith('/geoip-only-cn-private.dat.sha256sum'):
                body = sources.sha(b'fixture').encode()
            else:
                body = b'fixture'
            if invalid and url.endswith(invalid):
                body = b'changed'
            return response(body, url=url)

        self.open.side_effect = serve

    def test_late_failure_preserves_prior_cache_and_success_replaces_only_its_inputs(self):
        old = {'geosite.dat':b'previous', 'sources.json':b'{}', 'miit.json':b'independent'}
        for name, body in old.items():
            (self.cache/name).write_bytes(body)
        sources.sources['obsolete'] = {}
        for kwargs, reason in [({'commit':'main'},'domain source revision'),
                               ({'invalid':'/geoip-only-cn-private.dat.sha256sum'},'SHA-256 mismatch'),
                               ({'invalid':'/anti-AD/'+REV+'/LICENSE'},'anti-AD license')]:
            self.simulate_batch(**kwargs)
            with self.subTest(reason=reason), self.assertRaisesRegex(ValueError,reason):
                inputs.fetch()
            self.assertEqual({p.name:p.read_bytes() for p in self.cache.iterdir()}, old)
            self.assertEqual(sources.sources, {'obsolete':{}})
        self.assertFalse(any('codeload.github.com' in c.args[0].full_url for c in self.open.call_args_list))
        self.simulate_batch()
        inputs.fetch()
        manifest = json.loads((self.cache/'sources.json').read_bytes())
        self.assertEqual(manifest, sources.sources)
        self.assertNotIn('obsolete', manifest)
        self.assertEqual((self.cache/'miit.json').read_bytes(), old['miit.json'])
        self.assertEqual(json.loads((self.cache/'source-tags.json').read_bytes())['commit'], REV)
        for name, record in manifest.items():
            raw = (self.cache/name).read_bytes()
            self.assertEqual((sources.sha(raw), len(raw)), (record['sha256'],record['size']))

    def test_offline_replay_rejects_missing_extra_and_altered_receipts_without_network(self):
        self.simulate_batch()
        manifest = inputs.fetch()
        self.open.reset_mock()
        self.assertEqual(inputs.fetch(cached=True),manifest)
        for change in ('missing','extra','url','size','sha256','invalid'):
            modified = json.loads(json.dumps(manifest))
            if change=='missing':
                del modified['apnic.txt']
            elif change=='extra':
                modified['obsolete'] = modified['apnic.txt']
            elif change=='invalid':
                modified = None
            else:
                modified['apnic.txt'][change] = 1 if change=='size' else 'wrong'
            (self.cache/'sources.json').write_text(json.dumps(modified),encoding='utf8')
            with self.subTest(change=change), self.assertRaises(ValueError):
                inputs.fetch(cached=True)
        (self.cache/'sources.json').write_bytes(b'{"apnic.txt":{}, "apnic.txt":{}}')
        with self.assertRaisesRegex(ValueError,'Duplicate source inventory key'):
            inputs.fetch(cached=True)
        self.open.assert_not_called()

    def test_locked_manifest_rolls_back_earlier_replacements(self):
        self.simulate_batch()
        old = {'geosite.dat':b'previous', 'sources.json':b'{}', 'miit.json':b'independent'}
        for name, body in old.items():
            (self.cache/name).write_bytes(body)
        replace = Path.replace
        def lock_manifest(path, target):
            if target == self.cache/'sources.json':
                raise PermissionError('locked fixture')
            return replace(path,target)
        with patch.object(Path,'replace',lock_manifest), self.assertRaisesRegex(PermissionError,'locked fixture'):
            inputs.fetch()
        self.assertEqual(set(p.name for p in self.cache.iterdir()),set(old))
        self.assertEqual({p.name:p.read_bytes() for p in self.cache.iterdir()},old)

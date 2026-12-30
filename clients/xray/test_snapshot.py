"""Offline snapshot tests. All fixtures are built in private temporary directories."""
from hashlib import sha256
import json
import os
from pathlib import Path
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

if __package__:
    from .snapshot import Snapshot, parse_json
else:
    from snapshot import Snapshot, parse_json


def digest(blob):
    return sha256(blob).hexdigest()


def encode(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


class JsonTests(unittest.TestCase):
    def test_utf8_object(self):
        self.assertEqual(parse_json('{"示例":[null,true,1.5]}'.encode()), {"示例": [None, True, 1.5]})

    def test_reject_ambiguous_or_unbounded_input(self):
        for blob in (b"", None, "{}", b"[]", b"{}{}", b"\xff", b'{"a":1,"a":1}',
                     b'{"x":[{"k":1,"\\u006b":2}]}', b'{"bad":"\\ud800"}',
                     b'{"x":NaN}', b'{"x":Infinity}', b'{"x":-Infinity}', b'{"x":1e999}',
                     b'{"x":' + b"["*2000 + b"]"*2000 + b"}", b" "*(8*1024*1024)+b"{}"):
            with self.subTest(size=len(blob) if blob else 0), self.assertRaises(ValueError):
                parse_json(blob)


class SnapshotTests(unittest.TestCase):
    shard = "v2ray-routing/example-001.json"
    original = b'{"routing":{"rules":[]}}\n'
    classic = "classical/example-001.list"

    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        root = Path(work.name).resolve()
        self.receipt = root / "release.json"
        self.ext = root / "extensions"
        self.payloads = {self.shard: self.original, self.classic: b"DOMAIN,example.invalid\n",
                         "policy.json": b'{"order":[]}\n'}
        for name, raw in self.payloads.items():
            file = self.ext / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(raw)
        self.lines = [digest(blob)+"  "+name for name, blob in self.payloads.items()]
        self.seal()

    def seal(self, *, lines=None, index_edit=None, receipt_edit=None, final_edit=None):
        """Re-pin individual links to exercise checks below an otherwise valid root."""
        def meta(name):
            return dict(path=name, bytes=len(self.payloads[name]), sha256=digest(self.payloads[name]))

        core = digest(b"core")
        canonical = "rules-202602030405-" + core[:12]
        clients, data = digest(b"client manifest"), digest(b"data manifest")
        feed = "feeds-" + canonical[6:] + "-" + digest((clients+data).encode())[:16]
        parts = dict(classical=meta(self.classic), mihomo=meta(self.classic))
        parts["v2ray-routing"] = meta(self.shard)
        ledger = ("\n".join(self.lines if lines is None else lines)+"\n").encode()
        (self.ext/"SHA256SUMS").write_bytes(ledger)
        index = dict(schema=1, scope="sidecar", enabled=False, shard_limit_bytes=3*1024*1024,
                     source_commit="a"*40, checksums="SHA256SUMS", checksums_sha256=digest(ledger),
                     core=dict(canonical_tag=canonical, feed_tag=feed,
                               client_checksums_sha256=clients, data_checksums_sha256=data),
                     groups={"test":{"shards":[{"files":{}, "archive":parts}]}})
        if index_edit:
            index_edit(index)
        version = "extensions-"+canonical[6:]+"-"+digest(encode(index))[:16]
        repo = "Ghostdehole/routing-rules"
        index.update(tag=version, pinned=f"https://raw.githubusercontent.com/{repo}/{version}/",
                     download=f"https://github.com/{repo}/releases/download/{canonical}/")
        if final_edit:
            final_edit(index)
        blob = encode(index)+b"\n"
        (self.ext/"index.json").write_bytes(blob)
        refs = dict(canonical=canonical, commit="a"*40, extensions=version,
                    extensions_index_sha256=digest(blob), feed=feed, feed_index_sha256=digest(b"feed"))
        release = dict(schema=1, refs=refs, files={"extensions":{"index.json":"extensions-index.json"}},
                       sha256={"SHA256SUMS":core,"extensions-index.json":digest(blob),"feed-SHA256SUMS":data})
        if receipt_edit:
            receipt_edit(release)
        anchor = encode(release)+b"\n"
        self.receipt.write_bytes(anchor)
        self.pin = digest(anchor)

    def open(self):
        return Snapshot(self.receipt, self.ext, release_sha256=self.pin)

    def test_exact_files_and_selective_reads(self):
        (self.ext/self.classic).unlink()
        s = self.open()
        self.assertEqual(s.names(), tuple(self.payloads))
        self.assertEqual(s.refs["extensions"], s.index["tag"])
        self.assertEqual(s.read(self.shard), self.original)
        self.assertEqual(s.json(self.shard), {"routing":{"rules":[]}})
        with self.assertRaises(ValueError):
            s.read(self.classic)
        with self.assertRaises(ValueError):
            s.read("index.json")

    def test_digest_required_and_checked_before_parsing(self):
        for pin in ("", None, {},"not-a-digest","f"*63,"f"*64,"f"*65):
            with self.subTest(pin=pin), self.assertRaises(ValueError):
                Snapshot(self.receipt, self.ext, release_sha256=pin)
        self.assertEqual(Snapshot(self.receipt,self.ext,release_sha256=self.pin.upper()).names(),
                         tuple(self.payloads))

    def test_changed_bytes_at_each_link(self):
        for file in (self.receipt, self.ext/"index.json", self.ext/"SHA256SUMS", self.ext/self.shard):
            saved = file.read_bytes()
            file.write_bytes(saved+b" ")
            with self.subTest(file=file.name), self.assertRaises(ValueError):
                self.open().read(self.shard)
            file.write_bytes(saved)

    def test_no_cached_success(self):
        s = self.open()
        self.assertEqual(s.read(self.shard), self.original)
        (self.ext/self.shard).write_bytes(self.original.replace(b"rules",b"other"))
        with self.assertRaises(ValueError):
            s.read(self.shard)

    def test_shared_shard_without_index_descriptor(self):
        name = "shared/" + self.shard
        path = self.ext / name
        path.parent.mkdir(parents=True)
        path.write_bytes(self.original)
        self.seal(lines=self.lines + [digest(self.original) + "  " + name])
        s = self.open()
        self.assertEqual(s.json(name), {"routing":{"rules":[]}})
        with path.open("wb") as f:
            f.truncate(3 * 1024 * 1024 + 1)
        with self.assertRaisesRegex(ValueError, "size"):
            s.read(name)

    def test_valid_hash_does_not_allow_ambiguous_json(self):
        bad = b'{"safe":true,"safe":false}'
        self.seal(lines=self.lines[:-1] + [digest(bad) + "  policy.json"])
        (self.ext / "policy.json").write_bytes(bad)
        s = self.open()
        self.assertEqual(s.read("policy.json"), bad)
        with self.assertRaises(ValueError):
            s.json("policy.json")

    def test_oversized_files_and_non_regular_paths(self):
        s = self.open()
        path = self.ext/"policy.json"
        with path.open("wb") as f:
            f.truncate(9*1024*1024)
        with self.assertRaisesRegex(ValueError,"size"):
            s.read("policy.json")
        path.unlink()
        path.mkdir()
        with self.assertRaises(ValueError):
            s.read("policy.json")

    def test_resealed_wrong_identity(self):
        edits = (
            {"receipt_edit":lambda d:d["refs"].update(canonical="rules-202602030405-"+"f"*12)},
            {"receipt_edit":lambda d:d["refs"].update(commit="0"*40)},
            {"receipt_edit":lambda d:d["refs"].update(commit="a"*39)},
            {"receipt_edit":lambda d:d["refs"].update(extensions="extensions")},
            {"receipt_edit":lambda d:d["refs"].update(feed="feeds")},
            {"receipt_edit":lambda d:d["sha256"].update({"extensions-index.json":"0"*64})},
            {"receipt_edit":lambda d:d["files"]["extensions"].update({"index.json":"other.json"})},
            {"receipt_edit":lambda d:d.update(schema=True)},
            {"receipt_edit":lambda d:d.pop("refs")},
            {"receipt_edit":lambda d:d.update(refs=[])},
            {"index_edit":lambda d:d.update(checksums="../SHA256SUMS")},
            {"index_edit":lambda d:d.update(checksums_sha256="0"*64)},
            {"index_edit":lambda d:d.update(source_commit="b"*40)},
            {"index_edit":lambda d:d["core"].update(canonical_tag="rules-202602030405-"+"f"*12)},
            {"index_edit":lambda d:d["core"].update(feed_tag="feeds")},
            {"index_edit":lambda d:d["core"].update(client_checksums_sha256="d"*64)},
            {"index_edit":lambda d:d.update(groups=[])},
            {"final_edit":lambda d:d.update(tag="extensions")},
            {"final_edit":lambda d:d.update(pinned="https://example.invalid/")},
            {"final_edit":lambda d:d.update(download="https://example.invalid/")},
            {"final_edit":lambda d:d.update(unbound=True)},
        )
        for i,edits_for_link in enumerate(edits):
            self.seal(**edits_for_link)
            with self.subTest(case=i), self.assertRaises(ValueError):
                self.open()

    def test_bad_descriptor_in_archive(self):
        for edit in (dict(bytes=True),dict(bytes=0),dict(bytes=1<<25),dict(sha256="d"*64),
                     dict(path="../policy.json"),dict(path="not-listed.json")):
            self.seal(index_edit=lambda d:d["groups"]["test"]["shards"][0]["archive"]["v2ray-routing"].update(edit))
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                self.open()
        self.seal(index_edit=lambda d:d["groups"]["test"]["shards"][0]["archive"]["v2ray-routing"].update(bytes=1))
        with self.assertRaises(ValueError):
            self.open().read(self.shard)

    def test_duplicate_descriptors_and_non_object_payload(self):
        def duplicate(index):
            packs=index["groups"]["test"]["shards"]
            packs.append(packs[0])
        self.seal(index_edit=duplicate)
        with self.assertRaises(ValueError):
            self.open()
        self.seal()
        with self.assertRaises(ValueError):
            self.open().json(self.classic)

    def test_unsafe_paths_in_requests_or_in_resealed_manifests(self):
        s=self.open()
        for name in ("", ".", "..", "../private", "a/../file", "a/./file", "//server/share", "/abs",
                     "C:/a", r"C:\foo", r"\\host\file", r"sub\file", "a//b", "a/", ".hidden",
                     "x\0.json", "NUL.txt", "sub/AUX", "com1.log", "input:stream", "A.",
                     "A ", "%2e%2e/a", "CON", "index.json", "SHA256SUMS", "INDEX.JSON/a",
                     self.shard.upper(), "v2ray-routing", self.shard+"/child", "a"*513):
            with self.subTest(path=name), self.assertRaises(ValueError):
                s.read(name)
            self.seal(lines=self.lines+[digest(b"file")+"  "+name])
            with self.subTest(ledger=name), self.assertRaises(ValueError):
                self.open()

    def test_duplicate_and_invalid_checksum_records(self):
        for extra in (self.lines[0], "", "bad", "0"*63+"  item", "g"*64+"  item", "0"*64+" item",
                      "0"*64+"  extra  data", "0"*64+"  Classical/other.list"):
            self.seal(lines=self.lines+[extra])
            with self.subTest(line=extra), self.assertRaises(ValueError):
                self.open()

    def test_directory_link_is_rejected_even_with_identical_content(self):
        s = self.open()
        target = self.ext/"v2ray-routing"
        actual = self.ext.parent/"outside"
        target.rename(actual)
        if os.name=="nt":
            import _winapi
            _winapi.CreateJunction(str(actual),str(target))  # Directory reparse point without admin rights.
        else:
            target.symlink_to(actual,target_is_directory=True)
        with self.assertRaises(ValueError):
            s.read(self.shard)

    def test_symlink_and_reparse_on_every_component(self):
        original = Path.lstat
        for suspect in (self.ext.parent,self.ext,self.receipt,self.ext/"index.json",
                        self.ext/"SHA256SUMS",self.ext/self.shard):
            for attrs,mode in ((0,stat.S_IFLNK),(stat.FILE_ATTRIBUTE_REPARSE_POINT,stat.S_IFREG)):
                def lstat(path):
                    if path==suspect:
                        return SimpleNamespace(st_file_attributes=attrs,st_mode=mode)
                    return original(path)
                with self.subTest(name=suspect.name,mode=mode), patch.object(Path,"lstat",lstat), self.assertRaises(ValueError):
                    self.open().read(self.shard)

    def test_leaf_symlink_or_ordinary_hard_link(self):
        original = self.ext/self.shard
        alias = self.ext.parent/"test"
        original.rename(alias)
        if os.name!="nt":
            original.symlink_to(alias)
            with self.assertRaises(ValueError):
                self.open().read(self.shard)
            original.unlink()
        original.hardlink_to(alias)
        self.assertEqual(self.open().read(self.shard),self.original)


if __name__ == "__main__":
    unittest.main()

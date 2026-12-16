import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from routing_rules.clients.feeds import client_group, compact, curated_rows, digest, domain_tag, write
from routing_rules.delivery.feeds_publish import publish
from tests.wire_fixtures import field


class Formats(unittest.TestCase):
    def test_regex_cannot_turn_into_a_suffix(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            result = client_group(out, "Regex", {("domain_regex", r"^a[0-9]\.example$"), ("domain", "x.example")}, "inherit")
            self.assertTrue({"sing-box", "mihomo", "v2ray-routing", "egern"} <= set(result))
            if "classical" in result:
                self.assertNotIn("DOMAIN-SUFFIX,", (out / result["classical"]).read_text())
            self.assertIn("DOMAIN-REGEX,", (out / result["mihomo"]).read_text())
            with self.assertRaises(ValueError):
                curated_rows({"rules": [{"ip_cidr": ["192.0.2.1/32"], "domain": ["x.example"]}]})

    def test_ip_family_and_exact_domain(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d)
            result = client_group(out, "AdList", {("domain", "a.example"), ("domain_suffix", "b.example"),
                                                  ("ipv6", "2001:db8::/32")}, "reject")
            self.assertEqual((out / result["quantumult-x"]).read_text().splitlines(),
                             ["HOST,a.example,reject", "HOST-SUFFIX,b.example,reject", "IP6-CIDR,2001:db8::/32,reject"])
            self.assertIn("IP-CIDR6,2001:db8::/32", (out / result["classical"]).read_text())

    def test_attribute_values_survive_decode(self):
        attr = field(1, b"cn") + bytes([0x10, 0])
        record = field(2, bytes([0x08, 3]) + field(2, b"a.example") + field(3, attr))
        self.assertEqual(domain_tag(record), {("domain", "a.example"): {'{"bool":false,"key":"cn"}'}})


class Recovery(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo, self.remote = self.root / "work", self.root / "origin.git"
        subprocess.run(["git", "init", "-q", "--bare", self.remote], check=True)
        subprocess.run(["git", "init", "-q", self.repo], check=True)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.repo)
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("remote", "add", "origin", self.remote.as_posix())
        self.src = "rules-202601010101-123456789abc"

    @staticmethod
    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()

    def data(self, ordinal):
        out = self.root / str(ordinal)
        for name in ("clients", "data"):
            f = out / name / "group.txt"
            write(f, str(ordinal) + "\n")
            write(f.parent / "SHA256SUMS", f"{digest(f)}  group.txt\n")
        ch, dh = (digest(out / s / "SHA256SUMS") for s in ("clients", "data"))
        tail = hashlib.sha256((ch + dh).encode()).hexdigest()[:16]
        tag = f"feeds-{self.src[6:]}-{tail}"
        write(out / "clients/index.json", compact({"canonical_tag": self.src, "feed_tag": tag,
              "client_checksums_sha256": ch, "data_checksums_sha256": dh}))
        return out

    def current(self):
        return self.git("--git-dir", self.remote.as_posix(), "show", "refs/heads/feeds:group.txt")

    def test_failed_update_preserves_existing_branch_then_retry(self):
        def good(tag, folder, hashes):
            self.assertEqual(hashes["group.txt"], digest(folder / "group.txt"))
        one, two = self.data(1), self.data(2)
        publish(one, good, lambda: self.src)
        first = self.git("ls-remote", "origin", "refs/heads/feeds").split()[0]
        with self.assertRaisesRegex(RuntimeError, "archive upload failed"):
            def fail(*args):
                raise RuntimeError("archive upload failed")
            publish(two, fail, lambda: self.src)
        self.assertEqual(self.current(), "1")
        with self.assertRaisesRegex(ValueError, "Upstream advanced"):
            seq = iter([self.src, "newer"])
            publish(two, good, lambda: next(seq))
        self.assertEqual(self.current(), "1")
        publish(two, good, lambda: self.src)
        publish(two, good, lambda: self.src)
        self.assertEqual(self.current(), "2")
        self.assertEqual(self.git("--git-dir", self.remote.as_posix(), "show", first + ":group.txt"), "1")
        write(two / "data/group.txt", "corrupt")
        with self.assertRaisesRegex(ValueError, "Checksum failed"), patch("routing_rules.delivery.feeds_publish.remote_ref") as remote:
            publish(two, good, lambda: self.src)
        remote.assert_not_called()
        self.assertEqual(self.current(), "2")

    def test_immutable_staging_does_not_change_live_branch(self):
        one,two=self.data(1),self.data(2)
        good=lambda *args:None
        publish(one,good,lambda:self.src)
        publish(two,good,lambda:'another-source',stage_only=True)
        self.assertEqual(self.current(),'1')
        publish(two,good,lambda:self.src)
        self.assertEqual(self.current(),'2')

    def test_repromote_existing_tag_preserves_history_and_pinned_files(self):
        archive = lambda *args: None
        one, two = self.data(1), self.data(2)
        for artifact in (one, two, one):
            publish(artifact, archive, lambda: self.src)
        self.assertEqual(self.current(), "1")
        stable = "refs/heads/feeds"
        history = self.git("--git-dir", self.remote.as_posix(), "rev-list", stable).splitlines()
        self.assertEqual(len(history), 3)
        self.assertEqual(self.git("--git-dir", self.remote.as_posix(), "show", history[1] + ":group.txt"), "2")
        publish(one, archive, lambda: self.src)
        self.assertEqual(self.git("ls-remote", "origin", stable).split()[0], history[0])


if __name__ == "__main__":
    unittest.main()

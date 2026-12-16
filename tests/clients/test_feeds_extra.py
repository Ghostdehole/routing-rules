import unittest

from routing_rules.clients.feeds_extra import gitlab_records, registry


class SourceSemantics(unittest.TestCase):
    def test_gitlab_direction_wildcards_and_shared_dependencies(self):
        text = """## Hostname list

- `gitlab.com`
- `*.gitlab.com`

### Container registry hostname list

- `*.storage.googleapis.com`

## IP range

GitLab's Web/API fleet uses `34.74.90.64/28`, solely allocated to GitLab for webhooks.

- A shared frontend uses another address, `1.1.1.1/32`.
"""
        rows = gitlab_records(text)
        self.assertEqual([row["kind"] for row in rows], ["domain", "subdomains_only", "subdomains_only", "ipv4"])
        self.assertEqual(rows[-1]["scope"], "webhook_mirror_source")
        self.assertEqual(rows[2]["scope"], "registry_dependency")
        self.assertNotIn("1.1.1.1/32", {r["value"] for r in rows})
        with self.assertRaises(ValueError):
            gitlab_records(text.replace("solely allocated to GitLab", "shared with other users"))

    def test_registry_scope_and_revision_are_checked(self):
        xml = b'<registry xmlns="http://www.iana.org/assignments" id="iana-ipv4-special-registry"><updated>2025-10-09</updated></registry>'
        with self.assertRaisesRegex(ValueError, "shrank"):
            registry(xml, 4)
        with self.assertRaisesRegex(ValueError, "Incorrect"):
            registry(xml, 6)


if __name__ == "__main__":
    unittest.main()

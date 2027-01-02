"""Print reviewed public page URLs. This module never makes network requests."""
import json
import re
from urllib.parse import urlsplit

from routing_rules.checks.public_services import ROOT, load_cases


def validate_pages(spec, cases):
    """A hostname used to test a suffix is not necessarily a website."""
    if set(spec) != {"scope", "pages"} or spec["scope"] != "manual-public-pages-only":
        raise ValueError("Unexpected public page inventory")
    hosts = {row["host"]: row["expect"] for row in cases}
    ids, urls = set(), set()
    for row in spec["pages"]:
        if set(row) != {"id", "label", "url", "expect"} or not row["label"].strip():
            raise ValueError("Invalid public page metadata")
        url, key = row["url"], row["id"]
        parsed = urlsplit(url)
        if (not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", key) or key in ids or url in urls
                or url != f"https://{parsed.hostname}{parsed.path}"
                or not re.fullmatch(r"/[A-Za-z0-9_./-]*", parsed.path)
                or ".." in parsed.path or "//" in parsed.path
                or row["expect"] not in ("direct", "proxy") or hosts.get(parsed.hostname) != row["expect"]):
            raise ValueError("Invalid, duplicate or mismatched public page " + key)
        ids.add(key)
        urls.add(url)
    if not ids:
        raise ValueError("Missing public pages")
    return spec["pages"]


def load_pages():
    return validate_pages(json.loads((ROOT / "policies/public-pages.json").read_bytes()), load_cases())


if __name__ == "__main__":
    for page in load_pages():
        print(page["expect"], page["url"], page["label"], sep="\t")

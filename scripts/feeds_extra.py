"""Operator records for consumers that need protocol scope and direction."""
import base64
import gzip
import hashlib
import ipaddress
import json
import re
from pathlib import Path
from xml.etree import ElementTree

from urllib.request import Request, urlopen

IANA = "https://www.iana.org/assignments/iana-ipv{v}-special-registry/iana-ipv{v}-special-registry.xml"
NS = "{http://www.iana.org/assignments}"
GITLAB_FILE = "doc/user/gitlab_com/_index.md"
GITLAB = "https://gitlab.com/gitlab-org/gitlab"
GITLAB_API = ("https://gitlab.com/api/v4/projects/278964/repository/files/"
              "doc%2Fuser%2Fgitlab_com%2F_index.md?ref=master")


def read_input(url):
    with urlopen(Request(url, headers={"User-Agent": "Ghostdehole/routing-rules"}), timeout=35) as response:
        data = response.read(2_000_001)
    if len(data) > 2_000_000:
        raise ValueError("Upstream operator record exceeds expected size")
    return data


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def registry(xml, version):
    root = ElementTree.fromstring(xml)
    if root.get("id") != f"iana-ipv{version}-special-registry":
        raise ValueError("Incorrect IANA registry")
    updated = root.findtext(NS + "updated") or ""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", updated):
        raise ValueError("Missing IANA revision")
    notes = {n.attrib["anchor"]: " ".join("".join(n.itertext()).split())
             for n in root.findall(NS + "footnote")}
    records = {}
    for record in root.findall(f"{NS}registry/{NS}record"):
        def field(name):
            return (record.findtext(NS + name) or "").strip()

        flags = {}
        for name in ("source", "destination", "forwardable", "global", "reserved"):
            value = field(name)
            if value not in ("True", "False", "N/A", ""):
                raise ValueError(f"Unknown IANA {name} flag: {value}")
            flags[name] = {"True": True, "False": False}.get(value)
        refs = {}
        for element in record:
            keys = [ref.attrib["data"] for ref in element.iter(NS + "xref") if ref.get("type") == "note"]
            if keys:
                refs[element.tag.removeprefix(NS)] = {key: notes[key] for key in keys}
        for item in field("address").split(","):
            net = ipaddress.ip_network(item.strip(), strict=True)
            if net.version != version or net in records or not field("name"):
                raise ValueError("Invalid IANA prefix, family, or name")
            records[net] = {"prefix": str(net), "family": version, "name": field("name"),
                            "allocated": field("allocation"), "terminated": field("termination") or None,
                            "flags": flags, "notes": refs,
                            "specifications": [ref.attrib for ref in record.findall(f"{NS}spec/{NS}xref")]}
    if len(records) < 20:
        raise ValueError("Special-purpose registry shrank")
    return [records[net] for net in sorted(records)], updated


def gitlab_records(doc):
    def section(heading):
        match = re.search(r"^" + re.escape(heading) + r"\s*\n(.*?)(?=^#{2,3} |\Z)", doc, re.M | re.S)
        if not match:
            raise ValueError(f"Review GitLab documentation heading {heading}")
        return match[1]

    rows = []
    for heading, purpose in (("## Hostname list", "web_destination"),
                             ("### Container registry hostname list", "registry_dependency")):
        items = [line for line in section(heading).splitlines() if line.startswith("- ")]
        if not items:
            raise ValueError("GitLab returned no required hostnames")
        for line in items:
            m = re.fullmatch(r"- `(\*\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)+)`", line)
            if not m:
                raise ValueError("Review a changed GitLab hostname entry")
            rows.append({"kind": "subdomains_only" if m[1] else "domain", "value": m[2], "scope": purpose})
    paragraph = section("## IP range").strip().split("\n\n", 1)[0]
    if not all(term in paragraph for term in ("Web/API", "solely allocated to GitLab", "webhooks")):
        raise ValueError("Review GitLab range ownership or connection direction")
    prefixes = re.findall(r"`([0-9a-fA-F:./]+)`", paragraph)
    if not prefixes:
        raise ValueError("No GitLab Web/API egress CIDRs")
    for prefix in prefixes:
        ip = ipaddress.ip_network(prefix, strict=True)
        if not ip.is_global or ip.prefixlen < (16 if ip.version == 4 else 32):
            raise ValueError("Unexpected GitLab prefix scope")
        rows.append({"kind": f"ipv{ip.version}", "value": str(ip), "scope": "webhook_mirror_source"})
    return rows


def write_lines(path, rows):
    raw = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for r in rows)
    path.write_bytes(gzip.compress(raw.encode(), compresslevel=9, mtime=0))


def write_json(path, record):
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


def export_extra(data: Path, source: Path):
    special, references = [], []
    for version in (4, 6):
        url = IANA.format(v=version)
        raw = read_input(url)
        rows, date = registry(raw, version)
        special.extend(rows)
        name = f"iana-ipv{version}-registry.xml"
        (data / name).write_bytes(raw)
        references.append({"url": url, "updated": date, "sha256": checksum(raw), "snapshot": name})
    write_lines(data / "iana-special.ndjson.gz", special)
    write_json(data / "iana-provenance.json", {
        "schema": 1, "sources": references, "attribution": "IANA and IETF",
        "license": "CC0-1.0", "license_url": "https://www.iana.org/help/licensing-terms",
        "semantics": "Use the longest applicable prefix. Null means unspecified or not applicable. "
                     "Flags and footnotes describe protocol properties; a special-purpose prefix alone is not a routing action."})

    metadata = json.loads(read_input(GITLAB_API))
    commit = metadata["last_commit_id"]
    raw = base64.b64decode(metadata["content"], validate=True)
    if (metadata["file_path"] != GITLAB_FILE or not re.fullmatch("[0-9a-f]{40}", commit)
            or checksum(raw) != metadata["content_sha256"]):
        raise ValueError("GitLab pinned document integrity check failed")
    scoped = gitlab_records(raw.decode("utf-8"))
    write_lines(data / "gitlab-service-scope.ndjson.gz", scoped)
    write_json(data / "gitlab-provenance.json", {
        "schema": 1, "url": f"{GITLAB}/-/blob/{commit}/{GITLAB_FILE}", "revision": commit, "sha256": checksum(raw),
        "attribution": "GitLab and contributors; structured adaptation by Ghostdehole/routing-rules",
        "license": "CC-BY-SA-4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "terms_source": f"{GITLAB}/-/blob/{commit}/CONTRIBUTING.md",
        "semantics": "Hostname wildcard excludes apex; registry dependencies can be shared. "
                     "Webhook/mirror networks identify source traffic and must not route browser destinations."})
    return {"iana_special_records": len(special), "gitlab_service_records": len(scoped)}

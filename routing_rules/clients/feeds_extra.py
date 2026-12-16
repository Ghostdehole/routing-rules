"""Operator records for consumers that need protocol scope and direction."""
import base64
import gzip
import hashlib
import ipaddress
import json
import re
from pathlib import Path
from xml.etree import ElementTree

from routing_rules.core.geo import cidrs, tags
from routing_rules.core.supplement import intervals, intersection

IANA = "https://www.iana.org/assignments/iana-ipv{v}-special-registry/iana-ipv{v}-special-registry.xml"
NS = "{http://www.iana.org/assignments}"
GITLAB_FILE = "doc/user/gitlab_com/_index.md"
GITLAB = "https://gitlab.com/gitlab-org/gitlab"
GITLAB_API = ("https://gitlab.com/api/v4/projects/278964/repository/files/"
              "doc%2Fuser%2Fgitlab_com%2F_index.md?ref=master")


def read_input(url):
    from routing_rules.mainland.sources import fetch
    return fetch(url, 2_000_000)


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


def official_sets(data):
    """Index every official SRS at a pinned commit; leave upstream distribution terms intact."""
    items, sources = [], {}
    for family, example in (("geosite", "youtube"), ("geoip", "cn")):
        repo = f"SagerNet/sing-{family}"
        api = "https://api.github.com/repos/" + repo
        head = json.loads(read_input(api + "/git/ref/heads/rule-set"))["object"]
        commit = head["sha"]
        if head["type"] != "commit" or not re.fullmatch("[0-9a-f]{40}", commit):
            raise ValueError("Invalid SagerNet rule-set revision")
        tree = json.loads(read_input(f"{api}/git/trees/{commit}?recursive=1"))
        if tree["truncated"]:
            raise ValueError("Incomplete SagerNet rule-set tree")
        subset = []
        for obj in tree["tree"]:
            name = obj["path"]
            if not name.endswith(".srs"):
                continue
            if (obj["type"] != "blob" or not re.fullmatch(r"[a-zA-Z0-9@!_./+-]+\.srs", name)
                    or ".." in name.split("/") or not re.fullmatch("[a-f0-9]{40}", obj["sha"])
                    or obj["size"] <= 0):
                raise ValueError("Unrecognized official rule file")
            subset.append({"source": repo, "path": name, "commit": commit, "git_blob_sha1": obj["sha"],
                           "size": obj["size"], "url": f"https://raw.githubusercontent.com/{repo}/{commit}/{name}"})
        if len(subset) < (1000 if family == "geosite" else 200):
            raise ValueError("Official SRS catalog shrank unexpectedly")
        sample = next(row for row in subset if row["path"] == f"{family}-{example}.srs")
        payload = read_input(sample["url"])
        git_hash = hashlib.sha1(b"blob " + str(len(payload)).encode() + b"\0" + payload).hexdigest()
        if not payload.startswith(b"SRS") or len(payload) != sample["size"] or git_hash != sample["git_blob_sha1"]:
            raise ValueError("Official binary example differs from its pinned Git tree")
        sources[repo] = {"commit": commit, "tree": tree["sha"], "binary_count": len(subset),
                         "checked_binary": sample["path"], "checked_sha256": checksum(payload)}
        items.extend(subset)
    write_lines(data / "sagernet-official-index.ndjson.gz", sorted(items, key=lambda row: (row["source"], row["path"])))
    write_json(data / "sagernet-provenance.json", {"sources": sources,
               "scope": "Official binary references and Git object identifiers. Upstream files and their licenses remain at the source."})
    return len(items)


def mainland_bgp(data, source):
    repo = "misakaio/chnroutes2"
    commit = json.loads(read_input(f"https://api.github.com/repos/{repo}/git/ref/heads/master"))["object"]["sha"]
    if not re.fullmatch("[0-9a-f]{40}", commit):
        raise ValueError("Invalid CN BGP source revision")
    base = f"https://raw.githubusercontent.com/{repo}/{commit}/"
    rights = read_input(base + "LICENSE")
    attribution = read_input(base + "README.md")
    if (rights != (Path(__file__).resolve().parents[2]/"licenses/Misaka-CC-BY-SA-4.0.txt").read_bytes()
            or b"https://creativecommons.org/licenses/by-sa/2.0/" not in attribution):
        raise ValueError("Misaka redistribution terms changed. Review before updating.")
    url = base + "chnroutes.txt"
    raw = read_input(url)
    prefixes = [ipaddress.IPv4Network(line) for line in raw.decode("ascii").splitlines()
                if line and not line.startswith("#")]
    if len(prefixes) < 1000 or len(prefixes) != len(set(prefixes)) or any(n.prefixlen == 0 for n in prefixes):
        raise ValueError("Unexpected mainland BGP input size or default route")
    geodata = (source / "geoip.dat").read_bytes()
    country = intervals(cidrs(tags(geodata)["cn"]))[4]
    common = []
    for first, last in intersection(intervals(prefixes)[4], country):
        common.extend(str(net) for net in ipaddress.summarize_address_range(
            ipaddress.IPv4Address(first), ipaddress.IPv4Address(last)))
    if not 1000 <= len(common) < 100000:
        raise ValueError("Unexpected mainland consensus size")
    write_json(data / "cn-bgp-agreement.json", {"version": 3, "rules": [{"ip_cidr": common}]})
    write_json(data / "cn-bgp-provenance.json", {
        "schema": 1, "license": "CC-BY-SA-4.0", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/",
        "source_license": f"https://github.com/{repo}/blob/{commit}/LICENSE",
        "source_readme": f"https://github.com/{repo}/blob/{commit}/README.md",
        "license_sha256": checksum(rights), "readme_sha256": checksum(attribution),
        "source_notices": ["CC-BY-SA-4.0 (root LICENSE)", "CC-BY-SA-2.0 (README link)"],
        "changes": "Intersection only. CC BY-SA 4.0 applies to this adaptation. No upstream relicensing or extra direct prefixes.",
        "attribution": "Misaka Network, Inc. chnroutes2 and contributors; intersected with the canonical CN database by Ghostdehole/routing-rules",
        "url": url, "revision": commit, "sha256": checksum(raw), "observed_prefixes": len(prefixes),
        "canonical_input": "geoip.dat#cn", "canonical_sha256": checksum(geodata),
        "semantics": "IPv4-only intersection of observed CN routing and the release's CN group. "
                     "Optional IP fallback after more specific platform and domain matches. Coverage is intentionally conservative."})
    return len(common)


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
    return {"iana_special_records": len(special), "gitlab_service_records": len(scoped),
            "sagernet_official_files": official_sets(data),
            "cn_bgp_agreement_prefixes": mainland_bgp(data, source)}

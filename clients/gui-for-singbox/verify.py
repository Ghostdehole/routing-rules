"""Validate the GUI script against one real release. No GUI settings or devices are opened."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import nullcontext
from functools import cache
from http.client import IncompleteRead
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import time
from types import SimpleNamespace
import urllib.request

import edition
from loopback import check_directory_files, exercise, exercise_directory, isolate_native, lab

HERE = Path(__file__).resolve().parent
TOOLS = Path(os.getenv("ROUTING_TOOLS", HERE.parents[1] / ".cache" / "p2tools")).resolve()
REPO = "Ghostdehole/routing-rules"
LIMITS = {"release.json": 512_000, "policy.json": 4 << 20, "catalog.json": 4 << 20, "router-manifest.json": 512_000,
          "router.tar.gz": 12 << 20}
URL = f"https://raw.githubusercontent.com/{REPO}/feeds/"
CORES = {"sing-box": "1.14.9", "sing-box-compat": "1.14.7"}
READER = TOOLS / ("sing-box.exe" if os.name == "nt" else "sing-box")
REVIEWED = {"reviewed-world-specific": "default", "reviewed-cn": "direct", "reviewed-cn-specific": "direct",
            "reviewed-world": "default", "reviewed-world-late": "default"}


def check_reviewed_order(plan, *, native=False):
    """Check the projection independently of the JS template and of router priorities."""
    rows = [r for r in plan if r[0].startswith("reviewed-")]
    if not rows:
        return False
    expected = [[key, "names", direction, f"sing-box/{key}.srs"] for key, direction in REVIEWED.items()
                if native or key != "reviewed-cn"]
    if rows != expected:
        raise ValueError(f"Incomplete or unexpected regional projection: {rows}")
    names = [r[0] for r in plan]
    anchors = [("reviewed-cn-specific", "reviewed-world", "shopping-cn"),
               ("reviewed-world-late", "PfDomainsCn")]
    if native:
        anchors.insert(0, ("PfSteamCommunity", "reviewed-world-specific", "reviewed-cn"))
    else:
        anchors[0] = ("reviewed-world-specific", *anchors[0])
    for block in anchors:
        start = names.index(block[0]) if block[0] in names else -1
        if any(names.count(k) != 1 for k in block) or names[start:start + len(block)] != list(block):
            raise ValueError(f"Regional rule out of place: {block}")
    return True


def digest(data):
    return hashlib.sha256(data).hexdigest()


def contents_fallback(url):
    """Allow only the files and immutable tags selected by the release receipt."""
    root = f"https://raw.githubusercontent.com/{REPO}/"
    if not url.startswith(root):
        return None
    tag, _, name = url[len(root):].partition("/")
    if not re.fullmatch(r"(?:feeds|extensions)-\d{12}-[0-9a-f]{12}-[0-9a-f]{16}", tag):
        return None
    if name not in {"index.json", "SHA256SUMS"} and not (
        tag.startswith("extensions-") and re.fullmatch(r"sing-box/[a-z0-9-]+\.srs", name)
    ):
        return None
    return f"https://api.github.com/repos/{REPO}/contents/{name}?ref={tag}"


def fetch(url, limit):
    alternate = contents_fallback(url)
    for n, source in enumerate((url, alternate or url, url)):
        try:
            headers = {"User-Agent": "routing-rules-desktop-check"}
            if source != url:
                headers["Accept"] = "application/vnd.github.raw+json"
                print("Retrying pinned rule file via GitHub Contents:", source, flush=True)
            req = urllib.request.Request(source, headers=headers)
            with urllib.request.urlopen(req, timeout=40) as response:
                data = response.read(limit + 1)
                if len(data) > limit:
                    raise ValueError("Release asset too large")
                length = response.headers.get("Content-Length")
                if length is not None and len(data) != int(length):
                    raise IncompleteRead(data)
            return data
        except (OSError, IncompleteRead):
            if n == 2:
                raise
            time.sleep(2 ** n)


def check_publication(meta, receipt, manifest=None, published_by=None):
    """Bind every replay to its release commit, and follow-ups to the triggering run."""
    target = meta.get("target_commitish")
    refs = receipt.get("refs")
    if (not isinstance(target, str) or not re.fullmatch(r"[0-9a-f]{40}", target)
            or not isinstance(refs, dict) or refs.get("commit") != target):
        raise ValueError("Invalid or mismatched release commit")
    if published_by is None:
        return
    commit, run, attempt = published_by
    build = manifest.get("build") if isinstance(manifest, dict) else None
    if (commit != target or not isinstance(run, str) or not re.fullmatch(r"[1-9][0-9]*", run)
            or not isinstance(build, dict) or build.get("commit") != commit or build.get("run") != run):
        raise ValueError("The public release does not belong to the triggering refresh")
    # Re-running a failed publish job can reuse a successful build from the
    # same run. Record both attempts; never accept a future or missing build.
    built = build.get("attempt")
    if (not all(isinstance(v, str) and re.fullmatch(r"[1-9][0-9]*", v) for v in (built, attempt))
            or int(built) > int(attempt)):
        raise ValueError("Missing or inconsistent upstream build attempt")
    return {"commit": commit, "run": run, "build_attempt": built, "trigger_attempt": attempt}


def release(directory, release_meta=None, published_by=None, *, provenance=None):
    def read(name, url, limit):
        if name == "latest.json" and release_meta is not None:
            path = release_meta
        elif directory is not None:
            path = directory / name
        else:
            return fetch(url, limit)
        if path.stat().st_size > limit:
            raise ValueError(name)
        return path.read_bytes()

    meta = json.loads(read("latest.json", f"https://api.github.com/repos/{REPO}/releases/latest", 2 << 20))
    tag = meta["tag_name"]
    if not re.fullmatch(r"rules-\d{12}-[a-f0-9]{12}", tag) or meta.get("draft") or meta.get("prerelease"):
        raise ValueError("Expected a stable rules release")
    assets = {row["name"]: row for row in meta["assets"]}
    raw = {}
    limits = dict(LIMITS)
    if published_by is not None:
        limits["manifest.json"] = 4 << 20
    for name, limit in limits.items():
        data = read(name, f"https://github.com/{REPO}/releases/download/{tag}/{name}", limit)
        if len(data) != assets[name]["size"] or "sha256:" + digest(data) != assets[name]["digest"]:
            raise ValueError(f"GitHub digest mismatch for {name}")
        raw[name] = data
    manifest = json.loads(raw["release.json"])
    for name, data in raw.items():
        if name != "release.json" and digest(data) != manifest["sha256"][name]:
            raise ValueError(f"Mixed releases for {name}")
    build_manifest = json.loads(raw["manifest.json"]) if published_by is not None else None
    verified = check_publication(meta, manifest, build_manifest, published_by)
    if published_by is not None:
        if provenance is not None:
            provenance.update(verified)
        print("Verified upstream refresh:", *published_by[:2], tag,
              "build attempt", verified["build_attempt"], "trigger attempt", verified["trigger_attempt"], flush=True)
    bundle = json.loads(raw["router-manifest.json"])
    assert manifest["refs"]["canonical"] == bundle["canonical_tag"] == tag
    assert digest(raw["router.tar.gz"]) == bundle["router"]["sha256"]
    feed = manifest["refs"]["feed"]
    assert re.fullmatch(r"feeds-[0-9a-f-]+", feed)
    pinned = f"https://raw.githubusercontent.com/{REPO}/{feed}/"
    index = read("index.json", pinned + "index.json", 2 << 20)
    assert digest(index) == manifest["refs"]["feed_index_sha256"]
    index = json.loads(index)
    assert index["stable"] == URL and index["canonical_tag"] == tag and index["feed_tag"] == feed
    checksums = read("SHA256SUMS", pinned + "SHA256SUMS", 4 << 20)
    assert digest(checksums) == index["client_checksums_sha256"]
    sums = {name: sha for sha, name in (line.split("  ", 1) for line in checksums.decode().splitlines())}
    print(f"Release {tag}, {len(raw)} assets and pinned feeds manifest verified", flush=True)
    return json.loads(raw["policy.json"]), json.loads(raw["catalog.json"]), bundle, raw["router.tar.gz"], sums, manifest["refs"]


def extensions(directory, refs, base, sums):
    """Read exactly the edition sealed by this release. Never trust an index-provided origin."""
    tag = refs["extensions"]
    assert re.fullmatch(r"extensions-\d{12}-[a-f0-9]{12}-[0-9a-f]{16}", tag)
    root = f"https://raw.githubusercontent.com/{REPO}/{tag}/"

    def read(name, sha):
        assert re.fullmatch(r"[0-9a-f]{64}", sha)
        payload = (directory / name).read_bytes() if directory else fetch(root + name, 3 << 20)
        assert len(payload) <= 3 << 20 and digest(payload) == sha, f"Invalid extension asset {name}"
        return payload

    raw = read("index.json", refs["extensions_index_sha256"])
    x = json.loads(raw)
    assert x["pinned"] == root and x["tag"] == tag
    assert x["core"]["canonical_tag"] == refs["canonical"] and x["core"]["feed_tag"] == refs["feed"]
    assert x["core"]["client_checksums_sha256"] == digest(sums)
    (base / "extensions.json").write_bytes(raw)
    checks = read("SHA256SUMS", x["checksums_sha256"])
    indexed = {path: sha for sha, path in (line.split("  ", 1) for line in checks.decode().splitlines())}
    names = ("balanced-combined", "phishing-active", "global-pro", "cn-app-lite")
    groups = x["groups"]
    parts = [s for k in names for s in groups[k]["shards"]] + groups[names[0]]["ad_guards"]
    assert 6 <= len(parts) <= 130

    def load(row):
        info = row["files"]["srs"]
        path = info["path"]
        assert re.fullmatch(r"sing-box/[a-z0-9-]+\.srs", path) and path == "sing-box/" + row["id"] + ".srs"
        assert indexed[path] == info["sha256"]
        data = read(path, info["sha256"])
        assert data.startswith(b"SRS") and len(data) == info["bytes"]
        return "extensions/" + path, data

    with ThreadPoolExecutor(max_workers=5) as pool:
        files = dict(pool.map(load, parts))
    assert len(files) == len(parts) and sum(map(len, files.values())) <= 12 << 20
    print("Desktop sidecars and expiry reserves:", len(files), "SRS verified against", tag, flush=True)
    return files, x


def finite_suffixes(key, pattern):
    """Expand a bounded label family for comparison only. Never rewrite the SRS."""
    prefix = r"(^|\.)"
    if (not isinstance(pattern, str) or len(pattern) > 512 or not pattern.startswith(prefix)
            or not pattern.endswith("$") or not re.fullmatch(r"(?:[a-z0-9_()\[\]|-]|\\\.)+",
                                                             pattern[len(prefix):-1])):
        raise ValueError(f"Unsupported rule in reordered service {key}, review required")
    # Reuse the same parser as the lossless export. No covering context, sampling,
    # partial anchoring, unbounded repeats or keyword projections are permitted.
    root = str(HERE.parents[1])
    if root not in sys.path:
        sys.path.insert(0, root)
    from routing_rules.clients.feeds_quantumult import qx_terms
    entries = qx_terms("domain_regex", pattern)
    if not entries or any(kind != "HOST-SUFFIX" for kind, _ in entries):
        raise ValueError(f"Unsupported rule in reordered service {key}, review required")
    return {value for _, value in entries}


def domain_terms(key, rules):
    """Prove disjointness only after reducing every positive term to exact/suffix form."""
    exact, suffix = set(), set()
    remaining = 4096
    for row in rules:
        if not row or set(row) - {"domain", "domain_suffix", "domain_regex"}:
            raise ValueError(f"Unsupported rule in reordered service {key}, review required")
        if "domain_regex" in row:
            patterns = row["domain_regex"]
            if isinstance(patterns, str):
                patterns = [patterns]
            if not isinstance(patterns, list) or not patterns:
                raise ValueError(f"Empty or malformed regex in reordered service {key}")
            for pattern in patterns:
                expanded = finite_suffixes(key, pattern)
                remaining -= len(expanded)
                if remaining < 0:
                    raise ValueError(f"Expansion limit in reordered service {key}, review required")
                suffix.update(expanded)
        for field, terms in (("domain", exact), ("domain_suffix", suffix)):
            values = row.get(field, [])
            if field in row and (not isinstance(values, (str, list)) or not values):
                raise ValueError(f"Empty or malformed domain in reordered service {key}")
            for value in [values] if isinstance(values, str) else values:
                if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9_-]+(?:\.[a-zA-Z0-9_-]+)*", value):
                    raise ValueError(f"Unsupported domain in reordered service {key}")
                terms.add(value.lower())
    if not exact and not suffix:
        raise ValueError(f"Empty reordered service {key}")
    return exact, suffix


def check_swaps(pairs, decode, precedence):
    # Children promoted immediately before their parent travel with it in the
    # full preset. Check the whole block as well as the compact catalog.
    @cache
    def block(key):
        exact, suffix = set(), set()
        for service in [key, *precedence["before"].get(key, [])]:
            if service in precedence["rejectByDefault"]:
                raise ValueError(f"Reject priority changed at {service}, review required")
            names, roots = domain_terms(service, decode(service))
            exact.update(names)
            suffix.update(roots)
        return exact, suffix

    for a, b in pairs:
        left, right = block(a), block(b)
        for (names, roots), (other, suffixes) in ((left, right), (right, left)):
            for name in names | roots:
                parts = name.split(".")
                if name in other or any(".".join(parts[i:]) in suffixes for i in range(len(parts))):
                    raise ValueError(f"Directory priority conflict: {a} / {b} at {name}, review required")
        print(f"Retaining reviewed order for disjoint services {a} / {b}", flush=True)


def check_directory_priority(released, rendered, additions, files):
    source = (HERE / "on-generate.js").read_text(encoding="utf-8")
    reviewed = [r[0] for r in json.loads(edition.table(source, "catalog"))]
    assert [k for k in rendered if k not in additions] == reviewed, "Reviewed catalog order changed"
    assert all(a == b for a, b in zip(released, rendered, strict=True) if a in additions or b in additions), (
        "New service moved out of its release slot")
    if released == rendered:
        return
    with tempfile.TemporaryDirectory(prefix="desktop-order-") as tmp:
        def decode(key):
            binary, output = Path(tmp) / "rule.srs", Path(tmp) / "rule.json"
            binary.write_bytes(files[f"sing-box/{key}.srs"])
            output.unlink(missing_ok=True)
            subprocess.run([READER, "rule-set", "decompile", "-o", output, binary],
                           check=True, timeout=15, stdout=subprocess.DEVNULL)
            return json.loads(output.read_bytes())["rules"]

        check_swaps(edition.priority_swaps(released, rendered), decode, json.loads((HERE / "precedence.json").read_bytes()))


def check_plan(result, platforms, catalog, bundle, data, additions):
    labels, config = result["labels"], result["config"]
    aligned = check_reviewed_order(result["plan"])
    directions = {row["id"]: row["outbound"] for row in platforms}
    assert len(directions) == len(platforms) == len(set(labels.values()))
    assert set(labels) == set(directions), "Review added or removed platform IDs"
    assert all(re.search(r"[\u4e00-\u9fff]", text) for text in labels.values())
    aliases = {"PfSteamCommunity": "PfSteam", "PfSteamStore": "PfSteam", "PfAppleIntelligence": "PfApple"}
    assert set(bundle["profile_promotions"]) == set(aliases)
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        members = {}
        total = 0
        for member in tar:
            total += member.size
            if (not member.isfile() or member.name in members or member.size > 4 << 20
                    or total > 64 << 20 or len(members) > 5000):
                raise ValueError("Invalid rule archive")
            members[member.name] = member
        # Read by verified content hash. Never extract archive paths to disk.
        layout = tar.extractfile(members["layout.json"]).read()
        assert digest(layout) == bundle["router"]["layout_sha256"]
        manifest = json.loads(layout)
        assert manifest["canonical_tag"] == bundle["canonical_tag"]

        def read(key):
            sha = manifest["links"][key]
            item = tar.extractfile(members["objects/" + sha]).read()
            if digest(item) != sha:
                raise ValueError(key)
            return item

        policy = json.loads(read("policy.json"))
        slots = {slot["id"]: slot for slot in policy["optional_slots"]}
        paths = {p for p in manifest["links"] if p.startswith("sing-box/reviewed-")}
        required = {f"sing-box/{k}.srs" for k in REVIEWED} if aligned else set()
        if paths != required or slots.keys() & REVIEWED.keys():
            raise ValueError(f"Unexpected regional router assets or slots: {sorted(paths ^ required)}")
        assert len(slots) == len(policy["optional_slots"]), "Duplicate optional slots"
        assigned = additions.keys() & (slots.keys() | aliases.keys())
        assert not assigned, f"New privileged slots need review {sorted(assigned)}"
        assert {r["id"] for r in platforms if r.get("locked") or r.get("private")} == {
            "PfLocalDirect", "PfWechat", "PfEducationBistu", "PfEducationChaoxing"}
        released = [row["id"] for row in catalog]
        rendered = [row[0] for row in result["catalog"]]
        assert len(released) == len(set(released)), "Duplicate catalog IDs in release"
        assert len(rendered) == len(set(rendered)), "Duplicate catalog IDs in desktop template"
        assert set(released) == set(rendered), (
            f"Catalog mismatch (release {len(released)}, template {len(rendered)}), "
            f"missing {sorted(set(released) - set(rendered))}, stale {sorted(set(rendered) - set(released))}")
        assert not (set(directions) & {row["id"] for row in catalog})
        assert [r["rank"] for r in catalog] == sorted(r["rank"] for r in catalog)
        optional = {}
        controls = 0
        by_id = {row[0]: row for row in result["catalog"]}
        for row in catalog:
            key = row["id"]
            actual = by_id[key]
            assert re.fullmatch(r"Pf[A-Za-z0-9]+", key), key
            assert row["outbound"] == "inherit" and not row["ips"] and not row.get("locked") and not row.get("private")
            before = {"before_world": "PfOverseasRegion", "before_proxyfront": "hong-kong"}[row["position"]]
            if key in slots:
                before = slots[key]["before"]
                assert slots[key]["file"] == f"sing-box/{key}.srs" and slots[key]["part"] == "names"
                assert (slots[key]["choices"] == ["reject"]) == (before == "PfAdsSafe")
            if key in aliases:
                before = ""
            wanted = [key, row["label"], before]
            if row.get("aliases"):
                wanted.append(" ".join(row["aliases"]))
            assert actual == wanted, f"Directory drift at {key}, expected {wanted!r}, got {actual!r}"
            controls += int(before == "PfAdsSafe")
            name = f"sing-box/{key}.srs"
            optional[name] = read(name)
            assert optional[name].startswith(b"SRS")
        assert controls == 168
        check_directory_priority(released, rendered, additions, optional)
        # The full desktop preset opts into the same extra router slot as
        # the enhanced profile. This file is independent of the optional
        # advertising bundle and must have the very same bytes on both ends.
        domestic = slots["ads-cn-extra"]
        assert (domestic["before"], domestic["choices"], domestic["part"], domestic["file"]) == (
            "PfAdsSafe", ["reject"], "names", "sing-box/ads-cn-extra.srs")
        assert next(r["id"] for r in policy["order"] if r["priority"] == domestic["base_priority"]) == "PfAdsSafe"
        optional[domestic["file"]] = read(domestic["file"])
        assert optional[domestic["file"]].startswith(b"SRS")
        if aligned:
            # Desktop-only. Do not insert it into the compact router policy.
            name = "sing-box/reviewed-cn.srs"
            optional[name] = read(name)
            assert optional[name].startswith(b"SRS")
        print(f"Directory: {len(catalog) + len(platforms) - 4 - controls} outbound choices + {controls} controls")
        ordered = policy["order"]
        assert len(ordered) == len(result["plan"])
        seen = set()
        blobs = {}
        for i, row in enumerate(ordered, start=1):
            assert row["priority"] == i
            key, kind, direction = row["id"], row["part"], row["outbound"]
            assert kind in {"names", "ranges", "transport", "protocol"}
            value = row["protocol"] if kind == "protocol" else row["file"]
            actual = result["plan"][i - 1]
            assert actual == [key, kind, direction, value], f"Policy drift at {i}, expected {key}/{kind}, got {actual!r}"
            fields = {"priority", "id", "outbound", "part", "protocol" if kind == "protocol" else "file"}
            if "dns_rcode" in row:
                assert kind == "names" and direction == "reject" and row["dns_rcode"] == "NXDOMAIN"
                fields.add("dns_rcode")
            assert set(row) == fields | ({"dns"} if kind == "names" else set()), (i, key, set(row))
            if kind == "names":
                assert row["dns"] == {"direct": "adg", "reject": "reject"}.get(direction, "remote")
            if key.startswith("Pf"):
                owner = aliases.get(key, key)
                assert directions[owner] == direction
                seen.add(owner)
            if kind != "protocol":
                assert re.fullmatch(r"(?:split|sing-box|network)/[A-Za-z0-9_.-]+\.srs", value)
                blob = read(value)
                assert blob[:3] == b"SRS" and value not in blobs
                blobs[value] = blob
        assert seen == set(labels)
        assert {s["url"] for s in config["route"]["rule_set"] if s["tag"].startswith("rr.")} == {
            URL + file for file in blobs}
    print("GUI", result["info"], "all bindings and policies verified", flush=True)
    files = {**blobs, **optional}
    check_directory_files(result, URL, files)
    return files


def check_maintenance(plan, guide=None):
    """Treat the documented priority rows as assertions about the generated template."""
    if guide is None:
        guide = (HERE.parents[1] / "AGENTS.md").read_text(encoding="utf-8")
    sections = re.findall(r"<!-- native-priorities -->\n(.*?)<!-- /native-priorities -->", guide, re.S)
    if len(sections) != 1:
        raise ValueError("Missing or repeated native priority contract in AGENTS.md")
    entries = [[part.strip() for part in row.strip("|").split("|")]
               for row in sections[0].splitlines()[2:] if row.strip()]
    watched = {(k, part) for k, part, _ in entries}
    required = {"PfWechat", "PfEducationBistu", "PfEducationChaoxing", "PfAdsSafe", "PfTaboola",
                "dns-public-cn", "dns-public-world", "firefox-canary", "dot-doq", "rtc-world", "ads-cn-extra"}
    if any(r[0] in REVIEWED for r in plan):
        required.update(REVIEWED)
    else:
        # A complete pre-review release has no regional rows in either plane.
        entries = [r for r in entries if r[0] not in REVIEWED]
    actual = [row[:3] for row in plan if row[0] in required or tuple(row[:2]) in watched]
    if entries != actual or not required <= {r[0] for r in entries}:
        raise ValueError("AGENTS.md does not match the native preset priority, type or direction")
    check_reviewed_order(plan, native=True)
    for path in re.findall(r"\]\(([^)]+)\)", guide):
        if "://" in path:
            continue
        source = (HERE.parents[1] / path.split("#", 1)[0]).resolve()
        if not source.is_relative_to(HERE.parents[1]) or not source.is_file():
            raise ValueError(f"Broken maintenance reference: {path}")


def check_native(base, result, native, sidecar):
    """Recompute the full projection independently from the pinned release rows."""
    labels = json.loads((base / "native-labels.json").read_bytes())
    plan = json.loads((base / "native-plan.json").read_bytes())
    check_maintenance(plan)
    aligned = check_reviewed_order(result["plan"])
    locked = {"PfLocalDirect", "PfWechat", "PfEducationBistu", "PfEducationChaoxing"}
    expected = set(result["labels"]) - locked
    extra = {}
    for key, _, before, *_ in result["catalog"]:
        if before == "PfAdsSafe":
            continue
        expected.add(key)
        if before:
            extra.setdefault(before, []).append([key, "names", "default", f"sing-box/{key}.srs"])
    assert set(labels) == expected, f"Selector mismatch {sorted(set(labels) ^ expected)}"
    assert len(expected) == len(set(labels.values())), "Duplicate native selector titles"
    assert all(re.search(r"[\u4e00-\u9fff]", title) for title in labels.values())
    order = []
    for row in result["plan"]:
        order.extend(extra.pop(row[0], []))
        order.append(row)
    assert not extra
    moves = json.loads((HERE / "precedence.json").read_bytes())
    anchor_ids = [item for group in moves["before"].values() for item in group]
    assert len(anchor_ids) == len(set(anchor_ids))
    assert set(anchor_ids) <= {r[0] for r in result["catalog"] if r[2] and r[2] != "PfAdsSafe"}
    assert moves["rejectByDefault"] == moves["before"]["PfAdsSafe"] == ["PfTaboola"]
    for target, anchors in moves["before"].items():
        for service in anchors:
            index = next(i for i, row in enumerate(order) if row[0] == service)
            slot = order.pop(index)
            if service == "PfTaboola":
                slot[2] = "reject"
            target_index = next(i for i, row in enumerate(order) if row[0] == target and row[1] == "names")
            order.insert(target_index, slot)
    unfolded = len(result["plan"]) + sum(bool(r[2]) and r[2] != "PfAdsSafe" for r in result["catalog"])
    assert len(order) == unfolded
    protected = next(i for i, row in enumerate(order) if row[:2] == ["PfAdsSafe", "names"])
    order.insert(protected, ["ads-cn-extra", "names", "reject", "sing-box/ads-cn-extra.srs"])
    if aligned:
        early = next(i for i, row in enumerate(order) if row[0] == "reviewed-world-specific")
        specific = order.pop(early)
        after = next(i for i, row in enumerate(order) if row[:2] == ["PfSteamCommunity", "names"])
        order[after + 1:after + 1] = [specific, ["reviewed-cn", "names", "direct", "sing-box/reviewed-cn.srs"]]
    from first_hit import COVERED
    assert set(COVERED) <= {key + "." + part for key, part, *_ in order}
    encrypted = {"dns-public-cn": "direct", "dns-public-world": "default", "dot-doq": "default"}
    order = [[key, part, encrypted.get(key, outbound), path] for key, part, outbound, path in order
             if key + "." + part not in COVERED]
    assert order == plan and len(order) == unfolded + 1 + int(aligned) - len(COVERED)
    # The generated binding order, rather than the rule-set inventory order,
    # determines the first hit. Read both planes even on the pre-release path.
    names = [f"rr.{k}.names" for k, part, *_ in order if part == "names"]
    for section in ("route", "dns"):
        bound = [r["rule_set"] for r in native[section]["rules"]
                 if any(t.startswith("rr.") and t.endswith(".names") for t in r.get("rule_set", []))]
        if bound != [[tag] for tag in names]:
            raise ValueError(f"Generated {section} does not follow the full native domain plan")
    # Moving blanket brand rules ahead of mainland exceptions changes both
    # the selected outbound and DNS even though every platform still exists.
    positions = {key: i for i, (key, part, *_) in enumerate(order) if part == "names"}
    for service in ("PfAsus", "PfIntel", "PfMicrosoftDev", "PfAmd", "PfQualcomm", "PfHsbc"):
        assert max(positions[k] for k in ("bank-cn", "ntp-cn", "PfDomesticRegion")) < positions[service]
        assert positions[service] < positions["PfMicrosoft"]
    rr = [s for s in native["route"]["rule_set"] if s["tag"].startswith("rr.")]
    files = {f"rr.{k}.{part}": URL + path for k, part, _, path in order if part != "protocol"}
    assert len(rr) == len(files) == len(order) - 1 and {s["tag"]: s["url"] for s in rr} == files
    assert all(s["type"] == "remote" and s["format"] == "binary" and s["update_interval"] == "1d" for s in rr)
    assert sum(r[1] == "names" for r in order) == len(files) - 18 - 2
    assert sum(r[1] == "ranges" for r in order) == 18
    assert sum(r[1] == "transport" for r in order) == 2
    filters = [s for s in native["route"]["rule_set"] if s["tag"].startswith("rrfilter.")]
    assert filters and all(s["url"].startswith(sidecar["pinned"]) for s in filters)
    from domain_replay import check_guard_order
    check_guard_order(native)
    assert len({s["url"] for s in native["route"]["rule_set"]}) == len(native["route"]["rule_set"])
    assert not {"GeoIP-CN", "Category-Ads"}.intersection(s["tag"] for s in native["route"]["rule_set"])
    # Exercise both the raw and final native bindings before replacing any I/O.
    for key, label in labels.items():
        assert any(r.get("outbound") == label and r.get("rule_set", [""])[0].startswith("rr." + key + ".")
                   for r in native["route"]["rules"]), key
    print(f"Full native preset: {len(expected)} independent platforms, {len(rr)} core + {len(filters)} protection SRS, "
          f"{len(locked)} protected services, approved order verified", flush=True)
    return labels


def main():
    if not __debug__:
        raise SystemExit("Run without Python optimization to keep all checks enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    inputs = parser.add_mutually_exclusive_group()
    inputs.add_argument("--from-dir", type=Path, help="Offline fixture with latest.json, five assets, index.json and SHA256SUMS")
    inputs.add_argument("--release-meta", type=Path, help="Use the latest release response fetched by a separate CI step")
    parser.add_argument("--vue", type=Path, help="Also run the isolated Vue view via Playwright Core")
    parser.add_argument("--published-by", nargs=3, metavar=("COMMIT", "RUN_ID", "ATTEMPT"),
                        help="Require the published receipt and core manifest from this exact Actions run")
    parser.add_argument("--gui-source", type=Path, help="Directory with pinned 1.29.0 frontend sources for native checks")
    parser.add_argument("--include-1-14-10", action="store_true", help="Check the desktop 1.14.10 core too")
    parser.add_argument("--check-only", action="store_true", help="No listeners or core service. Use CLI check and offline binary audits only.")
    parser.add_argument("--desktop-core", type=Path, help="Local path of sing-box 1.14.10 for --include-1-14-10")
    parser.add_argument("--upgrade-from", type=Path, help="Trusted checkout of the previous desktop generator")
    parser.add_argument("--upgrade-current", type=Path, help="Trusted checkout of the pre-fix 1161-platform generator")
    parser.add_argument("--upgrade-compact", type=Path, help="Trusted checkout of the original native 95-platform generator")
    parser.add_argument("--upgrade-before-extra", type=Path, help="Trusted checkout of the last dual-boundary generator")
    parser.add_argument("--upgrade-before-review", type=Path, help="Trusted checkout of the last pre-regional generator")
    parser.add_argument("--require-reviewed", action="store_true",
                        help="Require the complete regional edition instead of testing legacy compatibility")
    parser.add_argument("--bundle", type=Path, help="New folder for the verified public desktop template only")
    args = parser.parse_args()
    if args.bundle and not (args.gui_source and args.include_1_14_10 and args.upgrade_from
                            and args.upgrade_current and args.upgrade_compact and args.upgrade_before_extra
                            and args.upgrade_before_review):
        parser.error("--bundle requires the native, 95/1160/1161 migration and three-core checks")
    provenance = {}
    platforms, catalog, bundle, package, sums, refs = release(
        args.from_dir, args.release_meta, args.published_by, provenance=provenance)
    aligned = edition.release_alignment(sums)
    edition.check_web_inventory(platforms, required=args.require_reviewed)
    if args.require_reviewed and not aligned:
        raise ValueError("Awaiting the first complete regional rules release")
    if not aligned:
        print("Legacy release: testing compatibility only, regional policies not deployed", flush=True)
    ports = dict(zip(("a", "b", "local", "remote", "control", "mixed", "dns", "origin", "witness"),
                     range(40100, 40109)), secret="check-only")
    env_context = nullcontext(SimpleNamespace(ports=ports)) if args.check_only else lab()
    with tempfile.TemporaryDirectory(prefix="gui-singbox-") as temp, env_context as env:
        base = Path(temp)
        if args.gui_source:
            checksum_file = base / "SHA256SUMS"
            checksum_file.write_bytes("".join(f"{sha}  {key}\n" for key, sha in sums.items()).encode())
            directory = args.from_dir / "extensions" if args.from_dir else None
            sidecar_files, sidecar = extensions(directory, refs, base, checksum_file.read_bytes())
        template, additions = edition.stage(base / "template", platforms, catalog, aligned=aligned,
                                            protection_index=base / "extensions.json" if args.gui_source else None)
        # Daily candidates and the trusted prior fixture use the pinned local dependencies.
        os.environ["NODE_PATH"] = os.pathsep.join(filter(None, (str(HERE / "node_modules"), os.getenv("NODE_PATH"))))
        result = json.loads(subprocess.check_output(
            ["node", str(template / "test.cjs")], input=json.dumps(env.ports).encode(), cwd=base, timeout=30))
        env.files = check_plan(result, platforms, catalog, bundle, package, additions)
        if check_reviewed_order(result["plan"]) != aligned:
            raise ValueError("Regional projection differs from the published feed")
        for key, blob in env.files.items():
            assert digest(blob) == sums[key], f"Published client checksum mismatch for {key}"
        if args.vue:
            view = base / "gui-example.json"
            view.write_text(json.dumps(result["example"], ensure_ascii=False), encoding="utf-8")
            subprocess.run(["node", str(template / "ui-test.cjs"), str(view), str(args.vue.resolve())],
                           cwd=base, check=True, timeout=45)
        original = base / "generated.json"
        original.write_text(json.dumps(result["config"], ensure_ascii=False), encoding="utf-8")
        subprocess.run(["node", str(template / "check-profile.cjs"), "--compact", str(original), "66"], check=True, timeout=15)
        if args.gui_source:
            env.files.update(sidecar_files)
            from test_published_migrations import verify_published_migrations
            migrations = verify_published_migrations(template, drafts=True, index=base / "extensions.json")
            print(f"Native upgrades: {len(migrations['checks'])} paths, {migrations['audits']} YAML audits, "
                  f"{migrations['rejected']} rejected edits", flush=True)
            baseline = [str(value.resolve()) if value else "" for value in
                        (args.upgrade_from, args.upgrade_current, args.upgrade_compact, args.upgrade_before_extra,
                         args.upgrade_before_review)]
            subprocess.run(["node", str(template / "library-upgrade-test.cjs"), str(base / "extensions.json")],
                           cwd=base, check=True, timeout=155)
            subprocess.run(["node", str(template / "native-test.cjs"), str(args.gui_source.resolve()), str(base), *baseline],
                           cwd=base, check=True, timeout=155)
            raw_native = json.loads((base / "native.json").read_bytes())
            native_labels = check_native(base, result, raw_native, sidecar)
            subprocess.run(["node", str(template / "check-profile.cjs"), "--index", base / "extensions.json",
                            base / "native.json", "37"], check=True, timeout=20)
            native = isolate_native(raw_native, result["example"], env.ports)
            manual = None
            native_checks = ["native.json", "native-custom.json", "native-expired.json"]
            if aligned:
                manual = isolate_native(json.loads((base / "native-manual.json").read_bytes()),
                                        result["example"], env.ports)
                native_checks.append("native-manual.json")
            # Replay the native library download using the actual published bytes.
            # This tests the same installed-state check end users run, with no GUI or credentials.
            draft = base / "draft"
            for name, data in sidecar_files.items():
                (draft / "rulesets" / ("rrfilter." + Path(name).name)).write_bytes(data)
            for item in native["route"]["rule_set"]:
                if item["tag"].startswith("rr."):
                    assert item["url"].startswith(URL)
                    target = draft / "rulesets" / (item["tag"] + ".srs")
                    target.write_bytes(env.files[item["url"][len(URL):]])
            subprocess.run(["node", str(template / "native.cjs"), "--check", draft, checksum_file, base / "extensions.json"],
                           cwd=base, check=True, timeout=20)
        cores = dict(CORES)
        replay = {}
        if args.include_1_14_10:
            cores["sing-box-desktop"] = "1.14.10"
        for name, expected in cores.items():
            exe = TOOLS / (name + (".exe" if os.name == "nt" else ""))
            if name == "sing-box-desktop" and args.desktop_core:
                exe = args.desktop_core.resolve()
            version = subprocess.check_output([exe, "version"], timeout=10).decode().splitlines()[0]
            assert version.split()[-1] == expected, version
            folder = base / name
            folder.mkdir()
            subprocess.run([exe, "check", "-c", original], cwd=folder, timeout=30, check=True)
            if not args.check_only:
                exercise(exe, folder, result, env, URL)
            if args.gui_source:
                for filename in native_checks:
                    subprocess.run([exe, "check", "-c", base / filename], cwd=folder, timeout=30, check=True)
                (folder / "native").mkdir()
                if not args.check_only:
                    exercise(exe, folder / "native", {"config": native, "labels": native_labels}, env, URL, second="候选 1")
                if expected == "1.14.10":
                    from first_hit import verify_services
                    protected = verify_services(exe, folder, native, native_labels, env, URL, result["plan"],
                                                args.check_only, compact=result["compactChildren"], report=replay, manual=manual)
                print("Native GUI offline validation passed" if args.check_only else "Native GUI subscription routing passed", flush=True)
            if not args.check_only:
                exercise_directory(exe, folder, result, env, URL, base / "assets")
            print(version, "passed", flush=True)
        if args.bundle:
            core_sets = sum(s["tag"].startswith("rr.") for s in raw_native["route"]["rule_set"])
            active = sum(s["tag"].startswith("rrfilter.") for s in raw_native["route"]["rule_set"])
            digests = json.loads((base / "template-digests.json").read_bytes())
            if (digests["current"] != migrations["staged"] or len(migrations["checks"]) != 6
                    or migrations["audits"] != 5 or migrations["rejected"] < 54):
                raise ValueError("Incomplete native upgrades or different template under test")
            edition.export(template, args.bundle, {
                "release": refs["canonical"], "feeds": refs["feed"], "extensions": refs["extensions"],
                "refresh": provenance or None,
                "platforms": len(native_labels), "daily_additions": additions, "regional_alignment": aligned,
                "template_sha256": digests,
                "migrations": migrations,
                "library_srs": core_sets + len(sidecar_files), "core_srs": core_sets, "active_protection_srs": active,
                "protected_samples": protected, "replay": replay,
                "cores": list(cores.values()), "loopback": not args.check_only, "ui": bool(args.vue),
            })


if __name__ == "__main__":
    try:
        main()
    except (ValueError, AssertionError) as error:
        if os.getenv("GITHUB_ACTIONS") == "true" and str(error):
            reason = " ".join(str(error).splitlines())[:800].replace("%", "%25")
            print(f"::error title=Desktop validation failed::{reason}", flush=True)
        raise

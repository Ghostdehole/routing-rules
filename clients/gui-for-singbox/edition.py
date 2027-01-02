"""Prepare a desktop-only candidate. The router archive is the independent oracle in verify.py."""
from contextlib import nullcontext
from itertools import groupby
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
# Never copy a working directory, subscriptions, npm dependencies or test profiles into the artifact.
PUBLIC = ("on-generate.js", "families.json", "rulesets.yaml", "precedence.json", "protection-seed.json", "check-profile.cjs",
          "full.cjs", "native.cjs", "protection.cjs", "package.json", "package-lock.json", "README.md", "AI.md")
TESTS = ("test.cjs", "ui-test.cjs", "native-test.cjs", "protection-test.cjs", "regression-test.cjs",
         "regional-test.cjs", "library-upgrade-test.cjs")
REGIONAL = frozenset({"reviewed-world-specific", "reviewed-cn", "reviewed-cn-specific",
                      "reviewed-world", "reviewed-world-late"})


def release_alignment(sums):
    """Select the complete layout from a verified release checksum inventory."""
    found = {p for p in sums if p.startswith("sing-box/reviewed-") and p.endswith(".srs")}
    if not found:
        return False
    expected = {f"sing-box/{name}.srs" for name in REGIONAL}
    if found != expected:
        raise ValueError(f"Incomplete or unexpected regional SRS inventory: {sorted(found ^ expected)}")
    return True


def ordinary(row):
    key, label = row["id"], row["label"]
    return (re.fullmatch(r"[a-z0-9][a-z0-9.-]{0,63}", label) and not key.startswith("PfOpt")
            and row == dict(id=key, label=label, rank=row["rank"], domains=["geosite:" + label],
                            ips=[], outbound="inherit", position="before_proxyfront", aliases=[]))


def reviewed_site(row, slot):
    """Recognize count-ranked GeoSite rows. The SRS proof still has to pass."""
    key, label, anchor, *alias = slot
    if key.startswith("PfOpt") or len(alias) > 1:
        return False
    aliases = alias[0].split(" ") if alias else []
    if any(not re.fullmatch(r"[a-z0-9][a-z0-9_.!-]{0,63}", a) for a in aliases):
        return False

    # Reconstruct the selector from the reviewed template, never from an
    # arbitrary attribute or a translated label supplied by the new batch.
    intl = label.endswith(" 国际业务")
    site = label.removesuffix(" 国际业务")
    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]{0,63}(?:-!cn)?", site):
        return False
    stem = "Pf" + "".join(s.capitalize() for s in re.findall(r"[a-z0-9]+", site))
    if intl:
        # platforms.py omits Intl when the entire GeoSite is international.
        if key not in (stem, stem + "Intl") or anchor != "PfOverseasRegion":
            return False
        position, tag = "before_world", site + "@!cn"
    else:
        if key != stem or anchor not in {"hong-kong", "PfOverseasRegion"}:
            return False
        position, tag = "before_proxyfront", site

    # Optional selectors can also own reviewed application and OSS endpoints.
    # Match the exact fixed additions, then compare the *complete* binaries.
    root = str(HERE.parents[1])
    if root not in sys.path:
        sys.path.insert(0, root)
    from routing_rules.policy import app_endpoints, oss_regions
    domains = ["geosite:" + tag]
    if key in app_endpoints.BASE:
        if app_endpoints.BASE[key] != tag:
            return False
        domains.extend(app_endpoints.terms(key))
    if key == oss_regions.CHILD:
        domains.extend("domain:" + host for host in oss_regions.ENDPOINTS)
    return row == dict(id=key, label=label, rank=row["rank"], domains=domains, ips=[],
                       outbound="inherit", position=position, aliases=aliases)


def priority_swaps(released, reviewed):
    """Yield every inverted pair, including entries that end up at their old index."""
    rank = {key: i for i, key in enumerate(reviewed)}
    seen = []
    for key in released:
        pos = len(seen)
        while pos and rank[seen[pos - 1]] > rank[key]:
            pos -= 1
            yield seen[pos], key
        seen.insert(pos, key)


def reconcile(plan, directory, platforms, catalog):
    """Only ordinary inherited geosites can be added without a review."""
    ids = [s["id"] for s in platforms + catalog]
    ranks = [s["rank"] for s in platforms + catalog]
    if len(set(k.lower() for k in ids)) != len(ids) or not all(re.fullmatch(r"Pf[A-Za-z0-9]{1,80}", k) for k in ids):
        raise ValueError("Duplicate or invalid platform ID")
    if (not all(type(rank) is int and rank > 0 for rank in ranks) or len(set(ranks)) != len(ranks)
            or catalog != sorted(catalog, key=lambda row: row["rank"])):
        raise ValueError("Ambiguous release priority")
    known = {row[0]: row for row in directory}
    missing = set(known) - {row["id"] for row in catalog}
    if missing or len(known) != len(directory):
        raise ValueError(f"Missing or duplicate desktop services, review required {sorted(missing)}")
    # Upstream sizes influence the release ranks. Keep the reviewed order of existing
    # services (also needed for native upgrades) and the exact slots of new services.
    existing = iter(directory)
    result, additions = [], {}
    for row in catalog:
        key, label = row["id"], row["label"]
        if key in known:
            result.append(next(existing))
            continue
        if not ordinary(row):
            raise ValueError(f"New service {key} needs explicit review of its routing and protection")
        additions[key] = label
        result.append([key, label, "hong-kong"])
    # verify.check_plan additionally proves disjointness against the sealed SRS.
    rows = {row["id"]: row for row in catalog}
    projected = {r[0]: r for r in result}
    checked = set()
    for left, right in priority_swaps(rows, projected):
        for key in (left, right):
            if key in checked:
                continue
            if not reviewed_site(rows[key], projected[key]):
                raise ValueError(f"Sensitive directory priority changed at {key}, review required")
            checked.add(key)
        if rows[left]["position"] != rows[right]["position"]:
            raise ValueError(f"Directory priority crossed policy sections: {left} / {right}")

    # Allow rank changes only inside a run of independent default domain rules.
    # Do not cross different actions, protocols, protected rules or the region fallback.
    rank = {p["id"]: p["rank"] for p in platforms if p["outbound"] == "default"}

    def movable(row):
        return row[0] in rank and row[0] != "PfOverseasRegion" and row[1:3] == ["names", "default"]

    ordered = []
    for can_move, block in groupby(plan, movable):
        ordered.extend(sorted(block, key=lambda r: rank[r[0]]) if can_move else block)
    return ordered, result, additions


def table(source, name):
    pattern = rf"^  const {name} = (\[.*?\n  \]);$"
    [raw] = re.findall(pattern, source, re.MULTILINE | re.DOTALL)
    return raw


def protection_snapshot(template, index):
    """Use the installer to check the index digest, expiry and shard layout."""
    output = subprocess.check_output([
        "node", "-e", "console.log(JSON.stringify(require('./native.cjs').indexSeed(process.argv[1])))",
        str(index.resolve())], cwd=template, timeout=15)
    return json.loads(output)


# Display order belongs to the native selector, not to the size-ranked
# upstream list. Keep the five already shipped positions, then append other
# IDs in a deterministic order. The two earlier views are tested separately.
DISPLAY_IDS = ("PfMediascopeRu", "PfSuno", "PfYadro", "PfV2ex", "PfRoborock")


def display_additions(additions):
    order = {key: i for i, key in enumerate(DISPLAY_IDS)}
    if not {"PfSuno", "PfRoborock"}.intersection(additions):
        # The first published daily catalog predates both of these slots.
        order = {"PfMediascopeRu": 0, "PfV2ex": 1, "PfYadro": 2}
    return dict(sorted(additions.items(), key=lambda item: (order.get(item[0], len(order)), item[0])))


# A push checks the last published package, which may predate these slots.
# Never mix a partial set with either the previous or the new desktop plan.
WEB_IDS = frozenset([
    "PfCiticsHk",
    "PfHkFinanceWeb",
    "PfHkPublicWeb",
    "PfHkMobileWeb",
    "PfFutuWeb",
    "PfFinanceWeb"
])


def web_slots(platforms, *, required=False):
    slots = [row["id"] for row in platforms if row["id"] in WEB_IDS]
    found = set(slots)
    if len(slots) != len(found):
        raise ValueError("Duplicate public web selector")
    if (required or found) and found != WEB_IDS:
        raise ValueError(f"Incomplete public web layout: {sorted(WEB_IDS - found)}")
    return bool(found)


def check_web_inventory(platforms, *, required=False):
    """Compare the released policy with the web snapshot before rendering the SRS plan."""
    if not web_slots(platforms, required=required):
        return
    root = str(HERE.parents[1])
    if root not in sys.path:
        sys.path.insert(0, root)
    from routing_rules.policy import public_web as web
    from routing_rules.policy.protected_services import as_passwall, terms

    if required:
        web.require_current(web.SERVICES)
    by_id = {row["id"]: row for row in platforms}
    for service in web.SERVICES:
        key = service["id"]
        row = by_id[key]
        if ((row.get("domains"), row.get("ips")) != as_passwall(terms(service))
                or row["outbound"] != service["outbound"]):
            raise ValueError("Public web policy and desktop snapshot differ at " + key)
    region = by_id.get("PfOverseasRegion", {}).get("domains")
    expected = set() if web.finance_expanded(web.SERVICES) else {"full:" + web.OCBC}
    pair = {"full:" + name for name in web.FINANCE_PAIR}
    if region is None or pair.intersection(region) != expected:
        raise ValueError("Regional policy and financial website snapshot differ")


def stage(dest, platforms, catalog, *, aligned=True, protection_index=None):
    source = (HERE / "on-generate.js").read_text(encoding="utf-8")
    tables = {name: table(source, name) for name in ("plan", "catalog")}
    old = json.loads(tables["plan"])
    split = web_slots(platforms)
    if {r[0] for r in old} & WEB_IDS != WEB_IDS:
        raise ValueError("Missing public web rules in the source template")
    if not split:
        old = [r for r in old if r[0] not in WEB_IDS]
        for key in WEB_IDS:
            source, count = re.subn(rf'^    "{key}": "[^"\n]+",\n', "", source, flags=re.MULTILINE)
            if count != 1:
                raise ValueError(f"Ambiguous public web label {key}")
    if {r[0] for r in old if r[0].startswith("reviewed-")} != REGIONAL - {"reviewed-cn"}:
        raise ValueError("Incomplete compact regional policy in the desktop generator")
    if not aligned:
        # Retain pre-alignment semantics only for an independently sealed old
        # release. The full projection will omit its native-only subset too.
        old = [r for r in old if r[0] not in REGIONAL]
    order, directory, additions = reconcile(old, json.loads(tables["catalog"]), platforms, catalog)
    moves = [new[0] for orig, new in zip(old, order, strict=True) if orig != new]
    print(f"Desktop projection, added {list(additions)}, rank changes {moves}", flush=True)
    if split and aligned and not moves and not additions and protection_index is None:
        return HERE, additions
    dest.mkdir()
    for name in PUBLIC + TESTS:
        shutil.copyfile(HERE / name, dest / name)
    for key, rows in (("plan", order), ("catalog", directory)):
        body = ",\n".join("    " + json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in rows)
        source = source.replace(tables[key], "[\n" + body + "\n  ]")
    (dest / "on-generate.js").write_text(source, encoding="utf-8", newline="\n")
    families = json.loads((HERE / "families.json").read_bytes())
    if not split:
        for members in families.values():
            for key in WEB_IDS:
                members.pop(key, None)
    if additions:
        families.setdefault("新增平台", {}).update(display_additions(additions))
    (dest / "families.json").write_text(json.dumps(families, ensure_ascii=False, indent=2) + "\n",
                                       encoding="utf-8", newline="\n")
    if protection_index is not None:
        # Even without catalog changes, the number of fallback shards can change.
        seed = protection_snapshot(dest, protection_index)
        (dest / "protection-seed.json").write_text(
            json.dumps(seed, indent=2) + "\n", encoding="utf-8", newline="\n")
    subprocess.run(["node", "--check", "on-generate.js"], cwd=dest, check=True, timeout=10)
    library = subprocess.check_output(["node", "native.cjs", "--library"], cwd=dest, timeout=15)
    (dest / "rulesets.yaml").write_bytes(library)
    return dest, additions


def export(template, dest, metadata):
    dest.mkdir()
    for name in PUBLIC:
        shutil.copyfile(template / name, dest / name)
    (dest / "desktop.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False) + "\n",
                                      encoding="utf-8", newline="\n")


def check_candidate(root, loopback_core=None):
    """Offline by default. CI also exercises the proposed batch against loopback-only fixtures."""
    if not __debug__:
        raise ValueError("Desktop checks require Python assertions")
    import verify
    from first_hit import verify_services

    data = root / "export/data"
    platforms = json.loads((root / "dist/policy.json").read_bytes())
    catalog = json.loads((root / "dist/catalog.json").read_bytes())
    bundle = json.loads((data / "router-manifest.json").read_bytes())
    clients = json.loads((root / "export/clients/index.json").read_bytes())
    ext = (root / ".cache/edition/direct/index.json").resolve()
    sidecar = json.loads(ext.read_bytes())
    tag = bundle["canonical_tag"]
    if (not re.fullmatch(r"rules-\d{12}-[a-f0-9]{12}", tag) or clients["canonical_tag"] != tag
            or clients["stable"] != verify.URL
            or any(clients[k] != sidecar["core"][k] for k in ("canonical_tag", "feed_tag", "client_checksums_sha256"))):
        raise ValueError("Desktop candidate has mixed core and extension editions")
    package = (data / "router.tar.gz").read_bytes()
    if len(package) > verify.LIMITS["router.tar.gz"] or verify.digest(package) != bundle["router"]["sha256"]:
        raise ValueError("Desktop candidate router package is inconsistent")
    sums = (root / "export/clients/SHA256SUMS").read_bytes()
    if verify.digest(sums) != clients["client_checksums_sha256"]:
        raise ValueError("Desktop candidate checksum inventory changed")
    indexed = {name: sha for sha, name in (line.split("  ", 1) for line in sums.decode().splitlines())}
    check_web_inventory(platforms, required=True)
    if not release_alignment(indexed):
        raise ValueError("New desktop candidates must include all regional rules")
    reader = verify.READER
    fixture = nullcontext(SimpleNamespace(ports=dict(zip(
        ("a", "b", "local", "remote", "control", "mixed", "dns", "origin", "witness"),
        range(40100, 40109)), secret="offline-candidate")))
    if loopback_core is not None:
        reader = loopback_core.resolve(strict=True)
        version = subprocess.check_output([reader, "version"], timeout=10).decode().splitlines()[0]
        if version != "sing-box version 1.14.11":
            raise ValueError("Unexpected candidate replay core: " + version)
        fixture = verify.lab()
    with tempfile.TemporaryDirectory(prefix="desktop-candidate-") as tmp, fixture as env:
        base = Path(tmp)
        template, additions = stage(base / "template", platforms, catalog, protection_index=ext)
        from test_published_migrations import verify_published_migrations
        migrations = verify_published_migrations(template)
        print(f"Native upgrade checks before publication: {len(migrations['checks'])} paths, "
              f"{migrations['rejected']} rejected edits", flush=True)
        output = subprocess.check_output(["node", str(template / "test.cjs"), "--candidate", str(ext)],
                                         input=json.dumps(env.ports).encode(), cwd=base, timeout=90)
        result = json.loads(output)
        files = verify.check_plan(result, platforms, catalog, bundle, package, additions)
        if any(verify.digest(data) != indexed.get(key) for key, data in files.items()):
            raise ValueError("Desktop candidate SRS differs between feeds and the router archive")
        candidate = result["candidate"]
        for name in ("plan", "labels"):
            (base / f"native-{name}.json").write_text(json.dumps(candidate[name]), encoding="utf-8")
        labels = verify.check_native(base, result, candidate["config"], sidecar)
        # A selector can exist yet have every domain claimed by an earlier list.
        # Run the same first-hit checks before granting publication rights.
        refs = {"canonical": tag, "feed": clients["feed_tag"], "extensions": sidecar["tag"],
                "extensions_index_sha256": verify.digest(ext.read_bytes())}
        filters, _ = verify.extensions(ext.parent, refs, base, sums)
        files.update({sidecar["pinned"] + key.removeprefix("extensions/"): blob for key, blob in filters.items()})
        env.files = files
        verify_services(reader, base, candidate["config"], labels, env, verify.URL, result["plan"],
                        check_only=loopback_core is None, compact=result["compactChildren"], manual=candidate.get("manual"))
    method = "offline" if loopback_core is None else "via isolated sing-box 1.14.11"
    print(f"Desktop candidate validated {method} against {tag}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate the staged desktop batch offline or in a loopback lab")
    parser.add_argument("--check", type=Path, required=True, metavar="REPOSITORY")
    parser.add_argument("--loopback-core", type=Path, help="Opt in to isolated CI probes with sing-box 1.14.11")
    args = parser.parse_args()
    check_candidate(args.check.resolve(), args.loopback_core)

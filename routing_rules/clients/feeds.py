"""Export one checksum-pinned router release for applications and client rule providers."""
import argparse
import gzip
import hashlib
import ipaddress
import json
import re
import shutil
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

from routing_rules.core.geo import cidrs, fields, tags
from routing_rules.clients.feeds_egern import render_egern
from routing_rules.clients.feeds_mihomo import mihomo_regex
from routing_rules.clients.feeds_quantumult import qx_context, qx_gap_reason, qx_terms
from routing_rules.education.education_assets import UNIVERSITY_REPORTS

REPO = "Ghostdehole/routing-rules"
KINDS = ("domain_keyword", "domain_regex", "domain_suffix", "domain")
CURATED = ("education-direct", "cn-supplement", "ads")
CANONICAL = {"SHA256SUMS", "manifest.json", "NOTICES.txt", "geosite.dat", "geoip.dat",
             "catalog.json", "policy.json", "tag-index.json", "platform-coverage.json",
             *(group + ext for group in CURATED for ext in (".json", ".srs"))} | UNIVERSITY_REPORTS
FORMATS = {"domain": ("DOMAIN", "HOST"), "domain_suffix": ("DOMAIN-SUFFIX", "HOST-SUFFIX"),
           "domain_keyword": ("DOMAIN-KEYWORD", "HOST-KEYWORD"), "ipv4": ("IP-CIDR", "IP-CIDR"),
           "ipv6": ("IP-CIDR6", "IP6-CIDR")}
SHARED_TYPES = {qx: classic for classic, qx in FORMATS.values()}


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True)


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode("utf-8"))


def read(path):
    return json.loads(path.read_bytes())


def digest(path):
    with path.open("rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def verified_release(src):
    checks = src / "SHA256SUMS"
    found = set()
    for line in checks.read_text().splitlines():
        value, name = line.split("  ")
        if name in found or name not in CANONICAL - {"SHA256SUMS"} or digest(src / name) != value:
            raise ValueError("Unexpected file or hash: " + name)
        found.add(name)
    manifest = read(src / "manifest.json")
    if not manifest.get("universities") or found | {"SHA256SUMS"} != CANONICAL:
        raise ValueError("Incomplete canonical release")
    tag = "rules-" + manifest["upstream_geosite"] + "-" + digest(checks)[:12]
    if not re.fullmatch(r"rules-[0-9]{12}-[0-9a-f]{12}", tag):
        raise ValueError("Unexpected canonical tag")
    return tag, manifest


def domain_tag(record):
    # The canonical wire format includes per-expression attributes. Preserve their
    # optional scalar values and distinguish missing fields from explicit false/0.
    found = defaultdict(set)
    for key, body in fields(record):
        if key != 2:
            continue
        kind, value = 0, ""
        attrs = []
        for index, entry in fields(body):
            if index == 1:
                kind = entry
            elif index == 2:
                value = bytes(entry).decode("utf-8")
            elif index == 3:
                attr = {}
                for field, scalar in fields(entry):
                    if field == 1:
                        attr["key"] = bytes(scalar).decode("utf-8")
                    elif field == 2:
                        attr["bool"] = bool(scalar)
                    elif field == 3:
                        attr["int"] = scalar if scalar < 1 << 63 else scalar - (1 << 64)
                    else:
                        raise ValueError("Unexpected GeoSite attribute field")
                if not attr.get("key") or len(attr) > 2:
                    raise ValueError("Malformed GeoSite attribute")
                attrs.append(compact(attr))
            else:
                raise ValueError("Unexpected GeoSite matcher field")
        if not value or kind not in range(len(KINDS)):
            raise ValueError("Malformed GeoSite matcher")
        found[(KINDS[kind], value)].update(attrs)
    return found


def ip_key(value):
    net = ipaddress.ip_network(value)
    return ("ipv4" if net.version == 4 else "ipv6", str(net))


def curated_rows(source):
    output = set()
    for rule in source["rules"]:
        # Multiple keys can imply conjunction in sing-box. Do not flatten them.
        if len(rule) != 1:
            raise ValueError("Unsupported compound matcher")
        (kind, values), = rule.items()
        if kind not in (*KINDS, "ip_cidr") or not isinstance(values, list):
            raise ValueError("Unrecognized curated matcher: " + kind)
        for val in values:
            output.add(ip_key(val) if kind == "ip_cidr" else (kind, val))
    return output


def jsonl_archive(path, rows):
    count = 0
    unique = defaultdict(set)
    with path.open("wb") as raw, gzip.GzipFile(fileobj=raw, filename="", mode="wb", mtime=0, compresslevel=4) as dst:
        for row in rows:
            dst.write((compact(row) + "\n").encode("utf-8"))
            count += 1
            unique[row["kind"]].add(row["value"])
    return count, sum(map(len, unique.values()))


def client_group(path, key, entries, disposition):
    if not entries or not re.fullmatch(r"[a-zA-Z][a-zA-Z0-9-]*", key):
        raise ValueError("Empty or invalid group " + key)
    grouped = defaultdict(list)
    for kind, value in sorted(entries):
        target = "ip_cidr" if kind in ("ipv4", "ipv6") else kind
        grouped[target].append(value)
    sbox = "sing-box/" + key + ".json"
    write(path / sbox, compact({"version": 3, "rules": [{k: v} for k, v in grouped.items()]}) + "\n")
    result = {"sing-box": sbox}
    native_yaml = render_egern(entries)
    if native_yaml is not None:
        result["egern"] = f"egern/{key}.yaml"
        write(path / result["egern"], native_yaml)
    # Xray/V2Ray combine different fields in a single rule with AND. Separate
    # domain and address rules here so either condition selects the same outbound.
    prefixes = {"domain": "full:", "domain_suffix": "domain:", "domain_regex": "regexp:", "domain_keyword": "keyword:"}
    xr = []
    names = [prefixes[k] + v for k, v in sorted(entries) if k in prefixes]
    if names:
        xr.append({"type": "field", "domain": names, "outboundTag": "SELECT_OUTBOUND"})
    if grouped.get("ip_cidr"):
        xr.append({"type": "field", "ip": grouped["ip_cidr"], "outboundTag": "SELECT_OUTBOUND"})
    result["v2ray-routing"] = f"v2ray-routing/{key}.json"
    write(path / result["v2ray-routing"], compact({"routing": {"rules": xr}}) + "\n")
    classic, mihomo, quantum = [], [], []
    context = qx_context(entries)
    unsupported = set()
    action = {"direct": "direct", "reject": "reject"}.get(disposition, "proxy")
    for kind, value in sorted(entries):
        simple = kind in FORMATS and not any(c in value for c in ",\r\n")
        parts = qx_terms(kind, value, context)
        if simple:
            classic.append(FORMATS[kind][0] + "," + value)
            mihomo.append(classic[-1])
        else:
            if parts is not None and all(qk in SHARED_TYPES for qk, _ in parts):
                classic.extend(SHARED_TYPES[qk] + "," + qv for qk, qv in parts)
            else:
                unsupported.add("classical")
            rx = mihomo_regex(value) if kind == "domain_regex" else None
            if rx is None:
                unsupported.add("mihomo")
            else:
                mihomo.append("DOMAIN-REGEX," + rx)
        if parts is None:
            unsupported.add("quantumult-x")
        else:
            quantum.extend(f"{qk},{qv},{action}" for qk, qv in parts)
    if "classical" not in unsupported:
        classic = list(dict.fromkeys(classic))
        result["classical"] = f"classical/{key}.list"
        write(path / result["classical"], "\n".join(classic) + "\n")
        result["classical-yaml"] = f"classical-yaml/{key}.yaml"
        write(path / result["classical-yaml"], "payload:\n" + "".join("  - " + json.dumps(rule) + "\n" for rule in classic))
    if "classical" in result and "domain_regex" not in grouped:
        result["mihomo"] = result["classical"]
    elif "mihomo" not in unsupported:
        result["mihomo"] = f"mihomo/{key}.list"
        write(path / result["mihomo"], "\n".join(mihomo) + "\n")
    if "quantumult-x" not in unsupported:
        result["quantumult-x"] = f"quantumult-x/{key}.list"
        write(path / result["quantumult-x"], "\n".join(dict.fromkeys(quantum)) + "\n")
    return result


def format_coverage(clients, tag, groups):
    former = read(Path(__file__).resolve().parents[2] / "docs/format-baseline.json")
    checked = ("mihomo", "quantumult-x", "classical")
    gaps = []
    for group in groups:
        missing = [fmt for fmt in checked if fmt not in group["files"]]
        if not missing:
            continue
        rules = curated_rows(read(clients / group["files"]["sing-box"]))
        context = qx_context(rules)
        blockers = []
        for kind, value in sorted(rules):
            native = kind in FORMATS and not any(c in value for c in ",\r\n")
            affected = []
            parts = qx_terms(kind, value, context)
            if "classical" in missing and not native and (parts is None or any(qk not in SHARED_TYPES for qk,_ in parts)):
                affected.append("classical")
            if "mihomo" in missing and not native and (kind != "domain_regex" or mihomo_regex(value) is None):
                affected.append("mihomo")
            if "quantumult-x" in missing and parts is None:
                affected.append("quantumult-x")
            if affected:
                blocker = {"kind": kind, "value": value, "formats": affected}
                if "quantumult-x" in affected:
                    blocker["quantumult_x_reason"] = qx_gap_reason(kind, value)
                blockers.append(blocker)
        if {f for b in blockers for f in b["formats"]} != set(missing):
            raise ValueError("Unexplained format gap: " + group["id"])
        gaps.append({"id": group["id"], "absent": missing, "blockers": blockers,
                     "complete_alternative": group["files"]["sing-box"]})
    return {"schema": 1, "canonical_tag": tag, "baseline_tag": former["tag"],
            "baseline_groups": {f: [g["id"] for g in former["groups"] if f in g["formats_missing"]] for f in checked},
            "formats": {f: {"available": sum(f in g["files"] for g in groups), "total": len(groups)} for f in checked},
            "scope": {"mihomo": "A matcher must be expressible in one classical provider field.",
                      "quantumult-x": "Only proven, size-bounded equivalents in native hostname or IP rules are emitted.",
                      "classical": "The shared policy-free vocabulary excludes hostname regex. classical-yaml has the same scope."},
            "missing_groups": gaps}


def export(src, out, sing_box, expected_tag=None, previous=None, miit=None):
    tag, manifest = verified_release(src)
    if expected_tag and tag != expected_tag:
        raise ValueError("Canonical input does not match the pinned release")
    if out.exists() and any(out.iterdir()):
        raise ValueError("Use an empty output directory")
    bulk, clients = out / "data", out / "clients"
    bulk.mkdir(parents=True, exist_ok=True)
    clients.mkdir(parents=True, exist_ok=True)
    site, ips = (tags((src / n).read_bytes()) for n in ("geosite.dat", "geoip.dat"))
    if set(site) != set(manifest["geosite_tags"]) or set(ips) != set(manifest["geoip_tags"]):
        raise ValueError("GeoData category index mismatch")
    # Cache only the per-category matchers that are needed later for client exports.
    active, optional = read(src / "policy.json"), read(src / "catalog.json")
    policy = active + optional
    sources_by_rule = {r["id"]: name for name, group in (("policy.json", active), ("catalog.json", optional)) for r in group}
    types = {"domain": "domain_suffix", "full": "domain", "keyword": "domain_keyword", "regexp": "domain_regex"}
    selected = defaultdict(set)
    for row in policy:
        for expr in row["domains"]:
            if expr.startswith("geosite:"):
                category, _, attr = expr[8:].partition("@")
                selected[category].add(attr)
    domain_sets, ip_sets = {}, {}
    curated = {n: curated_rows(read(src / (n + ".json"))) for n in CURATED}
    from routing_rules.clients.feeds_extra import export_extra
    counts = export_extra(bulk, src)
    required_extra = ("iana-special.ndjson.gz", "iana-provenance.json", "gitlab-service-scope.ndjson.gz",
                      "gitlab-provenance.json", "sagernet-official-index.ndjson.gz", "sagernet-provenance.json",
                      "cn-bgp-agreement.json", "cn-bgp-provenance.json")
    if not all((bulk / name).is_file() for name in required_extra):
        raise ValueError("Missing operator records or provenance")
    curated["cn-bgp-agreement"] = curated_rows(read(bulk / "cn-bgp-agreement.json"))
    # The optional public service feed belongs to this export only. It never
    # modifies the canonical policy, its ordering or the router asset set.
    from routing_rules.clients.feeds_gov import snapshot
    from routing_rules.mainland.policy import Replay
    replay = Replay(src)
    government, ledger = snapshot(tag, replay.choose)
    write(bulk / "gov-direct.json", compact(government) + "\n")
    write(bulk / "gov-direct-provenance.json", compact(ledger) + "\n")
    curated["gov-direct"] = curated_rows(government)
    counts["gov_direct_hosts"] = len(curated["gov-direct"])

    def domain_rows():
        for name, body in sorted(site.items()):
            for attr in selected.get(name, ()):
                domain_sets[(name, attr)] = set()
            for (kind, value), raw_attrs in sorted(domain_tag(body).items()):
                attrs = [json.loads(v) for v in sorted(raw_attrs)]
                labels = {a["key"].lower() for a in attrs} | {""}
                for attr in selected.get(name, set()) & labels:
                    domain_sets[(name, attr)].add((kind, value))
                yield {"group": name, "kind": kind, "value": value,
                       "source": "geosite.dat", "attributes": attrs}
        for name, entries in curated.items():
            for kind, value in sorted(entries):
                if kind in KINDS:
                    yield {"group": name, "kind": kind, "value": value,
                           "source": name + ".json", "attributes": []}
        for group in policy:
            for expr in sorted(set(group["domains"])):
                prefix, value = expr.split(":", 1)
                if prefix in types:
                    yield {"group": group["id"], "kind": types[prefix], "value": value,
                           "source": sources_by_rule[group["id"]], "attributes": []}

    def ip_rows():
        wanted = {x[6:] for r in policy for x in r["ips"] if x.startswith("geoip:")} | {"cn"}
        for name, body in sorted(ips.items()):
            if any(k == 3 and v for k, v in fields(body)):
                raise ValueError("Inverted GeoIP group cannot be flattened")
            if name in wanted:
                ip_sets[name] = set()
            for net in sorted(set(cidrs(body)), key=lambda n: (n.version, int(n.network_address), n.prefixlen)):
                kind, value = ("ipv4" if net.version == 4 else "ipv6"), str(net)
                if name in wanted:
                    ip_sets[name].add((kind, value))
                yield {"group": name, "kind": kind, "value": value, "source": "geoip.dat"}
        for name, entries in curated.items():
            for kind, value in sorted(entries):
                if kind in ("ipv4", "ipv6"):
                    yield {"group": name, "kind": kind, "value": value, "source": name + ".json"}
        for group in policy:
            for expr in sorted(set(group["ips"])):
                if not expr.startswith("geoip:"):
                    kind, value = ip_key(expr.removeprefix("cidr:"))
                    yield {"group": group["id"], "kind": kind, "value": value, "source": sources_by_rule[group["id"]]}

    counts["domain_records"], counts["unique_domain_matchers"] = jsonl_archive(bulk / "domains.jsonl.gz", domain_rows())
    counts["ip_records"], counts["unique_ip_prefixes"] = jsonl_archive(bulk / "ips.jsonl.gz", ip_rows())
    provider_inputs = {
        "cn": ["geoip-only-cn-private.dat"], "private": ["geoip-only-cn-private.dat"],
        "google-service": ["google.json", "google-cloud.json"], "google": ["google.json", "google-cloud.json"],
        "github-family": ["github-meta.json", "as36459.json"], "facebook": ["as32934.json", "as63293.json"],
        "twitter": ["as13414.json", "as35995.json"], "netflix": ["as2906.json", "as40027.json"],
        "telegram": ["telegram.txt"], "tor": ["tor.txt"], "cloudfront": ["cloudfront.json"],
        "cloudflare": ["cloudflare-v4.txt", "cloudflare-v6.txt"], "fastly": ["fastly.json"]}
    if set(provider_inputs) != set(manifest["provider_prefix_counts"]):
        raise ValueError("Review provenance for a changed provider")
    geoip_terms = next(row for row in read(Path(__file__).resolve().parents[2] / "sources/registry.json")["repositories"]
                       if row["id"] == "geoip")
    evidence = {"geosite.dat": {"source_files": ["geosite.dat"]},
                "geoip.dat": {"source_files_by_group": provider_inputs, "other_country_groups": ["country.csv.gz", "geoip-only-cn-private.dat"],
                              "source_terms": {k: geoip_terms[k] for k in ("license","license_review","file_scope")},
                              "country_routing": manifest.get("country_routing")},
                "cn-bgp-agreement.json": {"provenance_file": "cn-bgp-provenance.json"},
                "gov-direct.json": {"provenance_file": "gov-direct-provenance.json"},
                "policy.json": {"description": "Canonical active platform rules; literal matchers",
                                "local_paths": ["policies/cn-web.json","policies/mainland-services.json",
                                                "policies/precedence.json","domains/direct.txt"]},
                "catalog.json": {"description": "Canonical optional platform rules; literal matchers",
                                 "local_paths": ["policies/optional-controls.json","policies/subservices.json"]},
                "ads.json": {"source_files": ["geosite.dat", "ads-light.txt"], "local_paths": ["policies/ads.json","policies/cn-web.json","policies/ad-guards.json"]},
                "education-direct.json": {"source_files": ["geosite.dat"], "local_paths": ["policies/education.json"]},
                "cn-supplement.json": {"source_files": ["apnic.txt", "china.txt", "china6.txt", "geosite.dat",
                    "accelerated-domains.china.conf", "geoip-only-cn-private.dat"],
                    "also_includes": "education-direct.json", "local_paths": ["domains/direct.txt",
                    "domains/independent-evidence.json", "policies/mainland-services.json","policies/cn-web.json"]}}
    if "universities" in manifest:
        evidence["education-direct.json"].update(coverage_report="universities-coverage.json")
        evidence["education-direct.json"]["local_paths"].extend([
            "universities/roster-source.json", "universities/evidence.json",
            "universities/public-directories.json", "universities/provincial-websites.json",
            "universities/homepage-leads.json", "universities/ror-websites.json"])
        if "routed_homepages" in manifest["universities"]:
            evidence["education-direct.json"]["local_paths"].extend([
                "universities/reviewed-directories.json", "universities/campus-references.json"])
        if "combined_matches" in manifest["universities"]:
            evidence["education-direct.json"]["local_paths"].append("universities/website-crosschecks.json")
        for name in UNIVERSITY_REPORTS:
            shutil.copyfile(src / name, bulk / name)
        # The public offline viewer travels with developer data, never the router release.
        from routing_rules.education.report import render
        from routing_rules.education.verify import audit_routes
        audit = audit_routes(src, replay, sing_box)
        write(bulk / "universities-coverage.html", render(read(src / "universities-coverage.json"), audit, tag))
    write(bulk / "provenance.json", compact({"schema": 1, "canonical_tag": tag, "inputs": evidence,
          "source_index": "canonical-manifest.json", "source_tree": f"https://github.com/{REPO}/tree/{tag}/",
          "scope": "Source chains describe datasets and groups; cross-source overlap is not independent confirmation of every record."}) + "\n")
    groups = []
    for row in sorted(policy, key=lambda r: r["rank"]):
        entries = set()
        for expr in row["domains"]:
            prefix, value = expr.split(":", 1)
            if prefix == "geosite":
                name, _, attr = value.partition("@")
                subset = domain_sets[(name, attr)]
                if not subset:
                    raise ValueError("Empty attribute selection: " + expr)
                entries.update(subset)
            elif prefix in types:
                entries.add((types[prefix], value))
            elif row["id"] == "PfAdsSafe" and expr == "rule-set:local:/usr/share/routing-rules/current/ads.srs":
                entries.update(curated["ads"])
            else:
                raise ValueError("Unknown expression: " + expr)
        for expr in row["ips"]:
            if expr.startswith("geoip:"):
                entries.update(ip_sets[expr[6:]])
            else:
                entries.add(ip_key(expr.removeprefix("cidr:")))
        descriptor = {k: row[k] for k in ("id", "rank", "position", "label", "outbound", "aliases")}
        descriptor.update(files=client_group(clients, row["id"], entries, row["outbound"]),
                          matchers=len(entries), program="advertising" if row["id"] == "PfAdsSafe" else "routing")
        groups.append(descriptor)
    for name, entries in (*curated.items(), ("cn-ip", ip_sets["cn"])):
        action = "reject" if name == "ads" else "direct"
        groups.append({"id": name, "program": "advertising" if name == "ads" else "routing",
                       "outbound": action, "matchers": len(entries),
                       "files": client_group(clients, name, entries, action)})
    from routing_rules.policy.scenarios import export_scenarios
    scenes = export_scenarios(bulk, clients, groups, manifest, site, ips, curated)
    if len({g["id"].lower() for g in groups}) != len(groups):
        raise ValueError("Case-insensitive client path collision")
    from routing_rules.clients.native import compile_clients
    providers = compile_clients(clients, src, groups, sing_box)
    ads = []
    for kind, value in sorted(curated["ads"]):
        if kind == "domain_suffix":
            ads.append("||" + value + "^")
        elif kind == "domain":
            ads.append(value)
        elif kind not in ("ipv4", "ipv6"):
            raise ValueError("Review unsupported DNS filter type")
    write(clients / "adguard/ads.txt", "\n".join(ads) + "\n")
    # Browser-only cosmetic filters are neither ADG DNS rules nor router assets.
    source = Path(__file__).resolve().parents[2]
    write(clients/'browser/download-buttons.ubo.txt',
          (source/'templates/download-buttons.ubo.txt').read_text(encoding='utf-8'))
    write(clients/'browser/bilibili.ubo.txt',
          (source/'templates/bilibili.ubo.txt').read_text(encoding='utf-8'))
    for record in ('ad-guards','bilibili-ads'):
        write(clients/f'security/{record}.json',
              (source/f'policies/{record}.json').read_text(encoding='utf-8'))
    from routing_rules.security.web_controls import is_control
    controls = [g for g in groups if is_control(g['id'])]
    if controls:
        write(clients/'security/controls.json', compact({
            'schema':1,'canonical_tag':tag,'enabled':False,'choices':['reject'],
            'groups':controls})+'\n')
        write(clients/'security/reviewed-web.json',
              (source/'policies/cn-web.json').read_text(encoding='utf-8'))
    next(g for g in groups if g["id"] == "ads")["files"]["adguard-domains"] = "adguard/ads.txt"
    counts["client_groups"] = len(groups)
    counts["formats"] = dict(Counter(k for group in groups for k in group["files"]))
    catalog = {"schema": 1, "canonical_tag": tag, "counts": counts, "groups": groups}
    write(clients / "catalog.json", compact(catalog) + "\n")
    write(clients / "format-coverage.json", compact(format_coverage(clients, tag, groups)) + "\n")
    shutil.copyfile(Path(__file__).resolve().parents[2] / "docs/client-formats.json", clients / "client-formats.json")
    added_notices = ("\n\nOptional cn-bgp-agreement files and their IP records. Misaka Network, Inc. and "
                     "chnroutes2 contributors (https://github.com/misakaio/chnroutes2), intersected with the "
                     "canonical CN database by Ghostdehole/routing-rules. CC BY-SA 4.0 "
                     "(https://creativecommons.org/licenses/by-sa/4.0/). See cn-bgp-provenance.json.\n"
                     "GitLab operator-scope records. GitLab and contributors, adapted by Ghostdehole/routing-rules. "
                     "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). See gitlab-provenance.json.\n")
    write(clients / "NOTICES.txt", (src / "NOTICES.txt").read_text(encoding="utf-8") + added_notices)
    shutil.copyfile(src / "manifest.json", bulk / "canonical-manifest.json")
    shutil.copyfile(src / "platform-coverage.json", bulk / "platform-coverage.json")
    shutil.copyfile(clients / "NOTICES.txt", bulk / "NOTICES.txt")
    from routing_rules.delivery.bundle import finish
    finish(src, clients, bulk, tag, catalog, scenes, providers, previous)
    from routing_rules.clients.subscriptions import catalog as subscriptions
    subscriptions(clients,tag,groups,sing_box=sing_box)
    from routing_rules.clients.terminal import export as export_terminal
    export_terminal(clients,sing_box,miit)
    from routing_rules.delivery.navigation import landing
    landing(clients,tag,groups)
    # Include a byte-level checksum for every exported output, including catalogs.
    for folder in (clients, bulk):
        checks = "".join(f"{digest(f)}  {f.relative_to(folder).as_posix()}\n" for f in sorted(folder.rglob("*")) if f.is_file())
        write(folder / "SHA256SUMS", checks)
    revision = hashlib.sha256((digest(clients / "SHA256SUMS") + digest(bulk / "SHA256SUMS")).encode()).hexdigest()[:16]
    feed_tag = f"feeds-{tag[6:]}-{revision}"
    write(clients / "index.json", compact({"schema": 1, "canonical_tag": tag, "feed_tag": feed_tag,
          "counts": counts, "catalog": "catalog.json", "client_formats": "client-formats.json",
          "coverage": "format-coverage.json", "manifest": "manifest.json", "subscriptions": "subscriptions.json",
          "miit": "security/miit/records.json", "terminal": "security/terminal/index.json",
          **({"university_viewer": f"https://github.com/{REPO}/releases/download/{tag}/universities-coverage.html"}
             if "universities" in manifest else {}),
          "stable": f"https://raw.githubusercontent.com/{REPO}/feeds/",
          "pinned": f"https://raw.githubusercontent.com/{REPO}/{feed_tag}/",
          "data": f"https://github.com/{REPO}/releases/download/{tag}/",
          "data_checksums": "feed-SHA256SUMS", "router_manifest": "router-manifest.json",
          "data_checksums_sha256": digest(bulk / "SHA256SUMS"),
          "client_checksums_sha256": digest(clients / "SHA256SUMS")}) + "\n")
    print(compact({"source": tag, "feed": feed_tag, **counts}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--sing-box", default="sing-box")
    parser.add_argument("--tag")
    parser.add_argument("--previous", type=Path, help="Directory containing a verified prior release")
    parser.add_argument("--miit", type=Path, help="Validated MIIT ledger from the read-only refresh job")
    args = parser.parse_args()
    export(args.source, args.output, args.sing_box, args.tag, args.previous, args.miit)

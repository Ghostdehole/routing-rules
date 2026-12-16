"""Offline CN and named service comparisons, never a routing policy."""
import ipaddress
import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path

from routing_rules.clients.feeds import KINDS, digest, domain_tag, jsonl_archive
from routing_rules.core.geo import cidrs, fields, tags
from routing_rules.core.supplement import intersection, intervals


def _rules(document, allowed, *, singletons=False):
    """Accept flat, positive, single-family SRS rules only."""
    if (not isinstance(document, dict) or set(document) != {"version", "rules"}
            or type(document["version"]) is not int or document["version"] not in range(1, 5)
            or not isinstance(document["rules"], list) or not document["rules"]):
        raise ValueError("Unsupported or empty SRS document")
    for rule in document["rules"]:
        if not isinstance(rule, dict) or not rule or set(rule) - set(allowed):
            raise ValueError("SRS contains unsupported or mixed conditions")
        for kind, values in rule.items():
            # sing-box emits a scalar for exactly one matcher of a given kind.
            # CN's strict, large reference inputs retain their list requirement.
            if singletons and isinstance(values, str):
                values = [values]
            if not isinstance(values, list) or not values:
                raise ValueError("Malformed SRS matcher list")
            for value in values:
                if not isinstance(value, str) or not value:
                    raise ValueError("Malformed SRS matcher")
                yield kind, value


def _cn(path):
    record = tags(path.read_bytes()).get("cn")
    if record is None:
        raise ValueError(f"Missing CN group in {path.name}")
    return record


def _domain_set(entries, *, allow_dot):
    result = set()
    for kind, value in entries:
        if re.search(r"[\x00-\x1f\x7f]", value):
            raise ValueError("Control character in domain matcher")
        if kind in ("domain", "domain_suffix"):
            # A leading dot in sing-box excludes the apex. Preserve it in the key.
            base = value.removeprefix(".") if allow_dot and kind == "domain_suffix" else value
            if len(base) > 253 or any(not re.fullmatch(r"[a-zA-Z0-9_-]{1,63}", label)
                                     for label in base.split(".")):
                raise ValueError("Unsupported DNS literal")
            value = value.lower()
        result.add((kind, value))
    if not result:
        raise ValueError("Empty domain group")
    return result


def _coverage(kind, value, other):
    """Prove only literal DNS coverage. Never execute or expand upstream patterns."""
    if kind not in ("domain", "domain_suffix"):
        return "incomparable"
    base = value.removeprefix(".")
    # A strict subdomain suffix alone cannot prove apex coverage. Conversely,
    # having an exact apex never proves coverage of that apex's descendants.
    if ("domain_suffix", base) in other:
        return "covered_by_suffix"
    if (kind == "domain_suffix" and ("domain_suffix", "." + base) in other
            and (value.startswith(".") or ("domain", base) in other)):
        return "covered_by_suffix"
    while "." in base:
        base = base.split(".", 1)[1]
        if ("domain_suffix", base) in other or ("domain_suffix", "." + base) in other:
            return "covered_by_suffix"
    # The other side may still match through a regex or keyword.
    return "no_literal_cover"


def _counts(a, b, common):
    return {"canonical": a, "official": b, "common": common,
            "canonical_only": a - common, "official_only": b - common}


def _site_group(spec, document, lookup):
    remote = _domain_set(_rules(document, KINDS, singletons=True), allow_dot=True)
    group, sep, attribute = spec.partition("@")
    entries = lookup(group)
    if sep:
        # Match the same attribute-key semantics as feeds.domain_rows.
        # An explicit !cn label is not the complement of @cn.
        entries = {entry for entry, attrs in entries.items()
                   if "@" not in attribute
                   and any(json.loads(attr)["key"].lower() == attribute for attr in attrs)}
    if not entries:
        return {"status": "unmapped", "official": len(remote)}
    local = _domain_set(entries, allow_dot=False)
    result = {"status": "compared", **_counts(len(local), len(remote), len(local & remote))}
    # Keep regex/keywords as opaque strings. Even equal counts cannot prove
    # identical semantics in clients with different matching engines.
    patterns = [sum(kind in {"domain_regex", "domain_keyword"} for kind, _ in rows)
                for rows in (local, remote)]
    if any(patterns):
        result.update(canonical_patterns=patterns[0], official_patterns=patterns[1])
    return result


def _address_counts(a, b):
    counts = _counts(_size(a), _size(b), _size(intersection(a, b)))
    return {key: str(count) for key, count in counts.items()}


def _ip_group(spec, document, groups):
    remote = _ranges((ipaddress.ip_network(value, strict=True)
                      for _, value in _rules(document, {"ip_cidr"}, singletons=True)), require_both=False)
    if spec not in groups:
        return {"status": "unmapped", **{f"ipv{v}": {"official": str(_size(remote[v]))}
                                       for v in (4, 6)}}
    record = groups[spec]
    if any(k == 3 and value != 0 for k, value in fields(record)):
        raise ValueError("Inverted IP category")
    local = _ranges(cidrs(record), require_both=False)
    return {"status": "compared", **{f"ipv{v}": _address_counts(local[v], remote[v]) for v in (4, 6)}}


def compare_groups(canonical: Path, documents: dict) -> dict:
    """Count structural tag differences. CN is checked separately and fails closed."""
    site = tags((canonical / "geosite.dat").read_bytes())
    ips = tags((canonical / "geoip.dat").read_bytes())

    @lru_cache(maxsize=1)
    def lookup(group):
        return domain_tag(site[group]) if group in site else {}

    summary = {}
    for name in sorted(documents, key=lambda n: (n.removesuffix(".srs").partition("@")[0], n)):
        if name in {"geosite-cn.srs", "geoip-cn.srs"}:
            continue
        # A non-CN file with unknown semantics must stay visible in the audit.
        # Never reuse part of its rule set or report zero differences.
        family, _, spec = name.removesuffix(".srs").lower().partition("-")
        try:
            if not name.endswith(".srs") or not spec:
                raise ValueError("Invalid group name")
            if family == "geosite":
                summary[name] = _site_group(spec, documents[name], lookup)
            elif family == "geoip":
                summary[name] = _ip_group(spec, documents[name], ips)
            else:
                raise ValueError("Unknown group format")
        except (ValueError, KeyError, IndexError, TypeError):
            summary[name] = {"status": "unsupported"}
    return summary


def _domain_rows(a, b, coverage):
    for side, source, other in (("canonical_only", a, b), ("official_only", b, a)):
        counts = Counter(covered_by_suffix=0, no_literal_cover=0, incomparable=0)
        for kind, value in sorted(source - other):
            status = _coverage(kind, value, other)
            counts[status] += 1
            yield {"side": side, "kind": kind, "value": value, "coverage": status}
        coverage[side] = dict(counts)


def _ranges(networks, *, require_both=True):
    def validated():
        for net in networks:
            if net.prefixlen == 0:
                raise ValueError("Default route in IP category")
            yield net

    result = intervals(validated())
    if not any(result.values()):
        raise ValueError("Empty IP category")
    if require_both and (not result[4] or not result[6]):
        raise ValueError("Expected both IPv4 and IPv6 in CN category")
    return result


def _complement(rows, maximum):
    cursor = 0
    for lo, hi in rows:
        if cursor < lo:
            yield cursor, lo - 1
        cursor = hi + 1
    if cursor <= maximum:
        yield cursor, maximum


def _size(rows):
    return sum(hi - lo + 1 for lo, hi in rows)


def _ip_rows(a, b, summary):
    for family, address in ((4, ipaddress.IPv4Address), (6, ipaddress.IPv6Address)):
        label = f"ipv{family}"
        maximum = (1 << address(0).max_prefixlen) - 1
        counts = _counts(_size(a[family]), _size(b[family]), _size(intersection(a[family], b[family])))
        # Even modest IPv6 ranges exceed JSON consumers' exact integer precision.
        summary[label] = {key: str(count) for key, count in counts.items()}
        for side, source, other in (("canonical_only", a, b), ("official_only", b, a)):
            total = 0
            for lo, hi in intersection(source[family], list(_complement(other[family], maximum))):
                for net in ipaddress.summarize_address_range(address(lo), address(hi)):
                    total += net.num_addresses
                    yield {"side": side, "kind": label, "value": str(net)}
            if total != counts[side]:
                raise ValueError("CIDR difference count mismatch")


def compare(canonical: Path, official_sites: dict, official_ips: dict, out: Path) -> dict:
    """Write deterministic diagnostic deltas, never modify the input release."""
    local_sites = _domain_set(domain_tag(_cn(canonical / "geosite.dat")), allow_dot=False)
    remote_sites = _domain_set(_rules(official_sites, KINDS), allow_dot=True)
    record = _cn(canonical / "geoip.dat")
    if any(k == 3 and value != 0 for k, value in fields(record)):
        raise ValueError("Inverted CN category")
    local_ips = _ranges(cidrs(record))
    remote_ips = _ranges(ipaddress.ip_network(value, strict=True)
                         for _, value in _rules(official_ips, {"ip_cidr"}))

    stats = _counts(len(local_sites), len(remote_sites), len(local_sites & remote_sites))
    stats["coverage"] = {}
    summary = {"domains": stats, "files": {}}
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in (
        ("domain-diff.ndjson.gz", _domain_rows(local_sites, remote_sites, stats["coverage"])),
        ("ip-diff.ndjson.gz", _ip_rows(local_ips, remote_ips, summary)),
    ):
        path = out / name
        count, _ = jsonl_archive(path, rows)
        summary["files"][name] = {"records": count, "sha256": digest(path)}
    return summary

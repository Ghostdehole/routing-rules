"""Read-only corroboration from the exact source snapshots in a verified release."""
import ipaddress
import re
from pathlib import Path

from routing_rules.clients.feeds import digest, read
from routing_rules.core.geo import cidrs
from routing_rules.mainland.compare import _cn, _ranges, _rules, _size
from routing_rules.mainland.sources import MIB, fetch
from routing_rules.core.sources import sha
from routing_rules.core.supplement import intersection, intervals

DNS = ("accelerated-domains.china.conf", "apple.china.conf", "google.china.conf")
BGP = "chnroutes.txt"
RAW = "https://raw.githubusercontent.com/"
DNS_BASE = RAW + "felixonmars/dnsmasq-china-list/"
BGP_BASE = RAW + "misakaio/chnroutes2/"


def _snapshot(cache, name, info, offline):
    """The verified feed has a BGP prefix count and digest but no byte count."""
    if name not in (*DNS, BGP):
        raise ValueError("Unexpected source")
    base = BGP_BASE if name == BGP else DNS_BASE
    url = info["url"]
    tag = re.fullmatch(re.escape(base) + r"([a-f0-9]{40})/" + re.escape(name), url)
    if not tag or not re.fullmatch(r"[a-f0-9]{64}", info["sha256"]):
        raise ValueError("Upstream must be a pinned raw GitHub file")
    if name == BGP and tag[1] != info["revision"]:
        raise ValueError("Misaka revision mismatch")
    limit = (2 if name == BGP else 16) * MIB
    size = info.get("size") if name == BGP else info["size"]
    if (name in DNS or "size" in info) and (type(size) is not int or not 0 < size <= limit):
        raise ValueError("Bad source size")
    path = cache / info["sha256"]
    if path.is_file():
        if path.stat().st_size > (size or limit):
            raise ValueError("Oversize source cache")
        data = path.read_bytes()
    elif offline:
        raise ValueError("Missing offline source " + name)
    else:
        data = fetch(url, size or limit)
    if not data or (size is not None and len(data) != size) or sha(data) != info["sha256"]:
        raise ValueError("Source size or checksum mismatch for " + name)
    if not path.exists():
        path.write_bytes(data)
    return data, {"url": url, "sha256": info["sha256"], "size": len(data), "revision": tag[1]}


def _labels(host):
    # Inputs are literal ASCII DNS names (IDNs in A-label form).
    value = host.removesuffix(".").lower()
    labels = value.split(".")
    if (not host.isascii() or len(value) > 253 or
            any(not re.fullmatch("[a-z0-9_-]{1,63}", part) for part in labels)):
        raise ValueError("Invalid literal hostname")
    return labels


def _domains(data):
    domains = set()
    for line in data.decode("utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.fullmatch(r"server=/([^/]+)/[0-9.]+", line)
        if not match:
            raise ValueError("Unknown domain source syntax")
        domains.add(".".join(_labels(match[1])))
    if not domains:
        raise ValueError("Empty domain list")
    return domains


def _matches(host, pools):
    labels = _labels(host)
    suffixes = {".".join(labels[i:]) for i in range(len(labels))}
    return [name for name, pool in pools.items() if not suffixes.isdisjoint(pool)]


def _observed(data, expected):
    rows = [ipaddress.IPv4Network(line) for line in data.decode("ascii").splitlines()
            if line and not line.startswith("#")]
    if (type(expected) is not int or len(rows) != expected or not rows
            or len(set(rows)) != expected or any(not net.prefixlen for net in rows)):
        raise ValueError("Invalid Misaka prefix list")
    return intervals(rows)[4]


def _ipv4_counts(canonical, official, misaka):
    # Intersect normalized address intervals, not CIDR strings or prefix counts.
    local = list(intersection(canonical, misaka))
    remote = list(intersection(official, misaka))
    common = _size(intersection(local, remote))
    return {"canonical_only_in_misaka": _size(local) - common,
            "official_only_in_misaka": _size(remote) - common,
            "common_in_misaka": common,
            "misaka_only": _size(misaka) - _size(local) - _size(remote) + common,
            "misaka_total": _size(misaka)}


def corroborate(work: Path, documents: dict, hosts: list[str], offline: bool):
    canonical = work / "canonical"
    sources = read(canonical / "manifest.json")["sources"]
    bgp = read(work / "bulk" / "cn-bgp-provenance.json")
    geo = canonical / "geoip.dat"
    if (bgp["schema"] != 1 or bgp["canonical_input"] != "geoip.dat#cn"
            or bgp["canonical_sha256"] != digest(geo)):
        raise ValueError("Misaka comparison targets another baseline")
    cache = work / "source-evidence"
    cache.mkdir(exist_ok=True)
    locks, pools = {}, {}
    for name in DNS:
        data, locks[name] = _snapshot(cache, name, sources[name], offline)
        pools[name] = _domains(data)
        locks[name]["suffixes"] = len(pools[name])
    if len({locks[name]["revision"] for name in DNS}) != 1:
        raise ValueError("Mixed dnsmasq-china-list snapshots")
    matches = {host: _matches(host, pools) for host in hosts}
    data, locks[BGP] = _snapshot(cache, BGP, bgp, offline)
    observed = _observed(data, bgp["observed_prefixes"])
    locks[BGP]["observed_prefixes"] = bgp["observed_prefixes"]
    locks[BGP]["license"] = bgp["license"]
    locks[BGP]["attribution"] = bgp["attribution"]
    local = _ranges(cidrs(_cn(geo)))[4]
    official = _ranges(ipaddress.ip_network(value)
                       for _, value in _rules(documents["geoip-cn.srs"], {"ip_cidr"}))[4]
    report = {
        "sources": locks,
        "hosts": len(matches),
        "matched_hosts": sum(bool(items) for items in matches.values()),
        "ipv4": _ipv4_counts(local, official, observed),
        "scope": "All three felixonmars lists share one upstream. Source overlaps are not "
                 "independent votes. Misaka measures IPv4 route observations only, "
                 "not IPv6, country ownership, or the final routing decision.",
    }
    return report, matches

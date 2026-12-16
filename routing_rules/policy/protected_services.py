"""Shared positive exceptions for the PassWall policy, client exports and ad filters."""
import ipaddress
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
PRECEDENCE = json.loads((ROOT / "policies/precedence.json").read_bytes())
WECHAT = json.loads((ROOT / "policies/wechat.json").read_bytes())


def terms(row):
    pairs = set()
    for kind in ("suffix", "host"):
        for h in row.get(kind, []):
            if not re.fullmatch(r"(?:[a-z0-9][a-z0-9-]*\.)+[a-z]{2,63}", h):
                raise ValueError("Invalid protected hostname")
            pairs.add(("domain" if kind == "host" else "domain_suffix", h))
    for token in row.get("ip", []):
        net = ipaddress.ip_network(token)
        if not net.is_global or net.prefixlen != net.max_prefixlen:
            raise ValueError("Only reviewed host addresses are valid for these exceptions")
        pairs.add((f"ipv{net.version}", str(net)))
    if not pairs:
        raise ValueError("Empty protected service")
    return pairs


def wechat():
    groups = WECHAT["groups"]
    if len(groups) != len(set(r["id"] for r in groups)) or set(r["id"] for r in groups) != {
            "messages", "connections", "media", "miniprogram", "payment", "calls", "httpdns"}:
        raise ValueError("WeChat protection is incomplete")
    for row in groups:
        if not row["sources"] or any(not WECHAT["references"][s].startswith("https://") for s in row["sources"]):
            raise ValueError("Missing WeChat evidence")
    return set().union(*(terms(r) for r in groups))


def protected_hosts():
    groups = [wechat(), *(terms(row) for row in PRECEDENCE["passwall"])]
    return {host for group in groups for kind, host in group if kind in ("domain", "domain_suffix")}


def as_passwall(entries):
    types = {"domain": "full:", "domain_suffix": "domain:"}
    domains = sorted(types[k] + v for k, v in entries if k in types)
    ips = sorted(v for k, v in entries if k in ("ipv4", "ipv6"))
    return domains, ips

"""Shared positive exceptions for the PassWall policy, client exports and ad filters."""
import ipaddress
import json
from datetime import date
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
PRECEDENCE = json.loads((ROOT / "policies/precedence.json").read_bytes())
WECHAT = json.loads((ROOT / "policies/wechat.json").read_bytes())


# The NI network guide lists these update endpoints explicitly. It also
# mentions shared CDNs and customer-managed servers, which are not NI exits.
NI_GUIDE = ("https://www.ni.com/en/support/security/"
            "configuring-software-and-hardware-firewalls-to-support-national-.html")
NI_UPDATES = ("conduit-locator.ni.com", "conduit.ni.com", "delta.ni.com",
              "download.ni.com", "ftp.ni.com")


ALTIUM_GUIDE = ("https://www.altium.com/documentation/knowledge-base/altium-designer/"
                 "network-requirements-for-altium-designer-installation-and-update")
# The installation guide names additional interfaces on subdomains. Its authority
# never extends to customer-managed hosts or to every service under altium.com.
ALTIUM_SETUP = (
    "actionwait.altium.com", "appregistry.api.altium.com", "appregistry.live.altium.com",
    "auth.altium.com", "install.altium.com", "installation.altium.com", "prd-v3.altium.com",
    "vaultinstall.altium.com", "vaultinstallation.api.altium.com", "vaultinstallation.live.altium.com",
)

# Exact hosts independently identified by the publisher. app.box.com and
# upload.app.box.com already have owners. Do not take them away from users.
NETWORK_ENTRIES = {
    "entry-box-authorization": ("https://developer.box.com/guides/tooling/postman", ("account.box.com",)),
    "entry-box-files": (
        "https://developer.box.com/guides/api-calls/allowing-domain-access",
        ("api.box.com", "upload.box.com", "dl.boxcloud.com", "public.boxcloud.com",
         *(f"dl{i}.boxcloud.com" for i in range(2, 21))),
    ),
    "entry-box-preview": (
        "https://developer.box.com/guides/embed/ui-elements/installation",
        ("cdn01.boxcdn.net",),
    ),
    "entry-moonlight-ios-test": (
        "https://github.com/moonlight-stream/moonlight-ios/blob/"
        "adb8372cd374f923b32e4070fb4476aedcc2618a/Limelight/Stream/Connection.h",
        ("ios.conntest.moonlight-stream.org",),
    ),
}
NETWORK_HOSTS = frozenset(h for _, hosts in NETWORK_ENTRIES.values() for h in hosts)
# An issuer's public site references the quote API and its chart renderer.
# Keep these exact hosts out of parent suffixes and all ad exceptions.
QUOTE_ENTRY = "entry-hk-market-quotes"
QUOTE_SOURCE = "https://www.cmschina.com.hk/"
QUOTE_HOSTS = ("services1.aastocks.com", "webchart.aastocks.com")
BANK_PORTALS = frozenset({"www.fusionbank.com", "www.livibank.com", "www.pingandb.com"})
FINANCE_ENTRIES = BANK_PORTALS.union(QUOTE_HOSTS)
LIGHT_INK = frozenset({"lightink.zhendong.ltd", "api.lightink.zhendong.ltd"})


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


def overseas_terms(rows=None):
    """Direction only. Never treat these service boundaries as ad exceptions."""
    reviewed = PRECEDENCE["overseas_services"] if rows is None else rows
    result, seen = set(), set()
    for row in reviewed:
        date.fromisoformat(row["reviewed_on"])
        url = urlsplit(row["source"])
        key = row["key"]
        field = "host" if "host" in row else "suffix"
        if (set(row) != {"key", field, "source", "reviewed_on"}
                or not isinstance(row[field], list) or not re.fullmatch("[a-z0-9-]+", key)
                or key in seen or url.scheme != "https" or url.netloc != url.hostname
                or not url.hostname or url.query or url.fragment):
            raise ValueError("Invalid regional service evidence")
        seen.add(key)
        # Wildcards require an explicit vendor network specification. Ordinary
        # product homepages can never be promoted to a parent or an IP range.
        if key == "entry-altium-setup":
            if field != "host" or row["source"] != ALTIUM_GUIDE or tuple(row[field]) != ALTIUM_SETUP:
                raise ValueError("Unreviewed Altium setup host")
        elif key == QUOTE_ENTRY:
            if field != "host" or (row["source"], tuple(row[field])) != (QUOTE_SOURCE, QUOTE_HOSTS):
                raise ValueError("Unreviewed public quote service")
        elif key in NETWORK_ENTRIES:
            if field != "host" or (row["source"], tuple(row[field])) != NETWORK_ENTRIES[key]:
                raise ValueError("Unreviewed network entry " + key)
        elif key.startswith("entry-"):
            if (field != "host" or row[field] != [url.hostname]
                    or key != "entry-" + url.hostname.replace(".", "-")):
                raise ValueError("Unrelated public entry")
        elif key == "ni-software-update":
            if (field != "host" or row["source"] != NI_GUIDE
                    or tuple(row[field]) != NI_UPDATES):
                raise ValueError("Unreviewed NI service boundary")
        elif field == "suffix":
            if (key, row[field], row["source"]) != (
                    "voov-meeting", ["voovmeeting.com"], "https://meeting.tencent.com/support/topic/1929/"):
                raise ValueError("Unreviewed regional wildcard")
        else:
            apex = url.hostname.removeprefix("www.")
            if not set(row[field]) <= {apex, "www." + apex}:
                raise ValueError("Unrelated regional domain")
        entries = terms(row)
        if entries & result or len(entries) != len(row[field]):
            raise ValueError("Duplicate regional service")
        result.update(entries)
    return result


def reviewed_entries():
    """Read only the individually reviewed direction records, never the test inventory."""
    entries = [r for r in PRECEDENCE["overseas_services"] if r["key"].startswith("entry-")]
    scope = overseas_terms(entries)
    if not scope or any(kind != "domain" for kind, _ in scope):
        raise ValueError("Expected exact service entries")
    return frozenset(host for _, host in scope)


def late_entries():
    """Exact fallbacks. Leave the earlier optional service groups in control."""
    result = {}
    for item in PRECEDENCE["after_selectors"]:
        if set(item) != {"host", "selector", "source"}:
            raise ValueError("Unknown after-selector field")
        host, selector = item["host"], item["selector"]
        if (not isinstance(host, str) or not re.fullmatch(r"(?:[a-z0-9][a-z0-9-]*\.)+[a-z]{2,63}", host)
                or host in result or not isinstance(selector, str) or not re.fullmatch("Pf[A-Za-z0-9]+", selector)):
            raise ValueError("Invalid or repeated after-selector hostname or platform")
        if not isinstance(item["source"], str) or not item["source"].startswith("https://"):
            raise ValueError("Unverified after-selector entry")
        result[host] = selector
    if not result or not reviewed_entries().isdisjoint(result):
        raise ValueError("Missing or overlapping after-selector entries")
    return result


def bind_late_entries(rows):
    """Append once to the existing world group, below all individual selectors."""
    choices = {row["id"]: row for row in rows}
    fallback = choices["PfDomainsWorld"]
    if fallback["outbound"] != "default" or len(choices) != len(rows):
        raise ValueError("The world fallback or selector IDs changed")
    extra = []
    for host, selector in late_entries().items():
        earlier = choices.get(selector)
        if not earlier or earlier["rank"] >= fallback["rank"] or earlier["outbound"] != "inherit":
            raise ValueError(f"{host} requires {selector} before the world fallback")
        if "full:" + host in fallback["domains"]:
            raise ValueError("Repeated world fallback for " + host)
        extra.append("full:" + host)
    fallback["domains"].extend(sorted(extra))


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

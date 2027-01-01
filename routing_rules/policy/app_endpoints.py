"""Append reviewed service endpoints after ranking, before producing any client formats."""
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
import json
import re

PATH = "policies/app-endpoints.json"
ROOT = Path(__file__).resolve().parents[2]
HOST = re.compile(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}")
EVIDENCE_SITES = {
    "model-studio-international": "help.aliyun.com",
    "coding-international": "www.alibabacloud.com",
    "cmhk-prepaid": "omniapi.hk.chinamobile.com",
    "cmhk-portal": "www.hk.chinamobile.com",
    "cmhk-policy": "protocol.verification.hk.chinamobile.com",
    "cmi-portal": "www.cmi.chinamobile.com",
    "taptap-international": "developer.taptap.cn",
    "apple-private-compute": "support.apple.com",
    "microsoft-online": "learn.microsoft.com",
    "outlook-discovery": "learn.microsoft.com",
    "azure-rights": "learn.microsoft.com",
    "minecraft-education": "edusupport.minecraft.net",
    "git-windows-updates": "github.com",
    "ntfy-official": "docs.ntfy.sh",
    "signal-verification": "github.com",
    "github-copilot-service": "docs.github.com",
}
BASE = {
    "PfAliyunIntl": "aliyun@!cn", "PfAlibabaIntl": "alibaba@!cn",
    "PfChinamobileIntl": "chinamobile@!cn", "PfAppleIntelligence": "apple-intelligence",
    "PfGithubCopilot": "github-copilot",
    "PfMojang": "mojang", "PfXbox": "xbox", "PfApple": "apple", "PfMicrosoft": "microsoft",
    "PfAzure": "azure", "PfOverseasRegion": None,
    "PfSignal": "signal", "PfDomainsWorld": "geolocation-!cn",
}


def validate(doc):
    if (set(doc) != {"schema", "reviewed", "scope", "services"} or type(doc["schema"]) is not int
            or doc["schema"] != 1 or doc["scope"] != "route-and-dns-only"):
        raise ValueError("Invalid app endpoint manifest")
    date.fromisoformat(doc["reviewed"])
    seen, keys = set(), set()
    for row in doc["services"]:
        src = urlsplit(row["source"])
        key, parent, child = row["key"], row["default"], row.get("selector")
        if (set(row) - {"key", "source", "exact", "selector", "default"}
                or not re.fullmatch("[a-z0-9-]+", key) or key in keys or parent not in BASE
                or ("selector" in row and (child not in BASE or child == parent))
                or src.scheme != "https" or not src.hostname or src.netloc != src.hostname
                or src.hostname != EVIDENCE_SITES.get(key)
                or not src.path.strip("/") or any(c in row["source"] for c in ("?", "#", "\\"))
                or any(c.isspace() or ord(c) < 32 for c in row["source"])):
            raise ValueError("Unreviewed app endpoint origin or selector")
        keys.add(key)
        # Regional MaaS suffixes are shared by public and VPC endpoints.
        exact = row["exact"]
        if (not isinstance(exact, list) or not exact
                or any(not isinstance(h, str) or not HOST.fullmatch(h) for h in exact)
                or exact != sorted(set(exact)) or seen.intersection(exact)):
            raise ValueError("Invalid or repeated app host")
        seen.update(exact)
    if keys != EVIDENCE_SITES.keys():
        raise ValueError("Incomplete app endpoint manifest")
    return doc["services"]


SERVICES = validate(json.loads((ROOT / PATH).read_bytes()))


def exact_hosts(key=None):
    return frozenset(h for r in SERVICES if key is None or key in (r["default"], r.get("selector"))
                     for h in r["exact"])


def terms(key):
    return sorted("full:" + h for h in exact_hosts(key))


def bind(rows):
    """Keep upstream aliases and catalog ranks, pin the chosen parent/child relationship."""
    by_id = {row["id"]: row for row in rows}
    if len(by_id) != len(rows) or not BASE.keys() <= by_id.keys():
        raise ValueError("Missing or duplicate app selector")
    for item in SERVICES:
        parent = by_id[item["default"]]
        if parent["outbound"] != "default":
            raise ValueError("App endpoint lost its active parent: " + parent["id"])
        if "selector" in item:
            child = by_id[item["selector"]]
            if child["outbound"] != "inherit" or child["rank"] >= parent["rank"]:
                raise ValueError("App selector shadowed by parent: " + child["id"])
    updates = []
    for key, tag in BASE.items():
        row = by_id[key]
        if not isinstance(row.get("domains"), list) or not all(
                isinstance(term, str) and term for term in row["domains"]):
            raise ValueError("Invalid app selector domains: " + key)
        if tag and row["domains"] != ["geosite:" + tag]:
            raise ValueError("App selector changed source: " + key)
        extra = terms(key)
        if set(extra).intersection(row["domains"]):
            raise ValueError("Repeated app binding: " + key)
        updates.append((row, extra))
    for row, extra in updates:
        row["domains"].extend(extra)


def witnesses():
    """Yield each exact owner witness once. Never create a tenant wildcard."""
    for row in SERVICES:
        for host in row["exact"]:
            yield host, row


def check_owners(verdict, desktop=False, *, overrides=None):
    """Check first hits on both planes via the caller's verified lookup."""
    for host, row in witnesses():
        owner = row["default"]
        if desktop or row.get("selector") == "PfAppleIntelligence":
            owner = row.get("selector", owner)
        actual = verdict(host)
        wanted = (overrides or {}).get(host, (owner, "proxy"))
        if actual != wanted:
            raise ValueError(f"App endpoint {host} first matched {actual}, expected {wanted[0]} + {wanted[1]}")

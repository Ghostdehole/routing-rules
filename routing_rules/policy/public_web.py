"""Reviewed web entry points. No addresses, implicit ad exceptions or probe-driven changes."""
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from routing_rules.policy.protected_services import terms

ROOT = Path(__file__).resolve().parents[2]
# These positions are independent of the upstream geosite sizes. A new suffix
# or a change in direction needs separate review even if the homepage works.
SLOTS = {
    "PfCiticsHk": "direct", "PfHkFinanceWeb": "direct",
    "PfHkPublicWeb": "direct", "PfHkMobileWeb": "direct",
    "PfFutuWeb": "default", "PfFinanceWeb": "default",
}
CITICS = "citics.com.hk"
OCBC = "www.ocbc.com"
IFAST_ASSET = "secure.fundsupermart.com"
FINANCE_PAIR = frozenset({OCBC, IFAST_ASSET})
# Only these complete, previously reviewed service matrices may omit the pair.
# Hash the parsed services to ignore whitespace and key order in shipped JSON.
PREVIOUS_WEB = {
    "4d0a7478710d509dcc6636435d8963f06c8dbcb711804e02def6048076bc1b71",  # 0cd132d, before SC
    "0f92c98b2b47b8296446629a0f4910f42197052b87bf6715964cf7b4ce8d62e1",  # d25d83f, 23dd93a
}
# Public pages can reference a small number of related resources. Each one
# has a specific official source. A different service's home page is no proof.
RESOURCES = {
    "PfFutuWeb": {
        "www.futuhk.com": {"cdn.futustatic.com", "static.futunn.com", "blogimg.futunn.com",
                           "www.futuhkapp.com", "www.futunn.com"},
    },
    "PfFinanceWeb": {
        "www.ifastgb.com": {"static.ifastgb.com", "communication-app.ifastgb.com", IFAST_ASSET},
        "www.mql5.com": {"c.mql5.com"},
        OCBC: set(),
        "www.sc.com": set(),  # The same website serves several markets.
    },
}
MOBILE = frozenset({"www.cmi.chinamobile.com", "www.hk.chinamobile.com"})


def finance_expanded(services=None):
    """The shipped web table, not the pre-existing OCBC witness, identifies the migration."""
    if services is None:
        services = SERVICES
    rows = [r for r in services if r["id"] == "PfFinanceWeb"]
    if len(rows) == 1 and FINANCE_PAIR <= set(rows[0].get("host", ())):
        return True
    encoded = json.dumps(services, sort_keys=True, separators=(",", ":")).encode()
    if sha256(encoded).hexdigest() not in PREVIOUS_WEB:
        raise ValueError("Incomplete OCBC and iFAST update or unknown public web snapshot")
    return False


def validate(doc):
    if (set(doc) != {"scope", "reviewed", "services"} or doc["scope"] != "route-and-dns-only"
            or [r["id"] for r in doc["services"]] != list(SLOTS)):
        raise ValueError("Incomplete or reordered public web policy")
    date.fromisoformat(doc["reviewed"])
    expanded = finance_expanded(doc["services"])
    seen = set()
    for row in doc["services"]:
        key, slug = row["id"], row["key"]
        kind = "suffix" if key == "PfCiticsHk" else "host"
        if (set(row) != {"key", "label", "id", "outbound", "sources", kind}
                or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug)
                or "Pf" + "".join(w.capitalize() for w in slug.split("-")) != key
                or row["outbound"] != SLOTS[key] or not row["label"].strip()):
            raise ValueError("Invalid public web binding " + key)
        hosts = row[kind]
        links = [urlsplit(u) for u in row["sources"]]
        origins = {u.hostname for u in links}
        if (not isinstance(hosts, list) or hosts != sorted(set(hosts)) or seen.intersection(hosts)
                or len(terms(row)) != len(hosts) or not links or len(links) != len(origins)
                or any(u.scheme != "https" or u.netloc != u.hostname or u.fragment or u.query for u in links)):
            raise ValueError("Repeated or unverified public web endpoint " + key)
        if key == "PfCiticsHk":
            if hosts != [CITICS] or origins != {CITICS, "www." + CITICS}:
                raise ValueError("Unexpected securities suffix")
        elif (CITICS in hosts or any(h.endswith("." + CITICS) for h in hosts)
              or (key == "PfHkMobileWeb" and set(hosts) != MOBILE)):
            raise ValueError("Incorrect regional boundary")
        elif key in RESOURCES:
            by_site = RESOURCES[key]
            required = set(by_site)
            assets = set().union(*by_site.values())
            if key == "PfFinanceWeb" and not expanded:
                required.remove(OCBC)
                assets.remove(IFAST_ASSET)
                if "www.sc.com" not in hosts:
                    required.remove("www.sc.com")
            if (origins != required or set(hosts) != required | assets
                    or set(row["sources"]) != {"https://" + h + "/" for h in required}):
                raise ValueError("Unreviewed shared asset or reporting host")
        elif origins != set(hosts) or any(not h.startswith("www.") for h in hosts):
            raise ValueError("Only reviewed public website hosts are accepted")
        seen.update(hosts)
    return doc["services"]


SERVICES = validate(json.loads((ROOT / "policies/public-web.json").read_bytes()))


def require_current(services=SERVICES):
    if not finance_expanded(services):
        raise ValueError("Previous public web snapshot is only valid for desktop replay")


def owners(services):
    return {host: (r["id"], "direct" if r["outbound"] == "direct" else "proxy")
            for r in services for host in r.get("host", [CITICS, "www." + CITICS])}


OWNERS = owners(SERVICES)


def check_cases(cases, services=SERVICES):
    by_host = {c["host"]: c for c in cases}
    index = owners(services)
    links = {r["id"]: set(r["sources"]) for r in services}
    # OCBC was a reviewed regional origin before it had a website selector.
    if by_host.get(OCBC) != {"host": OCBC, "expect": "proxy", "scope": "origin",
                            "evidence": "https://" + OCBC + "/"}:
        raise ValueError("Missing or invalid OCBC website witness")
    if (IFAST_ASSET in by_host) != finance_expanded(services):
        raise ValueError("Mismatched iFAST website asset " + IFAST_ASSET)
    if ("www.sc.com" in by_host) != ("www.sc.com" in index):
        raise ValueError("Mismatched standalone public website www.sc.com")
    for host, (owner, action) in index.items():
        case = by_host.get(host, {})
        candidates = links[owner]
        if owner in RESOURCES:
            candidates = {"https://" + origin + "/" for origin, group in RESOURCES[owner].items()
                          if host == origin or host in group}
            expected_scope = "origin" if host in RESOURCES[owner] else "endpoint"
            if case.get("scope") != expected_scope:
                raise ValueError("Incorrect public web evidence scope at " + host)
        if case.get("expect") != action or case.get("evidence") not in candidates:
            raise ValueError("Public web evidence or route missing at " + host)
    return True

"""Reviewed web entry points. No addresses, implicit ad exceptions or probe-driven changes."""
from datetime import date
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
# Public pages can reference a small number of related resources. Each one
# has a specific official source. A different service's home page is no proof.
RESOURCES = {
    "PfFutuWeb": {
        "www.futuhk.com": {"cdn.futustatic.com", "static.futunn.com", "blogimg.futunn.com",
                           "www.futuhkapp.com", "www.futunn.com"},
    },
    "PfFinanceWeb": {
        "www.ifastgb.com": {"static.ifastgb.com", "communication-app.ifastgb.com"},
        "www.mql5.com": {"c.mql5.com"},
        "www.sc.com": set(),  # The same website serves several markets.
    },
}
MOBILE = frozenset({"www.cmi.chinamobile.com", "www.hk.chinamobile.com"})


def validate(doc):
    if (set(doc) != {"scope", "reviewed", "services"} or doc["scope"] != "route-and-dns-only"
            or [r["id"] for r in doc["services"]] != list(SLOTS)):
        raise ValueError("Incomplete or reordered public web policy")
    date.fromisoformat(doc["reviewed"])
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
            # Sites with linked resources must travel with every listed dependency.
            # Standalone sites may be absent from older sealed snapshots.
            required = {o for o, assets in by_site.items() if assets}
            if not required <= origins <= by_site.keys() or set(hosts) != origins.union(*by_site.values()):
                raise ValueError("Unreviewed shared asset or reporting host")
        elif origins != set(hosts) or any(not h.startswith("www.") for h in hosts):
            raise ValueError("Only reviewed public website hosts are accepted")
        seen.update(hosts)
    return doc["services"]


SERVICES = validate(json.loads((ROOT / "policies/public-web.json").read_bytes()))


def owners(services):
    return {host: (r["id"], "direct" if r["outbound"] == "direct" else "proxy")
            for r in services for host in r.get("host", [CITICS, "www." + CITICS])}


OWNERS = owners(SERVICES)


def check_cases(cases, services=SERVICES):
    by_host = {c["host"]: c for c in cases}
    index = owners(services)
    links = {r["id"]: set(r["sources"]) for r in services}
    for hosts in RESOURCES.values():
        for origin, assets in hosts.items():
            if not assets and ((origin in by_host) != (origin in index)):
                raise ValueError("Mismatched standalone public website " + origin)
    for host, (owner, action) in index.items():
        case = by_host.get(host, {})
        candidates = links[owner]
        if owner in RESOURCES:
            candidates = {"https://" + origin + "/" for origin, group in RESOURCES[owner].items()
                          if host == origin or host in group}
        if case.get("expect") != action or case.get("evidence") not in candidates:
            raise ValueError("Public web evidence or route missing at " + host)
    return True

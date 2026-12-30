"""Project reviewed GitHub Actions storage accounts without claiming Azure tenants.

The source DAT remains intact. The fixed review only claims the literal names
that GitHub lists and that can be represented by every domain-only client.
"""
from collections import Counter

DLC_REGEX = r"regexp:^productionresultssa\d+\.blob\.core\.windows\.net$"
STEM = "productionresultssa"
ZONE = "blob.core.windows.net"


def accounts(numbers):
    return frozenset(f"{STEM}{n}.{ZONE}" for n in numbers)


LEGACY = accounts(range(20))
HOSTS = LEGACY | accounts(range(30, 50)) | accounts(range(100, 200))
WITNESSES = accounts((0, 19, 30, 49, 100, 199))


def check_meta(meta):
    """Check the actual daily Meta response. Never acquire a newly named tenant implicitly."""
    domains = meta.get("domains") if isinstance(meta, dict) else None
    actions = domains.get("actions") if isinstance(domains, dict) else None
    if not isinstance(actions, list) or not all(isinstance(v, str) for v in actions):
        raise ValueError("Missing GitHub Meta domains.actions")
    counts = Counter(actions)
    if any(counts[v] != 1 for v in HOSTS):
        raise ValueError("GitHub Meta storage inventory changed, review the affected accounts")
    return HOSTS


def shared_parent(host):
    host = host.lower().removeprefix(".")
    return host == ZONE or ZONE.endswith("." + host)


def normalize(rows):
    """Reconcile one upstream spelling change before applying the original size limits."""
    if any(r and shared_parent(r[0].lower().removeprefix("domain:")) for r in rows):
        raise ValueError("Unreviewed shared GitHub storage suffix")
    storage = [r for r in rows if r and STEM in r[0].lower()]
    prior = [["full:" + host] for host in sorted(LEGACY)]
    if sorted(storage) == prior:
        return rows
    if storage != [[DLC_REGEX]]:
        raise ValueError("Review GitHub Actions storage expression or explicit accounts")
    i = rows.index(storage[0])
    return rows[:i] + prior + rows[i+1:]


def _storage_expression(entries):
    """Validate either audited encoding and return the regex only when present."""
    pattern = (1, DLC_REGEX.partition(":")[2])
    selected = {(k, v) for k, v in entries if STEM in v.lower()}
    if any((k == 2 and shared_parent(v)) or (k not in (2, 3) and (k, v) != pattern)
           for k, v in entries):
        raise ValueError("Shared storage suffix in GitHub GeoSite")
    if selected == {pattern}:
        return pattern
    if selected != {(3, h) for h in LEGACY}:
        raise ValueError("Review GitHub GeoSite storage accounts or expression")
    return None


def source_weight(entries):
    """Count the original storage literals for ordering, before adding Meta accounts."""
    return len(entries) - 1 + len(LEGACY) if _storage_expression(entries) else len(entries)


def project(entries, render):
    """Retain the original tag when possible. Never send the numbered wildcard to a selector."""
    pattern = _storage_expression(entries)
    if pattern:
        return render((set(entries) - {pattern}) | {(3, h) for h in HOSTS})
    return ["geosite:github", *sorted("full:" + h for h in HOSTS - LEGACY)]


def validate_projection(terms):
    """Both outputs must have explicit storage names, with no shared Azure suffix."""
    inventory = {h for kind, h in terms if kind == "domain" and STEM in h}
    if (inventory != HOSTS or any(
            kind == "domain_suffix" and (STEM in v or shared_parent(v))
            or kind in {"domain_regex", "domain_keyword"}
            for kind, v in terms)):
        raise ValueError("Unexpected GitHub storage scope")


def approved_growth(previous, current):
    """One reviewed exact file diff. Unrelated additions or removals invalidate both pins."""
    expected = ((54, "630504794caf2d5ab2a8b46fa54ab9da4032c6816368132f8d699f7a0555c835"),
                (174, "70d7108f3471d3437c04fc4fac058dc66545e130a1aa222980a5fef70ccde549"))
    for group, (count, sha) in zip((previous, current), expected):
        parts = group.get("shards", [])
        if (group.get("count") != count or len(parts) != 1
                or parts[0].get("id") != "dev-github-001" or parts[0].get("count") != count
                or parts[0].get("files", {}).get("sing-box", {}).get("sha256") != sha):
            return 0
    return len(HOSTS - LEGACY)

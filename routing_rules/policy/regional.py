"""Project reviewed service boundaries without changing the upstream GeoSite."""
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from routing_rules.clients.feeds import curated_rows, read
from routing_rules.mainland.policy import suffixes
from routing_rules.policy.protected_services import PRECEDENCE


SOURCE = "policies/regional.json"
ROOT = Path(__file__).resolve().parents[2]
CN = "reviewed-cn"
SPECIFIC = "reviewed-cn-specific"
WORLD_SPECIFIC = "reviewed-world-specific"
WORLD = "reviewed-world"
LATE = "reviewed-world-late"
EARLY = (WORLD_SPECIFIC, SPECIFIC, WORLD)
DOMESTIC = ("shopping-cn", "PfDomesticRegion", "PfDomainsCn")
GROUPS = {
    WORLD_SPECIFIC: ("proxy", "大陆父域下的海外服务"),
    CN: ("direct", "已核实的大陆服务"),
    SPECIFIC: ("direct", "海外父域下的大陆服务"),
    WORLD: ("proxy", "大陆地区规则中的海外服务"),
    LATE: ("proxy", "国内域名兜底中的海外服务"),
}
KINDS = {"exact": "domain", "suffix": "domain_suffix"}
CHILD = "regional-test."
FIELDS = {"kind", "value", "desktop", "router", "target", "purpose", "reason", "sources", "confidence"}
HOST = re.compile(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
                  r"(?:[a-z]{2,63}|xn--[a-z0-9-]{1,58}[a-z0-9])")


def _source(link):
    if not isinstance(link, str) or any(c.isspace() or ord(c) < 32 for c in link):
        return False
    url = urlsplit(link)
    return (url.scheme == "https" and url.hostname and url.netloc == url.hostname
            and HOST.fullmatch(url.hostname) is not None)


def rows(spec):
    """Validate the review ledger. An exact apex and a suffix are distinct inputs."""
    if (not isinstance(spec, dict) or set(spec) != {"schema", "basis", "decisions", "boundaries"}
            or type(spec["schema"]) is not int or spec["schema"] != 1
            or not isinstance(spec["basis"], str) or not re.fullmatch(r"rules-\d{12}-[0-9a-f]{12}", spec["basis"])
            or not isinstance(spec["decisions"], list) or not spec["decisions"]
            or not isinstance(spec["boundaries"], list)):
        raise ValueError("Invalid regional policy")
    items = spec["decisions"] + spec["boundaries"]
    seen = set()
    for item in items:
        if (not isinstance(item, dict) or set(item) != FIELDS or
                not all(isinstance(item[k], str) and item[k].strip() for k in FIELDS - {"sources"})):
            raise ValueError("Incomplete regional decision")
        kind, name = item["kind"], item["value"]
        links = item["sources"]
        if (kind not in KINDS or not HOST.fullmatch(name)
                or name in {"com.cn", "net.cn", "org.cn", "gov.cn", "edu.cn", "co.uk", "com.hk", "github.io"}
                or not re.fullmatch(r"Pf[A-Za-z0-9]{1,80}", item["desktop"])
                or item["desktop"].startswith("PfOpt")
                or item["router"] not in DOMESTIC
                or item["target"] not in ("direct", "proxy")
                or item["confidence"] not in ("high", "medium", "low")
                or not isinstance(links, list) or not links or not all(map(_source, links))
                or len(links) != len(set(links))):
            raise ValueError("Invalid regional decision or evidence at " + name)
        if (kind, name) in seen:
            raise ValueError("Duplicate regional decision at " + name)
        seen.add((kind, name))
    return items


def load_policy():
    spec = json.loads((ROOT / SOURCE).read_bytes())
    rows(spec)
    return spec


def _bucket(item):
    if item["target"] == "direct":
        return CN
    return LATE if item["router"] == "PfDomainsCn" else WORLD


def project(spec):
    """Return only populated name sets. Exact names never imply a descendant."""
    items = rows(spec)
    suffix = {r["value"]: _bucket(r) for r in items if r["kind"] == "suffix"}
    result = {key: set() for key in GROUPS}
    # Resolve parents first, including a suffix before its own exact apex.
    for item in sorted(items, key=lambda r: (r["value"].count("."), r["kind"] == "exact")):
        name, kind = item["value"], item["kind"]
        key = _bucket(item)
        # A suffix covers its own apex. An exact rule at that apex may need
        # priority over the suffix, but never applies to a synthetic child.
        parts = name.split(".")
        parents = {suffix.get(".".join(parts[i:])) for i in range(int(kind == "suffix"), len(parts))}
        term = (KINDS[kind], name)
        if key != CN and CN in parents:
            key = WORLD_SPECIFIC
            if kind == "suffix":
                suffix[name] = key
        if key == CN and WORLD_SPECIFIC in parents:
            raise ValueError("Regional priorities cannot represent this nested exception at " + name)
        result[key].add(term)
        if key == CN and (WORLD in parents or (LATE in parents and item["router"] == "PfDomainsCn")):
            # The late bucket already follows shopping-cn and the mainland
            # region. Do not replace their existing first hit unnecessarily.
            result[SPECIFIC].add(term)
    return {k: v for k, v in result.items() if v}


def definitions(mapping):
    return {key: {"id": key, "label": GROUPS[key][1], "action": GROUPS[key][0], "from": [SOURCE]}
            for key in mapping}


def witnesses(spec):
    """One apex per name and one distinct child per suffix, independent of file order."""
    items = rows(spec)
    targets = {r["value"]: r["target"] for r in items if r["kind"] == "suffix"}
    targets.update((r["value"], r["target"]) for r in items if r["kind"] == "exact")
    for item in items:
        if item["kind"] == "suffix":
            host = CHILD + item["value"]
            if host in targets or len(host) > 253:
                raise ValueError("Ambiguous regional child witness at " + item["value"])
            targets[host] = item["target"]
    return dict(sorted(targets.items()))


def check_catalog(matcher, scenes, spec):
    """Validate the real files and return the hosts each optional brand must still select."""
    mapped = project(spec)
    if (matcher.groups.keys() & GROUPS.keys() != mapped.keys()
            or {k: scenes[k] for k in scenes.keys() & GROUPS.keys()} != definitions(mapped)):
        raise ValueError("Incomplete regional catalog")
    for key, terms in mapped.items():
        group = matcher.groups[key]
        files = group["files"]
        if (group["matchers"] != len(terms) or group["program"] != "routing"
                or files.get("srs") != f"sing-box/{key}.srs" or "srs-names" in files
                or files.get("sing-box") != f"sing-box/{key}.json"
                or curated_rows(read(matcher.root / files["sing-box"])) != terms):
            raise ValueError("Regional catalog does not match review at " + key)
    # The ledger records the original first hit. Daily inputs can move a
    # literal between domestic sets without changing its scope or direction.
    # Never move the reviewed rule itself: replay checks its real priority.
    domestic = []
    for key in DOMESTIC:
        group = matcher.groups.get(key, {})
        if group.get("outbound") != "direct" or not group.get("has_names"):
            raise ValueError("Invalid regional domestic source: " + key)
        domestic.append(matcher.dataset(key, "names"))
    selections = {}
    for item in rows(spec):
        key, host = item["desktop"], item["value"]
        group = matcher.groups.get(key, {})
        labels = suffixes(host)
        if (group.get("outbound") != "inherit" or group.get("position") != "before_proxyfront"
                or not group.get("has_names") or not matcher.dataset(key, "names").matches(host, labels)):
            raise ValueError("Regional decision lost its optional platform at " + host)
        covered = any(not data.suffix.isdisjoint(labels) for data in domestic)
        if not covered and not any(host in data.exact for data in domestic):
            raise ValueError("Regional decision lost its domestic source at " + host)
        # The apex may be an exact mainland-region hit while the subtree
        # belongs to the later domestic fallback. Require real suffix coverage
        # on both sides, never extrapolate from an apex or a keyword match.
        if item["kind"] == "suffix" and (not covered or matcher.dataset(key, "names").suffix.isdisjoint(labels)):
            raise ValueError("Unsubstantiated regional suffix at " + host)
        selections.setdefault(key, set()).add(host)
        if item["kind"] == "suffix":
            selections[key].add(CHILD + host)
    # An explicit late service must stay selectable. Check both directions:
    # its own descendants of a reviewed suffix, and reviewed names under it.
    for key in PRECEDENCE["late_services"]:
        if key not in matcher.groups:
            continue
        late = matcher.dataset(key, "names")
        for bucket in mapped.keys() & set(EARLY):
            early = matcher.dataset(bucket, "names")
            for host in late.exact | late.suffix | early.exact | early.suffix:
                labels = suffixes(host)
                if early.matches(host, labels) and late.matches(host, labels):
                    raise ValueError(f"{bucket} shadows optional {key} at {host}")
    return selections

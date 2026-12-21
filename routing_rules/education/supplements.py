"""Validate reviewed public directories and rejoin their exact names to current leads."""
from collections import Counter, defaultdict
from datetime import date
import json
import re
from urllib.parse import urlsplit

from routing_rules.education.directory import DATASET, FILENAME, SITE, valid_host
from routing_rules.education.public_directories import campus, key

DIRECTORY = re.compile(r"https://www\.gx211\.cn/gxmd/gx-[a-z]{2,5}\.html")
TRAINING = {"teaching", "learning", "library"}


def published_source(source):
    page = urlsplit(source["source"])
    if (page.scheme != "https" or not valid_host(page.hostname) or page.netloc != page.hostname
            or page.fragment or not re.fullmatch("[a-f0-9]{64}", source["sha256"])):
        raise ValueError("Invalid university directory provenance")
    date.fromisoformat(source["checked"])
    return page.hostname


def check_secondary(ref):
    """A second listing only corroborates an exact Chinese host from the first dataset."""
    if (not DIRECTORY.fullmatch(ref["record"])
            or not re.fullmatch(r"[a-f0-9]{64}", ref.get("sha256", ""))
            or not valid_host(ref["domain"]) or not ref["domain"].endswith(".cn")
            or ref["domain"].startswith(("zs.", "zsw.", "zsb.", "zhaosheng."))
            or len(ref["domain"].split(".")) < 3):
        raise ValueError("Invalid secondary university listing")
    date.fromisoformat(ref["checked"])


def supplement(data, roster, leads):
    if data["schema"] != 1 or not data["sources"]:
        raise ValueError("Missing reviewed university directories")
    index = {s["code"]: s for s in roster}
    counts = Counter(key(s["name"]) for s in roster)
    owners = defaultdict(set)
    for code, row in leads["schools"].items():
        for host in row["hosts"]:
            owners[host].add(code)
    facts = defaultdict(lambda: defaultdict(list))
    secondary, pending, sources, primaries = {}, {}, set(), {}
    for src in data["sources"]:
        category, location = src["category"], published_source(src)
        identity = category, src["source"]
        if identity in sources or not src["entries"]:
            raise ValueError("Empty or duplicated university directory")
        sources.add(identity)
        if category == "secondary":
            if not DIRECTORY.fullmatch(src["source"]) or not src.get("province"):
                raise ValueError("Unexpected secondary publisher")
        elif category == "official":
            if not src.get("province") or not location.endswith(".gov.cn"):
                raise ValueError("Expected a regional education authority")
        elif category == "institution":
            if len(src["entries"]) != 1 or location.endswith(".gov.cn"):
                raise ValueError("Expected one named public institutional page")
        elif category in TRAINING:
            if not location.endswith(".edu.cn"):
                raise ValueError("Expected a university publication")
        else:
            raise ValueError("Unexpected university directory category")
        for code, record in src["entries"].items():
            name, *hosts = record
            school = index.get(code)
            if (not school or school["name"] != name or counts[key(name)] != 1
                    or ("province" in src and school["province"] != src["province"])):
                raise ValueError(f"Directory disagrees with Ministry school identity: {code}")
            if not hosts or len(set(hosts)) != len(hosts):
                raise ValueError("Expected distinct school hosts")
            for host in hosts:
                if (not valid_host(host) or len(host.split(".")) < 2
                        or host in ("edu.cn", "gov.cn", "com.cn", "net.cn", "org.cn")
                        or host.startswith(("zs.", "zsw.", "zsb.", "zhaosheng."))
                        or not host.endswith((".cn", ".net", ".org", ".com"))):
                    raise ValueError(f"Invalid public school host for {code}")
                if category == "secondary":
                    if code in pending:
                        raise ValueError("Ambiguous secondary directory match")
                    pending[code] = ref = {"kind": "secondary", "domain": host,
                                          "record": src["source"], "checked": src["checked"],
                                          "sha256": src["sha256"], "directory": leads["source"]}
                    check_secondary(ref)
                    continue
                if category in TRAINING and not host.endswith(".edu.cn"):
                    raise ValueError("Public service requires a campus domain")
                if category in {"institution", "official"}:
                    if category == "institution" and (host != location or len(hosts) != 1):
                        raise ValueError("A school page may evidence only its exact host")
                    if primaries.setdefault(host, code) != code:
                        raise ValueError("A directory reused another school's exact homepage")
                    owners[host].add(code)
                label = "official" if category == "institution" else category
                facts[code][label].append({"source": src["source"], "checked": src["checked"],
                                            "sha256": src["sha256"], "domain": host})
    # Preserve the pinned school identity when a directory reuses a code after a renaming.
    for code, ref in pending.items():
        current = leads["schools"].get(code, {})
        host = ref["domain"]
        if (key(current.get("name", "")) == key(index[code]["name"])
                and host in current.get("hosts", []) and owners[host] == {code}):
            secondary[code] = ref
    return facts, secondary, len(pending) - len(secondary)


def verify_affiliations(schools, additions):
    """A new service needs an independently identified campus or its own named publication."""
    zones = defaultdict(set)
    owners = {}
    for row in schools:
        official = row["services"]["official"]
        hosts = {f.get("domain", f.get("domain_suffix")) for f in official.get("evidence", [])}
        if "corroboration" in official:
            hosts.add(official["corroboration"]["domain"])
        for host in hosts:
            if owners.setdefault(host, row["code"]) != row["code"]:
                raise ValueError(f"Multiple schools claim one homepage: {host}")
            if host.endswith(".edu.cn"):
                zones[campus(host)].add(row["code"])
    for code, kinds in additions.items():
        for kind in TRAINING & kinds.keys():
            for fact in kinds[kind]:
                host = fact["domain"]
                if (urlsplit(fact["source"]).hostname != host
                        and zones[campus(host)] != {code}):
                    raise ValueError(f"Public service no longer matches a confirmed university domain: {code}")


def load_supplement(folder, roster, leads):
    return supplement(json.loads((folder / "reviewed-directories.json").read_bytes()), roster, leads)


def reviewed_campus_zones(folder, roster, *, previous=None):
    """Only reviewed files can establish an exclusive zone for a named school.

    A second school's historical claim remains a veto even if a daily lookup
    no longer corroborates it. Neither live data nor a campus link alone can
    authorize a suffix. The manual evidence.json rules are separate.
    """
    leads = json.loads((folder / "homepage-leads.json").read_bytes())
    crosschecks = json.loads((folder / "website-crosschecks.json").read_bytes())
    source = re.escape(f"{SITE}/datasets/{DATASET}/resolve/") + "[a-f0-9]{40}/" + re.escape(FILENAME)
    if (leads["license"] != "MIT" or not re.fullmatch("[a-f0-9]{64}", leads["sha256"])
            or not re.fullmatch(source, leads["source"]) or not leads["schools"]
            or crosschecks["schema"] != 1 or not crosschecks["schools"]):
        raise ValueError("Missing reviewed campus ownership evidence")
    names = {row["code"]: key(row["name"]) for row in roster}
    claims, named = defaultdict(set), set()
    for code, lead in leads["schools"].items():
        if not lead["hosts"] or not all(valid_host(host) for host in lead["hosts"]):
            raise ValueError("Invalid reviewed campus lead")
        for host in lead["hosts"]:
            if host.endswith(".edu.cn"):
                zone = campus(host)
                claims[zone].add(code)
                if names.get(code) == key(lead["name"]):
                    named.add((code, zone))
    for code, ref in crosschecks["schools"].items():
        if ref["domain"].endswith(".edu.cn"):
            claims[campus(ref["domain"])].add(code)
    reviewed = {(code, zone) for code, zone in named if claims[zone] == {code}}
    if previous is not None:
        # A conflict first observed after the frozen snapshot must stay
        # narrowed across later releases, including after the claim vanishes.
        # New grants require an explicit manual fact in evidence.json.
        if previous["schema"] != 1 or not previous["schools"]:
            raise ValueError("Missing prior university coverage")
        granted = {(row["code"], fact["domain_suffix"]) for row in previous["schools"]
                   if names.get(row["code"]) == key(row["name"])
                   for fact in row["services"]["official"].get("evidence", [])
                   if "domain_suffix" in fact}
        reviewed.intersection_update(granted)
    return reviewed


def campus_facts(snapshot, roster, known, *, reviewed=()):
    """Only public service links from a named campus home. Login endpoints are never retained."""
    if snapshot["schema"] != 1 or not snapshot["schools"]:
        raise ValueError("Missing campus reference data")
    index = {s["code"]: s for s in roster}
    owners = defaultdict(set)
    for code, values in known.items():
        for host in values:
            if host.endswith(".edu.cn"):
                owners[campus(host)].add(code)
    accepted = defaultdict(lambda: defaultdict(list))
    seen, pending = set(), 0
    for code, page in snapshot["schools"].items():
        origin = published_source(page)
        if (code not in index or page["name"] != index[code]["name"] or origin in seen
                or not re.fullmatch(r"www\.[a-z][a-z0-9-]*\.edu\.cn", origin)
                or set(page) != {"name", "source", "checked", "sha256", "services"}
                or urlsplit(page["source"]).query or urlsplit(page["source"]).path not in
                ("", "/", "/index.htm", "/index.html", "/main.htm", "/main.html")):
            raise ValueError("Invalid campus homepage identity")
        seen.add(origin)
        owners[campus(origin)].add(code)
    for code, page in snapshot["schools"].items():
        source = {key: page[key] for key in ("source", "checked", "sha256")}
        origin = urlsplit(page["source"]).hostname
        zone = campus(origin)
        student_services = page["services"]
        if not isinstance(student_services, dict) or set(student_services) - TRAINING - {"authentication", "vpn"}:
            raise ValueError("Unsupported school service label")
        accepted[code]["official"].append(dict(source, domain=origin))
        for category, values in student_services.items():
            if category in TRAINING:
                if not isinstance(values, list) or not values or sorted(set(values)) != values:
                    raise ValueError("Missing or repeated campus service links")
                for host in values:
                    if (not valid_host(host) or host == origin or not host.endswith("." + zone)
                            or any(s in {"sso", "cas", "idp", "login", "auth", "vpn", "webvpn"} for s in host.split("."))):
                        raise ValueError("Campus reference must be a public host within the cited zone")
                    accepted[code][category].append(dict(source, domain=host))
            elif values is not True:
                raise ValueError("A scoped service holds only a yes/no observation, never an address")
        linked = sorted(set(student_services) & {"authentication", "vpn"})
        if linked and (code, zone) in reviewed and owners[zone] == {code}:
            accepted[code]["official"].append(dict(source, domain_suffix=zone))
            for category in linked:
                accepted[code][category].append(dict(source, covered_by=zone))
        elif linked:
            pending += 1  # Keep only public exact matches until exclusive use is reviewed.
    return accepted, pending

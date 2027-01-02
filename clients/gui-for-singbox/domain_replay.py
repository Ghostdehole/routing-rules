"""Replay rule-mode TCP/443 domain lookups against decoded, locally verified SRS."""
import json
import re
from collections import Counter
from pathlib import Path
import sys

POLICIES = Path(__file__).resolve().parents[2] / "policies"
sys.path.insert(0, str(POLICIES.parent))
from routing_rules.checks.public_services import accept, load_cases

EARLY = {"reviewed-world-specific": "proxy", "reviewed-cn": "direct"}
REGIONS = tuple(f"rr.{key}.names" for key in EARLY)


def suffixes(host):
    """sing-box matches example.org at the apex and below, .example.org only below."""
    terms = {host}
    for dot, char in enumerate(host):
        if char == ".":
            terms.update((host[dot:], host[dot + 1:]))
    return terms


def matches(host, data, terms=None):
    return (host in data["d"] or not data["s"].isdisjoint(terms if terms is not None else suffixes(host))
            or any(rx.search(host) for rx in data["r"]))


AD_SHARD = r"(?:balanced-combined|global-pro|cn-app-lite)-[0-9]{3}"


def ad_shard(key):
    # In particular global-pro-plus is not the fallback global-pro.
    return re.fullmatch(AD_SHARD, key) is not None


def phishing_shard(key):
    return re.fullmatch(r"phishing-active-[0-9]{3}", key) is not None


def logical_parts(row):
    """Accept only the two generated AND forms. A rule_set array by itself is OR."""
    parts = row.get("rules")
    extra = set(row) - {"type", "mode", "rules", "action"}
    valid = ((row.get("action") == "route" and extra in ({"server"}, {"outbound"}))
             or (row.get("action") == "reject" and not extra)
             or (row.get("action") == "predefined" and extra == {"rcode"} and row["rcode"] == "NXDOMAIN"))
    if (not valid or row.get("type") != "logical" or row.get("mode") != "and"
            or not isinstance(parts, list) or len(parts) != 2 or not all(isinstance(p, dict) for p in parts)):
        raise ValueError("Expected an ordered pair of conditions in a logical AND")
    first, second = parts
    left, right = first.get("rule_set"), second.get("rule_set")
    if (set(first) != {"clash_mode", "rule_set"} or first["clash_mode"] != "rule"
            or not all(isinstance(ids, list) and ids and all(isinstance(t, str) for t in ids)
                       and len(set(ids)) == len(ids) for ids in (left, right))):
        raise ValueError("Invalid or duplicated logical rule-set references")
    if second.get("invert") is True:
        ads = r"rrfilter\." + AD_SHARD
        shard = re.fullmatch(ads + r"(\.[0-9a-f]{16})?", left[0])
        version = shard[1] if shard and shard[1] else ""
        if (not shard or set(second) != {"invert", "rule_set"}
                or not all(re.fullmatch(ads + re.escape(version), t) for t in left)
                or right != ["rrfilter.ad-guard-" + k + version for k in ("cn", "world")]
                or row.get("action") not in {"reject", "predefined"}):
            raise ValueError("Ad exclusions must stay scoped to the ad shards and both guards")
        return left, [], right
    if set(second) != {"rule_set"} or len(left) != 1 or row.get("action") not in {"route", "predefined"}:
        raise ValueError("Unexpected positive AND shape")
    brands = right if left[0] in REGIONS else left
    if ((left[0] not in REGIONS and (len(right) != 1 or right[0] not in REGIONS))
            or not all(re.fullmatch(r"rr\.Pf[A-Za-z0-9]+\.names", t) for t in brands)):
        raise ValueError("A regional intersection must match an early region AND an active platform")
    return left, right, []


def check_guard_order(config):
    """On the uncustomized preset neither regional slot may preempt protection."""
    filters = [s["tag"] for s in config["route"]["rule_set"] if s["tag"].startswith("rrfilter.")]
    phishing = [t for t in filters if t.startswith("rrfilter.phishing-active-")]
    for section in ("route", "dns"):
        rules = config[section]["rules"]
        reject = {"action": "reject"} if section == "route" else {"action": "predefined", "rcode": "NXDOMAIN"}
        taboola, = (i for i, r in enumerate(rules) if r.get("rule_set") == ["rr.PfTaboola.names"])
        ads, = (i for i, r in enumerate(rules) if r.get("rule_set") == ["rr.ads-cn-extra.names"])
        guards = [i for i, r in enumerate(rules) if r.get("type") == "logical"]
        threats = [i for i, r in enumerate(rules) if any(t.startswith("rrfilter.") for t in r.get("rule_set", []))]
        if (taboola >= ads - 1 or guards != [ads - 1]
                or threats != ([taboola - 1] if phishing else [])):
            raise ValueError(f"Unexpected protection order in {section}")
        if phishing and rules[taboola - 1] != dict(reject, clash_mode="rule", rule_set=phishing):
            raise ValueError(f"Phishing rule changed in {section}")
        guard = rules[ads - 1]
        included, required, excluded = logical_parts(guard)
        domestic = dict(reject, clash_mode="rule", rule_set=["rr.ads-cn-extra.names"])
        # The stock 1.29 generator writes the default reject method explicitly.
        if section == "route" and "method" in rules[ads]:
            domestic["method"] = "default"
        if (required or not excluded or not reject.items() <= guard.items()
                or sorted(filters) != sorted(phishing + included + excluded)
                or rules[ads] != domestic):
            raise ValueError(f"Ad or domestic protection changed in {section}")


def check_manual(config, manual, labels, plan):
    """Validate a second, generated fixture with every optional brand explicitly selected."""
    selectable = set(labels) - {row[0] for row in plan} - {"PfTaboola"}
    names = {k: tag + " 〔1〕" if k in selectable else tag for k, tag in labels.items()}
    original, chosen = ({o["tag"]: o for o in doc["outbounds"]} for doc in (config, manual))
    if (len(chosen) != len(manual["outbounds"]) or len(original) != len(chosen)
            or len(original) != len(config["outbounds"])
            or any(original[k] != chosen.get(k) for k in original.keys() - set(labels.values()))
            or manual["route"]["rule_set"] != config["route"]["rule_set"]):
        raise ValueError("Manual selection changed the outbound or binary inventory")
    for key, label in names.items():
        before, after = original[labels[key]], chosen[label]
        if (after["type"] != "selector" or after["default"] != before["default"]
                or set(after["outbounds"]) != set(before["outbounds"])
                or len(after["outbounds"]) != len(before["outbounds"])):
            raise ValueError(f"Manual selection changed the available exits at {key}")
    for section in ("route", "dns"):
        rows = manual[section]["rules"]
        old = config[section]["rules"]
        at, = (i for i, r in enumerate(old) if r.get("rule_set") == [REGIONS[0]])
        # No manual rule may be promoted past a guard, or supplant the automatic slot.
        if rows[:at] != old[:at] or len(rows) != len(old) + len(selectable) * len(REGIONS):
            raise ValueError(f"Manual {section} changed protection or regional precedence")
        expected = []
        for row in old[at:]:
            tag = row.get("rule_set", [""])[0]
            key = tag.split(".")[1] if tag.startswith("rr.") and tag.endswith(".names") else None
            if key in selectable:
                expected.append((key, tag))
        if len(expected) != len(selectable) or {k for k, _ in expected} != selectable:
            raise ValueError("Missing or duplicated selectable regional brands")
        cursor = at
        for i, region in enumerate(REGIONS):
            for key, tag in expected:
                target = {"outbound": names[key]} if section == "route" else {"server": "Remote-DNS"}
                match = {"type": "logical", "mode": "and", "rules": [
                    {"clash_mode": "rule", "rule_set": [tag]}, {"rule_set": [region]}]}
                if rows[cursor] != dict(match, action="route", **target):
                    raise ValueError(f"Invalid manual {section} intersection at {key} and {region}")
                cursor += 1
            if old[at + i].get("rule_set") != [region] or rows[cursor] != old[at + i]:
                raise ValueError(f"Manual {section} changed the regional slot at {region}")
            cursor += 1
        for before, after in zip(old[at + len(REGIONS):], rows[cursor:], strict=True):
            tags = before.get("rule_set", [])
            if tags and tags[0].startswith("rr.") and tags[0].split(".")[1] in selectable:
                key = tags[0].split(".")[1]
                target = {"outbound": names[key]} if section == "route" else {"server": "Remote-DNS"}
                if after != dict(before, action="route", **target):
                    raise ValueError(f"Manual {section} no longer points to {key}")
            elif before != after:
                raise ValueError(f"Manual {section} changed an unrelated binding")
    return names


def verify_regional_sets(decoded):
    """Compare field and scope, not just group counts or example websites."""
    from routing_rules.policy.regional import load_policy, project
    expected = project(load_policy())
    if {k for k in decoded if k.startswith("reviewed-")} != expected.keys():
        raise ValueError("Decoded regional inventory differs from the reviewed policy")
    for key, terms in expected.items():
        data = decoded[key]
        actual = {("domain", v) for v in data["d"]} | {("domain_suffix", v) for v in data["s"]}
        if data["r"] or actual != terms:
            raise ValueError(f"Regional SRS scope changed in {key}: {sorted(actual ^ terms)[:5]}")
    return {k: len(v) for k, v in expected.items()}


COPILOT = "PfGithubCopilot"
COPILOT_RETAINED = {"production-copilot-host-westus.webpubsub.azure.com",
                    "copilot-proxy.githubusercontent.com", "copilotprodattachments.blob.core.windows.net"}


def app_owners(cases, observed):
    """Bind the full desktop replay to the service matrix shipped with its SRS."""
    from routing_rules.policy import app_endpoints

    from routing_rules.policy import public_web

    exact = app_endpoints.exact_hosts()
    split = any(c["host"] in public_web.MOBILE and c.get("expect") == "direct" for c in cases)
    required = dict.fromkeys(sorted(exact), "proxy")
    if split:
        required.update(dict.fromkeys(public_web.MOBILE, "direct"))
    domestic = ("chatbox.run", "download-cdn.chatbox.run", "www.gzcbn.com")
    required.update(dict.fromkeys(domestic, "direct"))
    # The previous release already had ntfy.sh as an origin. Its presence
    # alone must not activate the new checks against the older binaries.
    published = {c["host"]: c for c in cases
                 if (c["host"], c.get("scope")) != ("ntfy.sh", "origin")}
    if not published.keys() & required.keys():
        return {}
    for host, direction in required.items():
        case = published.get(host, {})
        if case.get("expect") != direction or case.get("scope") != "endpoint":
            raise ValueError(f"Missing app witness or wrong direction for {host}, expected {direction}")

    owners = {host: row.get("selector", row["default"]) for host, row in app_endpoints.witnesses()}
    if owners.keys() != exact:
        raise ValueError("App owner witnesses differ from the reviewed exact hosts")
    app_endpoints.check_owners(observed.__getitem__, desktop=True, overrides=public_web.OWNERS if split else None)
    if split:
        owners.update(dict.fromkeys(public_web.MOBILE, "PfHkMobileWeb"))
    for host in domestic:
        actual = observed[host]
        if actual != ("PfDomesticRegion", "direct"):
            raise ValueError(f"Desktop {host} first matched {actual}, expected PfDomesticRegion + direct")
        owners[host] = "PfDomesticRegion"
    return owners


def verify_copilot(verdict, manual_verdict, decoded, cases):
    """Require the same endpoint generation in the public matrix and decoded SRS."""
    from routing_rules.policy import app_endpoints

    added = app_endpoints.exact_hosts(COPILOT)
    data = decoded[COPILOT]
    public = added.intersection(c["host"] for c in cases)
    present = {host for host in added if matches(host, data)}
    if present != public or (public and public != added):
        raise ValueError("Mismatched GitHub Copilot service matrix and rule set")
    for host in sorted(public | COPILOT_RETAINED):
        if (host not in data["d"] or not suffixes(host).isdisjoint(data["s"])
                or matches("rr-audit." + host, data)):
            raise ValueError("Expected exact GitHub Copilot binding: " + host)
    # The retained hosts need the same independent selection, but are not
    # additions to the public regression matrix or its selector hit counts.
    for host in sorted(COPILOT_RETAINED):
        if verdict(host) != (COPILOT, "proxy") or manual_verdict(host)[0] != COPILOT:
            raise ValueError("GitHub Copilot bypassed its independent selector: " + host)


def verify_storage(verdict, manual_verdict, decoded):
    """Check the shipped storage cohort on both profiles, including pre-migration releases."""
    from routing_rules.policy.github_actions import (HOSTS, LEGACY, STEM, WITNESSES,
                                                      shared_parent, validate_projection)

    if manual_verdict is None:
        return
    data = decoded["PfGithub"]
    names = data["d"]
    witnesses = WITNESSES.intersection(c["host"] for c in load_cases())
    if not witnesses and not names.intersection(HOSTS - LEGACY):
        # The older matrix has no numbered witnesses. Verify the actual SRS
        # against the reviewed twenty names before trusting either selector.
        expected = LEGACY
        if ({h for h in names if STEM in h.lower()} != LEGACY or data["r"]
                or any(STEM in h.lower() or shared_parent(h) for h in data["s"])):
            raise ValueError("Unexpected legacy GitHub storage scope")
    else:
        if witnesses != WITNESSES:
            raise ValueError("Incomplete public Actions storage tests")
        if not HOSTS <= names:
            raise ValueError("Partial GitHub Actions account inventory")
        validate_projection({("domain", h) for h in names}
                            | {("domain_suffix", h) for h in data["s"]}
                            | {("domain_regex", rx) for rx in data["r"]})
        expected = HOSTS
    for host in sorted(expected):
        if verdict(host) != ("PfGithub", "proxy") or manual_verdict(host)[0] != "PfGithub":
            raise ValueError("GitHub storage bypassed its independent selector: " + host)


def verify_ni(verdict, manual_verdict, decoded, current):
    """The first application cohort added explicit regional owners for NI updates."""
    from routing_rules.policy.protected_services import NI_UPDATES

    owner = "PfOverseasRegion"
    data = decoded[owner]
    hosts = {*NI_UPDATES, "ni.com", "www.ni.com"}
    # A compatibility run can still be using the older public matrix and SRS.
    # Do not accept partial adoption in either direction.
    if not current:
        if any(matches(h, data) for h in hosts):
            raise ValueError("NI binaries and service cohort differ")
        return
    for h in sorted(hosts):
        if (h not in data["d"] or not suffixes(h).isdisjoint(data["s"])
                or matches("rr-audit." + h, data)):
            raise ValueError("Expected exact NI binding: " + h)
        if verdict(h) != (owner, "proxy") or manual_verdict(h)[0] != owner:
            raise ValueError("NI update bypassed regional policy: " + h)
    print(f"NI web and updates: {len(hosts)} exact first hits on both profiles", flush=True)


def verify_reviewed_entries(verdict, manual_verdict, decoded, current, *, network=True, finance=True,
                            expanded=True):
    """Check the reviewed regional hosts separately from public selector counts."""
    from routing_rules.policy.protected_services import FINANCE_ENTRIES, NETWORK_HOSTS, reviewed_entries
    from routing_rules.policy.public_web import FINANCE_PAIR, OCBC

    owner = "PfOverseasRegion"
    data = decoded[owner]
    hosts = reviewed_entries()
    if hosts & FINANCE_PAIR:
        raise ValueError("Financial website duplicated in the current regional policy")
    expected = hosts if current else frozenset()
    # The current policy stays checked out during compatibility runs. Previous
    # editions already had the OCBC origin, but only in the regional binary.
    if current and not expanded:
        expected = expected | {OCBC}
    if not network:
        expected = expected - NETWORK_HOSTS
    if not finance:
        expected = expected - FINANCE_ENTRIES
    for host in sorted(hosts | FINANCE_PAIR):
        if matches("rr-audit." + host, data) or matches(host + ".example.invalid", data):
            raise ValueError("Reviewed regional entry exceeds its exact boundary: " + host)
        if host not in expected:
            if matches(host, data):
                if host in FINANCE_PAIR:
                    raise ValueError("Unexpected regional financial website: " + host)
                raise ValueError("Reviewed regional entry in legacy binaries: " + host)
            continue
        if (host not in data["d"] or not suffixes(host).isdisjoint(data["s"])
                or any(rx.search(host) for rx in data["r"])):
            raise ValueError("Expected exact reviewed regional entry: " + host)
        if verdict(host) != (owner, "proxy") or manual_verdict(host)[0] != owner:
            raise ValueError("Reviewed entry bypassed regional policy: " + host)
    if current:
        print(f"Reviewed regional entries: {len(expected)} exact first hits on both profiles", flush=True)


def verify_late_entries(verdict, manual_verdict, decoded, current):
    """The world fallback must never replace a desktop's more specific selector."""
    from routing_rules.policy.protected_services import late_entries

    world = decoded["PfDomainsWorld"]
    entries = late_entries()
    if not current:
        if any(matches(host, world) for host in entries):
            raise ValueError("World fallback entries in legacy binaries")
        return
    for host, selector in sorted(entries.items()):
        if (host not in world["d"] or not suffixes(host).isdisjoint(world["s"])
                or any(rx.search(host) for rx in world["r"])
                or matches("rr-audit." + host, world) or matches(host + ".example.invalid", world)):
            raise ValueError("Expected exact world fallback: " + host)
        if verdict(host) != (selector, "proxy") or manual_verdict(host)[0] != selector:
            raise ValueError(f"World fallback bypassed {selector}: {host}")
    print(f"World fallback: {len(entries)} exact entries behind desktop selectors", flush=True)


def verify_disabled_entries(verdict, manual_verdict, decoded):
    """Turn off one full-profile selector at a time, keeping all other matches in order."""
    from routing_rules.policy.app_endpoints import witnesses
    from routing_rules.policy.protected_services import late_entries

    pairs = {host: (row["selector"], row["default"]) for host, row in witnesses() if "selector" in row}
    pairs.update({host: (key, "PfDomainsWorld") for host, key in late_entries().items()})
    for host, (selector, parent) in sorted(pairs.items()):
        if host not in decoded.get(parent, {}).get("d", ()):
            raise ValueError(f"Missing exact fallback {parent} for {host}")
        disabled = selector
        if "PfHkMobileWeb" in decoded and host in decoded["PfHkMobileWeb"]["d"]:
            # The public entry point is narrower than the international carrier selector.
            for lookup in (verdict, manual_verdict):
                if lookup(host, disabled="PfHkMobileWeb")[0] != selector:
                    raise ValueError(f"Lost international carrier fallback for {host}")
            disabled = frozenset((selector, "PfHkMobileWeb"))
        auto = verdict(host, disabled=disabled)
        manual = manual_verdict(host, disabled=disabled)
        if auto != (parent, "proxy") or manual[0] != parent:
            raise ValueError(f"With {selector} disabled, {host} expected {parent}, got {auto} and {manual}")


OSS_REGIONS = frozenset({"cn-hongkong.oss.aliyuncs.com", "eu-central-1.oss.aliyuncs.com"})


def verify_oss_regions(verdict, manual_verdict, decoded, cases):
    """Pair both regional suffixes with the shipped service matrix, never a host-count threshold."""
    public = [case for case in cases if case["host"] in OSS_REGIONS]
    if public and (len(public) != len(OSS_REGIONS) or {c["host"] for c in public} != OSS_REGIONS
                   or any(c.get("scope") != "endpoint" or c["expect"] != "proxy" for c in public)):
        raise ValueError("Incomplete or invalid OSS endpoint witnesses")

    child, parent = "PfAliyunIntl", "PfAlibabaIntl"
    probes = OSS_REGIONS | {"rr-oss-witness." + host for host in OSS_REGIONS}
    terms = set().union(*(suffixes(h) for h in probes))
    expected = OSS_REGIONS if public else set()
    for key in (child, parent):
        data = decoded.get(key)
        if data is None and not public:
            continue
        # A full: entry, a leading dot or a shared parent is not the reviewed apex + bucket suffix.
        if (data is None or data["s"] & terms != expected or not data["d"].isdisjoint(probes)
                or any(rx.search(host) for rx in data["r"] for host in probes)):
            raise ValueError(f"OSS suffixes differ from the public endpoints in {key}")
    if not public:
        return

    # Both CI fixtures select the default proxy. Actual saved user choices are outside this replay.
    for host in sorted(probes):
        for profile, lookup in (("automatic", verdict), ("manual", manual_verdict)):
            if lookup(host) != (child, "proxy") or lookup(host, disabled=child) != (parent, "proxy"):
                raise ValueError(f"Wrong OSS selector or direction in {profile} replay for {host}")


def verify_web_slots(cases, decoded, verdict, manual_verdict):
    """Return the regional bank cohort and the later finance-selector migration separately."""
    from routing_rules.checks.public_services import check_finance_cases
    from routing_rules.policy import public_web as web

    present = web.SLOTS.keys() & decoded.keys()
    finance = check_finance_cases(cases, allow_previous=True)
    # Old snapshots must carry neither the new selectors nor the new witnesses.
    if not present and not finance and not any(r["host"] in (web.CITICS, web.IFAST_ASSET) for r in cases):
        return False, False
    if present != web.SLOTS.keys():
        raise ValueError("Missing public web SRS or mixed desktop edition")
    web.check_cases(cases, web.SERVICES)
    expanded = web.finance_expanded(web.SERVICES)
    owners = web.owners(web.SERVICES)
    if (expanded and not finance) or (finance and "www.sc.com" not in owners):
        raise ValueError("Regional bank witnesses and financial website snapshot differ")
    for row in web.SERVICES:
        key = row["id"]
        data = decoded[key]
        if (data["s"] != set(row.get("suffix", ())) or data["d"] != set(row.get("host", ()))
                or data["r"]):
            raise ValueError(f"Public web binary exceeded reviewed boundaries: {key}")
    for host, wanted in owners.items():
        if verdict(host) != wanted or manual_verdict(host)[0] != wanted[0]:
            raise ValueError(f"Lost independent public website selector: {host}")
        if expanded and host in web.FINANCE_PAIR:
            for lookup in (verdict, manual_verdict):
                if lookup(host, disabled=wanted[0])[0] in (wanted[0], "PfOverseasRegion"):
                    raise ValueError("Stale financial website fallback: " + host)
    return finance, expanded


def verify_services_matrix(verdict, manual_verdict=None, *, decoded=None):
    from routing_rules.checks.public_services import ADOBE_ENDPOINTS, HTTPDNS_ADMIN
    from routing_rules.security.guard_evidence import SERVICE_SCOPES

    workspaces = SERVICE_SCOPES["zoho-analytics-workspaces"][2]
    cases = load_cases()
    directions = Counter()
    selector_hits = Counter()
    observed = {}
    for case in cases:
        host = case["host"]
        owner, direction = verdict(host)
        observed[host] = (owner, direction)
        accept(case, "desktop", owner, direction)
        if manual_verdict is not None and host == HTTPDNS_ADMIN:
            accept(case, "desktop", *manual_verdict(host))
        # Only the aligned full profile has a paired manual fixture. Replay
        # exact witnesses from the shipped matrix, never a whole brand suffix.
        if manual_verdict is not None and (host in workspaces or host in ADOBE_ENDPOINTS):
            # accept() already requires PfAdobe on the automatic profile.
            if host in workspaces and owner != "PfZoho":
                raise ValueError(f"Desktop {host} first matched {owner}, expected PfZoho")
            selected, _ = manual_verdict(host)
            if selected != owner:
                raise ValueError(f"Manual {host} first matched {selected}, expected {owner}")
            selector_hits[owner] += 1
        directions[direction] += 1
    if manual_verdict is not None:
        owners = app_owners(cases, observed)
        verify_oss_regions(verdict, manual_verdict, decoded or {}, cases)
        if decoded is not None:
            from routing_rules.checks.network_services import check_inventory, check_local_entries
            finance, expanded = verify_web_slots(cases, decoded, verdict, manual_verdict)
            network = check_inventory(cases, allow_previous=True)
            if finance and (not owners or not network):
                raise ValueError("Public finance entries in an incomplete desktop edition")
            if network:
                check_local_entries(decoded["PfDomesticRegion"]["d"],
                                    lambda h: matches(h, decoded["PfDomesticRegion"]),
                                    verdict, manual_verdict)
            verify_copilot(verdict, manual_verdict, decoded, cases)
            verify_ni(verdict, manual_verdict, decoded, bool(owners))
            verify_reviewed_entries(verdict, manual_verdict, decoded, bool(owners), network=network,
                                    finance=finance, expanded=expanded)
            verify_late_entries(verdict, manual_verdict, decoded, bool(owners))
            if owners:
                from routing_rules.checks.public_services import check_explicit
                verify_disabled_entries(verdict, manual_verdict, decoded)
                for case in cases:
                    check_explicit(case, "desktop", observed[case["host"]][0])
        for host, expected in owners.items():
            selected, _ = manual_verdict(host)
            if selected != expected:
                raise ValueError(f"Manual {host} first matched {selected}, expected {expected}")
            # Domestic controls are checked on both planes but are not proxy selector witnesses.
            if expected != "PfDomesticRegion":
                selector_hits[expected] += 1
    print(f"Public services: {len(cases)} native SRS first hits on both planes, {dict(directions)}", flush=True)
    return {"hosts": len(cases), "directions": dict(directions), "selector_hits": dict(selector_hits)}


def compile_programs(config, decoded):
    """Keep actual row order, logical exceptions and selector defaults on both planes."""
    out = {o["tag"]: o for o in config["outbounds"]}
    dns_type = {"Local-DNS": "direct", "Remote-DNS": "proxy"}

    def route_type(tag):
        seen = set()
        while True:
            if tag in seen:
                raise ValueError(f"Selector cycle in the generated test profile at {tag}")
            seen.add(tag)
            dest = out[tag]
            if dest["type"] != "selector":
                return {"direct": "direct", "block": "reject"}.get(dest["type"], "proxy")
            tag = dest.get("default") or dest["outbounds"][0]

    final = {"route": route_type(config["route"]["final"]), "dns": dns_type[config["dns"]["final"]]}
    if final != {"route": "proxy", "dns": "proxy"}:
        raise ValueError(f"Unexpected fallback for unknown hosts in the test profile: {final}")

    def selected(tag):
        if tag.startswith("rrfilter.") or (tag.startswith("rr.") and tag.endswith(".names")):
            key = tag.split(".")[1]
            return key, decoded[key]
        return None

    def compile_row(row):
        if row.get("type") == "logical":
            return tuple([selected(t) for t in tags] for tags in logical_parts(row))
        entries = [item for t in row.get("rule_set", []) if (item := selected(t))]
        if entries:
            keys = {"clash_mode", "rule_set", "action", "outbound", "server", "method", "rcode"}
            if (set(row) - keys or row.get("clash_mode") != "rule" or len(entries) != len(row["rule_set"])
                    or row.get("method", "default") != "default"):
                raise ValueError("Unsupported conditions in a replayed domain binding")
        return entries, [], []

    programs = {}
    for section in ("route", "dns"):
        rows = []
        for row in config[section]["rules"]:
            included, required, excluded = compile_row(row)
            if not included:
                continue
            if section == "dns":
                if row["action"] == "predefined":
                    assert row["rcode"] == "NXDOMAIN"
                    direction = "reject"
                else:
                    assert row["action"] == "route"
                    direction = dns_type[row["server"]]
            elif row["action"] == "reject":
                direction = "reject"
            else:
                assert row["action"] == "route"
                direction = route_type(row["outbound"])
            rows.append((included, required, excluded, direction))
        programs[section] = rows
    return programs, final


def binding_only(config):
    """A second in-memory control; the protected profile is never modified."""
    check = config.copy()
    for section in ("route", "dns"):
        rules = [r for r in config[section]["rules"] if "rrfilter." not in json.dumps(r)]
        check[section] = dict(config[section], rules=rules)
    return check


class FirstHitMismatch(ValueError):
    """Preserve both decisions for audits without evaluating rules a second time."""

    def __init__(self, host, route, dns):
        self.route, self.dns = route, dns
        super().__init__(f"{host} first-hit mismatch: route {route}, DNS {dns}")


def first_hits(config, decoded):
    programs, final = compile_programs(config, decoded)

    def verdict(host, *, disabled=None):
        terms = suffixes(host)
        def match(key, data):
            # A disabled selector loses its ordinary slot and either side of a regional AND.
            skip = key in disabled if isinstance(disabled, frozenset) else key == disabled
            return not skip and matches(host, data, terms)
        def resolve(section):
            for included, required, excluded, direction in programs[section]:
                if required and not any(match(key, data) for key, data in required):
                    continue
                owner = next((key for key, data in included if match(key, data)), None)
                if owner and not any(match(key, data) for key, data in excluded):
                    return owner, direction
            return "Final", final[section]
        route, dns = resolve("route"), resolve("dns")
        if route != dns:
            raise FirstHitMismatch(host, route, dns)
        return route
    return verdict


def verify_compact_children(config, decoded):
    """Exercise real binary terms with the seven children direct and their parents on proxy."""
    before = json.loads(Path(__file__).with_name("precedence.json").read_bytes())["before"]
    families = ("PfBilibiliIntl", "PfAlibabaIntl", "PfBytedanceIntl", "PfTvb", "PfVerisign")
    children = [child for parent in families for child in before[parent]]
    if len(set(children)) != 7 or len(children) != 7:
        raise ValueError("Review changed compact child selectors")
    verdict = first_hits(config, decoded)
    hits = Counter()
    for parent in families:
        probes = set()
        for key in before[parent]:
            terms = decoded[key]
            if terms["r"] or not (terms["d"] or terms["s"]):
                raise ValueError("Review compact child terms at " + key)
            probes.update(terms["d"])
            for suffix in terms["s"]:
                if not suffix.startswith("."):
                    probes.add(suffix)
                probes.add("rr-child." + suffix.lstrip("."))
        for host in sorted(probes):
            # A narrower sibling such as Dola may own some ByteDance AI names.
            owners = [k for k in before[parent] if matches(host, decoded[k])]
            winner = owners[0]
            if verdict(host) != (winner, "direct"):
                raise ValueError(f"Compact selector {winner} shadowed at {host}")
            hits[winner] += 1
            if matches(host, decoded[parent]):
                fallback = (owners[1], "direct") if len(owners) > 1 else (parent, "proxy")
                if verdict(host, disabled=winner) != fallback:
                    raise ValueError(f"Compact fallback for {winner} changed at {host}")
    if set(hits) != set(children):
        raise ValueError(f"Unreachable compact selectors: {sorted(set(children) - set(hits))}")
    print("Compact first hits (route + DNS):", dict(hits), flush=True)
    return dict(hits)


def bilibili():
    table = json.loads((POLICIES / "bilibili-ads.json").read_bytes())
    blocked = {item["host"] for item in table["hosts"]}
    required = {"cm.bilibili.com", "dataflow.biliapi.com", "apm-misaka.biliapi.net"}
    assert required <= blocked
    allowed = set(table["mixed_use"]) | {
        "www.bilibili.com", "passport.bilibili.com", "pay.bilibili.com",
        "video.cm.bilibili.com", "s1.hdslb.com",
    }
    return blocked, allowed


def verify_domestic(verdict, decoded):
    ads = decoded["ads-cn-extra"]
    denied, allowed = bilibili()
    assert denied <= ads["d"] and ads["s"] and not ads["r"], "Review domestic SRS changes"
    counts = Counter()
    probes = ads["d"] | {s for s in ads["s"] if not s.startswith(".")}
    probes.update("rr-witness." + s.removeprefix(".") for s in ads["s"])
    for name in sorted(probes):
        key, direction = verdict(name)
        assert direction == "reject", (name, key, direction)
        counts["slot" if key == "ads-cn-extra" else "earlier"] += 1
    for host in sorted(allowed):
        assert verdict(host)[1] == "direct", host
    for host in sorted(denied):
        assert verdict(host + ".example.invalid") == ("Final", "proxy"), host
    print(f"Domestic protection: {len(ads['d'])} exact, {len(ads['s'])} suffix, "
          f"{sum(counts.values())} route + DNS denials ({counts['slot']} at slot), "
          f"{len(allowed)} ordinary hosts and {len(denied)} boundary checks", flush=True)
    return {"exact": len(ads["d"]), "suffix": len(ads["s"]), "blocked_probes": sum(counts.values()),
            "earlier": counts["earlier"], "own_slot": counts["slot"],
            "ordinary": len(allowed), "boundary": len(denied)}

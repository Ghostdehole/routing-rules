"""Offline, exhaustive first-hit checks for the full native desktop profile."""
from concurrent.futures import ThreadPoolExecutor
import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path
import socket

from loopback import HOST, LOCAL, REMOTE, lookup, probe, running
from domain_replay import (EARLY, ad_shard, bilibili, binding_only, check_manual, first_hits, matches,
                           phishing_shard, suffixes, verify_domestic, verify_regional_sets, verify_services_matrix, verify_storage)
from routing_rules.core.regex_compat import python_regex


# Explicit predecessors only. Do not infer that coverage of today's sample
# implies that a broader service file may be permanently removed.
COVERED = {
    "gov-provinces-cn.names": ["gov-direct.names"],
    "academic-ieee.names": ["PfIeee.names"],
    "academic-global.names": ["PfElsevier.names", "PfSpringer.names"],
    "shopping-global.names": ["PfAmazon.names", "PfEbay.names", "PfDomesticRegion.names", "PfShopify.names"],
    "payments-global.names": ["PfPaypal.names", "PfStripe.names", "PfWise.names"],
    "non-mainland.names": ["PfDomainsWorld.names"],
    "PfDomesticRegion.ranges": ["education-direct.ranges"],
}


def verify_coverage(exe, cwd, rows, files):
    paths = {key + "." + part: path for key, part, _, path in rows}
    folded = {}
    cache = {}

    def terms(name):
        if name in cache:
            return cache[name]
        binary = cwd / ("cover-" + name + ".srs")
        target = binary.with_suffix(".json")
        binary.write_bytes(files[paths.get(name, "sing-box/" + name.split(".")[0] + ".srs")])
        subprocess.run([exe, "rule-set", "decompile", "-o", target, binary],
                       check=True, timeout=15, stdout=subprocess.DEVNULL)
        result = set()
        rules = json.loads(target.read_bytes())["rules"]
        if name in COVERED and name.endswith(".names"):
            folded[name.removesuffix(".names")] = decode_domains(name, rules)
        for row in rules:
            assert set(row) <= {"domain", "domain_suffix", "domain_regex", "ip_cidr"}
            for field, values in row.items():
                result.update((field, v) for v in (values if isinstance(values, list) else [values]))
        cache[name] = result
        return result

    for hidden, owners in COVERED.items():
        earlier = set().union(*(terms(o) for o in owners))
        assert terms(hidden) and terms(hidden) <= earlier, f"Restore {hidden}: a new term has no prior match"
    ports = cwd / "dot.json"
    src = ports.with_suffix(".srs")
    src.write_bytes(files[paths["dot-doq.transport"]])
    subprocess.run([exe, "rule-set", "decompile", "-o", ports, src], check=True, timeout=15, stdout=subprocess.DEVNULL)
    assert json.loads(ports.read_bytes())["rules"] == [{"network": ["tcp", "udp"], "port": 853}]
    print(f"Proved complete earlier coverage of {len(COVERED)} folded sets and TCP/UDP 853", flush=True)
    return folded


def proxy_samples(order, labels, rules, blocked=lambda d: False, exceptions=(), phishing=lambda d: False):
    seen_names, seen_suffixes = set(), set()
    patterns = set()
    under = {}
    for domain in exceptions:
        if domain.startswith("."):
            domain = "rr-exception" + domain
        parts = domain.split(".")
        for i in range(1, len(parts)):
            under.setdefault(".".join(parts[i:]), set()).add(domain)
    selected = {}
    protected = threat_protected = False
    for key in order:
        if key == "PfTaboola":
            threat_protected = True
        if key == "PfAdsSafe":
            protected = True
        raw = rules[key]
        direct = set(raw["d"])
        suffix = set(raw["s"])
        def candidates(children=False):
            # A protected subdomain can still reach its selector even if the
            # root is blocked (e.g. an account portal on a telemetry domain).
            extra = {name for root in suffix for name in under.get(root.removeprefix("."), ())}
            choices = (("rr-witness." + s.removeprefix(".") for s in suffix) if children
                       else direct | {s for s in suffix if not s.startswith(".")} | extra)
            for domain in choices:
                if "." not in domain and domain in suffix:
                    domain = "routing-rules-fixture." + domain
                if domain in seen_names or "." not in domain or not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", domain):
                    continue
                if threat_protected and phishing(domain):
                    continue
                if any(rx.search(domain) for rx in patterns):
                    continue
                if seen_suffixes.isdisjoint(suffixes(domain)) and not (protected and blocked(domain)):
                    yield domain
        if key in labels:
            selected[key] = min(candidates(), key=lambda d:(len(d),d), default=None)
            if not selected[key]:
                # An earlier exact rule does not hide descendants of a suffix.
                selected[key] = min(candidates(True), key=lambda d:(len(d),d), default=None)
        seen_names.update(direct)
        seen_suffixes.update(suffix)
        patterns.update(raw.get("r", ()))
    return selected


def service_owners(config, labels, decoded, blocked, cases):
    """One reachable sample per selector leaves room for partial shadowing."""
    def first(rows, host):
        candidates = suffixes(host)
        for key, row in rows:
            if matches(host, decoded[key], candidates):
                return key, row
        return None, {}

    def named(section):
        result = []
        for row in config[section]["rules"]:
            tags = row.get("rule_set", [])
            if tags and tags[0].startswith("rr.") and tags[0].endswith(".names"):
                assert len(tags) == 1, tags
                result.append((tags[0].split(".")[1], row))
        return result

    routes, dns = named("route"), named("dns")
    checked = {}
    for case in cases:
        if "owner" not in case:
            continue
        key = case.get("desktop_owner", case["owner"])
        direct = case["direction"] == "direct"
        outbound = "direct" if direct and key not in labels else labels[key]
        server = "Local-DNS" if direct else "Remote-DNS"
        for host in case["hosts"]:
            assert host not in checked and not blocked(host), host
            route_key, route = first(routes, host)
            dns_key, rule = first(dns, host)
            assert (route_key, dns_key) == (key, key), (host, route_key, dns_key, key)
            assert (route.get("action"), route.get("outbound")) == ("route", outbound), host
            assert (rule.get("action"), rule.get("server")) == ("route", server), host
            checked[host] = (key if key in labels else None, LOCAL if direct else REMOTE)
    return checked


def mock_direct(config, ports):
    """Send every direct match to the second loopback responder, never the destination."""
    for item in config["outbounds"]:
        if item["type"] == "direct":
            tag = item["tag"]
            item.clear()
            item.update(type="socks", tag=tag, server=HOST, server_port=ports["b"])


def exercise_regions(ports, samples, automatic=None):
    """Verify both DNS and the TCP exit of each automatic or explicitly selected path."""
    for key, host in sorted(samples):
        target, resolver = key, REMOTE
        if automatic is not None:
            owner, action = automatic(host)
            if owner in EARLY and EARLY[owner] == action:
                target, resolver = ("b", LOCAL) if action == "direct" else ("a", REMOTE)
            elif (owner, action) != (key, "proxy"):
                raise ValueError(f"Unexpected regional first hit for {key} at {host}: {owner}/{action}")
        lookup(ports, host, resolver)
        probe(ports, host, target, port=443)


def decode_domains(key, rows):
    terms = {"domain": set(), "domain_suffix": set(), "domain_regex": set()}
    for row in rows:
        if set(row) - terms.keys():
            raise ValueError(f"Unsupported domain rule in {key}")
        for field, value in row.items():
            terms[field].update([value] if isinstance(value, str) else value)
    # The core only folds case on an explicit (?i) and uses ASCII word classes.
    return {"d": terms["domain"], "s": terms["domain_suffix"],
            "r": {python_regex(v) for v in terms["domain_regex"]}}


def verify_services(exe, folder, config, labels, env, url, plan, check_only=False, *, compact, report=None, manual=None):
    # Decode the pinned binaries with the tested CLI. No DNS or HTTP traffic to
    # domain owners. All candidate requests below terminate inside this job.
    cwd = folder / "witnesses"
    cwd.mkdir()
    folded = verify_coverage(exe, cwd, plan, env.files)
    aligned = any(row[0].startswith("reviewed-") for row in plan)
    if aligned != (manual is not None):
        raise ValueError("Regional editions need an independently generated manual profile")
    if aligned:
        manual_labels = check_manual(config, manual, labels, plan)
    config = copy.deepcopy(config)
    assets = []
    for item in config["route"]["rule_set"]:
        if not item["tag"].startswith(("rr.", "rrfilter.")):
            continue
        data = env.files[item.pop("url").removeprefix(url)]
        target = cwd / (hashlib.sha256(data).hexdigest() + ".srs")
        if not target.exists():
            target.write_bytes(data)
        item.pop("update_interval")
        item.pop("http_client", None)
        item.update(type="local", path=str(target))
        if item["tag"].endswith(".names"):
            assets.append((item["tag"].split(".")[1], target))
        if item["tag"].startswith("rrfilter."):
            assets.append((item["tag"].split(".")[1], target))

    def unpack(pair):
        key, binary = pair
        target = cwd / (key + ".json")
        subprocess.run([exe, "rule-set", "decompile", "-o", target, binary],
                       check=True, timeout=15, stdout=subprocess.DEVNULL)
        return key, decode_domains(key, json.loads(target.read_bytes())["rules"])

    with ThreadPoolExecutor(max_workers=3) as pool:
        decoded = dict(pool.map(unpack, assets))
    if len(assets) != len(decoded):
        raise ValueError("A decoded name set would silently replace another set")
    from domain_replay import verify_compact_children
    verify_compact_children(compact, {**folded, **decoded})
    verdict = first_hits(config, decoded)
    manual_verdict = None
    regional_samples = set()
    if aligned:
        from regional_audit import audit
        from all_names import compare_defaults

        counts = verify_regional_sets(decoded)
        manual = copy.deepcopy(manual)
        # check_manual has already proved equality of every registered binary.
        manual["route"]["rule_set"] = config["route"]["rule_set"]
        manual_verdict = first_hits(manual, decoded)
        regional, regional_samples = audit(config, decoded, labels, plan, COVERED, verdict, manual_verdict,
                                           manual_config=manual)
        # Manual choices can intentionally change exits. Check automatic defaults
        # independently of the manual and per-platform witnesses below.
        population = compare_defaults(config, decoded, plan, COVERED)
        if report is not None:
            report["all_names"] = population
            report["reviewed_sets"] = counts
            report["regional"] = regional
    domestic = verify_domestic(verdict, decoded)
    services = verify_services_matrix(verdict, manual_verdict, decoded=decoded)
    verify_storage(verdict, manual_verdict, decoded)
    if report is not None:
        report.update(domestic=domestic, services=services)
    order = [row["rule_set"][0].split(".")[1] for row in config["route"]["rules"]
             if (row.get("rule_set") or [""])[0].startswith("rr.") and row["rule_set"][0].endswith(".names")]
    # This supplies *candidates* only. A reviewed rule may claim every ordinary
    # sample of a brand, so prove the actual winner on both generated profiles.
    original_order = [k for k in order if k not in EARLY]
    baseline = proxy_samples(original_order, labels, decoded)
    assert baseline.keys() == labels.keys()
    hidden = [k for k, domain in baseline.items() if not domain]
    assert not hidden, f"No unique first-match example for {hidden}"
    assert len(set(baseline.values())) == len(baseline)

    def joined(include):
        groups = [raw for key, raw in decoded.items() if include(key)]
        return {f: set().union(*(d[f] for d in groups)) for f in ("d", "s", "r")}

    phishing = joined(phishing_shard)
    assert not phishing["s"] and not phishing["r"], "Phishing must use exact hosts"
    ads = joined(ad_shard)
    guards = joined(lambda key: key in {"ad-guard-cn", "ad-guard-world"})
    assert guards["s"] or guards["d"]
    assert ads["s"] or ads["d"]

    def blocked(domain):
        return matches(domain, phishing) or (matches(domain, ads) and not matches(domain, guards))

    source = Path(__file__).resolve().parents[2] / "policies/route-dns-cases.json"
    routes = json.loads(source.read_bytes())
    if "PfFinanceWeb" in decoded:
        from routing_rules.checks.route_dns_consistency import validate_web_cases
        from routing_rules.policy.public_web import SERVICES
        validate_web_cases(routes, SERVICES)
    owners = service_owners(config, labels, decoded, blocked, routes["route_only"])
    assert {"account.apple.com", "appleid.cdn-apple.com", "setup.icloud.com"} <= owners.keys()
    print(f"Protected first-match owners: {len(owners)} route and DNS witnesses", flush=True)

    samples = proxy_samples(order, labels, decoded, blocked, guards["d"] | guards["s"],
                            lambda name: matches(name, phishing))
    missing = {key for key, sample in samples.items() if not sample}
    manual_samples = {}
    if aligned and missing:
        choices = proxy_samples(original_order, missing, decoded, blocked, guards["d"] | guards["s"],
                                lambda name: matches(name, phishing))
        manual_samples = {key: host for key, host in choices.items() if host}
    suppressed = missing - manual_samples.keys()
    if suppressed:
        unguarded = first_hits(binding_only(config), decoded)
    for key in suppressed:
        hit = verdict(baseline[key])
        if (not blocked(baseline[key]) or hit[1] != "reject"
                or not (phishing_shard(hit[0]) or ad_shard(hit[0]))):
            raise ValueError(f"Unexplained selector shadowing at {key}: {hit}")
        if unguarded(baseline[key]) != (key, "proxy"):
            raise ValueError(f"Protection is masking an unreachable selector: {key}")
    initial_dns = {r["rule_set"][0]: r for r in config["dns"]["rules"]
                   if r.get("rule_set") and r["rule_set"][0].startswith("rr.")}
    for key, host in samples.items():
        if key in suppressed:
            continue
        rule = initial_dns[f"rr.{key}.names"]
        direction = "reject" if rule["action"] == "predefined" else "direct" if rule["server"] == "Local-DNS" else "proxy"
        if key in manual_samples:
            host = manual_samples[key]
            owner, action = verdict(host)
            if owner not in EARLY or EARLY[owner] != action:
                raise ValueError(f"{key} has no justified automatic regional hit at {host}: {owner}/{action}")
            hit = manual_verdict(host)
        else:
            hit = verdict(host)
        if hit != (key, direction):
            raise ValueError(f"{key} lost its first {direction} binding at {host}: {hit}")
    if report is not None:
        report["manual_witnesses"] = sorted(manual_samples)
    print("Explicit selector first hits behind automatic regions:", sorted(manual_samples), flush=True)
    for key in ("PfGoogle", "PfYoutube", "PfSteamStore", "PfGithub", "PfNetflix", "PfMrbeast",
                "PfThreads", "PfHuggingface", "PfXai", "PfGooglefcm"):
        assert key in baseline and key not in suppressed, f"No unblocked first-match witness for {key}"
    for name in ("www.bilibili.com", "iproyal.com", "cms.iproyal.com", "servicewechat.com", "long.weixin.qq.com",
                 "www.bistu.edu.cn", "www.chaoxing.com", "dns.alidns.com", "dns.google"):
        assert not blocked(name), name
    print("Protection takes precedence for all available samples of", sorted(suppressed), flush=True)
    # This exception stays rejected. An unrelated list change must not silently
    # exempt additional services from the conservative advertising policy.
    assert decoded["PfTaboola"]["s"] == {"taboola.com"} and not decoded["PfTaboola"]["d"]
    assert "taboola.com" in decoded["PfAdsSafe"]["s"]
    if check_only:
        print(f"Offline only: {len(samples)} independent bindings, {len(samples)-len(suppressed)} unblocked witnesses", flush=True)
        return sorted(suppressed)
    exercise_protection(exe, cwd, config, env, bool(phishing["d"]))

    # Keep every production route/selector. Give each selector a distinct
    # synthetic, authenticated loopback sink and compare its observed ID.
    def wire_sinks(profile, selectors):
        target_by_name = {v: k for k, v in selectors.items()}
        sinks = []
        for item in profile["outbounds"]:
            if item["type"] == "direct":
                item["type"] = "block"  # even an unexpected direct match must stay offline
            key = target_by_name.get(item["tag"])
            if key:
                tag = "witness-" + key
                sinks.append({"tag": tag, "type": "socks", "server": HOST, "server_port": env.ports["witness"],
                              "username": key, "password": "fixture-only"})
                item["outbounds"] = [tag]
                item["default"] = tag
        profile["outbounds"].extend(sinks)

    regional_samples.update(manual_samples.items())
    if regional_samples:
        mock_direct(config, env.ports)
    wire_sinks(config, labels)
    with running(exe, cwd, config, env.ports):
        exercise_regions(env.ports, regional_samples, automatic=verdict)
        for host, (key, resolver) in owners.items():
            lookup(env.ports, host, resolver)
            if key is not None:
                probe(env.ports, host, key, port=443)
        for key, domain in samples.items():
            if key in manual_samples:
                continue
            if not domain:
                lookup(env.ports, baseline[key], "reject")
                reject(env.ports, baseline[key])
                continue
            probe(env.ports, domain, key)
            rule = initial_dns[f"rr.{key}.names"]
            wanted = "reject" if rule["action"] == "predefined" else LOCAL if rule["server"] == "Local-DNS" else REMOTE
            lookup(env.ports, domain, wanted)
    if regional_samples:
        wire_sinks(manual, manual_labels)
        selected = cwd / "manual"
        selected.mkdir()
        with running(exe, selected, manual, env.ports):
            exercise_regions(env.ports, regional_samples)
    print(f"Full replay: {len(samples)-len(suppressed)} service exits and {len(suppressed)} verified protection overrides", flush=True)
    if suppressed:
        # Verify the affected selectors independently in a second offline
        # fixture, without weakening or skipping the previous production test.
        clean = cwd / "binding-only"
        clean.mkdir()
        with running(exe, clean, binding_only(config), env.ports):
            for key in sorted(suppressed):
                probe(env.ports, baseline[key], key)
                lookup(env.ports, baseline[key], REMOTE)
    print(f"Independent routing and DNS verified for all {len(samples)} selectors", flush=True)
    return sorted(suppressed)


def reject(ports, name):
    with socket.create_connection((HOST, ports["mixed"]), timeout=5) as sock:
        try:
            sock.sendall(f"GET http://{name}/ HTTP/1.0\r\nHost: {name}\r\n\r\n".encode())
            data = sock.recv(1024)
        except ConnectionResetError:
            return
    assert not data or data.startswith((b"HTTP/1.1 50", b"HTTP/1.0 50", b"HTTP/1.1 40")), data[:64]


def exercise_protection(exe, cwd, config, env, phishing):
    # Synthetic collisions only. Both direct and proxy lead to loopback
    # witnesses, so even the public resolver IP tests cannot reach a network.
    folder = cwd / "protection"
    folder.mkdir()
    check = copy.deepcopy(config)
    ports = env.ports
    mock_direct(check, ports)
    for name, domains in {
        "test-ads": ["ad.invalid", "except.invalid", "servicewechat.com", "www.chaoxing.com", "dns.google"],
        "test-except": ["except.invalid", "phishing.invalid", "collision.taboola.com"],
        "test-phishing": ["phishing.invalid", "collision.taboola.com"]
    }.items():
        check["route"]["rule_set"].append({"tag": name, "type": "inline", "rules": [{"domain": domains}]})
    for section in ("route", "dns"):
        rules = check[section]["rules"]
        guard = next(r for r in rules if r.get("type") == "logical" and "rrfilter." in json.dumps(r))
        guard["rules"][0]["rule_set"].append("test-ads")
        guard["rules"][1]["rule_set"].append("test-except")
        if phishing:
            row = next(r for r in rules if r.get("rule_set", [""])[0].startswith("rrfilter.phishing-active-"))
            row["rule_set"].append("test-phishing")
            # Make the platform permissive in this fixture. Its usual block
            # default would otherwise conceal an incorrectly ordered threat rule.
            slot = next(r for r in rules if r.get("rule_set") == ["rr.PfTaboola.names"])
            assert rules.index(row) < rules.index(slot) < rules.index(guard)
            slot.pop("rcode", None)
            slot.update(action="route", **({"server": "Local-DNS"} if section == "dns" else {"outbound": "direct"}))
    with running(exe, folder, check, ports) as api:
        denied, allowed = bilibili()
        for host in sorted(denied):
            lookup(ports, host, "reject")
            reject(ports, host)
            lookup(ports, host + ".example.invalid", REMOTE)
            probe(ports, host + ".example.invalid", "a")
        for host in sorted(allowed):
            lookup(ports, host, LOCAL)
            probe(ports, host, "b")
        for host, route, resolver in [
            ("dns.alidns.com", "b", LOCAL), ("doh.pub", "b", LOCAL),
            ("dns.google", "a", REMOTE), ("cloudflare-dns.com", "a", REMOTE),
            ("servicewechat.com", "b", LOCAL), ("www.chaoxing.com", "b", LOCAL),
            ("except.invalid", "a", REMOTE), ("cms.iproyal.com", "a", REMOTE)
        ]:
            lookup(ports, host, resolver)
            probe(ports, host, route)
        for host, route in (("223.5.5.5", "b"), ("119.29.29.29", "b"), ("1.1.1.1", "a"),
                            ("8.8.8.8", "a"), ("dns.alidns.com", "b"), ("dns.google", "a"),
                              ("servicewechat.com", "b"), ("www.chaoxing.com", "a"),
                              ("www.bistu.edu.cn", "a"), ("doevt.top", "a"),
                            ("unknown-resolver.invalid", "a")):
            probe(ports, host, route, 853)
        if phishing:
            lookup(ports, "ordinary.taboola.com", LOCAL)
            probe(ports, "ordinary.taboola.com", "b")
        for host in ["ad.invalid"] + (["phishing.invalid", "collision.taboola.com"] if phishing else []):
            lookup(ports, host, "reject")
            reject(ports, host)
        for mode, route, answer in (("global", "a", REMOTE), ("direct", "b", LOCAL)):
            api("configs", "PATCH", {"mode": mode})
            lookup(ports, "ad.invalid", answer)
            probe(ports, "ad.invalid", route)
    print("Encrypted DNS priorities, guard isolation, education, WeChat and mode switches passed", flush=True)

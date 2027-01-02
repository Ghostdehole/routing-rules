"""Offline first hits shared by the release profile and the full desktop template.

These are witnesses, never allowlist inputs. A publisher URL identifies the
service, not the availability of a particular account or a preferred region.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from routing_rules.policy import app_endpoints, public_web
from routing_rules.policy.protected_services import LIGHT_INK


ROOT = Path(__file__).resolve().parents[2]
HOST = re.compile(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z0-9-]{2,63}")
SOURCE = re.compile(r"https://github\.com/v2fly/domain-list-community/blob/[0-9a-f]{40}/data/[^/?#\s]+#L[1-9][0-9]*")
DNS = {"direct": "adg", "proxy": "remote", "reject": "reject"}
MESH = {"tailscale.com", "controlplane.tailscale.com", "login.tailscale.com"}
OVERLAYS = {**{host: "mesh-tailscale" for host in MESH},
            "metrics.icloud.com": "apple-metrics", "stun.l.google.com": "foreign-stun"}
# A compatibility replay loads the previously published witnesses. Require
# the added one on every new build, without inventing it in an older matrix.
MOONLIGHT_STUN = "stun.moonlight-stream.org"
REVIEWED_OVERLAYS = {**OVERLAYS, MOONLIGHT_STUN: "foreign-stun"}
ADOBE_ENDPOINTS = {"assets.adobe.com", "secure.na2.adobesign.com",
                   "dc-genai-access-provisioning-api.adobe.io", "app.marketo.com"}
CHATBOX = ("chatbox.run", "download-cdn.chatbox.run")
SERVICE_PROFILES = {"balanced", "balanced-cn", "balanced-strict", "heavy-strict"}
# Same-direction fallbacks also lose platform selection. These already have
# authoritative domains in the feeds and need witnesses, not duplicate rules.
DOCUMENTED_OWNERS = {
    "accounts.feishu.cn": ("feishu-cn", "brand-feishu-cn"),
    "accounts.larksuite.com": ("PfLarkGlobal", "brand-lark"),
    "translucenttb.github.io": ("PfGithub", "dev-github"),
}
# These hosts move from a core selector to a selected service pack.
COPILOT = app_endpoints.exact_hosts("PfGithubCopilot")
APP_PACKS = {
    "cp4.cloudflare.com": ("apple-intelligence", "PfAppleIntelligence"),
    "open.tapapis.com": ("games-taptap-global", "PfOverseasRegion"),
    "signalcaptchas.org": ("im-signal", "PfDomainsWorld"),
    **dict.fromkeys(COPILOT, ("ai-copilot", "PfGithubCopilot")),
}
# A change to this table requires independent review. An optional denial is
# permitted only at the named layer. Never tolerate a different block reason.
STRICT = {"sunlogin.oray.com": "dynamic-hosts", "doh.dns.apple.com": "bypass-strict",
          "diagassets.apple.com": "native-apple", "metrics.icloud.com": "native-apple"}
# Older published matrices predate these witnesses. If present, they must name
# the precise opt-in filter. Their absence in a new source matrix fails CI tests.
NATIVE_ENDPOINTS = {
    "fr-api.xmpush.global.xiaomi.com": "native-xiaomi",
    "ru-api.xmpush.global.xiaomi.com": "native-xiaomi",
    "idmb-api.xmpush.global.xiaomi.com": "native-xiaomi",
    "honorsearch-drcn.hiboard.hihonorcloud.com": "native-huawei",
    "open.snssdk.com": "native-tiktok-extended",
}
HTTPDNS_ADMIN = "httpdns-api.aliyuncs.com"
# Keep the original required set for shipped desktop matrices. New builds must
# carry this management API witness and still honor the opt-in bypass filter.
REVIEWED_FILTERS = {**STRICT, **NATIVE_ENDPOINTS, HTTPDNS_ADMIN: "bypass-strict",
                    "app.box.com": "short-links", "upload.app.box.com": "short-links",
                    "shadowlaunch.com": "bypass-strict"}
PROTECTED = {
    "direct": {"www.10086.cn", "www.10010.com", "www.189.cn", "www.10099.com.cn",
               "bj.122.gov.cn", "www.122.gov.cn", "etax.chinatax.gov.cn", "www.etax.chinatax.gov.cn",
               "www.bilibili.com", "api.bilibili.com", "passport.bilibili.com", "www.asus.com.cn",
               "www.intel.cn", "download.visualstudio.microsoft.com", "www.hsbc.com.cn",
               "time.izatcloud.net", "servicewechat.com", "pay.weixin.qq.com"},
    "proxy": {"account.apple.com", "idmsa.apple.com", "accounts.google.com", "account.microsoft.com",
              "github.com", "connectivitycheck.gstatic.com", "www.youtube.com", "chatgpt.com"},
}


def fixed_document(host):
    """Bind the service witness to the same reviewed vendor document as its guard."""
    from routing_rules.security.guard_evidence import SERVICE_SCOPES
    return next((url for _, url, hosts in SERVICE_SCOPES.values() if host in hosts), None)


def validate(case):
    required = {"host", "expect", "evidence", "scope"}
    if not required <= case.keys() <= required | {"overlay", "strict_filter"}:
        raise ValueError("Unexpected public-service fields")
    host, link, scope = case["host"], case["evidence"], case["scope"]
    if not HOST.fullmatch(host) or case["expect"] not in ("proxy", "direct", "observe"):
        raise ValueError(f"Invalid public service {host}")
    url = urlsplit(link)
    document = fixed_document(host)
    if (url.scheme != "https" or not url.hostname or url.netloc != url.hostname
            or (document is not None and (scope != "endpoint" or link != document))
            or ("?" in link and not document)
            or any(c.isspace() for c in link)):
        raise ValueError(f"Invalid evidence at {host}")
    if scope in ("endpoint", "origin"):
        if url.fragment or (scope == "origin" and link != "https://" + host + "/"):
            raise ValueError(f"Origin mismatch at {host}")
    elif (not SOURCE.fullmatch(link) or not HOST.fullmatch(scope)
          or scope in {"gov.cn", "edu.cn", "com.cn", "com.hk", "co.uk", "github.io", "firebaseapp.com"}
          or (scope != host and not host.endswith("." + scope))):
        raise ValueError(f"Evidence suffix mismatch at {host}")
    if (case.get("overlay") != REVIEWED_OVERLAYS.get(host)
            or case.get("strict_filter") != REVIEWED_FILTERS.get(host)):
        raise ValueError(f"Unreviewed exception at {host}")


def load_cases():
    return validate_cases(json.loads((ROOT / "policies/public-services.json").read_bytes()))


def validate_cases(spec):
    """Apply the desktop service checks before installing a staged compatibility matrix."""
    if (not isinstance(spec, dict) or type(spec.get("schema")) is not int or spec["schema"] != 1
            or spec.get("scope") != "offline-service-regression-only" or not isinstance(spec.get("cases"), list)):
        raise ValueError("Invalid public service inventory")
    cases = spec["cases"]
    for case in cases:
        validate(case)
    hosts = {c["host"]: c["expect"] for c in cases}
    if list(hosts) != sorted(hosts) or len(hosts) != len(cases) or len(hosts) < 650:
        raise ValueError("Unsorted, duplicated or truncated service list")
    for direction, protected in PROTECTED.items():
        for host in protected:
            if hosts.get(host) != direction:
                raise ValueError(f"Missing protected service {host} ({direction})")
    if not set(OVERLAYS).union(STRICT) <= hosts.keys():
        raise ValueError("Missing overlay witnesses")
    if hosts.keys() & NATIVE_ENDPOINTS.keys() and not NATIVE_ENDPOINTS.keys() <= hosts.keys():
        raise ValueError("Incomplete device filter witnesses")
    return cases


def shard(owner, group):
    return bool(re.fullmatch(re.escape(group) + r"-[0-9]{3}", owner))


def accept(case, profile, owner, direction):
    host, expected = case["host"], case["expect"]
    overlay = case.get("overlay")
    if overlay == "foreign-stun" and profile in ("strict", "balanced-strict", "heavy-strict"):
        if owner != "rtc-world-reject" or direction != "reject":
            raise ValueError(f"{profile} {host} lost strict STUN protection")
        return
    if overlay == "mesh-tailscale" and profile in SERVICE_PROFILES:
        if not shard(owner, "mesh-tailscale") or direction != "direct":
            raise ValueError(f"{profile} {host} lost the selected mesh route")
        return
    if direction == "reject":
        if profile == "heavy-strict" and case.get("strict_filter") and shard(owner, case["strict_filter"]):
            return
        if (overlay == "apple-metrics" and profile in ("preset", "desktop", "balanced", "balanced-cn", "balanced-strict")
                and any(shard(owner, layer) for layer in ("balanced-combined", "global-pro", "cn-app-lite"))):
            return
        raise ValueError(f"{profile} {host} unexpectedly blocked by {owner}. Review evidence, do not auto-allow")
    if direction not in ("proxy", "direct") or (expected != "observe" and direction != expected):
        raise ValueError(f"{profile} {host} matched {owner}={direction}, expected {expected}")
    if host == HTTPDNS_ADMIN and owner != "httpdns-cn":
        raise ValueError(f"{profile} {host} lost its HTTPDNS service assignment to {owner}")
    # Check the selector only when the shipped matrix includes these endpoints.
    if host in DOCUMENTED_OWNERS:
        core, extension = DOCUMENTED_OWNERS[host]
        if not (shard(owner, extension) if profile in SERVICE_PROFILES else owner == core):
            raise ValueError(f"{profile} {host} lost its service assignment to {owner}")
    # A fallback proxy would bypass the user's Adobe selection.
    if host in ADOBE_ENDPOINTS and owner != "PfAdobe":
        raise ValueError(f"{profile} {host} first matched {owner}, expected PfAdobe")
    if host == MOONLIGHT_STUN and (owner, direction) != ("rtc-world", "proxy"):
        raise ValueError(f"{profile} {host} lost its STUN route to {owner}")
    if host in (*CHATBOX, "www.gzcbn.com", *LIGHT_INK) and (owner, direction) != ("PfDomesticRegion", "direct"):
        raise ValueError(f"{profile} {host} first matched {owner}, expected PfDomesticRegion + direct")


def first_hit(matcher, program, profile, host):
    key, route = matcher.evaluate(program, host=host)
    owner, dns = matcher.evaluate(program, host=host, dns=True)
    if owner != key or route not in DNS or dns != DNS[route]:
        raise ValueError(f"{profile} {host} route {key}/{route} disagrees with DNS {owner}/{dns}")
    return key, route


def check_chatbox(matcher, program, profile):
    for host in CHATBOX:
        accept({"host": host, "expect": "direct"}, profile, *first_hit(matcher, program, profile, host))


def check_app_cases(cases):
    """Require the new witnesses only for current builds. Desktop can load older matrices."""
    witnesses = dict(app_endpoints.witnesses())
    if witnesses.keys() != app_endpoints.exact_hosts():
        raise ValueError("Incomplete app owner witnesses")
    published = {case["host"]: case for case in cases}
    for host in (*witnesses, *CHATBOX):
        case = published.get(host, {})
        expected = "direct" if host in CHATBOX or host in public_web.MOBILE else "proxy"
        if (case.get("scope") != "endpoint" or case.get("expect") != expected
                or (host in witnesses and case.get("evidence") != witnesses[host]["source"])):
            raise ValueError(f"Missing or inconsistent public app endpoint {host}")
    if published.get(HTTPDNS_ADMIN) != {"host": HTTPDNS_ADMIN, "expect": "direct", "scope": "endpoint",
                                       "evidence": fixed_document(HTTPDNS_ADMIN), "strict_filter": "bypass-strict"}:
        raise ValueError(f"Missing or inconsistent public app endpoint {HTTPDNS_ADMIN}")


def check_app_profile(matcher, program, profile, groups, *, selected=()):
    """Check complete programs independently of the desktop's pinned public inventory."""
    def verdict(host):
        owner, route = first_hit(matcher, program, profile, host)
        actual = owner
        pack, canonical = APP_PACKS.get(host, (None, None))
        if pack and (profile in SERVICE_PROFILES or pack in selected):
            if not shard(owner, pack) or not any(
                    part["id"] == owner and part["part"] == "names"
                    for part in groups.get(pack, {}).get("shards", ())):
                raise ValueError(f"{profile} {host} first matched {owner}, expected a registered {pack} shard")
            owner = canonical
        if (host in COPILOT and owner == "PfGithubCopilot"
                and host not in matcher.dataset(actual, "names").exact):
            raise ValueError(f"{profile} {host} missing exact entry in {actual}")
        return owner, route

    split = any(r["id"] == "PfHkMobileWeb" for r in program["order"])
    app_endpoints.check_owners(verdict, overrides=public_web.OWNERS if split else None)
    check_chatbox(matcher, program, profile)
    if "ai-copilot" in selected or "dev-github" in selected:
        # Both actions normalize to proxy. Check the actual bindings and ensure
        # the combined replay really includes GitHub after the narrower pack.
        packs = ("ai-copilot", "dev-github")
        expected = []
        for key in packs:
            if key in selected:
                names = [s["id"] for s in groups[key]["shards"] if s["part"] == "names"]
                if not names:
                    raise ValueError("Missing name shards for " + key)
                expected.extend((name, selected[key], "remote") for name in names)
        bound = [(r["id"], r["outbound"], r["dns"]) for r in program["order"]
                 if r["part"] == "names" and any(shard(r["id"], key) for key in packs)]
        if bound != expected:
            raise ValueError("Copilot/GitHub pack order, outbound or DNS changed")


def replay(matcher, program, profile, cases):
    counts = Counter()
    for case in cases:
        key, route = first_hit(matcher, program, profile, case["host"])
        accept(case, profile, key, route)
        counts[route] += 1
    return counts


def check_finance_cases(cases, *, allow_previous=False):
    """Match the complete reviewed group, including on the last published desktop edition."""
    from routing_rules.policy.protected_services import BANK_PORTALS, FINANCE_ENTRIES, QUOTE_SOURCE

    index = {c["host"]: c for c in cases}
    if allow_previous and not FINANCE_ENTRIES.intersection(index):
        return False
    for host in sorted(FINANCE_ENTRIES):
        scope, url = ("origin", "https://" + host + "/") if host in BANK_PORTALS else ("endpoint", QUOTE_SOURCE)
        if index.get(host) != {"host": host, "expect": "proxy", "scope": scope, "evidence": url}:
            raise ValueError("Missing or inconsistent public finance entry " + host)
    return True


def check_reviewed_entries(matcher, program, profile):
    """Reject accidental address fallback even when its final route is also proxy."""
    from routing_rules.mainland.policy import suffixes
    from routing_rules.policy.protected_services import reviewed_entries

    owner = "PfOverseasRegion"
    rules = matcher.dataset(owner, "names")
    if not public_web.FINANCE_PAIR.isdisjoint(rules.exact):
        raise ValueError(f"{profile} duplicate financial host in the regional rules")
    for host in sorted(reviewed_entries()):
        if host not in rules.exact or any(rules.matches(n, suffixes(n)) for n in
                                          ("rr-audit." + host, host + ".example.invalid")):
            raise ValueError(f"{profile} missing or widened exact entry for {host}")
        actual = first_hit(matcher, program, profile, host)
        if actual != (owner, "proxy"):
            raise ValueError(f"{profile} {host} first matched {actual}, expected {owner} + proxy")


# Keep the address decision for these exact names. Some share regional pages
# or still need independent service-level evidence. Never infer a parent suffix.
DEFERRED_NAMES = frozenset({
    "app.ether.fi", "www.ether.fi", "doc.juancloud.com", "www.adspower.com", "www.adspower.net",
    "www.cathaypacific.com", "www.daysmatter.com", "www.dolby.com", "www.realtek.com",
})


def check_explicit(case, profile, owner):
    if case["expect"] != "observe" and case["host"] not in DEFERRED_NAMES and owner == "Final":
        raise ValueError(f"{profile} {case['host']} unexpectedly reached IP fallback")


def check_address_precedence(matcher, program, profile, cases):
    """Exercise name + conflicting destination without resolving or contacting any site."""
    from routing_rules.policy.protected_services import NI_UPDATES, late_entries, reviewed_entries

    for case in cases:
        owner, _ = matcher.evaluate(program, host=case["host"])
        check_explicit(case, profile, owner)
    mandatory = (reviewed_entries() | late_entries().keys() | set(NI_UPDATES) | {"ni.com", "www.ni.com"})
    for ip in ("223.5.5.6", "2400:3200::2"):
        # Test controls are addresses, not resolvers or service associations.
        if matcher.evaluate(program, ip=ip)[1] != "direct":
            raise ValueError(f"{profile} review mainland IP control: {ip}")
        for host in sorted(mandatory):
            expected = first_hit(matcher, program, profile, host)
            if (expected[0] == "Final" or expected[1] != "proxy"
                    or matcher.evaluate(program, host=host, ip=ip) != expected):
                raise ValueError(f"{profile} address overrode service: {host}, {ip}")


def check_late_entries(matcher, program, profile):
    from routing_rules.policy.protected_services import late_entries

    domains = matcher.dataset("PfDomainsWorld", "names")
    for host in late_entries():
        expected = ("speedtest-001" if host == "www.speedtest.net" and profile in SERVICE_PROFILES
                    else "PfDomainsWorld")
        actual = first_hit(matcher, program, profile, host)
        if host not in domains.exact or actual != (expected, "proxy"):
            raise ValueError(f"{profile} {host} expected an exact fallback and first hit {expected}, got {actual}")


def check_storage(matcher, program, profile, groups):
    from routing_rules.policy.github_actions import HOSTS

    owner = "PfGithub"
    if profile in SERVICE_PROFILES:
        parts = groups["dev-github"]["shards"]
        if len(parts) != 1 or parts[0]["id"] != "dev-github-001" or parts[0]["part"] != "names":
            raise ValueError("Review the changed GitHub extension layout")
        owner = parts[0]["id"]
    for host in sorted(HOSTS):
        actual = first_hit(matcher, program, profile, host)
        if actual != (owner, "proxy"):
            raise ValueError(f"{profile} storage {host} first matched {actual}, expected {owner} + proxy")


def check_public_web(matcher, program, profile):
    """Verify the actual first hit, even with an address in the opposite region."""
    for host, wanted in public_web.OWNERS.items():
        if first_hit(matcher, program, profile, host) != wanted:
            raise ValueError(f"{profile} {host} lost independent route or DNS owner {wanted}")
        for ip in ("223.5.5.6", "2400:3200::2", "93.184.216.34", "2606:2800:220:1:248:1893:25c8:1946"):
            if matcher.evaluate(program, host=host, ip=ip) != wanted:
                raise ValueError(f"{profile} IP overrode public website {host}")
    for row in public_web.SERVICES:
        key = row["id"]
        rules = matcher.dataset(key, "names")
        if (rules.exact != set(row.get("host", [])) or rules.suffix != set(row.get("suffix", []))
                or rules.children or rules.patterns or rules.keywords):
            raise ValueError(f"{profile} unexpected public website scope in {key}")
    # The direct site and the international carrier group remain independently selectable.
    fallback = {**program, "order": [r for r in program["order"] if r["id"] != "PfHkMobileWeb"]}
    for host in public_web.MOBILE:
        if first_hit(matcher, fallback, profile, host) != ("PfOverseasRegion", "proxy"):
            raise ValueError(f"{profile} lost the international fallback of {host}")


def audit(core, root, groups):
    from routing_rules.checks import network_services, regional_profiles
    from routing_rules.checks.route_dns_consistency import directions
    from routing_rules.extensions.testing import matcher_for, profiles
    from routing_rules.extensions.policy import render_program
    from routing_rules.policy.routing import render

    cases = load_cases()
    check_app_cases(cases)
    check_finance_cases(cases)
    public_web.require_current()
    public_web.check_cases(cases)
    network_services.check_inventory(cases)
    from routing_rules.policy import oss_regions
    seen = {case["host"] for case in cases
            if case["evidence"] == oss_regions.REGIONS and case["scope"] == "endpoint" and case["expect"] == "proxy"}
    if not set(oss_regions.ENDPOINTS) <= seen:
        raise ValueError("Missing regional public OSS evidence")
    from routing_rules.policy.github_actions import WITNESSES
    if WITNESSES != {c['host'] for c in cases if c['host'] in WITNESSES
                     and c['expect'] == 'proxy' and c['scope'] == 'endpoint'
                     and c['evidence'] == 'https://api.github.com/meta'}:
        raise ValueError('Incomplete GitHub Meta service witnesses')
    matcher = matcher_for(core, root, groups)
    preset = render_program(core, groups, {"phishing-active": "reject"}, ["balanced"],
                            slots={"ads-cn-extra": "reject"})
    preset["options"] = {**preset["options"], "extra_ads": True}
    programs = {"preset": preset, **dict(profiles(core, groups))}
    if set(programs) != {"preset", "baseline", "strict", "balanced", "balanced-cn", "balanced-strict", "heavy-strict"}:
        raise ValueError("Review the changed policy matrix")
    print(f"### 公开服务首次命中 · {len(cases)} 个域名")
    print(f"其中 {sum(c['expect'] == 'observe' for c in cases)} 项不固定地域，仍检查误拦与路由/DNS 一致性。")
    print("\n|方案|直连|代理|已审查的拒绝|\n|---|---:|---:|---:|")
    for name, program in programs.items():
        directions(render(program), program)
        counts = replay(matcher, program, name, cases)
        check_app_profile(matcher, program, name, groups)
        check_public_web(matcher, program, name)
        check_reviewed_entries(matcher, program, name)
        check_late_entries(matcher, program, name)
        check_address_precedence(matcher, program, name, cases)
        check_storage(matcher, program, name, groups)
        network_services.check_transports(matcher, program, name)
        oss_regions.check_owner(lambda host: first_hit(matcher, program, name, host))
        print(f"|{name}|{counts['direct']}|{counts['proxy']}|{counts['reject']}|")
    # A broad GitHub suffix can select the same proxy but lose the Copilot override.
    # Reverse the input order to prove that the published pack order decides the winner.
    for picks in ({"ai-copilot": "hy2"}, {"dev-github": "hy2"},
                  {"dev-github": "default", "ai-copilot": "hy2"}):
        manual = render_program(core, groups, picks)
        directions(render(manual), manual)
        check_app_profile(matcher, manual, "+".join(picks), groups, selected=picks)
        check_public_web(matcher, manual, "+".join(picks))
        check_reviewed_entries(matcher, manual, "+".join(picks))
    regional_profiles.audit(core, groups, matcher, programs)


if __name__ == "__main__":
    from routing_rules.extensions.catalog import Core

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path)
    parser.add_argument("extensions", type=Path)
    args = parser.parse_args()
    index = json.loads((args.extensions / "index.json").read_bytes())
    audit(Core(args.core), args.extensions, index["groups"])

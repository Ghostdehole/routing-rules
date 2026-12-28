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


ROOT = Path(__file__).resolve().parents[2]
HOST = re.compile(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z0-9-]{2,63}")
SOURCE = re.compile(r"https://github\.com/v2fly/domain-list-community/blob/[0-9a-f]{40}/data/[^/?#\s]+#L[1-9][0-9]*")
DNS = {"direct": "adg", "proxy": "remote", "reject": "reject"}
MESH = {"tailscale.com", "controlplane.tailscale.com", "login.tailscale.com"}
OVERLAYS = {**{host: "mesh-tailscale" for host in MESH},
            "metrics.icloud.com": "apple-metrics", "stun.l.google.com": "foreign-stun"}
ADOBE_ENDPOINTS = {"assets.adobe.com", "secure.na2.adobesign.com",
                   "dc-genai-access-provisioning-api.adobe.io", "app.marketo.com"}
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
PROTECTED = {
    "direct": {"www.10086.cn", "www.10010.com", "www.189.cn", "www.10099.com.cn",
               "bj.122.gov.cn", "www.122.gov.cn", "etax.chinatax.gov.cn", "www.etax.chinatax.gov.cn",
               "www.bilibili.com", "api.bilibili.com", "passport.bilibili.com", "www.asus.com.cn",
               "www.intel.cn", "download.visualstudio.microsoft.com", "www.hsbc.com.cn",
               "time.izatcloud.net", "servicewechat.com", "pay.weixin.qq.com"},
    "proxy": {"account.apple.com", "idmsa.apple.com", "accounts.google.com", "account.microsoft.com",
              "github.com", "connectivitycheck.gstatic.com", "www.youtube.com", "chatgpt.com"},
}


def fixed_document(host, link):
    """Permit only exact vendor document IDs, with no additional query parameters."""
    from routing_rules.security.guard_evidence import SERVICE_SCOPES
    for key in ("mi-push-global", "ibm-planning-workspace", "momo-live-guide"):
        _, url, hosts = SERVICE_SCOPES[key]
        if host in hosts and link == url:
            return True
    return False


def validate(case):
    required = {"host", "expect", "evidence", "scope"}
    if not required <= case.keys() <= required | {"overlay", "strict_filter"}:
        raise ValueError("Unexpected public-service fields")
    host, link, scope = case["host"], case["evidence"], case["scope"]
    if not HOST.fullmatch(host) or case["expect"] not in ("proxy", "direct", "observe"):
        raise ValueError(f"Invalid public service {host}")
    url = urlsplit(link)
    if (url.scheme != "https" or not url.hostname or url.netloc != url.hostname
            or ("?" in link and not (scope == "endpoint" and fixed_document(host, link)))
            or any(c.isspace() for c in link)):
        raise ValueError(f"Invalid evidence at {host}")
    if scope in ("endpoint", "origin"):
        if url.fragment or (scope == "origin" and link != "https://" + host + "/"):
            raise ValueError(f"Origin mismatch at {host}")
    elif (not SOURCE.fullmatch(link) or not HOST.fullmatch(scope)
          or scope in {"gov.cn", "edu.cn", "com.cn", "com.hk", "co.uk", "github.io", "firebaseapp.com"}
          or (scope != host and not host.endswith("." + scope))):
        raise ValueError(f"Evidence suffix mismatch at {host}")
    if (case.get("overlay") != OVERLAYS.get(host)
            or case.get("strict_filter") != STRICT.get(host, NATIVE_ENDPOINTS.get(host))):
        raise ValueError(f"Unreviewed exception at {host}")


def load_cases():
    spec = json.loads((ROOT / "policies/public-services.json").read_bytes())
    if spec["schema"] != 1 or spec["scope"] != "offline-service-regression-only":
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
    if overlay == "mesh-tailscale" and profile in ("balanced", "balanced-cn", "balanced-strict", "heavy-strict"):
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
    # Check the selector only when the shipped matrix includes these endpoints.
    # A fallback proxy would bypass the user's Adobe selection.
    if host in ADOBE_ENDPOINTS and owner != "PfAdobe":
        raise ValueError(f"{profile} {host} first matched {owner}, expected PfAdobe")


def first_hit(matcher, program, profile, host):
    key, route = matcher.evaluate(program, host=host)
    owner, dns = matcher.evaluate(program, host=host, dns=True)
    if owner != key or route not in DNS or dns != DNS[route]:
        raise ValueError(f"{profile} {host} route {key}/{route} disagrees with DNS {owner}/{dns}")
    return key, route


def replay(matcher, program, profile, cases):
    counts = Counter()
    for case in cases:
        key, route = first_hit(matcher, program, profile, case["host"])
        accept(case, profile, key, route)
        counts[route] += 1
    return counts


def audit(core, root, groups):
    from routing_rules.checks import regional_profiles
    from routing_rules.extensions.testing import matcher_for, profiles
    from routing_rules.extensions.policy import render_program

    cases = load_cases()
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
        counts = replay(matcher, program, name, cases)
        print(f"|{name}|{counts['direct']}|{counts['proxy']}|{counts['reject']}|")
    regional_profiles.audit(core, groups, matcher, programs)


if __name__ == "__main__":
    from routing_rules.extensions.catalog import Core

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("core", type=Path)
    parser.add_argument("extensions", type=Path)
    args = parser.parse_args()
    index = json.loads((args.extensions / "index.json").read_bytes())
    audit(Core(args.core), args.extensions, index["groups"])

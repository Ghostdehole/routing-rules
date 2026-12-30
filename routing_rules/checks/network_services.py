"""Exercise public file-transfer, clock, location and RTC boundaries offline."""
from routing_rules.mainland.policy import suffixes
from routing_rules.policy.protected_services import LIGHT_INK, NETWORK_ENTRIES, NETWORK_HOSTS
from routing_rules.checks.public_services import MOONLIGHT_STUN, first_hit


APPLE_TIME = ("time.apple.com", "time-ios.apple.com", "time-macos.apple.com")
CN_TIME = ("ntp.aliyun.com", "0.cn.pool.ntp.org")
GAME = ("init.gc.apple.com", "static.gc.apple.com")
# Generated operator-name probes following TS 23.003. A test string here
# asserts no deployment, subscriber entitlement or usable tunnel.
EPDG = tuple(f"epdg.epc.mnc{mnc}.mcc460.pub.3gppnetwork.org"
             for mnc in ("000", "001", "002", "004", "007", "011", "015"))
FOREIGN_EPDG = ("epdg.epc.att.net", "epdg.epc.mnc012.mcc345.pub.3gppnetwork.org")


def check_inventory(cases, *, allow_previous=False):
    """Accept a whole older desktop matrix only. Check new candidates unconditionally."""
    index = {c["host"]: c for c in cases}
    keys = NETWORK_HOSTS | LIGHT_INK | {MOONLIGHT_STUN, "shadowlaunch.com"}
    if allow_previous and keys.isdisjoint(index):
        return False
    for url, hosts in NETWORK_ENTRIES.values():
        for host in hosts:
            row = index.get(host, {})
            if row.get("evidence") != url or row.get("scope") != "endpoint" or row.get("expect") != "proxy":
                raise ValueError("Missing or incorrect network service evidence for " + host)
    expected = {
        "direct": (*LIGHT_INK, *GAME, *CN_TIME, "dav.jianguoyun.com", "gs-loc.apple.com", "cl4.apple.com",
                   "icloud-content.com.cn", "www.alipan.com", "openapi.aliyundrive.com"),
        "proxy": (*APPLE_TIME, "epdg.epc.att.net", "icloud-content.com", "account.apple.com", "gc.apple.com",
                  "www.googleapis.com", "oauth2.googleapis.com", "api.dropboxapi.com", "content.dropboxapi.com",
                  "app.box.com", "upload.app.box.com", "register.apple.com", "shadowlaunch.com", MOONLIGHT_STUN),
    }
    for action, hosts in expected.items():
        for host in hosts:
            if index.get(host, {}).get("expect") != action:
                raise ValueError(f"Missing {action} network witness {host}")
    if (index[MOONLIGHT_STUN].get("overlay") != "foreign-stun"
            or any(index[h].get("strict_filter") != "short-links" for h in ("app.box.com", "upload.app.box.com"))
            or index["shadowlaunch.com"].get("strict_filter") != "bypass-strict"):
        raise ValueError("Missing optional security policy witness")
    return True


def check_local_entries(exact, matches, verdict, manual=None):
    for host in sorted(LIGHT_INK):
        if host not in exact or verdict(host) != ("PfDomesticRegion", "direct"):
            raise ValueError("Missing exact domestic service " + host)
        if manual and manual(host)[0] != "PfDomesticRegion":
            raise ValueError("Wrong manual domestic service owner " + host)
        if any(matches(n) for n in ("rr-audit." + host, host + ".invalid")):
            raise ValueError("Unreviewed domestic service child of " + host)


def check_transports(matcher, program, profile):
    """A correct TCP/443 decision cannot prove UDP or DNS priority."""
    def lookup(host):
        return first_hit(matcher, program, profile, host)

    def check(host, direction, ports=(), *, owner=None):
        name, route = lookup(host)
        if route != direction or (owner is not None and name != owner):
            raise ValueError(f"{profile} {host} route {name}/{route}, expected {owner or '*'} {direction}")
        for port in ports:
            if matcher.evaluate(program, host=host, port=port, udp=True) != (name, direction):
                raise ValueError(f"{profile} {host} UDP/{port} lost the DNS service binding to {name}")

    local = matcher.dataset("PfDomesticRegion", "names")
    check_local_entries(local.exact, lambda h: local.matches(h, suffixes(h)), lookup)
    # Offline conflicting address probes. Public DNS IPs have higher priority
    # and must not be used as stand-ins for an ordinary foreign destination.
    for ip in ("151.101.1.69", "2606:4700::6810:84e5"):
        if matcher.evaluate(program, ip=ip)[1] != "proxy":
            raise ValueError(f"{profile} review foreign IP control {ip}")
        for host in LIGHT_INK:
            if matcher.evaluate(program, host=host, ip=ip) != ("PfDomesticRegion", "direct"):
                raise ValueError(f"{profile} address overrode domestic host {host}")
    for ip in ("1.1.1.1", "2606:4700:4700::1111"):
        expected = matcher.evaluate(program, ip=ip)
        if expected[0] != "dns-public-world" or any(
                matcher.evaluate(program, ip=ip, host=h) != expected for h in LIGHT_INK):
            raise ValueError(f"{profile} lost the encrypted DNS guard for {ip}")
    for host in APPLE_TIME:
        check(host, "proxy", (123,), owner="PfApple")
    for host in CN_TIME:
        check(host, "direct", (123,))
    check("pool.ntp.org", "proxy", (123,))
    for host in GAME:
        check(host, "direct", owner="apple-cn")
        check("rr-audit." + host, "proxy")
    check("gc.apple.com", "proxy")
    for host in EPDG:
        check(host, "direct", (500, 4500))
        check(host + ".invalid", "proxy", (500, 4500))
    for host in FOREIGN_EPDG:
        check(host, "proxy", (500, 4500))
    strict = profile in ("strict", "balanced-strict", "heavy-strict")
    check(MOONLIGHT_STUN, "reject" if strict else "proxy", (3478,),
          owner="rtc-world-reject" if strict else "rtc-world")
    check("stun.weixin.qq.com", "direct", (3478,), owner="PfWechat")
    for name in ("rtc-world", "rtc-world-reject"):
        data = matcher.dataset(name, "names")
        if MOONLIGHT_STUN not in data.exact or any(
                data.matches(h, suffixes(h)) for h in ("rr-audit." + MOONLIGHT_STUN, MOONLIGHT_STUN + ".invalid")):
            raise ValueError(f"{profile} {name} expected an exact {MOONLIGHT_STUN} witness")

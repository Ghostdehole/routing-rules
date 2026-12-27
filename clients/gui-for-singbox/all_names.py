"""Compare the actual full desktop defaults with the receipt-checked compact plan.

No resolution or traffic. A label may change because the full preset exposes
additional services. The routing and DNS directions must still agree.
"""
from collections import Counter
from functools import lru_cache
from itertools import chain, count
from domain_replay import compile_programs
from pattern_examples import witnesses


def reference(plan, keys, covered):
    """Apply the selected protection options to the independent compact plan."""
    actions = {"direct": "direct", "reject": "reject", "default": "proxy", "hy2": "proxy"}
    options = {"dns-public-cn": "direct", "dns-public-world": "proxy"}
    guards = {"ad-guard-cn", "ad-guard-world"}
    phishing = sorted(k for k in keys if k.startswith("phishing-active-"))
    ads = sorted(k for k in keys if k.startswith(("balanced-combined-", "global-pro-", "cn-app-lite-")))
    if not guards <= keys or "ads-cn-extra" not in keys or not ads:
        raise ValueError("Incomplete desktop advertising preset")
    seen, rows = set(), []
    for key, part, action, _ in plan:
        if part != "names":
            continue
        if key in seen or action not in actions:
            raise ValueError(f"Unknown or repeated compact domain rule: {key}")
        seen.add(key)
        if key not in keys:
            # verify_coverage has already checked the actual predecessor binaries.
            if key + ".names" not in covered:
                raise ValueError(f"Missing compact SRS: {key}")
            continue
        if key == "PfAdsSafe":
            rows.extend((k, "reject", ()) for k in phishing)
            rows.extend((k, "reject", guards) for k in ads)
            rows.append(("ads-cn-extra", "reject", ()))
        rows.append((key, options.get(key, actions[action]), ()))
    if not ({"PfAdsSafe"} | options.keys()) <= seen:
        raise ValueError("Missing DNS or protection anchors in compact plan")
    return rows


def index_names(decoded, bits):
    """Compile each membership once. A leading dot excludes the apex."""
    exact, suffix, children, patterns = {}, {}, {}, {}
    for key, terms in decoded.items():
        bit = bits[key]
        for host in terms["d"]:
            exact[host] = exact.get(host, 0) | bit
        for value in terms["s"]:
            target = children if value.startswith(".") else suffix
            host = value.removeprefix(".")
            target[host] = target.get(host, 0) | bit
        for regex in terms["r"]:
            patterns[regex] = patterns.get(regex, 0) | bit
    tests = [(rx.search, m) for rx, m in patterns.items()]

    def match(host):
        mask = exact.get(host, 0) | suffix.get(host, 0)
        dot = host.find(".")
        while dot >= 0:
            tail = host[dot + 1:]
            mask |= children.get(tail, 0) | suffix.get(tail, 0)
            dot = host.find(".", dot + 1)
        for search, flag in tests:
            if search(host):
                mask |= flag
        return mask
    return exact.keys() | suffix.keys() | children.keys(), match, patterns.keys()


def child_name(anchor, anchors):
    """Do not let a published exact child disguise a broader suffix collision."""
    room = 252 - len(anchor)
    if room < 1:
        return None
    prefix = "rr-audit" if room >= 9 else "x"
    for label in chain([prefix], "abcdefghijklmnopqrstuvwxyz", (str(n) for n in count())):
        if len(label) > min(room, 63):
            break
        host = label + "." + anchor
        if host not in anchors:
            return host
    return None


def compare_defaults(config, decoded, plan, covered):
    inline = {"domain", "domain_suffix", "domain_keyword", "domain_regex"}
    for side in ("route", "dns"):
        for rule in config[side]["rules"]:
            if rule.get("clash_mode", "rule") == "rule" and inline.intersection(rule):
                raise ValueError(f"Unexpected inline domain condition in desktop {side}")
    programs, _ = compile_programs(config, decoded)
    bits = {key: 1 << n for n, key in enumerate(decoded)}

    def names(entries):
        return tuple(key for key, _ in entries)

    def program(section):
        return [(names(left), names(need), names(skip), dest)
                for left, need, skip, dest in programs[section]]
    actual = program("route")
    if actual != program("dns"):
        raise ValueError("Full desktop route and DNS do not have identical domain precedence")

    def union(keys):
        mask = 0
        for key in keys:
            mask |= bits[key]
        return mask
    native = [(union(left), union(need), union(skip), action)
              for left, need, skip, action in actual]
    compact = [(bits[key], union(guards), action)
               for key, action, guards in reference(plan, bits.keys(), covered)]
    anchors, match, patterns = index_names(decoded, bits)
    if not anchors:
        raise ValueError("Cannot verify an empty desktop domain library")

    @lru_cache(maxsize=32768)
    def decide(mask):
        # Equal membership masks have identical results, regardless of host length.
        full = next((act for left, need, skip, act in native if left & mask
                     and (not need or need & mask) and not skip & mask), "proxy")
        expected = next((act for bit, skip, act in compact if bit & mask and not skip & mask), "proxy")
        return full, expected

    counts = Counter()

    def check(host, kind):
        if not host or len(host) > 253:
            raise ValueError("Invalid desktop domain length")
        full, expected = decide(match(host))
        if full != expected:
            raise ValueError(f"Desktop first hit differs for {host}: {full} vs compact {expected}")
        counts[kind] += 1
        counts[full] += 1

    for host in sorted({h for rx in patterns for h in witnesses(rx)}):
        check(host, "regex_probes")
    for anchor in sorted(anchors):
        check(anchor, "apex")
        child = child_name(anchor, anchors)
        if child:
            check(child, "child")
        else:
            counts["no_spare_child"] += 1
    result = {"anchors": len(anchors), "regex": len(patterns), **counts}
    print("Desktop default directions across active SRS", result, flush=True)
    return result

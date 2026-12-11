"""Shared names and format of the verified education release artifacts."""
from collections import defaultdict
import ipaddress


UNIVERSITY_REPORTS = {"universities-coverage.json", "universities-coverage.md"}


def merge_direct_rules(rules):
    """Merge disjunctive sing-box matchers without introducing conjunctions."""
    terms = defaultdict(set)
    for rule in rules:
        if len(rule) != 1:
            raise ValueError("Compound education rules cannot be folded into a union")
        [(kind, values)] = rule.items()
        if kind not in ("domain", "domain_suffix", "domain_regex", "domain_keyword", "ip_cidr"):
            raise ValueError("Unsupported direct rule: " + kind)
        if not isinstance(values, list):
            raise ValueError("Invalid values for " + kind)
        terms[kind].update(values)

    def suffix_covered(host, include_self):
        parts = host.split(".")
        start = 0 if include_self else 1
        return any(".".join(parts[i:]) in terms["domain_suffix"] for i in range(start, len(parts)))

    terms["domain_suffix"] = {h for h in terms["domain_suffix"] if not suffix_covered(h, False)}
    terms["domain"] = {h for h in terms["domain"] if not suffix_covered(h, True)}
    networks = [ipaddress.ip_network(value) for value in terms["ip_cidr"]]
    terms["ip_cidr"] = {str(net) for family in (4, 6) for net in
                        ipaddress.collapse_addresses(n for n in networks if n.version == family)}
    return [{k: sorted(v)} for k, v in sorted(terms.items()) if v]

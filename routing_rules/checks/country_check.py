"""Verify every exported country against the original DB-IP and mainland inputs."""
from collections import defaultdict
import gzip
import ipaddress
import json
from pathlib import Path
import re
import subprocess
import tempfile

from routing_rules.core.geo import cidrs
from routing_rules.core.supplement import intersection, intervals


def size(ranges):
    return sum(end - start + 1 for start, end in ranges)


def verify_supplement(source, compiled, binary, exclusions):
    """Check the final union, including any IPs added by the education merge."""
    def addresses(document):
        allowed = {'domain', 'domain_suffix', 'domain_keyword', 'domain_regex', 'ip_cidr'}
        for rule in document['rules']:
            if not isinstance(rule, dict) or not rule or rule.keys() - allowed:
                raise ValueError('Unsupported rule in CN supplement')
            if 'ip_cidr' not in rule:
                continue
            if set(rule) != {'ip_cidr'}:
                raise ValueError('Conditional IP in CN supplement')
            values = rule['ip_cidr']
            if isinstance(values, str):
                values = [values]
            if not isinstance(values, list) or not values:
                raise ValueError('Invalid CN supplement IP list')
            for value in values:
                if not isinstance(value, str):
                    raise ValueError('Invalid CN supplement address')
                yield ipaddress.ip_network(value)

    expected = intervals(addresses(source))
    denied = intervals(exclusions)
    for family in (4, 6):
        if not denied[family] or next(intersection(expected[family], denied[family]), None) is not None:
            raise ValueError(f'CN-WITHOUT-BGP exclusion failed for IPv{family} supplement')
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / 'cn-supplement.json'
        subprocess.run([binary, 'rule-set', 'decompile', '-o', path, compiled], check=True, timeout=60)
        actual = intervals(addresses(json.loads(path.read_bytes())))
    if actual != expected:
        raise ValueError('Compiled CN supplement changed the address union')


def verify_countries(csv_path, exported, expected_cn, removed):
    if any(key.lower() == 'cn-without-bgp' for key in exported):
        raise ValueError("Forbidden CN-WITHOUT-BGP group in GeoIP export")
    cn = intervals(expected_cn)
    if not any(cn.values()) or "cn" not in exported or intervals(cidrs(exported["cn"])) != cn:
        raise ValueError("Canonical CN ranges changed during export")
    countries = defaultdict(lambda: {4: [], 6: []})
    # The per-country size checks below assume a disjoint, ordered source.
    # Validate that assumption across country boundaries and skipped rows too.
    last_end = {4: -1, 6: -1}
    with gzip.open(csv_path, "rt", encoding="ascii") as source:
        for line in source:
            first, last, country = line.rstrip().split(",")
            first, last = ipaddress.ip_address(first), ipaddress.ip_address(last)
            start, end = int(first), int(last)
            if (not re.fullmatch('[A-Z]{2}', country) or first.version != last.version
                    or start > end or start <= last_end[first.version]):
                raise ValueError("Invalid or overlapping DB-IP row: " + line.rstrip())
            last_end[first.version] = end
            if country in ("ZZ", "CN"):
                continue
            spans = countries[country][first.version]
            if spans and spans[-1][1] + 1 == start:
                spans[-1] = spans[-1][0], end
            else:
                spans.append((start, end))
    expected_tags = {"cn"}
    exclusions = {}
    for country, original in countries.items():
        tag = country.lower()
        actual = intervals(cidrs(exported[tag])) if tag in exported else {4: [], 6: []}
        for family in (4, 6):
            overlaps = size(intersection(original[family], cn[family]))
            if overlaps:
                exclusions.setdefault(country, {})[f"ipv{family}_addresses"] = str(overlaps)
            want = size(original[family]) - overlaps
            if want:
                expected_tags.add(tag)
            if (size(actual[family]) != want
                    or size(intersection(actual[family], original[family])) != want
                    or next(intersection(actual[family], cn[family]), None) is not None):
                raise ValueError(f"Country IPv{family} coverage mismatch: {country}")
    if expected_tags != {k for k in exported if len(k) == 2} or exclusions != removed:
        raise ValueError("Country data disagrees with source or published overlap accounting")
    return len(expected_tags)

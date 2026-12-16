"""Verify every exported country against the original DB-IP and mainland inputs."""
from collections import defaultdict
import gzip
import ipaddress

from routing_rules.core.geo import cidrs
from routing_rules.core.supplement import intersection, intervals


def size(ranges):
    return sum(end - start + 1 for start, end in ranges)


def verify_countries(csv_path, exported, expected_cn, removed):
    cn = intervals(expected_cn)
    if intervals(cidrs(exported["cn"])) != cn:
        raise ValueError("Canonical CN ranges changed during export")
    countries = defaultdict(lambda: {4: [], 6: []})
    with gzip.open(csv_path, "rt", encoding="ascii") as source:
        for line in source:
            first, last, country = line.rstrip().split(",")
            if country in ("ZZ", "CN"):
                continue
            first, last = ipaddress.ip_address(first), ipaddress.ip_address(last)
            spans = countries[country][first.version]
            start, end = int(first), int(last)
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

"""Reconcile every flat matcher with its client selector and coverage row.

The canonical stream is already checked against DAT and curated inputs by
record_identity. Keep only referenced labels, so an unreferenced country
does not have to remain in memory. This is a membership check, not a claim
about reachability or ownership of a site.
"""
from collections import defaultdict
import gzip
from itertools import groupby
import json

from routing_rules.checks.record_identity import _unique_object
from routing_rules.clients.feeds import CURATED, KINDS, curated_rows, read

EXTRAS = (*CURATED, "cn-bgp-agreement", "gov-direct")
ADS_REF = "rule-set:local:/usr/share/routing-rules/current/ads.srs"


def scenarios(path, groups):
    """Consume every scenario once. Reject equal-size substitutions and partial groups."""
    remaining = set(groups)
    kinds = (*KINDS, "ipv4", "ipv6")
    decoder = json.JSONDecoder(object_pairs_hook=_unique_object)

    def records():
        with gzip.open(path, "rt", encoding="utf-8") as stream:
            for number, line in enumerate(stream, 1):
                row = decoder.decode(line)
                if (not isinstance(row, dict) or row.keys() != {"group", "kind", "value"}
                        or not all(isinstance(v, str) and v for v in row.values())
                        or row["kind"] not in kinds):
                    raise ValueError(f"Invalid scenario record at line {number}")
                yield row["group"], (row["kind"], row["value"])

    for key, chunk in groupby(records(), lambda row: row[0]):
        if key not in remaining or groups[key]["id"] != key:
            raise ValueError("Unknown or repeated scenario: " + key)
        remaining.remove(key)
        terms = set()
        for _, term in chunk:
            if term in terms:
                raise ValueError("Duplicate scenario term in " + key)
            terms.add(term)
        yield key, terms
    if remaining:
        raise ValueError("Missing scenario: " + min(remaining))


class SelectorAudit:
    def __init__(self, canonical):
        self.references = defaultdict(set)
        self.selectors = {}
        self.terms = defaultdict(set)
        self.networks = {"cn"}
        for source in ("policy.json", "catalog.json"):
            for row in read(canonical / source):
                key = row["id"]
                if key in self.selectors:
                    raise ValueError("Repeated canonical selector: " + key)
                refs = {(source, key)}
                for expr in row["domains"]:
                    if expr.startswith("geosite:"):
                        group, _, attr = expr[8:].partition("@")
                        self.references[group].add(attr)
                        refs.add(("geosite", group, attr))
                    elif expr == ADS_REF and key == "PfAdsSafe":
                        refs.add(("ads.json", "ads"))
                for expr in row["ips"]:
                    if expr.startswith("geoip:"):
                        self.networks.add(expr[6:])
                        refs.add(("geoip.dat", expr[6:]))
                self.selectors[key] = source, refs, row["outbound"]

    def observe(self, row):
        source, group = row["source"], row["group"]
        if source == "geosite.dat":
            if group not in self.references:
                return
            for attr in self.references[group]:
                if not attr or any(a["key"].lower() == attr for a in row["attributes"]):
                    self.terms["geosite", group, attr].add((row["kind"], row["value"]))
        elif source != "geoip.dat" or group in self.networks:
            self.terms[source, group].add((row["kind"], row["value"]))

    def verify(self, clients, bulk, groups):
        sizes = read(bulk / "coverage.json")["group_sizes"]
        seen = set()
        stats = {}

        def match(section, key, expected, outbound):
            if key in seen or key not in groups or not expected:
                raise ValueError("Missing or duplicate client selector: " + key)
            seen.add(key)
            group = groups[key]
            program = "advertising" if key in {"ads", "PfAdsSafe", "ads-cn-extra"} else "routing"
            files = group["files"]
            size = len(expected)
            if (group["outbound"] != outbound or group["program"] != program
                    or files["sing-box"] != f"sing-box/{key}.json" or files["srs"] != f"sing-box/{key}.srs"
                    or group["matchers"] != size or type(sizes.get(key)) is not int or sizes[key] != size):
                raise ValueError("Selector identity, size or action differs: " + key)
            doc = read(clients / files["sing-box"])
            actual = curated_rows(doc)
            if actual != expected or sum(len(v) for r in doc["rules"] for v in r.values()) != size:
                raise ValueError("Client matcher differs from verified records: " + key)
            count, members = stats.get(section, (0, 0))
            stats[section] = count + 1, members + size

        for key, (source, refs, outbound) in self.selectors.items():
            expected = set()
            for ref in refs:
                # A pure Geo selector has no literal record of its own.
                if ref != (source, key) and not self.terms.get(ref):
                    raise ValueError(f"Missing selector input in {key}: {ref}")
                expected.update(self.terms.get(ref, ()))
            match(source, key, expected, outbound)
        for key in EXTRAS:
            match("curated", key, self.terms[key + ".json", key], "reject" if key == "ads" else "direct")
        match("curated", "cn-ip", self.terms["geoip.dat", "cn"], "direct")
        definitions = read(bulk / "scenario-sources.json")["groups"]
        for key, entries in scenarios(bulk / "scenario-records.jsonl.gz", definitions):
            row = definitions[key]
            outbound = {"proxy": "default", "optional": "inherit"}.get(row["action"], row["action"])
            if row["label"] != groups[key]["label"]:
                raise ValueError("Scenario label mismatch: " + key)
            match("scenarios", key, entries, outbound)
        if seen != groups.keys() or seen != sizes.keys():
            raise ValueError("Unaccounted client selectors or coverage records")
        return stats

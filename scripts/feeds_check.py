"""Check representative platform, education, advertising, source and format boundaries."""
import argparse
import gzip
import json
from pathlib import Path
from feeds import FORMATS, curated_rows, read
from feeds_publish import verify


def check(out):
    clients, bulk = out / "clients", out / "data"
    verify(clients, ("index.json",))
    verify(bulk)
    index = read(clients / "index.json")
    catalog = read(clients / "catalog.json")
    groups = {g["id"]: g for g in catalog["groups"]}
    if len(groups) != index["counts"]["client_groups"] or catalog["canonical_tag"] != index["canonical_tag"]:
        raise ValueError("Incomplete client catalog")
    if read(bulk / "provenance.json")["canonical_tag"] != index["canonical_tag"]:
        raise ValueError("Incorrect provenance")
    for key, member in {
        "PfLocalDirect": ("domain_suffix", "doevt.top"),
        "PfEducationBistu": ("ipv4", "211.82.96.101/32"),
        "PfEducationChaoxing": ("domain_suffix", "chaoxing.com"),
        "PfYoutube": ("domain_suffix", "youtube.com"),
        "PfTiktok": ("domain_suffix", "tiktok.com"),
        "PfSteamDownloadCn": ("domain", "alibaba.cdn.steampipe.steamcontent.com"),
        "PfSteamDownloadWorld": ("domain_suffix", "steamcontent.com")
    }.items():
        rules = curated_rows(read(clients / groups[key]["files"]["sing-box"]))
        if member not in rules:
            raise ValueError("Missing selector reference: " + key)
    for g in groups.values():
        files = g["files"]
        rules = curated_rows(read(clients / files["sing-box"]))
        if len(rules) != g["matchers"]:
            raise ValueError("Client count mismatch: " + g["id"])
        if (clients / files["srs"]).read_bytes()[:3] != b"SRS":
            raise ValueError("Missing binary rule set: " + g["id"])
        xr = read(clients / files["v2ray-routing"])["routing"]["rules"]
        prefix = {"full": "domain", "domain": "domain_suffix", "keyword": "domain_keyword", "regexp": "domain_regex"}
        decoded = set()
        for route in xr:
            if set(route) not in ({"type", "domain", "outboundTag"}, {"type", "ip", "outboundTag"}):
                raise ValueError("Xray rule would combine domain and IP")
            for val in route.get("domain", []):
                kind, value = val.split(":", 1)
                decoded.add((prefix[kind], value))
            for val in route.get("ip", []):
                decoded.add(("ipv6" if ":" in val else "ipv4", val))
        if decoded != rules:
            raise ValueError("Xray fragment mismatch: " + g["id"])
        portable = all(kind != "domain_regex" and not any(c in val for c in ",\r\n") for kind, val in rules)
        if portable != ("classical" in files) or portable != ("quantumult-x" in files):
            raise ValueError("Partial client rule set: " + g["id"])
        if portable:
            classical = (clients / files["classical"]).read_text(encoding="utf-8").splitlines()
            if set(classical) != {FORMATS[k][0] + "," + v for k, v in rules}:
                raise ValueError("Classical text semantic mismatch")
            payload = (clients / files["classical-yaml"]).read_text(encoding="utf-8").splitlines()
            if payload[0] != "payload:" or [json.loads(line.removeprefix("  - ")) for line in payload[1:]] != classical:
                raise ValueError("YAML payload differs from classical text")
            policy = {"direct": "direct", "reject": "reject"}.get(g["outbound"], "proxy")
            qx = (clients / files["quantumult-x"]).read_text(encoding="utf-8").splitlines()
            if set(qx) != {f"{FORMATS[k][1]},{v},{policy}" for k, v in rules}:
                raise ValueError("Quantumult X semantic mismatch")
        if "adguard-domains" in files:
            dns = (clients / files["adguard-domains"]).read_text(encoding="utf-8").splitlines()
            if set(dns) != {v if k == "domain" else "||" + v + "^" for k, v in rules if k in ("domain", "domain_suffix")}:
                raise ValueError("AdGuard DNS filter mismatch")
        if g["program"] == "advertising" and g["outbound"] != "reject":
            raise ValueError("Advertising program mixed with routing")
    for data, count in (("domains.jsonl.gz", "domain_records"), ("ips.jsonl.gz", "ip_records")):
        with gzip.open(bulk / data, "rt", encoding="utf-8") as src:
            actual = sum(1 for line in src if set(("source", "group", "kind", "value")) <= json.loads(line).keys())
        if actual != index["counts"][count]:
            raise ValueError("Normalized data count mismatch: " + data)
    print("Client catalogs, match methods, rollback artifacts and normalized records checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    check(parser.parse_args().output)

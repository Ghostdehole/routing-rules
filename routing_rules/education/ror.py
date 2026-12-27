"""Cross-check exact school homepage claims against the CC0 Research Organization Registry."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import date
import hashlib
from http.client import HTTPException
import io
import json
from pathlib import Path
import re
from zipfile import ZipFile

from routing_rules.education.directory import ROOT, extract_host, fetch, write_snapshot

ZENODO = "https://zenodo.org"
CONCEPT = "6347574"
RECORD = re.compile(r"https://ror\.org/0[0-9a-z]{8}")
VERSION = re.compile(r"v[0-9]+\.[0-9]+(?:\.[0-9]+)?")


def read(path):
    return json.loads(path.read_bytes())


def validate_snapshot(snapshot):
    if (snapshot.get("license") != "CC0-1.0" or not VERSION.fullmatch(snapshot.get("version", ""))
            or not re.fullmatch(re.escape(ZENODO) + r"/records/[0-9]+", snapshot.get("source", ""))
            or not re.fullmatch("[0-9a-f]{64}", snapshot.get("archive_sha256", ""))):
        raise ValueError("Invalid ROR dataset provenance")
    date.fromisoformat(snapshot["release_date"])


def qualified_leads(roster, directory):
    names = Counter(school["name"] for school in roster)
    hosts = Counter(host for entry in directory["schools"].values() for host in set(entry["hosts"]))
    result = {}
    for school in roster:
        name, code = school["name"], school["code"]
        lead = directory["schools"].get(code)
        if not lead or names[name] != 1 or lead["name"] != name:
            continue
        allowed = {h for h in lead["hosts"] if hosts[h] == 1 and h.endswith(".edu.cn")}
        if allowed:
            result[name] = code, allowed
    return result


def corroborate(rows, leads):
    candidates = defaultdict(set)
    owners = defaultdict(set)
    for row in rows:
        if row["status"] != "active":
            continue
        websites = {host for value in row["links.type.website"].split("; ")
                    if (host := extract_host(value)) and host.endswith(".edu.cn")}
        for host in websites:
            owners[host].add(row["id"])
        if ("education" not in row["types"].split("; ") or
                row["locations.geonames_details.country_code"] != "CN" or not websites):
            continue
        for label in row["names.types.label"].split("; "):
            lang, _, name = label.partition(": ")
            if not re.fullmatch(r"zh(?:-[A-Za-z]+)*", lang) or name not in leads:
                continue
            if not RECORD.fullmatch(row["id"]):
                raise ValueError("Invalid ROR record identifier")
            candidates[name].add((row["id"], tuple(sorted(websites))))

    schools = {}
    for name, candidates_for_name in candidates.items():
        if len(candidates_for_name) != 1:
            continue
        [(source, websites)] = candidates_for_name
        code, allowed = leads[name]
        hits = [h for h in websites if h in allowed and len(owners[h]) == 1]
        if len(hits) == 1:
            schools[code] = {"name": name, "host": hits[0], "source": source}
    return schools


def archive_description(meta):
    data = meta["metadata"]
    if (str(meta["conceptrecid"]) != CONCEPT or data["license"]["id"] != "cc-zero" or
            data["title"] != "ROR Data" or not re.fullmatch(r"[0-9]+", str(meta["id"]))):
        raise ValueError("Unexpected ROR release identity or license")
    version = data["version"]
    published = date.fromisoformat(data["publication_date"]).isoformat()
    if not VERSION.fullmatch(version):
        raise ValueError("Unknown ROR release version format")
    key = f"{version}-{published}-ror-data.zip"
    [entry] = [e for e in meta["files"] if e["key"] == key]
    if not 1_000_000 <= entry["size"] <= 80_000_000 or not re.fullmatch("md5:[0-9a-f]{32}", entry["checksum"]):
        raise ValueError("Unexpected ROR archive size or digest")
    source = f"{ZENODO}/records/{meta['id']}"
    return source, version, published, entry


def build(meta, archive, leads, previous):
    source, version, published, entry = archive_description(meta)
    if len(archive) != entry["size"] or "md5:" + hashlib.md5(archive).hexdigest() != entry["checksum"]:
        raise ValueError("ROR archive disagrees with Zenodo metadata")
    digest = hashlib.sha256(archive).hexdigest()
    if previous and previous["source"] == source and previous["archive_sha256"] != digest:
        raise ValueError("Previously pinned ROR record changed its archive")
    with ZipFile(io.BytesIO(archive)) as package:
        info = package.getinfo(entry["key"][:-4] + ".csv")
        if not 1_000_000 <= info.file_size <= 160_000_000:
            raise ValueError("Unexpected size for the published ROR CSV")
        with package.open(info) as raw, io.TextIOWrapper(raw, encoding="utf-8") as csv_in:
            schools = corroborate(csv.DictReader(csv_in), leads)
    if len(schools) < max(500, 0.85 * len(previous["schools"]) if previous else 0):
        raise ValueError("Unexpected drop in matched ROR schools")
    return {"source": source, "license": "CC0-1.0", "version": version, "release_date": published,
            "archive_sha256": digest, "schools": schools}


def refresh(root, output):
    cache = root / ".cache"
    directory = read(cache / "university-directory.json")
    leads = qualified_leads(read(root / "universities/roster.json"), directory)
    prior_report = root / "previous-universities.json"
    previous = read(prior_report).get("ror_directory") if prior_report.is_file() else None
    if previous is None and (root / "universities/ror-websites.json").is_file():
        previous = read(root / "universities/ror-websites.json")
    try:
        meta = json.loads(fetch(f"{ZENODO}/api/records/{CONCEPT}", 500_000))
        _, _, _, entry = archive_description(meta)
        url = f"{ZENODO}/api/records/{meta['id']}/files/{entry['key']}/content"
        archive = fetch(url, entry["size"])
    except (OSError, HTTPException):
        if not previous:
            raise
        # The dated ROR claim still needs a current, exact school/name/host
        # match from the independently refreshed homepage directory.
        snapshot = dict(previous)
        snapshot["schools"] = {code: row for code, row in previous["schools"].items()
                               if row["name"] in leads and leads[row["name"]][0] == code
                               and row["host"] in leads[row["name"]][1]}
        print("::warning::ROR unavailable; using the last verified ROR snapshot with current matching leads.")
    else:
        snapshot = build(meta, archive, leads, previous)
    write_snapshot(output, snapshot)
    print(f"ROR {snapshot['version']}: {len(snapshot['schools'])} corroborated school homepages")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", required=True)
    parser.add_argument("--output", type=Path, default=ROOT / ".cache/university-ror.json")
    refresh(ROOT, parser.parse_args().output)

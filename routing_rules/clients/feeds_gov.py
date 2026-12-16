"""Optional exact public service group. Only the reviewed snapshot supplies hosts."""
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re

from routing_rules.mainland.directory import PAGES


WINDOWS = Path(__file__).resolve().parents[2] / "government/windows.json"
BASELINE = {("PfDomesticRegion", "direct"), ("PfDomainsCn", "direct")}


def service_windows(snapshot):
    seen = set()
    for row in snapshot["windows"]:
        if row["scope"] != "service":
            continue
        host = row["host"]
        source = row["kind"] + "-nav"
        if (source not in PAGES or source not in row["sources"]
                or snapshot["sources"].get(source) != PAGES[source]
                or not isinstance(host, str) or not re.fullmatch(
                    r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.gjzwfw\.gov\.cn", host)
                or host in seen):
            raise ValueError("Invalid public service directory entry: " + row["id"])
        seen.add(host)
        yield {key: row[key] for key in ("id", "host", "name", "kind", "scope")} | {"source": PAGES[source]}


def snapshot(tag, choose, path=WINDOWS):
    """Never override a chosen platform, an ad rule, or an unmatched destination."""
    raw = path.read_bytes()
    data = json.loads(raw)
    records, excluded = [], []
    for row in sorted(service_windows(data), key=lambda r: r["host"]):
        result = tuple(choose(row["host"], ads=True))
        without_ads = tuple(choose(row["host"], ads=False))
        row.update(with_ads=list(result), without_ads=list(without_ads))
        target = records if result in BASELINE and without_ads in BASELINE else excluded
        target.append(row)
    if not records:
        raise ValueError("No confirmed direct public service windows")
    provenance = {"schema": 1, "canonical_tag": tag, "as_of": date.fromisoformat(data["as_of"]).isoformat(),
                  "source_file": "government/windows.json", "sha256": sha256(raw).hexdigest(),
                  "match": "exact", "records": records, "excluded": excluded}
    rules = {"version": 3, "rules": [{"domain": [r["host"] for r in records]}]}
    return rules, provenance

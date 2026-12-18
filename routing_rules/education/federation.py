"""Refresh the public CARSI membership list. Keep names and dates only, never IdP addresses."""
from collections import Counter
from datetime import datetime, timedelta, timezone, date
from hashlib import sha256
from http.client import HTTPException
import json
from pathlib import Path
import re
from urllib.error import URLError

from routing_rules.education.directory import write_snapshot
from routing_rules.education.http import open_publisher
from routing_rules.education.public_directories import key

ROOT = Path(__file__).resolve().parents[2]
URL = "https://www.carsi.edu.cn/IdPlist.html"
LIMIT = 2_000_000


def parse(data, roster, checked):
    if not data or len(data) > LIMIT:
        raise ValueError("Unexpected CARSI response size")
    text = data.decode("utf-8-sig")
    markers = list(re.finditer(r"\bvar\s+IdPList1\s*=\s*(?=\[)", text))
    if len(markers) != 1 or "已上线" not in text:
        raise ValueError("Unrecognized federation list")
    # Read JSON as data. Ignore pending members and do not evaluate JavaScript.
    rows, _ = json.JSONDecoder().raw_decode(text, markers[0].end())
    names = Counter(key(s["name"]) for s in roster)
    by_name = {key(r["name"]): r for r in roster if names[key(r["name"])] == 1}
    result = {}
    for item in rows:
        if item.get("status") != "3":
            continue
        school = by_name.get(key(item["name"]))
        if not school:
            continue
        code, since = school["code"], item["online"]
        if code in result or date.fromisoformat(since) > date.fromisoformat(checked):
            raise ValueError("Conflicting or future CARSI membership")
        result[code] = {"name": school["name"], "since": since}
    return {"source": URL, "sha256": sha256(data).hexdigest(), "checked": checked, "schools": result}


def validate(snapshot, roster):
    index = {s["code"]: s["name"] for s in roster}
    if (set(snapshot) != {"source", "sha256", "checked", "schools"} or snapshot["source"] != URL
            or not re.fullmatch("[0-9a-f]{64}", snapshot["sha256"]) or not snapshot["schools"]):
        raise ValueError("Invalid federation source")
    checked = date.fromisoformat(snapshot["checked"])
    for code, row in snapshot["schools"].items():
        if (set(row) != {"name", "since"} or row["name"] != index.get(code)
                or date.fromisoformat(row["since"]) > checked):
            raise ValueError("Invalid federation roster entry")
    return snapshot


def load_membership(root, roster):
    cached = Path(root) / ".cache/university-federation.json"
    source = cached if cached.is_file() else Path(root) / "universities/federation.json"
    return validate(json.loads(source.read_bytes()), roster)


def refresh(previous, roster, fetch, today):
    validate(previous, roster)
    review = None
    try:
        current = validate(parse(fetch(), roster, today), roster)
        before, after = previous["schools"], current["schools"]
        added, removed = len(after.keys() - before.keys()), len(before.keys() - after.keys())
        revised = sum(before[k]["since"] != after[k]["since"] for k in before.keys() & after.keys())
        if (today < previous["checked"] or len(after) < len(before) * .97
                or added + removed > max(2, len(before) // 8) or revised):
            # Only emit local counts. A remote error, member name, or IdP URL is not a workflow command.
            review = (f"review membership: added={added}, removed={removed}, "
                      f"dates_changed={revised}, older_check={int(today < previous['checked'])}")
            raise ValueError(review)
        return current
    except (OSError, HTTPException, URLError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"::notice::CARSI public membership not refreshed ({review or type(exc).__name__}). "
              f"Keeping the last verified list from {previous['checked']}. No routing change.")
        return previous


def download():
    with open_publisher(URL) as response:
        return response.read(LIMIT + 1)


def main():
    today = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    roster = json.loads((ROOT / "universities/roster.json").read_bytes())
    previous = json.loads((ROOT / "universities/federation.json").read_bytes())
    last = ROOT / "previous-universities.json"
    if last.is_file():
        old = json.loads(last.read_bytes())
        if "federation_directory" in old:
            cached = validate(old["federation_directory"], roster)
            if cached["checked"] >= previous["checked"]:
                previous = cached
    chosen = refresh(previous, roster, download, today)
    write_snapshot(ROOT / ".cache/university-federation.json", chosen)
    print(f"CARSI list checked {chosen['checked']}: {len(chosen['schools'])} roster matches (report only)")


if __name__ == "__main__":
    main()

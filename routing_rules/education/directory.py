"""Refresh passive homepage leads. Directory claims alone never change routing."""
import argparse
import hashlib
from http.client import HTTPException
import ipaddress
import json
import os
from pathlib import Path
import re
import tempfile
import time
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from routing_rules.education.http import retryable

ROOT = Path(__file__).resolve().parents[2]
DATASET = "XUEHANGAI/GlobalUniversityHomePages"
SITE = "https://huggingface.co"
FILENAME = "GlobalUniversityHomePages.json"
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
DOMAIN = re.compile(rf"(?:{LABEL}\.)+[a-z](?:[a-z0-9-]{{0,61}}[a-z0-9])?")


def validate_source(directory):
    source = re.escape(f"{SITE}/datasets/{DATASET}/resolve/") + "[a-f0-9]{40}/" + re.escape(FILENAME)
    if (directory.get("license") != "MIT" or not re.fullmatch("[a-f0-9]{64}", directory.get("sha256", ""))
            or not re.fullmatch(source, directory.get("source", ""))):
        raise ValueError("Missing homepage directory provenance")


def valid_host(host):
    if not isinstance(host, str) or len(host) > 253 or not DOMAIN.fullmatch(host):
        return False
    if host.rsplit(".", 1)[1] in {"test", "localhost", "local", "invalid", "example", "internal", "onion", "arpa"}:
        return False
    try:
        ipaddress.ip_address(host)
    except ValueError:
        return True
    return False


def extract_host(value):
    # urlsplit silently discards tabs/newlines and does not check a port
    # until it is read. Never turn a malformed listing into a second vote.
    if not isinstance(value, str) or re.search(r"[\s\x00-\x1f\x7f\\]", value):
        return None
    try:
        url = urlsplit(value)
        if (url.scheme not in ("http", "https") or url.username is not None or url.password is not None
                or url.netloc.endswith(":") or url.port == 0):
            return None
        host = (url.hostname or "").encode("idna").decode("ascii").lower().removesuffix(".")
        return host if valid_host(host) else None
    except (ValueError, UnicodeError):
        return None


def fetch(url, limit):
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={"User-Agent": "routing-rules/education-directory"}), timeout=25) as response:
                data = response.read(limit + 1)
            if len(data) > limit:
                raise ValueError("Unexpected directory size")
            return data
        except (OSError, HTTPException) as error:
            if attempt == 2 or not retryable(error):
                raise
            time.sleep(2 ** attempt)


def refresh():
    meta = json.loads(fetch(f"{SITE}/api/datasets/{DATASET}", 1_000_000))
    revision = meta["sha"]
    if meta["id"] != DATASET or not re.fullmatch("[0-9a-f]{40}", revision) or meta["cardData"]["license"] != "mit":
        raise ValueError("Unrecognized university source identity, revision or license")
    source = f"{SITE}/datasets/{DATASET}/resolve/{revision}/{FILENAME}"
    raw = fetch(source, 16_000_000)
    schools = {}
    for row in json.loads(raw):
        code = str(row.get("school_code", ""))
        if row["alpha_two_code"] != "CN" or not re.fullmatch("[0-9]{10}", code) or not row.get("name_zh"):
            continue
        hosts = {host for value in row["web_pages"] if (host := extract_host(value))}
        if not hosts:
            continue
        if code in schools:
            raise ValueError(f"Ambiguous directory identifier: {code}")
        schools[code] = {"name": row["name_zh"].strip(), "hosts": sorted(hosts)}
    if not 2500 <= len(schools) <= 6000:
        raise ValueError(f"Unexpected count of schools with homepage leads: {len(schools)}")
    return {"source": source, "sha256": hashlib.sha256(raw).hexdigest(), "license": "MIT",
            "credit": "Copyright (c) 2026 XUEHANG AI", "schools": schools}


def refresh_or_retain(root):
    """Only replay the pinned leads if they reproduce the verified release's evidence."""
    from routing_rules.education.public_directories import key
    try:
        return refresh()
    except (OSError, HTTPException) as error:
        previous = root / "previous-universities.json"
        if not previous.is_file() or (isinstance(error, HTTPError) and not retryable(error) and error.code != 429):
            raise
        report = json.loads(previous.read_bytes())
        base = root / "universities"
        pinned = json.loads((base / "homepage-leads.json").read_bytes())
        if {k: v for k, v in pinned.items() if k != "schools"} != report["homepage_directory"]:
            raise ValueError("Homepage lead snapshot differs from the verified release") from error
        roster = json.loads((base / "roster.json").read_bytes())
        old = {s["code"]: s for s in report["schools"]}
        if len(roster) != len(old) or len(old) != len(report["schools"]):
            raise ValueError("Different roster in previous homepage report") from error
        for row in roster:
            code, name = row["code"], key(row["name"])
            lead = pinned["schools"].get(code, {})
            expected = lead["hosts"] if key(lead.get("name", "")) == name else []
            if (code not in old or key(old[code]["name"]) != name
                    or sorted(expected) != sorted(old[code].get("homepage_leads", []))):
                raise ValueError(f"Cannot reproduce verified homepage leads for {code}") from error
        print(f"::notice::Homepage directory unavailable ({type(error).__name__}). "
              "Reusing the same revision and candidates as the verified previous release.")
        return pinned


def write_snapshot(path, snapshot):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf8", newline="\n", dir=path.parent, delete=False) as tmp:
        json.dump(snapshot, tmp, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        tmp.write("\n")
    try:
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", required=True)
    parser.add_argument("--output", type=Path, default=ROOT / ".cache/university-directory.json")
    args = parser.parse_args()
    data = refresh_or_retain(ROOT)
    write_snapshot(args.output, data)
    print(f"Homepage directory: {len(data['schools'])} schools with leads; {data['sha256']}")

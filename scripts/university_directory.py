"""Refresh passive homepage leads. Directory claims alone never change routing."""
import argparse
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import tempfile
import time
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DATASET = "XUEHANGAI/GlobalUniversityHomePages"
SITE = "https://huggingface.co"
FILENAME = "GlobalUniversityHomePages.json"
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
DOMAIN = re.compile(rf"(?:{LABEL}\.)+[a-z](?:[a-z0-9-]{{0,61}}[a-z0-9])?")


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
    try:
        url = urlsplit(value)
        if url.scheme not in ("http", "https") or url.username is not None or url.password is not None:
            return None
        host = (url.hostname or "").encode("idna").decode("ascii").lower().rstrip(".")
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
        except OSError:
            if attempt == 2:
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
    data = refresh()
    write_snapshot(args.output, data)
    print(f"Homepage directory: {len(data['schools'])} schools with leads; {data['sha256']}")

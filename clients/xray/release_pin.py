"""Pin a public release from the job's releases/latest API response. No credentials required."""

import argparse
from datetime import UTC, datetime
import hashlib
from http.client import HTTPException, HTTPSConnection, IncompleteRead
import json
from pathlib import Path
import re
import tempfile
import time
from urllib.parse import urlsplit


REPO = "Ghostdehole/routing-rules"
CDN = {"release-assets.githubusercontent.com", "objects.githubusercontent.com"}
API_LIMIT = 2 << 20
RECEIPT_LIMIT = 512_000
SHA256 = re.compile("[0-9a-f]{64}")


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def invalid_constant(_):
    raise ValueError("Invalid JSON number")


def parse(raw):
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid_constant)
    if not isinstance(obj, dict):
        raise ValueError("Expected a JSON object")
    return obj


def metadata(api, commit):
    tag, target = api["tag_name"], api["target_commitish"]
    if (not re.fullmatch("rules-[0-9]{12}-[0-9a-f]{12}", tag)
            or not re.fullmatch("[0-9a-f]{40}", target)
            or (commit is not None and target != commit)
            or api["draft"] is not False or api["prerelease"] is not False
            or api["html_url"] != f"https://github.com/{REPO}/releases/tag/{tag}"):
        raise ValueError("Expected a stable rules release for the requested commit")
    # Threat expiries belong to the pinned extension index. Publication time
    # cannot renew or replace any of those source-specific validity windows.
    try:
        published = datetime.strptime(api["published_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    except ValueError:
        raise ValueError("Invalid publication timestamp") from None
    if published > datetime.now(UTC):
        raise ValueError("Release publication is in the future")
    rows = api["assets"]
    if not isinstance(rows, list) or not 0 < len(rows) <= 64:
        raise ValueError("Unexpected asset list")
    assets = {row["name"]: row for row in rows}
    if (len(assets) != len(rows) or any(row["state"] != "uploaded" for row in rows)
            or "release.json" not in assets):
        raise ValueError("Ambiguous or incomplete release assets")
    receipt = assets["release.json"]
    url = f"https://github.com/{REPO}/releases/download/{tag}/release.json"
    if (receipt["browser_download_url"] != url or type(receipt["size"]) is not int
            or not 0 < receipt["size"] <= RECEIPT_LIMIT
            or not re.fullmatch("sha256:[0-9a-f]{64}", receipt["digest"])):
        raise ValueError("Invalid release.json download metadata")
    return assets


def transfer(url, size):
    # No automatic redirects, environment credentials, cookies or forwarded headers.
    for hop in range(4):
        if not url.isascii() or re.search(r"[\x00-\x20\x7f\\#]", url):
            raise ValueError("Invalid asset URL")
        parts = urlsplit(url)
        if (parts.scheme != "https" or parts.netloc not in (CDN if hop else {"github.com"})
                or not parts.path.startswith("/") or parts.path.startswith("//")):
            raise ValueError("Unexpected GitHub release redirect")
        path = parts.path + ("?" + parts.query if parts.query else "")
        conn = HTTPSConnection(parts.netloc, timeout=20)
        try:
            conn.request("GET", path, headers={"User-Agent": "routing-rules-xray"})
            response = conn.getresponse()
            if response.status in (301, 302, 303, 307, 308):
                locations = response.headers.get_all("Location", [])
                if len(locations) != 1:
                    raise ValueError("Ambiguous GitHub redirect")
                url = locations[0]
                continue
            if response.status in (408, 429, 500, 502, 503, 504):
                raise OSError("Temporary download failure")
            if response.status != 200:
                raise ValueError("Release asset unavailable")
            if response.getheader("Content-Length") not in (None, str(size)):
                raise ValueError("Unexpected release document length")
            data = response.read(size + 1)
            if len(data) < size:
                raise IncompleteRead(data)
            if len(data) > size:
                raise ValueError("Oversized release document")
            return data
        finally:
            conn.close()
    raise ValueError("Too many GitHub redirects")


def download(asset):
    for attempt in range(3):
        try:
            return transfer(asset["browser_download_url"], asset["size"])
        except (OSError, HTTPException):
            if attempt == 2:
                raise ValueError("Release download failed after three attempts") from None
            time.sleep(2 ** attempt)


def verify(api, assets, raw):
    digest = hashlib.sha256(raw).hexdigest()
    receipt = assets["release.json"]
    if len(raw) != receipt["size"] or receipt["digest"] != "sha256:" + digest:
        raise ValueError("GitHub release.json digest or size mismatch")
    data = parse(raw)
    refs, sums = data["refs"], data["sha256"]
    tag = api["tag_name"]
    if (type(data["schema"]) is not int or data["schema"] != 1
            or refs["canonical"] != tag or refs["commit"] != api["target_commitish"]
            or not isinstance(sums, dict) or set(sums) != assets.keys() - {"release.json"}
            or any(not SHA256.fullmatch(value) or assets[name]["digest"] != "sha256:" + value
                   for name, value in sums.items())
            or not sums["SHA256SUMS"].startswith(tag[-12:])
            or data["files"]["extensions"]["index.json"] != "extensions-index.json"
            or refs["extensions_index_sha256"] != sums["extensions-index.json"]):
        raise ValueError("Mixed or incomplete release receipt")
    for key, prefix in (("extensions", "extensions"), ("feed", "feeds")):
        if (not re.fullmatch(prefix + "-" + tag[6:] + "-[0-9a-f]{16}", refs[key])
                or not SHA256.fullmatch(refs[key + "_index_sha256"])):
            raise ValueError("Unexpected immutable reference")
    return {"release.json": raw, "pin.txt": digest.encode("ascii"),
            "extensions.txt": refs["extensions"].encode("ascii"), "canonical.txt": tag.encode("ascii")}


def pin(api_path, out, commit=None):
    if out.exists() or out.is_symlink():
        raise FileExistsError("A new output directory is required")
    with api_path.open("rb") as stream:
        raw = stream.read(API_LIMIT + 1)
    if len(raw) > API_LIMIT:
        raise ValueError("Oversized GitHub metadata")
    api = parse(raw)
    assets = metadata(api, commit)
    files = verify(api, assets, download(assets["release.json"]))
    with tempfile.TemporaryDirectory(dir=out.parent) as directory:
        staged = Path(directory)
        for name, content in files.items():
            (staged / name).write_bytes(content)
        staged.rename(out)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--api", type=Path, required=True)
    cli.add_argument("--out", type=Path, required=True)
    cli.add_argument("--commit")
    args = cli.parse_args()
    try:
        pin(args.api, args.out, args.commit)
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
        # Never print signed redirect URLs, response data or credentials into Actions logs.
        reason = str(exc) if type(exc) is ValueError else "Invalid input or output"
        cli.exit(1, f"Release pin failed: {reason}\n")


if __name__ == "__main__":
    main()

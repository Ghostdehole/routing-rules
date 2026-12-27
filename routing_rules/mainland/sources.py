"""Fetch one existing router release and its exact feed. Never call the publisher."""
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
from http.client import HTTPException, IncompleteRead
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, build_opener

from routing_rules.clients.feeds import CANONICAL, REPO, compact, read, verified_release
from routing_rules.core.sources import pinned_github_contents, retry_seconds, sha, source_request, transport_failure

MIB = 1 << 20
UPSTREAM = ("SagerNet/sing-geosite", "SagerNet/sing-geoip")
FILES = {"sagernet-provenance.json", "sagernet-official-index.ndjson.gz", "canonical-manifest.json",
         "cn-bgp-provenance.json"}
ROOT = f"https://github.com/{REPO}/releases/download/"


class SecureRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.startswith("https://"):
            raise URLError("Plaintext redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def pinned_contents_url(url):
    """Keep both a published feed tag and an upstream Git revision immutable."""
    match = re.fullmatch(
        re.escape(f"https://raw.githubusercontent.com/{REPO}/")
        + r"((?:feeds|extensions)-[0-9]{12}-[0-9a-f]{12}-[0-9a-f]{16})/"
          r"([a-zA-Z0-9_-][a-zA-Z0-9._-]*(?:/[a-zA-Z0-9_-][a-zA-Z0-9._-]*)*)", url)
    if match:
        ref, path = match.groups()
        return f"https://api.github.com/repos/{REPO}/contents/{path}?ref={ref}"
    filename = url.split('/',6)[-1]
    if filename in ('LICENSE', 'README.md', 'chnroutes.txt'):
        return pinned_github_contents(url, ('misakaio/chnroutes2',))
    if filename in ('accelerated-domains.china.conf', 'apple.china.conf', 'google.china.conf'):
        return pinned_github_contents(url, ('felixonmars/dnsmasq-china-list',))
    return None


def fetch(url, limit=64 * MIB):
    if not url.startswith("https://"):
        raise ValueError("HTTPS required")
    alternative = pinned_contents_url(url)
    current = url
    attempts = 4 if alternative else 3
    for attempt in range(attempts):
        try:
            request = source_request(current)
            if current != url:
                request.add_header("Accept", "application/vnd.github.raw+json")
            with build_opener(SecureRedirect()).open(request, timeout=60) as response:
                if alternative and response.geturl() != current:
                    raise ValueError("Redirected pinned input")
                length = response.headers.get("Content-Length")
                if (response.status != 200 or "Content-Range" in response.headers
                        or length is not None and (not length.isdecimal() or not 0 < int(length) <= limit)):
                    raise ValueError("Unexpected status, partial response or invalid size")
                data = response.read(limit + 1)
                if len(data) > limit or not data:
                    raise ValueError("Empty, incomplete or oversized response")
                if length is not None and len(data) != int(length):
                    raise IncompleteRead(b"", int(length) - len(data))
                return data
        except (OSError, HTTPException) as error:
            wait = retry_seconds(error, attempt)
            if isinstance(error, HTTPError):
                error.close()
            if attempt == attempts - 1 or wait is None or wait > 90:
                if alternative:
                    error.add_note("Pinned source: " + url)
                raise
            # An overloaded raw backend can keep failing across all retries.
            # Retry the *same tag*, never a moving branch or another release.
            # Permission and rate responses must follow the original endpoint's policy.
            if alternative and transport_failure(error):
                current = alternative if current == url else url
                if current == alternative:
                    print('Retrying same revision via GitHub Contents:', url, flush=True)
            time.sleep(wait)


def validate_index(index):
    tag = index["canonical_tag"]
    if index["schema"] != 1 or not re.fullmatch(r"rules-\d{12}-[0-9a-f]{12}", tag):
        raise ValueError("Invalid canonical tag")
    client, bulk = index["client_checksums_sha256"], index["data_checksums_sha256"]
    if not all(re.fullmatch("[0-9a-f]{64}", x) for x in [client, bulk]):
        raise ValueError("Invalid checksums")
    rev = sha((client + bulk).encode())[:16]
    if index["feed_tag"] != f"feeds-{tag[6:]}-{rev}":
        raise ValueError("Mixed feed and canonical versions")


def checksums(raw, expected, allowed=None):
    if not re.fullmatch("[a-f0-9]{12}|[a-f0-9]{64}", expected) or not sha(raw).startswith(expected):
        raise ValueError("Wrong release checksum root")
    entries = {}
    for line in raw.decode("ascii").splitlines():
        digest, name = line.split("  ")
        if (not re.fullmatch("[a-f0-9]{64}", digest) or name in entries
                or (allowed is not None and name not in allowed)):
            raise ValueError("Unexpected file or duplicate checksum")
        entries[name] = digest
    return entries


def load_release(work, offline):
    work.mkdir(exist_ok=True, parents=True)
    idx = work / "index.json"
    if offline:
        index = read(idx)
    else:
        index = json.loads(fetch(f"https://raw.githubusercontent.com/{REPO}/feeds/index.json", MIB))
        validate_index(index)
        live = json.loads(fetch(f"https://api.github.com/repos/{REPO}/releases/latest", 4 * MIB))
        if live["tag_name"] != index["canonical_tag"] or live["draft"] or live["prerelease"]:
            raise ValueError("Stable feed differs from the current release, refusing a mixed snapshot")
        idx.write_bytes(compact(index).encode())
    validate_index(index)
    canonical, bulk = work / "canonical", work / "bulk"
    downloads = []
    for dest, tag, root, allowed in (
        (canonical, index["canonical_tag"], index["canonical_tag"][-12:], CANONICAL - {"SHA256SUMS"}),
        (bulk, index["canonical_tag"], index["data_checksums_sha256"], None),
    ):
        dest.mkdir(exist_ok=True)
        path = dest / "SHA256SUMS"
        link = ROOT + tag + "/"
        raw = path.read_bytes() if offline else fetch(link + ("feed-SHA256SUMS" if dest == bulk else path.name), MIB)
        sums = checksums(raw, root, allowed)
        if not offline:
            path.write_bytes(raw)
        for name in sorted(FILES if dest == bulk else sums):
            downloads.append((dest / name, link + name, sums[name]))

    def obtain(item):
        path, url, expected = item
        if path.is_file() and sha(path.read_bytes()) == expected:
            return
        if offline:
            raise ValueError("Missing or damaged cached asset: " + path.name)
        data = fetch(url)
        if sha(data) != expected:
            raise ValueError("Asset checksum mismatch: " + path.name)
        path.write_bytes(data)

    with ThreadPoolExecutor(5) as pool:
        list(pool.map(obtain, downloads))
    tag, manifest = verified_release(canonical)
    if (tag != index["canonical_tag"] or
            (bulk / "canonical-manifest.json").read_bytes() != (canonical / "manifest.json").read_bytes()):
        raise ValueError("Canonical manifest and feed disagree")
    return index, manifest


def inventory(work, index):
    bulk = work / "bulk"
    sources = read(bulk / "sagernet-provenance.json")["sources"]
    if set(sources) != set(UPSTREAM):
        raise ValueError("Unexpected source family")
    with gzip.open(bulk / "sagernet-official-index.ndjson.gz") as src:
        content = src.read(8 * MIB + 1)
    if len(content) > 8 * MIB:
        raise ValueError("Oversized inventory")
    rows = {repo: {} for repo in UPSTREAM}
    for line in content.splitlines():
        row = json.loads(line)
        repo, path, rev = row["source"], row["path"], row["commit"]
        if (repo not in rows or not re.fullmatch("[0-9a-f]{40}", rev)
                or sources[repo]["commit"] != rev or path in rows[repo]
                or not re.fullmatch(r"[a-zA-Z0-9@!_./+-]+\.srs", path)
                or ".." in path or path.startswith("/")
                or not re.fullmatch("[0-9a-f]{40}", row["git_blob_sha1"])
                or not 3 <= row["size"] <= 16 * MIB):
            raise ValueError("Invalid official inventory entry")
        rows[repo][path] = row
    if sum(map(len, rows.values())) != index["counts"]["sagernet_official_files"]:
        raise ValueError("Incomplete inventory")
    for repo, items in rows.items():
        if len(items) != sources[repo]["binary_count"] or len(items) < (200 if repo.endswith("geoip") else 1000):
            raise ValueError("Truncated official inventory")
    return sources, rows


def verify_archive(archive, expected, sample, keep):
    """Read members in memory, never extract paths or execute archive content."""
    found, selected, size = {}, {}, 0
    with gzip.GzipFile(fileobj=io.BytesIO(archive)) as gz:
        unpacked = gz.read(128 * MIB + 1)
    if len(unpacked) > 128 * MIB:
        raise ValueError("Oversized upstream archive")
    with tarfile.open(fileobj=io.BytesIO(unpacked), mode="r:") as bundle:
        for file in bundle:
            if not file.name.endswith(".srs"):
                continue
            path = file.name.partition("/")[2]
            if not file.isfile() or path in found or path not in expected or file.size != expected[path]["size"]:
                raise ValueError("Unexpected or truncated SRS file")
            data = bundle.extractfile(file).read()
            blob = hashlib.sha1(b"blob " + str(file.size).encode() + b"\0" + data).hexdigest()
            if not data.startswith(b"SRS") or blob != expected[path]["git_blob_sha1"]:
                raise ValueError("Upstream Git object mismatch")
            found[path] = sha(data)
            size += file.size
            if path in keep:
                selected[path] = data
    if set(found) != set(expected) or found.get(sample["checked_binary"]) != sample["checked_sha256"]:
        raise ValueError("Official SRS archive incomplete or changed")
    return {"verified_files": len(found), "bytes": size, "set_sha256": sha(compact(found).encode()),
            "selected_sha256": {k: found[k] for k in selected}}, selected


def official(work: Path, index: dict, offline: bool, keep: set):
    provenance, items = inventory(work, index)
    selected, locks = {}, {}
    for repo in UPSTREAM:
        source = provenance[repo]
        commit = source["commit"]
        path = work / (commit + ".tar.gz")
        if not path.exists() and not offline:
            raw = fetch(f"https://codeload.github.com/{repo}/tar.gz/{commit}")
        else:
            raw = path.read_bytes()
        info, payloads = verify_archive(raw, items[repo], source, keep)
        if selected.keys() & payloads.keys():
            raise ValueError("Ambiguous official file")
        if not offline and not path.exists():
            path.write_bytes(raw)
        selected.update(payloads)
        locks[repo] = {**info, "commit": commit,
                       "revision_url": f"https://github.com/{repo}/tree/{commit}"}
    if selected.keys() != keep:
        raise ValueError("Missing selected official rule sets: " + str(keep - selected.keys()))
    return locks, selected


def decompile_all(work, binaries, executable):
    """Run only the fixed local compiler. Use content keys, never remote file names."""
    cache = work / "decompiled"
    cache.mkdir(exist_ok=True)
    binary_path = Path(executable).resolve(strict=True)
    compiler = sha(binary_path.read_bytes())
    unique = {sha(data): data for data in binaries.values()}

    def decode(item):
        key, payload = item
        output = cache / f"{compiler}-{key}.json"
        check = output.with_suffix(".sha256")
        if (not output.is_file() or not check.is_file() or output.stat().st_size > 32 * MIB
                or sha(output.read_bytes()) != check.read_text("ascii")):
            with tempfile.TemporaryDirectory(dir=cache) as scratch:
                src = Path(scratch) / "in.srs"
                tmp = Path(scratch) / "out.json"
                src.write_bytes(payload)
                subprocess.run([str(binary_path), "rule-set", "decompile", "--output", str(tmp), str(src)],
                               capture_output=True, check=True, timeout=35)
                if tmp.stat().st_size > 32 * MIB or not read(tmp).get("rules"):
                    raise ValueError("Unexpected SRS output")
                check.write_text(sha(tmp.read_bytes()), encoding="ascii")
                tmp.replace(output)
        return key, read(output)

    with ThreadPoolExecutor(4) as pool:
        decoded = dict(pool.map(decode, unique.items()))
    return {name: decoded[sha(payload)] for name, payload in binaries.items()}

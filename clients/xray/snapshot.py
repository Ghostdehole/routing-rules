"""Read selected files from one locally supplied, checksum-pinned extension release.

The caller supplies the digest of the published release.json independently.
Nothing is downloaded, extracted or executed. Unselected shards may be absent.
"""
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
import stat

_MIB = 1024 * 1024
_SHARD = 3 * _MIB
_INDEX = 8 * _MIB
_REPO = "Ghostdehole/routing-rules"
_HASH = re.compile(r"[a-f0-9]{64}")
_COMPONENT = re.compile(r"[a-zA-Z0-9_-][a-zA-Z0-9._+-]{0,254}")
_DEVICE = re.compile(r"con|prn|aux|nul|com[0-9]|lpt[0-9]", re.I)


def _object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def _number(token):
    number = float(token)
    if not math.isfinite(number):
        raise ValueError("Non-finite JSON number")
    return number


def _check_depth(value, depth=1):
    if depth > 64:
        raise ValueError("JSON nesting exceeds snapshot limit")
    children = value.values() if isinstance(value, dict) else value
    for item in children:
        if isinstance(item, (list, dict)):
            _check_depth(item, depth + 1)


def parse_json(blob: bytes) -> dict:
    """Decode one bounded UTF-8 object with unique keys at every level."""
    if not isinstance(blob, bytes) or not 0 < len(blob) <= _INDEX:
        raise ValueError("Invalid JSON input size or type")
    try:
        data = json.loads(blob.decode("utf-8"), object_pairs_hook=_object,
                          parse_constant=_number, parse_float=_number)
        if b"\\u" in blob:
            # JSON escape sequences may otherwise introduce an isolated surrogate.
            json.dumps(data, ensure_ascii=False).encode("utf-8")
    except (ValueError, OverflowError, RecursionError) as exc:
        raise ValueError("Invalid or ambiguous JSON object") from exc
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    _check_depth(data)
    return data


def _digest(value):
    if not isinstance(value, str) or not _HASH.fullmatch(value):
        raise ValueError("Invalid SHA-256 digest")
    return value


def _relative(name):
    if not isinstance(name, str) or not 0 < len(name) <= 512:
        raise ValueError("Invalid extension filename")
    # Validate the original text before Path can collapse empty or dot segments.
    parts = name.split("/")
    if len(parts) > 16 or any(
        not _COMPONENT.fullmatch(p) or p.endswith(".") or _DEVICE.fullmatch(p.split(".")[0])
        for p in parts
    ):
        raise ValueError("Unsafe extension filename")
    return name


def _local(value):
    path = Path(value)
    if (str(path).startswith(("//", "\\\\")) or (path.drive and not path.root)
            or (os.name == "nt" and ":" in str(path)[len(path.drive):])):
        raise ValueError("Expected a local snapshot path")
    return path.absolute()


def _info(path):
    # Do not resolve() first. Links in the root, an ancestor or the final component
    # must be rejected even if their target is still inside the snapshot.
    for node in (*reversed(path.parents), path):
        info = node.lstat()
        reparse = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        if reparse or stat.S_ISLNK(info.st_mode):
            raise ValueError("Links and reparse points are not snapshot files")
        if node != path and not stat.S_ISDIR(info.st_mode):
            raise ValueError("Expected a snapshot directory")
    if not stat.S_ISREG(info.st_mode):
        raise ValueError("Expected a regular snapshot file")
    return info


def _checked(path, expected, limit, size=None):
    _digest(expected)
    try:
        before = _info(path)
        if not 0 < before.st_size <= limit or (size is not None and before.st_size != size):
            raise ValueError("Unexpected snapshot file size")
        flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
        with os.fdopen(os.open(path, flags), "rb") as stream:
            opened = os.fstat(stream.fileno())
            if not stat.S_ISREG(opened.st_mode) or not os.path.samestat(before, opened):
                raise ValueError("Snapshot file changed before opening")
            raw = stream.read(before.st_size + 1)
        if len(raw) != before.st_size or not os.path.samestat(before, _info(path)):
            raise ValueError("Snapshot file changed while reading")
    except (OSError, OverflowError) as exc:
        raise ValueError("Cannot read local snapshot file") from exc
    if sha256(raw).hexdigest() != expected:
        raise ValueError("Snapshot file SHA-256 mismatch")
    return raw


def _manifest(raw):
    if not raw.endswith(b"\n") or not 0 < raw.count(b"\n") <= 32768:
        raise ValueError("Invalid extension checksum list")
    hashes = {}
    files = {"index.json", "sha256sums"}
    folders = {}
    for line in raw[:-1].decode("ascii").split("\n"):
        digest, separator, name = line.partition("  ")
        key = _relative(name).lower()
        if not separator or key in files or key in folders:
            raise ValueError("Duplicate or ambiguous extension path")
        prefix = ""
        for part in name.split("/")[:-1]:
            prefix = prefix + "/" + part if prefix else part
            if prefix.lower() in files or folders.setdefault(prefix.lower(), prefix) != prefix:
                raise ValueError("Ambiguous snapshot directory")
        files.add(key)
        hashes[name] = _digest(digest)
    return hashes


def _refs(receipt):
    refs, sums = receipt["refs"], receipt["sha256"]
    tag = refs["canonical"]
    if (type(receipt["schema"]) is not int or receipt["schema"] != 1
            or not re.fullmatch(r"rules-[0-9]{12}-[a-f0-9]{12}", tag)
            or not re.fullmatch(r"[a-f0-9]{40}", refs["commit"])
            or not _digest(sums["SHA256SUMS"]).startswith(tag[-12:])
            or receipt["files"]["extensions"]["index.json"] != "extensions-index.json"
            or _digest(refs["extensions_index_sha256"]) != sums["extensions-index.json"]):
        raise ValueError("Invalid release identity")
    _digest(refs["feed_index_sha256"])
    return refs


def _index(index, refs, sums):
    # Match routing_rules.extensions.release.identity without importing or running
    # code from the supplied release, or trusting a mutable branch name.
    core = index["core"]
    tag = refs["canonical"]
    clients = _digest(core["client_checksums_sha256"])
    data = _digest(core["data_checksums_sha256"])
    feed = "feeds-" + tag[6:] + "-" + sha256((clients + data).encode()).hexdigest()[:16]
    body = {k: v for k, v in index.items() if k not in ("tag", "pinned", "download")}
    compact = json.dumps(body, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
    version = "extensions-" + tag[6:] + "-" + sha256(compact).hexdigest()[:16]
    if (type(index["schema"]) is not int or index["schema"] != 1 or index["scope"] != "sidecar"
            or index["enabled"] is not False or type(index["shard_limit_bytes"]) is not int
            or index["shard_limit_bytes"] != _SHARD
            or index["source_commit"] != refs["commit"] or core["canonical_tag"] != tag
            or core["feed_tag"] != feed or refs["feed"] != feed or data != sums["feed-SHA256SUMS"]
            or index["tag"] != version or refs["extensions"] != version
            or index["pinned"] != f"https://raw.githubusercontent.com/{_REPO}/{version}/"
            or index["download"] != f"https://github.com/{_REPO}/releases/download/{tag}/"
            or index["checksums"] != "SHA256SUMS"):
        raise ValueError("Mixed or invalid extension release")


def _sizes(index, hashes):
    sizes = {}
    for group in index["groups"].values():
        for key in ("shards", "ad_guards"):
            for shard in group.get(key, []):
                # v2ray-routing is an archive format, not one of the native files.
                for formats in (shard["files"], shard.get("archive", {})):
                    for fmt, record in formats.items():
                        if fmt == "mihomo" and "classical" in formats and record == formats["classical"]:
                            continue  # Two format labels intentionally share a single file.
                        name, size = _relative(record["path"]), record["bytes"]
                        if (name in sizes or hashes.get(name) != _digest(record["sha256"])
                                or type(size) is not int or not 0 < size <= _SHARD):
                            raise ValueError("Duplicate or inconsistent shard descriptor")
                        sizes[name] = size
    return sizes


class Snapshot:
    """Metadata is verified at construction. File bytes are verified on each read."""

    def __init__(self, release: Path, extensions: Path, *, release_sha256: str):
        if not isinstance(release_sha256, str) or not re.fullmatch(r"[a-fA-F0-9]{64}", release_sha256):
            raise ValueError("Expected an independent release.json SHA-256")
        try:
            receipt = parse_json(_checked(_local(release), release_sha256.lower(), _MIB))
            self.refs = _refs(receipt)
            self._root = _local(extensions)
            raw = _checked(self._root / "index.json", self.refs["extensions_index_sha256"], _INDEX)
            self.index = parse_json(raw)
            _index(self.index, self.refs, receipt["sha256"])
            # The release asset extensions-SHA256SUMS covers the release archives.
            # The direct subscription tree has its own checksum root in index.json.
            ledger = _checked(self._root / "SHA256SUMS", self.index["checksums_sha256"], 4 * _MIB)
            self._hashes = _manifest(ledger)
            self._sizes = _sizes(self.index, self._hashes)
        except (KeyError, TypeError, AttributeError, OSError, RecursionError, OverflowError) as exc:
            raise ValueError("Malformed or unavailable extension snapshot") from exc

    def names(self) -> tuple[str, ...]:
        """Return the exact relative paths in SHA256SUMS order."""
        return tuple(self._hashes)

    def read(self, name: str) -> bytes:
        """Read only a listed path, verifying its bytes even on repeated calls."""
        if _relative(name) not in self._hashes:
            raise ValueError("Unknown extension file")
        # The shared positive lists have no separate size descriptors in index.json.
        limit = _SHARD if "/" in name else _INDEX
        return _checked(self._root / name, self._hashes[name], limit, self._sizes.get(name))

    def json(self, name: str) -> dict:
        return parse_json(self.read(name))

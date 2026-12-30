"""Optional Xray ad profiles from one verified extension snapshot.

Keep the original slot and placeholder of each positive routing fragment.
An exact ad exception is a subtraction, never a direct route.
"""

import argparse
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
import tempfile

from guard_regex import domain_pattern, hostname
from snapshot import Snapshot


COMBO = "balanced-combined"
FALLBACK = ["global-pro", "cn-app-lite"]
PROFILES = (COMBO, *FALLBACK, "global-pro-plus")
SLOT = "SELECT_OUTBOUND"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def encode(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode()


def name(value):
    require(hostname(value) == value, "expected a lowercase hostname")
    return value


def record(words):
    return {"routing": {"rules": [{"type": "field", "domain": words, "outboundTag": SLOT}]}}


def terms(doc):
    words = doc["routing"]["rules"][0]["domain"]
    require(doc == record(words) and isinstance(words, list) and words, "unexpected routing fields")
    for word in words:
        require(isinstance(word, str) and word.startswith(("domain:", "full:")), "unexpected term")
        name(word.partition(":")[2])
    require(len(words) == len(set(words)), "duplicate routing term")
    return words


def source_terms(snapshot, item):
    sid = item["id"]
    require(item["part"] == "names", "expected domain shard")
    entry = item["files"]["sing-box"]
    require(entry["path"] == f"sing-box/{sid}.json", "wrong source path")
    source = snapshot.json(entry["path"])
    require(set(source) == {"version", "rules"} and source["version"] == 3, "source version")
    values = set()
    for rule in source["rules"]:
        require(isinstance(rule, dict) and len(rule) == 1, "unexpected logical condition")
        kind, hosts = next(iter(rule.items()))
        prefix = {"domain": "full:", "domain_suffix": "domain:"}.get(kind)
        require(prefix and isinstance(hosts, list) and hosts, "unsupported term")
        for host in hosts:
            word = prefix + name(host)
            require(word not in values, "duplicate source")
            values.add(word)
    require(values and len(values) == item["count"], "source count")
    return values


def guard_index(snapshot, report):
    combo = snapshot.index["groups"][COMBO]
    require(set(combo["ad_guard_for"]) == set(PROFILES) == set(report["profiles"])
            and report["scope"] == "advertising only", "unexpected ad scope")
    guards = set()
    pieces = combo["ad_guards"]
    require([t["id"] for t in pieces] == ["ad-guard-cn", "ad-guard-world"], "guard list")
    for item in pieces:
        for term in source_terms(snapshot, item):
            require(term.startswith("full:") and term[5:] not in guards, "non-exact or repeated exception")
            guards.add(term[5:])
    require(len(guards) == report["hosts"] and guards, "guard count")
    # Only suffixes on a guard's ancestry can lose coverage in a positive list.
    overlap = defaultdict(set)
    for host in guards:
        labels = host.split(".")
        for offset in range(len(labels) - 1):
            overlap[".".join(labels[offset:])].add(host)
    return guards, overlap


def repair(raw, shared, rows, guards, overlap):
    """Verify the shared reduction from first principles, before adding strict children."""
    lost = {word[7:] for word in raw if word.startswith("domain:") and word[7:] in overlap}
    require(not any("full:" + host in raw for host in guards), "unprojected exact exception")
    require(len(lost) == len(rows) and lost == {r["value"] for r in rows}, "unreported loss")
    expected = raw - {"domain:" + host for host in lost}
    additions = []
    for row in sorted(rows, key=lambda r: r["value"]):
        root = row["value"]
        children = row["preserved_children"]
        require(row["kind"] == "domain_suffix" and row["includes_children"] is True
                and row["apex_retained"] is (root not in guards), "inconsistent exception")
        if root not in guards:
            expected.add("full:" + root)
        require(isinstance(children, list) and len(set(children)) == len(children), "preserved children")
        for child in children:
            require(name(child).endswith("." + root) and child not in overlap, "broadened exception")
            expected.add("domain:" + child)
        additions.append(domain_pattern(root, overlap[root]))
    require(set(shared) == expected, "positive projection does not match this shard")
    return record(shared + additions)


def cutoff(validity, now):
    def timestamp(key):
        value = validity[key]
        require(isinstance(value, str) and value.endswith("Z"), "expected UTC")
        return datetime.fromisoformat(value)

    start, refresh, end = (timestamp(key) for key in ("source_utc", "refresh_utc", "expires_utc"))
    require(start < refresh < end and start <= now and validity["on_expiry"] == FALLBACK,
            "invalid threat lifetime")
    return now >= end


def project(snapshot, directory, now):
    report = snapshot.json("ad-exceptions.json")
    guards, overlap = guard_index(snapshot, report)
    destination = directory / "v2ray-routing"
    destination.mkdir()
    result = {"refs": snapshot.refs, "enabled": False, "ad_exceptions": len(guards), "profiles": {}}
    for key in PROFILES:
        group = snapshot.index["groups"][key]
        require(group["enabled"] is False and group["family"] == "filter" and group["part"] == "names"
                and group["policy"] == "reject", "unexpected action")
        info = result["profiles"][key] = {"shards": [], "enabled": False}
        if key == COMBO:
            info["validity"] = group["validity"]
            if cutoff(info["validity"], now):
                info["omitted"] = "expired"
                continue
        else:
            require("validity" not in group, "unknown expiry policy")
        losses = report["profiles"][key]
        by_shard = defaultdict(list)
        for row in losses["removed"]:
            by_shard[row["shard"]].append(row)
        require(len(losses["removed"]) == losses["suffix_losses"], "wrong number of exceptions")
        count = 0
        for seq, item in enumerate(group["shards"], 1):
            sid = f"{key}-{seq:03}"
            path = f"v2ray-routing/{sid}.json"
            require(item["id"] == sid and item["archive"]["v2ray-routing"]["path"] == path,
                    "non-contiguous or cross-profile fragment")
            raw = source_terms(snapshot, item)
            require(raw == set(terms(snapshot.json(path))), "source and routing data disagree")
            shared = terms(snapshot.json("shared/" + path))
            rows = by_shard.pop(sid, [])
            payload = encode(repair(raw, shared, rows, guards, overlap))
            (directory / path).write_bytes(payload)
            info["shards"].append({"path": path, "sha256": digest(payload), "original": len(raw),
                                   "positive": len(shared), "regexp": len(rows)})
            count += len(raw)
        require(not by_shard and count == group["count"] and count, "missing or incomplete shards")
    return result


def notices(snapshot, directory):
    licenses = [p for p in snapshot.names() if p.startswith("licenses/")]
    require({"licenses/AWAvenue-GPL-3.0.txt", "licenses/Loyalsoldier-GPL-3.0.txt"} <= set(licenses),
            "missing license texts")
    for file in ["NOTICES.txt", *licenses]:
        require(file == "NOTICES.txt" or re.fullmatch(r"licenses/(?:allowlists/)?[a-zA-Z0-9_.-]+\.txt", file),
                "unexpected attribution file")
        target = directory / file
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(snapshot.read(file))


def build(snapshot, output, executable):
    from check_xray import check

    require(not output.exists() and not output.is_symlink(), "use a fresh output directory")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        stage = Path(tmp) / "fragments"
        stage.mkdir()
        summary = project(snapshot, stage, datetime.now(timezone.utc))
        notices(snapshot, stage)
        guide = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        (stage / "README.md").write_bytes(guide.encode("utf-8"))
        summary["check"] = check(executable, stage)
        combo = summary["profiles"][COMBO]
        if combo["shards"] and cutoff(combo["validity"], datetime.now(timezone.utc)):
            raise ValueError("threat profile expired during generation; rebuild without it")
        (stage / "manifest.json").write_bytes(encode(summary))
        ledger = []
        for entry in sorted(stage.rglob("*"), key=lambda file: file.relative_to(stage).as_posix()):
            if entry.is_file():
                ledger.append(f"{digest(entry.read_bytes())}  {entry.relative_to(stage).as_posix()}\n")
        (stage / "SHA256SUMS").write_bytes("".join(ledger).encode())
        require(not output.exists() and not output.is_symlink(), "output now exists")
        stage.rename(output)
    return {"tag": snapshot.refs["canonical"], "ad_exceptions": summary["ad_exceptions"],
            "combo": "expired" if not combo["shards"] else "available", **summary["check"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", required=True, type=Path)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--extensions", required=True, type=Path)
    parser.add_argument("--xray", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    try:
        snapshot = Snapshot(args.release, args.extensions, release_sha256=args.sha256)
        print(json.dumps(build(snapshot, args.out.absolute(), args.xray.resolve(strict=True)), sort_keys=True))
    except (ValueError, TypeError, IndexError, KeyError, OSError) as exc:
        sys.exit(f"Xray projection refused: {exc}")


if __name__ == "__main__":
    main()

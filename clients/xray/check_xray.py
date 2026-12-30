"""Test each generated ad fragment in isolation with Xray. No listener or traffic."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile


TAG = "SELECT_OUTBOUND"
LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")


def unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def fragment(path):
    doc = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
    # Accept exactly the shape of one generated domain shard. Rebuilding the
    # expected object also checks the tag before Xray sees a usable outbound.
    try:
        domains = doc["routing"]["rules"][0]["domain"]
    except (IndexError, KeyError, TypeError) as exc:
        raise ValueError("missing domain rule") from exc
    rule = {"type": "field", "domain": domains, "outboundTag": TAG}
    if doc != {"routing": {"rules": [rule]}} or not isinstance(domains, list) or not domains:
        raise ValueError("expected one nonempty SELECT_OUTBOUND domain rule")
    regexps = 0
    for pos, term in enumerate(domains, start=1):
        if not isinstance(term, str):
            raise ValueError(f"non-string matcher at {pos}")
        kind, _, value = term.partition(":")
        if kind == "regexp" and value and value.isprintable() and value.strip() == value:
            # Use Xray's regex dialect, not Python's.
            regexps += 1
        elif not (kind in ("domain", "full") and len(value) <= 253 and "." in value
                  and not value.rsplit(".", 1)[-1].isdigit()
                  and all(LABEL.fullmatch(part) for part in value.split("."))):
            raise ValueError(f"invalid domain matcher at {pos}")
    if len(set(domains)) != len(domains):
        raise ValueError("duplicate domain matcher")
    return doc, len(domains), regexps


def test_config(executable, scratch, doc):
    config = {"outbounds": [{"protocol": "blackhole", "tag": TAG}], "routing": doc["routing"]}
    # Ignore inherited Xray config directories and never read from a URL.
    env = {k: v for k, v in os.environ.items() if k.upper() == "SYSTEMROOT"}
    proc = subprocess.run([str(executable), "run", "-test", "-c", "stdin:"],
                          input=json.dumps(config, separators=(",", ":")).encode(),
                          cwd=scratch, env=env, capture_output=True, timeout=90)
    log = (proc.stdout + b"\n" + proc.stderr).decode("utf-8", "replace")
    banner = re.search(r"^Xray (\d+\.\d+\.\d+) ", log, re.MULTILINE)
    if proc.returncode or not banner or "Configuration OK." not in log.splitlines():
        raise ValueError(f"Xray test failed (exit {proc.returncode}): {log.strip()[-400:]}")
    return banner.group(1)


def check(executable: Path, output: Path) -> dict:
    """Check all supplied shards. The generator verifies the expected inventory."""
    executable = executable.resolve(strict=True)
    folder = output / "v2ray-routing"
    if not folder.is_dir() or folder.is_symlink() or folder.is_junction():
        raise ValueError("expected v2ray-routing directory")
    paths = sorted(folder.glob("*.json"))
    if not paths:
        raise ValueError("no Xray fragments")
    entries = regexp = regexp_files = 0
    version = None
    with tempfile.TemporaryDirectory() as scratch:
        for path in paths:
            try:
                if not path.is_file() or path.is_symlink():
                    raise ValueError("expected a regular fragment")
                doc, count, patterns = fragment(path)
                actual = test_config(executable, scratch, doc)
                if version and version != actual:
                    raise ValueError("Xray version changed between shards")
                version = actual
                entries += count
                regexp += patterns
                regexp_files += int(patterns > 0)
            except (ValueError, OSError, subprocess.SubprocessError) as exc:
                raise ValueError(f"{path.name}: {exc}") from exc
    return {"files": len(paths), "entries": entries, "regexp": regexp,
            "regexp_files": regexp_files, "version": version}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--xray", type=Path, required=True)
    cli.add_argument("--dir", type=Path, required=True)
    args = cli.parse_args()
    try:
        print(json.dumps(check(args.xray, args.dir), sort_keys=True))
    except (OSError, ValueError) as exc:
        cli.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()

"""Verify and archive a feed snapshot before advancing its fast-forward-only branch."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from feeds import REPO, digest, read


def run(*args, **kwargs):
    return subprocess.check_output(args, text=True, encoding="utf-8", **kwargs).strip()


def verify(folder, allowed_extra=()):
    expected = {}
    for line in (folder / "SHA256SUMS").read_text().splitlines():
        checksum, name = line.split("  ")
        if (name in expected or not re.fullmatch(r"[A-Za-z0-9_.\-/]+", name)
            or any(s in (".", "..", "") for s in name.split("/"))
            or not re.fullmatch(r"[0-9a-f]{64}", checksum)):
            raise ValueError("Invalid checksum manifest")
        expected[name] = checksum
    found = {f.relative_to(folder).as_posix() for f in folder.rglob("*") if f.is_file()}
    if found != set(expected) | {"SHA256SUMS", *allowed_extra}:
        raise ValueError("Incomplete or unexpected output set")
    for name, value in expected.items():
        if digest(folder / name) != value:
            raise ValueError("Checksum failed: " + name)
    return {**expected, "SHA256SUMS": digest(folder / "SHA256SUMS")}


def release_info(tag):
    response = subprocess.run(["gh", "release", "view", tag, "--repo", REPO, "--json",
                               "isDraft,isPrerelease,assets,tagName"], capture_output=True, text=True)
    if response.returncode:
        if "not found" in response.stderr.lower() or "404" in response.stderr:
            return None
        raise RuntimeError(response.stderr.strip())
    return json.loads(response.stdout)


def archive(tag, folder, hashes):
    info = release_info(tag)
    if info is None:
        run("gh", "release", "create", tag, "--repo", REPO, "--verify-tag", "--draft", "--prerelease",
            "--latest=false", "--title", tag, "--notes", "Developer data and client feeds. Source hashes and attributions are included. IP Geolocation by [DB-IP](https://db-ip.com).")
        info = release_info(tag)
    if not info or not info["isPrerelease"] or info["tagName"] != tag:
        raise ValueError("Unexpected developer release state")
    expected = {name: "sha256:" + checksum for name, checksum in hashes.items()}
    if info["isDraft"]:
        run("gh", "release", "upload", tag, *(str(folder / n) for n in hashes), "--repo", REPO, "--clobber")
        info = release_info(tag)
    if not info or {x["name"]: x["digest"] for x in info["assets"]} != expected:
        raise ValueError("Developer assets failed remote checksum verification")
    if info["isDraft"]:
        run("gh", "release", "edit", tag, "--repo", REPO, "--draft=false", "--prerelease", "--latest=false")
    info = release_info(tag)
    if (not info or info["isDraft"] or not info["isPrerelease"]
        or {x["name"]: x["digest"] for x in info["assets"]} != expected):
        raise ValueError("Incomplete public developer snapshot")


def latest():
    return run("gh", "api", f"repos/{REPO}/releases/latest", "--jq", ".tag_name")


def remote_ref(ref):
    line = run("git", "ls-remote", "--refs", "origin", ref)
    return line.split()[0] if line else ""


def publish(out, publish_archive=archive, current_source=latest, *, stage_only=False):
    clients, bulk = out.resolve() / "clients", out.resolve() / "data"
    client_hashes = verify(clients, ("index.json",))
    hashes = verify(bulk)
    index = read(clients / "index.json")
    tag, source = index["feed_tag"], index["canonical_tag"]
    version = hashlib.sha256((client_hashes["SHA256SUMS"] + hashes["SHA256SUMS"]).encode()).hexdigest()[:16]
    if (not re.fullmatch(r"rules-[0-9]{12}-[0-9a-f]{12}", source) or tag != "feeds-v1-" + source[6:] + "-" + version
        or index["client_checksums_sha256"] != client_hashes["SHA256SUMS"] or index["data_checksums_sha256"] != hashes["SHA256SUMS"]):
        raise ValueError("Developer pointer failed verification")
    if not stage_only and current_source() != source:
        raise ValueError("Newer canonical rules are available; keeping current feeds")
    publish_tree("feeds", tag, clients, bulk, hashes, publish_archive,
                 lambda: current_source() == source, stage_only=stage_only)


def publish_tree(branch, tag, clients, bulk, hashes, publish_archive, current, *, stage_only=False):
    if branch not in ("feeds","extensions") or not tag.startswith(branch+"-v1-"):
        raise ValueError("Untrusted distribution target")
    headref, tagref = "refs/heads/"+branch, "refs/tags/" + tag
    parent, tagged = remote_ref(headref), remote_ref(tagref)
    with tempfile.TemporaryDirectory() as temp:
        # Build a fresh tree with an isolated index, so removals never touch the
        # source checkout and a stale subscription cannot survive an update.
        git_dir = run("git", "rev-parse", "--absolute-git-dir")
        env = {**os.environ, "GIT_INDEX_FILE": str(Path(temp) / "index")}
        def tree_command(*args):
            return run("git", "-c", "core.autocrlf=false", "--git-dir", git_dir, "--work-tree", str(clients),
                       *args, cwd=clients, env=env)
        tree_command("read-tree", "--empty")
        tree_command("add", "-f", "-A", "--", ".")
        tree = tree_command("write-tree")
    if parent:
        run("git", "fetch", "--no-tags", "--depth=1", "origin", headref)
    if tagged:
        run("git", "fetch", "--no-tags", "--depth=2", "origin", tagref)
        if run("git", "rev-parse", tagged + "^{tree}") != tree:
            raise ValueError("Immutable client tag conflict")
        commit = tagged
    else:
        args = ["-p", parent] if parent else []
        commit = run("git", "commit-tree", tree, *args, "-m", "Publish " + tag)
        run("git", "push", "origin", f"{commit}:{tagref}")
    publish_archive(tag, bulk, hashes)
    if stage_only:
        print("Verified immutable client archive without moving feeds:",tag)
        return
    if not current():
        raise ValueError("Upstream advanced during publish; retained current feeds")
    if not parent or run("git", "rev-parse", parent + "^{tree}") != tree:
        if parent and tagged:
            # A previously published pin can be an ancestor or a sibling after
            # an interrupted update. Append its verified tree to today's head
            # while preserving the original tag and the full stable history.
            commit = run("git", "commit-tree", tree, "-p", parent, "-m", "Select verified " + tag)
        run("git", "push", "origin", f"{commit}:{headref}")
    print("Verified developer snapshot and", branch, "branch:", tag)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    publish(parser.parse_args().output)

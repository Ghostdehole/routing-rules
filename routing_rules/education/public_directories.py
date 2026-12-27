"""Refresh exact public university homepage and library links from two reviewed directories."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from http.client import HTTPException
import json
from pathlib import Path
import re
import unicodedata
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit

from routing_rules.education.directory import valid_host, write_snapshot
from routing_rules.education.http import open_publisher

ROOT = Path(__file__).resolve().parents[2]
SECTIONS = {"official": "教育部直属高等学校", "library": "国内在线图书馆"}
# Only fetch the reviewed HTTPS targets. The old PKU path now redirects to
# plaintext on a private address, so it is accepted solely as past evidence.
SOURCES = {
    "official": "https://hudong.moe.gov.cn/jyb_zzjg/moe_347/",
    "library": "https://www.lib.pku.edu.cn/lffw/jzg/gyfw/74b8e6e7d6c74e2780c4eb7c8a79fb4a.htm",
}
LEGACY_LIBRARY = "https://www.lib.pku.edu.cn/portal/cn/changyonglianjie"
END_SECTIONS = {"国外在线图书馆", "台港澳地区图书馆", "国外大学", "图书馆相关协会"}
LIMIT = 2_000_000


def key(value):
    return "".join(unicodedata.normalize("NFKC", value).split())


def campus(host):
    return ".".join(host.split(".")[-3:])


def school_host(href):
    if not isinstance(href, str) or any(char.isspace() or char == "\\" for char in href):
        return None
    try:
        url = urlsplit(href)
        host = (url.hostname or "").lower()
        if url.scheme not in ("http", "https") or url.netloc.lower() != host:
            return None  # Requires an absolute URL without credentials or an explicit port.
    except ValueError:
        return None
    return host if valid_host(host) and host.endswith(".edu.cn") and len(host.split(".")) >= 3 else None


def library_host(host):
    return any(label.startswith("lib") or label == "tushuguan" for label in host.split(".")[:-3])


class Links(HTMLParser):
    """Read link text and href together in the directory's mainland section."""
    def __init__(self, kind):
        super().__init__()
        self.kind = kind
        self.inside = self.started = self.finished = False
        self.skip = None
        self.anchor = None
        self.pairs = []

    def handle_starttag(self, tag, attrs):
        if self.skip:
            return
        if tag in {"head", "script", "style", "nav", "footer"}:
            self.skip = tag
        elif tag == "a":
            self.anchor = (dict(attrs).get("href"), [])

    def handle_data(self, text):
        if self.skip:
            return
        if self.anchor is not None:
            self.anchor[1].append(text)
        elif key(text) == SECTIONS[self.kind] and not self.finished:
            self.started = self.inside = True
        elif self.inside and self.kind == "library" and key(text) in END_SECTIONS:
            self.inside, self.finished = False, True

    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip:
                self.skip = None
        elif tag == "a" and self.anchor is not None:
            if self.inside:
                href, parts = self.anchor
                self.pairs.append((key("".join(parts)), href))
            self.anchor = None


def school_names(roster):
    counts = Counter(key(row["name"]) for row in roster)
    return {key(row["name"]): row["name"] for row in roster if counts[key(row["name"])] == 1}


def directory_facts(sources, roster):
    """Revalidate dated snapshots on use, including when no refresh ran."""
    if set(sources) != set(SECTIONS):
        raise ValueError("Unexpected set of primary school directories")
    names, owners, facts = school_names(roster), {}, {}
    for kind, src in sources.items():
        legacy = kind == "library" and src["source"] == LEGACY_LIBRARY
        if (not legacy and src["source"] != SOURCES[kind]) or not src["entries"]:
            raise ValueError("Invalid public directory provenance")
        date.fromisoformat(src["checked"])
        facts[kind] = {}
        for name, host in src["entries"].items():
            label = key(name)
            if (names.get(label) != name or not valid_host(host) or not host.endswith(".edu.cn")
                    or (kind == "library" and not library_host(host))
                    or owners.setdefault(campus(host), name) != name):
                raise ValueError("Invalid public directory school or host")
            facts[kind][label] = {"domain": host, "source": src["source"], "checked": src["checked"]}
    return facts


def extract(data, kind, names, known, old):
    try:
        page = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        page = data.decode("gb18030")
    parser = Links(kind)
    parser.feed(page)
    parser.close()
    if not parser.started or (kind == "library" and not parser.finished):
        if re.search(r"captcha|just a moment|acw_sc__|__jsl_clearance|challenge-platform|人机验证|安全验证|访问过于频繁", page, re.I):
            raise ConnectionError("publisher returned an access challenge")
        raise ValueError(f"{kind} page is missing reviewed directory section boundaries")
    entries = {}
    roots = {zone: name for name, zones in known.items() for zone in zones}
    for label, href in parser.pairs:
        if kind == "library":
            if not label.endswith("图书馆"):
                continue
            label = label.removesuffix("图书馆")
        name = names.get(label)
        if not name:
            continue
        host = school_host(href)
        if not host or (kind == "library" and not library_host(host)):
            # University's root/homepage, IP address or shared external provider is not
            # evidence of a dedicated library domain.
            if name in old:
                raise ValueError(f"{kind} changed a reviewed link to an unsupported address")
            continue
        zone = campus(host)
        if name in known and zone not in known[name]:
            raise ValueError(f"{kind} changed a university's reviewed domain; review required")
        if name not in known and kind == "library":
            continue  # A new library host needs an independently identified campus domain.
        if zone in roots and roots[zone] != name:
            raise ValueError(f"{kind} appears to assign a shared host/domain to different universities")
        if name in entries and entries[name] != host:
            raise ValueError(f"{kind} contains conflicting links for one institution")
        roots[zone] = name
        entries[name] = host
    changed = set(old.items()) ^ set(entries.items())
    if len(changed) > max(4, len(old) // 5) or len(entries) < max(1, len(old) * 9 // 10):
        raise ValueError(f"Excessive {kind} directory drift; review required")
    return entries


def fetch(url):
    if url not in SOURCES.values():
        raise ValueError("Unreviewed public directory URL")
    with open_publisher(url) as response:
        source, final = urlsplit(url), urlsplit(response.geturl())
        allowed = {source.hostname}
        if source.hostname == "hudong.moe.gov.cn":
            allowed.add("www.moe.gov.cn")
        if final.scheme != "https" or final.netloc not in allowed or source.path.rstrip("/") != final.path.rstrip("/"):
            raise ValueError("Unexpected redirect from official directory")
        data = response.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("Public directory exceeds expected size")
    return data


def refresh(seed, previous, roster, today, getter=fetch):
    names = school_names(roster)
    if set(previous) != set(SECTIONS):
        raise ValueError("Invalid previous public directory list")
    baseline = {}
    known = defaultdict(set)
    for kind in SECTIONS:
        old = previous[kind]
        legacy = kind == "library" and old["source"] == LEGACY_LIBRARY
        if (seed[kind]["source"] != SOURCES[kind]
                or (old["source"] != SOURCES[kind] and not legacy)
                or date.fromisoformat(old["checked"]) > today):
            raise ValueError("Invalid previous public directory provenance")
        if not isinstance(old["entries"], dict) or not old["entries"]:
            raise ValueError("Empty previous public directory")
        baseline[kind] = old
        for name, host in old["entries"].items():
            if names.get(key(name)) != name or not valid_host(host) or not host.endswith(".edu.cn"):
                raise ValueError("Invalid previous public school host")
            known[name].add(campus(host))
    result = {}
    with ThreadPoolExecutor(max_workers=2) as pool:
        downloads = {kind: pool.submit(getter, SOURCES[kind]) for kind in SECTIONS}
        for kind, download in downloads.items():
            old = baseline[kind]
            try:
                entries = extract(download.result(), kind, names, known, old["entries"])
            except HTTPError as error:
                if error.code not in {403, 408, 429} and error.code < 500:
                    raise
                print(f"::warning::{kind} directory HTTP {error.code}; retaining snapshot checked {old['checked']}")
                result[kind] = old
                continue
            except (URLError, OSError, HTTPException) as error:
                print(f"::warning::{kind} directory unavailable ({type(error).__name__}); retaining snapshot checked {old['checked']}")
                result[kind] = old
                continue
            result[kind] = {"source": SOURCES[kind], "checked": today.isoformat(), "entries": entries}
            for name, host in entries.items():
                known[name].add(campus(host))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", required=True)
    parser.parse_args()
    seed = json.loads((ROOT / "universities/public-directories.json").read_text(encoding="utf-8"))
    last = ROOT / "previous-universities.json"
    previous = json.loads(last.read_text(encoding="utf-8")).get("public_directories", seed) if last.exists() else seed
    roster = json.loads((ROOT / "universities/roster.json").read_text(encoding="utf-8"))
    today = datetime.now(timezone(timedelta(hours=8))).date()
    result = refresh(seed, previous, roster, today)
    write_snapshot(ROOT / ".cache/university-public-directories.json", result)
    print("Verified public directory entries: " + ", ".join(f"{k}={len(v['entries'])}" for k, v in result.items()))


if __name__ == "__main__":
    main()

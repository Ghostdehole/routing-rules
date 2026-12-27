"""Read-only drift report for the two national public service navigation pages.

Never request a discovered link or a URL supplied by a data file. Unavailable
sources cannot establish removals. Only a human review may update the snapshot.
"""
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
from http.client import HTTPException
import re
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


PAGES = {
    "department-nav": "https://gjzwfw.www.gov.cn/col/col610/index.html",
    "region-nav": "https://gjzwfw.www.gov.cn/col/col611/index.html",
}
SECTIONS = {"department-nav": "nav_Apply_con_bw", "region-nav": "nav_Apply_con_df"}
LIMIT = 256 * 1024
WINDOW_HOST = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.gjzwfw\.gov\.cn")


def service_source(snapshot, row):
    """Only a matching first citation establishes a national platform service."""
    source = row["kind"] + "-nav"
    citations = row["sources"]
    if (source not in PAGES or not isinstance(citations, list) or not citations
            or citations[0] != source or any(key in PAGES for key in citations[1:])
            or snapshot["sources"].get(source) != PAGES[source]
            or not isinstance(row["host"], str) or not WINDOW_HOST.fullmatch(row["host"])):
        raise ValueError("Invalid public service directory entry: " + row["id"])
    return PAGES[source]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise URLError("directory redirect refused")


def _read(source):
    req = Request(PAGES[source], headers={"User-Agent": "routing-rules/1 public-directory"})
    with build_opener(NoRedirect()).open(req, timeout=10) as response:
        if response.status != 200 or response.geturl() != PAGES[source]:
            raise ValueError("unexpected response")
        if response.headers.get_content_type() != "text/html":
            raise ValueError("expected HTML")
        data = response.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError("directory exceeds limit")
        return data


def _homepage(href):
    # The HTTPS nav pages also *list* historical HTTP links. Only read the
    # exact host, never request it or promote a new host to a rule.
    if not isinstance(href, str) or re.search(r"[\s\x00-\x1f\\?#]", href):
        raise ValueError("unexpected navigation link")
    url = urlsplit(href)
    host = url.hostname or ""
    if (url.scheme not in {"http", "https"} or url.netloc.lower() != host
            or url.path not in {"", "/"} or not WINDOW_HOST.fullmatch(host)):
        raise ValueError("unreviewed destination format")
    return host


class Navigation(HTMLParser):
    """Only the reviewed list. The regional cross-province section is separate."""
    def __init__(self, source):
        super().__init__()
        self.section = SECTIONS[source]
        self.depth = 0
        self.excluded_depth = 0
        self.finished = False
        self.anchor = None
        self.entries = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "div":
            classes = (attrs.get("class") or "").split()
            if self.depth:
                self.depth += 1
                if "nav_Apply_con_dfzq" in classes and not self.excluded_depth:
                    self.excluded_depth = self.depth
            elif self.section in classes and "nav_Apply_con_dfzq" not in classes:
                if self.finished:
                    raise ValueError("ambiguous navigation section")
                self.depth = 1
        if self.depth and not self.excluded_depth and tag == "a":
            if self.anchor is not None:
                raise ValueError("nested link")
            self.anchor = (_homepage(attrs.get("href")), [])

    def handle_data(self, text):
        if self.anchor is not None and not self.excluded_depth:
            self.anchor[1].append(text)

    def handle_endtag(self, tag):
        if tag == "div" and self.depth:
            if self.depth == self.excluded_depth:
                self.excluded_depth = 0
            self.depth -= 1
            if not self.depth:
                self.finished = True
        if self.anchor is not None and not self.excluded_depth and tag == "a":
            host, parts = self.anchor
            name = "".join("".join(parts).split())
            if not re.fullmatch(r"[\u3400-\u9fff（）()·]{2,64}", name) or name in self.entries:
                raise ValueError("invalid or duplicate window label")
            self.entries[name] = host
            self.anchor = None


def _compare(source, data, expected):
    parser = Navigation(source)
    parser.feed(data.decode("utf-8-sig"))
    parser.close()
    actual = parser.entries
    common = actual.keys() & expected.keys()
    # A truncated page, challenge or unrelated template must never look
    # like a list of deleted public services.
    if (not parser.finished or parser.anchor is not None or not expected
            or len(common) * 2 < len(expected) or len(actual) > len(expected) * 2):
        raise ValueError("incomplete or unrecognized public directory")
    added = {k: actual[k] for k in sorted(actual.keys() - expected.keys())}
    removed = {k: expected[k] for k in sorted(expected.keys() - actual.keys())}
    changed = {k: {"from": expected[k], "to": actual[k]}
               for k in sorted(common) if actual[k] != expected[k]}
    return {
        "status": "changed" if added or removed or changed else "ok",
        "sha256": sha256(data).hexdigest(), "observed": len(actual),
        "unchanged": len(common) - len(changed),
        "added": added, "removed": removed, "changed": changed,
    }


def observe(windows: dict) -> dict:
    """Compare the hand-reviewed snapshot. A missing source stays unverified."""
    sources = {}
    for source, url in PAGES.items():
        expected = {row["name"]: row["host"] for row in windows["windows"]
                    if row["scope"] == "service" and source in row["sources"]}
        result = {"url": url, "expected": len(expected)}
        try:
            if windows["sources"].get(source) != url:
                raise ValueError("snapshot source mismatch")
            result.update(_compare(source, _read(source), expected))
        except (OSError, HTTPException, ValueError, AssertionError) as exc:
            # Never print raw network errors (redirect locations, local paths).
            result.update(status="unavailable", reason=type(exc).__name__,
                          observed=None, unchanged=None, added={}, removed={}, changed={})
        sources[source] = result
    statuses = {r["status"] for r in sources.values()}
    return {
        "status": "unavailable" if "unavailable" in statuses else
                  "changed" if "changed" in statuses else "ok",
        "baseline_as_of": windows["as_of"],
        "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sources": sources,
    }

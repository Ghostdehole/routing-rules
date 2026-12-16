"""Verify the reviewed MOE roster offline, or check the ministry for changes."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from hashlib import sha256
from html.parser import HTMLParser
from http.client import HTTPException
import json
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from routing_rules.education.http import open_publisher

ROOT = Path(__file__).resolve().parents[2] / "universities"
TITLES = {"regular": "全国普通高等学校名单", "adult": "全国成人高等学校名单"}
MAGIC = bytes.fromhex("d0cf11e0a1b11ae1")
LIMIT = 8 * 1024 * 1024


def encode(rows):
    # Hash data, independent of JSON indentation and platform line endings.
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()


def text_cell(value):
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def parse_xls(data, kind, as_of):
    import xlrd  # Only required for the network or explicit reproduction check.

    if not data.startswith(MAGIC):
        raise ValueError("Expected the ministry's XLS workbook")
    sheet = xlrd.open_workbook(file_contents=data).sheet_by_index(0)
    published = date.fromisoformat(as_of)
    expected_title = f"{TITLES[kind]}（截至{published.year}年{published.month}月{published.day}日）"
    if "".join(sheet.cell_value(1, 0).split()) != expected_title:
        raise ValueError(f"Unexpected title or issue date in {kind} workbook")
    head = [text_cell(x) for x in sheet.row_values(2)]
    if head[:4] != ["序号", "学校名称", "学校标识码", "主管部门"]:
        raise ValueError(f"Unexpected headers in {kind} workbook")
    if kind == "regular" and head[4:6] != ["所在地", "办学层次"]:
        raise ValueError("Unexpected location or level column")
    records, province_counts = [], {}
    province = None
    for row_id in range(3, sheet.nrows):
        row = [text_cell(x) for x in sheet.row_values(row_id)]
        if not any(row):
            continue
        if not row[2]:
            grouped = re.fullmatch(r"(.+?)[（(](\d+)所[）)]", row[0])
            if not grouped or any(row[1:]):
                raise ValueError(f"Unexpected group header on row {row_id + 1}")
            province, count = grouped.groups()
            # Some early copies mislabel Guangxi's header. School rows match.
            if province == "广西回族自治区":
                province = "广西壮族自治区"
            if province in province_counts:
                raise ValueError(f"Repeated province header: {province}")
            province_counts[province] = int(count)
            continue
        if not province or row[0] != str(len(records) + 1):
            raise ValueError(f"Unexpected sequence number on row {row_id + 1}")
        record = dict(code=row[2], name=row[1], province=province, type=kind)
        if kind == "regular":
            record.update(location=row[4], level=row[5])
        records.append(record)
    if Counter(x["province"] for x in records) != province_counts:
        raise ValueError(f"Province header totals disagree with {kind} school rows")
    return sorted(records, key=lambda x: x["code"])


def validate(rows, source):
    if len(rows) != source["total"]:
        raise ValueError("Roster length differs from ministry total")
    codes = [r["code"] for r in rows]
    if codes != sorted(set(codes)) or not all(re.fullmatch(r"[0-9]{10}", c) for c in codes):
        raise ValueError("School identifiers must be unique sorted ten-digit strings")
    for row in rows:
        if not row["name"].strip() or not row["province"].strip() or row["type"] not in TITLES:
            raise ValueError(f"Invalid school record {row['code']}")
    for kind in TITLES:
        subset = [r for r in rows if r["type"] == kind]
        file = source["documents"][kind]
        if len(subset) != file["count"] or sha256(encode(subset)).hexdigest() != file["records_sha256"]:
            raise ValueError(f"Reviewed {kind} roster digest or total does not match")
    levels = Counter(row["level"] for row in rows if row["type"] == "regular")
    if levels != source["regular_levels"]:
        raise ValueError("Undergraduate/vocational totals differ from ministry figures")


class Announcements(HTMLParser):
    """Collect article dates from links in the ministry's publication index."""
    def __init__(self):
        super().__init__()
        self.href = None
        self.label = []
        self.dates = []
        self.pages = set()

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.href = dict(attrs).get("href")
            self.label = []

    def handle_data(self, data):
        if self.href:
            self.label.append(data.strip())

    def handle_endtag(self, tag):
        if tag == "a" and self.href:
            match = re.search(r"(?:^|/)t(\d{8})_\d+\.html(?:[#?].*)?$", self.href)
            if match and "全国高等学校名单" in "".join(self.label):
                self.dates.append(match[1])
                self.pages.add(urlsplit(self.href).path.rsplit("/", 1)[-1])
            self.href = None


def read_remote(url):
    with open_publisher(url) as response:
        data = response.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("Roster source exceeds size limit")
    return data


def check_index(data, source):
    try:
        page = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        page = data.decode("gb18030")
    links = Announcements()
    links.feed(page)
    if (not links.dates or max(links.dates) != source["published"].replace("-", "")
            or source["announcement"].rsplit("/", 1)[-1] not in links.pages):
        raise ValueError("Ministry roster index differs from the reviewed edition; inspect before publishing")


def official_download(key, urls, fetch):
    """Retry an approved ministry route on transport errors only. Never substitute bad data."""
    base = "/jyb_xxgk/s5743/s5744/"
    for url in urls:
        address = urlsplit(url)
        if (address.scheme != "https" or address.netloc not in {"www.moe.gov.cn", "hudong.moe.gov.cn"}
                or address.query or address.fragment or not address.path.startswith(base)
                or (key == "index" and address.path not in {base, base + "A03/"})
                or (key != "index" and (address.path != urlsplit(urls[0]).path
                                       or not re.fullmatch(base + r"[0-9]{6}/W[0-9]+\.xls", address.path)))):
            raise ValueError("Unexpected ministry URL for " + key)
    for url in urls:
        try:
            return url, fetch(url)
        except HTTPError as error:
            if error.code not in (403, 408, 429) and error.code < 500:
                raise ValueError(f"Ministry {key} endpoint returned HTTP {error.code}; review source") from error
        except (URLError, OSError, HTTPException):
            pass
    return None, None


def verify_remote(source, strict=False, fetch=read_remote):
    # Independently check each official file even if the announcement site is down.
    urls = {"index": (source["index"], source["index_alternate"])}
    urls.update({kind: (doc["url"], doc["alternate"]) for kind, doc in source["documents"].items()})
    missing = []
    with ThreadPoolExecutor(max_workers=len(urls)) as pool:
        futures = {key: pool.submit(official_download, key, paths, fetch) for key, paths in urls.items()}
        for key, future in futures.items():
            url, data = future.result()
            if url is None:
                missing.append(key)
                continue
            if key == "index":
                check_index(data, source)
                print(f"Verified ministry announcement index at {url}")
                continue
            doc = source["documents"][key]
            if sha256(data).hexdigest() not in {x["sha256"] for x in doc["checked_copies"]}:
                records = parse_xls(data, key, source["as_of"])
                if sha256(encode(records)).hexdigest() != doc["records_sha256"]:
                    raise ValueError(f"Official {key} school rows differ from reviewed roster")
            print(f"Verified ministry {key} workbook at {url} ({doc['count']} records)")
    if missing:
        message = "Ministry source unavailable (" + ", ".join(missing) + "); using the verified roster dated " + source["as_of"]
        if strict:
            raise RuntimeError(message)
        print("::warning::" + message)
    else:
        print("Ministry index and both official attachments agree with the reviewed roster.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-source", action="store_true", help="check official index and XLS documents")
    parser.add_argument("--strict-source", action="store_true", help="also fail when official hosts are unreachable")
    parser.add_argument("--workbooks", nargs=2, type=Path, metavar=("REGULAR_XLS", "ADULT_XLS"),
                        help="reproduce and compare the roster from two local source files (xlrd==2.0.2)")
    args = parser.parse_args()
    source = json.loads((ROOT / "roster-source.json").read_text(encoding="utf-8"))
    rows = json.loads((ROOT / "roster.json").read_text(encoding="utf-8"))
    validate(rows, source)
    if args.workbooks:
        records = []
        for kind, path in zip(("regular", "adult"), args.workbooks):
            records.extend(parse_xls(path.read_bytes(), kind, source["as_of"]))
        validate(sorted(records, key=lambda r: r["code"]), source)
    if args.check_source or args.strict_source:
        verify_remote(source, strict=args.strict_source)
    print(f"Verified {len(rows)} institution records dated {source['as_of']}.")


if __name__ == "__main__":
    main()

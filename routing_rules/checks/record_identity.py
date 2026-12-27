"""Cross-check normalized JSONL against its source, one contiguous group at a time."""
import gzip
import json
from itertools import groupby
from operator import itemgetter

from routing_rules.clients.feeds import CURATED, KINDS, compact, curated_rows, ip_key, read
from routing_rules.core.geo import cidrs, domain_records, tags


_LITERAL = {"full": "domain", "domain": "domain_suffix", "keyword": "domain_keyword",
            "regexp": "domain_regex"}


def _unique_object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key in normalized record")
    return obj


def _rows(path, names):
    fields = {"source", "group", "kind", "value"}
    kinds = KINDS if names else ("ipv4", "ipv6")
    decoder = json.JSONDecoder(object_pairs_hook=_unique_object)
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            row = decoder.decode(line)
            if (not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k] for k in fields)
                    or row["kind"] not in kinds or len(row) != len(fields) + int(names)
                    or names and not isinstance(row.get("attributes"), list)):
                raise ValueError(f"Invalid normalized record in {path.name} at line {number}")
            yield row


def _sources(canonical, bulk, names):
    """Keep the wire data as views. Only materialize a DAT label when its rows arrive."""
    dat = "geosite.dat" if names else "geoip.dat"
    sources = {(dat, group): body for group, body in tags((canonical / dat).read_bytes()).items()}
    for group in (*CURATED, "cn-bgp-agreement", "gov-direct"):
        source = group + ".json"
        root = canonical if group in CURATED else bulk
        terms = {(k, v) for k, v in curated_rows(read(root / source)) if (k in KINDS) == names}
        if terms:
            sources[source, group] = terms
    seen = set()
    for source in ("policy.json", "catalog.json"):
        for rule in read(canonical / source):
            group = rule["id"]
            if group in seen:
                raise ValueError("Duplicate platform ID: " + group)
            seen.add(group)
            # Selector references have their own source rows. Only the literal
            # expressions belong to the platform in the normalized archives.
            if names:
                terms = set()
                for expr in rule["domains"]:
                    prefix, value = expr.split(":", 1)
                    if prefix in _LITERAL:
                        terms.add((_LITERAL[prefix], value))
                    elif prefix not in ("geosite", "rule-set"):
                        raise ValueError("Unknown domain expression in " + group)
            else:
                terms = {ip_key(expr.removeprefix("cidr:")) for expr in rule["ips"]
                         if not expr.startswith("geoip:")}
            if terms:
                sources[source, group] = terms
    return sources


def _check_group(source, group, reference, rows):
    attributes = {}
    if source == "geosite.dat":
        pending = set()
        for kind, value, attrs in domain_records(reference):
            term = KINDS[kind], value
            pending.add(term)
            if attrs:
                attributes.setdefault(term, set()).update(compact(attr) for attr in attrs)
    elif source == "geoip.dat":
        pending = {("ipv4" if n.version == 4 else "ipv6", str(n)) for n in cidrs(reference)}
    else:
        pending = reference
    for row in rows:
        term = row["kind"], row["value"]
        if term not in pending:
            raise ValueError(f"Unexpected or duplicate normalized matcher in {source}/{group}: {term}")
        pending.remove(term)
        # Python considers False == 0. Canonical JSON also distinguishes a
        # missing scalar from a typed zero, and preserves the attribute key.
        if row.get("attributes") or term in attributes:
            actual = [compact(attr) for attr in row["attributes"]]
            if actual != sorted(attributes.get(term, ())):
                raise ValueError(f"Normalized attributes differ in {source}/{group}: {term}")
        yield row
    if pending:
        raise ValueError(f"Missing {len(pending)} normalized matchers in {source}/{group}")


def verified_rows(path, canonical=None):
    """Check every member before yielding it. Without the DATs only check the schema."""
    names = path.name == "domains.jsonl.gz"
    rows = _rows(path, names)
    if canonical is None:
        yield from rows
        return
    remaining = _sources(canonical, path.parent, names)
    for key, chunk in groupby(rows, itemgetter("source", "group")):
        if key not in remaining:
            raise ValueError(f"Unexpected or repeated normalized group in {path.name}: {key}")
        yield from _check_group(*key, remaining.pop(key), chunk)
    if remaining:
        raise ValueError(f"Missing normalized source group in {path.name}: {next(iter(remaining))}")

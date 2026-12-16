"""Check reviewed exact public university homepages. A live response can withdraw, never invent, a vote."""
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from hashlib import sha256
from http.client import HTTPException
import json
from pathlib import Path
import re
import time
from urllib.parse import quote, urlsplit

from routing_rules.education.directory import valid_host, write_snapshot
from routing_rules.education.http import open_publisher, retryable
from routing_rules.education.public_directories import key
from routing_rules.education.supplements import DIRECTORY, published_source

ROOT = Path(__file__).resolve().parents[2]
QUERY = """SELECT ?institution ?code ?itemLabel ?homepage WHERE {
?institution wdt:P10472 ?code; wdt:P856 ?homepage; rdfs:label ?itemLabel.
FILTER(LANG(?itemLabel)='zh')
}"""
URL = "https://query.wikidata.org/sparql?format=json&query=" + quote(QUERY, safe="")
LIMIT = 4_000_000
KINDS = {"gx211", "haedu", "wikidata"}


def digest(data):
    return sha256(json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def validate_vote(ref, code, host):
    if set(ref) != {"publisher", "domain", "checked", "source", "sha256"} or ref["domain"] != host:
        raise ValueError("A university directory must attest to the exact same host")
    published_source(ref)
    kind, url = ref["publisher"], ref["source"]
    if (kind not in KINDS
            or (kind == "haedu" and (not code.startswith("41") or url != f"https://{code[-5:]}.gaokao.haedu.cn/"))
            or (kind == "gx211" and not DIRECTORY.fullmatch(url))
            or (kind == "wikidata" and not re.fullmatch(r"https://www\.wikidata\.org/wiki/Q[1-9][0-9]*", url))):
        raise ValueError("Unexpected university directory publisher or institution code")


def check_cross_reference(row, ref):
    h = ref["domain"]
    if (not valid_host(h) or h.startswith(("zs.", "zsw.", "zsb.", "zhaosheng."))
            or not (h.endswith(".cn") and not h.endswith(".gov.cn") and len(h.split(".")) >= 3
                    or re.fullmatch(r"(?:www\.)?[a-z0-9-]+\.(?:com|net|org)", h))):
        raise ValueError("Invalid cross-checked university host")
    publishers = set()
    for vote in ref["references"]:
        validate_vote(vote, row["code"], h)
        if vote["publisher"] in publishers:
            raise ValueError("Duplicated corroboration source")
        publishers.add(vote["publisher"])
    if ref.get("directory"):
        if h not in row.get("homepage_leads", []):
            raise ValueError("Missing university lead for a directory vote")
        publishers.add("lead")
    if len(publishers) < (2 if h.endswith(".cn") else 3):
        raise ValueError("Insufficient independent university listings")


def namespace(host):
    # Only for conflict detection. Never derive or publish a suffix from this function.
    labels = 3 if host.endswith((".edu.cn", ".gov.cn", ".org.cn", ".com.cn", ".net.cn", ".ac.cn")) else 2
    return ".".join(host.split(".")[-labels:])


def wikidata_rows(facts):
    return {c: (v["name"], r["source"], v["domain"]) for c, v in facts["schools"].items()
            for r in v["references"] if r["publisher"] == "wikidata"}


def checked_state(state, facts):
    observed = wikidata_rows(facts)
    if (set(state) != {"checked", "sha256", "reviewed", "withheld"}
            or state["reviewed"] != digest(observed) or not re.fullmatch("[a-f0-9]{64}", state["sha256"])
            or sorted(set(state["withheld"])) != state["withheld"] or set(state["withheld"]) - observed.keys()
            or date.fromisoformat(state["checked"]) < date.fromisoformat(facts["wikidata"]["checked"])):
        raise ValueError("Unrecognized directory review state")
    return state


def baseline(facts):
    return checked_state({**facts["wikidata"], "withheld": [], "reviewed": digest(wikidata_rows(facts))}, facts)


def classify(facts, state, roster, leads):
    if facts["schema"] != 1 or not facts["schools"]:
        raise ValueError("No reviewed university records")
    checked_state(state, facts)
    index = {r["code"]: r for r in roster}
    seen = defaultdict(set)
    for code, lead in leads["schools"].items():
        for host in lead["hosts"]:
            seen[host].add(code)
    for code, v in facts["schools"].items():
        seen[v["domain"]].add(code)
    matched, withheld = {}, set()
    for code, v in facts["schools"].items():
        h, school = v["domain"], index[code]
        if (school["name"] != v["name"] or school["province"] != v["province"]
                or not isinstance(v["uses_lead"], bool) or not v["references"]):
            raise ValueError("Unexpected school identity in reviewed directory")
        ref = {"kind": "combined", "domain": h, "references": v["references"]}
        if v["uses_lead"]:
            ref["directory"] = leads["source"]
        check_cross_reference({"code": code, "homepage_leads": [h]}, ref)
        lead = leads["schools"].get(code, {})
        if (seen[h] != {code} or code in state["withheld"]
                or v["uses_lead"] and (key(lead.get("name", "")) != key(school["name"])
                                       or h not in lead.get("hosts", []))
                or any(namespace(old) != namespace(h) for old in lead.get("hosts", []))):
            withheld.add(code)
            continue
        ref["references"] = [
            dict(r, checked=state["checked"], sha256=state["sha256"]) if r["publisher"] == "wikidata" else r
            for r in v["references"]]
        matched[code] = ref
    return matched, withheld


def load_crosschecks(root, roster, leads):
    facts = json.loads((root / "universities/website-crosschecks.json").read_bytes())
    cache = root / ".cache/university-wikidata.json"
    state = checked_state(json.loads(cache.read_bytes()), facts) if cache.is_file() else baseline(facts)
    matched, withheld = classify(facts, state, roster, leads)
    return matched, withheld, state


def check_result(body, facts, today):
    if not body or len(body) > LIMIT:
        raise ValueError("University verification response size")
    rows = json.loads(body)["results"]["bindings"]
    expected = wikidata_rows(facts)
    matched, owners = defaultdict(set), defaultdict(set)
    for item in rows:
        code = item["code"]["value"]
        school = item["institution"]["value"]
        if not re.fullmatch(r"https?://www\.wikidata\.org/entity/Q[1-9][0-9]*", school):
            raise ValueError("Unexpected Wikidata school identity")
        page = urlsplit(item["homepage"]["value"])
        h = page.hostname
        if (page.scheme not in {"http", "https"} or not valid_host(h) or page.netloc.lower() != h
                or page.path.lower() not in {"", "/", "/index.htm", "/index.html", "/main.htm", "/main.html"}
                or page.query or page.fragment):
            continue
        owners[h].add(code)
        ref = "https://www.wikidata.org/wiki/" + school.split("/")[-1]
        matched[code].add((item["itemLabel"]["value"], ref, h))
    if not expected or len(matched.keys() & expected.keys()) < len(expected) * .9:
        raise ValueError("Incomplete Wikidata reply")
    withheld = sorted(code for code, vote in expected.items()
                      if matched[code] != {vote} or owners[vote[2]] != {code})
    return checked_state({"checked": today, "sha256": sha256(body).hexdigest(),
                          "reviewed": digest(expected), "withheld": withheld}, facts)


def refresh(facts, previous, fetch, today):
    checked_state(previous, facts)
    try:
        updated = check_result(fetch(), facts, today)
        if updated["checked"] < previous["checked"]:
            raise ValueError("Stale directory reply")
        return updated
    except (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(f"::notice::Wikidata cross-check unavailable ({type(exc).__name__}). "
              f"Keeping reviewed observations from {previous['checked']}, including prior exclusions.")
        return previous


def download():
    agent = "routing-rules/1.0 (https://github.com/Ghostdehole/routing-rules)"
    for attempt in range(2):
        try:
            with open_publisher(URL, agent=agent, timeout=40) as response:
                return response.read(LIMIT + 1)
        except (OSError, HTTPException) as exc:
            if attempt or not retryable(exc):
                raise
            time.sleep(2)


def main():
    facts = json.loads((ROOT / "universities/website-crosschecks.json").read_bytes())
    previous = baseline(facts)
    latest = ROOT / "previous-universities.json"
    if latest.exists():
        prior = json.loads(latest.read_bytes()).get("wikidata_check", {})
        if prior.get("reviewed") == previous["reviewed"] and prior["checked"] >= previous["checked"]:
            previous = checked_state(prior, facts)
    today = datetime.now(timezone(timedelta(hours=8))).date().isoformat()
    state = refresh(facts, previous, download, today)
    write_snapshot(ROOT / ".cache/university-wikidata.json", state)
    print(f"Wikidata checked {state['checked']}, {len(wikidata_rows(facts))} reviewed institutions, "
          f"{len(state['withheld'])} not reconfirmed. No discovery of new routes from the live query.")


if __name__ == "__main__":
    main()

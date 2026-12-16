"""Build a self-contained, non-networked viewer from a verified university release."""
import json
from pathlib import Path

from routing_rules.education.rules import LABELS

TEMPLATE = Path(__file__).resolve().parents[2] / "universities" / "coverage.html"


def render(report, audit, tag):
    counts = report["counts"]
    if len(report["schools"]) != counts["schools"] or not audit["public_hosts"]:
        raise ValueError("Cannot render incomplete university coverage")
    payload = {
        "release": tag, "schools": report["schools"], "counts": counts, "labels": LABELS,
        "required": report.get("required_services", [k for k in LABELS if k != "learning"]),
        "roster": report["roster_source"]["announcement"], "asOf": report["roster_source"]["as_of"],
        "federation": {k: v for k, v in report.get("federation_directory", {}).items() if k != "schools"},
        "directory": report["homepage_directory"]["source"], "audit": audit,
    }
    text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    safe = text.replace("&", r"\u0026").replace("<", r"\u003c").replace(">", r"\u003e")
    page = TEMPLATE.read_text(encoding="utf8")
    if page.count("__UNIVERSITIES__") != 1:
        raise ValueError("University report template placeholder missing")
    return page.replace("__UNIVERSITIES__", safe)

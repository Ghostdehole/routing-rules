"""Exact, explicitly selected mainland endpoints, including hostnames outside .cn."""
import json
import re
from urllib.parse import urlsplit

from routing_rules.core.sources import ROOT
from routing_rules.security.web_access import services


def service_hosts():
    data = json.loads((ROOT / "policies/mainland-services.json").read_text(encoding="utf-8"))
    if data["schema"] != 1 or data["match"] != "exact_hostname":
        raise ValueError("Unsupported mainland policy")
    ids, hosts = set(), set()
    for service in data["services"]:
        url = urlsplit(service["url"])
        if (url.scheme != "https" or not url.hostname or url.netloc != url.hostname
                or not re.fullmatch(r"(?:[a-z0-9-]+\.)+[a-z]{2,63}", url.hostname)
                or url.hostname in hosts or service["id"] in ids or not service["category"]):
            raise ValueError(f"Duplicate or invalid mainland service: {service['id']}")
        hosts.add(url.hostname)
        ids.add(service["id"])
    if not hosts:
        raise ValueError("Empty mainland service policy")
    hosts.update(services())
    return sorted(hosts)

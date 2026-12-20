"""Offline, exhaustive first-hit checks for the full native desktop profile."""
from concurrent.futures import ThreadPoolExecutor
import copy
import hashlib
import json
import re
import subprocess
from pathlib import Path

from loopback import HOST, LOCAL, REMOTE, lookup, probe, running


def proxy_samples(order, labels, rules):
    seen_names, seen_suffixes = set(), set()
    selected = {}
    for key in order:
        raw = rules[key]
        direct = set(raw["d"])
        suffix = set(raw["s"])
        def candidates():
            for domain in direct | suffix:
                if "." not in domain and domain in suffix:
                    domain = "routing-rules-fixture." + domain
                if domain in seen_names or "." not in domain or not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", domain):
                    continue
                parts = domain.split(".")
                if not any(".".join(parts[i:]) in seen_suffixes for i in range(len(parts))):
                    yield domain
        if key in labels:
            selected[key] = min(candidates(), key=lambda d:(len(d),d), default=None)
        seen_names.update(direct)
        seen_suffixes.update(suffix)
    return selected


def verify_services(exe, folder, config, labels, env, url):
    # Decode the pinned binaries with the tested CLI. No DNS or HTTP traffic to
    # domain owners. All candidate requests below terminate inside this job.
    cwd = folder / "witnesses"
    cwd.mkdir()
    config = copy.deepcopy(config)
    assets = []
    for item in config["route"]["rule_set"]:
        if not item["tag"].startswith("rr."):
            continue
        data = env.files[item.pop("url").removeprefix(url)]
        target = cwd / (hashlib.sha256(data).hexdigest() + ".srs")
        if not target.exists():
            target.write_bytes(data)
        item.pop("update_interval")
        item.pop("http_client", None)
        item.update(type="local", path=str(target))
        if item["tag"].endswith(".names"):
            assets.append((item["tag"].split(".")[1], target))

    def unpack(pair):
        key, binary = pair
        target = cwd / (key + ".json")
        subprocess.run([exe, "rule-set", "decompile", "-o", target, binary],
                       check=True, timeout=15, stdout=subprocess.DEVNULL)
        rows = json.loads(target.read_bytes())["rules"]
        def collect(field):
            found = set()
            for row in rows:
                assert set(row) <= {"domain", "domain_suffix", "domain_regex"}, (key, set(row))
                value = row.get(field, [])
                found.update([value] if isinstance(value, str) else value)
            return found
        return key, {"d": collect("domain"), "s": collect("domain_suffix")}

    with ThreadPoolExecutor(max_workers=3) as pool:
        decoded = dict(pool.map(unpack, assets))
    order = [row["rule_set"][0].split(".")[1] for row in config["route"]["rules"]
             if (row.get("rule_set") or [""])[0].startswith("rr.") and row["rule_set"][0].endswith(".names")]
    samples = proxy_samples(order, labels, decoded)
    assert samples.keys() == labels.keys()
    hidden = [k for k, domain in samples.items() if not domain]
    assert not hidden, f"No unique first-match example for {hidden}"
    assert len(set(samples.values())) == len(samples)
    # This exception stays rejected. An unrelated list change must not silently
    # exempt additional services from the conservative advertising policy.
    assert decoded["PfTaboola"]["s"] == {"taboola.com"} and not decoded["PfTaboola"]["d"]
    assert "taboola.com" in decoded["PfAdsSafe"]["s"]

    # Keep every production route/selector. Give each selector a distinct
    # synthetic, authenticated loopback sink and compare its observed ID.
    target_by_name = {v: k for k, v in labels.items()}
    sinks = []
    for item in config["outbounds"]:
        if item["type"] == "direct":
            item["type"] = "block"  # even an unexpected direct match must stay offline
        key = target_by_name.get(item["tag"])
        if key:
            tag = "witness-" + key
            sinks.append({"tag": tag, "type": "socks", "server": HOST, "server_port": env.ports["witness"],
                          "username": key, "password": "fixture-only"})
            item["outbounds"] = [tag]
            item["default"] = tag
    config["outbounds"].extend(sinks)
    initial_dns = {r["rule_set"][0]: r for r in config["dns"]["rules"]
                   if r.get("rule_set") and r["rule_set"][0].startswith("rr.")}
    with running(exe, cwd, config, env.ports):
        for key, domain in samples.items():
            probe(env.ports, domain, key)
            rule = initial_dns[f"rr.{key}.names"]
            wanted = "reject" if rule["action"] == "predefined" else LOCAL if rule["server"] == "Local-DNS" else REMOTE
            lookup(env.ports, domain, wanted)
    print(f"Full first-hit replay: {len(samples)} different service exits and DNS outcomes verified", flush=True)

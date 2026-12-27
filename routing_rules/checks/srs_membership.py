"""Decode the final SRS files, including cached, split and portable exports."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import ipaddress
from pathlib import Path
from tempfile import TemporaryDirectory

from routing_rules.clients.feeds import KINDS, digest, read
from routing_rules.clients.native import WORKERS, run
from routing_rules.core.address_space import intervals
from routing_rules.delivery.toolchain import tool


def signature(document):
    """Compare address unions, preserving AND within transport rules and OR across them."""
    if set(document) != {"version", "rules"} or not document["rules"]:
        raise ValueError("Unexpected or empty SRS document")
    networks, rows = [], Counter()
    for rule in document["rules"]:
        if not isinstance(rule, dict) or not rule:
            raise ValueError("Invalid headless rule")
        if len(rule) != 1 and set(rule) != {"network", "port"}:
            raise ValueError("Unexpected conjunction in a binary rule set")
        fields = []
        for key, values in sorted(rule.items()):
            if key not in (*KINDS, "ip_cidr", "process_name", "package_name", "network", "port"):
                raise ValueError("Unreviewed headless matcher: " + key)
            items = values if isinstance(values, list) else [values]
            if not items or any(type(v) is not (int if key == "port" else str) or not v for v in items):
                raise ValueError("Empty or invalid values: " + key)
            if key == "ip_cidr":
                networks.extend(ipaddress.ip_network(v) for v in items)
            else:
                fields.append((key, tuple(sorted(items))))
        if fields:
            rows[tuple(fields)] += 1
    return rows, intervals(networks)


def verify_tree(root, engines=("sing-box", "sing-box-compat"), *, native_hashes=()):
    """Content-addressed Geo splits are also checked against the DAT in check_native."""
    native = set(native_hashes)
    binaries = sorted(root.rglob("*.srs"))
    if not binaries or not engines:
        raise ValueError("No binary rule sets or decoder")
    with TemporaryDirectory() as temp, ThreadPoolExecutor(min(4, WORKERS)) as pool:
        def verify(path):
            name = path.relative_to(root).as_posix()
            if path.is_symlink() or not path.is_file():
                raise ValueError("Unexpected binary link: " + name)
            source = path.with_suffix(".json")
            if not source.is_file():
                value = digest(path)
                if name != f"split/geo-{value}.srs" or value not in native:
                    raise ValueError("No reviewed source for " + name)
                return 1
            if source.is_symlink():
                raise ValueError("Unexpected source link: " + name)
            expected = signature(read(source))
            dest = Path(temp) / (sha256(name.encode()).hexdigest() + ".json")
            for engine in engines:
                run(tool(engine), "rule-set", "decompile", "--output", dest, path)
                if signature(read(dest)) != expected:
                    raise ValueError(f"Incorrect {engine} SRS projection: {name}")
                dest.unlink()
            return 0

        geodata = sum(pool.map(verify, binaries))
    return {"srs_from_json": len(binaries)-geodata, "geo_links": geodata, "decoders": list(engines)}

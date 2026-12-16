"""Read GeoData and prepare normalized CIDRs for the official V2Fly CLI."""
from collections import defaultdict
from bisect import bisect_left
from pathlib import Path
import os
import subprocess
import tempfile
from routing_rules.delivery.toolchain import tool
import gzip
import ipaddress
import json
import re

def vread(raw, offset):
    result=0
    for shift in range(0,70,7):
        byte=raw[offset]
        offset+=1
        result |= (byte & 127) << shift
        if byte < 128:
            return result, offset
    raise ValueError('Bad protobuf varint')

def fields(raw):
    offset=0
    while offset<len(raw):
        key,offset=vread(raw,offset)
        if key&7==0:
            v,offset=vread(raw,offset)
        elif key&7==2:
            n,offset=vread(raw,offset)
            if n>len(raw)-offset:
                raise ValueError('Truncated protobuf')
            v=raw[offset:offset+n]
            offset+=n
        else:
            raise ValueError('Unexpected wire format')
        yield key>>3,v

def tags(raw):
    index={}
    for key,body in fields(memoryview(raw)):
        if key != 1:
            raise ValueError('Malformed GeoData')
        name=bytes(next(x for k,x in fields(body) if k==1)).decode('ascii').lower()
        if name in index: raise ValueError('Duplicate category '+name)
        index[name]=body
    return index

def domains(record, attribute=None):
    for tag,sub in fields(record):
        if tag!=2:
            continue
        d, kind, attrs = '',0,set()
        for key, value in fields(sub):
            if key==1: kind=value
            if key==2: d=bytes(value).decode()
            if key==3: attrs.update(bytes(x).decode().lower() for k,x in fields(value) if k==1)
        if d and (not attribute or attribute in attrs):
            yield kind,d

def cidrs(record):
    for k,entry in fields(record):
        if k==2:
            row=dict(fields(entry))
            yield ipaddress.ip_network((ipaddress.ip_address(bytes(row[1])),row.get(2,0)))

def compile_ip(groups, executable=None):
    """Write only plain CIDR inputs. V2Fly owns the entire DAT format."""
    exe = executable or os.getenv("GEOIP_BIN") or tool("geoip")
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        raw = root / "cidrs"
        raw.mkdir()
        for key, terms in sorted(groups.items()):
            if not re.fullmatch("[A-Z0-9_-]{1,64}", key) or key == "CN-WITHOUT-BGP" or not terms:
                raise ValueError("Unsafe, empty or forbidden group " + key)
            (raw / (key + ".txt")).write_bytes(("\n".join(terms) + "\n").encode("ascii"))
        config = {"input": [{"type": "text", "action": "add", "args": {"inputDir": "cidrs"}}],
                  "output": [{"type": "v2rayGeoIPDat", "action": "output",
                              "args": {"outputDir": "compiled", "outputName": "geoip.dat"}}]}
        (root / "config.json").write_text(json.dumps(config), encoding="ascii")
        subprocess.run([str(Path(exe).resolve()) if Path(exe).is_file() else str(exe), "-c", "config.json"], cwd=root, timeout=180, check=True)
        data = (root / "compiled/geoip.dat").read_bytes()
    if set(tags(data)) != {k.lower() for k in groups}:
        raise ValueError("V2Fly changed the output labels")
    return data


def build_ip(csv, extra, executable=None):
    groups=defaultdict(list)
    counts=defaultdict(int)
    entries=0
    # Clip DB-IP country rows against the routing policy's authoritative CN
    # membership. Provider, CDN and private groups remain independent.
    cn = {}
    for family in (4, 6):
        collapsed = ipaddress.collapse_addresses(n for n in extra['cn'] if n.version == family)
        spans = [(int(n.network_address), int(n.broadcast_address)) for n in collapsed]
        cn[family] = ([last for _, last in spans], spans)
    pending = {}
    last_source = {4: -1, 6: -1}
    conflicts = defaultdict(lambda: defaultdict(int))

    def flush(family):
        country, first, last = pending.pop(family)
        addr = ipaddress.IPv4Address if family == 4 else ipaddress.IPv6Address
        for net in ipaddress.summarize_address_range(addr(first), addr(last)):
            groups[country].append(str(net))
            counts[country] += 1

    def add_country(family, country, first, last):
        if family in pending:
            prev_country, prev_first, prev_last = pending[family]
            if prev_country == country and prev_last + 1 == first:
                pending[family] = country, prev_first, last
                return
            flush(family)
        pending[family] = country, first, last

    for line in gzip.decompress(csv).splitlines():
        low,high,country=line.decode('ascii').split(',')
        if not re.fullmatch('[A-Z]{2}',country):
            raise ValueError(country)
        low,high=ipaddress.ip_address(low),ipaddress.ip_address(high)
        family = low.version
        first, last = int(low), int(high)
        if high.version != family or first > last or first <= last_source[family]:
            raise ValueError('Overlapping or out-of-order DB-IP row: ' + line.decode('ascii'))
        last_source[family] = last
        if country in ('ZZ','CN'):
            continue
        ends, spans = cn[family]
        pos = bisect_left(ends, first)
        cursor = first
        while pos < len(spans) and spans[pos][0] <= last:
            start, end = spans[pos]
            if cursor < start:
                add_country(family, country, cursor, start - 1)
            conflicts[country][family] += min(end, last) - max(start, first) + 1
            cursor = end + 1
            pos += 1
        if cursor <= last:
            add_country(family, country, cursor, last)
        entries+=1
    for family in list(pending):
        flush(family)
    for tag, nets in extra.items():
        if tag.upper() in groups: raise ValueError('Duplicate category '+tag)
        for family in (4,6):
            for net in ipaddress.collapse_addresses(n for n in nets if n.version==family):
                groups[tag.upper()].append(str(net))
                counts[tag.upper()]+=1
    if any(not x for x in groups.values()):
        raise ValueError('Empty IP tag')
    raw=compile_ip(groups, executable)
    report = {country: {f'ipv{family}_addresses': str(number) for family, number in values.items()}
              for country, values in sorted(conflicts.items())}
    return raw,dict(counts),entries,report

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
        if offset >= len(raw):
            raise ValueError('Truncated protobuf varint')
        byte=raw[offset]
        if shift == 63 and byte > 1:
            raise ValueError('Overflowing protobuf varint')
        offset+=1
        result |= (byte & 127) << shift
        if byte < 128:
            return result, offset
    raise ValueError('Bad protobuf varint')

def fields(raw):
    offset=0
    while offset<len(raw):
        key,offset=vread(raw,offset)
        if not 1 <= key >> 3 < 1 << 29:
            raise ValueError('Invalid protobuf field number')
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
        if key != 1 or isinstance(body, int):
            raise ValueError('Malformed GeoData')
        # A second code can make a first-field reader and a native decoder
        # assign the same rules to different categories.
        labels = [value for number, value in fields(body) if number == 1]
        if len(labels) != 1 or isinstance(labels[0], int):
            raise ValueError('Expected a single GeoData category')
        name=bytes(labels[0]).decode('ascii').lower()
        if not re.fullmatch(r'[a-z0-9_!-]+', name):
            raise ValueError('Malformed GeoData category')
        if name in index: raise ValueError('Duplicate category '+name)
        index[name]=body
    return index


_LABEL = re.compile(r'[A-Za-z0-9_](?:[A-Za-z0-9_-]{0,61}[A-Za-z0-9_])?')


def _attribute(raw):
    # bool and int are a protobuf oneof. Absence differs from false and zero.
    attr = {}
    for key, value in fields(raw):
        if key == 1 and 'key' not in attr and not isinstance(value, int):
            attr['key'] = bytes(value).decode()
        elif key in (2, 3) and isinstance(value, int) and 'bool' not in attr and 'int' not in attr:
            if key == 2:
                if value not in (0, 1):
                    raise ValueError('Malformed GeoSite boolean')
                attr['bool'] = bool(value)
            else:
                attr['int'] = value if value < 1 << 63 else value - (1 << 64)
        else:
            raise ValueError('Malformed GeoSite attribute field')
    if not attr.get('key') or not attr['key'].isprintable() or attr['key'].strip() != attr['key']:
        raise ValueError('Malformed GeoSite attribute key')
    return attr


def domain_records(record):
    """Decode each source row once, preserving its original case and attributes."""
    for tag, sub in fields(record):
        if tag == 1:
            continue
        if tag != 2 or isinstance(sub, int):
            raise ValueError('Malformed GeoSite record')
        kind = text = None
        attrs = []
        for key, value in fields(sub):
            if key == 1 and kind is None and isinstance(value, int) and value in range(4):
                kind = value
            elif key == 2 and text is None and not isinstance(value, int):
                text = bytes(value).decode()
            elif key == 3 and not isinstance(value, int):
                attrs.append(_attribute(value))
            else:
                raise ValueError('Malformed GeoSite matcher field')
        if not text or not text.isprintable():
            raise ValueError('Missing or invalid GeoSite matcher')
        if kind in (2, 3) and (len(text) > 253 or any(
                not _LABEL.fullmatch(label) for label in text.split('.'))):
            raise ValueError('Invalid GeoSite DNS literal')
        # The proto3 default (plain keyword) may be omitted on the wire.
        yield 0 if kind is None else kind, text, attrs


def domains(record, attribute=None):
    for kind, value, attrs in domain_records(record):
        if not attribute or any(attr['key'].lower() == attribute for attr in attrs):
            yield kind, value

def cidrs(record):
    """Decode positive CIDR records without silently turning missing fields into /0."""
    for key, entry in fields(record):
        if key == 3 and entry != 0:
            raise ValueError('Inverted GeoIP group')
        if key != 2:
            continue
        if isinstance(entry, int):
            raise ValueError('Invalid GeoIP CIDR record')
        packed = length = None
        for number, value in fields(entry):
            if number == 1 and packed is None and not isinstance(value, int) and len(value) in (4, 16):
                packed = value
            elif number == 2 and length is None and isinstance(value, int):
                length = value
            else:
                raise ValueError('Invalid or duplicate GeoIP CIDR field')
        if packed is None or not length or length > len(packed) * 8:
            raise ValueError('Incomplete GeoIP CIDR or invalid prefix length')
        yield ipaddress.ip_network((ipaddress.ip_address(bytes(packed)), length))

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
    # Normalize each input once. An iterable must survive both address families
    # and the second pass that writes CN after clipping the country records.
    extra = {tag: tuple(nets) for tag, nets in extra.items()}
    for tag, nets in extra.items():
        if not nets or tag.upper() == 'CN-WITHOUT-BGP':
            raise ValueError('Empty or forbidden IP tag: ' + tag)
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
                if not net.prefixlen:
                    raise ValueError('Default route in IP tag: ' + tag)
                groups[tag.upper()].append(str(net))
                counts[tag.upper()]+=1
    if any(not x for x in groups.values()):
        raise ValueError('Empty IP tag')
    raw=compile_ip(groups, executable)
    report = {country: {f'ipv{family}_addresses': str(number) for family, number in values.items()}
              for country, values in sorted(conflicts.items())}
    return raw,dict(counts),entries,report

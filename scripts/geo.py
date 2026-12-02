"""Minimal V2Ray GeoSite/GeoIP protobuf codec, restricted to known wire types."""
from collections import defaultdict
from functools import cache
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

@cache
def varint(n):
    raw=bytearray()
    while n>127:
        raw.append(128 | n&127)
        n >>= 7
    raw.append(n)
    return bytes(raw)

def field(key,data):
    return bytes([key<<3|2])+varint(len(data))+data

def prefix(ip,n):
    return field(2,field(1,ip.packed)+b'\x10'+varint(n))

def cidrs(record):
    for k,entry in fields(record):
        if k==2:
            row=dict(fields(entry))
            yield ipaddress.ip_network((ipaddress.ip_address(bytes(row[1])),row.get(2,0)))

def build_ip(csv, extra):
    groups=defaultdict(bytearray)
    counts=defaultdict(int)
    entries=0
    for line in gzip.decompress(csv).splitlines():
        low,high,country=line.decode('ascii').split(',')
        if not re.fullmatch('[A-Z]{2}',country):
            raise ValueError(country)
        # ZZ contains unlocated address space. CN comes from publicly announced
        # carrier routes, as in the subscribing clients' historical GeoIP feed.
        if country in ('ZZ','CN'):
            continue
        low,high=ipaddress.ip_address(low),ipaddress.ip_address(high)
        if high.version!=low.version or int(high)<int(low): raise ValueError(line)
        for net in ipaddress.summarize_address_range(low,high):
            groups[country].extend(prefix(net.network_address,net.prefixlen))
            counts[country]+=1
        entries+=1
    for tag, nets in extra.items():
        if tag.upper() in groups: raise ValueError('Duplicate category '+tag)
        for family in (4,6):
            for net in ipaddress.collapse_addresses(n for n in nets if n.version==family):
                groups[tag.upper()].extend(prefix(net.network_address,net.prefixlen))
                counts[tag.upper()]+=1
    if any(not x for x in groups.values()):
        raise ValueError('Empty IP tag')
    raw=b''.join(field(1,field(1,tag.encode())+blocks) for tag,blocks in sorted(groups.items()))
    return raw,dict(counts),entries

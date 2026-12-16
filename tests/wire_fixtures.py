"""Tiny in-memory malformed wire samples for decoder tests only. No asset writer."""
from functools import cache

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

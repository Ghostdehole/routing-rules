"""Lossless, bounded translation of DNS matchers to Quantumult X filter rules."""
import re
from dataclasses import dataclass
from functools import lru_cache
from re import _constants as op
from re import _parser

from routing_rules.core.regex_compat import ambiguous_repeat


NATIVE = {"domain": "HOST", "domain_suffix": "HOST-SUFFIX", "domain_keyword": "HOST-KEYWORD",
          "ipv4": "IP-CIDR", "ipv6": "IP6-CIDR"}
# Bound both each expression and cumulative work. Numeric families such as a
# zero-to-five digit suffix have 111,111 exact spellings. No guesses for '+'.
MAX_TERMS = 120_000
MAX_HOST = 253


class Unrepresentable(ValueError):
    pass


@dataclass(frozen=True)
class GroupContext:
    suffixes: frozenset
    keywords: frozenset


def qx_context(entries):
    suffixes, keywords = set(), set()
    for kind, value in entries:
        if not value or any(c in value for c in ",\r\n"):
            continue
        if kind == "domain_suffix":
            suffixes.add(value)
        elif kind == "domain_keyword":
            keywords.add(value)
    return GroupContext(frozenset(suffixes), frozenset(keywords))


def _union(a, b):
    result = a | b
    if len(result) > MAX_TERMS:
        raise Unrepresentable(f"finite expansion exceeds {MAX_TERMS} terms")
    return result


def _product(a, b):
    if len(a) * len(b) > MAX_TERMS:
        raise Unrepresentable(f"finite expansion exceeds {MAX_TERMS} terms")
    if max(map(len, a), default=0) + max(map(len, b), default=0) > MAX_HOST:
        raise Unrepresentable("expanded name exceeds DNS length bound")
    return {x + y for x in a for y in b}


def _finite(nodes):
    result = {""}
    for typ, arg in nodes:
        if typ is op.LITERAL:
            parts = {chr(arg)}
        elif typ is op.SUBPATTERN and not (arg[1] or arg[2]):
            parts = _finite(arg[3])
        elif typ is op.BRANCH:
            parts = set()
            for branch in arg[1]:
                parts = _union(parts, _finite(branch))
        elif typ is op.IN:
            parts = set()
            for which, item in arg:
                if which is op.LITERAL:
                    parts.add(chr(item))
                elif which is op.RANGE and 0 <= item[0] <= item[1] < 128:
                    parts.update(chr(i) for i in range(item[0], item[1] + 1))
                elif which is op.CATEGORY and item is op.CATEGORY_DIGIT:
                    # GeoSite's RE2 \d is ASCII [0-9].
                    parts.update("0123456789")
                else:
                    raise Unrepresentable("character class lacks a proven native equivalent")
        elif typ in (op.MAX_REPEAT, op.MIN_REPEAT):
            low, high, body = arg
            if high!=op.MAXREPEAT and high>MAX_HOST:
                raise Unrepresentable("finite repeat exceeds DNS length bound")
            if high == op.MAXREPEAT:
                raise Unrepresentable("unbounded repetition lacks a proven native equivalent")
            if high > MAX_HOST:
                raise Unrepresentable("repetition exceeds DNS length bound")
            unit, power = _finite(body), {""}
            parts = {""} if low == 0 else set()
            for n in range(1, high + 1):
                power = _product(power, unit)
                if n >= low:
                    parts = _union(parts, power)
        else:
            raise Unrepresentable("expression lacks a proven native equivalent")
        result = _product(result, parts)
    return result


@lru_cache(maxsize=1024)
def _parsed(pattern):
    if ambiguous_repeat(pattern):
        return ()
    try:
        tree = _parser.parse(pattern, 0)
    except (re.error, ValueError, OverflowError):
        return ()
    return tuple(tree) if tree.state.flags == re.UNICODE else ()


@lru_cache(maxsize=1024)
def _translated(pattern):
    # Only peel known label-boundary idioms. Parsing both anchors together
    # rejects partial anchoring such as ^foo|bar$.
    bare = pattern
    fmt = "HOST"
    for prefix in (r"(^|\.)", r"^(.+\.)*"):
        if bare.startswith(prefix):
            fmt, bare = "HOST-SUFFIX", "^" + bare[len(prefix):]
            break
    tree = _parsed(bare)
    if not tree:
        return None, "expression or flags outside the verified grammar"
    if tree[0] == (op.AT, op.AT_BEGINNING) and tree[-1] == (op.AT, op.AT_END):
        tree = tree[1:-1]
    elif fmt == "HOST" and not pattern.startswith("^") and not pattern.endswith("$"):
        fmt = "HOST-KEYWORD"
    else:
        return None, "start or end boundary lacks a proven native equivalent"
    try:
        values = _finite(tree)
    except Unrepresentable as exc:
        return None, str(exc)
    if not values or not all(re.fullmatch(r"[a-z0-9_.-]+", v, re.ASCII) for v in values):
        return None, "nonliteral, noncanonical or empty DNS text"
    if fmt != "HOST-KEYWORD" and any(not all(0 < len(s) <= 63 for s in v.split(".")) for v in values):
        return None, "expanded value is not a DNS hostname"
    return tuple((fmt, v) for v in sorted(values)), None


@lru_cache(maxsize=1024)
def _required_literals(pattern):
    tree = _parsed(pattern)
    runs, run = [], ""
    for typ, arg in tree:
        if typ is op.LITERAL:
            run += chr(arg)
        else:
            if run:
                runs.append(run)
            run = ""
    if run:
        runs.append(run)
    suffixes = []
    if len(tree) >= 2 and tree[-1] == (op.AT, op.AT_END) and tree[-2][0] is op.LITERAL:
        # Only labels after a mandatory literal dot are guaranteed boundaries.
        # 'xfoo.bar' matches /foo\.bar$/ but not HOST-SUFFIX,foo.bar.
        labels = runs[-1].split(".")[1:]
        suffixes = [".".join(labels[i:]) for i in range(len(labels)) if labels[i]]
    return suffixes, runs


def qx_terms(kind, value, context=None):
    if not value or (kind != "domain_regex" and any(c in value for c in ",\r\n")):
        return None
    if kind in NATIVE:
        return [(NATIVE[kind], value)]
    if kind != "domain_regex":
        return None
    if context is not None:
        suffixes, runs = _required_literals(value)
        if any(s in context.suffixes for s in suffixes):
            return []
        if any(k in run for k in context.keywords for run in runs):
            return []
    parts, _ = _translated(value)
    return list(parts) if parts is not None else None


def qx_gap_reason(kind, value):
    if kind == "domain_regex" and value:
        return _translated(value)[1] or ""
    return "matcher type or value is not representable in a native filter line"

"""Construct bounded test names for decoded patterns. No DNS or URL requests."""
import re
from itertools import chain, product
from re import _parser  # CPython 3.12 CI, for test generation only, never for matching.


def _bounded(values):
    # Limit intermediate expansions, including alternatives and nested repeats.
    distinct = {}
    for value in values:
        if len(value) <= 253:
            distinct[value] = None
            if len(distinct) == 96:
                break
    return list(distinct)


def _examples(sequence):
    parts = [""]
    for op, args in sequence:
        choices = _bounded(_atoms(str(op), args))
        parts = _bounded(a + b for a, b in product(parts, choices))
    return parts


def _atoms(kind, args):
    if kind == "AT":
        return [""]
    if kind == "LITERAL":
        return [chr(args)]
    if kind in ("ANY", "NOT_LITERAL", "CATEGORY", "NEGATE"):
        return ["a", "7", "0", "z", "-", "_"]
    if kind == "RANGE":
        return [chr(args[0]), chr(args[1])]
    if kind == "IN":
        return chain.from_iterable(_atoms(str(op), arg) for op, arg in args)
    if kind == "SUBPATTERN":
        return _examples(args[-1])
    if kind == "BRANCH":
        return chain.from_iterable(_examples(branch) for branch in args[1])
    if kind in ("MAX_REPEAT", "MIN_REPEAT"):
        lo, hi, atom = args
        sizes = sorted({lo, min(lo + 1, hi), min(lo + 3, hi)})
        return (unit * n for unit in _examples(atom) for n in sizes if n <= 253)
    raise ValueError(f"Review unsupported domain pattern operator: {kind}")


def witnesses(regex):
    """Only return valid, nonempty examples that the decoded expression actually matches."""
    raw = _examples(_parser.parse(regex.pattern, regex.flags))
    candidates = {host for s in raw for host in (s, "a" + s, s + "a")
                  if 0 < len(host) <= 253 and host == host.lower()
                  and all(re.fullmatch(r"[a-z0-9_](?:[-a-z0-9_]{0,61}[a-z0-9_])?", label)
                          for label in host.split("."))
                  and regex.search(host)}
    if not candidates:
        raise ValueError(f"Review domain pattern without a positive witness: {regex.pattern}")
    ordered = sorted(candidates)
    return {ordered[0], ordered[len(ordered) // 2], ordered[-1]}

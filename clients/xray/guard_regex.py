"""Compile a strict-child supplement for one removed Xray ad suffix.

The input names use the catalog's ASCII hostname syntax. As with domain: and
full: rules, the caller supplies DNS names, not raw URLs or unvalidated text.
The pattern checks label boundaries and lengths. The DNS wire length limit
on a runtime query remains the responsibility of the caller.
"""

import re
import string


_MAX_EXCEPTIONS = 32
_MAX_DEPTH = 8
_MAX_RELATIVE_CHARS = 192
_MAX_PATTERN_BYTES = 32768
_MAX_REPEAT_UNITS = 8192

_DOT = "[.]"
_ALNUM = "[a-zA-Z0-9]"
_LABEL = _ALNUM + "(?:[a-zA-Z0-9-]{0,61}" + _ALNUM + ")?"
_MORE_LABELS = "(?:" + _DOT + _LABEL + ")*"


def hostname(value: str) -> str:
    if not isinstance(value, str) or not 3 <= len(value) <= 253 or not value.isascii():
        raise ValueError("expected an ASCII hostname of 3 to 253 characters")
    labels = value.split(".")
    if len(labels) < 2 or labels[-1].isdigit() or any(
        not re.fullmatch(_LABEL, label) for label in labels
    ):
        raise ValueError("invalid hostname or IP-like value")
    return value.lower()


def _literal(label: str) -> str:
    # Go's (?i) also folds Unicode characters such as the Kelvin sign to K.
    return "".join(f"[{c}{c.upper()}]" if c.isalpha() else c for c in label)


def _other_labels(blocked: set[str]) -> str:
    """Match one valid label except a finite set, without RE2 lookaround."""
    def walk(prefix: str) -> str | None:
        n = len(prefix)
        children = {w[n] for w in blocked if len(w) > n and w.startswith(prefix)}
        may_end = bool(prefix) and prefix[-1] != "-" and prefix not in blocked
        choices = []

        # At the first differing character, either finish with an alphanumeric
        # or leave room for a final alphanumeric after the remaining body.
        others = "".join(c for c in string.ascii_letters + string.digits if c.lower() not in children)
        if n < 63 and others:
            choices.append(f"[{others}]")
        if n and "-" not in children:
            others += "-"
        if n < 62 and others:
            choices.append(f"[{others}][a-zA-Z0-9-]{{0,{61 - n}}}" + _ALNUM)

        # Only an exact next character needs further comparisons. A blocked
        # 63-character leaf has no valid continuation, so drop that branch.
        for c in sorted(children):
            rest = walk(prefix + c)
            if rest is not None:
                choices.append(_literal(c) + rest)
        if not choices:
            return "" if may_end else None
        return "(?:" + "|".join(choices) + (")?" if may_end else ")")

    result = walk("")
    if not result:
        raise ValueError("no representable label alternative")
    return result


def _relative_names(blocked: set[str]) -> str:
    """Match a nonempty sequence of labels, subtracting complete names only."""
    if not blocked:
        return _LABEL + _MORE_LABELS
    groups = {}
    for name in blocked:
        first, _, rest = name.partition(".")
        groups.setdefault(first, set()).add(rest)

    # After a differing first label, any remaining labels are allowed. For
    # an equal one, recurse only on exceptions sharing that exact first label.
    choices = [_other_labels(set(groups)) + _MORE_LABELS]
    for first, tails in sorted(groups.items()):
        continuation = _DOT + _relative_names(tails - {""})
        if "" not in tails:
            continuation = "(?:" + continuation + ")?"
        choices.append(_literal(first) + continuation)
    return "(?:" + "|".join(choices) + ")"


def domain_pattern(suffix: str, exceptions: set[str]) -> str:
    """Return one Xray regexp: term for descendants minus exact exceptions.

    Supply the nonempty subset of protected names at or under this suffix.
    A retained apex stays in its existing full: rule. Reject invalid or overly
    complex inputs instead of returning an unrestricted fallback pattern.
    """
    suffix = hostname(suffix)
    if not isinstance(exceptions, set) or not 1 <= len(exceptions) <= _MAX_EXCEPTIONS:
        raise ValueError("expected a nonempty set of at most 32 exact exceptions")
    relative = set()
    for item in exceptions:
        name = hostname(item)
        if name == suffix:
            continue
        if not name.endswith("." + suffix):
            raise ValueError("exception outside the suffix")
        prefix = name[: -len(suffix) - 1]
        if prefix.count(".") >= _MAX_DEPTH:
            raise ValueError("exception deeper than 8 labels")
        relative.add(prefix)
    if sum(map(len, relative)) > _MAX_RELATIVE_CHARS:
        raise ValueError("too many relative hostname characters")

    root = _DOT.join(_literal(label) for label in suffix.split("."))
    term = "regexp:^" + _relative_names(relative) + _DOT + root + "$"
    # Each counted repeat is a single character class. Bound the expansion
    # separately from the ASCII source length to cap the RE2 compilation cost.
    repeat_units = sum(map(int, re.findall(r"\{0,(\d+)\}", term)))
    if len(term) > _MAX_PATTERN_BYTES or repeat_units > _MAX_REPEAT_UNITS:
        raise ValueError("Xray pattern exceeds the compilation budget")
    return term

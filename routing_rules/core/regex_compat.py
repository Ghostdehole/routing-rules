"""Keep Go's literal brace syntax when replaying DNS expressions outside Go."""
from functools import lru_cache
import re


# Go treats a missing lower bound or a multi-digit bound with a leading zero as
# literal text. Python's parser discards that spelling when building a repeat.
_LITERAL_REPEAT = re.compile(r"\{(?:,[0-9]*|0[0-9]+(?:,[0-9]*)?|[0-9]+,0[0-9]+)\}")


def _literal_braces(pattern):
    escaped = False
    class_start = None
    for offset, char in enumerate(pattern):
        if escaped:
            escaped = False
        elif char == "\\":
            escaped = True
        elif class_start is not None:
            # A closing bracket in the first position is a literal.
            if char == "]" and offset > class_start:
                class_start = None
        elif char == "[":
            class_start = offset + 1 + pattern.startswith("^", offset + 1)
        elif char == "{" and _LITERAL_REPEAT.match(pattern, offset):
            yield offset


def ambiguous_repeat(pattern):
    return next(_literal_braces(pattern), None) is not None


@lru_cache(maxsize=1024)
def python_regex(pattern):
    # Escape only the opening brace. Other branches and flags keep their
    # original meaning, including case-sensitive \S versus \s.
    parts = []
    start = 0
    for offset in _literal_braces(pattern):
        parts.extend((pattern[start:offset], "\\"))
        start = offset
    parts.append(pattern[start:])
    return re.compile("".join(parts), re.ASCII)

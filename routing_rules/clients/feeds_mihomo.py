"""Encode a Go domain expression as one field in a Mihomo classical text provider."""
import re


COUNT = re.compile(r"\{(0|[1-9][0-9]*),(0|[1-9][0-9]*)\}")
RANGE = re.compile(r"\[(?:[A-Za-z0-9]-[A-Za-z0-9])+-?\]")


def mihomo_regex(pattern):
    if not pattern or "\r" in pattern or "\n" in pattern:
        return None
    if "," not in pattern:
        return pattern
    if r"\Q" in pattern or r"\E" in pattern:
        return None
    output = []
    i = 0
    while i < len(pattern):
        if pattern[i] == "\\":
            output.append(pattern[i:i+2])
            i += 2
            continue
        if pattern[i] != "[":
            output.append(pattern[i])
            i += 1
            continue
        # A comma in a counted interval is a CSV separator to the provider.
        # Only expand simple, bounded one-character ASCII ranges. Do not
        # reinterpret a group, escaped bracket, or a nested/POSIX class.
        atom = RANGE.match(pattern, i)
        if not atom:
            return None
        repeat = COUNT.match(pattern, atom.end())
        if repeat:
            low, high = map(int, repeat.groups())
            if pattern[repeat.end():repeat.end()+1] in ("?", "*", "+"):
                return None
            if not (0 <= low <= high <= 63 and high > 0):
                return None
            unit = atom.group()
            # Nested optionals represent each accepted length exactly once.
            # A flat run of 61 optional atoms is exponential on backtracking
            # regex engines, even though Mihomo itself uses Go's RE2.
            extra = high - low
            output.append(unit * low + ("(?:" + unit) * extra + ")?" * extra)
            i = repeat.end()
        else:
            output.append(atom.group())
            i = atom.end()
    result = "".join(output)
    return result if "," not in result else None

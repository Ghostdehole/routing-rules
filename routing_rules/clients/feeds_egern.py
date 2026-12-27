"""Emit policy-free Egern external rule sets from canonical (kind, value) pairs."""
import json
import re

from routing_rules.core.regex_compat import ambiguous_repeat


FIELDS = {
    "domain": "domain_set",
    "domain_suffix": "domain_suffix_set",
    "domain_keyword": "domain_keyword_set",
    "domain_regex": "domain_regex_set",
    "ipv4": "ip_cidr_set",
    "ipv6": "ip_cidr6_set",
}
# In YAML, several control characters and Unicode separators must be escaped
# even inside double quotes. JSON already protects newline, quotes and slashes.
YAML_ESCAPES = {v: f"\\u{v:04X}" for v in (*range(0x7F, 0xA0), 0x2028, 0x2029, 0xFEFF)}
REGEX_TOKEN = re.compile(r"(?:[0-9A-Za-z_.^$|()*+?\[\]{},-]|\\[.dwS-])+")


def egern_regex(pattern):
    """Restrict future additions to the shared, ASCII hostname-regex syntax."""
    if (not REGEX_TOKEN.fullmatch(pattern) or "(?" in pattern or "(*" in pattern
            or ambiguous_repeat(pattern)):
        return None
    # Go/RE2 defines \d and \w as ASCII. Avoid depending on the destination
    # engine's Unicode flags, and preserve character class boundaries.
    in_class = False
    parts = []
    for token in re.findall(r"\\.|.", pattern):
        if token == "[":
            in_class = True
        elif token == "]":
            in_class = False
        if token in (r"\d", r"\w"):
            chars = "0-9" if token == r"\d" else "A-Za-z0-9_"
            token = chars if in_class else f"[{chars}]"
        elif token == r"\S":
            if in_class:
                return None
            token = r"[^\t\n\f\r ]"  # Go's Perl-style \s excludes vertical tab.
        parts.append(token)
    return "".join(parts)


def render_egern(entries):
    """Return a complete YAML document, or None when a group cannot be expressed."""
    groups = {}
    for kind, value in entries:
        if kind not in FIELDS or not isinstance(value, str) or not value:
            return None
        if kind == "domain_regex":
            value = egern_regex(value)
            if value is None:
                return None
        groups.setdefault(kind, set()).add(value)
    if not groups:
        return None
    lines = []
    for kind, field in FIELDS.items():
        if kind in groups:
            lines.append(field + ":")
            for value in sorted(groups[kind]):
                scalar = json.dumps(value, ensure_ascii=False).translate(YAML_ESCAPES)
                lines.append("  - " + scalar)
    return "\n".join(lines) + "\n"

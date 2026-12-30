"""Offline, synthetic tests of the Xray strict-child predicate."""

from itertools import product
import re
import unittest

if __package__:
    from .guard_regex import domain_pattern
else:
    from guard_regex import domain_pattern


ROOT = "example.invalid"


def compile_term(suffix, exceptions):
    term = domain_pattern(suffix, exceptions)
    if not (term.startswith("regexp:^") and term.endswith("$")):
        raise ValueError("expected an anchored Xray regexp term")
    return re.compile(term.removeprefix("regexp:"))


class GuardRegexTests(unittest.TestCase):
    def test_apex_is_never_part_of_the_supplement(self):
        for guards in ({ROOT}, {"keep." + ROOT}, {ROOT, "keep." + ROOT}):
            with self.subTest(guards=guards):
                pattern = compile_term(ROOT, guards)
                self.assertIsNone(pattern.search(ROOT))
                self.assertIsNone(pattern.search("near-" + ROOT))
                self.assertIsNone(pattern.search("a." + ROOT + ".invalid"))
                self.assertIsNone(pattern.search("aXexampleYinvalid"))
                self.assertIsNotNone(pattern.search("a.b." + ROOT))
                self.assertIsNotNone(pattern.search("sub.keep." + ROOT))
                self.assertEqual(bool(pattern.search("keep." + ROOT)), "keep." + ROOT not in guards)

    def test_exact_subtraction_across_label_and_character_branches(self):
        # Exercise parent, child and mixed cases without copying a release list.
        suffixes = ("a", "a-b", "k2", "a.b", "xn--bcher-kva", "a.b.c", "s", "0")
        sets = (
            {""}, {"a"}, {"", "a", "aa", "a-b"}, {"a.b", "a.aa", "a.b.a"},
            {"a", "aa.b", "a.b.a", "b.a"}, {"b.aa.a", "b.aa", "b", "a-b.aa"},
            {"", "a-b", "a-b.b", "a.b", "a.b.aa"},
        )
        labels = ("a", "aa", "a-a", "a-b", "ab", "b", "0", "z9")
        probes = [".".join(v) for depth in range(1, 4) for v in product(labels, repeat=depth)]
        for prefix, protected in product(suffixes, sets):
            suffix = prefix + "." + ROOT
            guards = {(p + "." if p else "") + suffix for p in protected}
            pattern = compile_term(suffix.upper(), {g.swapcase() for g in guards})
            for rel in probes:
                host = rel + "." + suffix
                self.assertEqual(bool(pattern.search(host)), host not in guards, (guards, host))
                self.assertEqual(bool(pattern.search(host.upper())), host not in guards, (guards, host))

    def test_mixed_case_is_deterministic_and_ascii_only(self):
        suffix = "Sk.Example.Invalid"
        guards = {"SK.example.invalid", "A-b.sk.example.invalid", "a-B.SK.example.invalid"}
        self.assertEqual(
            domain_pattern(suffix, guards),
            domain_pattern(suffix.lower(), {g.lower() for g in guards}),
        )
        pattern = compile_term(suffix, guards)
        self.assertIsNone(pattern.search("a-b.SK.Example.invalid"))
        self.assertIsNotNone(pattern.search("A-b2.sK.ExAmPlE.invalid"))
        self.assertIsNone(pattern.search("a.s\u212a.example.invalid"))
        self.assertIsNone(pattern.search("\u017f.sk.example.invalid"))

    def test_label_boundaries_and_malformed_names(self):
        long_label = "a" * 63
        pattern = compile_term(ROOT, {long_label + "." + ROOT, "a-9." + ROOT})
        for label in ("0", "a", "a--9", "a-90", "a" * 62, "a" * 62 + "b", "b" * 63):
            self.assertIsNotNone(pattern.search(label + "." + ROOT), label)
        for label in ("", ".a", "a.", "x..a", "a-9", long_label, "b" * 64, "a" * 64,
                      "a-", "-a", "-1.a", "a.a-", "1_0", "a/b", "a+b", "a b", "*", "a\nb"):
            self.assertIsNone(pattern.search(label + "." + ROOT), label)
        self.assertIsNone(pattern.search("a." + ROOT + "."))

    def test_depth_limit_applies_to_exceptions_only(self):
        deep = "a." * 8 + ROOT
        pattern = compile_term(ROOT, {deep})
        self.assertIsNone(pattern.search(deep))
        self.assertIsNotNone(pattern.search("a." + deep))
        self.assertIsNotNone(pattern.search("a." * 7 + ROOT))
        with self.assertRaises(ValueError):
            domain_pattern(ROOT, {"a." + deep})

    def test_invalid_arguments_fail_closed(self):
        bad = (
            None, 12, b"invalid", "", "localhost", "one.123", "127.0.0.1", "[::1]",
            ".", "." + ROOT, ROOT + ".", "*." + ROOT, "x.." + ROOT, "x-." + ROOT,
            "-x." + ROOT, "a_b." + ROOT, "x+." + ROOT, "a|b." + ROOT, "a\n." + ROOT,
            "a\x00." + ROOT, "\u212a." + ROOT, "a" * 64 + "." + ROOT, "a." * 125 + ROOT,
        )
        for value in bad:
            with self.subTest(name=value), self.assertRaises(ValueError):
                domain_pattern(value, {value})
            with self.subTest(exception=value), self.assertRaises(ValueError):
                domain_pattern(ROOT, {ROOT, value})
        for guards in (None, ROOT, [], [ROOT], (), {}, set(), {"not" + ROOT},
                       {ROOT, ROOT + ".other"}, {"a.exampleXinvalid"}, {"invalid"}):
            with self.subTest(guards=guards), self.assertRaises(ValueError):
                domain_pattern(ROOT, guards)

    def test_complexity_limits(self):
        with self.assertRaises(ValueError):
            domain_pattern(ROOT, {f"a{n}." + ROOT for n in range(33)})
        with self.assertRaises(ValueError):
            domain_pattern(ROOT, {c * 50 + "." + ROOT for c in "abcd"})
        # Each disjoint prefix needs its own bounded character repeats.
        with self.assertRaisesRegex(ValueError, "compilation budget"):
            domain_pattern(ROOT, {c * 10 + "." + ROOT for c in "abcdefghijklmnop"})


if __name__ == "__main__":
    unittest.main()

"""Finite sanity checks for the elementary identities in the 949 notes.

These do not verify infinite-cardinal arguments or settle Erdős 949.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def sums(a, b):
    return {x + y for x in a for y in b}


ground = tuple(range(-6, 0)) + tuple(range(1, 7))
vertices = tuple(range(-6, 7))
count, greedy_sets, midpoint_checks = 0, 0, 0
for mask in range(1 << len(ground)):
    s = {x for i, x in enumerate(ground) if mask & (1 << i)}
    if s & sums(s, s):
        continue
    count += 1
    differences = Counter(x - y for x in s for y in s if x != y)
    bound = max(differences.values(), default=0)
    forbidden_differences = s | {-x for x in s}
    assert all(any(x - y not in forbidden_differences for x, y in combinations(four, 2))
               for four in combinations(vertices, 4))
    for base in s:
        t = {x for x in s if x - 2*base in s}
        a = {x - base for x in t}
        assert not a & s and not sums(a, a) & s
    for step in differences:
        exceptions = {Fraction(x) + Fraction(step, 2) for x in s
                      if x + step in s and Fraction(x) + Fraction(step, 2) not in s}
        assert not exceptions & s and not sums(exceptions, exceptions) & s
    for base1, base2 in combinations(s, 2):
        both_bad = {t for t in s if 2*t - base1 in s and 2*t - base2 in s}
        assert len(both_bad) <= differences[base1 - base2]
    for base in s:
        v = {Fraction(t) - Fraction(base, 2) for t in s if 2*t - base not in s}
        v -= s
        assert all(2*x not in s for x in v)
        assert all(sum(x + y in s for y in v if y != x) <= bound for x in v)
        pool, a = v.copy(), set()
        while pool:
            x = min(pool)
            a.add(x)
            pool = {y for y in pool if y != x and x + y not in s}
        assert not a & s and not sums(a, a) & s
        assert len(a) * (bound + 1) >= len(v)
        greedy_sets += 1
    d = {x - y for x in s for y in s}
    f = {g: {x for x in s if x - g in s and x + g in s} for g in d}
    for g, h in combinations(f, 2):
        if f[g] & f[h]:
            assert g + h in d
    assert all(2*g in d for g in f if f[g])
    overlaps = {g: {x for x in s if x + g in s} for g in d}
    for g, points in overlaps.items():
        for x in points:
            if Fraction(x) + Fraction(g, 2) in s:
                assert Fraction(g, 2) in d
                midpoint_checks += 1
    for g, h in combinations(overlaps, 2):
        for x in overlaps[g] & overlaps[h]:
            if Fraction(x) + Fraction(g + h, 2) in s:
                assert Fraction(g + h, 2) in d
                midpoint_checks += 1

output = {"sum_free_sets_checked": count, "greedy_sets_checked": greedy_sets,
          "midpoint_overlap_identities_checked": midpoint_checks,
          "integer_ground": [-6, 6], "zero_excluded": True,
          "result": "All finite identity checks passed.",
          "scope": "Sanity checks only; finite-additive measure arguments, Erdős–Dushnik–Miller, cardinal arguments and the unrestricted conjecture are not computationally verified."}
Path('erdos949-finite-checks.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps(output))

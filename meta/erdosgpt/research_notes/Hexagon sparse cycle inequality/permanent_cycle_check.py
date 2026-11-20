"""Exact diagnostics for a marked-permanent simple-cycle distribution."""

from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial
from pathlib import Path
import json


def enumerate_polynomials(n, edges):
    neighbors = [set([v]) for v in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n
        neighbors[u].add(v)
        neighbors[v].add(u)
    order = sorted(range(n), key=lambda v: len(neighbors[v]))
    permutation = [-1] * n
    z, marks = Counter(), {ell: Counter() for ell in range(3, n + 1)}

    def visit(depth, used):
        if depth < n:
            row = order[depth]
            for column in neighbors[row]:
                if not used & (1 << column):
                    permutation[row] = column
                    visit(depth + 1, used | (1 << column))
            return
        moved = sum(permutation[v] != v for v in range(n))
        z[moved] += 1
        seen = set()
        for v in range(n):
            if v in seen:
                continue
            length, w = 0, v
            while w not in seen:
                seen.add(w)
                w = permutation[w]
                length += 1
            assert w == v
            if length >= 3:
                marks[length][moved] += 1

    visit(0, 0)
    return z, {ell: poly for ell, poly in marks.items() if poly}


def value(poly, t):
    return sum(Fraction(coefficient) * t ** degree for degree, coefficient in poly.items())


def capped_marginals(z, marks, t):
    if t is None:
        degree = max(z)
        mu = {ell: Fraction(poly[degree], z[degree]) for ell, poly in marks.items()}
    else:
        denominator = value(z, t)
        mu = {ell: value(poly, t) / denominator for ell, poly in marks.items()}
    return mu, sum(min(p, Fraction(2, ell)) for ell, p in mu.items())


def cube_edges():
    return {(u, v) for u in range(8) for v in range(u + 1, 8)
            if (u ^ v).bit_count() == 1}


cases = {
    "cube": (8, cube_edges(), 2),
    "K2_6": (8, {(u, v) for u in range(2) for v in range(2, 8)}, 2),
    "triangular_6_minus_one": (12, {(i, 6 + j) for i in range(6) for j in range(i + 1)
                                     if (i, j) != (5, 0)}, 2),
}

results = {}
for name, (n, edges, a) in cases.items():
    assert len(edges) >= a * (n - a)
    z, marks = enumerate_polynomials(n, edges)
    assert z[0] == 1 and z[2] == len(edges)
    at_one, capped_one = capped_marginals(z, marks, Fraction(1))
    at_infinity, capped_infinity = capped_marginals(z, marks, None)
    results[name] = {
        "vertices": n, "edges": len(edges), "a": a,
        "Z_coefficients": dict(sorted(z.items())),
        "marked_coefficients": {ell: dict(sorted(p.items())) for ell, p in marks.items()},
        "mu_at_t_1": {ell: str(p) for ell, p in at_one.items()},
        "capped_total_at_t_1": str(capped_one),
        "mu_at_infinity": {ell: str(p) for ell, p in at_infinity.items()},
        "capped_total_at_infinity": str(capped_infinity),
    }
    if name == "K2_6":
        assert at_infinity == {4: Fraction(1, 2)}
        assert capped_one < Fraction(1, 2) == capped_infinity
    if name == "triangular_6_minus_one":
        assert len(edges) == 2 * n - 4 and z[n] == 1
        assert capped_infinity == 0
    if name == "cube":
        assert capped_infinity >= Fraction(1, 2)

# Independent unrestricted-permutation comparison for the small sharp core.
k22 = {(0, 2), (0, 3), (1, 2), (1, 3)}
z22, marks22 = enumerate_polynomials(4, k22)
admissible = []
for pi in permutations(range(4)):
    if all(pi[v] == v or tuple(sorted((v, pi[v]))) in k22 for v in range(4)):
        admissible.append(pi)
assert sum(z22.values()) == len(admissible)
assert sum(z22.values()) <= factorial(4)
assert capped_marginals(z22, marks22, None)[0] == {4: Fraction(1, 2)}

output = {"status": "PASS; three hand-picked diagnostics, no full theorem",
          "cases": results, "independent_K2_2_permutation_count": len(admissible)}
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps(output))

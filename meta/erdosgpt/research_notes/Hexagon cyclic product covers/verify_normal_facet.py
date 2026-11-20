"""Exact facet, minor-marginal, determinant and Mobius checks; no search."""

import json
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod
from pathlib import Path


def c(a=0, b=0):
    return F(a), F(b)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[0], -a[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def conj(a):
    return a[0], -a[1]


def div(a, b):
    denominator = b[0] ** 2 + b[1] ** 2
    assert denominator
    numerator = mul(a, conj(b))
    return numerator[0] / denominator, numerator[1] / denominator


def product(values):
    value = c(1)
    for x in values:
        value = mul(value, x)
    return value


def determinant(a):
    n = len(a)
    value = c()
    for p in permutations(range(n)):
        inversions = sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        term = product(a[i][p[i]] for i in range(n))
        value = add(value, neg(term) if inversions % 2 else term)
    return value


def matrix_product(a, b):
    return [[tuple(map(sum, zip(*(mul(x, y) for x, y in zip(row, col)))))
             for col in zip(*b)] for row in a]


def adjoint(a):
    return [[conj(x) for x in col] for col in zip(*a)]


def diagonal(a):
    return [[x if i == j else c() for j in range(len(a))]
            for i, x in enumerate(a)]


def normal(a):
    return matrix_product(a, adjoint(a)) == matrix_product(adjoint(a), a)


directory = Path(__file__).parent
fit = json.loads((directory / "normal_facet_fit.json").read_text(encoding="utf-8"))
m = fit["fixed_unitary_numerator"]
u = [[c(F(x, 7)) for x in row] for row in m]
assert matrix_product(u, adjoint(u)) == diagonal([c(1)] * 4)
assert determinant(u) == c(1)
perms = list(permutations(range(4)))
weights = []
for p in perms:
    inversions = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
    weights.append(F((-1) ** inversions * prod(m[i][p[i]] for i in range(4)), 2401))
assert sum(weights) == 1
assert sum(map(abs, weights)) == F(2913, 2401)

marginal_checks = 0
for k in range(5):
    subsets = list(combinations(range(4), k))
    for rows in subsets:
        for cols in subsets:
            minor = determinant([[u[i][j] for j in cols] for i in rows])
            mass = sum(w for w, p in zip(weights, perms)
                       if {p[i] for i in rows} == set(cols))
            assert mass == sum(t * t for t in minor)
            marginal_checks += 1
assert marginal_checks == 70

facet_order = ((0, 1), (0, 2), (0, 3), (2, 3), (1, 3), (1, 2))
d = ((0, 0, 0, 1, 0, 0), (1, 0, 0, 1, 1, 0),
     (0, 0, -1, 0, 0, 0), (0, 0, 0, 0, 0, 0),
     (0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0))
target = [sum(d[j][i] for i, rows in enumerate(facet_order)
              for j, cols in enumerate(facet_order)
              if {p[t] for t in rows} == set(cols)) for p in perms]
assert max(target) == 1 and target.count(1) == 13
assert sum(w * q for w, q in zip(weights, target)) == F(2559, 2401)
threshold = (F(2559, 2401) - 1) / (1 + sum(map(abs, weights)))
assert threshold == F(79, 2657)

spectra = [([c(0), c(1), c(1, 1), c(2, -1)],
            [c(1), c(-1, 1), c(0, 2), c(-2, -1)]),
           ([c(2), c(2), c(-1, 1), c(0, -1)],
            [c(0), c(1), c(-1), c(3, 2)])]
mobius_p, mobius_q, mobius_r, mobius_s = c(1, 1), c(1), c(1), c(2, -1)
mobius_determinant = add(mul(mobius_p, mobius_s), neg(mul(mobius_q, mobius_r)))


def mobius(z):
    return div(add(mul(mobius_p, z), mobius_q),
               add(mul(mobius_r, z), mobius_s))


determinant_checks = 0
mobius_checks = 0
for a, b in spectra:
    vertices = [product(add(a[i], b[p[i]]) for i in range(4)) for p in perms]
    b_matrix = matrix_product(matrix_product(u, diagonal(b)), adjoint(u))
    total = [[add((a[i] if i == j else c()), b_matrix[i][j])
              for j in range(4)] for i in range(4)]
    assert normal(diagonal(a)) and normal(b_matrix)
    direct = determinant(total)
    affine = c()
    for w, z in zip(weights, vertices):
        affine = add(affine, mul(c(w), z))
    assert direct == affine
    determinant_checks += 1
    aa = list(map(mobius, a))
    bb = [neg(mobius(neg(z))) for z in b]
    factor = div(product([mobius_determinant] * 4),
                 mul(product(add(mul(mobius_r, z), mobius_s) for z in a),
                     product(add(mobius_s, neg(mul(mobius_r, z))) for z in b)))
    new_vertices = [product(add(aa[i], bb[p[i]]) for i in range(4)) for p in perms]
    assert all(new == mul(factor, old) for new, old in zip(new_vertices, vertices))
    new_b = matrix_product(matrix_product(u, diagonal(bb)), adjoint(u))
    assert normal(diagonal(aa)) and normal(new_b)
    new_total = [[add((aa[i] if i == j else c()), new_b[i][j])
                  for j in range(4)] for i in range(4)]
    assert determinant(new_total) == mul(factor, direct)
    mobius_checks += 1

groups = {}
for p, w in zip(perms, weights):
    groups.setdefault(str(w * 2401), []).append("".join(str(i + 1) for i in p))
result = {"full_solution": False, "unitarity_and_det_one": True,
          "signed_weights_denominator": 2401, "signed_weights_by_numerator": groups,
          "weight_sum": "1", "variation_norm": "2913/2401",
          "negative_mass": "256/2401", "minor_marginal_checks": marginal_checks,
          "compound_facet_value": "2559/2401", "max_vertex_facet": 1,
          "sufficient_uniform_fit_error": str(threshold),
          "direct_normal_determinant_checks": determinant_checks,
          "mobius_exact_spectra_checks": mobius_checks,
          "candidate_found": False}
(directory / "normal_facet_exact.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result), flush=True)

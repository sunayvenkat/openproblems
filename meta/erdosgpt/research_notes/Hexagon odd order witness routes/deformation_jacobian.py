"""One exact colored-distance Jacobian and similarity-gauge rank certificate."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import time

START = time.monotonic()
LIMIT = 75.0
OUT = Path(__file__).with_suffix(".json")


def budget():
    if time.monotonic() - START > LIMIT:
        raise TimeoutError("75-second approved exact-Jacobian cap")


def q(p):
    a, b = p
    return a * a + a * b + b * b


def independent_rows(matrix):
    pivots, ids = {}, []
    for row_id, original in enumerate(matrix):
        budget()
        row = [F(value) for value in original]
        for col in sorted(pivots):
            if row[col]:
                factor = row[col]
                row = [x - factor * y for x, y in zip(row, pivots[col])]
        col = next((j for j, value in enumerate(row) if value), None)
        if col is not None:
            factor = row[col]
            pivots[col] = [value / factor for value in row]
            ids.append(row_id)
    return pivots, ids


def bareiss(matrix):
    a = [row[:] for row in matrix]
    sign, previous = 1, 1
    for k in range(len(a) - 1):
        budget()
        p = next((i for i in range(k, len(a)) if a[i][k]), None)
        if p is None:
            return 0
        if p != k:
            a[p], a[k] = a[k], a[p]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                numerator = pivot * a[i][j] - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1] if a else 1


assert bareiss([[0, 2], [3, 4]]) == -6
assert len(independent_rows([[1, 2], [2, 4]])[1]) == 1
points = sorted({(a, b) for a in range(-2, 3) for b in range(-2, 3)
                 if q((a, b)) in (0, 1, 3)} | {(-2, 0), (0, 2), (2, -2)})
assert len(points) == len(set(points)) == 16
palette = [1, 3, 4, 7, 9, 12, 13]
counts = Counter()
pairs, jacobian = [], []
for i, j in combinations(range(16), 2):
    a, b = points[i][0] - points[j][0], points[i][1] - points[j][1]
    distance = q((a, b))
    counts[distance] += 1
    color = palette.index(distance)
    row = [0] * 39
    row[2 * i], row[2 * i + 1] = 2 * a + b, a + 2 * b
    row[2 * j], row[2 * j + 1] = -2 * a - b, -a - 2 * b
    row[32 + color] = -1
    jacobian.append(row)
    pairs.append({"i": i, "j": j, "color": color, "squared_distance": distance})
assert len(jacobian) == 120
assert counts == {1: 33, 3: 24, 4: 18, 7: 24, 9: 9, 12: 6, 13: 6}
nulls = [[entry for _ in points for entry in vector] + [0] * 7 for vector in ((1, 0), (0, 1))]
nulls.append([entry for a, b in points for entry in (-a - 2 * b, 2 * a + b)] + [0] * 7)
nulls.append([entry for p in points for entry in p] + [2 * value for value in palette])
for vector in nulls:
    assert all(sum(x * y for x, y in zip(row, vector)) == 0 for row in jacobian)
origin, unit = points.index((0, 0)), points.index((1, 0))
fixed = [2 * origin, 2 * origin + 1, 2 * unit, 2 * unit + 1]
null_minor = [[vector[col] for vector in nulls] for col in fixed]
null_determinant = bareiss(null_minor)
assert null_determinant != 0
free = [j for j in range(39) if j not in fixed]
full_pivots, full_rows = independent_rows(jacobian)
gauge_matrix = [[row[j] for j in free] for row in jacobian]
gauge_pivots, selected = independent_rows(gauge_matrix)
rank = len(full_rows)
assert rank == len(selected) <= 35
certificate_columns = free if rank == 35 else [free[j] for j in sorted(gauge_pivots)]
minor = [[jacobian[i][j] for j in certificate_columns] for i in selected]
determinant = bareiss(minor)
assert determinant != 0
result = {
    "status": "exact_rank35_similarity_only" if rank == 35 else "extra_infinitesimal_flex_requires_integration",
    "scope": "One colored-distance Jacobian at the published16-pointsource; no new inversion or optimization menu",
    "time_limit_seconds": LIMIT, "points_triangular": points,
    "squared_palette": palette, "distance_multiplicities": dict(counts),
    "pairs_zero_based": pairs, "variable_order": "a0,b0,...,a15,b15,D0,...,D6",
    "jacobian": jacobian, "rank_over_rationals": rank, "nullity": 39 - rank,
    "known_nullvectors_names": ["translation_a", "translation_b", "metric_rotation", "scale"],
    "known_nullvectors": nulls, "known_nullvectors_independence_minor": null_minor,
    "known_nullvectors_independence_determinant": null_determinant,
    "fixed_gauge_columns_zero_based": fixed,
    "independent_rows_zero_based": selected,
    "minor_columns_zero_based": certificate_columns,
    "minor": minor, "minor_determinant": str(determinant),
    "all120_source_equations_checked": True,
    "all480_null_pairings_checked": True,
    "elapsed_seconds": time.monotonic() - START,
}
if rank < 35:
    free_parameters = [j for j in range(35) if j not in gauge_pivots]
    basis = []
    for parameter in free_parameters:
        vector = [F(0)] * 35
        vector[parameter] = F(1)
        for p in sorted(gauge_pivots, reverse=True):
            row = gauge_pivots[p]
            vector[p] = -sum(row[j] * vector[j] for j in range(p + 1, 35))
        full = [F(0)] * 39
        for col, value in zip(free, vector):
            full[col] = value
        assert all(sum(F(x) * y for x, y in zip(row, full)) == 0 for row in jacobian)
        basis.append([str(value) for value in full])
    result["extra_gauge_fixed_kernel_basis"] = basis
OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({key: result[key] for key in ("status", "rank_over_rationals", "nullity", "known_nullvectors_independence_determinant", "minor_determinant", "elapsed_seconds")}, indent=2))

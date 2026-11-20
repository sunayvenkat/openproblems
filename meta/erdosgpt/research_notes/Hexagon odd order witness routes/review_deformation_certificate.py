"""Replay the saved rank certificate; no Jacobian rank search or new candidate."""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json


def determinant(matrix):
    """Independent rational elimination, rather than producer's Bareiss routine."""
    a = [[Fraction(x) for x in row] for row in matrix]
    value = Fraction(1)
    for k in range(len(a)):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            value = -value
        diagonal = a[k][k]
        value *= diagonal
        for i in range(k + 1, len(a)):
            factor = a[i][k] / diagonal
            for j in range(k + 1, len(a)):
                a[i][j] -= factor * a[k][j]
            a[i][k] = 0
    return value


folder = Path(__file__).parent
data = json.loads((folder / "deformation_jacobian.json").read_text(encoding="utf-8"))
points, palette, jacobian = data["points_triangular"], data["squared_palette"], data["jacobian"]
assert len(points) == len({tuple(p) for p in points}) == 16
assert palette == [1, 3, 4, 7, 9, 12, 13]
assert len(jacobian) == 120 and all(len(row) == 39 for row in jacobian)
pairs = list(combinations(range(16), 2))
assert len(data["pairs_zero_based"]) == len(pairs)
counts = {value: 0 for value in palette}
for saved, (i, j), row in zip(data["pairs_zero_based"], pairs, jacobian):
    a, b = (points[i][k] - points[j][k] for k in (0, 1))
    distance = a * a + a * b + b * b
    color = palette.index(distance)
    assert saved == {"i": i, "j": j, "color": color, "squared_distance": distance}
    counts[distance] += 1
    expected = [0] * 39
    expected[2 * i:2 * i + 2] = [2 * a + b, a + 2 * b]
    expected[2 * j:2 * j + 2] = [-2 * a - b, -a - 2 * b]
    expected[32 + color] = -1
    assert row == expected
assert counts == {int(k): v for k, v in data["distance_multiplicities"].items()}

nulls = [
    [x for _ in points for x in (1, 0)] + [0] * 7,
    [x for _ in points for x in (0, 1)] + [0] * 7,
    [x for a, b in points for x in (-a - 2 * b, 2 * a + b)] + [0] * 7,
    [x for p in points for x in p] + [2 * x for x in palette],
]
assert data["known_nullvectors"] == nulls
assert all(sum(a * b for a, b in zip(row, vector)) == 0
           for row in jacobian for vector in nulls)
origin, unit = points.index([0, 0]), points.index([1, 0])
fixed = [2 * origin, 2 * origin + 1, 2 * unit, 2 * unit + 1]
assert fixed == data["fixed_gauge_columns_zero_based"]
null_minor = [[vector[j] for vector in nulls] for j in fixed]
assert null_minor == data["known_nullvectors_independence_minor"]
assert determinant(null_minor) == data["known_nullvectors_independence_determinant"] == -2
rows, cols = data["independent_rows_zero_based"], data["minor_columns_zero_based"]
assert len(rows) == len(set(rows)) == len(cols) == len(set(cols)) == 35
assert cols == [j for j in range(39) if j not in fixed]
minor = [[jacobian[i][j] for j in cols] for i in rows]
assert minor == data["minor"]
minor_det = determinant(minor)
assert minor_det == int(data["minor_determinant"]) == -396718580736
assert data["rank_over_rationals"] == 35 and data["nullity"] == 4
collinear = [points.index(p) for p in ([-1, 0], [0, 0], [1, 0])]
assert len(set(collinear)) == 3
result = {
    "status": "PASS",
    "scope": "independent replay of saved rank certificate; no new rank/minor selection, deformation or candidate search",
    "source_equations_and_jacobian_rows_checked": 120,
    "null_pairings_checked": 480,
    "independent_similarity_vectors": 4,
    "null_independence_determinant": -2,
    "saved_gauge_minor_dimension": 35,
    "saved_gauge_minor_determinant": int(minor_det),
    "rank_lower_bound_from_minor": 35,
    "rank_upper_bound_from_independent_nulls": 35,
    "rank": 35,
    "nullity": 4,
    "fixed_anchor_indices": [origin, unit],
    "collinear_triple_indices": collinear,
}
(folder / "deformation_certificate_review.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result))

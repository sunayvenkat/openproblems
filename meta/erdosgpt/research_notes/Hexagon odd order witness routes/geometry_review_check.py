"""Independent certificate verification; no new inversion-center search."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import sympy as sp

HERE = Path(__file__).parent
inv_data = json.loads((HERE / "inversion_witness.json").read_text(encoding="utf-8"))
jac_data = json.loads((HERE / "deformation_jacobian.json").read_text(encoding="utf-8"))


def point(raw):
    return tuple(Fraction(v) for v in raw)


def norm(p):
    return p[0] ** 2 + p[0] * p[1] + p[1] ** 2


def difference(p, q):
    return p[0] - q[0], p[1] - q[1]


def invert(p):
    d = norm(p)
    assert d > 0
    return p[0] / d, p[1] / d


def area(p, q, r):
    a, b = difference(q, p), difference(r, p)
    return a[0] * b[1] - a[1] * b[0]


X = sorted({(Fraction(a), Fraction(b)) for a in range(-3, 4) for b in range(-3, 4)
            if norm((a, b)) in {0, 1, 3}}
           | {(Fraction(-2), Fraction(0)), (Fraction(0), Fraction(2)),
              (Fraction(2), Fraction(-2))})
assert len(X) == 16
assert X == [point(p) for p in inv_data["source_points_triangular"]]
assert X == [point(p) for p in jac_data["points_triangular"]]
palette = sorted({norm(difference(X[i], X[j])) for i, j in combinations(range(16), 2)})
assert palette == [1, 3, 4, 7, 9, 12, 13]
assert palette == jac_data["squared_palette"]
source_lines = [ids for ids in combinations(range(16), 3)
                if not area(*(X[i] for i in ids))]
assert len(source_lines) == inv_data["source_collinear_triple_count"] == 42

# Verify the saved circle incidences cover every noncollinear triple.  No new
# center is solved for or proposed in this review.
V = [invert(p) for p in X if p != (0, 0)]
assert V == [point(p) for p in inv_data["inverse_nonzero_points"]]
covered = {}
dispositions = Counter()
global_counts, line_counts = [], []
seen_centers = set()
for record in inv_data["circumcentres"]:
    w = point(record["w"])
    assert w not in seen_centers
    seen_centers.add(w)
    for ids0 in record["generating_triples"]:
        ids = tuple(ids0)
        assert ids not in covered and ids in combinations(range(15), 3)
        assert area(*(V[i] for i in ids)) != 0
        assert len({norm(difference(V[i], w)) for i in ids}) == 1
        covered[ids] = w
    if w == (0, 0):
        expected = "w_zero_similarity_limit"
    else:
        c = invert(w)
        assert c == point(record["inversion_centre"])
        if c in X:
            expected = "pole_at_source_point"
        else:
            pinned = {norm(difference(v, w)) for v in V}
            assert len(pinned) == record["pinned_distance_count"]
            if len(pinned) > 7:
                expected = "pinned_palette_exceeds_seven"
            else:
                expected = "fully_checked"
                Y = [invert(difference(p, c)) for p in X]
                assert len(set(Y)) == 16
                assert Y == [point(p) for p in record["image_points"]]
                counts = Counter(norm(difference(Y[i], Y[j]))
                                 for i, j in combinations(range(16), 2))
                assert counts == {Fraction(k): v for k, v in
                                  record["global_squared_palette_multiplicities"].items()}
                lines = [list(ids) for ids in combinations(range(16), 3)
                         if not area(*(Y[i] for i in ids))]
                assert lines == record["collinear_triples"]
                assert len(counts) > 7 and len(lines) > 0
                global_counts.append(len(counts))
                line_counts.append(len(lines))
    assert record["status"] == expected
    dispositions[expected] += 1
triples = list(combinations(range(15), 3))
assert all((ids in covered) == bool(area(*(V[i] for i in ids))) for ids in triples)
assert len(triples) == 455 and len(covered) == 410 and len(seen_centers) == 163
assert dispositions == inv_data["centre_status_counts"]
assert len(global_counts) == 18

# Rebuild all equations symbolically, using the Gram matrix, rather than
# importing the author's hand-written gradient or elimination routines.
z = sp.symbols("z0:39")
G = sp.Matrix([[1, sp.Rational(1, 2)], [sp.Rational(1, 2), 1]])
base = [int(v) for p in X for v in p] + list(map(int, palette))
substitution = dict(zip(z, base))
equations = []
for i, j in combinations(range(16), 2):
    d = sp.Matrix([z[2 * i] - z[2 * j], z[2 * i + 1] - z[2 * j + 1]])
    label = palette.index(norm(difference(X[i], X[j])))
    equations.append(sp.expand((d.T * G * d)[0] - z[32 + label]))
assert all(e.xreplace(substitution) == 0 for e in equations)
J = sp.Matrix(equations).jacobian(z).xreplace(substitution)
assert J.shape == (120, 39)
assert J.tolist() == jac_data["jacobian"]

rotation = sp.Matrix([[-1, -2], [2, 1]])
assert rotation.T * G + G * rotation == sp.zeros(2)
assert rotation ** 2 == -3 * sp.eye(2)
nulls = []
for direction in [(1, 0), (0, 1)]:
    nulls.append(sp.Matrix(list(direction) * 16 + [0] * 7))
nulls.append(sp.Matrix([int(v) for p in X for v in rotation * sp.Matrix(p)] + [0] * 7))
nulls.append(sp.Matrix(base[:32] + [2 * value for value in base[32:]]))
assert [list(v) for v in nulls] == jac_data["known_nullvectors"]
N = sp.Matrix.hstack(*nulls)
assert J * N == sp.zeros(120, 4)
fixed = jac_data["fixed_gauge_columns_zero_based"]
assert fixed == [2 * X.index((0, 0)), 2 * X.index((0, 0)) + 1,
                 2 * X.index((1, 0)), 2 * X.index((1, 0)) + 1]
null_det = N.extract(fixed, range(4)).det(method="berkowitz")
assert null_det == jac_data["known_nullvectors_independence_determinant"] == -2
rows, cols = jac_data["independent_rows_zero_based"], jac_data["minor_columns_zero_based"]
assert len(rows) == len(set(rows)) == len(cols) == len(set(cols)) == 35
assert cols == [i for i in range(39) if i not in fixed]
minor = J.extract(rows, cols)
assert minor.tolist() == jac_data["minor"]
exact_det = minor.det(method="domain-ge")
assert exact_det == int(jac_data["minor_determinant"]) == -396718580736
assert exact_det != 0
result = {
    "status": "PASS_independent_certificate_review",
    "scope": "Existing center/incidence certificates and one saved Jacobian; no new search",
    "inversion_certificate": {
        "triples": len(triples), "collinear": len(triples) - len(covered),
        "noncollinear_triples_covered": len(covered), "distinct_centers": len(seen_centers),
        "dispositions": dict(dispositions),
        "survivor_global_distance_range": [min(global_counts), max(global_counts)],
        "survivor_collinear_triple_range": [min(line_counts), max(line_counts)]
    },
    "jacobian_certificate": {
        "symbolic_equations": len(equations), "matrix_shape": list(J.shape),
        "null_pairings": 480, "nullvector_independence_determinant": str(null_det),
        "independent_35_minor_determinant": str(exact_det),
        "rank_lower_bound": 35, "rank_upper_bound": 35, "nullity": 4,
        "determinant_method": "SymPy domain Gaussian elimination, no imported author helpers"
    },
    "limits": "Source inversion orbit and local similarity rigidity only; Erdős1082(i) unresolved"
}
(HERE / "geometry_review_checks.json").write_text(json.dumps(result, indent=2) + "\n",
                                                 encoding="utf-8")
print(json.dumps(result, indent=2))

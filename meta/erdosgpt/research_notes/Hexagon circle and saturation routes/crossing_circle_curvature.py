"""One exact crossing-line exposed-face diagnostic; no search on import."""
from itertools import permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".research-tools" / "python"))
import sympy as s


def clean(v):
    return s.cancel(s.expand_complex(v))


def curvature(p, r, q, t, u1, u2):
    p, r, q, t = s.diag(*p), s.diag(*r), s.diag(*q), s.diag(*t)
    r, t = u1*r*u1.H, u2*t*u2.H
    a1, a2 = (p-r).adjugate(), (q-t).adjugate()
    b1, b2 = r.det()*p-p.det()*r, t.det()*q-q.det()*t
    # Column-major vec(X); coefficient of Im(z) in Im(d_2/z^2).
    return (s.kronecker_product(b2.T, a1) -
            s.kronecker_product(a2.T, b1)).applyfunc(clean)


def main():
    p, r = [s.Integer(1), s.Integer(4)], [s.Integer(2), s.Integer(3)]
    q, t = [s.Integer(4), s.Integer(5)], [s.Integer(1), s.Rational(5, 4)]
    z = s.I
    rotation = s.Matrix([[3, -4], [4, 3]])/5
    a, b = p+[z*v for v in q], [-v for v in r]+[-z*v for v in t]
    perms = list(permutations(range(4)))
    products = [s.prod(a[i]+b[perm[i]] for i in range(4)).expand() for perm in perms]
    support = [clean(s.im(value/z**2)) for value in products]
    preserving = [i for i, perm in enumerate(perms) if set(perm[:2]) == {0, 1}]
    assert len(preserving) == 4
    assert all(support[i] == 0 for i in preserving)
    assert all(support[i] < 0 for i in range(24) if i not in preserving)
    matrix = curvature(p, r, q, t, rotation, rotation)
    assert matrix == matrix.H
    leading_negative_minors = [clean((-matrix[:i, :i]).det()) for i in range(1, 5)]
    record = {
        "spectra_a": list(map(str, a)), "spectra_b": list(map(str, b)),
        "rotation": [[str(v) for v in row] for row in rotation.tolist()],
        "all_twentyfour_vertex_products": list(map(str, products)),
        "all_normalized_support_values": list(map(str, support)),
        "preserving_permutation_indices": preserving,
        "curvature_matrix_column_major": [[str(v) for v in row] for row in matrix.tolist()],
        "negative_leading_principal_minors": list(map(str, leading_negative_minors)),
        "negative_definite": all(v > 0 for v in leading_negative_minors),
    }
    # A separate direct commutator expansion checks two complex directions.
    u0 = s.diag(rotation, rotation)
    A, B = s.diag(*a), u0*s.diag(*b)*u0.H
    H = A+B
    j = H.inv()
    directions = [s.Matrix([[1, 0], [0, 0]]),
                  s.Matrix([[1, s.I], [1+s.I, 2-s.I]])]
    checks = []
    for x in directions:
        k = s.BlockMatrix([[s.zeros(2), x], [-x.H, s.zeros(2)]]).as_explicit()
        first = k*B-B*k
        second = (k*first-first*k)/2
        d2 = clean(H.det()*(s.trace(j*second) +
                           (s.trace(j*first)**2-s.trace(j*first*j*first))/2))
        vector = s.Matrix([x[i, j] for j in range(2) for i in range(2)])
        predicted = clean((vector.H*matrix*vector)[0])
        actual = clean(s.im(d2/z**2))
        assert predicted == actual
        checks.append({"direction": [[str(v) for v in row] for row in x.tolist()],
                       "predicted": str(predicted), "direct": str(actual)})
    record["direct_commutator_checks"] = checks
    record["status"] = "PASS"
    record["scope"] = "One genuinely crossing-line face; no full MOC result"
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(record, indent=2), flush=True)


if __name__ == "__main__":
    main()

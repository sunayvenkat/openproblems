"""One structured concentric-circle exposed-face diagnostic, not a grid."""
from itertools import permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".research-tools" / "python"))
import sympy as s


def clean(v):
    return s.cancel(s.expand_complex(v))


def unit(t):
    return clean((1+s.I*t)/(1-s.I*t))


def cross_matrix(A1, B1, A2, B2, zeta):
    j1, j2 = (A1+B1).inv(), (A2+B2).inv()
    eye = s.eye(2)
    kron = s.kronecker_product
    m = (kron(B2.T, j1) - kron(eye, (B1*j1+j1*B1)/2)
         + kron(j2.T, B1) - kron(((B2*j2+j2*B2)/2).T, eye)
         - kron((B2*j2*B2).T, j1) + kron((B2*j2).T, B1*j1)
         + kron((j2*B2).T, j1*B1) - kron(j2.T, B1*j1*B1))
    m = (zeta*(A1+B1).det()*(A2+B2).det()*m).applyfunc(clean)
    return ((m-m.H)/(2*s.I)).applyfunc(clean)


def main():
    family = sys.argv[1] if len(sys.argv) > 1 else "ordered"
    if family == "ordered":
        a1 = [unit(s.Rational(1, 5)), unit(s.Rational(2, 5))]
        c1 = [unit(0), unit(s.Rational(1, 10))]
        # Fully crossed support has a positive R^2 leading term at this phase.
        # R=2 failed that face test; choose one separated radius, R=10.
        radius = s.Integer(10)
        w = radius*s.Rational(1, 5)*(3+4*s.I)
        a2, c2 = [clean(w*v) for v in a1], [clean(w*v) for v in c1]
    elif family == "nested":
        # Opposite inner arcs and a positive/negative outer arc pair.
        radius = s.Integer(2)
        a1 = [unit(-s.Rational(1, 2)), unit(s.Rational(1, 2))]
        c1 = [unit(-s.Rational(1, 10)), unit(s.Rational(1, 10))]
        a2 = [radius*unit(s.Rational(1, 5)), radius*unit(s.Rational(3, 10))]
        c2 = [radius*unit(-s.Rational(3, 10)), radius*unit(-s.Rational(1, 5))]
    else:
        raise ValueError("Only the two fixed analytically motivated families are defined")
    a, b = a1+a2, [-v for v in c1+c2]
    u1 = s.Matrix([[3, -4], [4, 3]])/5
    u2 = s.Matrix([[5, -12], [12, 5]])/13
    p = (a[0]+b[0])*(a[1]+b[1])
    q = (a[2]+b[2])*(a[3]+b[3])
    zeta = clean(1/(p*q))
    perms = list(permutations(range(4)))
    products = [clean(s.prod(a[i]+b[perm[i]] for i in range(4))) for perm in perms]
    support = [clean(s.im(zeta*v)) for v in products]
    preserving = [i for i, perm in enumerate(perms) if set(perm[:2]) == {0, 1}]
    assert all(support[i] == 0 for i in preserving)
    other = [support[i] for i in range(24) if i not in preserving]
    if all(v > 0 for v in other):
        zeta, support = -zeta, [-v for v in support]
        other = [-v for v in other]
    record = {
        "family": family, "radius": int(radius),
        "spectra_a": list(map(str, a)), "spectra_b": list(map(str, b)),
        "support_multiplier": str(zeta), "preserving_permutation_indices": preserving,
        "all_twentyfour_support_values": list(map(str, support)),
        "genuine_exposed_face": all(v < 0 for v in other),
    }
    if not record["genuine_exposed_face"]:
        record["status"] = "FACE_REJECTED"
    else:
        A1, A2 = s.diag(*a1), s.diag(*a2)
        B1, B2 = -u1*s.diag(*c1)*u1.H, -u2*s.diag(*c2)*u2.H
        matrix = cross_matrix(A1, B1, A2, B2, zeta)
        assert matrix == matrix.H
        minors = [clean((-matrix[:i, :i]).det()) for i in range(1, 5)]
        record["curvature_matrix"] = [[str(v) for v in row] for row in matrix.tolist()]
        record["negative_leading_principal_minors"] = list(map(str, minors))
        record["negative_definite"] = all(v > 0 for v in minors)
        H, B = s.diag(A1+B1, A2+B2), s.diag(B1, B2)
        j = H.inv()
        checks = []
        for x in (s.Matrix([[1, 0], [0, 0]]), s.Matrix([[1, s.I], [1+s.I, 2-s.I]])):
            k = s.BlockMatrix([[s.zeros(2), x], [-x.H, s.zeros(2)]]).as_explicit()
            first = k*B-B*k
            second = (k*first-first*k)/2
            coefficient = clean(H.det()*(s.trace(j*second) +
                                (s.trace(j*first)**2-s.trace(j*first*j*first))/2))
            vector = s.Matrix([x[i, j] for j in range(2) for i in range(2)])
            predicted = clean((vector.H*matrix*vector)[0])
            actual = clean(s.im(zeta*coefficient))
            assert predicted == actual
            checks.append({"predicted": str(predicted), "direct": str(actual)})
        record["direct_commutator_checks"] = checks
        record["status"] = "PASS"
    record["scope"] = "One structured concentric-circle configuration; no full MOC solution"
    output = Path(__file__).with_suffix(".json") if family == "ordered" else (
        Path(__file__).with_name("concentric_circle_nested.json"))
    output.write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(record, indent=2), flush=True)


if __name__ == "__main__":
    main()

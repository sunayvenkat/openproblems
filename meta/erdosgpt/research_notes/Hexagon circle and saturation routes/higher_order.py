"""One exact observed 3+1 face and its complete cross-coupling curvature."""
from itertools import permutations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".research-tools" / "python"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "Hexagon boundary jet attacks"))
import sympy as S
from boundary_jet_lp import clean, data, determinant


def rational_three_block():
    return S.Matrix([[0, S.Rational(5, 13), S.Rational(12, 13)],
                     [S.Rational(3, 5), -S.Rational(48, 65), S.Rational(4, 13)],
                     [S.Rational(4, 5), S.Rational(36, 65), -S.Rational(3, 13)]])


def check():
    block = rational_three_block()
    assert block*block.H == S.eye(3)
    rows, cols, isolated_row, isolated_col = [0, 2, 3], [0, 1, 2], 1, 3
    unitary = S.zeros(4)
    for i, row in enumerate(rows):
        for j, col in enumerate(cols):
            unitary[row, col] = block[i, j]
    unitary[isolated_row, isolated_col] = 1
    assert unitary*unitary.H == S.eye(4)
    source = json.loads((Path(__file__).parent.parent / "Hexagon boundary jet attacks" /
                         "jet_facets.json").read_text(encoding="utf-8"))
    facet = source["facets"][5]
    normal = S.Matrix(facet["full_nine_coordinate_normal"])
    a0, b0 = [0, 1, 2, 3], [0, -1, -2, -3]
    target, vertices, perms = data(a0, b0, unitary)
    assert (normal.T*target)[0] == facet["bound"]
    assert max(normal.T*vertices) == facet["bound"]
    weights = []
    for p in perms:
        sign = (-1)**sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4))
        weight = clean(sign*S.prod(unitary[i, p[i]] for i in range(4))/unitary.det())
        assert weight >= 0
        if weight:
            assert (normal.T*vertices)[perms.index(p)] == facet["bound"]
            weights.append({"permutation_one_based": [i+1 for i in p], "weight": str(weight)})
    assert len(weights) == 4 and sum(S.Rational(x["weight"]) for x in weights) == 1

    t = S.symbols("t", real=True)
    a = [a0[i]+t*normal[1+i] for i in range(4)]
    b = [b0[i]+t*normal[5+i] for i in range(4)]
    A = S.diag(*(a[i] for i in rows))
    B = block*S.diag(*(b[j] for j in cols))*block.H
    alpha, beta = a[isolated_row], b[isolated_col]
    total, T, M = alpha+beta, beta*S.eye(3)-B, A+B
    adj = M.adjugate()
    Q = (total*(T*adj+adj*T)/2-M.det()*T-T*adj*T).applyfunc(S.expand)
    assert Q == Q.T
    C = (normal[0]*Q.subs(t, 0)+Q.diff(t).subs(t, 0)).applyfunc(S.factor)
    principal = [S.factor(C[:k, :k].det()) for k in (1, 2, 3)]
    assert principal[0] < 0 and principal[1] > 0 and principal[2] < 0

    # Check the full complex-spectrum coefficient without dividing by det(M).
    substitutions = {t: S.I/S.Integer(100)}
    A1, B1 = A.subs(substitutions), B.subs(substitutions)
    al1, be1 = alpha.subs(substitutions), beta.subs(substitutions)
    base_A, base_B = S.diag(A1, al1), S.diag(B1, be1)
    v = S.Matrix([1, S.I, 1+S.I])
    generator = S.zeros(4)
    generator[:3, 3] = v
    generator[3, :3] = -v.H
    first = 2*(generator*base_B-base_B*generator)
    second = 2*(generator*(generator*base_B-base_B*generator) -
                (generator*base_B-base_B*generator)*generator)
    matrix = base_A+base_B
    coefficient = S.Integer(0)
    for j in range(4):
        changed = matrix.copy()
        changed[:, j] = second[:, j]
        coefficient += determinant(changed)
    for j in range(4):
        for k in range(j+1, 4):
            changed = matrix.copy()
            changed[:, j], changed[:, k] = first[:, j], first[:, k]
            coefficient += determinant(changed)
    assert clean(coefficient-4*(v.H*Q.subs(substitutions)*v)[0]) == 0

    # The s=0 simplification holds as an independent matrix identity.
    Q_zero = (-M.det()*(-B)-(-B)*adj*(-B)).applyfunc(S.expand)
    assert (Q_zero-B*adj*A).applyfunc(S.expand) == S.zeros(3)
    output = {
        "status": "PASS", "full_listed_problem_resolved": False,
        "facet_id": 5, "source_normal": list(map(str, normal)), "bound": facet["bound"],
        "unitary": [[str(v) for v in row] for row in unitary.tolist()],
        "source_first_jet_excess": "0", "all_twentyfour_vertex_bounds_verified": True,
        "global_convex_permutation_weights": weights,
        "coupling_matrix_C_limit": [[str(v) for v in row] for row in C.tolist()],
        "negative_definite_leading_principal_minors": list(map(str, principal)),
        "complex_spectrum_delta_squared_coefficient_identity": True,
        "s_zero_Q_equals_B_adjugate_M_A": True,
        "scope": "Local exclusion for this exact 3+1 face and fixed spectral direction; no universal claim",
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2)+"\n",
                                                encoding="utf-8")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    check()

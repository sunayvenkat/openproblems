"""One fixed completion diagnostic; no search over degrees or input sizes."""
from fractions import Fraction as F
from itertools import combinations
import json
from math import comb, lcm
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp


def subsets(n):
    return range(1 << n)


def euler_polynomial(n, facets):
    faces = {0}
    for facet in facets:
        mask = sum(1 << v for v in facet)
        faces.update(s for s in subsets(n) if s & ~mask == 0)
    return {s: (-1)**(s.bit_count()+1) for s in faces if s}


def values(n, coefficients):
    return [sum(c for face, c in coefficients.items() if face & ~s == 0)
            for s in subsets(n)]


def idempotence_residual(coefficients):
    out = {}
    for a, ca in coefficients.items():
        for b, cb in coefficients.items():
            out[a | b] = out.get(a | b, 0)+ca*cb
    for a, ca in coefficients.items():
        out[a] = out.get(a, 0)-ca
    return {a: c for a, c in out.items() if c}


def layer_values(n, degrees, totals):
    return [F(k)+sum(F(m*comb(k, j), comb(n, j)) if k >= j else F(0)
                     for j, m in zip(degrees, totals)) for k in range(n+1)]


def main():
    facets = [(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
              (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)]
    coefficients = euler_polynomial(6, facets)
    truth = values(6, coefficients)
    assert set(truth) == {0, 1} and truth[0] == 0
    assert all(truth[1 << i] == 1 for i in range(6))
    assert not idempotence_residual(coefficients)
    assert max(s.bit_count() for s in coefficients) == 3
    bad = euler_polynomial(4, list(combinations(range(4), 2)))
    assert values(4, bad)[-1] == -2
    assert idempotence_residual(bad) == {15: 6}

    # Prescribed single case: n=10,d=4, excluded for actual Boolean functions
    # by the cited known bound B4<=9. Test only the weaker layer constraints.
    n, degrees = 10, [2, 3, 4]
    common = lcm(*(comb(n, j) for j in degrees))
    rows = np.array([[common*comb(k, j)//comb(n, j) if k >= j else 0
                      for j in degrees] for k in range(2, n+1)], dtype=float)
    low = np.array([-common*k for k in range(2, n+1)], dtype=float)
    high = np.array([common*(1-k) for k in range(2, n+1)], dtype=float)
    # Every pair coefficient is -1 or -2 in standard form. General Boolean
    # finite differences give the other safe aggregate coefficient bounds.
    lower = np.array([-2*comb(n, 2), 0, -8*comb(n, 4)], dtype=float)
    upper = np.array([-comb(n, 2), 4*comb(n, 3), 8*comb(n, 4)], dtype=float)
    lp = linprog(np.zeros(3), A_ub=np.vstack([rows, -rows]),
                 b_ub=np.r_[high, -low], bounds=list(zip(lower, upper)), method="highs")
    record = {"rp2_six_variable_control": {"degree": 3, "sensitivity_at_zero": 6,
                "all_64_values_Boolean": True, "idempotence_exact": True,
                "facets_zero_based": facets},
              "odd_minimal_nonfaces_insufficient": {"ground_size": 4,
                "complex": "complete one-skeleton", "full_set_Euler_value": -2,
                "union_convolution_residual": {"15": 6}},
              "fixed_layer_relaxation_case": {"inputs": n, "degree": 4,
                "LP_status": int(lp.status), "LP_message": lp.message}}
    if lp.success:
        totals = [F(float(v)).limit_denominator(10**6) for v in lp.x]
        levels = layer_values(n, degrees, totals)
        assert all(0 <= p <= 1 for p in levels)
        record["fixed_layer_relaxation_case"]["rational_aggregate_coefficients"] = list(map(str, totals))
        record["fixed_layer_relaxation_case"]["exact_layer_averages"] = list(map(str, levels))
    integer = milp(np.zeros(3), integrality=np.ones(3),
                   bounds=Bounds(lower, upper), constraints=LinearConstraint(rows, low, high),
                   options={"time_limit": 10})
    record["fixed_layer_relaxation_case"].update(integer_status=int(integer.status),
                                                integer_message=integer.message)
    if integer.success:
        totals = [int(round(v)) for v in integer.x]
        levels = layer_values(n, degrees, totals)
        assert all(0 <= p <= 1 for p in levels)
        assert all((comb(n, k)*p).denominator == 1 for k, p in enumerate(levels))
        record["fixed_layer_relaxation_case"]["integer_aggregate_coefficients"] = totals
        record["fixed_layer_relaxation_case"]["integral_layer_counts"] = [
            int(comb(n, k)*p) for k, p in enumerate(levels)]
        record["fixed_layer_relaxation_case"]["integer_exact_layer_averages"] = list(map(str, levels))
    record["status"] = "PASS"
    record["scope"] = ("Exact controls for Euler idempotence and one weaker layer relaxation; "
                       "not a new all-degree Boolean theorem or a target counterexample")
    Path(__file__).with_suffix(".json").write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(record, indent=2), flush=True)


if __name__ == "__main__":
    main()

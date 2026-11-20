"""One four-coordinate symbolic control; no rank or parameter search."""
from itertools import combinations
from pathlib import Path
import json

import sympy as s


def pfaffian(a):
    n = a.rows
    if n == 0:
        return s.Integer(1)
    if n % 2:
        return s.Integer(0)
    return s.expand(sum(
        (-1) ** (j + 1) * a[0, j] *
        pfaffian(a.extract([k for k in range(n) if k not in (0, j)],
                          [k for k in range(n) if k not in (0, j)]))
        for j in range(1, n)
    ))


n = 4
x = s.symbols("x1:5")
t = s.symbols("t1:4")
k = s.zeros(n)
for i in range(n):
    for j in range(i + 1, n):
        k[i, j] = 1 + t[i] if j == i + 1 else 1
        k[j, i] = -k[i, j]
border = s.zeros(n + 1)
border[1:, 1:] = k
for i in range(1, n + 1):
    border[0, i], border[i, 0] = -1, 1

f_poly = 0
for count in range(n + 1):
    for indices in combinations(range(n), count):
        if count % 2:
            selected = [0] + [i + 1 for i in indices]
            coefficient = pfaffian(border.extract(selected, selected))
        else:
            coefficient = pfaffian(k.extract(indices, indices))
        f_poly += coefficient * s.prod(x[i] for i in indices)

matching_poly = s.prod(1 - z for z in x)
for i in range(3):
    matching_poly += t[i] * x[i] * x[i + 1] * s.prod(
        1 - x[j] for j in range(n) if j not in (i, i + 1)
    )
matching_poly += t[0] * t[2] * s.prod(x)
assert s.expand(f_poly - matching_poly) == 0

specialized = s.expand(f_poly.subs(dict(zip(t, (-1, 0, 1)))))
values = []
for mask in range(1 << n):
    value = int(specialized.subs({x[i]: int(mask >> i & 1) for i in range(n)}))
    assert value in (-1, 0, 1)
    values.append(value)
truth = [1 - value * value for value in values]
coefficients = truth[:]
for i in range(n):
    for mask in range(1 << n):
        if mask >> i & 1:
            coefficients[mask] -= coefficients[mask ^ (1 << i)]
assert truth[0] == 0 and all(truth[1 << i] == 1 for i in range(n))
assert coefficients[-1] == -4
degree = max(mask.bit_count() for mask, value in enumerate(coefficients) if value)
assert degree == n

unit_border = s.Matrix([[0, 1, 1, 1], [-1, 0, -1, 1],
                       [-1, 1, 0, 1], [-1, -1, -1, 0]])
unit_values = []
for count in (0, 2, 4):
    for indices in combinations(range(4), count):
        value = int(pfaffian(unit_border.extract(indices, indices)))
        assert abs(value) == 1
        unit_values.append(value)
assert unit_border[1, 2] * unit_border[1, 3] * unit_border[2, 3] == -1

result = {
    "status": "PASS",
    "scope": "one four-coordinate symbolic identity, one 16-input ternary/Boolean control, one exact character-classification countercontrol",
    "symbolic_matching_identity": True,
    "parameters": [-1, 0, 1],
    "ternary_values_by_mask": values,
    "boolean_values_by_mask": truth,
    "boolean_coefficients_by_mask": coefficients,
    "degree": degree,
    "sensitivity_at_zero": n,
    "active_path_matching_count": 4,
    "top_coefficient": coefficients[-1],
    "unit_border_even_pfaffians": unit_values,
    "pair_character_product_countercontrol": -1
}
Path(__file__).with_name("odd_identity.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({key: result[key] for key in ("status", "scope", "degree", "sensitivity_at_zero", "top_coefficient")}))

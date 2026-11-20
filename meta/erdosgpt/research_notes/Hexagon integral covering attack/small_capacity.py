"""Find and independently check a small polychromatic colouring certificate."""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array

N, h, q = map(int, sys.argv[1:]) if len(sys.argv) > 1 else (6, 4, 10)
sets = [a for a in range(1 << N) if a.bit_count() <= h]
index = {a: i for i, a in enumerate(sets)}
rows, cols, values, lower, upper = [], [], [], [], []

def constraint(variables, lo, hi):
    row = len(lower)
    for variable in variables:
        rows.append(row)
        cols.append(variable)
        values.append(1.0)
    lower.append(lo)
    upper.append(hi)

for i in range(len(sets)):
    constraint((i * q + c for c in range(q)), 1, 1)
for elements in combinations(range(N), h):
    cube = sum(1 << a for a in elements)
    members = [a for a in sets if a & cube == a]
    for c in range(q):
        constraint((index[a] * q + c for a in members), 1, np.inf)

size = len(sets) * q
ub = np.ones(size)
for i in range(len(sets)):
    for c in range(i + 1, q):
        ub[i * q + c] = 0
matrix = coo_array((values, (rows, cols)), shape=(len(lower), size)).tocsc()
result = milp(np.zeros(size), integrality=np.ones(size), bounds=Bounds(0, ub),
              constraints=LinearConstraint(matrix, lower, upper),
              options={"time_limit": 30})
print(result.message, flush=True)
if result.x is not None:
    colouring = {a: int(np.argmax(result.x[i*q:(i+1)*q]))
                 for i, a in enumerate(sets)}
    for cube in range(1 << N):
        if cube.bit_count() == h:
            assert {colouring[a] for a in sets if a & cube == a} == set(range(q))
    output = {"N": N, "h": h, "q": q, "colouring": colouring}
    Path(__file__).with_name(f"capacity_{N}_{h}_{q}.json").write_text(
        json.dumps(output, indent=2), encoding="utf-8")
    print("Exact integer certificate checked for every required cube.", flush=True)

"""One bounded deterministic eigenvalue-payoff fit to Drury's compound facet."""

import json
import time
from fractions import Fraction
from itertools import permutations
from math import prod
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


s = ((0, 1, 1, 1), (-1, 0, 1, -1),
     (-1, -1, 0, 1), (-1, 1, -1, 0))
m = [[int(i == j) + 4 * s[i][j] for j in range(4)] for i in range(4)]
assert [[sum(m[i][k] * m[j][k] for k in range(4)) for j in range(4)]
        for i in range(4)] == [[49 * int(i == j) for j in range(4)]
                              for i in range(4)]
subsets = ((0, 1), (0, 2), (0, 3), (2, 3), (1, 3), (1, 2))
d = ((0, 0, 0, 1, 0, 0), (1, 0, 0, 1, 1, 0),
     (0, 0, -1, 0, 0, 0), (0, 0, 0, 0, 0, 0),
     (0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0))
perms = list(permutations(range(4)))
weights_numerator = []
target = []
for p in perms:
    inversions = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
    weights_numerator.append((-1) ** inversions * prod(m[i][p[i]] for i in range(4)))
    target.append(sum(d[j][i] for i, subset in enumerate(subsets)
                      for j, image in enumerate(subsets)
                      if {p[k] for k in subset} == set(image)))
assert sum(weights_numerator) == 2401
assert sum(map(abs, weights_numerator)) == 2913
assert max(target) == 1 and target.count(1) == 13
assert sum(w * t for w, t in zip(weights_numerator, target)) == 2559
weights = np.array(weights_numerator) / 2401
target = np.array(target)
perms = np.array(perms)
rows = np.arange(4)


def unpack(x):
    parameters = x[:10:2] + 1j * x[1:10:2]
    return (np.array([0, 1, parameters[0], parameters[1]]),
            np.array([1, *parameters[2:]]), x[10] + 1j * x[11], x[12])


def values_and_jacobian(x):
    a, b, zeta, offset = unpack(x)
    factors = a[None, :] + b[perms]
    z = np.prod(factors, axis=1)
    omitted = np.stack([np.prod(factors[:, rows != i], axis=1)
                        for i in rows], axis=1)
    derivatives = [omitted[:, 2], omitted[:, 3]]
    derivatives += [omitted[np.arange(24), np.argmax(perms == j, axis=1)]
                    for j in (1, 2, 3)]
    jac = np.empty((24, 13))
    for j, derivative in enumerate(derivatives):
        derivative = zeta * derivative
        jac[:, 2 * j] = derivative.real
        jac[:, 2 * j + 1] = -derivative.imag
    jac[:, 10], jac[:, 11], jac[:, 12] = z.real, -z.imag, -1
    return (zeta * z).real - offset - target, jac, z


started = time.monotonic()
deadline = started + 45
best = None
records = []


def residual(x):
    global best
    values, _, z = values_and_jacobian(x)
    error = float(np.max(np.abs(values)))
    if best is None or error < best[0]:
        best = (error, x.copy())
    if time.monotonic() >= deadline:
        raise TimeoutError("45-second bound reached")
    return values


seeds = [(1j, -1j, -1, 1j, -1j),
         (2, 2j, -1 + 1j, -2, 1 - 1j),
         (-2 + 1j, 1 - 2j, -1 - 1j, 2 + 1j, -1j),
         (1 + 1j, 1 - 1j, 2, -2j, -1 + 1j),
         (-1, 2, 1j, -1j, -2),
         (2j, -2j, -2, 3, 1 + 1j)]
for index, seed in enumerate(seeds):
    initial = np.zeros(13)
    initial[:10:2] = np.real(seed)
    initial[1:10:2] = np.imag(seed)
    initial[10:12] = (1, 0.4 if index % 2 else -0.4)
    initial[12] = float(np.mean(values_and_jacobian(initial)[0]))
    if index == 0:
        analytic = values_and_jacobian(initial)[1]
        numerical = np.column_stack([
            (values_and_jacobian(initial + np.eye(13)[j] * 1e-6)[0]
             - values_and_jacobian(initial - np.eye(13)[j] * 1e-6)[0]) / 2e-6
            for j in range(13)])
        assert np.max(np.abs(analytic - numerical)) < 1e-5
    try:
        fit = least_squares(residual, initial,
                            jac=lambda x: values_and_jacobian(x)[1],
                            max_nfev=3000, xtol=1e-11, ftol=1e-11, gtol=1e-11)
        record = {"seed": index, "nfev": fit.nfev,
                  "l2_residual": float(np.linalg.norm(fit.fun)),
                  "max_residual": float(np.max(np.abs(fit.fun)))}
        records.append(record)
        print(json.dumps(record), flush=True)
    except TimeoutError:
        records.append({"seed": index, "status": "time bound"})
        break

error, x = best
a, b, zeta, offset = unpack(x)
_, _, z = values_and_jacobian(x)
gap = float((zeta * np.dot(weights, z)).real - np.max((zeta * z).real))
encode = lambda v: [[float(t.real), float(t.imag)] for t in v]
result = {"full_solution": False, "elapsed_seconds": time.monotonic() - started,
          "fixed_unitary_numerator": m, "fixed_unitary_denominator": 7,
          "compound_facet_value": str(Fraction(2559, 2401)),
          "sufficient_max_error": str(Fraction(79, 2657)),
          "deterministic_fits": records, "best_max_residual": error,
          "best_a": encode(a), "best_b": encode(b),
          "best_zeta": encode([zeta])[0], "best_offset": float(offset),
          "observed_scalar_separation": gap,
          "candidate_requires_exact_verification": gap > 1e-8,
          "limitations": "Fixed unitary, six deterministic seeds, finite optimization; no nonexistence claim."}
Path(__file__).with_name("normal_facet_fit.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result), flush=True)

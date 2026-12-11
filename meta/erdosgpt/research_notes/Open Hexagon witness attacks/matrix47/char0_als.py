"""Try rank-47 complex decompositions from an exactly checked rank-48 seed.

Numerical candidates require subsequent exact certification. Failure of these
starts is not a lower bound on tensor rank.
"""
import ast
import hashlib
import itertools
import json
import os
from pathlib import Path
import re
import sys
import time

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from fractions import Fraction

HERE = Path(__file__).resolve().parent
TARGET = np.zeros((16, 16, 16), dtype=np.int64)
for i, j, k in itertools.product(range(4), repeat=3):
    TARGET[4*i+j, 4*j+k, 4*k+i] = 1


def read_seed():
    path = HERE / "4x4x4_LRP.mpl"
    blocks = re.findall(r"Matrix\((\d+),\s*(\d+),\s*(\[\[.*?\]\])\)", path.read_text())
    assert len(blocks) == 3
    matrices = []
    for rows, columns, body in blocks:
        quoted = re.sub(r"(-?\d+/\d+)", r'"\1"', body)
        values = [[Fraction(x) for x in row] for row in ast.literal_eval(quoted)]
        assert len(values) == int(rows) and all(len(row) == int(columns) for row in values)
        matrices.append(values)
    assert [np.shape(m) for m in matrices] == [(48, 16), (48, 16), (16, 48)]
    left = np.array(matrices[0], dtype=np.int64)
    right = np.array(matrices[1], dtype=np.int64)
    assert all(x.denominator == 1 for m in matrices[:2] for row in m for x in row)
    assert all((8*x).denominator == 1 for row in matrices[2] for x in row)
    output8 = np.array([[int(8*x) for x in row] for row in matrices[2]], dtype=np.int64).T
    for flags in itertools.product((False, True), repeat=3):
        factors = [m.reshape(48, 4, 4).transpose(0, 2, 1).reshape(48, 16)
                   if transposed else m for m, transposed in zip((left, right, output8), flags)]
        expanded8 = np.einsum("ra,rb,rc->abc", *factors, optimize=True)
        if np.array_equal(expanded8, 8*TARGET):
            seed = np.stack(factors, axis=1).astype(np.complex128)
            seed[:, 2] /= 8
            return seed, {"source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                          "transpose_factors": flags, "verified_integer_tensor_entries": 4096}
    raise AssertionError("Published LRP convention did not match the cyclic tensor")


def expansion(factors):
    return np.einsum("ra,rb,rc->abc", *factors.transpose(1, 0, 2), optimize=True)


def update(second, third):
    design = np.einsum("ra,rb->abr", second, third).reshape(256, len(second))
    return np.linalg.lstsq(design, TARGET.reshape(16, 256).T, rcond=1e-12)[0]


def balance(factors):
    norms = np.maximum(np.linalg.norm(factors, axis=2), 1e-30)
    average = np.exp(np.mean(np.log(norms), axis=1))
    factors *= (average[:, None] / norms)[:, :, None]


def search(seed, drop, iterations):
    rng = np.random.default_rng(4700 + drop)
    factors = np.delete(seed, drop, axis=0)
    factors += 0.01*(rng.standard_normal(factors.shape) + 1j*rng.standard_normal(factors.shape))
    balance(factors)
    initial = np.linalg.norm(expansion(factors) - TARGET)
    first = factors.copy()
    first[:, 0] = update(first[:, 1], first[:, 2])
    assert np.linalg.norm(expansion(first) - TARGET) <= initial + 1e-9
    best, best_at, started = float("inf"), 0, time.monotonic()
    for iteration in range(iterations + 1):
        if iteration % 100 == 0:
            error = float(np.linalg.norm(expansion(factors) - TARGET))
            largest_term = float(np.max(np.prod(np.linalg.norm(factors, axis=2), axis=1)))
            if error < best:
                best, best_at = error, iteration
                np.savez(HERE / f"als_drop{drop}_best.npz", factors=factors,
                         residual=error, iteration=iteration)
            if iteration % 500 == 0 or error < 1e-10:
                print(json.dumps({"drop": drop, "iteration": iteration, "residual": error,
                                  "largest_term_norm": largest_term}), flush=True)
            if error < 1e-10 or largest_term > 1e6:
                break
        factors[:, 0] = update(factors[:, 1], factors[:, 2])
        factors[:, 1] = update(factors[:, 2], factors[:, 0])
        factors[:, 2] = update(factors[:, 0], factors[:, 1])
        balance(factors)
    return {"drop": drop, "initial_residual": float(initial), "best_residual": best,
            "best_iteration": best_at, "elapsed_seconds": time.monotonic() - started}


if __name__ == "__main__":
    seed, provenance = read_seed()
    assert np.array_equal(expansion(seed), TARGET)
    costs = np.prod(np.linalg.norm(seed, axis=2), axis=1)
    drops = [int(i) for i in np.argsort(costs)[:4]]
    iterations = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    print(json.dumps({"seed": provenance, "drops": drops, "iterations": iterations}), flush=True)
    results = [search(seed, drop, iterations) for drop in drops]
    (HERE / "char0_als_results.json").write_text(json.dumps({
        "scope": "Four fixed deleted-term starts; numerical discovery only",
        "provenance": provenance, "iterations": iterations, "results": results,
        "exact_rank47_certificate": False}, indent=2) + "\n")
    print(json.dumps(results), flush=True)

"""Regularized alternating solves for the global border-seed search."""
import json
import time

import deform
from deform import HERE, als, metrics, np, objective, differential


def update(second, third, penalty):
    design = np.einsum("ra,rb->abr", second, third).reshape(256, 47)
    target = als.TARGET.reshape(16, 256).T
    if penalty:
        design = np.vstack((design, np.sqrt(penalty)*np.eye(47)))
        target = np.vstack((target, np.zeros((47, 16))))
    return np.linalg.lstsq(design, target, rcond=1e-12)[0]


if __name__ == "__main__":
    results = []
    for epsilon in (0.1, 0.3):
        factors = np.load(HERE / f"eps{epsilon:g}_penalty0.npz")["factors"]
        for penalty in (1e-4, 1e-6, 1e-8, 0):
            started = time.monotonic()
            old_value = objective(differential.pack(factors), penalty)[0]
            best = float("inf")
            for iteration in range(1500):
                factors[:, 0] = update(factors[:, 1], factors[:, 2], penalty)
                factors[:, 1] = update(factors[:, 2], factors[:, 0], penalty)
                factors[:, 2] = update(factors[:, 0], factors[:, 1], penalty)
                als.balance(factors)
                if iteration == 0:
                    new_value = objective(differential.pack(factors), penalty)[0]
                    assert new_value <= old_value + 1e-7*max(1, old_value)
                if iteration % 300 == 0 or iteration == 1499:
                    current = metrics(factors)
                    if current["residual_norm"] < best:
                        best = current["residual_norm"]
                        np.savez(HERE / f"ridge_eps{epsilon:g}_penalty{penalty:g}_best.npz",
                                 factors=factors, iteration=iteration, **current)
                    if best < 1e-10 or current["largest_term_norm"] > 1e6:
                        break
            record = {"epsilon": epsilon, "penalty": penalty, **metrics(factors),
                      "best_residual_norm": best, "iterations": iteration+1,
                      "elapsed_seconds": time.monotonic()-started,
                      "first_sweep_objective_check": "passed"}
            results.append(record)
            (HERE / "ridge_results.json").write_text(json.dumps({
                "scope": "Two fixed globally deformed seeds; regularized alternating solves",
                "exact_certificate": False, "results": results}, indent=2) + "\n")
            print(json.dumps(record), flush=True)

"""Globally deform a 46-term border scheme plus one term; numerical discovery only."""
import hashlib
import json
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
OLD = HERE.parent.parent / "Open Hexagon witness attacks" / "matrix47"
sys.path.insert(0, str(OLD))
import char0_als as als
import char0_curvature as differential
import numpy as np
from scipy.optimize import minimize


def seed_at(epsilon):
    source = OLD / "smirnov" / "factors.json"
    records = json.loads(source.read_text())
    assert len(records) == 46
    raw = np.array([[[sum(c * epsilon**int(e) for e, c in p.items())
                      for p in vector] for vector in term] for term in records])
    assert raw.shape == (46, 3, 16)
    gamma, alpha, beta = raw.transpose(1, 0, 2)
    factors = np.stack((alpha, beta, gamma.reshape(46, 4, 4)
                        .transpose(0, 2, 1).reshape(46, 16)), axis=1)
    expected = als.TARGET.astype(float).copy()
    for entry in json.loads((OLD / "smirnov" / "error_tensor.json").read_text()):
        c, a, b = entry["coordinate"]
        expected[a, b, 4*(c % 4) + c//4] += sum(
            coefficient * epsilon**int(exponent)
            for exponent, coefficient in entry["polynomial"].items())
    assert np.max(np.abs(als.expansion(factors) - expected)) < 1e-8
    return factors, hashlib.sha256(source.read_bytes()).hexdigest()


def objective(vector, penalty):
    factors = differential.unpack(vector)
    residual = als.expansion(factors) - als.TARGET
    gradient = differential.contract(residual, *factors.transpose(1, 0, 2))
    value = (np.vdot(residual, residual).real
             + penalty*np.vdot(factors, factors).real) / 2
    return float(value), differential.pack(gradient + penalty*factors)


def metrics(factors):
    residual = als.expansion(factors) - als.TARGET
    return {"residual_norm": float(np.linalg.norm(residual)),
            "largest_term_norm": float(np.max(np.prod(np.linalg.norm(factors, axis=2), axis=1))),
            "factor_norm": float(np.linalg.norm(factors))}


if __name__ == "__main__":
    rng = np.random.default_rng(470460)
    results = []
    for epsilon in (0.03, 0.1, 0.3):
        factors46, digest = seed_at(epsilon)
        extra = rng.normal(size=(1, 3, 16)) + 1j*rng.normal(size=(1, 3, 16))
        extra *= epsilon**(1/3) / np.linalg.norm(extra, axis=2)[:, :, None]
        factors = np.concatenate((factors46.astype(complex), extra))
        factors[:46] += 0.003j*rng.normal(size=(46, 3, 16))
        als.balance(factors)
        vector = differential.pack(factors)
        direction = rng.normal(size=len(vector))
        direction /= np.linalg.norm(direction)
        test_penalty, step = 1e-4, 1e-5
        plus = objective(vector + step*direction, test_penalty)[0]
        minus = objective(vector - step*direction, test_penalty)[0]
        derivative = np.dot(objective(vector, test_penalty)[1], direction)
        assert abs((plus-minus)/(2*step) - derivative) < 1e-5*max(1, abs(derivative))
        print(json.dumps({"epsilon": epsilon, "seed_and_gradient_checks": "passed",
                          **metrics(factors)}), flush=True)
        for penalty in (1e-3, 1e-4, 1e-6, 1e-8, 1e-10, 0):
            started = time.monotonic()
            result = minimize(objective, vector, args=(penalty,), jac=True,
                              method="L-BFGS-B", options={"maxiter": 450,
                              "maxls": 30, "ftol": 1e-15, "gtol": 1e-11})
            factors = differential.unpack(result.x)
            als.balance(factors)
            vector = differential.pack(factors)
            label = f"eps{epsilon:g}_penalty{penalty:g}"
            np.savez(HERE / f"{label}.npz", factors=factors)
            record = {"epsilon": epsilon, "penalty": penalty, **metrics(factors),
                      "iterations": int(result.nit), "optimizer_success": bool(result.success),
                      "optimizer_message": str(result.message),
                      "elapsed_seconds": time.monotonic()-started,
                      "factor_file": f"{label}.npz"}
            results.append(record)
            (HERE / "results.json").write_text(json.dumps({
                "source_factors_sha256": digest, "all_47_terms_may_change": True,
                "scope": "Three fixed seeds; norm-penalty continuation",
                "exact_certificate": False, "results": results}, indent=2) + "\n")
            print(json.dumps(record), flush=True)
            if record["residual_norm"] < 1e-10 or record["largest_term_norm"] > 1e6:
                break

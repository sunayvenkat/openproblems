"""Search the dimension-uniform endpoint inequality proposed in the notes.

A negative endpoint derivative alone does not refute Marcus's conjecture.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location(
    "interpolation", Path(__file__).with_name("marcus-gaussian-interpolation.py"))
existing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(existing)
engine = existing.base
np, la = engine.np, engine.la


def endpoint(pol, forms):
    f = pol.product(forms)
    norm = np.vdot(f, f).real
    return existing.derivative(pol, forms) / norm


def pencil(pol, other):
    f = pol.product(other)
    mf = existing.multiplier(pol, f, (pol.m - 1) * pol.k)
    product = mf.conj().T @ mf
    result = existing.pencil(pol, other)
    assert la.norm(result - result.conj().T) < 1e-8 * max(1, la.norm(result))
    return (result + result.conj().T) / 2, product


def run(m, k, r, restarts, cycles, seed):
    start = time.time()
    pol = engine.Polynomials(r, k, m)
    rng = np.random.default_rng(seed)
    dim = len(pol.basis(k))

    def random_forms():
        forms = rng.normal(size=(m, dim)) + 1j * rng.normal(size=(m, dim))
        return forms / la.norm(forms, axis=1)[:, None]

    check = random_forms()
    d, p = pencil(pol, check[:-1])
    direct = endpoint(pol, check)
    quadratic = (np.vdot(check[-1], d @ check[-1]) /
                 np.vdot(check[-1], p @ check[-1])).real
    assert abs(direct - quadratic) < 1e-9
    fixture = engine.Polynomials(2, 2, 2)
    forms = np.zeros((2, len(fixture.basis(2))), dtype=complex)
    forms[0, fixture.basis(2).index((2, 0))] = 1
    forms[1, fixture.basis(2).index((0, 2))] = 1
    assert abs(endpoint(fixture, forms)) < 1e-12
    forms[1] = forms[0]
    assert abs(endpoint(fixture, forms) - 4 / 3) < 1e-12
    print(json.dumps({"self_check": "direct and pencil agree; analytic fixtures pass",
                      "dimension": dim}), flush=True)
    best = float("inf")
    witness = None
    minima = []
    for trial in range(restarts):
        forms = random_forms()
        previous = endpoint(pol, forms)
        for cycle in range(cycles):
            for index in rng.permutation(m):
                d, p = pencil(pol, np.delete(forms, index, axis=0))
                values, vectors = la.eigh(d, p, subset_by_index=(0, 0), driver="gvx")
                forms[index] = vectors[:, 0] / la.norm(vectors[:, 0])
            value = endpoint(pol, forms)
            assert value <= previous + 1e-8
            if abs(previous - value) < 1e-11:
                break
            previous = value
        minima.append(value)
        if value < best:
            best = value
            witness = np.stack((forms.real, forms.imag), axis=-1).tolist()
            print(json.dumps({"trial": trial, "endpoint": best, "cycle": cycle,
                              "marcus_ratio": pol.value(forms)}), flush=True)
        if best < -1e-7:
            break
    result = {"m": m, "k": k, "r": r, "seed": seed,
              "minima": minima, "best": best, "forms": witness,
              "basis": pol.basis(k), "seconds": time.time() - start,
              "scope": "Endpoint inequality only; negative does not by itself refute Marcus."}
    path = Path(f"marcus-endpoint-spectral-{m}-{k}-{r}-{seed}.json")
    path.write_text(json.dumps(result, indent=2))
    print(json.dumps({"file": str(path), "best": best,
                      "seconds": result["seconds"]}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("m", type=int)
    parser.add_argument("k", type=int)
    parser.add_argument("r", type=int)
    parser.add_argument("--restarts", type=int, default=100)
    parser.add_argument("--cycles", type=int, default=50)
    parser.add_argument("--seed", type=int, default=131126)
    args = parser.parse_args()
    assert min(args.m, args.k, args.r) >= 2
    run(args.m, args.k, args.r, args.restarts, args.cycles, args.seed)

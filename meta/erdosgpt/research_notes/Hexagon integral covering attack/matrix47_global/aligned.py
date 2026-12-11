"""Two bounded starts with the extra term fitted to the actual tensor error."""
import json
import time

from deform import HERE, als, metrics, np, seed_at
from ridge import update


def rank_one(target):
    rng = np.random.default_rng(470461)
    best_error, best = float("inf"), None
    for _ in range(12):
        a, b, c = rng.normal(size=(3, 16)) + 1j*rng.normal(size=(3, 16))
        for _ in range(40):
            a = np.einsum("abc,b,c->a", target, b.conj(), c.conj())
            a /= max(np.linalg.norm(a), 1e-30)
            b = np.einsum("abc,a,c->b", target, a.conj(), c.conj())
            b /= max(np.linalg.norm(b), 1e-30)
            c = np.einsum("abc,a,b->c", target, a.conj(), b.conj())
            c /= max(np.linalg.norm(c), 1e-30)
        amplitude = np.einsum("abc,a,b,c->", target, a.conj(), b.conj(), c.conj())
        triple = np.stack((amplitude*a, b, c))[None]
        error = np.linalg.norm(target-als.expansion(triple))
        if error < best_error:
            best_error, best = error, triple.copy()
    assert best_error <= np.linalg.norm(target) + 1e-10
    return best


if __name__ == "__main__":
    results = []
    for epsilon in (0.3, 0.7):
        seed, _ = seed_at(epsilon)
        extra = rank_one(als.TARGET-als.expansion(seed))
        extra[:, 0] *= 1+0.02j
        factors = np.concatenate((seed.astype(complex), extra))
        als.balance(factors)
        print(json.dumps({"epsilon": epsilon, "aligned_start": metrics(factors)}), flush=True)
        for penalty, steps in ((1e-4, 1000), (1e-6, 1000), (0, 4000)):
            started = time.monotonic()
            best = float("inf")
            for iteration in range(steps):
                factors[:, 0] = update(factors[:, 1], factors[:, 2], penalty)
                factors[:, 1] = update(factors[:, 2], factors[:, 0], penalty)
                factors[:, 2] = update(factors[:, 0], factors[:, 1], penalty)
                als.balance(factors)
                if iteration % 500 == 0 or iteration == steps-1:
                    current = metrics(factors)
                    if current["residual_norm"] < best:
                        best = current["residual_norm"]
                        np.savez(HERE / f"aligned_eps{epsilon:g}_penalty{penalty:g}.npz",
                                 factors=factors, iteration=iteration, **current)
                    if best < 1e-10 or current["largest_term_norm"] > 1e6:
                        break
            record = {"epsilon": epsilon, "penalty": penalty, **metrics(factors),
                      "best_residual_norm": best, "iterations": iteration+1,
                      "elapsed_seconds": time.monotonic()-started}
            results.append(record)
            (HERE / "aligned_results.json").write_text(json.dumps({
                "scope": "Two rank-one-error-aligned full-deformation starts",
                "exact_certificate": False, "results": results}, indent=2)+"\n")
            print(json.dumps(record), flush=True)

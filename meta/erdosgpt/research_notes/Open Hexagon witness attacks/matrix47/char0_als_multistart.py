"""Bounded complex ALS starts; a small residual is not an exact certificate."""
import json
from pathlib import Path
import sys

import char0_als as als


if __name__ == "__main__":
    seed, provenance = als.read_seed()
    assert als.np.array_equal(als.expansion(seed), als.TARGET)
    output = Path(__file__).resolve().parent / "multistart"
    output.mkdir(exist_ok=True)
    als.HERE = output
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    rng = als.np.random.default_rng(47048)
    costs = als.np.prod(als.np.linalg.norm(seed, axis=2), axis=1)
    drops = [int(x) for x in als.np.argsort(costs)[:4]]
    results = []
    for noise in (0.03, 0.1, 0.3, 1.0):
        for drop in drops:
            initial = seed + noise * (rng.standard_normal(seed.shape)
                                     + 1j * rng.standard_normal(seed.shape))
            result = als.search(initial, drop, steps)
            result["additional_initial_noise"] = noise
            results.append(result)
            (output / "results.json").write_text(json.dumps({
                "source": provenance,
                "scope": "Sixteen perturbed rank-48 deletion starts",
                "iterations_per_start": steps,
                "results": results,
                "exact_rank47_certificate": False}, indent=2) + "\n")
            print(json.dumps({"finished": len(results), **result}), flush=True)

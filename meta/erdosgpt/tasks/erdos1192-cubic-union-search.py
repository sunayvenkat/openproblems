"""Three-curve FFT diagnostics, with direct integer checks of best witnesses."""

from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".research-tools/python"))
import numpy as np
from scipy.fft import fftn, ifftn


def curve(prime, coefficients):
    a, b = coefficients
    return {(t, a*t*t % prime, b*t*t*t % prime) for t in range(prime)}


def check_witness(prime, coefficients, expected):
    values = set().union(*(curve(prime, pair) for pair in coefficients))
    pair_counts = Counter(tuple((a + b) % prime for a, b in zip(x, y))
                          for x, y in product(values, repeat=2))
    counts = Counter()
    for x, multiplicity in pair_counts.items():
        for y in values:
            counts[tuple((a + b) % prime for a, b in zip(x, y))] += multiplicity
    assert len(counts) == expected["image"]
    assert sum(v*v for v in counts.values()) == expected["energy"]
    assert sum(counts.values()) == len(values) ** 3


def search(prime):
    transforms = {}
    for pair in product(range(1, prime), repeat=2):
        indicator = np.zeros((prime,) * 3)
        for target in curve(prime, pair):
            indicator[target] = 1
        transforms[pair] = fftn(indicator)
    fixed = transforms[(1, 1)]
    keys = [pair for pair in transforms if pair != (1, 1)]
    best_image = -1
    best = None
    full_count = 0
    trials = 0
    started = time.monotonic()
    for left, right in combinations(keys, 2):
        # Distinct curves meet only at zero, which must be counted once.
        transform = fixed + transforms[left] + transforms[right] - 2
        numerical = ifftn(transform ** 3)
        rounded = np.rint(numerical.real)
        assert float(np.max(np.abs(numerical.real - rounded))) < 1e-6
        assert float(np.max(np.abs(numerical.imag))) < 1e-6
        counts = rounded.astype(np.int64)
        assert int(counts.min()) >= 0
        assert int(counts.sum()) == (3 * prime - 2) ** 3
        image = int(np.count_nonzero(counts))
        energy = int((counts * counts).sum())
        if image == prime ** 3:
            full_count += 1
        if image > best_image or (image == best_image and energy < best["energy"]):
            best_image = image
            best = {"coefficients": [(1, 1), left, right], "image": image,
                    "energy": energy, "holes": prime ** 3 - image,
                    "fiber_histogram": dict(sorted(Counter(map(int, counts.flat)).items()))}
        trials += 1
    check_witness(prime, best["coefficients"], best)
    return {"prime": prime, "trials": trials, "full_basis_count": full_count,
            "best": best, "seconds": time.monotonic() - started}


def main():
    results = []
    output = Path(__file__).with_suffix(".json")
    for prime in (5, 7, 11, 13, 17):
        result = search(prime)
        results.append(result)
        output.write_text(json.dumps({
            "full_solution": False,
            "scope": "Three distinct curves (t,a*t^2,b*t^3) over each listed prime field, one normalized to a=b=1. Actual full threefold union sums were checked, with repetitions allowed. Finite examples do not prove a uniform family.",
            "results": results,
        }, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"prime": prime, "trials": result["trials"],
                          "full_basis_count": result["full_basis_count"],
                          "best": {k: v for k, v in result["best"].items()
                                   if k != "fiber_histogram"},
                          "seconds": result["seconds"]}), flush=True)


if __name__ == "__main__":
    main()

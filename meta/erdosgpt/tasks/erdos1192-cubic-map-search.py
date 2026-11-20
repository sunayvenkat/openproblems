"""Finite diagnostic for cubic sum maps, not a solution of #1192."""

from collections import Counter
from itertools import product
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".research-tools/python"))
import numpy as np


def search(prime):
    x, y, z = (v.reshape(-1) for v in np.indices((prime,) * 3, dtype=np.int64))
    first = (x + y + z) % prime
    x2, y2, z2 = (v * v % prime for v in (x, y, z))
    x3, y3, z3 = (v * v * v % prime for v in (x, y, z))
    size = prime ** 3
    best_image = -1
    best_energy = None
    image_examples = []
    image_ties = 0
    trials = 0
    started = time.monotonic()
    for a, c in product(range(1, prime), repeat=2):
        low = first + prime * ((x2 + a * y2 + c * z2) % prime)
        for b, d in product(range(1, prime), repeat=2):
            if (a, b) > (c, d):
                continue
            encoded = low + prime * prime * ((x3 + b * y3 + d * z3) % prime)
            counts = np.bincount(encoded, minlength=size)
            assert int(counts.sum()) == size
            image = int(np.count_nonzero(counts))
            energy = int(counts @ counts)
            if best_energy is None or energy < best_energy:
                best_energy = energy
            if image > best_image:
                best_image = image
                image_examples = []
                image_ties = 0
            if image == best_image:
                image_ties += 1
                if len(image_examples) < 8:
                    histogram = Counter(map(int, counts))
                    image_examples.append({
                        "coefficients": [a, b, c, d],
                        "energy": energy,
                        "fiber_histogram": dict(sorted(histogram.items())),
                    })
            trials += 1
    for example in image_examples:
        a, b, c, d = example["coefficients"]
        direct = Counter(
            ((i + j + k) % prime,
             (i*i + a*j*j + c*k*k) % prime,
             (i*i*i + b*j*j*j + d*k*k*k) % prime)
            for i, j, k in product(range(prime), repeat=3)
        )
        assert len(direct) == best_image
        assert sum(v*v for v in direct.values()) == example["energy"]
        histogram = Counter(direct.values())
        histogram[0] = size - len(direct)
        assert dict(sorted(histogram.items())) == example["fiber_histogram"]
    return {
        "prime": prime,
        "coefficient_trials_up_to_exchanging_second_and_third_curves": trials,
        "max_image": best_image,
        "ambient_size": size,
        "max_coverage_fraction": best_image / size,
        "min_energy": best_energy,
        "max_image_ties": image_ties,
        "max_image_examples": image_examples,
        "seconds": time.monotonic() - started,
    }


def main():
    results = []
    output = Path(__file__).with_suffix(".json")
    for prime in (5, 7, 11, 13, 17):
        result = search(prime)
        results.append(result)
        output.write_text(json.dumps({
            "full_solution": False,
            "map": "(x+y+z,x^2+a*y^2+c*z^2,x^3+b*y^3+d*z^3) modulo p",
            "scope": "All nonzero a,b,c,d at each listed prime, up to swapping the last two curves. Finite data do not establish a uniform construction or nonexistence theorem.",
            "results": results,
        }, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: v for k, v in result.items()
                          if k != "max_image_examples"}), flush=True)


if __name__ == "__main__":
    main()

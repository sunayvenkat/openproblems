"""Exact checks for a pruning obstruction; this does not resolve #1192."""

from collections import Counter
from itertools import product
import json
from pathlib import Path
from random import Random


def energy(values, order, modulus):
    counts = Counter({(0,) * order: 1})
    for _ in range(order):
        following = Counter()
        for total, count in counts.items():
            for value in values:
                target = tuple((x + y) % modulus for x, y in zip(total, value))
                following[target] += count
        counts = following
    assert sum(counts.values()) == len(values) ** order
    return sum(count * count for count in counts.values())


def check_bound(values, prime, depth, order):
    modulus = prime ** depth
    size = len(values)
    assert size
    masses = []
    for level in range(depth + 1):
        coarse = prime ** level
        fibers = Counter(tuple(x % coarse for x in value) for value in values)
        assert len(fibers) <= coarse
        assert max(fibers.values()) <= modulus // coarse
        mass = coarse ** order * sum(count * count for count in fibers.values())
        assert size ** 2 * coarse ** (order - 1) <= mass
        assert mass <= size * modulus * coarse ** (order - 1)
        masses.append(mass)
    width = 1
    while size * prime ** ((order - 1) * width) < 2 * modulus:
        width += 1
    for level in range(width, depth + 1, width):
        assert 2 * (masses[level] - masses[level - width]) >= (
            size ** 2 * prime ** ((order - 1) * level))
    actual = energy(values, order, modulus)
    assert actual * 2 ** order * modulus ** order >= (
        size ** (2 * order) * (2 ** order + depth // width))
    return depth // width


def check():
    rng = Random(119220261115)
    for values, order, modulus in (([(0, 0), (1, 2)], 2, 3),
                                   ([(0, 0, 0), (1, 1, 2)], 3, 4)):
        direct = Counter(tuple(sum(v[i] for v in row) % modulus
                               for i in range(order))
                         for row in product(values, repeat=order))
        assert energy(values, order, modulus) == sum(c * c for c in direct.values())

    cases = bands = 0
    for prime, depths in ((2, range(1, 8)), (3, range(1, 5))):
        for depth in depths:
            modulus = prime ** depth
            for order in (2, 3):
                digits = [{(level, prefix): rng.randrange(prime)
                           for level in range(1, depth + 1)
                           for prefix in range(prime ** level)}
                          for _ in range(order - 1)]
                graph = [tuple([t] + [sum(prime ** (level - 1) *
                                           table[level, t % prime ** level]
                                           for level in range(1, depth + 1))
                                      for table in digits])
                         for t in range(modulus)]
                if modulus <= 8:
                    masks = range(1, 1 << modulus)
                else:
                    masks = [(1 << modulus) - 1]
                    masks += [sum(1 << t for t in range(modulus)
                                  if rng.randrange(4) < cutoff)
                              for cutoff in (1, 2, 3) for _ in range(2)]
                for mask in masks:
                    subset = [v for t, v in enumerate(graph) if mask >> t & 1]
                    if subset:
                        bands += check_bound(subset, prime, depth, order)
                        cases += 1
    result = {"full_solution": False, "exact_subset_cases": cases,
              "exact_conductor_band_checks": bands,
              "scope": "Finite checks of the recorded pruning obstruction only."}
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    check()

"""Exact checks of the finite lifting identities, not a solution of #1192."""

from collections import Counter
from itertools import product
import json
from pathlib import Path


def representations(values, order, modulus=None):
    counts = Counter({0: 1})
    for _ in range(order):
        following = Counter()
        for total, count in counts.items():
            for value in values:
                target = total + value
                if modulus is not None:
                    target %= modulus
                following[target] += count
        counts = following
    return counts


def energy(counts):
    return sum(count * count for count in counts.values())


def check():
    for values in ([], [0], [0, 2], [1, 3, 4]):
        for order in range(1, 5):
            direct = Counter(map(sum, product(values, repeat=order)))
            assert representations(values, order) == direct

    lifting_cases = 0
    covering_cases = 0
    folding_cases = 0
    for modulus in range(2, 8):
        for mask in range(1 << modulus):
            values = [i for i in range(modulus) if mask >> i & 1]
            for order in range(2, 5):
                cyclic = representations(values, order, modulus)
                ordinary = representations(values, order)
                folded = Counter()
                for total, count in ordinary.items():
                    folded[total % modulus] += count
                assert folded == cyclic
                assert energy(ordinary) <= energy(cyclic)
                lifted = {b + shift * modulus for b in values
                          for shift in range(order)}
                lifted_counts = representations(lifted, order)
                assert energy(lifted_counts) <= order ** (2 * order) * energy(cyclic)
                lifting_cases += 1
                if len(cyclic) == modulus:
                    interval = range((order - 1) * modulus, order * modulus)
                    assert all(lifted_counts[n] for n in interval)
                    covering_cases += 1

                # In the reverse implication, a set in [0,2N) is folded.
                doubled = values + [v + modulus for v in values if v % 2]
                doubled_counts = representations(doubled, order)
                folded_set = representations(set(v % modulus for v in doubled),
                                             order, modulus)
                assert energy(folded_set) <= (2 * order + 1) * energy(doubled_counts)
                folding_cases += 1

    signed_curve_cases = []
    for order, primes in ((3, (5, 7, 11, 13, 17, 19)),
                          (4, (5, 7, 11)), (5, (7,))):
        for prime in primes:
            # A mixed-sign solution with its first r-1 moments zero must
            # have last moment zero too (the polynomial-ratio argument).
            curve = [tuple(pow(t, j, prime) for j in range(1, order + 1))
                     for t in range(prime)]
            counts = Counter({(0,) * order: 1})
            signed = set(curve) | {tuple(-x % prime for x in v) for v in curve}
            for _ in range(order):
                following = Counter()
                for total, count in counts.items():
                    for value in signed:
                        following[tuple((a + b) % prime
                                        for a, b in zip(total, value))] += count
                counts = following
            missing = [w for w in range(1, prime)
                       if not counts[(0,) * (order - 1) + (w,)]]
            assert missing
            signed_curve_cases.append({"prime": prime, "order": order,
                                       "missing_last_coordinates": missing})

    dyadic_block_cases = 0
    for order in range(2, 6):
        for modulus in (2 * order, 2 * order + 1):
            values = range((modulus + order - 2) // order + 1)
            assert len(representations(values, order, modulus)) == modulus
            step = modulus // order
            block = {b + shift * modulus + modulus + t * step
                     for b in values for shift in range(order)
                     for t in range(4 * order - 3)}
            block_counts = representations(block, order)
            lower = (2 * order - 1) * modulus
            assert min(block) >= modulus
            assert max(block) < (order + 5) * modulus
            assert all(block_counts[n] for n in range(lower, 2 * lower))
            copies = order * (4 * order - 3)
            assert energy(block_counts) <= copies ** (2 * order) * energy(
                representations(values, order, modulus))
            dyadic_block_cases += 1

    result = {
        "full_solution": False,
        "lifting_cases": lifting_cases,
        "cyclic_bases_with_interval_coverage_checked": covering_cases,
        "folding_cases": folding_cases,
        "dyadic_covering_block_cases": dyadic_block_cases,
        "signed_moment_curve_obstruction": signed_curve_cases,
        "scope": "Finite arithmetic checks support the recorded identities; they do not prove an infinite basis exists.",
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items()
                      if k != "signed_moment_curve_obstruction"}))


if __name__ == "__main__":
    check()

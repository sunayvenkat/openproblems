"""Reproduce the size-61 divisibility count for the five-against-56 split."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, count, islice
from math import prod

from check_witness import is_prime


def reciprocal_sum(primes):
    return sum(Fraction(1, p) for p in primes)


def check_size_61_bounds():
    first62 = tuple(islice(filter(is_prime, count(2)), 62))
    h62 = reciprocal_sum(first62)
    required = tuple(p for p in first62 if h62 - Fraction(1, p) < 2)
    assert required == first62[:21] and required[-1] == 73 and first62[21] == 79

    # A side of at most five primes cannot have all of them at most 73.
    assert 5 * 73**4 < 2**56
    # For a side of at most four, removing its largest prime leaves at most three.
    h61 = h62 - Fraction(1, first62[-1])
    bound = reciprocal_sum((2, 3, 17, 79))
    assert bound < 1 and h61 < Fraction(201, 100) < bound + 1 / bound
    for t in (5, 7, 11, 13):
        r = 5 * t + 6
        assert r in required and (6 * t) % r != 0
    return required


def blocking_primes(core, required):
    m = prod(core)
    a = sum(m // p for p in core)
    return tuple(r for r in required if r not in core and a % r == 0)


def main():
    required = check_size_61_bounds()
    counts = Counter(
        len(blocking_primes((2, *triple), required))
        for triple in combinations(required[1:], 3)
    )
    total = sum(counts.values())
    eliminated = total - counts[0]
    assert blocking_primes((2, 3, 5, 37), required) == (11,)
    assert (total, eliminated, counts[0]) == (1140, 805, 335)

    print("Blocking primes | Four-prime choices")
    for number in sorted(counts):
        print(f"{number:15} | {counts[number]}")
    print(f"{eliminated} of {total} choices eliminated for every fifth prime.")
    print(f"{counts[0]} choices remain after this test.")


if __name__ == "__main__":
    main()

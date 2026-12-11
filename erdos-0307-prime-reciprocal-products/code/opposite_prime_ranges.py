"""Finite part of the opposite-prime range bound for Erdos #307."""

from bisect import bisect_left, bisect_right
from itertools import accumulate
from math import isqrt

from test_size61_progressions import prime_table


def verify():
    limit = 10**6
    primes = prime_table(3 * limit)
    scale = 2**48
    bits = 32
    mass = [0, *accumulate((scale + p - 1) // p for p in primes)]
    weight = [0, *accumulate((p**bits).bit_length() - 1 for p in primes)]
    assert mass[bisect_right(primes, limit)] < 4 * scale

    a = 2
    bands = 0
    while a <= limit:
        b = min(limit, 101 * a // 100)
        i = bisect_right(primes, b)
        j = bisect_left(primes, (a + 32) // 33)
        h = 0
        while True:
            # The first h eligible inside primes give a lower bound for F.
            budget = weight[i] + i + 2 * bits - 2 * (weight[j + h] - weight[j])
            if budget < 0:
                break
            end = bisect_right(weight, weight[i] + budget) - 1
            assert end < len(primes), "prime table too short to bound the outside mass"
            tail = mass[end] - mass[i]
            discriminant = (mass[i] + tail)**2 - 4 * scale**2
            if discriminant < 0:
                break
            minimum = max(0, (mass[i] - tail - isqrt(discriminant) - 1) // 2)
            if minimum > mass[i] - mass[j]:
                break
            needed = bisect_left(mass, mass[j] + minimum, j, i + 1) - j
            assert needed > h, f"range [{a}, {b}] still permits {h} inside primes"
            h = needed
        bands += 1
        a = b + 1
    assert bands == 981
    print(f"All {bands} bands from 2 through {limit:,} exclude min(Q) >= max(P)/33.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    verify()

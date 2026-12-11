"""Exclude a consecutive eligible partner prefix followed by four arbitrary primes."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import combinations
from math import prod

from bado_omitted_primes import three_prime_cap
from two_prime_members import odd_prime_blocks


SCALE = 1 << 1024


def four_prime_cap(low, high, first):
    """Bound the product using the positive deficit left after each prime."""
    lower, upper = Fraction(low, SCALE), Fraction(high, SCALE)
    first = max(first, SCALE // high + 1)
    gap = lower
    cap = 1
    for used in range(4):
        assert gap > 0
        cap *= (5 - used) // gap
        if used < 3:
            gap = lower - Fraction(used + 1, first)
            if used:
                distance = abs(lower - lower.limit_denominator(cap))
                gap = max(gap, distance - (upper - lower))
    return cap


def check_core(core, pool):
    d = prod(core)
    u = sum(d // p for p in core)
    target = SCALE * d // u
    assert (1 << 128) * d*d < u * prod(pool[:56])
    eligible = []
    total = 0
    for p in pool:
        if (d*u) % p:
            eligible.append(p)
            total += SCALE // p
            if total > target + 1:
                break
    else:
        raise ArithmeticError(f"Prime table ends before the crossing for {core}")

    count = len(eligible)
    assert total - SCALE // eligible[-1] + count < target - (SCALE >> 128)
    start = count - 4
    base_size = min(start, 200)
    base = prod(eligible[:base_size])
    derivative = sum(base // p for p in eligible[:base_size])
    assert u * base > d*d
    rest = 1
    for p in eligible[base_size:start]:
        rest = rest * p % base
    residue = -d*d * pow(u * derivative * rest, -1, base) % base
    prefix_mass = total - sum(SCALE // p for p in eligible[start:])
    rows = refined = primes_tested = 0
    for n in range(start, count):
        first = eligible[n]
        if n + 4 >= 56 and n % 2 == 0:
            rows += 1
            low = target - prefix_mass - n
            high = target + 1 - prefix_mass
            assert 0 < low <= high and residue > 0
            if four_prime_cap(low, high, first) >= residue:
                refined += 1
                smallest = max(first, SCALE // high + 1)
                largest = 5 * SCALE // low
                assert largest <= pool[-1]
                for i in range(bisect_left(pool, smallest), bisect_right(pool, largest)):
                    p = pool[i]
                    if (d*u) % p == 0:
                        continue
                    weight = SCALE // p
                    cap = three_prime_cap(low - weight - 1, high - weight, SCALE, p + 1)
                    required = residue * pow(p, -1, base) % base
                    assert cap < required, (core, n, p)
                    primes_tested += 1
        residue = residue * pow(first, -1, base) % base
        prefix_mass += SCALE // first
    return rows, refined, primes_tested


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    pool = [2, 3]
    for _, _, block in odd_prime_blocks(16_000_000):
        pool.extend(block)
    cores = [(2, *odds) for odds in combinations(pool[1:bisect_right(pool, 73)], 3)]
    assert len(cores) == 1140
    totals = tuple(map(sum, zip(*(check_core(core, pool) for core in cores))))
    assert totals == (2280, 5, 33328), totals
    print(f"{len(cores):,} cores, {totals[0]:,} prefix lengths, {totals[1]} refined. "
          f"All {totals[2]:,} remaining first primes excluded.")

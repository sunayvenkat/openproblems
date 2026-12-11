"""Independently verify the remaining size-61 seven-prime cores by pairing their factors."""

from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate, combinations
from math import gcd, prod

from test_size61_progressions import mass, prime_table


def cores(primes, weights, scale):
    # Split the four odd primes above 3 into their first pair and last pair.
    low = 925_999_999 * scale // 10**9
    high = (27 * scale + 24) // 25
    for i in range(2, len(primes) - 1):
        r = primes[i]
        pairs = sorted((weights[p] + weights[q], p, q, p * q)
                       for p, q in combinations(primes[:i], 2))
        totals = [item[0] for item in pairs]
        for y in primes[i + 1:]:
            known = weights[2] + weights[3] + weights[r] + weights[y]
            start = bisect_left(totals, low - known)
            stop = bisect_right(totals, high + 6 - known)
            ry = r * y
            for j in range(start, stop):
                _, p, q, pq = pairs[j]
                d = 6 * pq * ry
                u = 5 * pq * ry + 6 * ((p + q) * ry + (r + y) * pq)
                if 925_999_999 * d <= 10**9 * u and 25 * u <= 27 * d:
                    yield p, d, u


def check_core(d, u, target, pool, weights, sums, maximum_products, scale):
    du, square = d * u, d * d
    split = 10_000
    tail_weight = (scale + split - 1) // split

    def visit(i, left, used, f, derivative, large):
        if left == 1:
            denominator = d * f - u * derivative
            if denominator > 0:
                r, remainder = divmod(square + u * f, denominator)
                if not remainder and r >= pool[i] and (r > split) == large:
                    raise ArithmeticError(f"Check integer completion for d={d}, f={f}, r={r}.")
            return
        room = used + sums[i + left - int(large)] - sums[i] + (tail_weight if large else 0)
        if room < target or pool[i] > 1600 or d * f <= u * derivative:
            return
        if not large and f > maximum_products[left]:
            if (-square * pow(u * derivative, -1, f)) % f > maximum_products[left]:
                return
        p = pool[i]
        if du % p:
            visit(i + 1, left - 1, used + weights[i], f * p, derivative * p + f, large)
        visit(i + 1, left, used, f, derivative, large)

    for large in (False, True):
        visit(0, 54, 0, 1, 0, large)


def verify():
    primes = prime_table(3000)
    scale = 2**48
    weights = {p: (scale + p - 1) // p for p in primes}
    required = prod(p for p in primes if p <= 103)
    assert mass(primes[:61]) - Fraction(1, 103) + Fraction(1, 10**9) < 2
    initial = prod(primes[:74])
    for rank, bound in ((2, 1600), (3, 700), (6, 500), (15, 300)):
        assert mass(primes[:60 - rank]) + Fraction(rank, bound) + Fraction(1, 10**9) < 2
    bounds = [10_000, 1600, *([700] * 3), *([500] * 9), *([300] * 40)]
    maximum_products = [1]
    for bound in bounds:
        maximum_products.append(maximum_products[-1] * bound)

    @lru_cache(maxsize=768)
    def pool_data(forbidden):
        pool = [p for p in primes if forbidden % p]
        values = [weights[p] for p in pool]
        assert pool[53] <= primes[73] and pool[-55] > 1600
        return pool, values, [0, *accumulate(values)]

    examined, searched = Counter(), Counter()
    for third, d, u in cores(primes[2:bisect_right(primes, 1600)], weights, scale):
        examined[third] += 1
        if gcd(u, required) > 1:
            continue
        pool, values, sums = pool_data(gcd(d * u, initial))
        target = scale * d * (2**54 - d) // (u * 2**54)
        if sums[54] >= target:
            check_core(d, u, target, pool, values, sums, maximum_products, scale)
            searched[third] += 1
    return examined, searched


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    examined, searched = verify()
    assert sum(examined.values()) == 7_926_969 and sum(searched.values()) == 882_965
    print(f"{sum(examined.values()):,} cores, {sum(searched.values()):,} partner searches, zero completions.")

"""Exclude size 61 with 2 and 3 on the seven-prime side and sixth prime at most 1,600."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate
from math import gcd, isqrt, prod

from check_witness import is_prime
from size61_five_against_56 import reciprocal_sum


def mass_cores(third, small, initial, weights):
    """Yield each six-prime core in the mass interval and a partner mass upper bound."""
    low = Fraction(926, 1000) - Fraction(1, 10**9)
    high = Fraction(108, 100)
    for j in range(small.index(third) + 1, len(small) - 2):
        q = small[j]
        if reciprocal_sum((2, 3, third, q, small[j + 1], small[j + 2])) < low:
            break
        for k in range(j + 1, len(small) - 1):
            r = small[k]
            a = 6 * third * q * r
            derivative = 5 * third * q * r + 6 * (q * r + third * r + third * q)
            mass = Fraction(derivative, a)
            lower, upper = low - mass, high - mass
            if lower > 0 and small[k + 1] * lower > 1:
                break
            if upper <= 0:
                continue
            begin = max(k + 1, bisect_left(small, -(-upper.denominator // upper.numerator)))
            end = bisect_right(small, 1 // lower) if lower > 0 else len(small)
            if begin >= end:
                continue
            eligible = [p for p in initial if a % p]
            maximum = sum(weights[p] for p in eligible[:54])
            for y in small[begin:end]:
                bound = maximum if y > eligible[53] else maximum - weights[y] + weights[eligible[54]]
                yield a * y, derivative * y + a, bound


def penultimate_interval(k, t, square, split, large):
    """Necessary interval for z when (k*z-t)*r=t*z+square, z<r and z<=1600."""
    first, delta = t // k + 1, split * k - t
    if first > 1600 or delta <= 0:
        return 1, 0
    numerator = split * t + square
    if large:
        return first, min(1600, (numerator - 1) // delta)
    first = max(first, -(-numerator // delta))
    return first, min(1600, (t + isqrt(t * t + k * square)) // k)


def check_partners(d, u, target, data, caps, split, tail_weight, large_forced, size=54):
    pool, weights, negative, sums, products, derivatives = data
    du, square = d * u, d * d
    product_exclusions = divisions = 0

    def visit(i, left, used, f, derivative, large):
        nonlocal product_exclusions, divisions
        k, t = d * f - u * derivative, u * f
        if k <= 0:
            return
        slots = left - int(large)
        maximum = used + sums[i + slots] - sums[i] + (tail_weight if large else 0)
        if maximum < target:
            return
        if not large and t > caps[left] and square * pow(k, -1, t) % t > caps[left]:
            product_exclusions += 1
            return
        if left == 2:
            first, last = penultimate_interval(k, t, square, split, large)
            lo = bisect_left(pool, first, i)
            for z in pool[lo:bisect_right(pool, last, lo)]:
                if du % z:
                    divisions += 1
                    r, remainder = divmod(t * z + square, k * z - t)
                    if not remainder and r > z and (r > split) == large:
                        raise ArithmeticError(f"Check integer completion for d={d}, f={f*z}, r={r}.")
            return
        while pool[i] <= 1600 and maximum >= target:
            p = pool[i]
            if du % p:
                visit(i + 1, left - 1, used + weights[i], f * p, derivative * p + f, large)
            maximum += weights[i + slots] - weights[i]
            i += 1

    for large in (False, True):
        if large and (gcd(u, large_forced) > 1 or sums[size-1] + tail_weight < target):
            continue
        skip_budget = sums[size] + tail_weight - target if large else sums[size+1] - target
        # Omitting a prime whose weight exceeds this budget would miss the target.
        start = min(size-2, bisect_left(negative, -skip_budget))
        if gcd(du, products[start]) == 1:
            visit(start, size-start, sums[start], products[start], derivatives[start], large)
    return product_exclusions, divisions


def certificate():
    primes = [p for p in range(2, 2400) if is_prime(p)]
    small = [p for p in primes if 5 <= p <= 1600]
    initial = primes[:72]
    primorial = prod(initial)
    split, scale = 100_000, 2**55
    weights = {p: (scale + p - 1) // p for p in primes}
    tail_weight = (scale + split - 1) // split
    correction = Fraction(1, 10**9)
    upper = reciprocal_sum(primes[:60]) + correction
    assert upper < min(t + 1 / t for t in (Fraction(926, 1000), Fraction(108, 100)))
    assert reciprocal_sum((2, 3, 41, 43, 47, 53)) + correction < Fraction(926, 1000)
    assert scale * (6 * 1600**4)**2 < prod(primes[:54]) and 7 * (10**9)**6 < prod(primes[:54])
    required = prod(p for p in primes[:60] if reciprocal_sum(primes[:61]) - Fraction(1, p) + correction <= 2)
    large_forced = prod(p for p in primes[:59]
                        if reciprocal_sum(primes[:60]) - Fraction(1, p) + correction + Fraction(1, split) <= 2)
    caps = [1, split]
    for rank in range(2, 55):
        gap = 2 - reciprocal_sum(primes[:60 - rank]) - correction
        assert gap > 0
        caps.append(caps[-1] * (rank // gap))
    assert caps[2] // split <= 1600

    @lru_cache(maxsize=512)
    def pool_data(forbidden):
        pool = [p for p in primes if forbidden % p]
        values = [weights[p] for p in pool]
        sums = [0, *accumulate(values)]
        assert pool[-56] > 1600 and pool[54] <= initial[-1]
        products, derivatives = [1], [0]
        for p in pool[:54]:
            derivatives.append(derivatives[-1] * p + products[-1])
            products.append(products[-1] * p)
        return pool, values, [-v for v in values], sums, products, derivatives

    for third in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        cores = searched = product_exclusions = divisions = 0
        for d, u, maximum in mass_cores(third, small, initial, weights):
            cores += 1
            target = scale * d // u - 1
            if maximum < target or gcd(u, required) > 1:
                continue
            data = pool_data(gcd(d * u, primorial))
            if data[3][54] < target:
                continue
            searched += 1
            killed, checked = check_partners(d, u, target, data, caps, split, tail_weight, large_forced)
            product_exclusions += killed
            divisions += checked
        yield third, cores, searched, product_exclusions, divisions


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    counts = []
    for third, cores, searched, prunes, divisions in certificate():
        counts.append((cores, searched, prunes, divisions))
        print(f"Third prime {third}: {cores:,} mass cores, {searched:,} searched, "
              f"{prunes:,} product exclusions, {divisions:,} terminal divisions, zero completions.", flush=True)
    assert tuple(map(sum, zip(*counts))) == (7_926_969, 882_838, 1_245_496, 10_484_694)

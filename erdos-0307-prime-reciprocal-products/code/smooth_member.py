"""Exclude a witness with one member supported on primes through a given bound."""

from argparse import ArgumentParser
from bisect import bisect_right
from collections import defaultdict
from itertools import accumulate, product
from math import gcd, prod
from operator import mul

from check_witness import is_prime, witness_identities


def prefix_products(values):
    return [1, *accumulate(values, mul)]


def subset_sums(primes, unit):
    """Pairs (omitted product, omitted reciprocal sum times unit), in product order."""
    entries = [(1, 0)]
    for p in primes:
        weight = unit // p
        entries += [(n * p, h + weight) for n, h in entries]
    entries.sort()
    return entries


def small_assignments(low, middle, outside, height, count):
    # One common denominator makes the mass bounds, including the maximum of a quadratic, exact.
    unit = prod(low + middle + outside)
    mid_sum = [0, *accumulate(unit // p for p in middle)]
    out_sum = [0, *accumulate(unit // p for p in outside)]
    mid_prod, out_prod = prefix_products(middle), prefix_products(outside)
    length = len(middle)
    cases = defaultdict(list)
    for labels in product(range(3), repeat=len(low)):
        left = tuple(p for p, c in zip(low, labels) if c == 1)
        right = tuple(p for p, c in zip(low, labels) if c == 2)
        top = prod(left) * mid_prod[-1]
        s = sum(unit // p for p in left) + mid_sum[-1]
        b = sum(unit // p for p in right)
        right_product = prod(right)
        minimum_outside = count - len(left) - len(right) - length
        for r, first_r in enumerate(mid_prod):
            if top <= height * first_r:
                break
            bound = top * s // (unit * right_product * first_r**2)
            k = bisect_right(out_prod, bound) - 1
            if k < max(0, minimum_outside):
                break
            if k == len(outside):
                raise ArithmeticError("outside prime table is too short")
            other = b + out_sum[k]
            # Twice the maximizing middle mass, clipped to the possible interval.
            v = min(2 * mid_sum[r], max(2 * (mid_sum[-1] - mid_sum[length - r]), s - other))
            if (2 * s - v) * (2 * other + v) >= 4 * unit**2:
                cases[right].append(left)
                break
    return cases


def inspect_partner(m, n, probe, derivative, primes, height, count, max_left_count, cache):
    """Return whether the known factors and the remaining mass could give the reverse identity."""
    if n <= height:
        return False
    g = gcd(n, probe)
    if g > 1 and ((m % g) * (probe // g) - (n // g) * derivative) % g:
        return False
    if g not in cache:
        factors = tuple(p for p in primes if g % p == 0)
        cache[g] = (len(factors), sum(g // p for p in factors))
    known, dg = cache[g]
    t = n // g
    # Each undiscovered prime is greater than or equal to 2**floor_log.
    floor_log = primes[-1].bit_length() - 1
    k = (t.bit_length() - 1) // floor_log
    if max_left_count + known + k < count:
        return False
    return m * g * primes[-1] <= n * (dg * primes[-1] + g * k)


def matching_members(middle, halves, right, lefts, height):
    """Yield the forward identity (m, m') for every allowed split passing the known local tests."""
    pool = prod(middle)
    weight = sum(pool // p for p in middle)
    b = prod(right)
    modulus = b * b
    db = sum(b // p for p in right)
    residue = pool * b * pow(db, -1, modulus) % modulus
    max_cap = max(prod(left) for left in lefts) * pool // (height + 1)
    buckets = defaultdict(list)
    for v, hv in halves[1]:
        if v > max_cap:
            break
        buckets[hv % modulus].append((v, hv))

    for left in lefts:
        a = prod(left)
        da = sum(a // p for p in left)
        top, dtop = a * pool, a * weight + pool * da
        target = (weight + pool * da * pow(a, -1, modulus) - residue) % modulus
        cap = top // (height + 1)
        max_left_count = len(left) + len(middle)
        for u, hu in halves[0]:
            if u > cap:
                break
            partners = buckets.get((target - hu) % modulus)
            if not partners:
                continue
            vmax = cap // u
            for v, hv in partners:
                if v > vmax:
                    break
                omitted = u * v
                yield top // omitted, (dtop - a * (hu + hv)) // omitted, max_left_count


def search(limit=211, split=23, height=10**61, count=61):
    probe_primes = tuple(p for p in range(2, max(1000, 4 * limit) + 1) if is_prime(p))
    small = tuple(p for p in probe_primes if p <= limit)
    low = tuple(p for p in small if p <= split)
    middle = tuple(p for p in small if p > split)
    outside = tuple(p for p in probe_primes if p > limit)
    cases = small_assignments(low, middle, outside, height, count)
    pool = prod(middle)
    halves = [subset_sums(half, pool) for half in (middle[::2], middle[1::2])]
    probe = prod(probe_primes)
    derivative = sum(probe // p for p in probe_primes)
    cache = {}
    matched = factored = 0
    for right, lefts in cases.items():
        for m, n, max_left_count in matching_members(middle, halves, right, lefts, height):
            matched += 1
            if not inspect_partner(m, n, probe, derivative, probe_primes, height, count, max_left_count, cache):
                continue
            factored += 1
            from flint import fmpz
            factors = fmpz(n).factor()
            if any(e != 1 for _, e in factors):
                continue
            pset = tuple(p for p in small if m % p == 0)
            qset = tuple(int(q) for q, _ in factors)
            if prod(qset) != n:
                raise ArithmeticError("incomplete factorization")
            if all(x == y for x, y in witness_identities(pset, qset)):
                raise ArithmeticError(f"witness: {pset} and {qset}")
    return sum(map(len, cases.values())), matched, factored


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=211)
    args = parser.parse_args()
    print("assignments, modular matches, direct factorizations:", search(args.limit))


"""Certify an upper bound on the product of every size-61 witness."""

from fractions import Fraction
from math import isqrt, prod

from check_witness import is_prime
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners


def convergents(n, d, max_denominator):
    h0, h1, k0, k1 = 0, 1, 1, 0
    while d:
        quotient, remainder = divmod(n, d)
        h, k = quotient * h1 + h0, quotient * k1 + k0
        if k > max_denominator:
            break
        yield h, k
        h0, h1, k0, k1 = h1, h, k1, k
        n, d = d, remainder


def opposite_tails(a, da, b, db):
    defect = a * b - da * db
    if defect > 0:
        x, rx = divmod(a * db + b * b, defect)
        y, ry = divmod(b * da + a * a, defect)
        if rx == ry == 0:
            return x, y


def check_convergent_splits(base, derivative, disc, primes, cutoff):
    twice_root = isqrt(4 * disc)
    splits = 0
    for numerator in (2 * derivative - twice_root, 2 * derivative + twice_root):
        for da, a in convergents(numerator, 4 * base, isqrt(base)):
            if a == 1 or base % a:
                continue
            b = base // a
            db, remainder = divmod(derivative - b * da, a)
            if remainder or db < 1 or da != sum(a // p for p in primes if a % p == 0):
                continue
            splits += 1
            tails = opposite_tails(a, da, b, db)
            if tails and min(tails) > cutoff:
                raise ArithmeticError(f"Check integer tails {tails} for base {base} and split {a}.")
    return splits


def small_defects(base, disc, limit):
    """Find 1 <= K <= limit with disc + 4*base*K square, for 1 <= sqrt(disc) < 2*base."""
    s = isqrt(disc)
    assert 1 <= s < 2 * base and limit >= 1
    excess = disc - s * s
    max_step = (excess + 4 * base * limit) // (2 * s)
    denominator_limit = max(1, isqrt(2 * s * limit) // max(1, max_step))
    slope_num, slope_den = list(convergents(2 * base, s, denominator_limit))[-1]
    error = 2 * base * slope_den - s * slope_num
    spread = 2 * error * limit
    lower = slope_den * (excess - max_step**2) + min(0, spread)
    upper = slope_den * excess + max(0, spread)
    first, last = -(-lower // (2 * s)), upper // (2 * s)

    found = set()
    for line in range(first, last + 1):
        radicand = error**2 + slope_num**2 * excess - 4 * slope_num * base * line
        if radicand < 0:
            continue
        root = isqrt(radicand)
        if root * root == radicand:
            for signed_root in {root, -root}:
                numerator = slope_den * (error + signed_root) - slope_num * line
                defect, remainder = divmod(numerator, slope_num**2)
                if remainder == 0 and 1 <= defect <= limit:
                    found.add(defect)
    return max(0, last - first + 1), found


def check_height():
    cutoff, height = 10**9, 10**307
    primes = [p for p in range(2, 800) if is_prime(p)]
    assert reciprocal_sum(primes[:61]) < Fraction(10, 9) + Fraction(9, 10)

    prefix_mass, product_bound = Fraction(0), 1
    for index in range(59):
        product_bound *= int((61 - index) / (2 - prefix_mass))
        prefix_mass += Fraction(1, primes[index])
    assert product_bound < 10**135 and (product_bound * cutoff)**2 < height

    minimum = 2 - Fraction(2, cutoff)
    largest = int(1 / (minimum - reciprocal_sum(primes[:58])))
    assert largest == 793 and largest < 800
    pool = [p for p in primes if p <= largest]
    bases = splits = lines = 0
    for base, derivative in bounded_partners(pool, 59, minimum):
        bases += 1
        disc = derivative**2 - 4 * base**2
        assert disc > 0 and 2 * base**2 < height
        splits += check_convergent_splits(base, derivative, disc, pool, cutoff)
        limit = isqrt(324 * base**8 // (disc * height**2))
        if limit:
            number, found = small_defects(base, disc, limit)
            lines += number
            if found:
                raise ArithmeticError(f"Check square differences at base {base} for K in {found}.")
    assert (bases, splits, lines) == (49_961, 1_741, 1_962_047)
    print(f"{bases:,} bases, {splits:,} convergent splits, {lines:,} integer lines.")
    print("No admissible tails at union product >= 10^307.")

    lower_base = primes[:59] + [307, 487]
    ratio = Fraction(10_915, 10_000)
    assert reciprocal_sum(lower_base) < ratio + 1 / ratio
    assert prod(lower_base) > ratio * (1096 * 10**56)**2
    assert prod(primes[:62]) > reciprocal_sum(primes[:62]) * 10**120
    print("At every size both members exceed 1.096 * 10^59.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    assert list(convergents(415, 93, 93)) == [(4, 1), (9, 2), (58, 13), (415, 93)]
    assert opposite_tails(2, 1, 5, 1) == (3, 1)
    for base in (3, 14, 65):
        for disc in (1, 7, (2 * base - 1)**2):
            for limit in (1, 7, 60):
                expected = {k for k in range(1, limit + 1)
                            if isqrt(disc + 4 * base * k)**2 == disc + 4 * base * k}
                assert small_defects(base, disc, limit)[1] == expected
    assert small_defects(3, 1, 7)[1] == {2, 4}
    check_height()

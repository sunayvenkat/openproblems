"""Complete the five-against-56 split when the fourth prime exceeds 73."""

from collections import Counter
from fractions import Fraction
from itertools import accumulate
from math import gcd, isqrt, prod

from check_witness import is_prime
from size61_five_against_56 import reciprocal_sum
from size61_progressions import partner_exclusion


def bounded_partners(primes, left, lower):
    """Yield the product and derivative of each eligible set reaching lower."""
    scale = prod(primes) * lower.denominator
    target = lower.numerator * (scale // lower.denominator)
    sums = [0, *accumulate(scale // p for p in primes)]

    def visit(i, left, mass, e, derivative):
        if left == 0:
            if mass >= target:
                yield e, derivative
            return
        while i + left <= len(primes) and mass + sums[i + left] - sums[i] >= target:
            p = primes[i]
            yield from visit(i + 1, left - 1, mass + scale // p, e * p, derivative * p + e)
            i += 1

    yield from visit(0, left, 0, 1, 0)


def check_large_fourth():
    cutoff = 1600
    primes = [p for p in range(2, cutoff + 1) if is_prime(p)]
    required = prod(p for p in primes if p <= 73)
    h58 = reciprocal_sum(primes[:58])
    x_reciprocal = Fraction(1, 10**9)
    assert 5 * (10**9)**4 < prod(primes[:56])
    assert h58 + Fraction(2, cutoff) + x_reciprocal < 2
    upper = reciprocal_sum((2, 3, 13, 79)) + x_reciprocal
    assert reciprocal_sum((3, 5, 7, 11, 13)) < upper < 1
    assert reciprocal_sum(primes[:60]) + x_reciprocal < upper + 1 / upper
    odd_six = reciprocal_sum(primes[1:7])
    assert odd_six < 1 and reciprocal_sum(primes[:61]) < odd_six + 1 / odd_six

    for t in (5, 7, 11):
        b, a = 6 * t, 5 * t + 6
        fixed = Counter()
        for y in primes:
            if y <= 73:
                continue
            d, u = b * y, a * y + b
            if gcd(u, required // b) > 1:
                fixed["required divisor"] += 1
            else:
                fixed[partner_exclusion(d, u, h58)["excluded_by"]] += 1

        # For y > cutoff all 56 partner primes are at most cutoff.
        lower = 1 / (Fraction(a, b) + Fraction(1, cutoff) + x_reciprocal)
        eligible = [p for p in primes if b % p]
        partners = sums_to_check = 0
        for e, derivative in bounded_partners(eligible, 56, lower):
            partners += 1
            xy, remainder = divmod(derivative, b)
            if remainder:
                continue
            root_sum, remainder = divmod(e - a * xy, b)
            if remainder or root_sum <= 0:
                continue
            sums_to_check += 1
            delta = root_sum**2 - 4 * xy
            if delta >= 0 and isqrt(delta)**2 == delta:
                raise ArithmeticError(f"Integer roots need verification for t={t}, e={e}")
        yield t, fixed, partners, sums_to_check


if __name__ == "__main__":
    for t, fixed, partners, sums_to_check in check_large_fourth():
        print(f"Third prime {t}, fourth prime 79 through 1600: {dict(fixed)}")
        print(f"Fourth prime above 1600: {partners} partner sets, "
              f"{sums_to_check} positive integral sums, 0 square discriminants.")

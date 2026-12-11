"""Verify the all-odd union certificate and the inner-block bounds at d=2."""

from fractions import Fraction
from itertools import accumulate
from math import prod

from check_witness import is_prime


def product_and_derivative(primes):
    value, derivative = 1, 0
    for p in primes:
        value, derivative = value * p, derivative * p + value
    return value, derivative


def forced_primes(primes, size, lower):
    """For a size-element support of mass strictly above lower, bound both ends."""
    product, numerator = product_and_derivative(primes[:size + 1])
    high = Fraction(numerator, product)
    low = high - Fraction(1, primes[size]) - Fraction(1, primes[size - 1])
    assert low < lower < high - Fraction(1, primes[size])
    cutoff = 1 // (high - lower)
    cap = 1 // (lower - low)
    return [p for p in primes[:size] if p <= cutoff], cap


# Bit i selects the i-th odd prime in increasing order, starting with bit 0 for 3.
ODD_ROWS = int(
    "b7360ff53e4b6b9d30a3b2d0377cb13597206a9b49eb05e0fdbc8f63242b323f"
    "5acb26e4d76ee9ce39fef0dffc4618d2346c5cb61a8c818aa27c86e2961477aa0"
    "8d9acc4ccfa4401f085a6f267a88c45e", 16
)


def check_odd_union(primes):
    forced, cap = forced_primes(primes, 1412, Fraction(2))
    optional = [p for p in primes if forced[-1] < p <= cap]
    assert (len(forced), forced[-1], cap, len(optional)) == (1174, 9479, 15592, 643)
    assert ODD_ROWS < 1 << len(forced)
    selected = [p for i, p in enumerate(forced) if ODD_ROWS >> i & 1]
    assert len(selected) == 326
    fixed_product = prod(forced)
    fixed_sign = 1
    optional_signs = [1] * len(optional)
    for p in selected:
        # List the squares directly. All symbol numerators below are units modulo p.
        squares = {a * a % p for a in range(1, (p + 1) // 2)}
        if fixed_product // p % p not in squares:
            fixed_sign *= -1
        for i, q in enumerate(optional):
            if q % p not in squares:
                optional_signs[i] *= -1
    assert fixed_sign == -1 and all(sign == 1 for sign in optional_signs)
    print("All-odd union, 1412 primes: fixed sign -1, all 643 optional signs +1.")
    seed = primes[:1413]
    base, derivative = product_and_derivative(seed)
    assert (base % 8, sum(seed) % 8, sum(p % 4 == 3 for p in seed) % 4) == (1, 5, 0)
    residue = pow(derivative, -1, base)
    assert 65536 * residue // base == 29955 and 3 * residue > base
    print("All-odd seed, 1413 primes: least last-prime residue exceeds D/3.")


def check_inner(primes, size, defects):
    # N has at least 100 odd prime factors here, so c/N < 2^-96.
    lower = 2 - Fraction(1, 2**96)
    forced, cap = forced_primes(primes, size, lower)
    product, derivative = product_and_derivative(forced)
    inverse = pow(derivative, -1, product)
    upper = cap ** (size - len(forced))
    for c in defects:
        residue = -c * inverse % product
        assert (derivative * residue + c) % product == 0
        assert residue > upper
        print(f"Defect {c}, {size} primes: {len(forced)} forced, cap {cap}, "
              f"cofactor residue {residue.bit_length()} bits > bound {upper.bit_length()} bits.")


def check_defect_one(primes):
    size = 1413
    scale = 2**96
    sums = [0, *accumulate((scale + p - 1) // p for p in primes[:size])]
    assert primes[size - 1] == 11801
    for smallest, largest in [(11801, 16500), (16500, 10**9), (10**9, None)]:
        # After removing the largest prime q, the remaining 1412 primes exceed this mass.
        target = 2 * scale - 1 - (scale + smallest - 1) // smallest
        cutoff = scale // (sums[size] - target)
        forced = [p for p in primes[:size - 1] if p <= cutoff]
        assert forced[-1] < smallest
        f, derivative = product_and_derivative(forced)
        if smallest == 11801:
            pool = [p for p in primes if p <= largest]
            _, full_derivative = product_and_derivative(pool)
            # For the missing product H, H*N is the product of the whole pool.
            residue = -full_derivative % f
            upper = prod(pool[size:])
        elif largest is not None:
            residue = -pow(derivative, -1, f) % f
            upper = largest
            for j in range(1, size - len(forced)):
                gap = target - sums[size - 1 - j]
                rank_cap = min(largest, j * scale // gap) if gap > 0 else largest
                upper *= rank_cap
        else:
            residue = -pow(derivative, -1, f) % f
            assert target > sums[size - 2]
            cap = scale // (target - sums[size - 2])
            w_bound = cap ** (size - 1 - len(forced))
            beta = Fraction(2 * f - derivative, f)
            approximation = beta.limit_denominator(8 * w_bound)
            a, b = approximation.numerator, approximation.denominator
            # These two exact checks certify separation from every fraction with denominator <= W.
            assert b > w_bound and 2 * w_bound * abs((2 * f - derivative) * b - a * f) <= f
            upper = 4 * b * w_bound**2
        assert residue > upper
        print(f"Defect 1, {size} primes, largest {smallest} to {largest or 'infinity'}: "
              f"{len(forced)} forced, residue {residue.bit_length()} bits > "
              f"bound {upper.bit_length()} bits.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificates.")
    primes = [p for p in range(3, 500_001, 2) if is_prime(p)]
    check_odd_union(primes)
    check_inner(primes, 1412, (2, 4))
    check_inner(primes[1:], 40259, (3,))
    check_defect_one(primes)

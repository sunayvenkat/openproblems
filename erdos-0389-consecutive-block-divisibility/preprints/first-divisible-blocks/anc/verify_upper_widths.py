"""Verify the finite integer inequalities in the interpolation proof."""

from math import comb, factorial, lcm


def primes_below(k):
    primes = []
    for p in range(2, k):
        if all(p % q for q in primes):
            primes.append(p)
    return primes


def valuation(n, p):
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def single_column_bound(k, primes):
    bound = 1
    for p in primes:
        coefficients = [valuation(comb(k - 1, i), p) for i in range(k)]
        exponent = max(
            sum(
                max(0, valuation(abs(i - j), p) - coefficients[i])
                for i in range(k) if i != j
            )
            for j in range(k)
        )
        bound *= p**exponent
    return bound


for k in range(6, 22):
    primes = primes_below(k)
    free = k - len(primes)
    bound = single_column_bound(k, primes)
    if k in (8, 16):
        min_large = 2 if k == 8 else 3
        assert bound == factorial(k - 1)
        assert k ** (free - min_large) * (k + 1) ** min_large > bound
        assert (free - min_large + 1) * valuation(k, 2) > valuation(bound, 2)
    else:
        assert bound < k**free
    print(k, free, bound)

for lo, hi in [(22, 31), (32, 47), (48, 63)]:
    lower_bounds = []
    for k in range(lo, hi + 1):
        j = (k + 1) // 2
        free = k - len(primes_below(k))
        numerator = j**free
        denominator = lcm(*range(1, k)) * comb(k - 1, j - 1)
        assert numerator > denominator
        lower_bounds.append(numerator // denominator)
    print(f"{lo} to {hi}: minimum integer part {min(lower_bounds)}")

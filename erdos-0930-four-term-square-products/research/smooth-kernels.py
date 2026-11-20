"""Classify squarefree kernels supported on primes through 41, with no height cutoff."""

from functools import cache
from math import gcd, isqrt, prod

from search_four_blocks import block_product, small_primes


def fundamental_trace(d, modulus):
    """First positive norm-one Pell trace modulo modulus, by continued fractions."""
    root = isqrt(d)
    assert root * root < d < (root + 1) ** 2
    m, denominator, coefficient = 0, 1, root
    previous, current, odd = 1, root % modulus, False
    while True:
        m = denominator * coefficient - m
        denominator = (d - m * m) // denominator
        coefficient = (root + m) // denominator
        odd = not odd
        if coefficient == 2 * root:
            # An odd period gives a norm-minus-one unit. Squaring gives trace 2x²+1.
            return (2 * current * current + 1) % modulus if odd else current
        previous, current = current, (coefficient * current + previous) % modulus


@cache
def possible_even_traces(p):
    allowed = set()
    real, coefficient, j = 1, 0, 0
    while True:
        if j % 6 in (1, 5):
            allowed.add(coefficient)
        real, coefficient = (3 * real + 8 * coefficient) % p, (real + 3 * coefficient) % p
        j += 1
        if (real, coefficient) == (1, 0) and j % 6 == 0:
            return allowed


@cache
def permits_both_indices(t, p):
    squares = {i * i % p for i in range(p)}
    even_traces = possible_even_traces(p)
    period = p - 1 if (t * t - 1) % p in squares else p + 1
    divisor = gcd(period, 6)
    odd = even = False
    previous, current = 1, t
    for i in range(1, period + 1):
        if gcd(i, divisor) == 1:
            odd |= (4 * current + 5) % p in squares
            even |= current in even_traces
            if odd and even:
                return True
        previous, current = current, (2 * t * current - previous) % p
    return False


def main():
    required = block_product(33)
    checks = {2: 3, 3: 2, 5: 9, 6: 5, 13: 649, 61: 1766319049, 39270: 1189}
    assert all(fundamental_trace(d, required) == t % required for d, t in checks.items())
    assert not permits_both_indices(0, 13) and permits_both_indices(1189 % 13, 13)
    support = small_primes(2, 41)
    kernels = [1]
    for prime in support:
        kernels += [d * prime for d in kernels]
    assert len(kernels) == 8192 and max(kernels) == prod(support)
    survivors = []
    for d in kernels[1:]:
        t = fundamental_trace(d, required)
        if (t * t - 1) % required == 0:
            survivors.append(d)
    assert len(survivors) == 387
    print(f"{len(kernels)-1} kernels, {len(survivors)} pass the universal divisor.", flush=True)
    for low, high, expected in [(3, 97, 10), (101, 239, 1)]:
        primes = small_primes(low, high)
        modulus = prod(primes)
        traces = {d: fundamental_trace(d, modulus) for d in survivors}
        for p in primes:
            survivors = [d for d in survivors if permits_both_indices(traces[d] % p, p)]
        assert len(survivors) == expected
        print(f"Through p={high}, {len(survivors)} survive: {sorted(survivors)}", flush=True)
    assert survivors == [39270]


if __name__ == "__main__":
    main()

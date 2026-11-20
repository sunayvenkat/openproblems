"""Exact finite checks for the complementary Prym of the two marked equations."""

from math import gcd, isqrt


def chebyshev(n, x, modulus):
    previous, current = 1, x
    for digit in bin(n)[2:]:
        even = (2 * previous * previous - 1) % modulus
        odd = (2 * previous * current - x) % modulus
        following = (2 * current * current - 1) % modulus
        previous, current = (even, odd) if digit == "0" else (odd, following)
    return previous


def main():
    # For odd n, 2**n+1 is the product of |Phi_d(-2)| for d dividing n.
    limit = 10_001
    values = [(1 << d) + 1 if d % 2 else 0 for d in range(limit + 1)]
    for d in range(1, limit + 1, 2):
        for multiple in range(3 * d, limit + 1, 2 * d):
            values[multiple], remainder = divmod(values[multiple], values[d])
            assert remainder == 0
    exceptions = []
    for d in range(3, limit + 1, 2):
        primitive = values[d]
        while (common := gcd(primitive, d)) > 1:
            primitive //= common
        if isqrt(primitive) ** 2 == primitive:
            exceptions.append((d, primitive))
    assert exceptions == [(3, 1)]
    print(f"Primitive part square among odd d from 3 to {limit}: {exceptions}")

    for p, expected in [(1093, 487), (3511, 51)]:
        quotient, remainder = divmod(pow(2, p - 1, p**3) - 1, p**2)
        assert remainder == 0 and quotient == expected
        assert pow(6, (p - 1) // 2, p) == p - 1
        symbol = pow(-3 * quotient, (p - 1) // 2, p)
        assert symbol == (1 if p == 1093 else p - 1)
        print(f"p={p}, divided Fermat quotient={quotient}, square unit={symbol == 1}")

    p = 1093
    modulus = p**3
    u, v = 1, 0
    for _ in range(101):
        u, v = (3 * u + 8 * v) % modulus, (u + 3 * v) % modulus
    assert (u * u - 8 * v * v) % modulus == 1 and v % p == 341
    value = (5 + 4 * chebyshev(67 * p**2, v, modulus)) % modulus
    assert value == p**2 * (-3 * 487 % p)
    print(f"j=101, r=67*1093^2: (5+4T_r(V_j))/1093^2 is {value // p**2} modulo 1093.")


if __name__ == "__main__":
    main()

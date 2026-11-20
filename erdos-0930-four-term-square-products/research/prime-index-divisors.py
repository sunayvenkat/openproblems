"""Check the examples and the half-angle prime support in the accompanying note."""

from math import gcd, isqrt


def divisors(n):
    small = [k for k in range(1, isqrt(n) + 1) if n % k == 0]
    return small + [n // k for k in reversed(small) if k * k != n]


def prime_factors(n):
    assert n > 0
    result = set()
    k = 2
    while k * k <= n:
        if n % k == 0:
            result.add(k)
            while n % k == 0:
                n //= k
        k += 1 if k == 2 else 2
    if n > 1:
        result.add(n)
    return result


def candidate_primes(u, v):
    assert u * u == 8 * v * v + 1
    assert isqrt(4 * v + 5) ** 2 != 4 * v + 5
    result = set()
    inner_divisors = divisors(v + 1)
    for outer in divisors(v - 1):
        last = (v - 1) // outer
        if (last - outer - 3) % 24:
            continue
        for inner in inner_divisors:
            third = (v + 1) // inner
            g = gcd(inner - outer - 1, third - outer - 2, last - outer - 3)
            if g % 24 == 0:
                assert g > 0
                x = (inner - outer - 1) // g
                y = (third - outer - 2) // g
                z = (outer - inner - third + last) // g
                assert z != 0 and gcd(x, y, z) == 1
                left = g * x * y + 2 * x + y
                right = g * (x + z) * (y + z) + 2 * x + y + 3 * z
                assert (left, right) == (z * outer, z * last)
                q = left * right + z * z
                assert (z * z * u) ** 2 == 8 * q * q + z**4
                result.update(p for p in prime_factors(g // 24) if p >= 41)
    return result


def chebyshev_mod(degree, base, modulus):
    a, b = 1, base % modulus
    for bit in bin(degree)[2:]:
        middle = (2 * a * b - base) % modulus
        if bit == "0":
            a, b = (2 * a * a - 1) % modulus, middle
        else:
            a, b = middle, (2 * b * b - 1) % modulus
    return a


def check():
    cases = {11: {53: 23, 9161: 23}, 13: {157: 59, 431: 31}}
    u, v = 1, 0
    for j in range(1, max(cases) + 1):
        u, v = 3 * u + 8 * v, u + 3 * v
        if j in cases:
            assert candidate_primes(u, v) == cases[j].keys()
            for p, modulus in cases[j].items():
                assert prime_factors(modulus) == {modulus}
                assert chebyshev_mod(p, v, modulus) == v % modulus
                assert pow(4 * v + 5, (modulus - 1) // 2, modulus) == modulus - 1
            print(f"V_{j} = {v}: {cases[j]}")

    primes = [q for q in range(2, 200) if prime_factors(q) == {q}]
    for p, s in [(5, 5), (5, 25), (7, 7), (7, 49), (11, 11)]:
        for v in range(2, 30):
            # Second-kind recurrence for the two half-angle polynomials.
            older, newer = 0, 1
            for _ in range((s - 1) // 2):
                older, newer = newer, 2 * v * newer - older
            for base_factor, cofactor, sign in [(v - 1, newer + older, -1),
                                                 (v + 1, newer - older, 1)]:
                assert gcd(cofactor, 6) == 1
                for q in primes:
                    if cofactor % q == 0:
                        assert q % p in (1, p - 1) or (q == p and base_factor % p == 0)
                modulus = 1000003
                assert (base_factor * cofactor**2 - sign) % modulus == chebyshev_mod(s, v, modulus)
    print("Half-angle and prime support checks passed.")


if __name__ == "__main__":
    check()

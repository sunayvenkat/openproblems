"""Independent finite checks on the congruences used in the prime-index proof."""

from math import factorial, gcd


def multiply(a, b, modulus):
    # Coefficients in the power basis, with X**p = 2.
    p = len(a)
    product = [0] * p
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            k = i + j
            product[k % p] += ai * bj * (2 if k >= p else 1)
    return [c % modulus for c in product]


def power(a, exponent, modulus):
    result = [1] + [0] * (len(a) - 1)
    while exponent:
        if exponent & 1:
            result = multiply(result, a, modulus)
        a = multiply(a, a, modulus)
        exponent //= 2
    return result


def check_local_root(p, v, residue_root):
    f = [1, 2 * v, 1] + [0] * (p - 3)
    h = (p + 1) // 2
    root = [(c * pow(residue_root, -1, p)) % p for c in power(f, h, p)]
    root_square = multiply(root, root, p * p)
    differences = [a - b for a, b in zip(f, root_square)]
    assert all(d % p == 0 for d in differences)
    inverse_twice_root = [
        (c * pow(2 * residue_root, -1, p)) % p for c in power(root, p - 1, p)
    ]
    correction = multiply([d // p for d in differences], inverse_twice_root, p)
    lift = [b + p * delta for b, delta in zip(root, correction)]
    assert multiply(lift, lift, p * p) == [c % (p * p) for c in f]

    def difference(k):
        d = lift[h - k] - lift[h + k]
        assert d % p == 0
        return d // p

    checks = 0
    for k in range(1, h - 3):
        prev, cur, nxt = root[h + k - 1 : h + k + 2]
        assert ((2 * k + 3) * nxt + 4 * v * k * cur + (2 * k - 3) * prev) % p == 0
        twice_ld = ((2 * k + 3) * difference(k + 1)
                    + 4 * v * k * difference(k) + (2 * k - 3) * difference(k - 1))
        assert ((5 + 4 * v) * twice_ld + 6 * (nxt + 2 * v * cur + prev)) % p == 0
        checks += 1
    return checks


def divisor_candidates(t):
    def divisors(n):
        return [x for x in range(1, n + 1) if n % x == 0]

    count, eligible = 0, []
    inner_divisors = divisors(t + 1)
    for g0 in divisors(t - 1):
        g3 = (t - 1) // g0
        for g1 in inner_divisors:
            g2 = (t + 1) // g1
            if gcd(g1, g2) != 1 or 3 % gcd(g0, g3):
                continue
            count += 1
            g = gcd(g1 - g0 - 1, g2 - g0 - 2, g3 - g0 - 3)
            if g % 8 == 0:
                eligible.append(g // 8)
    return count, eligible


if __name__ == "__main__":
    roots = equations = 0
    for p in (19, 23, 29, 31, 37, 41, 43):
        for v in range(p, 2 * p):
            for s in range(1, p):
                if (s * s - 5 - 4 * v) % p == 0:
                    equations += check_local_root(p, v, s)
                    roots += 1
    assert factorial(83) < 10**160
    assert 2 * 92 - 17 * 9 == 31
    for prime, quotient in ((1093, 487), (3511, 51)):
        assert pow(2, prime - 1, prime**3) == 1 + quotient * prime**2
        assert pow(6, (prime - 1) // 2, prime) == prime - 1
    assert pow(-153, 1755, 3511) == 3510
    assert divisor_candidates(35) == (16, [])
    count, eligible = divisor_candidates(40391)
    assert count == 256 and len(eligible) == 8 and min(eligible) > 0
    prime_divisors = set()
    for g in eligible:
        d = 2
        while d * d <= g:
            if g % d == 0:
                prime_divisors.add(d)
                while g % d == 0:
                    g //= d
            d += 1
        if g > 1:
            prime_divisors.add(g)
    assert {p for p in prime_divisors if p >= 5} == {5, 7}
    print(f"{roots} lifted roots and {equations} central positions verified.")

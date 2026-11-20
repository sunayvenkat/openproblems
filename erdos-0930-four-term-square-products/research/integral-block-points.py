"""Exact arithmetic for the integral block model and the known rank-three lattice."""

from fractions import Fraction
from math import gcd, isqrt, prod


def square_class(value):
    value = Fraction(value)
    n = abs(value.numerator) * value.denominator
    assert n
    result = 1 if value > 0 else -1
    p = 2
    while p * p <= n:
        while n % (p * p) == 0:
            n //= p * p
        if n % p == 0:
            result *= p
            n //= p
        p += 1
    return result * n


def double_abscissa(x):
    a, b = x.numerator, x.denominator
    return Fraction((a * a - 9 * b * b) ** 2, 4 * a * b * (a - b) * (a - 9 * b))


def third_height(x):
    """Multiplicative abscissa height after three doublings."""
    for _ in range(3):
        x = double_abscissa(x)
    return max(abs(x.numerator), x.denominator)


def check_models():
    even_count = 0
    for n in range(1, 1001):
        block = prod(range(n, n + 4))
        d = square_class(block)
        z = isqrt(block // d)
        a = 2 * n + 3
        x = Fraction(-2 * d * (n + 2), n + 1)
        y = Fraction(2 * d * d * z, (n + 1) ** 2)
        assert y * y == x * (x + d) * (x + 4 * d)
        image = x + 5 * d + 4 * d * d / x
        X = d - 8 * d * d / (image - d)
        Y = 4 * d * d * a * z
        assert X == d * a * a and Y * Y == X * (X - d) * (X - 9 * d)
        even = square_class((n + 1) * (n + 2)) == 2
        assert (square_class(X - d) == square_class(2 * d)) == even
        even_count += even
        if even:
            assert square_class(x + d) not in (-3, square_class(-3 * d))
    print(f"Verified 1000 block maps, including {even_count} even-index cases.")


def check_known_lattice():
    d = 39270
    # Abscissas on F_1. The corresponding rational points on F_d have X = d*x.
    generators = (Fraction(35, 2), Fraction(4761), Fraction(56, 5))
    assert double_abscissa(generators[0]) == Fraction(9 * 1189**2, 1189**2 - 1)
    torsion = {(1, 1), (1, -d), (d, -2), (d, square_class(2 * d))}
    group = torsion.copy()
    for x in generators:
        X = x * d
        Y2 = X * (X - d) * (X - 9 * d)
        assert Y2.denominator == 1 and isqrt(Y2.numerator) ** 2 == Y2
        left, right = square_class(X), square_class(X - d)
        previous_size = len(group)
        group |= {(square_class(a * left), square_class(b * right)) for a, b in group}
        assert len(group) == 2 * previous_size
    assert len(group) == 32

    count = 0
    for b in range(1, 2048):
        for a in range(1, 2048):
            if gcd(a, b) != 1:
                continue
            value = d * a * b * (a - b) * (a - 9 * b)
            if value > 0 and isqrt(value) ** 2 == value:
                assert third_height(Fraction(a, b)) >= 2**325
                count += 1
    assert count >= 10
    caps = (326, 585, 368)
    for x, cap in zip(generators, caps):
        assert third_height(x) < 2**cap

    # Use 0.69 < log(2) < 0.70 and pi > 3.14 throughout.
    small_height = Fraction(325 * 69, 12800) - Fraction(2, 64)
    large_height = Fraction(11 * 69, 200) - 2
    minimum = Fraction(12, 7)
    assert min(small_height, large_height) > minimum
    upper = (Fraction(182, 100), Fraction(325, 100), Fraction(205, 100))
    assert all(Fraction(cap * 70, 12800) + Fraction(2, 64) < bound
               for cap, bound in zip(caps, upper))
    assert prod(upper) < (Fraction(314, 200) ** 2) * minimum**3
    print(f"Found {count} nontorsion abscissas of height below 2048.")
    print("The three generators are independent modulo 2 and have lattice index below 3.")


if __name__ == "__main__":
    check_models()
    check_known_lattice()

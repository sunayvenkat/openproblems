"""Exact, standard-library checks for the tame critical-value and Runge note."""

from itertools import combinations
from math import comb, isqrt, prod


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return result


def linear_product(offsets):
    result = [1]
    for c in offsets:
        result = multiply(result, [c, 1])
    return result


def cube(poly):
    return multiply(multiply(poly, poly), poly)


def discriminant_poly(cofactor, b, sum_offsets, norm_offsets):
    s = linear_product(sum_offsets)
    r = linear_product(norm_offsets)
    return [
        (4 * cofactor // b) * x - b**2 * y
        for x, y in zip(cube(r), cube(multiply(s, s)), strict=True)
    ]


def reduce_poly(poly, prime):
    result = [a % prime for a in poly]
    while result and not result[-1]:
        result.pop()
    return result


def squarefree_mod(poly, prime):
    f = reduce_poly(poly, prime)
    if len(f) != len(poly):
        return False
    g = reduce_poly([i * a for i, a in enumerate(f) if i], prime)
    while g:
        inverse = pow(g[-1], -1, prime)
        while len(f) >= len(g):
            shift = len(f) - len(g)
            coeff = f[-1] * inverse % prime
            for i, a in enumerate(g):
                f[shift + i] -= coeff * a
            f = reduce_poly(f, prime)
        f, g = g, f
    return len(f) == 1


def split_primes(start, count):
    found = []
    candidate = start
    while len(found) < count:
        if candidate % 3 == 1 and all(
            candidate % i for i in range(2, isqrt(candidate) + 1)
        ):
            found.append(candidate)
        candidate += 1
    return found


def pairs_from_divisors(factors):
    n = prod(p**e for p, e in factors)
    divisors = [1]
    for p, e in factors:
        divisors = [s * p**i for s in divisors for i in range(e + 1)]
    pairs = []
    for s in divisors:
        if not n <= s**3 <= 4 * n:
            continue
        h, rem = divmod(4 * (n // s) - s * s, 3)
        if rem or h < 0:
            continue
        z = isqrt(h)
        if z * z == h and (s - z) % 2 == 0:
            a, b = (s - z) // 2, (s + z) // 2
            assert 0 <= a <= b and a**3 + b**3 == n
            pairs.append((a, b))
    return sorted(pairs)


def check_polynomials():
    # Several offsets coalesce modulo the witness 19, including a whole
    # three-element cluster. A different good prime certifies separability.
    offsets = [0, 19, 38, 1, 20, 39, 2, 21, 40]
    good_primes = [101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 1009]
    count = 0
    for k in (1, 2, 3, 7):
        pool = offsets[:3 * k] if k < 7 else list(range(21))
        choices = combinations(pool, k) if k < 7 else [
            tuple(pool[:7]), tuple(pool[::3]), tuple(pool[-7:])
        ]
        for subset in choices:
            others = [c for c in pool if c not in subset]
            for b in (13, 19):
                v = discriminant_poly(1729, b, subset, others)
                assert any(squarefree_mod(v, p) for p in good_primes)
                count += 1
    # Dropping the valuation condition really can create a repeated root.
    # R=(X^2-1)(X^2-4), S=X^2-16, delta=(1/64)^3.
    r, s = linear_product([-2, -1, 1, 2]), linear_product([-4, 4])
    bad = [64**3 * x - y for x, y in zip(cube(r), cube(multiply(s, s)))]
    assert bad[:2] == [0, 0] and bad[2] != 0
    return count


def check_integer_fibers():
    base = [(7, 1), (13, 1), (19, 1)]
    assert pairs_from_divisors(base) == [(1, 12), (9, 10)]
    for k in (1, 2):
        primes = split_primes(1000, 3 * k)
        m = prod(primes)
        assert pairs_from_divisors(base + [(p, 3) for p in primes]) == [
            (m, 12 * m), (9 * m, 10 * m)
        ]
    # This control has two distinct gcds before a new cluster is added.
    original = [(2, 3), (3, 3), (19, 1)]
    assert pairs_from_divisors(original) == [(2, 16), (9, 15)]
    new_primes = split_primes(1000, 3)
    m = prod(new_primes)
    assert pairs_from_divisors(original + [(p, 3) for p in new_primes]) == [
        (2 * m, 16 * m), (9 * m, 15 * m)
    ]


def check_large_primitive_fiber():
    k, cofactor = 7, 1729
    primes = split_primes(10**8, 3 * k)
    m = prod(primes)
    counters = {13: [0, 0], 19: [0, 0]}
    for subset in combinations(primes, k):
        s = prod(subset)
        r = m // s
        r3, s6 = r**3, s**6
        for b, counts in counters.items():
            if cofactor * r3 < b**3 * s6 < 4 * cofactor * r3:
                counts[0] += 1
                value = 3 * ((4 * cofactor // b) * r3 - b**2 * s6)
                counts[1] += isqrt(value)**2 == value
    assert list(counters.values()) == [[comb(21, 7), 0]] * 2
    return primes[0], primes[-1], counters


if __name__ == "__main__":
    print("Certified squarefree polynomials:", check_polynomials())
    check_integer_fibers()
    print("Complete divisor enumeration agreed at the two base integers and three multiples.")
    print("21-prime span and real-admissible/square counts:", check_large_primitive_fiber())

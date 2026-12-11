"""Verify the local square counts, split-product classes, and coupled character conditions."""

from itertools import combinations, product
from math import prod

from check_witness import is_prime


def symbol(value, p):
    sign = pow(value, p // 2, p)
    return -1 if sign == p - 1 else sign


def unit_obstruction(d, a, p):
    if p == 2:
        return a % 2 == 0
    sign = symbol(d, p)
    if (a * a - 4 * d * d) % p == 0:
        return sign == -1
    return p in (3, 5) and a % p == 0 and sign == 1


def check_modulus(p, exponent):
    modulus = p**exponent
    squares = {x * x % modulus for x in range(modulus)}
    units = [x for x in range(modulus) if x % p]
    cases = 0
    for d in range(modulus):
        for a in range(modulus):
            if d % p == a % p == 0:
                continue
            plus, minus = a + 2 * d, a - 2 * d
            count = sum((d + plus * x) % modulus in squares
                        and (d + minus * x) % modulus in squares for x in units)
            if p != 2 or exponent >= 3:
                assert (count == 0) == unit_obstruction(d, a, p)
            if exponent == 1 and p != 2 and (d * plus * minus) % p:
                expected = (p + 2 - symbol(plus * minus, p) + symbol(plus, p)
                            + symbol(-minus, p) - 4 * (symbol(d, p) == 1))
                assert 4 * count == expected
            cases += 1
    return cases


def check_coupled_rows():
    for marker in (2, 17):
        assert symbol(29, 5) == symbol(5, 29) == 1
        assert all(symbol(q, p) == -1 for q in (marker, 37) for p in (5, 29))
        assert (29 * marker * 37) % 5 == 1
        assert pow(5 * marker * 37, 7, 29) == 28
        # Enumerate all assignments of these four primes to the two sides.
        support = [5, 29, marker, 37]
        for bits in range(16):
            passed = 0
            for i, p in enumerate(support[:2]):
                opposite = 1
                cofactor = 1
                for j, q in enumerate(support):
                    if j != i:
                        cofactor *= q
                        if ((bits >> i) ^ (bits >> j)) & 1:
                            opposite *= q
                passed += (opposite**2 - cofactor) % p == 0
            assert passed < 2


def check_tail_classes():
    base = (2, 3, 5, 7, 11, 13)
    d_all = prod(base)
    derivative = sum(d_all // q for q in base)
    # Each unit reduces to q away from q and to 1 at q.
    units = {q: q + (d_all // q) * pow(d_all // q, -1, q) * (1 - q) for q in base}
    small_classes = set()
    for count in range(len(base) + 1):
        for core in combinations(base, count):
            d = prod(core)
            e = d_all // d
            unit = prod(units[q] for q in core)
            residue = derivative * pow(unit, -2, d_all) % d_all
            for q in base:
                left = d // q if q in core else d
                right = e if q in core else e // q
                assert left * residue % q == right % q
            if d**4 <= d_all:
                assert residue not in small_classes
                small_classes.add(residue)


def check_cubic_rows():
    support = (2, 19, 487, 1051)
    assert all(is_prime(p) for p in support)
    assert (2 * 1051 - 487) % 19 == 0 and (19 * 1051 - 2) % 487 == 0
    assert pow(487, 6, 19) == pow(19, 162, 487) == 1
    assert (pow(2, 6, 19), pow(1051, 6, 19)) == (7, 11)
    assert pow(2, 162, 487) == pow(1051, 162, 487) == 232
    for signs in product((1, -1), repeat=len(support)):
        for p in (19, 487):
            ratio = prod(pow(q, s, p) for q, s in zip(support, signs) if q != p)
            passes = pow(ratio, (p - 1) // 3, p) == 1
            assert passes == ((signs[0] == signs[3]) == (p == 19))
    # Four signs summing to zero give the exact-one condition with a positive anchor.
    for signs in product((1, -1), repeat=3):
        assert ((1 + sum(signs)) % 3 == 0) == (signs.count(1) == 1)

    z = 267396326909778446860703
    factors = (2, 19, 281, 487, 4277957, 12019880351)
    assert prod(factors) == z - 1 and all(is_prime(q) for q in factors)
    assert pow(5, z - 1, z) == 1 and all(pow(5, (z - 1) // q, z) != 1 for q in factors)
    left, right = (2, 1051, 4441441, 10363361, z), (19, 487)
    assert all(is_prime(q) for q in left[:-1] + right)
    for q in left[2:]:
        assert q % (19 * 487) == 1
    for p in left + right:
        a = prod(q for q in left if q != p)
        b = prod(q for q in right if q != p)
        odd_part = (p - 1) // ((p - 1) & -(p - 1))
        assert pow(a * pow(b, -1, p), odd_part, p) == 1 % p
    assert (sum(right) - 4 * sum(q % 4 == 3 for q in right)
            - 4 * len(left) - 2 * len(right) + 6) % 32 == 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the congruences.")
    cases = sum(check_modulus(p, 1) for p in range(3, 60) if is_prime(p))
    for p, e in [(2, 5), (3, 3), (5, 2), (7, 2)]:
        cases += check_modulus(p, e)
    check_coupled_rows()
    check_tail_classes()
    check_cubic_rows()
    print(f"Checked {cases:,} coefficient pairs, all 64 base partitions, "
          "and the character obstructions at 5, 29 and at 19, 487.")

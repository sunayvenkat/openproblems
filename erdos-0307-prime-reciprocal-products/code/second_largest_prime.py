"""Test every base with at most one prime above 293, using the bound x > 479."""

import json
from collections import Counter
from itertools import combinations
from math import isqrt, prod
from pathlib import Path

from flint import fmpz

from check_witness import is_prime
from odd_support_bounds import product_and_derivative


def square_roots(value, factors):
    roots, modulus = [0], 1
    for p, exponent in Counter(factors).items():
        assert p % 2 and fmpz(p).is_prime() and value % p
        root = int(fmpz(value).sqrtmod(p))
        power = p
        for _ in range(1, exponent):
            correction = (value - root * root) // power * pow(2 * root, -1, p) % p
            root += power * correction
            power *= p
        assert root * root % power == value % power
        inv = pow(modulus, -1, power)
        roots = [r + modulus * ((s - r) * inv % power) for r in roots for s in (root, -root)]
        modulus *= power
    return sorted(roots)


def square_tails(base, derivative, sign, factors, lower, upper):
    slope = derivative + sign * 2 * base
    assert slope == prod(factors) and slope > 0
    cap = isqrt(base + slope * upper)
    inspected = 0
    matches = []
    for residue in square_roots(base, factors):
        for root in range(residue, cap + 1, slope):
            x = (root * root - base) // slope
            if x < lower:
                continue
            inspected += 1
            other = base + (derivative - sign * 2 * base) * x
            if other >= 0 and isqrt(other)**2 == other:
                matches.append(x)
    return matches, inspected


def verify_slope(d, a, record, counts):
    sign = record["slope"]
    assert sign in (-1, 1)
    slope = a + sign * 2 * d
    if "divisor" in record:
        divisor = record["divisor"]
        assert divisor > 1 and divisor % 2 and slope % divisor == 0
        assert fmpz(d).jacobi(divisor) == -1
        counts["nonsquare divisor"] += 1
    else:
        matches, inspected = square_tails(d, a, sign, record["factors"], 480, (d-1)//2)
        assert not matches
        counts["full roots"] += 1
        counts["root candidates"] += inspected


def check():
    path = Path(__file__).resolve().parents[1] / "results" / "second-largest-293.jsonl"
    records = {}
    for line in path.read_text(encoding="ascii").splitlines():
        record = json.loads(line)
        key = tuple(record["omitted"])
        assert key not in records
        records[key] = record
    pool = [p for p in range(2, 294) if is_prime(p)]
    assert len(pool) == 62
    counts = Counter()
    open_bases = []
    for count in range(3):
        for omitted in combinations(pool, count):
            primes = [p for p in pool if p not in omitted]
            d, a = product_and_derivative(primes)
            if 479 * a + d <= 958 * d:
                counts["mass"] += 1
                continue
            assert d % 2 == 0 and a % 2 == 1
            x8 = (5 - d) * a % 8
            if (sum(p % 4 == 1 for p in primes) + (x8 % 4 == 1)) % 4 != 2:
                counts["modulo 8"] += 1
                continue
            if a < 2 * d:
                counts["finite tail"] += 1
                for x in range(480, d // (2 * d - a) + 1):
                    plus = d + (a + 2 * d) * x
                    minus = d + (a - 2 * d) * x
                    assert isqrt(plus)**2 != plus or isqrt(minus)**2 != minus
                continue
            record = records.pop(omitted, None)
            if record is None:
                open_bases.append(omitted)
                continue
            verify_slope(d, a, record, counts)
    assert not records
    print(dict(counts))
    print("Unexcluded bases (omissions from the 62-prime pool):", open_bases)
    return open_bases


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificates.")
    assert square_roots(4, [3, 3, 3, 5, 5]) == [r for r in range(675) if r*r % 675 == 4]
    assert 1 in square_tails(30, 31, 1, [7, 13], 1, 14)[0]
    assert not check()

"""Verify principal generators and one-sided Poitou bounds for x^p-2, p=19,23."""

import argparse
import gzip
import json
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from math import isqrt
from pathlib import Path


def primes_through(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = b"\0\0"
    for q in range(2, isqrt(limit) + 1):
        if prime[q]:
            prime[q*q::q] = bytes((limit - q*q) // q + 1)
    return [q for q in range(2, limit + 1) if prime[q]]


def norm(coefficients):
    """Bareiss determinant of multiplication in the power basis."""
    d = len(coefficients)
    matrix = [[coefficients[(i-j) % d] * (2 if i < j else 1)
               for j in range(d)] for i in range(d)]
    previous, sign = 1, 1
    for k in range(d - 1):
        if matrix[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, d) if matrix[i][k]), None)
            if pivot_row is None:
                return 0
            matrix[k], matrix[pivot_row] = matrix[pivot_row], matrix[k]
            sign = -sign
        row = matrix[k]
        pivot = row[k]
        for i in range(k + 1, d):
            other = matrix[i]
            factor = other[k]
            for j in range(k + 1, d):
                other[j] = (pivot * other[j] - factor * row[j]) // previous
        previous = pivot
    return sign * matrix[-1][-1]


def lower_weight(q):
    # Decimal.ln and Decimal.exp are correctly rounded to nearest. Bracket
    # each by its adjacent representable values before directed arithmetic.
    log_q = Decimal(q).ln()
    log_lower, log_upper = log_q.next_minus(), log_q.next_plus()
    total = Decimal(0)
    for m in range(1, 13):
        with localcontext() as upper:
            upper.rounding = ROUND_CEILING
            exponent_upper = (m * log_upper / 10) ** 2
        exponential_lower = exponent_upper.copy_negate().exp().next_minus()
        total += 4 * log_lower * exponential_lower / (19 * (q**m + 1))
    return total


def verify_generators(degree, limit):
    primes = [q for q in primes_through(limit) if q % degree != 1]
    data = Path(__file__).with_name(f"class{degree}-witnesses.jsonl.gz")
    with gzip.open(data, "rt", encoding="ascii") as rows:
        for q in primes:
            record = json.loads(next(rows))
            assert len(record) == degree + 1 and all(type(x) is int for x in record)
            assert record[0] == q and abs(norm(record[1:])) == q
        assert next(rows, None) is None
    return primes


def check19():
    primes = verify_generators(19, 130000)
    with localcontext() as ctx:
        ctx.prec = 34
        ctx.rounding = ROUND_FLOOR
        lower_sum = sum(map(lower_weight, primes))
        assert lower_sum > Decimal("1.43")
        print(f"Degree 19: {len(primes)} independently checked principal prime ideals.")
        print(f"Certified lower prime sum: {lower_sum}")


SCALE = 10**10


def log_bounds(integer):
    with localcontext() as ctx:
        ctx.prec = 40
        floor_approximation = int(Decimal(integer).ln() * SCALE)
    return floor_approximation - 1, floor_approximation + 2


def residue_degrees(q, n):
    if q in (2, n):
        return [(1, 1)]
    if q % n == 1:
        return [(1, n)] if pow(2, (q-1)//n, q) == 1 else [(n, 1)]
    f, u = 1, q % n
    while u != 1:
        f += 1
        u = u * q % n
    return [(1, 1), (f, (n-1)//f)]


def check23():
    n, support = 23, 400000
    principal = set(verify_generators(n, 80000))
    left, right = log_bounds(support)
    lower = 0
    for q in primes_through(support):
        a, b = log_bounds(q)
        for f, count in residue_degrees(q, n):
            size = q**f
            power, m = size, 1
            while power < support:
                if f == 1 and q in principal:
                    assert count == 1
                    term = 4 * f * a * max(0, left - m*f*b)
                    lower += term // (n * (power + 1) * left)
                else:
                    term = 4 * f * b * max(0, right - m*f*a)
                    denominator = n * (power + 1) * right
                    lower -= count * ((term + denominator - 1) // denominator)
                power *= size
                m += 1
    assert lower > 88*SCALE//100
    print(f"Degree 23: {len(principal)} independently checked principal prime ideals.")
    print(f"Certified lower signed prime sum: {lower}/{SCALE}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--degree", type=int, choices=(19, 23))
    degree = parser.parse_args().degree
    if degree in (None, 19):
        check19()
    if degree in (None, 23):
        check23()

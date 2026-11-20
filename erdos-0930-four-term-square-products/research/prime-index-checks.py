"""Exact finite checks for the common-exponent and Frobenius arguments."""

from collections import Counter
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path


pell = run_path(str(Path(__file__).with_name("search_four_blocks.py")))


def matrix_product(a, b, modulus):
    return tuple(
        (a[2*i] * b[j] + a[2*i + 1] * b[j + 2]) % modulus
        for i in range(2) for j in range(2)
    )


def recurrence_value(index, modulus):
    # V_0=0, V_1=1 and V_(n+2)=6V_(n+1)-V_n.
    power = (6, -1, 1, 0)
    value = (1, 0, 0, 1)
    while index:
        if index % 2:
            value = matrix_product(value, power, modulus)
        power = matrix_product(power, power, modulus)
        index //= 2
    return value[2]


def check_pell_primes():
    exceptions = {}
    primes = pell["small_primes"](5, 49_999)
    for q in primes:
        index = q - (1 if q % 8 in (1, 7) else -1)
        modulus = q**3
        value = pell["pell_eight"](index, modulus)[1]
        assert value == recurrence_value(index, modulus)
        assert value and value % q == 0
        if value % (q*q) == 0:
            exceptions[q] = value // (q*q)
    assert len(primes) == 5131 and set(exceptions) == {13, 31}
    return len(primes), exceptions


def check_forbidden_prime_divisors():
    witnesses = ((10_000_000_319, 1), (10_000_000_589, -1),
                 (10_000_001_117, 1), (10_000_002_959, 1))
    for q, sign in witnesses:
        ell = 8*q + 1
        for candidate in (q, ell):
            assert pell["small_primes"](candidate, candidate) == [candidate]
        assert pow(5, (ell - 1) // 2, ell) == ell - 1
        assert pell["pell_eight"](q, ell) == (sign % ell, 0)
        assert recurrence_value(q, ell) == 0
        assert recurrence_value(q + 1, ell) == sign % ell
    return len(witnesses)


def check_affine_norms():
    total = 0
    for p in (3, 5, 7, 11):
        identity = tuple(range(p))
        even_vectors = [v for v in range(1 << p) if v.bit_count() % 2 == 0]
        for a in range(1, p):
            for b in range(p):
                permutation = tuple((a*i + b) % p for i in range(p))
                power, order = permutation, 1
                while power != identity:
                    power = tuple(permutation[i] for i in power)
                    order += 1
                if permutation == identity:
                    predicted_rank = p - 1
                elif a == 1:
                    predicted_rank = 0
                else:
                    predicted_rank = (p - 1) // order
                action = [0] * (1 << p)
                for v in range(1, 1 << p):
                    bit = v & -v
                    action[v] = action[v ^ bit] | (1 << permutation[bit.bit_length() - 1])
                images = Counter()
                for v in even_vectors:
                    current, image = v, 0
                    for _ in range(order):
                        image ^= current
                        current = action[current]
                    images[image] += 1
                assert len(images) == 2**predicted_rank
                assert set(images.values()) == {2**(p - 1 - predicted_rank)}
                total += len(even_vectors)
    return total


def check_matrix_counts():
    total = 0
    for dimension in range(5):
        size = 1 << dimension
        for columns in range(5):
            count = 0
            for vectors in product(range(size), repeat=columns):
                span = {0}
                for v in vectors:
                    span |= {w ^ v for w in span}
                count += len(span) == 2**columns
            predicted = prod(size - 2**i for i in range(columns)) if columns <= dimension else 0
            assert count == predicted
            total += size**columns
    return total


if __name__ == "__main__":
    prime_count, exceptions = check_pell_primes()
    print(f"{prime_count} prime moduli checked by two recurrences; V/q^2 mod q: {exceptions}")
    print(f"{check_forbidden_prime_divisors()} forbidden prime divisors above 10^10 checked")
    print(f"{check_affine_norms()} even sign vectors checked across the affine fibres")
    print(f"{check_matrix_counts()} binary matrices checked for the full-column-rank count")

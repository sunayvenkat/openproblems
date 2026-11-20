"""Exact finite controls for the Erdős120 sparse-window method barrier.

No optimization or conjecture search is performed.  The mathematical statement
and proof are in other_frameworks.md; these finite checks are additional controls.
"""

from fractions import Fraction
from itertools import product
from pathlib import Path
import json
import random


OUT = Path(__file__).with_name("prefix_scale_checks.json")


def prefix_check(q, depth):
    words = list(product(range(q), repeat=depth))
    size = len(words)
    cylinders = []
    for word in words:
        row = []
        for i in range(depth):
            prefix = word[:i] + ((word[i] + 1) % q,)
            row.append(sum(1 << j for j, other in enumerate(words)
                           if other[:i + 1] == prefix))
        cylinders.append(row)
    worst_excess = -size
    equalities = 0
    for holes in range(1 << size):
        caught = 0
        for j, row in enumerate(cylinders):
            if not ((holes >> j) & 1) and any(mask & holes == mask for mask in row):
                caught += 1
        excess = caught - holes.bit_count()
        assert excess <= 0
        worst_excess = max(worst_excess, excess)
        equalities += excess == 0
    return {"q": q, "depth": depth, "hole_sets": 1 << size,
            "max_caught_outside_minus_holes": worst_excess,
            "equalities": equalities}


def floor(value):
    return value.numerator // value.denominator


def window(x, exponent, q):
    return floor(x * (1 << exponent)) % q


def good_center(x, indices, H, with_tail):
    exponents = {i: 1 << i for i in indices}
    for i in indices:
        value = x * (1 << exponents[i])
        if value - floor(value) >= 1 - Fraction(1, 1 << H):
            return False
    shifts = indices + ([indices[-1] + 1] if with_tail else [])
    for i in shifts:
        ki = 1 << i
        for j in indices:
            if j >= i:
                continue
            value = x * (1 << exponents[j])
            if value - floor(value) >= 1 - Fraction(2, 1 << (ki - exponents[j])):
                return False
    return True


def encode_scale(x, indices, L, H, desired):
    """Prescribe every later output word by disjoint guarded scale blocks."""
    q = 1 << L
    digits = {}
    for (i, j), target in desired.items():
        D = (1 << j) - (1 << i)
        first, last = D - L + 1, D + 3
        assert first > H
        assert all(position not in digits for position in range(first, last + 1))
        X = x * (1 << (1 << j))
        selected = None
        for cell in range(q * 8):
            left = Fraction(cell, 8)
            right = Fraction(cell + 1, 8)
            midpoint = X + (left + right) / 2
            output_floor = floor(midpoint)
            if (output_floor % q == target and
                    X + left > output_floor and X + right < output_floor + 1):
                selected = cell
                break
        assert selected is not None
        bits = f"{selected:0{L + 3}b}"
        for position, bit in zip(range(first, last + 1), bits):
            digits[position] = int(bit)
    lam = 1 + sum((Fraction(bit, 1 << position) for position, bit in digits.items()),
                  Fraction(0))
    assert 1 <= lam < 1 + Fraction(1, 1 << H)
    return lam, len(digits)


def scale_check():
    N, m, L, H = 4, 4, 2, 8
    indices = list(range(N, N + m))
    assert (1 << N) > H + L + 3
    q = 1 << L
    rng = random.Random(120176)
    denominator_exponent = (1 << indices[-1]) + 19
    tests = 0
    bit_counts = set()
    centers = 0
    while centers < 12:
        x = Fraction(rng.randrange(1 << denominator_exponent), 1 << denominator_exponent)
        if not good_center(x, indices, H, with_tail=True):
            continue
        centers += 1
        old = {i: window(x, 1 << i, q) for i in indices}
        for _ in range(10):
            desired = {(i, j): rng.randrange(q) for i in indices for j in indices if i < j}
            lam, bit_count = encode_scale(x, indices, L, H, desired)
            bit_counts.add(bit_count)
            for i in indices:
                shifted = x + lam / (1 << (1 << i))
                for j in indices:
                    expected = (old[j] if j < i else
                                (old[j] + 1) % q if j == i else desired[i, j])
                    assert window(shifted, 1 << j, q) == expected
            # The first unused index bounds every later shift simultaneously.
            tail_shifted = x + lam / (1 << (1 << (indices[-1] + 1)))
            assert all(window(tail_shifted, 1 << j, q) == old[j] for j in indices)
            tests += 1
    eta = m * Fraction(1, 1 << H)
    for i in indices + [indices[-1] + 1]:
        for j in indices:
            if j < i:
                eta += Fraction(2, 1 << ((1 << i) - (1 << j)))
    return {"N": N, "m": m, "L": L, "H": H,
            "centers": centers, "independent_prescriptions": tests,
            "scale_bits_assigned": sorted(bit_counts),
            "eta_with_tail_exact": str(eta), "eta_with_tail_float": float(eta),
            "all_earlier_own_later_and_tail_word_checks": "PASS"}


def run():
    result = {"prefix_exhaustions": [prefix_check(2, 4), prefix_check(3, 2), prefix_check(4, 2)],
              "guarded_scale_encoding": scale_check(),
              "scope": "Finite controls only; no full Erdős120 solution or universality claim."}
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run()

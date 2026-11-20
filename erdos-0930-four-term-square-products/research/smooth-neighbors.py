"""All-exponent certificate for balancing indices within 7 of a 5-smooth integer.

Run with Python 3.9 or later in the directory containing the sibling certificates.
"""

from functools import cache
from itertools import product
from math import gcd, prod
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
PHASE_SIEVE = run_path(str(HERE / "mixed-density.py"))
PELL_POWER = run_path(str(HERE / "binary-neighbors.py"))["quadratic_power"]
CHEBYSHEV = PHASE_SIEVE["FIELD"]["modular_chebyshev"]
PRIME_FACTORS = cache(PHASE_SIEVE["FIELD"]["prime_divisors"])
PRIMES = run_path(str(HERE / "prime-class-check.py"))["primes_through"](200_000)
COARSE_MODULUS = 3_603_600
COARSE_FINAL = [419, 991, 313, 131, 911, 937, 71, 571, 659, 1429]
PERIODS = (60, 120, 240, 720)
TAIL = 8


def shift_fields(bases, period, onset, prime_limit):
    modulus = gcd(*(q**onset * (q**period - 1) for q in bases))
    fields = []
    for p in PRIMES[1:]:
        if p > prime_limit:
            break
        group = p - (1 if p % 8 in (1, 7) else -1)
        order = gcd(group, modulus)
        if PELL_POWER(3, 8, order, p) != (1, 0):
            continue
        if min(max(PRIME_FACTORS(p-1)), max(PRIME_FACTORS(p+1))) > 37:
            continue
        for q in PRIME_FACTORS(order):
            while order % q == 0 and PELL_POWER(3, 8, order//q, p) == (1, 0):
                order //= q
        fields.append((p, order))
    return modulus, fields


@cache
def local_rule(p, reduced_j):
    v = PELL_POWER(3, 8, reduced_j, p)[1]
    if v in (1, p-1):
        return None
    split = pow((v*v-1) % p, (p-1)//2, p) == 1
    order = (p-1) if split else (p+1)
    factors = PRIME_FACTORS(order)
    if max(factors) > 37:
        return None
    for q in factors:
        while order % q == 0 and CHEBYSHEV(v, order//q, p) == 1:
            order //= q
    return order, p, v


def empty_exponent_set(j, fields):
    """True only when an exhaustive finite-field intersection is empty."""
    rules = sorted(rule for p, order in fields if (rule := local_rule(p, j % order)))
    modulus, residues = 1, [0]
    while rules:
        best = min(range(len(rules)), key=lambda i: rules[i][0] // gcd(rules[i][0], modulus))
        order, p, v = rules.pop(best)
        multiplier = order // gcd(order, modulus)
        if len(residues) * multiplier > 12_000:
            return False
        next_modulus = modulus * multiplier
        next_residues = []
        allowed = {}
        for old in residues:
            for lift in range(old, next_modulus, modulus):
                k = min(lift % order, -lift % order)
                if k not in allowed:
                    value = (5 + 4*CHEBYSHEV(v, k, p)) % p
                    allowed[k] = gcd(k, order) == 1 and pow(value, (p-1)//2, p) in (0, 1)
                if allowed[k]:
                    next_residues.append(lift)
        if not next_residues:
            return True
        modulus, residues = next_modulus, next_residues
    return False


def coarse_classes(bases, offsets):
    modulus = COARSE_MODULUS
    even = bases[0] == 2
    orbit = PHASE_SIEVE["generated_residues"](modulus, 2 if even else 1, bases)
    residues = {(n+s) % modulus for n in orbit for s in offsets}
    assert all(j % 2 for j in residues)
    half_indices = sorted((j-1)//2 for j in residues)
    fields = [p for p in PRIMES if 2 < p <= 5_000 and PELL_POWER(3, 8, modulus, p) == (1, 0)]
    assert set(COARSE_FINAL) <= set(fields)
    for phase in (*PHASE_SIEVE["PHASES"], 600):
        half_indices = PHASE_SIEVE["apply_phase"](half_indices, fields, phase, True)
    half_indices = PHASE_SIEVE["apply_phase"](half_indices, COARSE_FINAL, 360_360, True)
    survivors = {2*k+1 for k in half_indices}

    assert all(pow(q, TAIL+60, modulus) == pow(q, TAIL, modulus) for q in bases)
    powers = [[pow(q, a, modulus) for a in range(TAIL+60)] for q in bases]
    ranges = [range(int(even and i == 0), TAIL+60) for i in range(len(bases))]
    classes = []
    for exponents in product(*ranges):
        n = prod(row[a] for row, a in zip(powers, exponents)) % modulus
        for s in offsets:
            if (n+s) % modulus in survivors:
                classes.append((exponents, s))
    return classes


def scan(bases, offsets):
    classes = coarse_classes(bases, offsets)
    old_period = 60
    counts = []
    for period in PERIODS:
        modulus, fields = shift_fields(bases, period, TAIL, 50_000)
        candidates = []
        for exponents, s in classes:
            lifts = [(a,) if a < TAIL else range(a, TAIL+period, old_period) for a in exponents]
            candidates.extend((new, s) for new in product(*lifts))
        classes = []
        admissible = {}
        for exponents, s in candidates:
            j = (prod(pow(q, a, modulus) for q, a in zip(bases, exponents)) + s) % modulus
            if j not in admissible:
                admissible[j] = j in (1, 5) or not empty_exponent_set(j, fields)
            if admissible[j]:
                classes.append((exponents, s))
        counts.append((len(fields), len(candidates), len(classes)))
        print("bases, period, fields, input, output", bases, period, *counts[-1], flush=True)
        old_period = period
    fixed = [(exponents, s) for exponents, s in classes if max(exponents) < TAIL]
    boundary = {prod(q**a for q, a in zip(bases, exponents))+s for exponents, s in fixed}
    assert boundary == {-1, 1, 5}
    return counts, len(fixed), [entry for entry in classes if entry not in fixed]


def verify():
    cases = [
        ((2, 3, 5), tuple(range(-7, 8, 2)), [6857, 35, 41, 40], [23, 27, 22, 17], 13,
         [((a, 0, 0), -7) for a in (183, 363, 543, 723)]),
        ((3, 5), tuple(range(-6, 7, 2)), [48, 16, 20, 28], [13, 15, 16, 11], 10,
         [((0, 721), -6)]),
    ]
    for bases, offsets, inputs, outputs, expected_fixed, expected_tails in cases:
        counts, fixed, tails = scan(bases, offsets)
        assert counts == list(zip([229, 252, 337, 543], inputs, outputs))
        assert fixed == expected_fixed and sorted(tails) == expected_tails
        print("fixed boundary classes and nonconstant classes", fixed, tails, flush=True)

    for base, representatives, s, limit in [(2, (183, 363, 543, 723), -7, 200_000),
                                            (5, (721,), -6, 50_000)]:
        modulus, fields = shift_fields((base,), 720, 20, limit)
        for exponent in representatives:
            assert exponent >= 20
            j = (pow(base, exponent, modulus) + s) % modulus
            assert empty_exponent_set(j, fields)
            print("closed tail: base, exponent representative, offset, fields",
                  base, exponent, s, len(fields), flush=True)
    assert PELL_POWER(3, 8, 5, 10_000) == (3363, 1189)
    assert 4*1189+5 == 69**2
    print("Only positive balancing index with a positive even start: 5.")


if __name__ == "__main__":
    verify()

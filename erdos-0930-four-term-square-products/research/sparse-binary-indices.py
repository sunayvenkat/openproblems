"""All-height certificate for up to six nonzero binary digits in a balancing index."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
SIEVE = run_path(str(HERE / "mixed-density.py"))
FIELD = SIEVE["FIELD"]
BINARY = run_path(str(HERE / "binary-neighbors.py"))
PRIMES = run_path(str(HERE / "prime-class-check.py"))["primes_through"]
PELL = FIELD["pell_eight"]
CHEB = FIELD["modular_chebyshev"]
SMALL = (2, 3, 5, 7, 11, 13, 17)
MODULUS = 720_720
SHIFT = (1 << 20) * ((1 << 60) - 1)
PHASES = (720, 2520, 7920, 10080, 9360, 12240, 21840, 18480, 600, 55440, 109200)


@cache
def smooth(n):
    for q in SMALL:
        while n % q == 0:
            n //= q
    return n == 1


def period_bound(p):
    return p - (1 if p % 8 in (1, 7) else -1)


def candidate_sums(moving_bits, allowed):
    # i represents a nonconstant bit in position i+1 of j. The sums are (j-1)/2.
    left_size = moving_bits//2
    right = defaultdict(list)
    for bits in combinations(range(79), moving_bits-left_size):
        value = sum(1 << i for i in bits)
        right[value % MODULUS].append((bits[0], value))
    for bits in combinations(range(79), left_size):
        value = sum(1 << i for i in bits)
        last = bits[-1] if bits else -1
        for residue in allowed:
            for first, other in right.get((residue-value) % MODULUS, ()):
                if first > last:
                    yield value+other


@cache
def rule(p, index):
    v = PELL(index, p)[1]
    if v in (1, p-1):
        return None
    split = pow((v*v-1) % p, (p-1)//2, p) == 1
    order = p-1 if split else p+1
    if not smooth(order):
        return None
    for q in SMALL:
        while order % q == 0 and CHEB(v, order//q, p) == 1:
            order //= q
    return order, p, v


def empty_intersection(rows):
    modulus, residues = 2, [1]
    while residues and rows:
        options = {lcm(modulus, d) for d, _, _ in rows}

        def score(new):
            # Search order only. Every filter below retains all admissible residues.
            active = sum(new % d == 0 for d, _, _ in rows)
            return Fraction(1 << (20*active), (new//modulus)**19), -new

        new = max(options, key=score)
        residues = [u for e in residues for u in range(e, new, modulus) if gcd(u, new) == 1]
        modulus = new
        later = []
        for row in rows:
            if modulus % row[0]:
                later.append(row)
                continue
            residues = [e for e in residues if BINARY["allowed"](row, e)]
            if not residues:
                return True
        rows = later
    return not residues


def verify():
    assert SHIFT % (2*MODULUS) == 0
    primes = PRIMES(1_000_000)[1:]
    fields = [p for p in primes if p <= 75_000 and BINARY["periodic_field"](p)]
    base_fields = [p for p in fields if PELL(2*MODULUS, p) == (1, 0)]
    allowed = range(MODULUS)
    for phase in (720, 2520, 10080, 18480, 55440, 109200):
        allowed = SIEVE["apply_phase"](allowed, base_fields, phase, True)
    assert (len(fields), len(base_fields), len(allowed)) == (440, 168, 1335)
    print("Periodic fields, base fields, allowed base residues:", len(fields),
          len(base_fields), len(allowed))
    final_fields = []
    for p in primes:
        if not (smooth(p-1) or smooth(p+1)):
            continue
        bound = period_bound(p)
        if PELL(SHIFT % bound, p) == (1, 0):
            final_fields.append((p, bound))

    for digits in range(2, 7):
        live = list(candidate_sums(digits-1, allowed))
        initial = len(live)
        for phase in PHASES:
            live = SIEVE["apply_phase"](live, fields, phase, True)
        final_count = len(live)
        if digits == 2:
            assert 2 in live
            live.remove(2)  # j=5 is the known positive pair.
        for value in live:
            j = 2*value+1
            rows = sorted(test for p, bound in final_fields if (test := rule(p, j % bound)))
            assert empty_intersection(rows), j
        print("Digits, after the base sieve, after fixed phases, final other indices:",
              digits, initial, final_count, 0, flush=True)


if __name__ == "__main__":
    verify()

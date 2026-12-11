"""Reconstruct partners from agreement with a reference set of primes."""

import csv
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path

from check_witness import is_prime
from size61_height import convergents
from test_size61_progressions import prime_table


RESULTS = Path(__file__).resolve().parents[1] / "results"
SCALE = 2**80


def reference_residue(d, u, j, derivative, defect=None):
    """For d*n-u*n'=defect and j dividing n, return n/j modulo u*j."""
    target = d if defect is None else defect * pow(d, -1, u) % u
    correction = d*d if defect is None else defect
    c = -correction * pow(u*derivative, -1, j) % j
    return c + j * ((target-c*j) * pow(j*j, -1, u) % u)


def recovered(d, u, j, derivative, height):
    """Return the only possible e <= height with 2*height*(j/gcd(j,e))^4 < u*j²."""
    return recover_from_residue(u, j, reference_residue(d, u, j, derivative), height)


def recover_from_residue(u, j, c, height):
    limit = isqrt((u*j*j - 1) // (2*height))
    if not limit:
        return None
    approx = Fraction(c, u*j).limit_denominator(limit)
    missing = isqrt(approx.denominator)
    if missing**2 == approx.denominator and j % missing == 0:
        e = c*j - u*approx.numerator*(j // missing)**2
        if 0 < e <= height:
            return e
    return None


def check_row(core, row, size, pool, extra_primes):
    d = prod(core)
    u = sum(d // p for p in core)
    primes = [p for p in pool if (d*u) % p]
    minimum = prod(primes[:size])
    height = max(d + u*10**143, 1000*minimum)
    fixed = prod(primes[:17])
    fixed_derivative = sum(fixed // p for p in primes[:17])
    step = fixed**2
    b = int(row["residue_mod_modulus_squared"])
    assert fixed == int(row["modulus"]) and primes[16] <= 73 < primes[17]
    assert 0 < b < step and 2**70*d*d < u*(d+u*b)
    assert size % 2 == 0 and (d + u*b) % fixed == 0
    assert (u*fixed_derivative*((d + u*b)//fixed) + d*d) % fixed == 0
    counts = Counter()

    def inspect(e):
        if e is None or e < minimum or (e-d) % (u*step) != u*b:
            return
        counts["recovered in progression"] += 1
        x = (e-d) // u
        rem, lower_mass, upper_mass = e, 0, 0
        target = SCALE*d*(e-d)
        for segment in (pool, extra_primes):
            for p in segment:
                if rem % p == 0:
                    if e // p % p != d*x % p or (d*u) % p == 0 or e % (p*p) == 0:
                        counts["failed prime divisor"] += 1
                        return
                    rem //= p
                    lower_mass += SCALE // p
                    upper_mass += (SCALE+p-1) // p
            least = segment[-1] + 1
            n = rem.bit_length() // (least.bit_length()-1)
            tail = n * ((SCALE+least-1) // least)
            if not u*e*lower_mass <= target <= u*e*(upper_mass+tail):
                counts["failed reciprocal sum"] += 1
                return
            if segment is pool and pow(2, x-1, x) != 1:
                counts["fifth prime composite"] += 1
                return
        if not is_prime(x):
            counts["fifth prime composite"] += 1
            return
        raise ArithmeticError(f"Inspect remaining candidate for d={d}, x={x}, e={e}.")

    def inspect_reference(j, c):
        inspect(recover_from_residue(u, j, c, height))

    def inspect_divisor(f, c):
        e = f*c
        if e <= height:
            inspect(e)

    partial, derivatives = check_height(d, u, primes, size, height, counts,
                                        inspect_reference, inspect_divisor)
    assert counts["fifth prime composite"] == 0
    # Check all recoverable products around these references, including e above height.
    for index in range(17, size+17):
        j = partial[index]
        counts["initial segments"] += 1
        limit = isqrt((u*j*j-1) // (2*minimum))
        if limit == 0:
            continue
        c = reference_residue(d, u, j, derivatives[index])
        for num, den in convergents(c, u*j, limit):
            missing = isqrt(den)
            if missing**2 != den or j % missing:
                continue
            f = j // missing
            e = c*j - u*num*f*f
            if e >= minimum and 2*e*den*den < u*j*j and gcd(e, j) == f:
                counts["products from convergents"] += 1
                inspect(e)
    return counts


def check_height(d, u, primes, size, height, counts, inspect_reference, inspect_divisor,
                 defect_limit=None, fixed_count=17):
    """Check products containing the fixed prefix, with count at least size and of its parity.

    Callbacks receive the reference product and its residue for unit defect when the
    defect varies, or for d² when checking the original Bado equation.
    """
    minimum = prod(primes[:size])
    correction = d*d if defect_limit is None else defect_limit
    reference_height = height if defect_limit is None else defect_limit*height
    single_height = height if defect_limit is None else 2*reference_height
    assert u*minimum**2 > single_height
    need = SCALE*(d*minimum - correction) // (u*minimum)
    weights = [(SCALE+p-1) // p for p in primes]
    partial, derivatives = [1], [0]
    table_limit = height**3
    for p in primes:
        derivatives.append(p*derivatives[-1] + partial[-1])
        partial.append(p*partial[-1])
        if partial[-1] > table_limit:
            break

    prefix_defect = None if defect_limit is None else 1

    @lru_cache(maxsize=None)
    def prefix_residue(index):
        return reference_residue(d, u, partial[index], derivatives[index], prefix_defect)

    @lru_cache(maxsize=None)
    def check_reference(index, omitted):
        j = partial[index] // omitted
        # A reference product times its residue also solves every divisor's congruences.
        inspect_reference(j, prefix_residue(index)*omitted % (u*j))
        counts["reference sets"] += 1

    def visit(index, kept, f, df, omitted, upper_mass):
        counts["prefixes"] += 1
        if u*f*f > single_height:
            counts["single residue"] += 1
            if index < len(partial):
                c = prefix_residue(index)*omitted % (u*f)
            else:
                c = reference_residue(d, u, f, df, prefix_defect)
            inspect_divisor(f, c)
            return
        product = f
        value = upper_mass
        count = kept
        best = value if count % 2 == size % 2 else 0
        skipped = []
        for j in range(index, len(primes)):
            q = primes[j]
            candidate = product*q
            if candidate > height:
                break
            if j+1 < len(partial):
                ref = partial[j+1] // omitted
                if u*candidate**4 > 2*reference_height*ref*ref:
                    skipped.append(j+1)
                    continue
            product = candidate
            count += 1
            value += weights[j]
            if count % 2 == size % 2:
                best = value
        else:
            raise ArithmeticError("Extend the eligible prime table.")
        if count < size or best < need:
            for j in skipped:
                check_reference(j, omitted)
            return
        p = primes[index]
        visit(index+1, kept+1, f*p, df*p+f, omitted, upper_mass+weights[index])
        visit(index+1, kept, f, df, omitted*p, upper_mass)

    visit(fixed_count, fixed_count, partial[fixed_count], derivatives[fixed_count],
          1, sum(weights[:fixed_count]))
    check_reference.cache_clear()
    prefix_residue.cache_clear()
    return partial, derivatives


def certificate():
    rows = [json.loads(line) for line in (RESULTS / "size61-progressions.jsonl").read_text().splitlines()]
    with (RESULTS / "core-partner-bounds.csv").open(newline="") as source:
        sizes = {tuple(map(int, fields[:4])): int(fields[-1]) for fields in list(csv.reader(source))[1:]}
    assert len(rows) == len(sizes) == 335
    assert {tuple(row["core"]) for row in rows} == sizes.keys()
    trial = prime_table(1_000_000)
    pool = [p for p in trial if p <= 12_000]
    extra_primes = trial[len(pool):]
    total = Counter()
    for row in rows:
        core = tuple(row["core"])
        total.update(check_row(core, row, sizes[core], pool, extra_primes))
    assert total["recovered in progression"] == sum(total[key] for key in (
        "failed prime divisor", "failed reciprocal sum", "fifth prime composite"))
    return total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the exclusions.")
    # Known Bado pair with x=1. The reference omits 23 and includes the extraneous 5.
    j = 2*3*5*11*31
    assert recovered(47057, 1, j, sum(j//p for p in (2, 3, 5, 11, 31)), 47058) == 47058
    # A second x=1 solution. Here the modulus u makes recovery possible with only 1559 shared.
    assert recovered(10923, 4667, 17*1559, 17+1559, 15590) == 15590
    print(dict(certificate()), flush=True)
    print("All 335 progressions exclude fifth primes through 10^143.")

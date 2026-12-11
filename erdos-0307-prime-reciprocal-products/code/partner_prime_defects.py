"""Recover a partner with one prime removed and its unknown positive defect together."""

import csv
import json
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod

from bado_reconstruct_partner import RESULTS, SCALE, check_height, reference_residue
from test_size61_progressions import prime_table


def recovered_defect(u, j, c, height, limit, *, divisor=False):
    """Recover (F,h) if 2*height*limit*(j/gcd(F,j))^4 < u*j²."""
    max_missing_squared = isqrt((u*j*j - 1) // (2*height*limit))
    if not max_missing_squared:
        return None
    if divisor:
        max_missing_squared = 1
    approx = Fraction(c, u*j).limit_denominator(limit*max_missing_squared)
    missing = gcd(j, approx.denominator)
    h, remainder = divmod(approx.denominator, missing**2)
    if remainder or h > limit or missing**2 > max_missing_squared:
        return None
    f = j // missing
    value = h*c*j - u*approx.numerator*f*f
    if 0 < value <= height and gcd(value, j) == f:
        return value, h
    return None


def signature_minima(core, u, fixed):
    d = prod(core)
    minima = {}
    h = 1
    while len(minima) < 32:
        if gcd(h, d*u*fixed) == 1:
            signs = tuple(pow(h, (p-1)//2, p) == 1 for p in core[1:])
            minima.setdefault(((h-d*u-4) % 8, *signs), h)
        h += 2
    return minima


def rejection(d, u, value, h, pool, extra):
    q, remainder = divmod(u*value + d*d, h)
    if remainder:
        return "nonintegral removed prime"
    target = SCALE*(d*value-h)
    rem, lower, upper = value, 0, 0
    for segment in (pool, extra):
        for p in segment:
            if rem % p == 0:
                if (d*u) % p == 0 or value % (p*p) == 0 or (u*(value//p)+h) % p:
                    return "failed prime divisor"
                rem //= p
                lower += SCALE // p
                upper += (SCALE+p-1) // p
        least = segment[-1] + 1
        tail_count = rem.bit_length() // (least.bit_length()-1)
        tail = tail_count * ((SCALE+least-1) // least)
        if not u*value*lower <= target <= u*value*(upper+tail):
            return "failed reciprocal sum"
    if q <= 73:
        return "removed prime at most 73"
    if pow(2, q-1, q) != 1:
        return "removed prime composite"
    raise ArithmeticError(f"Inspect remaining candidate for d={d}, F={value}, h={h}.")


def check_removed_prime(core, fixed, size, pool, extra, height, limit):
    d = prod(core)
    u = sum(d//p for p in core)
    primes = [p for p in pool if (d*u) % p]
    minimum = prod(primes[:size])
    counts = Counter()
    if minimum > height:
        counts["above height by factor count"] = 1
        return counts
    assert size % 2 == 1 and prod(primes[:17]) == fixed and primes[16] <= 73 < primes[17]
    derivative = sum(fixed//p for p in primes[:17])
    residue = fixed * reference_residue(d, u, fixed, derivative, 1)
    modulus = u*fixed*fixed

    def inspect(value, h):
        if value < minimum or (value-h*residue) % modulus or gcd(h, d*u*fixed) != 1:
            return
        counts["in progression"] += 1
        counts[rejection(d, u, value, h, pool, extra)] += 1

    def inspect_reference(j, c, *, divisor=False):
        candidate = recovered_defect(u, j, c, height, limit, divisor=divisor)
        if candidate is not None:
            inspect(*candidate)

    def inspect_divisor(j, c):
        inspect_reference(j, c, divisor=True)

    check_height(d, u, primes, size, height, counts, inspect_reference, inspect_divisor, limit)
    return counts


def initial_candidates(u, j, c, minimum, forbidden):
    """Cover 2*h*F*(j/gcd(j,F))^4 < u*j² with no upper bound on F or h."""
    modulus = u*j
    last_error, error = modulus, c
    last_den, den = 0, 1
    below = True
    min_error = (minimum+j-1) // j
    while error >= min_error:
        if below and 2*den*error < modulus and gcd(den, forbidden) == 1:
            missing = gcd(j, den)
            h, remainder = divmod(den, missing**2)
            outside = error // missing
            value = (j//missing)*outside
            if not remainder and value >= minimum and gcd(outside, j) == 1:
                yield value, h
        quotient, new_error = divmod(last_error, error)
        last_error, error = error, new_error
        last_den, den = den, quotient*den + last_den
        below = not below


def check_initial_references(core, fixed, size, pool, extra):
    d = prod(core)
    u = sum(d//p for p in core)
    primes = [p for p in pool if (d*u) % p]
    minimum = prod(primes[:size])
    assert prod(primes[:17]) == fixed
    counts = Counter()
    j, modulus, residue = 1, u, pow(d, -1, u)
    for i, p in enumerate(primes[:size+17], 1):
        square = p*p
        local = -p * pow(u, -1, p)
        residue += modulus * ((local-residue) * pow(modulus, -1, square) % square)
        modulus *= square
        j *= p
        if i < 17:
            continue
        counts["initial segments"] += 1
        if u*j*j <= 2*minimum:
            continue
        for value, h in initial_candidates(u, j, residue//j, minimum, d*u*fixed):
            counts["in progression"] += 1
            counts[rejection(d, u, value, h, pool, extra)] += 1
    return counts


def certificate():
    height, limit = 10**143, 10**6
    rows = [json.loads(s) for s in (RESULTS / "size61-progressions.jsonl").read_text().splitlines()]
    with (RESULTS / "core-partner-bounds.csv").open(newline="") as source:
        sizes = {tuple(map(int, r[:4])): int(r[-1]) for r in list(csv.reader(source))[1:]}
    assert len(rows) == len(sizes) == 335 and {tuple(row["core"]) for row in rows} == sizes.keys()
    trial = prime_table(1_000_000)
    pool = [p for p in trial if p <= 12_000]
    extra = trial[len(pool):]
    counts, initial, minima = Counter(), Counter(), Counter()
    for row in rows:
        core = tuple(row["core"])
        d, fixed = prod(core), int(row["modulus"])
        u = sum(d//p for p in core)
        minima.update(signature_minima(core, u, fixed).values())
        counts.update(check_removed_prime(core, fixed, sizes[core]-1, pool, extra, height, limit))
        initial.update(check_initial_references(core, fixed, sizes[core]-1, pool, extra))
    for tally in (counts, initial):
        assert tally["in progression"] == sum(tally[k] for k in (
            "nonintegral removed prime", "failed prime divisor", "failed reciprocal sum",
            "removed prime at most 73", "removed prime composite"))
    assert counts["reference sets"] == 14_546_532 and counts["nonintegral removed prime"] == 86
    assert counts["in progression"] == 86 and counts["above height by factor count"] == 255
    assert initial["initial segments"] == 61_238 and initial["in progression"] == 1_175_431
    assert sum(minima.values()) == 335*32 and minima[1] == 335 and max(minima) == 1693
    return counts, initial, minima


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the exclusions.")
    counts, initial, minima = certificate()
    print("Bounded search", dict(counts))
    print("Initial references", dict(initial))
    for lower in (79, 200, 500, 1000, 1500):
        print(f"{sum(n for h, n in minima.items() if h >= lower)} signatures require h >= {lower}.")

"""Exact periodic upper density for the fundamental even-index Pell parameters.

The variable k=(j-1)/2 runs over a complete residue system. No height is cut off.
Run with Python 3 next to search_four_blocks.py. All congruences are integral.
"""

from fractions import Fraction
from functools import cache
from math import gcd
from pathlib import Path
from runpy import run_path
import sys


FIELD = run_path(str(Path(__file__).with_name('search_four_blocks.py')))
BASE = 720720
PHASES = (720, 2520, 7920, 10080, 9360, 12240, 21840, 18480)
SMALL = {2, 3, 5, 7, 11, 13, 17}
EXTRA = (8, 9, 25, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)


@cache
def pell_cycle(p):
    start = 1, 35 % p
    a, b = start
    result = []
    while True:
        result.append(a)
        a, b = b, (34*b-a) % p
        if (a, b) == start:
            return result


@cache
def phase_units(period):
    assert set(FIELD['prime_divisors'](period)) <= SMALL
    return sum(1 << i for i in range(1, period//2+1) if gcd(i, period) == 1)


@cache
def local_row(p, period, arbitrary_half_index=False):
    cycle = pell_cycle(p)
    values = set(cycle)
    full = phase_units(period)
    squares = {x*x % p for x in range(p)}
    marked = [(4*x+5) % p in squares for x in range(p)]
    masks = {}
    for size in (p-1, p+1):
        if arbitrary_half_index and not set(FIELD['prime_divisors'](size)) <= SMALL:
            continue
        group = gcd(size, period)
        if group <= 2:
            continue
        generator = FIELD['group_generator'](size, p, squares)
        base = FIELD['modular_chebyshev'](generator, size//group, p)
        traces = []
        a, b = 1, base
        for _ in range(group):
            traces.append(a)
            a, b = b, (2*base*b-a) % p
        for e in range(1, (group+1)//2):
            t = traces[e]
            if t not in values or t in (1, p-1):
                continue
            order = group//gcd(group, e)
            pattern = sum(1 << i for i in range(order) if marked[traces[e*i % group]])
            repeat = ((1 << period)-1)//((1 << order)-1)
            mask = full & (pattern*repeat)
            if mask != full:
                masks[t] = mask
    if masks:
        return len(cycle), [masks.get(v,full) for v in cycle]
    return None


def apply_phase(candidates, fields, period, arbitrary_half_index=False):
    full = phase_units(period)
    tables = [row for p in fields if (row := local_row(p, period, arbitrary_half_index))]
    out = []
    for i in range(0, len(candidates), 5000):
        live = [(k, full) for k in candidates[i:i+5000]]
        for size, row in tables:
            live = [(k,new) for k,old in live if (new := old & row[k % size])]
        out.extend(k for k,_ in live)
    return out


def generated_residues(modulus, seed, generators):
    live = [seed % modulus]
    seen = set(live)
    while live:
        current = live.pop()
        for generator in generators:
            new = generator*current % modulus
            if new not in seen:
                seen.add(new)
                live.append(new)
    return seen


def allows_multiple_half_index(t, p, ell):
    disc = (t*t-1) % p
    if not disc:
        return True
    order = p-1 if pow(disc,(p-1)//2,p) == 1 else p+1
    return order % ell != 0 or FIELD['modular_chebyshev'](t, order//ell, p) == 1


def verify_smooth():
    # Pairwise root tests. The order of the fundamental eigenvalue divides G.
    for q,p in ((3,7), (7,13), (11,23), (17,103), (19,37), (23,47), (169,1013)):
        cycle = pell_cycle(p)
        assert cycle[((q-1)//2) % len(cycle)] == 0
        assert pow(5,(p-1)//2,p) == p-1
        order = p - (1 if p % 4 == 1 else -1)
        other = set(FIELD['prime_divisors'](order)) - SMALL
        assert other == ({23} if q == 169 else set())
    modulus = 3603600
    fields = [p for p in FIELD['small_primes'](3,5000) if (modulus//2) % len(pell_cycle(p)) == 0]
    low = generated_residues(modulus, 1, (5,)) | generated_residues(modulus, 13, (5,))
    high = generated_residues(modulus, 169, (5,13))
    assert (len(low),len(high)) == (124,480)
    for p in fields:
        if (p-1) % 23 and (p+1) % 23:
            continue
        cycle = pell_cycle(p)
        allowed = {t for t in cycle if allows_multiple_half_index(t,p,23)}
        high = {j for j in high if cycle[((j-1)//2) % len(cycle)] in allowed}
    assert len(high) == 38
    candidates = [(j-1)//2 for j in low | high]
    counts = []
    for period in (*PHASES,600):
        candidates = apply_phase(candidates, fields, period, arbitrary_half_index=True)
        counts.append(len(candidates))
    assert counts == [46,18,15,10,8,8,4,3,2]
    assert {2*k+1 for k in candidates} == {1,5}
    # Modulus divisible by 13 and 25: only the actual indices 1,5 give these residues.
    assert modulus % (13*25) == 0
    print('23-smooth Pell indices. Orbit counts 124 and 480. 23rd-power filter leaves 38.')
    print('Successive counts', counts, 'final residues 1 and 5 modulo', modulus)


def verify_smooth47():
    # If the index in the first column divides j, h must share a factor
    # with G. The last column lists the factors beyond the known exclusions.
    excluded = SMALL | {19, 23}
    witnesses = ((13**2, 1013, set()), (29**2, 45413, {11353}),
                 (31, 865087, {1931}), (37, 223, set()), (41, 2297, {41}),
                 (43, 11437, {953}), (47**3, 1868813, {42473}))
    for index, p, required in witnesses:
        assert FIELD['small_primes'](p, p) == [p]
        assert FIELD['pell_eight'](index, p)[1] == 0
        assert pow(5, (p-1)//2, p) == p-1
        group = p - (1 if p % 4 == 1 else -1)
        assert set(FIELD['prime_divisors'](group)) - excluded == required

    modulus = 3603600
    seeds = [13**a * 29**b * 47**c
             for a in range(2) for b in range(2) for c in range(3)]
    orbits = {s: generated_residues(modulus, s, (5,)) for s in seeds}
    live = sorted((j-1)//2 for j in set().union(*orbits.values()))
    assert len(live) == 744
    primes = FIELD['small_primes'](3, 5000) + [5281, 7699, 13859]
    fields = [p for p in primes if FIELD['pell_eight'](modulus, p) == (1, 0)]
    assert all(FIELD['small_primes'](p, p) == [p] for p in fields)
    counts = []
    for period in PHASES:
        live = apply_phase(live, fields, period, arbitrary_half_index=True)
        counts.append(len(live))
    assert counts == [170, 50, 23, 14, 12, 12, 8, 4]
    assert {2*k+1 for k in live} == {1, 5, 976625, 2778425}
    final_primes = [419, 991, 313, 131, 911, 937, 71, 571, 659, 1429]
    assert set(final_primes) <= set(fields)
    live = apply_phase(live, final_primes, 360360, arbitrary_half_index=True)
    survivors = {2*k+1 for k in live}
    assert survivors == {1, 5}
    assert [s for s in seeds if orbits[s] & survivors] == [1]
    assert modulus % 25 == 0
    print("47-smooth parameters with h coprime to 41, 953, 1931, 11353 and 42473.")
    print("Pell residue counts:", 744, *counts, len(survivors), "final residues:", sorted(survivors))


def main():
    sizes = {p: len(pell_cycle(p)) for p in FIELD['small_primes'](3,5000)}
    fields = [p for p,m in sizes.items() if BASE % m == 0]
    live = range(BASE)
    for period in PHASES:
        live = apply_phase(live, fields, period)
        print('exponent modulus', period, 'allowed k classes', len(live), flush=True)
    print('upper density among all j', Fraction(len(live), 2*BASE), flush=True)
    assert 0 in live and 2 in live and BASE-1 in live
    weights = {k: 1 for k in live}
    denominator = 2*BASE
    product = 1
    for extra in EXTRA:
        assert gcd(extra, product) == 1
        product *= extra
        group = [p for p,m in sizes.items() if (BASE*extra) % m == 0]
        if len(group) == len(fields):
            continue
        lifted = [a+BASE*b for b in range(extra) for a in weights]
        for period in PHASES:
            lifted = apply_phase(lifted, group, period)
        counts = dict.fromkeys(weights, 0)
        for k in lifted:
            counts[k % BASE] += 1
        weights = {a: w*counts[a] for a,w in weights.items() if counts[a]}
        denominator *= extra
        density = Fraction(sum(weights.values()), denominator)
        assert weights.get(0) and weights.get(2) and weights.get(BASE-1)
        print('extra modulus', extra, 'base classes', len(weights), 'density', float(density), flush=True)
    bound = Fraction(sum(weights.values()), denominator)
    assert bound == Fraction(23879158770762153070965815327, 251324446930571546967772262425500)
    print('exact global upper bound', bound, flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--smooth']:
        verify_smooth()
    elif sys.argv[1:] == ['--smooth47']:
        verify_smooth47()
    elif sys.argv[1:]:
        raise SystemExit('Supply --smooth or --smooth47 for the indicated exclusion, or no argument for the density bound.')
    else:
        main()

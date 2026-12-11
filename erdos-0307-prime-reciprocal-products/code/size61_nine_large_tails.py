"""Search both placements of the two largest primes in nine against 52."""

from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate, combinations
from math import isqrt, prod

from check_witness import is_prime, witness_identities
from size61_five_against_56 import reciprocal_sum
from size61_height import opposite_tails
from size61_large_fourth import bounded_partners
from size61_nine import bounds


def mass_windows(d, derivative, scale, epsilon):
    """Outward bounds on the sum of at most eight floored prime weights."""
    disc = derivative**2 - 4*d*d
    largest_square = scale**2 * (disc + 4*epsilon*d*d) // 1
    if largest_square < 0:
        return []
    outer = isqrt(largest_square) + 1
    center = scale*derivative
    if disc <= 0:
        return [((center-outer)//(2*d)-8, (center+outer)//(2*d))]
    inner = isqrt(scale**2 * disc)
    return [((center-outer)//(2*d)-8, (center-inner)//(2*d)),
            ((center+inner)//(2*d)-8, (center+outer)//(2*d))]


def mass_table(weights, count, lower, upper):
    """Pack a baseline subset's weight and membership mask, always including 2."""
    bits = len(weights)
    sums = [0, *accumulate(weights)]
    negative = [-v for v in weights]
    entries = []

    def visit(i, left, value, mask):
        if left == 0:
            if lower <= value <= upper:
                entries.append((value << bits) | mask)
            return
        if left == 1:
            start = bisect_left(negative, value-upper, i)
            end = bisect_left(negative, value-lower+1, start)
            for j in range(start, end):
                entries.append(((value+weights[j]) << bits) | mask | (1 << j))
            return
        smallest_tail = sums[-1] - sums[-left]
        while i+left <= bits and value+sums[i+left]-sums[i] >= lower:
            if value+weights[i]+smallest_tail <= upper:
                visit(i+1, left-1, value+weights[i], mask | (1 << i))
            i += 1

    visit(1, count-1, weights[0], 1)
    entries.sort()
    return entries


def permits_integer_tail(v, total, scale):
    """Necessary integer test for a reciprocal interval of radius 8/scale."""
    c = (v-scale)**2 - (total-2*scale)*v
    error = 8*v
    if c <= error:
        return True
    numerator = scale*v
    rem = numerator % c
    return min(rem, c-rem)*(c-error) <= error*numerator


def search(limit=10**6):
    scale = 2**60
    primes = [p for p in range(2, 2400) if is_prime(p)]
    bounds(primes)
    assert Fraction(10, 9)*(Fraction(1, limit)+Fraction(1, 10**40)) + Fraction(1, limit*10**40) < Fraction(9, 8*limit)
    minimum = 2 - Fraction(1, limit) - Fraction(1, 10**40)
    top = 1 // (minimum-reciprocal_sum(primes[:58]))
    assert top < primes[-1]
    pool = [p for p in primes if p <= top]
    baseline = pool[:59]
    weights = [scale//p for p in baseline]
    mask_limit = (1 << 59) - 1
    bases, requests = [], defaultdict(list)
    for d, dd in bounded_partners(pool, 59, minimum):
        missing = sum(1 << i for i, p in enumerate(baseline) if d % p)
        extra = [p for p in pool[59:] if d % p == 0]
        windows = mass_windows(d, dd, scale, Fraction(9, 8*limit))
        assert len(windows) < 2 or windows[0][1] < windows[1][0]
        index = len(bases)
        bases.append((d, dd, missing, scale*dd//d))
        for h in range(len(extra)+1):
            for tail in combinations(extra, h):
                t = prod(tail)
                dt = sum(t//p for p in tail)
                weight = sum(scale//p for p in tail)
                for lo, hi in windows:
                    requests[h].append((lo-weight, hi-weight, index, t, dt, weight))
    counts = {7: Counter(), 8: Counter()}
    for length in range(1, 9):
        cases = [(k, requests[k-length]) for k in (7, 8) if k-length in requests]
        if not cases:
            continue
        lower = min(min(row[0] for row in rows) for _, rows in cases)
        upper = max(max(row[1] for row in rows) for _, rows in cases)
        entries = mass_table(weights, length, lower, upper)
        for k, rows in cases:
            stats = counts[k]
            for lo, hi, index, t, dt, weight in rows:
                d, dd, missing, total_weight = bases[index]
                start = bisect_left(entries, lo << 59)
                end = bisect_left(entries, (hi+1) << 59, start)
                for j in range(start, end):
                    entry = entries[j]
                    mask = entry & mask_limit
                    if mask & missing:
                        continue
                    stats["mass and support"] += 1
                    small_weight = (entry >> 59) + weight
                    v = small_weight if k == 8 else total_weight-small_weight
                    if not permits_integer_tail(v, total_weight, scale):
                        continue
                    stats["reciprocal interval"] += 1
                    a, da = t, dt
                    while mask:
                        bit = mask & -mask
                        p = baseline[bit.bit_length()-1]
                        a, da = a*p, da*p+a
                        mask ^= bit
                    b = d//a
                    db = (dd-da*b)//a
                    if k == 7:
                        xy, rem = divmod(db, a)
                        if rem:
                            continue
                        stats["integral product"] += 1
                        total, rem = divmod(b-da*xy, a)
                        if rem or total <= 0:
                            continue
                        stats["positive integral sum"] += 1
                        delta = total*total-4*xy
                        if delta < 0 or isqrt(delta)**2 != delta:
                            continue
                        x, y = (total+isqrt(delta))//2, (total-isqrt(delta))//2
                    else:
                        roots = opposite_tails(a, da, b, db)
                        if roots is None:
                            continue
                        x, y = roots
                    stats["integer completions"] += 1
                    if x <= y or y <= limit or not (is_prime(x) and is_prime(y)):
                        continue
                    pset = [p for p in pool if a % p == 0] + ([x, y] if k == 7 else [x])
                    qset = [p for p in pool if b % p == 0] + ([] if k == 7 else [y])
                    comparisons = witness_identities(pset, qset)
                    assert all(s == r for s, r in comparisons) and reciprocal_sum(pset)*reciprocal_sum(qset) == 1
                    raise ArithmeticError(f"Witness P={pset}, Q={qset}, identities={comparisons}")
        del entries
    return len(bases), counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    bases, counts = search()
    assert bases == 50_108
    assert counts[7] == {"mass and support": 43_341_195, "reciprocal interval": 285_767}
    assert counts[8] == {"mass and support": 461_108_972, "reciprocal interval": 3_041_218}
    print(f"{bases:,} bases; both largest on P: {counts[7]}; one on each side: {counts[8]}")

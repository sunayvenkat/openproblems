"""Check witnesses whose second-largest prime opposite the largest is 157."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import accumulate, combinations
from math import comb, gcd, isqrt, prod
from operator import mul
from typing import NamedTuple

from penultimate_partner_prime import tail_residue
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from test_size61_progressions import prime_table


class Case(NamedTuple):
    f: int
    df: int
    a: int
    da: int
    first: int
    count: int
    cap: int
    size: int
    eligible: tuple


def cases(primes):
    small = tuple(p for p in primes if p <= 157)
    rough = tuple(p for p in primes if p > 157)
    j = prod(small)
    dj = sum(j // p for p in small)
    limit = isqrt(j * (2*dj+j) // (2*prod(primes[:59])))
    assert limit == 185021
    omissions = [(1, ())]
    for p in small[:-1]:  # The prime 157 belongs to F.
        omissions += [(m*p, factors+(p,)) for m, factors in omissions if m*p <= limit]
    for missing, factors in omissions:
        f = j // missing
        df = sum(f // p for p in small if missing % p)
        eligible = tuple(p for p in rough if df % p)
        products = [1, *accumulate(eligible[:32], mul)]
        assert products[-1] > df + f
        sums = [0, *accumulate(Fraction(1, p) for p in eligible[:32])]
        divisors = [(1, ())]
        for p in factors:
            if df % p:
                divisors += [(a*p, support+(p,)) for a, support in divisors]
        for a, support in divisors:
            da = sum(a // p for p in support)
            first = 158 + (tail_residue(a, da, f, df)-158) % (a*a)
            cap = (df + (f-1)//first) // a
            known = len(small) - len(factors) + len(support)
            most = bisect_right(products, cap) - 1
            if known + most < 59:
                continue
            upper = Fraction(f, df) - Fraction(da, a)
            lower = 1 / (Fraction(df, f) + Fraction(1, first)) - Fraction(da, a) - Fraction(1, first)
            for k in range(max(0, 59-known), most+1):
                if sums[k] <= lower or upper <= 0:
                    continue
                # The arithmetic mean of the k reciprocals bounds their geometric mean.
                if k and (k*upper.denominator)**k >= cap * upper.numerator**k:
                    continue
                yield Case(f, df, a, da, first, k, cap, known+k+2, eligible)


def pool_requirements(c, lower_q):
    scale = 1 << 72
    products = [1, *accumulate(c.eligible, mul)]
    masses = [0, *accumulate((scale+p-1)//p for p in c.eligible)]
    lower_q = max(lower_q, c.first)
    lower_mass = 1 / (Fraction(c.df, c.f) + Fraction(1, lower_q)) - Fraction(c.da, c.a) - Fraction(1, lower_q)
    minimum = int(lower_mass * scale)
    if masses[c.count] < minimum:
        return
    cap = (c.df + (c.f-1)//lower_q) // c.a
    for bound in (211, 223, 233, 241, 251, 263, 271, 277, 283, 293, 307, 317,
                  331, 337, 349, 359, 367, 379, 389, 401, 419, 433, 449, 467,
                  491, 541, 599, 677, 757, 881, 997):
        n = bisect_right(c.eligible, bound)
        assert n+c.count <= len(c.eligible)
        for hits in range(min(c.count, n)+1):
            end = n + c.count - hits
            if (products[hits] * (products[end]//products[n]) <= cap and
                    masses[hits] + masses[end] - masses[n] >= minimum):
                break
        else:
            return
        if hits:
            yield n, hits
        elif bound == 997:
            raise ArithmeticError("The pool did not force a rough prime.")


def choose_pool(c, requirements, upper_q):
    best = None
    for n, hits in requirements:
        for take in range(1, hits+1):
            groups = 1 if take == 1 else (hits-1)//(take-1)
            width = (n+groups-1)//groups
            if width < take:
                continue
            cost = 0
            for i in range(groups):
                group = c.eligible[i:n:groups]
                if len(group) >= take:
                    period = (c.a*prod(group[:take]))**2
                    cost += comb(len(group), take) * (1 + upper_q//period)
            if best is None or cost < best[0]:
                best = (cost, n, hits, groups, take)
    return best[1:] if best else None


def compatible_primes(a, first, rows, hits, groups, take, lower, upper):
    """Return all integers in the class that meet at least hits of the prime-square rows."""
    found = set()
    for group in range(groups):
        for selection in combinations(rows[group::groups], take):
            r, period = first % (a*a), a*a
            for p, residue in selection:
                modulus = p*p
                r += period * ((residue - r) * pow(period, -1, modulus) % modulus)
                period *= modulus
            start = lower + (r-lower) % period
            for q in range(start, upper+1, period):
                if sum(q % (p*p) == row for p, row in rows) >= hits:
                    found.add(q)
    return found


def finite_range(all_cases, lower, upper):
    counts = Counter()
    for c in all_cases:
        if c.first > upper:
            continue
        plan = choose_pool(c, list(pool_requirements(c, lower)), upper)
        if plan is None:
            continue
        n, hits, groups, take = plan
        rows = [(p, tail_residue(p, 1, c.f, c.df)) for p in c.eligible[:n]]
        found = compatible_primes(c.a, c.first, rows, hits, groups, take,
                                  max(c.first, lower), upper)
        if found:
            raise ArithmeticError(f"Inspect {c[:8]} at q={sorted(found)}")
        counts["cases"] += 1
        counts["subsets"] += sum(comb(len(rows[i::groups]), take) for i in range(groups))
    return counts


def lower_fractions(target, cap, width):
    """Yield every reduced nonnegative b/w just below target, with w <= cap."""
    if target <= 0:
        return
    n, d = target.numerator, target.denominator
    if d <= cap:
        w = cap - (cap - pow(n, -1, d)) % d
        b = (n*w-1)//d
        right_b, right_w = n, d
    else:
        a0, b0, a1, b1 = 0, 1, 1, 0
        while True:
            term, rem = divmod(n, d)
            b2 = b0+term*b1
            if b2 > cap:
                break
            a0, b0, a1, b1 = a1, b1, a0+term*a1, b2
            n, d = d, rem
        t = (cap-b0)//b1
        b, w, right_b, right_w = a0+t*a1, b0+t*b1, a1, b1
        if b*right_w > right_b*w:
            b, w, right_b, right_w = right_b, right_w, b, w

    lower = target - width
    while b >= 0 and b*lower.denominator > lower.numerator*w:
        yield b, w
        step = (cap+right_w)//w
        b, w, right_b, right_w = step*b-right_b, step*w-right_w, b, w


def unlimited_range(all_cases, lower):
    stats = Counter()
    for c in all_cases:
        requirements = list(pool_requirements(c, lower))
        if not requirements:
            continue
        # This cutoff balances the residue count and the number of Farey fractions.
        cutoff = (1+(c.f+c.df-1)//c.df)*c.a*c.cap
        width = Fraction(c.f*c.f+c.df*c.df, c.df*c.df*cutoff)
        n, hits, groups, take = choose_pool(c, requirements, cutoff)
        full_n, full_hits = requirements[-1]
        probe = prod(c.eligible[:full_n])
        least_extra = prod(c.eligible[:max(0, full_hits-take)])
        for i in range(groups):
            for selected in combinations(c.eligible[i:n:groups], take):
                p = prod(selected)
                a = c.a*p
                da = c.da*p + c.a*sum(p//r for r in selected)
                v = c.cap//p
                target = Fraction(c.f, c.df) - Fraction(da, a)
                stats["blocks"] += 1
                if v < 1 or target <= 0:
                    continue
                residue = tail_residue(a, da, c.f, c.df)
                first = max(c.first, lower)
                first += (residue-first) % (a*a)
                for q in range(first, cutoff, a*a):
                    stats["tail integers"] += 1
                    m, remainder = divmod(c.f+c.df*q, a)
                    assert remainder == 0
                    if gcd(m, probe//p) >= least_extra:
                        # Each further required prime must give a prime-square hit.
                        if sum(q % (r*r) == tail_residue(r, 1, c.f, c.df)
                               for r in c.eligible[:full_n]) >= full_hits:
                            raise ArithmeticError(f"Inspect finite q={q} for {c[:8]}, {selected}")
                for b, w in lower_fractions(target, v, width):
                    stats["fractions"] += 1
                    d = a*w
                    dd = da*w+a*b
                    h = d*c.f-dd*c.df
                    assert h > 0
                    q, rem_q = divmod(dd*c.f+d*d, h)
                    x, rem_x = divmod(d*c.df+c.f*c.f, h)
                    if rem_q == rem_x == 0 and x > q >= max(cutoff, lower, c.first):
                        raise ArithmeticError(f"Inspect unbounded tails {d}, {c.f}, {x}, {q}")
        stats["cases"] += 1
    return stats


def size61_above(all_cases, cutoff, primes):
    small = tuple(p for p in primes if p <= 157)
    minimum = 2 - Fraction(2, cutoff)
    largest = int(1 / (minimum-reciprocal_sum(primes[:58])))
    assert largest == 793 and reciprocal_sum(primes[:60]) - Fraction(1, 157) < minimum
    rough = [p for p in primes if 157 < p <= largest]
    viable = []
    for c in all_cases:
        if c.size != 61 or c.a*c.f != prod(small):
            continue
        rho = Fraction(c.f, c.df) - Fraction(c.da, c.a)
        gap = (1 + Fraction(c.f, c.df)**2) / cutoff
        viable.append((rho-gap, rho, c))
    # All 59-prime bases in this range contain every prime through 157.
    scale = 1 << 80
    intervals = sorted((int(lo*scale)-1, int(hi*scale)+1) for lo, hi, _ in viable)
    starts = [lo for lo, hi in intervals]
    ends = list(accumulate((hi for lo, hi in intervals), max))
    checked = 0
    for v, dv in bounded_partners(rough, 59-len(small), minimum-reciprocal_sum(small)):
        mass = scale*dv//v
        ix = bisect_right(starts, mass)
        if ix and mass <= ends[ix-1]:
            for lo, hi, c in viable:
                if lo < Fraction(dv, v) < hi:
                    d, dd = c.a*v, c.da*v+c.a*dv
                    h = d*c.f-dd*c.df
                    if h > 0 and (dd*c.f+d*d) % h == (c.f*c.f+d*c.df) % h == 0:
                        raise ArithmeticError(f"Inspect exact tails for {d},{c.f}")
        checked += 1
    assert checked == 49961
    return len(viable), checked


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    primes = prime_table(1600)
    candidates = list(cases(primes))
    print("Sizes and cases", dict(sorted(Counter(c.size for c in candidates).items())), flush=True)
    for lo, hi in ((158, 10**7), (10**7+1, 10**24)):
        print(lo, hi, dict(finite_range(candidates, lo, hi)), flush=True)
    print("Size 61 above the cutoff", size61_above(candidates, 10**24, primes), flush=True)
    print("Unbounded tails", dict(unlimited_range(candidates, 10**24+1)), flush=True)

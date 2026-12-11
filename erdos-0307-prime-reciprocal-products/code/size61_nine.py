"""Check short prime ranges and small-prime allocations in nine against 52."""

from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate
from math import comb, gcd, isqrt, prod

from check_witness import is_prime, witness_identities
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from size61_progressions import check_partners


def bounds(primes):
    h58 = reciprocal_sum(primes[:58])
    correction = Fraction(1, 10**12)
    assert 9 * 10**96 < prod(primes[1:53])
    assert h58 + Fraction(2, 1600) + correction < 2
    ranks = [j // (2 - reciprocal_sum(primes[:60-j]) - correction) for j in range(2, 9)]
    assert ranks == [1587, 606, 461, 400, 366, 344, 326]
    assert 9 * prod(primes[1:53]) > 10 * 2 * prod(ranks[:6]) * 10**80
    assert 9 * prod(primes[1:52]) > 10 * 2 * prod(ranks) * 10**76
    assert reciprocal_sum(primes[:61]) < Fraction(10, 9) + Fraction(9, 10)
    limit = reciprocal_sum(primes[:60]) + correction
    low, high = Fraction(926, 1000), Fraction(108, 100)
    assert limit < min(low + 1/low, high + 1/high)
    assert reciprocal_sum((2, 3, 5, 23, *ranks[:3])) > high
    assert reciprocal_sum((2, 5, 7, 53, 59, 61, 67, 71)) + correction < low
    forced = [p for p in primes[:60] if reciprocal_sum(primes[:61]) - Fraction(1, p) + correction <= 2]
    assert forced == [p for p in primes if p <= 103]
    return low - correction, high, prod(forced), h58


def bounded_cores(cores, primes, limits):
    """Test every value of the ninth prime for each eight-prime core."""
    low, high, forced, h58 = limits
    counts = Counter()
    for d, u in cores:
        counts["cores"] += 1
        if not low < Fraction(u, d) < high:
            counts["core mass"] += 1
            continue
        if gcd(u, forced) != 1:
            counts["forced divisor"] += 1
            continue
        first = [p for p in primes[:85] if (d*u) % p][:52]
        assert len(first) == 52
        lower = Fraction(d, u) * (1 - Fraction(d, prod(first)))
        if reciprocal_sum(first) < lower:
            counts["partner mass"] += 1
            continue
        gap = max(lower - reciprocal_sum(first[:-2]), lower + Fraction(u, d) - h58)
        assert gap > 0 and 2 // gap <= 1600
        prunes, divisions = check_partners(d, u, lower, 2 // gap, size=52)
        counts["partner equation"] += 1
        counts["product exclusions"] += prunes
        counts["terminal divisions"] += divisions
    return counts


def two_large_without_three_five(primes, low):
    """The two largest primes on the nine-prime side both exceed 1,600."""
    delta = Fraction(1, 1600) + Fraction(1, 10**12)
    counts = Counter()
    small = [p for p in primes if 7 <= p <= 1600]
    for a0, u0 in bounded_partners(small, 6, low - Fraction(1, 1600) - Fraction(1, 2)):
        a, u = 2*a0, a0 + 2*u0
        counts["cores"] += 1
        pool = [q for q in primes if q <= 1587 and a % q]
        lower = 1 / (Fraction(u, a) + delta)
        if reciprocal_sum(pool[:52]) < lower:
            counts["partner mass"] += 1
            continue
        counts["searched cores"] += 1
        for b, db in bounded_partners(pool, 52, lower):
            counts["partner sets"] += 1
            xy, rem = divmod(db, a)
            if rem:
                continue
            counts["integral products"] += 1
            total, rem = divmod(b - u*xy, a)
            if rem or total <= 0:
                continue
            disc = total**2 - 4*xy
            if disc < 0 or isqrt(disc)**2 != disc:
                continue
            x, y = (total + isqrt(disc)) // 2, (total - isqrt(disc)) // 2
            if x > y > 1600 and x*y == xy and is_prime(x) and is_prime(y):
                p = [v for v in primes if a % v == 0] + [y, x]
                q = [v for v in pool if b % v == 0]
                comparisons = witness_identities(p, q)
                assert all(left == right for left, right in comparisons)
                assert reciprocal_sum(p) * reciprocal_sum(q) == 1
                raise ArithmeticError(f"Witness P={p}, Q={q}, identities={comparisons}")
    return counts


def two_large_without_three_seven(primes, low):
    """Index the seven smaller primes by the necessary congruence on their first three."""
    correction = Fraction(1, 1600) + Fraction(1, 10**12)
    target = 2-correction
    last = 1 // (target-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p <= last]
    minimum = low-Fraction(1, 1600)
    assert reciprocal_sum((2, 11, 13, 17, 19, 23, 29)) < minimum
    assert reciprocal_sum((2, 5, 17, 19, 23, 29, 31)) < minimum
    tables, counts = [], Counter()
    for p in (11, 13):
        c, u = 10*p, 7*p+10
        table = defaultdict(list)
        for v, dv in bounded_partners([q for q in pool if q > p], 4, minimum-Fraction(u, c)):
            a, da = c*v, u*v+c*dv
            if 100*da <= 108*a:
                table[dv*pow(v, -1, c*c) % (c*c)].append((a, da))
                counts["cores"] += 1
        tables.append((c, u, c*pow(u, -1, c*c) % (c*c), table))
    for d, dd in bounded_partners(pool, 59, target):
        counts["bases"] += 1
        for c, u, wanted, table in tables:
            f, rem = divmod(d, c)
            if rem:
                continue
            df = (dd-u*f)//c
            residue = (df*pow(f, -1, c*c)-wanted) % (c*c)
            for a, da in table.get(residue, ()):
                b, rem = divmod(d, a)
                if rem:
                    continue
                counts["compatible splits"] += 1
                db = (dd-da*b)//a
                if db % a == 0:
                    raise ArithmeticError(f"Check integral tail product for a={a}, b={b}")
    return counts


def bounded_partner(d, u, pool, values, target, caps, max_product, counts):
    """Recover the remaining partner product when its congruence specifies it uniquely."""
    sums = [0, *accumulate(values)]
    skip_budget = sums[53] - target
    start = max(bisect_right(pool, 103), sum(w > skip_budget for w in values[:52]))
    f = prod(pool[:start])
    df = sum(f//p for p in pool[:start])

    def visit(i, left, f, k, t, used):
        if k <= 0 or used+sums[i+left]-sums[i] < target:
            return
        if left == 0:
            if k == d*d:
                raise ArithmeticError(f"Check completion for d={d}, e={f}")
            return
        if left == 1:
            counts["last prime"] += 1
            r, rem = divmod(t+d*d, k)
            if not rem and pool[i] <= r <= caps[1] and is_prime(r) and gcd(r, d*u*f) == 1:
                raise ArithmeticError(f"Check completion for d={d}, e={f*r}")
            return
        cap = min(caps[left], max_product//f)
        if t > cap:
            counts["unique residue"] += 1
            v = d*d*pow(k, -1, t) % t
            if v > cap:
                return
            counts["in-range residue"] += 1
            factors = [p for p in pool[i:bisect_right(pool, 1587)] if v % p == 0]
            rest = v//prod(factors)
            if rest > 1:
                if not max(1587, pool[i]-1) < rest <= caps[1] or gcd(rest, d*u*f) != 1 or not is_prime(rest):
                    return
                factors.append(rest)
            if len(factors) == left and k*v-t*sum(v//p for p in factors) == d*d:
                raise ArithmeticError(f"Check completion for d={d}, e={f*v}")
            return
        while pool[i] <= 1587 and used+sums[i+left]-sums[i] >= target:
            p = pool[i]
            visit(i+1, left-1, f*p, k*p-t, t*p, used+values[i])
            i += 1

    visit(start, 52-start, f, d*f-u*df, u*f, sums[start])


def small_eighth(primes, limits, cutoff=223, omitted=()):
    low, high, forced, _ = limits
    scale, last = 2**54, 10**7
    assert prod(primes[1:53]) > 2*scale*2*cutoff**7
    weights = {p: (scale+p-1)//p for p in primes}
    caps = [1, last]
    for j in range(2, 53):
        gap = 2 - reciprocal_sum(primes[:60-j]) - Fraction(1, 10**12)
        caps.append(caps[-1]*(j//gap))
    maximum = 15*prod(primes[:59])*last
    small = [p for p in primes if 3 <= p <= cutoff and p not in omitted]
    counts = Counter(cores=comb(len(small), 7))
    for a, da in bounded_partners(small, 7, low-Fraction(1, 2)):
        d, u = 2*a, a+2*da
        if high.denominator*u >= high.numerator*d:
            continue
        counts["mass interval"] += 1
        if gcd(u, forced) != 1:
            counts["forced divisor"] += 1
            continue
        forbidden = d*u
        target = scale*d//u-1
        first = [p for p in primes[:85] if forbidden % p][:52]
        assert len(first) == 52
        if sum(weights[p] for p in first) < target:
            counts["partner mass"] += 1
            continue
        counts["partner equation"] += 1
        pool = [p for p in primes if forbidden % p]
        assert pool[-53] > 1600
        bounded_partner(d, u, pool, [weights[p] for p in pool], target, caps, maximum//d, counts)
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    primes = [p for p in range(2, 2400) if is_prime(p)]
    limits = bounds(primes)
    large = two_large_without_three_five(primes, limits[0])
    assert large == {"cores": 82, "partner mass": 76, "searched cores": 6, "partner sets": 9753}
    print("Omit 3 and 5, eighth prime above 1600:", large, flush=True)
    small = [p for p in primes if 7 <= p <= 1600]
    short = bounded_partners(small, 7, limits[0] - Fraction(1, 2))
    bounded = bounded_cores(((2*a, a + 2*u) for a, u in short), primes, limits)
    assert bounded == {"cores": 22_305, "forced divisor": 15_454, "partner mass": 4812,
                       "partner equation": 2039, "product exclusions": 384_098, "terminal divisions": 1_588_294}
    print("Omit 3 and 5, eighth prime at most 1600:", bounded, flush=True)
    large = two_large_without_three_seven(primes, limits[0])
    assert large == {"cores": 47_473, "bases": 292_065, "compatible splits": 239_140}
    print("Omit 3 and 7, eighth prime above 1600:", large, flush=True)
    short = small_eighth(primes, limits)
    assert short == {"cores": 62_891_499, "mass interval": 5_353_944, "forced divisor": 3_188_683,
                     "partner mass": 112_267, "partner equation": 2_052_994, "unique residue": 8_632_843,
                     "in-range residue": 47_523, "last prime": 11_793}
    assert 150*prod(primes[:59])*10**6 < 9*(227*prod(primes[:7]))**2 * 11*10**103
    print("Eight smaller primes through 223:", short, flush=True)
    bounded = small_eighth(primes, limits, 1600, (3, 7))
    assert bounded == {"cores": 10_510_678_570_392, "mass interval": 4_866_808, "forced divisor": 2_912_533,
                       "partner mass": 1_704_182, "partner equation": 250_093, "unique residue": 347_244,
                       "in-range residue": 599, "last prime": 7989}
    print("Omit 3 and 7, eighth prime at most 1600:", bounded, flush=True)

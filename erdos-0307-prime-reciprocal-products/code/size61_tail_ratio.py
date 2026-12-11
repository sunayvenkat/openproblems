"""Bound q/a for opposite tails and q for same-side tails at size 61."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import cache
from itertools import accumulate
from math import isqrt, prod
from operator import mul

from check_witness import is_prime
from size61_five_against_56 import reciprocal_sum
from size61_height import opposite_tails
from size61_mass_lattice import CUTOFF
from size61_prefix_interval import check_candidate, interval_fractions, opposite_mass_windows
from size61_tail_placements import tail_bases


RATIO = 36*10**16
CAP = CUTOFF//RATIO
PRIMES = tuple(p for p in range(2,801) if is_prime(p))


def ordinary_lower(prefix, length):
    """Lower bound the product by prime ranks and AM-GM on the remaining reciprocals."""
    left = length-len(prefix)
    eligible = [p for p in PRIMES if p>prefix[-1]]
    slack = Fraction(21,20)-reciprocal_sum(prefix)
    if slack>0 and len(eligible)>=left:
        return int(prod(prefix)*max(prod(eligible[:left]),(left/slack)**left))


@cache
def prefixes():
    # At 17 the sixteen ordinary primes include 2. At 18 they are all odd.
    for r in PRIMES[1:]:
        lower = ordinary_lower((2,r),16)
        assert lower is None or lower>CAP
    assert prod(PRIMES[:18])//2>CAP
    rows = []
    for r,thirds in ((3,(7,11,13,17,19,23,29,31,37)),(5,(7,11))):
        for u in thirds:
            for t in (p for p in PRIMES if p>u):
                fixed = (2,r,u,t)
                lower = ordinary_lower(fixed,14)
                if lower is None:
                    continue
                assert lower>10**20
                if lower<=CAP:
                    rows.append((fixed,prod(fixed),reciprocal_sum(fixed),lower))
    assert len(rows)==47
    return rows


def check_base(case):
    d,derivative,primes = case
    assert derivative>2*d and d<3*prod(PRIMES[:59])
    fractions = divisors = cores = 0
    for fixed,f,weight,lower in prefixes():
        if d%f:
            continue
        for low,high in opposite_mass_windows(d,derivative,CAP,RATIO*lower):
            for value in interval_fractions(low-weight,high-weight,CAP//f):
                fractions += 1
                a = f*value.denominator
                if d%a:
                    continue
                divisors += 1
                core = [p for p in primes if a%p==0]
                if len(core)!=14 or tuple(core[:4])!=fixed or reciprocal_sum(core)!=weight+value:
                    continue
                cores += 1
                da = sum(a//p for p in core)
                b = d//a
                pair = opposite_tails(a,da,b,(derivative-da*b)//a)
                if pair:
                    x,q = pair
                    if x>q>=RATIO*a and is_prime(q) and check_candidate([*primes,q],core):
                        raise ArithmeticError("Exact witness printed above")
    return fractions,divisors,cores


def bounded_ordinary(primes, count, cap):
    """Generate products and cofactor sums below both the product and mass caps."""
    products = [1, *accumulate(primes, mul)]

    def visit(start, left, a, da):
        slack = 21*a - 20*da
        if slack <= 0 or a*products[start+left]//products[start] > cap:
            return
        if left == 0:
            yield a, da
            return
        if a*(20*left*a)**left > cap*slack**left:
            return
        for i in range(start, len(primes)-left+1):
            if a*products[i+left]//products[i] > cap:
                break
            p = primes[i]
            yield from visit(i+1, left-1, a*p, da*p+a)

    if count % 2:
        yield from visit(1, count-1, 2, 1)
    else:
        yield from visit(1, count, 1, 0)


def same_side_ceiling():
    threshold, scale = 10**34, 1 << 80
    primes = tuple(p for p in PRIMES if p <= 794)
    cap = isqrt(63*prod(primes[:59])//20)//threshold
    assert 3*scale < threshold and prod(primes[:19]) > cap
    masses = {scale*derivative//d for d, derivative, _ in tail_bases(PRIMES, 10**9)}
    assert len(masses) == 49_961
    totals = []
    for count in range(15, 19):
        seen = 0
        for a, da in bounded_ordinary(primes, count, cap):
            seen += 1
            assert a > 10**21
            weight = scale*(a*a+da*da)//(a*da)
            assert weight not in masses and weight-1 not in masses, (count, a, da, weight)
        totals.append(seen)
    assert totals == [27_075_565, 12_642, 0, 0]
    dmax = 3*prod(primes[:59])
    assert 21*dmax < 20*10**21 * 3*10**92
    assert 21*dmax*dmax < 20*10**42 * 10**185
    assert 21*dmax < 20*10**48 * 3*10**65
    small_q_union = 2*dmax * 10**6 * 10**64
    assert small_q_union < 10**185 and 10*small_q_union < 9*(3*10**92)**2
    print(f"Both largest primes on one side: {sum(totals):,} cores, zero compatible bases "
          f"for q >= 10^34.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=1)
    parser.add_argument("--same-side", action="store_true", help="verify q < 10^34 for same-side tails")
    args = parser.parse_args()
    if not __debug__ or args.workers<1:
        parser.error("use assertions and at least one worker")
    if args.same_side:
        same_side_ceiling()
        raise SystemExit(0)
    dmax = 3*prod(PRIMES[:59])
    assert 21*(dmax*RATIO)**2 < 20*10**262
    assert 21*dmax*RATIO < 20*10**131
    assert 21*dmax**2 < 20*10**262*prod(PRIMES[:13])**2
    assert 21*dmax < 20*10**117*prod(PRIMES[:13])**2
    fractions = divisors = cores = 0
    with ProcessPoolExecutor(max_workers=args.workers) as workers:
        for count,counts in enumerate(workers.map(check_base,tail_bases(PRIMES,10**9),chunksize=32),1):
            seen,divisible,eligible = counts
            fractions += seen
            divisors += divisible
            cores += eligible
    assert count==49_961
    print(f"{count} bases, {len(prefixes())} prefixes, {fractions} fractions, {divisors} divisors, "
          f"{cores} ordinary cores, zero witnesses")

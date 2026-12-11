"""Recover the 59-prime base and opposite tails from a twelve- or fourteen-prime core."""

import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from itertools import accumulate
from math import comb, gcd, prod

from check_witness import forced_partner, is_prime, witness_identities
from odd_support_bounds import product_and_derivative
from size61_core_bound import possible_prefixes
from size61_five_against_56 import reciprocal_sum
from size61_fifteen_sixteen import fifteen_ordinary_caps
from size61_height import opposite_tails
from size61_large_fourth import bounded_partners


def reconstruct(residue, modulus, max_numerator, max_denominator):
    """Recover n/o from its residue when 2*max_numerator*max_denominator < modulus."""
    nearest = Fraction(residue,modulus).limit_denominator(max_denominator)
    o = nearest.denominator
    n = residue*o-modulus*nearest.numerator
    if 0 < n <= max_numerator:
        return n,o


def mass_cores(prefix, pool, slots=8):
    scale = 2**48
    sums = [0,*accumulate(scale//p for p in pool)]
    def visit(start,left,a,da,weight):
        if len(pool)-start < left:
            return
        upper = weight+sums[start+left]-sums[start]+len(prefix)+slots
        lower = weight+sums[-1]-sums[len(pool)-left]
        if 1000*upper <= 951*scale or 1000*lower >= 1050*scale:
            return
        if not left:
            if 951*a < 1000*da < 1050*a:
                yield a,da
            return
        for i in range(start,len(pool)-left+1):
            p = pool[i]
            yield from visit(i+1,left-1,a*p,da*p+a,weight+sums[i+1]-sums[i])
    yield from visit(0,slots,*product_and_derivative(prefix),sum(scale//p for p in prefix))


def verify(limit, thirds, fifteen_second=None):
    primes = [p for p in range(2,1600) if is_prime(p)]
    if thirds is None:
        thirds = possible_prefixes(primes,15,False)[fifteen_second]
    baseline = primes[:59]
    d0,dd0 = product_and_derivative(baseline)
    minimum = 2-Fraction(1,10**6)-Fraction(1,10**20)
    top = 1//(minimum-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p <= top]
    extras = prod(pool[59:])
    scale = 2**96
    cutoff = 10**12 if fifteen_second else 4*10**19
    bases = dict(bounded_partners(pool,59,minimum))
    if fifteen_second:
        bases = {d:a for d,a in bases.items() if a>2*d}
    common = d0
    max_i = max_o = 1
    for d in bases:
        shared = gcd(d,d0)
        common = gcd(common,d)
        max_i,max_o = max(max_i,d//shared),max(max_o,d0//shared)
    assert len(bases) == (49_961 if fifteen_second else 50_108) and common == prod(baseline[:39])
    assert (max_i,max_o) == (2_739_665_401_859,1_364_866_617_593)
    max_n = cutoff*max_i
    fourth_caps = {7:67,11:61,13:53,17:43}
    max_shared = 2*3*17*prod(baseline[30:39])
    if fifteen_second:
        opposite,_ = fifteen_ordinary_caps(primes,10**6+1,top+1)
        max_shared = opposite[fifteen_second]
        assert max_shared<2**95
    assert 2*max_n*max_o*max_shared < common
    inverse = pow(dd0,-1,common)
    masses = sorted((scale*dd//d,d) for d,dd in bases.items())
    weights = [w for w,_ in masses]
    width = (3*scale+cutoff-1)//cutoff
    if fifteen_second:
        assert min(right-left for left,right in zip(weights,weights[1:]))>width
    for n,o in ((1_000_003*293,233),(cutoff*max_i,max_o),(1_000_003,1)):
        j = common//(2*3*17)
        assert gcd(n,o) == 1
        residue = n*pow(o,-1,j)%j
        assert reconstruct(residue,j,max_n,max_o) == (n,o)

    def check(a,da,counts):
        if gcd(da,common) != 1:
            return
        counts["mass and coprimality"] += 1
        j = common//gcd(common,a)
        r = -pow(a,3,j)*inverse*pow(da,-1,j)%j
        recovered = reconstruct(r,j,max_n,max_o)
        candidates = []
        if recovered:
            num,omitted = recovered
            inserted = gcd(num,extras)
            q = num//inserted
            if d0%omitted == 0 and 10**6 < q <= cutoff:
                d = d0//omitted*inserted
                if d in bases:
                    candidates.append(d)
                    counts["reconstructed bases"] += 1

        weight = scale*(a*a+da*da)//(a*da)
        lo,hi = bisect_left(weights,weight-width),bisect_right(weights,weight)
        if fifteen_second:
            assert hi-lo<=1
        counts["large-q mass matches"] += hi-lo
        candidates.extend(d for _,d in masses[lo:hi])
        for d in candidates:
            b,rem = divmod(d,a)
            if rem:
                continue
            pair = opposite_tails(a,da,b,(bases[d]-da*b)//a)
            if not pair:
                continue
            x,q = pair
            if x > q > 10**6 and is_prime(x) and is_prime(q):
                pset = (*(p for p in pool if a%p==0),x)
                qset = forced_partner(pset)
                checks = witness_identities(pset,qset)
                if all(left == right for left,right in checks):
                    assert reciprocal_sum(pset)*reciprocal_sum(qset) == 1
                    raise ArithmeticError(f"Witness P={pset}, Q={qset}, identities={checks}, product=1/1")

    for r in thirds:
        counts = Counter()
        if fifteen_second:
            ordinary = [p for p in pool if r<p<=limit]
            counts["cores"] = comb(len(ordinary),11)
            for a,da in mass_cores((2,fifteen_second,r),ordinary,11):
                if a<=max_shared:
                    check(a,da,counts)
            print(f"15+46, first primes 2,{fifteen_second},{r}, ordinary primes through {limit}, "
                  f"{dict(counts)}, witnesses=0",flush=True)
            continue
        for t in (p for p in pool if r<p<=min(fourth_caps[r],limit)):
            ordinary = [p for p in pool if t<p<=limit]
            if len(ordinary)<8:
                continue
            counts["cores"] += comb(len(ordinary),8)
            for a,da in mass_cores((2,3,r,t),ordinary):
                check(a,da,counts)
        print(f"Third prime {r}, core primes through {limit}: {dict(counts)}, witnesses=0",flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through",type=int,default=167)
    parser.add_argument("--third",type=int)
    parser.add_argument("--fifteen",type=int,choices=(3,5),metavar="SECOND",
                        help="check the specified second and third primes on a fifteen-prime side")
    args = parser.parse_args()
    if args.fifteen:
        if args.third is not None and (args.third<7 or not is_prime(args.third)):
            parser.error("--third must be a prime of at least 7")
    elif args.third is not None and args.third not in (7,11,13,17):
        parser.error("use a third prime of 7, 11, 13 or 17 for the thirteen-prime side")
    thirds = [args.third] if args.third else None
    verify(args.through,thirds if args.fifteen else thirds or (7,11,13,17),args.fifteen)

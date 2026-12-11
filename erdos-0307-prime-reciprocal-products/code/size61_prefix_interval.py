"""Recover the member containing the largest prime from known factors of its core."""

import argparse
from fractions import Fraction
from math import isqrt, prod

from check_witness import is_prime, witness_identities
from size61_core_bound import possible_prefixes
from size61_fifteen_sixteen import fifteen_ordinary_caps
from size61_five_against_56 import reciprocal_sum
from size61_height import opposite_tails
from size61_large_fourth import bounded_partners
from size61_nine_opposite import farey_successor


def interval_fractions(low, high, cap):
    value = low.limit_denominator(cap)
    if value < low:
        value = farey_successor(value,cap)
    while value <= high:
        yield value
        value = farey_successor(value,cap)


def prefix_candidates(factors, fixed, cap, same=False):
    """Yield every possible core containing fixed whose remaining product is at most cap."""
    f = prod(fixed)
    known = (*fixed,factors[-1]) if same else fixed
    known_product = prod(known)
    rest = [p for p in factors if p not in known]
    u = prod(factors)
    derivative = sum(u//p for p in factors)
    modulus = f*f
    # The opposite sum is p modulo p^2 at each p in fixed.
    target = f*pow(sum(f//p for p in fixed),-1,modulus) % modulus
    shift = (target-sum(pow(p,-1,modulus) for p in rest)) % modulus
    offset = shift-reciprocal_sum(known)
    disc = derivative**2-4*u**2
    outer = disc+4*u*(known_product*cap)**2
    if outer < 0:
        return
    inner = isqrt(max(0,disc))
    root = isqrt(outer)
    upper = root+int(root*root != outer)
    for left,right in ((-upper,-inner),(inner,upper)):
        low = (Fraction(derivative+left,2*u)+offset)/modulus
        high = (Fraction(derivative+right,2*u)+offset)/modulus
        for value in interval_fractions(low,high,cap):
            d = known_product*value.denominator
            if u%d==0:
                core = [p for p in factors if d%p==0]
                if reciprocal_sum(core)+offset == modulus*value:
                    yield core


def check_candidate(factors, core):
    d = prod(core)
    partner = [p for p in factors if p not in core]
    e = prod(partner)
    x,rem = divmod(sum(e//p for p in partner),d)
    if rem or x<=max(factors) or d+x*sum(d//p for p in core)!=e or not is_prime(x):
        return False
    pset = [*core,x]
    assert all(a==b for a,b in witness_identities(pset,partner))
    assert reciprocal_sum(pset)*reciprocal_sum(partner)==1
    print(f"P={pset}, Q={partner}, identities={witness_identities(pset,partner)}, product=1/1",flush=True)
    return True


def direct_supports(low, high):
    for q in range(low,high+1):
        if not is_prime(q):
            continue
        pool = [p for p in range(2,min(q,1588)) if is_prime(p)]
        for base,_ in bounded_partners(pool,59,2-Fraction(1,q)-Fraction(1,10**20)):
            yield [p for p in pool if base%p==0]+[q]


def screened_supports(path):
    baseline = {p for p in range(2,278) if is_prime(p)}
    with open(path,encoding="ascii") as rows:
        for line in rows:
            omitted,inserted,qs = [list(map(int,field.split())) for field in line.split("|")]
            base = sorted(baseline.difference(omitted).union(inserted))
            assert len(base)==59 and max(base)<min(qs)
            for q in qs:
                yield [*base,q]


def opposite_mass_windows(base, derivative, cap, cutoff):
    """Enclose ordinary masses s < 21/20 when q=(a^2+base*s)/K >= cutoff."""
    disc = derivative**2-4*base**2
    max_defect = (cap**2+21*base//20)//cutoff
    outer = disc+4*base*max_defect
    if max_defect<1 or outer<0:
        return
    # 2*base*s-derivative is integral because the ordinary product divides base.
    inner = isqrt(disc)+1 if disc>=0 else 0
    upper = isqrt(outer)
    if upper>=inner:
        for left,right in ((-upper,-inner),(inner,upper)):
            yield Fraction(derivative+left,2*base),Fraction(derivative+right,2*base)


def high_opposite(r):
    """Check every 15+46 opposite-tail core above the cutoff for its second prime r."""
    cutoff = 10**54 if r==3 else 10**51
    primes = [p for p in range(2,1600) if is_prime(p)]
    minimum = 2-Fraction(1,10**6)-Fraction(1,10**20)
    top = 1//(minimum-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p<=top]
    opposite,same = fifteen_ordinary_caps(primes,10**6+1,top+1)
    cap = opposite[r]
    d0 = prod(primes[:59])
    print(f"r={r}, ordinary product at most {cap} with opposite tails and {same[r]} with both tails on P",flush=True)
    # These exact ratios certify x/q (opposite tails) and x^2 (same-side tails).
    print(f"x/q > {20*d0//(21*cap**2)} with opposite tails, "
          f"x > {isqrt(20*d0//(21*same[r]**2))} with both tails on P",flush=True)
    separation = 70 if r==3 else 23_000_000
    assert 1000*separation*cutoff*cap**2 < 951*d0
    prefixes = [((2,r,u),2*r*u,reciprocal_sum((2,r,u))) for u in possible_prefixes(primes,15,False)[r]]
    count = below = cores = witnesses = 0
    for base,derivative in bounded_partners(pool,59,minimum):
        count += 1
        if derivative<2*base:
            assert 2*base < cutoff*(2*base-derivative)
            below += 1
            continue
        for low,high in opposite_mass_windows(base,derivative,cap,cutoff):
            for prefix,fixed,weight in prefixes:
                if base%fixed:
                    continue
                for value in interval_fractions(low-weight,high-weight,cap//fixed):
                    a = fixed*value.denominator
                    if value<=0 or base%a:
                        continue
                    core = [p for p in pool if a%p==0]
                    if len(core)!=14 or tuple(core[:3])!=prefix or reciprocal_sum(core)!=weight+value:
                        continue
                    cores += 1
                    da = sum(a//p for p in core)
                    b = base//a
                    db = (derivative-da*b)//a
                    tails = opposite_tails(a,da,b,db)
                    if tails and tails[0]>tails[1]>=cutoff and is_prime(tails[1]):
                        factors = [p for p in pool if base%p==0]+[tails[1]]
                        witnesses += check_candidate(factors,core)
    assert count==50108 and below==147
    print(f"q >= {cutoff}, {count} bases, {below} below mass 2, {cores} ordinary cores, {witnesses} witnesses")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--screen",help="residual support file from --screen-prefix")
    mode.add_argument("--direct",nargs=2,type=int,metavar=("LOW","HIGH"))
    mode.add_argument("--high-opposite",action="store_true",help="certify the upper opposite-tail cutoff at 15+46")
    parser.add_argument("--core-bits",type=int,default=97)
    parser.add_argument("--r",type=int,choices=(3,5),help="also fix this prime (opposite-tail default: 3)")
    parser.add_argument("--same",action="store_true",help="include the second-largest prime with 2 in the core")
    args = parser.parse_args()
    if args.high_opposite:
        if not __debug__ or args.same:
            parser.error("use assertions and opposite tails for the upper cutoff")
        high_opposite(args.r or 3)
        raise SystemExit(0)
    if not __debug__ or not (80<=args.core_bits<=89 if args.same else 80<=args.core_bits<=103):
        parser.error("use assertions and the exponent supplied to the native screen")
    if args.direct and not 311<=args.direct[0]<=args.direct[1]<=10**6:
        parser.error("use 311 <= LOW <= HIGH <= 1000000")
    supports = direct_supports(*args.direct) if args.direct else screened_supports(args.screen)
    fixed = (2,) if args.same and args.r is None else (2,args.r or 3)
    count = candidates = witnesses = 0
    for factors in supports:
        count += 1
        assert all(p in factors for p in fixed)
        cores = {tuple(c) for c in prefix_candidates(factors,fixed,2**args.core_bits//prod(fixed),args.same)}
        candidates += len(cores)
        for core in cores:
            witnesses += check_candidate(factors,core)
    print(f"Supports {count}, reconstructed cores {candidates}, witnesses {witnesses}")

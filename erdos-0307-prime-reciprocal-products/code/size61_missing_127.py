"""Test every 61-prime support omitting 127, with no prescribed side sizes."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from math import prod

from flint import fmpz

from check_witness import is_prime, witness_identities
from second_largest_prime import square_tails
from single_tail import single_tail
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from size61_tail_placements import omission_swap_counts, two_tail_mass_bound


def supports():
    primes = [p for p in range(2,522) if is_prime(p)]
    maximum = reciprocal_sum(primes[:60])-Fraction(1,127)
    assert maximum+two_tail_mass_bound(521)<2
    qs = [p for p in primes if 311<=p<521]
    swaps = omission_swap_counts(primes,127,qs,4)
    for q in qs:
        pool = [p for p in primes if p<q and p!=127]
        total = 0
        for d,derivative in bounded_partners(pool,59,2-two_tail_mass_bound(q)):
            factors = tuple(p for p in pool if d%p==0)+(q,)
            total += 1
            yield factors,d*q,derivative*q+d
        assert total==swaps[q]


def check_support(case):
    factors,u,a = case
    q = factors[-1]
    low = max(q,190_000_000//q,10**122//u)+1
    return check_tail_interval(factors, u, a, low, min((u-1)//2,918*10**61))


def check_tail_interval(factors, u, a, low, high):
    """Test every prime tail in a certified interval for an even squarefree base."""
    x8 = (5-u)*a%8
    if (sum(p%4==1 for p in factors)+(x8%4==1))%4!=2:
        return "modulo 8",0
    if a<2*u:
        high = min(high,(u-1)//(2*u-a))
    if high<low:
        return "mass and height",0

    for slope in (a+2*u,a-2*u):
        if fmpz(u).jacobi(abs(slope))==-1:
            return "nonsquare divisor",0
    for sign in (1,-1):
        slope = a+sign*2*u
        pieces = fmpz(abs(slope)).factor_smooth(35)
        assert prod(p**e for p,e in pieces)==abs(slope)
        if any(fmpz(u).jacobi(p)==-1 for p,_ in pieces):
            return "nonsquare divisor",0
        if slope>0 and all(p.is_prime() for p,_ in pieces):
            primes = [int(p) for p,e in pieces for _ in range(e)]
            matches,inspected = square_tails(u,a,sign,primes,low,high)
            if not matches:
                return "complete square roots",inspected

    if a<2*u:
        remaining = range(low+(x8-low)%8,high+1,8)
        if not any(fmpz(u+(a+2*u)*x).is_square() and fmpz(u+(a-2*u)*x).is_square()
                   for x in remaining):
            return "bounded square tests",len(remaining)

    splits,work = single_tail(factors,low)
    for d,x in splits:
        if x<=high and is_prime(x):
            left = [p for p in factors if d%p==0]+[x]
            right = [p for p in factors if d%p!=0]
            checks = witness_identities(left,right)
            assert all(v==w for v,w in checks) and reciprocal_sum(left)*reciprocal_sum(right)==1
            raise ArithmeticError(f"Witness P={left}, Q={right}, identities={checks}, product=1/1")
    return "cubic reconstruction",work["lattices"]


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,default=1)
    args = parser.parse_args()
    if not __debug__ or args.workers<1:
        parser.error("use assertions and at least one worker")
    assert 1 in square_tails(30,31,1,[7,13],1,14)[0]
    assert single_tail((2,3,7,41),1)[0]=={(41,1)}
    counts,work = Counter(),Counter()
    with ProcessPoolExecutor(max_workers=args.workers) as workers:
        for number,(reason,steps) in enumerate(workers.map(check_support,supports(),chunksize=4),1):
            counts[reason] += 1
            work[reason] += steps
            if number%1000==0:
                print(f"{number} of 3690 supports checked",flush=True)
    assert sum(counts.values())==3690
    print("Supports",dict(counts),"root candidates and lattice transformations",dict(work),"witnesses 0")

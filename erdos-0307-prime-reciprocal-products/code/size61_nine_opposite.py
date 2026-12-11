"""Reconstruct a short-side or bounded core from 60 primes using exact fractions."""

import argparse
from fractions import Fraction
from math import isqrt, prod
from multiprocessing import Pool
from os.path import getsize

from check_witness import is_prime, witness_identities
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from size61_nine import bounds


def nearest_large_root(product, derivative, denominator_bound):
    discriminant = derivative**2 - 4*product**2
    center = Fraction(2*derivative + isqrt(4*discriminant), 4*product)
    return center.limit_denominator(denominator_bound)


def core_bound(primes):
    bounds(primes)
    # The first three core primes have product at most 2*3*61.
    assert Fraction(1, 2) + Fraction(1, 3) + Fraction(6, 67) + Fraction(1, 10**40) < Fraction(926, 1000)
    cap = 2*3*61*prod((1587, 606, 461, 400, 366))
    assert 16*cap**6 < prod(primes[:60])
    assert 10*2**126*cap**2 < 9*prod(primes[:60])
    return cap


def check_support(q, base, derivative, pool, cap, all_splits=False):
    product, slope = base*q, derivative*q + base
    if slope <= 2*product:
        return False
    nearest = nearest_large_root(product, slope, cap)
    return check_fraction(q,base,pool,product,slope,cap,nearest,all_splits)


def check_fraction(q,base,pool,product,slope,cap,nearest,all_splits):
    u, v = nearest.numerator, nearest.denominator
    residual = product*(u*u + v*v) - slope*u*v
    # In the nine-prime case the core is even. At other sizes either orientation can work.
    candidates = (u, v) if all_splits else (v if v % 2 == 0 else u,)
    d = next((n for n in candidates if 1<n<=cap and n**4 == residual and product%n == 0), None)
    if d is None:
        return False
    core = [p for p in pool if d % p == 0] + ([q] if d%q == 0 else [])
    if not all_splits and (len(core) != 8 or d%2 or d%q == 0):
        return False
    partner = [p for p in pool if base % p == 0 and d % p] + ([q] if d%q else [])
    e = product // d
    x, rem = divmod(e-d, sum(d//p for p in core))
    if rem or x <= q or not is_prime(x):
        return False
    pset = core + [x]
    checks = witness_identities(pset, partner)
    if not all(a == b for a, b in checks):
        return False
    assert reciprocal_sum(pset)*reciprocal_sum(partner) == 1
    print(f"P={pset}, Q={partner}, identities={checks}, product=1/1", flush=True)
    return True


def farey_successor(value,cap):
    a,b = value.numerator,value.denominator
    d = cap if b==1 else cap-(cap+pow(a,-1,b))%b
    return Fraction((a*d+1)//b,d)


def check_large_core(q,base,derivative,pool,cap):
    product,slope = base*q,derivative*q+base
    if slope<=2*product:
        return False
    disc = slope*slope-4*product*product
    twice_root = isqrt(4*disc)
    root = twice_root//2
    left = Fraction(2*slope+twice_root,4*product)
    nearest = left.limit_denominator(cap)
    if 8*cap**4<root and cap*cap<product:
        return check_fraction(q,base,pool,product,slope,cap,nearest,True)
    right = left+Fraction(1,4*product)+Fraction(2*cap*cap,root)
    if nearest<left:
        nearest = farey_successor(nearest,cap)
    while nearest<=right:
        if check_fraction(q,base,pool,product,slope,cap,nearest,True):
            return True
        nearest = farey_successor(nearest,cap)
    return False


def large_core_bound(primes,bits):
    cap = 2**bits
    minimum = prod(primes[:60])
    assert cap**4<minimum and 9*minimum>10*cap*cap*10**40
    ranks = (1587,606,461,400,366,344,326)
    assert 10*10**6*prod(ranks)<cap
    return cap


def search(low, high, core_bits=0):
    primes = [p for p in range(2, 1601) if is_prime(p)]
    cap = large_core_bound(primes,core_bits) if core_bits else core_bound(primes)
    check = check_large_core if core_bits else check_support
    for q in range(low, high + 1):
        if not is_prime(q):
            continue
        pool = [p for p in primes if p < q and p <= 1587]
        total = 0
        for base, derivative in bounded_partners(pool, 59, 2 - Fraction(1, q)):
            if derivative*q + base <= 2*base*q:
                continue
            total += 1
            if check(q, base, derivative, pool, cap):
                return
        print(f"q={q} bases={total} witnesses=0", flush=True)


def verify_rows(path,start,end,baseline,cap,all_splits,core_bits):
    count = 0
    with open(path,"rb") as rows:
        if start:
            rows.seek(start-1)
            if rows.read(1)!=b"\n":
                rows.readline()
        while rows.tell()<end:
            row = rows.readline()
            omitted, inserted, qs = [list(map(int,field.split())) for field in row.split(b"|")]
            pool = sorted(baseline.difference(omitted).union(inserted))
            assert len(pool)==59 and max(pool)<min(qs)
            base = prod(pool)
            derivative = sum(base//p for p in pool)
            for q in qs:
                count += 1
                if (check_large_core(q,base,derivative,pool,cap) if core_bits else
                        check_support(q,base,derivative,pool,cap,all_splits)):
                    return count,True
    return count,False


def verify_screen(path, all_splits=False, core_bits=0,workers=1):
    primes = [p for p in range(2, 1601) if is_prime(p)]
    if core_bits:
        cap = large_core_bound(primes,core_bits)
    else:
        cap = 10**18 if all_splits else core_bound(primes)
        assert 16*cap**6 < prod(primes[:60]) and 10*2**126*cap**2 < 9*prod(primes[:60])
    baseline = set(primes[:59])
    length = getsize(path)
    spans = [(path,length*i//workers,length*(i+1)//workers,baseline,cap,all_splits,core_bits)
             for i in range(workers)]
    if workers==1:
        results = [verify_rows(*spans[0])]
    else:
        with Pool(workers) as pool:
            results = pool.starmap(verify_rows,spans)
    if not any(found for _,found in results):
        print(f"Residual supports checked={sum(count for count,_ in results)}, witnesses=0")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low", type=int, default=311)
    parser.add_argument("--high", type=int, default=331)
    parser.add_argument("--screen", help="check the residual support file from the native interval search")
    parser.add_argument("--workers",type=int,default=1,help="process independent portions of the residual file")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all-splits", action="store_true", help="test both core orientations at every side size")
    mode.add_argument("--large-core", nargs="?", type=int, choices=(88,91,92,93,94), const=88, default=0,
                      help="test every side size through this power of two (default exponent 88)")
    args = parser.parse_args()
    if not 311 <= args.low <= args.high <= 10**6 or not __debug__:
        parser.error("use 311 <= low <= high <= 1000000 with assertions enabled")
    if args.workers<1 or (args.workers!=1 and not args.screen):
        parser.error("use a positive worker count with a residual file")
    if args.screen:
        verify_screen(args.screen, args.all_splits, args.large_core,args.workers)
    elif args.all_splits:
        parser.error("--all-splits requires a residual support file")
    else:
        search(args.low, args.high, args.large_core)

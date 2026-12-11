"""Check ten odd primes against 51 primes in a size-61 witness."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate
from math import gcd, isqrt, prod

from check_witness import is_prime, witness_identities
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from size61_seven import check_partners


def bounds(primes):
    correction = Fraction(1, 10**10)
    assert prod(primes[:51]) > 10*(10**10)**9
    low, high = Fraction(926, 1000), Fraction(108, 100)
    assert reciprocal_sum(primes[:60]) + correction < min(low+1/low, high+1/high)
    for p in (3, 5, 7):
        assert reciprocal_sum([q for q in primes if q != 2 and q != p][:9]) + correction < low
    assert 2 // (2-reciprocal_sum(primes[:58])-correction) == 1587
    eligible = [p for p in primes if p not in (3, 5, 7)]
    assert 9*prod(eligible[:51]) > 10*105*1587**5*10**80
    assert 9*prod(eligible[:50]) > 10*105*1587**6*10**75
    return low, correction


def two_large(primes, low, x_reciprocal, fixed, available, free_count):
    counts, table = Counter(), defaultdict(list)
    threshold = 2 - Fraction(1,1587) - x_reciprocal
    top = 1//(threshold-reciprocal_sum(primes[:58]))
    assert 0 < top <= 1587 < primes[-1]
    pool = [p for p in primes if p<=top]
    c = prod(fixed)
    dc = sum(c//p for p in fixed)
    minimum = low - Fraction(1,1587) - x_reciprocal - Fraction(dc,c)
    for v,dv in bounded_partners([p for p in available if p<=top],free_count,minimum):
        a, da = c*v, dc*v+c*dv
        table[dv*pow(v,-1,c*c) % (c*c)].append((a,da))
        counts["cores"] += 1
    if not table:
        return counts
    wanted = c*pow(dc,-1,c*c) % (c*c)
    for base, derivative in bounded_partners(pool,59,threshold):
        counts["59-prime bases"] += 1
        f, rem = divmod(base,c)
        if rem:
            continue
        df = (derivative-dc*f)//c
        key = (df*pow(f,-1,c*c)-wanted) % (c*c)
        for a,da in table.get(key, ()):
            b, rem = divmod(base,a)
            if rem:
                continue
            counts["modular splits"] += 1
            db = (derivative-da*b)//a
            xy, rem = divmod(db,a)
            if rem:
                continue
            counts["integral product"] += 1
            total, rem = divmod(b-da*xy,a)
            if rem or total<=0:
                continue
            counts["positive integral sum"] += 1
            disc = total*total-4*xy
            if disc<0 or isqrt(disc)**2 != disc:
                continue
            x,y = (total+isqrt(disc))//2,(total-isqrt(disc))//2
            if x>y>1587 and is_prime(x) and is_prime(y):
                pset = [p for p in pool if a%p==0]+[y,x]
                qset = [p for p in pool if b%p==0]
                checks = witness_identities(pset,qset)
                if all(i==j for i,j in checks):
                    assert reciprocal_sum(pset)*reciprocal_sum(qset)==1
                    raise ArithmeticError(f"Witness P={pset}, Q={qset}, identities={checks}, product=1/1")
    return counts


def bounded_core_partners(primes, low, correction, fixed, available, free_count, size):
    counts = Counter()
    scale, split = 2**55, 100_000
    c = prod(fixed)
    dc = sum(c//p for p in fixed)
    assert scale*(c*1587**free_count)**2 < prod(primes[:size])
    weights = {p:(scale+p-1)//p for p in primes}
    tail_weight = (scale+split-1)//split
    required = prod(p for p in primes[:60] if reciprocal_sum(primes[:61])-Fraction(1,p)+correction <= 2)
    assert required == prod(p for p in primes if p<=103)
    large_forced = prod(p for p in primes[:59] if
                        reciprocal_sum(primes[:60])-Fraction(1,p)+correction+Fraction(1,split) <= 2)
    caps = [1,split]
    for j in range(2,size+1):
        gap = 2-reciprocal_sum(primes[:60-j])-correction
        assert gap>0
        caps.append(caps[-1]*(j//gap))
    candidates = [p for p in available if p<=1587]
    for v,dv in bounded_partners(candidates,free_count,low-correction-Fraction(dc,c)):
        d,u = c*v,dc*v+c*dv
        counts["cores"] += 1
        if gcd(u,required)>1:
            counts["forced divisor"] += 1
            continue
        forbidden = d*u
        target = scale*d//u-1
        first = [p for p in primes[:85] if forbidden%p][:size]
        assert len(first)==size
        if sum(weights[p] for p in first)<target:
            counts["partner mass"] += 1
            continue
        counts["cores searched"] += 1
        pool = [p for p in primes if forbidden%p]
        assert pool[-size-2]>1600
        values = [weights[p] for p in pool]
        products, derivatives = [1],[0]
        for p in pool[:size]:
            derivatives.append(derivatives[-1]*p+products[-1])
            products.append(products[-1]*p)
        data = pool,values,[-w for w in values],[0,*accumulate(values)],products,derivatives
        prunes, divisions = check_partners(d,u,target,data,caps,split,tail_weight,large_forced,size=size)
        counts["product exclusions"] += prunes
        counts["terminal divisions"] += divisions
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    primes = [p for p in range(2,2400) if is_prime(p)]
    low, correction = bounds(primes)
    available = [p for p in primes if p>7]
    large = two_large(primes,low,Fraction(1,10**40),(3,5,7),available,5)
    assert large == {"cores":3053, "59-prime bases":296169, "modular splits":27997}
    print("Ninth prime above 1587",dict(large),flush=True)
    small = bounded_core_partners(primes,low,correction,(3,5,7),available,6,51)
    assert small == {"cores":453591, "forced divisor":147929, "partner mass":233937,
                     "cores searched":71725, "product exclusions":105180, "terminal divisions":561795}
    print("Ninth prime through 1587",dict(small),flush=True)

"""Bound the product left on each short side when the second-largest prime is at most a million."""

from fractions import Fraction
from itertools import accumulate, combinations
from math import isqrt, prod

from check_witness import is_prime


def mass_product_bound(lower_primes,upper_primes,required_mass):
    """Concentrate a required sum of reciprocals in the smallest primes first."""
    weights = [Fraction(1,p) for p in upper_primes]
    deficit = max(0,required_mass-sum(weights))
    assert all(0<p<=q for p,q in zip(lower_primes,upper_primes))
    for i,p in enumerate(lower_primes):
        extra = min(deficit,Fraction(1,p)-weights[i])
        weights[i] += extra
        deficit -= extra
    return 0 if deficit else 1/prod(weights)


def possible_prefixes(primes,size,same):
    first = 2 if size%2 else 3
    low,high = Fraction(952,1000),Fraction(105,100)
    length = size-1-int(same)
    choices = {}
    for second in (p for p in primes if p>first):
        if Fraction(1,first)+Fraction(size-1,second)<low:
            break
        for i,third in enumerate(primes):
            if third<=second:
                continue
            prefix = (first,second,third)
            start = sum(Fraction(1,p) for p in prefix)
            if start+Fraction(size-3,third)<low:
                break
            upper = start+sum(Fraction(1,p) for p in primes[i+1:i+1+length-3])+Fraction(1,10**20)
            partner = [p for p in primes if p not in prefix]
            other = sum(Fraction(1,p) for p in partner[:60-size+int(same)])
            if same:
                upper += Fraction(1,10**6)
            else:
                other += Fraction(1,10**6)
            if start<high and upper>low and other*high>1 and other*upper>1:
                choices.setdefault(second,[]).append(third)
    return choices


def verify():
    primes = [p for p in range(2,1700) if is_prime(p)]
    sums = [0,*accumulate(Fraction(1,p) for p in primes)]
    # Transfer mass to the earlier coordinate also gives an upper bound for discrete primes.
    for size in (3,4):
        small = primes[:10]
        for target in (Fraction(2,5),Fraction(3,4),Fraction(9,10)):
            bound = mass_product_bound(small[:size],small[-size:],target)
            assert all(prod(s)<=bound for s in combinations(small,size)
                       if sum(Fraction(1,p) for p in s)>=target)
    for k in range(11,15):
        assert prod(primes[:61-k])>k*10**(6*(k-1))
        assert 2//(2-sums[58]-Fraction(1,10**6))<1600
        assert 9*prod(primes[:61-k])>10*10**9*10**6*1600**(k-2)
        assert 9*prod(primes[:61-k])>10*10**40*1600**(k-2)
        assert 9*prod(primes[:60-k])>10*10**30*1600**(k-1)
    assert 9*prod(primes[:49])>10*10**50*1600**10
    assert 9*prod(primes[:48])>10*10**50*1600**11
    for absent in (3,5):
        odd = [p for p in primes if p not in (2,absent)]
        assert sum(Fraction(1,p) for p in odd[:11])+Fraction(1,10**6)<Fraction(926,1000)
    assert sum(Fraction(1,p) for p in primes[2:15])+Fraction(1,10**6)<Fraction(926,1000)
    high_mass = sums[59]+Fraction(1,10**6)+Fraction(1,10**20)
    for endpoint in (Fraction(952,1000)+Fraction(1,10**25),Fraction(105,100)):
        assert high_mass<endpoint+1/endpoint
    correction = Fraction(1,10**9)
    for lo,hi,bits in ((311,1000,88),(1001,10000,91),(10001,100000,91),(100001,10**6,94)):
        total = sums[59]+Fraction(1,lo)+correction
        a,b = total.as_integer_ratio()
        low = Fraction(a-isqrt(a*a-4*b*b)-1,2*b)-correction
        ranks = []
        for j in range(1,13):
            gap = 2-sums[59-j]-correction
            cap = min(hi,(j+1)//gap)
            if gap>Fraction(1,lo):
                cap = min(cap,j//(gap-Fraction(1,lo)))
            ranks.append(cap)
        caps = []
        for k in range(11,15):
            start = 0 if k%2 else 1
            upper = list(reversed([hi,*ranks[:k-2]]))
            bound = mass_product_bound(primes[start:start+k-1],upper,low)
            assert 0<bound<2**bits
            caps.append(bound.numerator//bound.denominator)
        print(f"{lo}..{hi}, cap 2^{bits}, short-side core bounds for 11 through 14: {caps}")

    for prefix in ((2,3,5),(2,3,7,11),(2,3,7,13),(2,3,7,17)):
        best = sum(Fraction(1,p) for p in [p for p in primes if p not in prefix][:50])
        min_mass = 1/best
        gap = min_mass+1/min_mass-sums[59]-Fraction(1,10**35)
        assert min_mass>1 and gap>0
        print(f"Eleven-prime prefix {prefix}, second-largest prime at most {1//gap}")
    for size in (13,14):
        for same in (True,False):
            print(size,"same" if same else "opposite",possible_prefixes(primes,size,same))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    verify()

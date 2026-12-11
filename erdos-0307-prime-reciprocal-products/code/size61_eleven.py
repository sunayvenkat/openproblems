"""Verify the eleven-prime cases and prepare exact large-prime windows for short sides."""

import argparse
from bisect import bisect_left, bisect_right
from collections import Counter
from fractions import Fraction
from itertools import accumulate
from math import isqrt, prod

from check_witness import is_prime, witness_identities
from size61_five_against_56 import reciprocal_sum
from size61_ten import bounded_core_partners, two_large
from size61_large_fourth import bounded_partners
from size61_nine_large_tails import mass_windows
from size61_core_bound import mass_product_bound, possible_prefixes


def core_product_bound():
    # The smallest possible five largest primes of a 59-prime base are all at least 257.
    low = Fraction(926,1000)-Fraction(1,10**9)
    assert reciprocal_sum((2,7,11,13))+Fraction(6,257)<low
    primes = [p for p in range(7,282) if is_prime(p)]
    assert primes[-5:]==[263,269,271,277,281]
    scale = 2**50
    weights = [(scale+p-1)//p for p in primes]
    sums = [0,*accumulate(weights)]
    target = int(scale*(low-Fraction(1,2)))
    best = Fraction(0)
    count = 0

    def visit(i,left,weight,product,selected):
        nonlocal best,count
        if not left:
            denominator = prod(max(257,p) for p in selected[-5:])
            count += 1
            if product*best.denominator > denominator*best.numerator:
                best = Fraction(product,denominator)
            return
        while i+left<=len(primes) and weight+sums[i+left]-sums[i]>=target:
            p = primes[i]
            visit(i+1,left-1,weight+weights[i],product*p,selected+(p,))
            i += 1

    visit(0,9,0,2,())
    assert count==2_631_874 and best==Fraction(782782,257)<3100
    return count,best


def large_opposite():
    primes = [p for p in range(2,1600) if is_prime(p)]
    scale, cutoff = 2**60, 10**6
    epsilon = Fraction(1,10**35)
    minimum = 2-Fraction(1,cutoff)-epsilon
    top = 1//(minimum-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p<=top]
    assert 0<top<primes[-1]
    bound = Fraction(952,1000)+epsilon
    assert reciprocal_sum(primes[:59])+Fraction(1,cutoff)+epsilon < bound+1/bound
    c = 2*7*11*13
    dc = sum(c//p for p in (2,7,11,13))
    assert 2*scale*(c*top**6)**2 < prod(primes[:59])
    bases = sorted((scale*dd//d,d,dd) for d,dd in bounded_partners(pool,59,minimum))
    weights = [row[0] for row in bases]
    counts = Counter(bases=len(bases))
    width = (scale+cutoff-1)//cutoff+2
    for v,dv in bounded_partners([p for p in pool if p>13],6,Fraction(952,1000)-Fraction(dc,c)):
        d, u = c*v,dc*v+c*dv
        counts["cores"] += 1
        target = scale*(u*u+d*d)//(u*d)
        start, end = bisect_left(weights,target-width),bisect_right(weights,target+1)
        counts["mass pairs"] += end-start
        for j in range(start,end):
            _, base, derivative = bases[j]
            f, rem = divmod(base,d)
            if rem:
                continue
            counts["support pairs"] += 1
            df = (derivative-u*f)//d
            k = base-u*df
            if k<=0:
                continue
            q, rem = divmod(d*d+f*u,k)
            if rem or q<=cutoff:
                continue
            counts["integral partner tail"] += 1
            x, rem = divmod(f*f+d*df,k)
            if not rem and x>q and is_prime(x) and is_prime(q):
                pset = [p for p in pool if d%p==0]+[x]
                qset = [p for p in pool if f%p==0]+[q]
                identities = witness_identities(pset,qset)
                if all(a==b for a,b in identities):
                    assert reciprocal_sum(pset)*reciprocal_sum(qset)==1
                    raise ArithmeticError(f"Witness P={pset}, Q={qset}, identities={identities}, product=1/1")
    assert counts == {"bases":50108, "cores":4671227, "mass pairs":45790270, "support pairs":8622092}
    return counts


def tail_ceiling(size):
    """Recover both possible placements when the second-largest prime exceeds a proved cutoff."""
    primes = [p for p in range(2,1600) if is_prime(p)]
    minimum = 2-Fraction(1,10**6)-Fraction(1,10**20)
    top = 1//(minimum-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p<=top]
    counts = Counter()
    ceilings = [0,0]
    placements = [(0,size-2,(),1,0)]
    if size == 15:
        placements = []
        for split in (0,1):
            for second,thirds in possible_prefixes(primes,size,not split).items():
                for third in thirds:
                    prefix = (2,second,third)
                    placements.append((split,size-2+split,prefix,prod(prefix),reciprocal_sum(prefix)))
    elif size in (13,14):
        first = 2 if size%2 else 3
        for second,thirds in possible_prefixes(primes,size,False).items():
            for third in thirds:
                prefix = (first,second,third)
                placements.append((1,size-1,prefix,prod(prefix),reciprocal_sum(prefix)))
    else:
        placements.append((1,size-1,(),1,0))
    for base, derivative in bounded_partners(pool,59,minimum):
        counts["bases"] += 1
        if derivative<2*base:
            # The full mass exceeds two and the two deleted reciprocals sum to at most 2/q.
            q_bound = 2*base//(2*base-derivative)
            ceilings = [max(old,q_bound) for old in ceilings]
            counts["below two"] += 1
            continue
        assert derivative>2*base
        factors = [p for p in pool if base%p==0]
        disc = derivative**2-4*base**2
        root = isqrt(disc)
        centers = [Fraction(2*derivative+sign*isqrt(4*disc),4*base) for sign in (-1,1)]
        eligible = factors if size%2 else [p for p in factors if p!=2]
        for split,length,prefix,f,prefix_mass in placements:
            if base%f:
                continue
            free = [p for p in eligible if p>prefix[-1]] if prefix else eligible
            remaining = length-len(prefix)
            if len(free)<remaining:
                continue
            upper = free[-remaining:]
            if size%2 and not prefix:
                upper[0] = 2
            cap = mass_product_bound(free[:remaining],upper,Fraction(951,1000)-prefix_mass)//1
            if cap<2:
                continue
            assert cap**2 < base
            q_bound = 12*cap**2*base//root
            ceilings[split] = max(ceilings[split],q_bound)
            for center in centers:
                # Removing the known reciprocal sum bounds the denominator of the remaining primes.
                residual = (center-prefix_mass).limit_denominator(cap)
                a = f*residual.denominator
                if residual<=0 or residual.denominator<=1 or base%a or a%2==size%2:
                    continue
                core = [p for p in factors if a%p==0]
                da = sum(a//p for p in core)
                if len(core)!=length or tuple(core[:len(prefix)])!=prefix or Fraction(da,a)!=residual+prefix_mass:
                    continue
                counts["recovered cores"] += 1
                b = base//a
                db = (derivative-da*b)//a
                if split==0:
                    xy, rem = divmod(db,a)
                    total, rem2 = divmod(b-da*xy,a)
                    square = total*total-4*xy
                    if rem or rem2 or total<=0 or square<0 or isqrt(square)**2!=square:
                        continue
                    x,q = (total+isqrt(square))//2,(total-isqrt(square))//2
                else:
                    k = base-da*db
                    if k<=0:
                        continue
                    x,rem = divmod(b*b+a*db,k)
                    q,rem2 = divmod(a*a+b*da,k)
                    if rem or rem2:
                        continue
                if x>q>q_bound and is_prime(x) and is_prime(q):
                    pset = core+([q,x] if split==0 else [x])
                    qset = [p for p in factors if b%p==0]+([q] if split else [])
                    checks = witness_identities(pset,qset)
                    if all(u==v for u,v in checks):
                        assert reciprocal_sum(pset)*reciprocal_sum(qset)==1
                        raise ArithmeticError(f"Witness P={pset}, Q={qset}, identities={checks}, product=1/1")
    return counts,ceilings


def write_high_bases(path):
    primes = [p for p in range(2,1600) if is_prime(p)]
    cutoff,scale = 10**6,2**60
    epsilon = Fraction(9,8*cutoff)
    assert Fraction(10,9)*(Fraction(1,cutoff)+Fraction(1,10**20))+Fraction(1,cutoff*10**20)<epsilon
    low = 2-Fraction(1,cutoff)-Fraction(1,10**20)
    top = 1//(low-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p<=top]
    count = 0
    with open(path,"w",encoding="ascii") as rows:
        for base,derivative in bounded_partners(pool,59,low):
            missing = sum(1<<i for i,p in enumerate(pool[:59]) if base%p)
            extras = [p for p in pool[59:] if base%p==0]
            windows = mass_windows(base,derivative,scale,epsilon)
            # mass_windows allows eight floors. The eleven-prime core here has ten.
            bounds = [v for lo,hi in windows for v in (lo-2,hi)]
            center = scale*derivative
            inner_square = center**2-4*(scale*base)**2
            outer_numerator = 2*cutoff*inner_square+9*(scale*base)**2
            assert len(windows)==(0 if outer_numerator<0 else 1 if inner_square<=0 else 2)
            # Certify the saved endpoints directly, including the ten possible units of floor error.
            for j,(lo,hi) in enumerate(zip(bounds[::2],bounds[1::2])):
                left = (lo+10)*2*base-center
                right = (hi+1)*2*base-center
                assert lo<=hi
                if j==0:
                    assert left<=0 and 2*cutoff*left**2>=outer_numerator
                else:
                    assert left<=0 or left**2<=inner_square
                if j==len(windows)-1:
                    assert right>0 and 2*cutoff*right**2>outer_numerator
                else:
                    assert right>0 or right**2<inner_square
            assert len(extras)<=5
            print(base,derivative,scale*derivative//base,missing,len(extras),*extras,
                  len(windows),*bounds,file=rows)
            count += 1
    assert count==50108
    return count


def verify_high_sector(fixed,size):
    """Check a whole prefix in the opposite order by exact division on every mass match."""
    primes = [p for p in range(2,1600) if is_prime(p)]
    scale,cutoff = 2**60,10**6
    minimum = 2-Fraction(1,cutoff)-Fraction(1,10**20)
    top = 1//(minimum-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p<=top]
    c = prod(fixed)
    dc = sum(c//p for p in fixed)
    table = []
    available = [p for p in pool if p>fixed[-1]]
    target = Fraction(951,1000)-Fraction(size-1,scale)-Fraction(dc,c)
    for f,df in bounded_partners(available,size-1-len(fixed),target):
        core = fixed+tuple(p for p in available if f%p==0)
        table.append((sum(scale//p for p in core),c*f,dc*f+c*df))
    table.sort()
    weights = [entry[0] for entry in table]
    counts = Counter(cores=len(table))
    for base,derivative in bounded_partners(pool,59,minimum):
        total = scale*derivative//base
        for lo,hi in mass_windows(base,derivative,scale,Fraction(9,8*cutoff)):
            for w,a,da in table[bisect_left(weights,lo-(size-9)):bisect_right(weights,hi)]:
                b,rem = divmod(base,a)
                if rem:
                    continue
                counts["mass and support"] += 1
                value = (w-scale)**2-(total-2*scale)*w
                error = 8*w
                if value<=error or -(scale*w//-(value+error))<=scale*w//(value-error):
                    counts["integer interval"] += 1
                db = (derivative-da*b)//a
                k = base-da*db
                if k>0 and (a*a+b*da)%k==0 and (a*a+b*da)//k>cutoff:
                    raise ArithmeticError(f"integral tail in independent check: a={a}, b={b}")
    return counts


def sector(omitted):
    primes = [p for p in range(2,2400) if is_prime(p)]
    low, correction = Fraction(926,1000), Fraction(1,10**9)
    assert 11*(10**9)**10 < prod(primes[1:51])
    assert reciprocal_sum(primes[:60])+correction < low+1/low
    ranks = [j//(2-reciprocal_sum(primes[:60-j])-correction) for j in range(2,11)]
    assert ranks == [1587,606,461,400,366,344,326,313,303]
    assert 9*prod(primes[1:51]) > 10*2*prod(ranks[:8])*10**70
    assert 9*prod(primes[1:50]) > 10*2*prod(ranks)*10**66
    x_reciprocal = Fraction(1,10**35)
    # Sectors are disjoint, indexed by the first missing prime among 7, 11, 13.
    fixed = (2,) + tuple(p for p in (7,11,13) if p<omitted)
    available = [p for p in primes if p>omitted]
    large_fixed = fixed
    large_pool = available
    if omitted==11:
        # If the two tails are both above 1587, 13 is forced as well.
        assert reciprocal_sum((*fixed,*available[1:1+9-len(fixed)]))+Fraction(1,1587)+x_reciprocal < low
        large_fixed = (*fixed,13)
        large_pool = available[1:]
    large = two_large(primes,low,x_reciprocal,large_fixed,large_pool,9-len(large_fixed))
    print(f"First omission {omitted}, tenth prime above 1587: {dict(large)}",flush=True)
    small = bounded_core_partners(primes,low,correction,fixed,available,10-len(fixed),50)
    print(f"First omission {omitted}, tenth prime through 1587: {dict(small)}",flush=True)
    return large,small


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--omitted", type=int, choices=(7,11,13))
    mode.add_argument("--large-opposite", action="store_true")
    mode.add_argument("--tail-ceiling", type=int, choices=(11,13,14,15), metavar="SIZE")
    mode.add_argument("--write-high-bases", metavar="FILE")
    mode.add_argument("--verify-high-sectors", action="store_true")
    args = parser.parse_args()
    if args.verify_high_sectors:
        for prefix,size in (((2,3,47),11),((2,5,17),11),((3,5,11),12),((2,11,13),13),
                            ((3,5,11),14),((3,5,13),16),((3,7,11),16)):
            print(size,prefix,dict(verify_high_sector(prefix,size)),flush=True)
    elif args.write_high_bases:
        print("High-tail bases written",write_high_bases(args.write_high_bases))
    elif args.tail_ceiling:
        print("Second-largest prime ceilings, same and opposite sides",tail_ceiling(args.tail_ceiling))
    elif args.large_opposite:
        print("Opposite tails above one million",dict(large_opposite()))
    else:
        print("Compressed ten-prime cores and largest product ratio",core_product_bound(),flush=True)
        for p in ((args.omitted,) if args.omitted else (7,11,13)):
            sector(p)

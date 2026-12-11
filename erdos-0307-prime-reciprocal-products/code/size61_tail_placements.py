"""Locate the largest prime of a size-61 witness by bounding the products of its 59 smaller primes."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod

from cardinality_congruences import jacobi
from check_witness import is_prime
from size61_core_bound import mass_product_bound
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners


def support_bound(primes, tail_product):
    """Maximize the bounded 59-prime product with its largest prime fixed."""
    primorial = prod(primes[:59])
    largest, ratio = 0, 0
    for i in range(58, len(primes)):
        t = primes[i]
        z = max(311, t)
        assert z*z < tail_product
        required = 2 - Fraction(1, z) - Fraction(z, tail_product) - Fraction(1, t)
        cap = mass_product_bound(primes[:58], primes[i-58:i], required)
        if cap:
            largest = t
            ratio = max(ratio, t*cap/primorial)
    return ratio, largest


def short_core(factors, size, removed, mass):
    eligible = factors if size % 2 else factors[1:]
    length = size - removed
    upper = eligible[-length:]
    if size % 2:
        upper[0] = 2
    return mass_product_bound(eligible[:length], upper, mass)


def lower_mass(total):
    n,d = total.as_integer_ratio()
    return Fraction(n-isqrt(n*n-4*d*d)-1,2*d)


def rank_limits(primes, i, q, mass58, d0):
    """Bound D / primorial(59) and the mass on the largest-prime side after deleting x."""
    t = primes[i]
    eta = Fraction(1,10**12)
    tail = Fraction(1,q)+eta
    ratio = t*mass_product_bound(primes[:58],primes[i-58:i],2-tail-Fraction(1,t))/d0
    return ratio, lower_mass(mass58+Fraction(1,t)+tail)-eta if ratio else 0


def sixteen_opposite_bound(primes, low_q, upper_t):
    """Bound the 15 odd primes on the largest-prime side by conditioning on the third-largest prime."""
    baseline = primes[:59]
    d0 = prod(baseline)
    mass58 = sum(Fraction(1,p) for p in primes[:58])
    assert 1597**15 * 10**12 < 10**61
    worst = 0
    for i,t in enumerate(primes[58:],58):
        if t >= upper_t:
            break
        ratio,mass = rank_limits(primes,i,max(low_q,t+1),mass58,d0)
        if ratio:
            worst = max(worst,ratio*mass_product_bound(baseline[1:16],baseline[-15:],mass))
    return worst


def mass_interval(product, derivative, cutoff):
    total = Fraction(derivative, product) + Fraction(2, cutoff)
    lower = lower_mass(total)
    return lower, total-lower


def tail_bases(primes, cutoff):
    minimum = 2 - Fraction(2,cutoff)
    top = 1//(minimum-sum(Fraction(1,p) for p in primes[:58]))
    assert top < primes[-1]
    pool = [p for p in primes if p <= top]
    for base, derivative in bounded_partners(pool, 59, minimum):
        assert derivative*minimum.denominator > base*minimum.numerator
        yield base, derivative, [p for p in pool if base%p == 0]


def replacement_matches(middle, top, cap, modulus, targets):
    """Find equal-sized H,L with product(H) <= cap*product(L) and a prescribed residue."""
    inverses = {p: pow(p,-1,modulus) for p in middle+top}
    signed = targets | {v-modulus for v in targets}

    def upper(start, length, product, residue, limit):
        if not length:
            yield product, residue % modulus
            return
        for i in range(start,len(top)-length+1):
            if product*prod(top[i:i+length]) > limit:
                break
            yield from upper(i+1,length-1,product*top[i],residue+inverses[top[i]],limit)

    checked, matches = 0, []
    for length in range(min(len(middle),len(top))+1):
        least = prod(top[:length])
        limit = cap*(prod(middle[-length:]) if length else 1)
        if least > limit:
            break
        products, residues = zip(*sorted(upper(0,length,1,0,limit)))
        for added in combinations(middle,length):
            bound = cap*prod(added)
            if bound < least:
                continue
            n = bisect_right(products,bound)
            checked += n
            offset = sum(inverses[p] for p in added) % modulus
            possible = residues[:n]
            if any(r-offset in signed for r in possible):
                matches.extend((added,products[i],(r-offset)%modulus)
                               for i,r in enumerate(possible) if r-offset in signed)
    return checked, matches


def two_tail_mass_bound(q):
    return Fraction(1,q)+min(Fraction(1,q),Fraction(q,190_000_000))


def omission_swap_counts(primes, missing, qs, max_swaps):
    """Independently count supports by replacing primes of the maximal ordinary base."""
    scale = 190_000_000*prod(p for p in primes if p<=max(qs))
    ordinary = [scale//p for p in primes[:60] if p!=missing]
    extras = [p for p in primes[60:] if p<max(qs)]
    mass = sum(ordinary)
    h = max_swaps+1
    assert mass-sum(ordinary[-h:])+sum(scale//p for p in extras[:h])+scale*two_tail_mass_bound(311)<2*scale
    losses = [sorted(map(sum,combinations(ordinary,h))) for h in range(max_swaps+1)]
    counts = {}
    for q in qs:
        inserted = [scale//p for p in extras if p<q]
        slack = mass+int(scale*two_tail_mass_bound(q))-2*scale
        total = 0
        for h,values in enumerate(losses):
            if h>len(inserted) or values[0]>slack+sum(inserted[:h]):
                break
            total += sum(bisect_right(values,slack+sum(group)) for group in combinations(inserted,h))
        counts[q] = total
    return counts


def forced_small_primes(primes):
    h60 = reciprocal_sum(primes[:60])
    assert h60-Fraction(1,109)+two_tail_mass_bound(311)<2
    assert h60-Fraction(1,113)+two_tail_mass_bound(347)<2
    assert 2//(2-h60+Fraction(1,167))==25_267
    divisors = ((1,14867),(-1,33377),(-1,20219),(1,17_371_094_981),(1,5197),(1,54_733_831))
    counts = {}
    qs = [p for p in primes if 311<=p<347]
    swaps = omission_swap_counts(primes,113,qs,2)
    for q in qs:
        pool = [p for p in primes if p<q and p!=113]
        tail = two_tail_mass_bound(q)
        total = remaining = 0
        for d,derivative in bounded_partners(pool,59,2-tail):
            total += 1
            u,a = d*q,derivative*q+d
            x8 = (5-u)*a % 8
            ones = sum(p%4==1 and d%p==0 for p in pool)+(q%4==1)+(x8%4==1)
            if ones%4!=2:
                continue
            remaining += 1
            assert any((a+sign*2*u)%v==0 and jacobi(u,v)==-1 for sign,v in divisors)
        assert swaps[q]==total
        counts[q] = (total,remaining)
    assert counts=={311:(9,4),313:(8,0),317:(7,0),331:(3,2),337:(2,0)}
    print("Missing 113, ordinary supports before and after the modulo-8 test",counts,
          "with every survivor excluded by a nonsquare divisor")


def below_two_bounds(bases, cutoff):
    """Bound the largest primes when deleting x leaves reciprocal mass below two."""
    remaining = {k:[0,0] for k in range(17,29)}
    max_q = max_x = 0
    for d,derivative,factors in bases:
        delta = 2*d-derivative
        max_q = max(max_q,(2*d-1)//delta)
        q0 = max(cutoff+1,d//delta+1)
        while not is_prime(q0):
            q0 += 1
        gap = delta*q0-d
        max_x = max(max_x,(d*q0-1)//gap)
        if delta*q0>=2*d:
            continue
        lower = lower_mass(2+Fraction(1,q0))
        for k,counts in remaining.items():
            for removed in (1,2):
                cap = int(short_core(factors,k,removed,lower-Fraction(removed,q0)))
                scale = q0 if removed==2 else 1
                if lower*gap < (scale*cap)**2:
                    counts[removed-1] += 1
    assert len(bases)==293 and (max_q,max_x)==(227_397_336,1_630_603_062_970_741)
    assert all(counts==[0,0] for k,counts in remaining.items() if k<=24)
    assert [remaining[k] for k in (25,26,27,28)]==[[0,147],[0,74],[148,293],[147,293]]
    print(f"q <= {max_q} below mass two on 59 primes, x <= {max_x} below mass two on 60 primes, bases by split {remaining}")


def ordinary_base_windows(mass_floors,scale):
    """Count bases in the largest outward-rounded interval for a proposed ordinary side."""
    weights = sorted(mass_floors)
    for cutoff,expected in ((4_000,166_306),(10_000,43_093),(100_000,3_426),
                            (10**6,374),(10**7,54),(10**8,12),(10**9,5),
                            (10**10,3),(10**11,2),(750_000_000_000,1)):
        start = bisect_left(weights,2*scale-(2*scale+cutoff-1)//cutoff)
        width = (9*scale+4*cutoff-1)//(4*cutoff)
        largest = max(right+1-bisect_left(weights,weights[right]-width,start,right+1)
                      for right in range(start,len(weights)))
        assert largest==expected
        print(f"q > {cutoff}, {len(weights)-start} bases, at most {largest} per ordinary side")


def verify():
    primes = [p for p in range(2, 2382) if is_prime(p)]
    baseline = primes[:59]
    primorial = prod(baseline)
    assert 3//(2-sum(Fraction(1,p) for p in primes[:58])) == 2381
    initial = 10**122 // (15*primorial)
    ratio, _ = support_bound(primes, initial)
    assert ratio < 6 and 10**122 > 190_000_000*6*primorial
    ratio, largest = support_bound(primes, 190_000_000)
    assert ratio < Fraction(577, 100) and largest == 1597
    forced_small_primes(primes)
    assert sum(Fraction(1,p) for p in primes[:61]) - Fraction(1,103) + Fraction(1,isqrt(190_000_000)) < 2
    for q,bits in ((1000,88),(100_000,91),(10**6,94)):
        assert Fraction(10,9)*ratio*primorial*q < 918*10**61*2**(2*bits)
    low = Fraction(928, 1000)
    full_mass = sum(Fraction(1,p) for p in baseline) + Fraction(1,311) + Fraction(311,190_000_000)
    assert full_mass < low + 1/low
    for omitted,minimum in (((2,3),20),((2,3,7),35),((2,5,7),20),((2,3,11),28)):
        allowed = [p for p in primes if p not in omitted]
        assert sum(Fraction(1,p) for p in allowed[:minimum-1]) < low
    coefficient = Fraction(10,9)*ratio/primorial
    for k in range(15,29):
        opposite = coefficient*short_core(baseline, k, 1, low-Fraction(1,311))**2
        both_long = coefficient*short_core(baseline, k, 0, low)**2
        assert both_long < 190_000_000
        if k == 27:
            assert opposite < 11 and 11*4000**2 < 190_000_000
        else:
            assert opposite < 1
    print("D / first 59 prime product < 5.77, third-largest prime <= 1597, x*q > 190000000")
    for low_q,upper_t,bits in ((311,421,93),(422,700,92),(701,1000,91),(1001,1598,90),(1_000_001,1598,89)):
        bound = sixteen_opposite_bound(primes,low_q,upper_t)
        assert 0 < bound < 2**bits
        print(f"16+45 with opposite tails, q >= {low_q}, t < {upper_t}: d <= {bound.numerator//bound.denominator}")

    checked = refined = 0
    worst = 0
    scale = 2**96
    mass_floors = []
    member_floor = Fraction(945,1000)
    assert reciprocal_sum(baseline)+Fraction(2,4000)<member_floor+1/member_floor
    assert member_floor*(member_floor-Fraction(2,4000))>Fraction(8,9)
    for base, derivative, factors in tail_bases(primes, 4000):
        checked += 1
        mass_floors.append(scale*derivative//base)
        low, high = mass_interval(base, derivative, 4000)
        cap = short_core(factors, 27, 1, low-Fraction(1,4000))
        bound = high*cap**2/base
        if bound < 1:
            continue
        refined += 1
        # x/q <= bound and D*x*q > 10^122 raise the lower bound on q for this base.
        q_low = isqrt(10**122*bound.denominator//(base*bound.numerator))
        if derivative*q_low+2*base <= 2*base*q_low:
            continue
        low, high = mass_interval(base, derivative, q_low)
        cap = short_core(factors, 27, 1, low-Fraction(1,q_low))
        worst = max(worst, high*cap**2/base)
    assert (checked,refined) == (207_779,15) and worst < Fraction(742,1000)
    ordinary_base_windows(mass_floors,scale)
    print("At 27 against 34:", checked, "bases,", refined, "refined, zero with the largest on the longer side")

    cutoff = 10**6
    low, high = Fraction(952,1000), Fraction(105,100)
    largest_mass = sum(Fraction(1,p) for p in baseline)+Fraction(2,cutoff)
    assert largest_mass < min(low+1/low,high+1/high)
    without_three = [p for p in baseline if p != 3]
    cap = mass_product_bound(without_three[:29], [2,*without_three[-28:]], low)
    assert high*3*cap**2 < primorial*cutoff**2
    assert high*3*(2*3*19*prod(baseline[-26:]))**2 < primorial*cutoff**2
    assert high*3*(2*3*prod(baseline[-27:]))**2 < 36*primorial*cutoff**2
    anchors = baseline[2:8]
    c = prod(anchors)
    modulus = c*c
    target = c*pow(sum(c//p for p in anchors),-1,c)
    assert all(target % (p*p) == p for p in anchors)
    residues = set()
    control = None
    negative = []
    above = 0
    max_long = {29: 0, 30: 0}
    for base, derivative, factors in tail_bases(primes, cutoff):
        assert factors[:32] == baseline[:32] and base < 3*primorial
        reference = [2,3,*factors[-27:]]
        total = sum(pow(p,-1,modulus) for p in reference)
        residues.add((total-target) % modulus)
        if control is None and factors[-1] > baseline[-1]:
            planted = [2,3,113,131,*factors[33:34],*factors[35:]]
            assert len(planted) == 29
            control = (total-sum(pow(p,-1,modulus) for p in planted)) % modulus
        if derivative < 2*base:
            negative.append((base,derivative,factors))
        else:
            assert derivative > 2*base
            above += 1
        lower, upper = mass_interval(base, derivative, cutoff)
        for k in max_long:
            cap = short_core(factors, k, 0, lower)
            max_long[k] = max(max_long[k], upper*cap**2/base)
    assert (len(negative),above) == (293,49_961)
    below_two_bounds(negative,cutoff)
    integer_bounds = {k:v.numerator//v.denominator for k,v in max_long.items()}
    assert integer_bounds == {29:18_862_664_752_860, 30:308_458_574_487}
    print("With q > 1000000:", len(negative)+above, "bases and upper bounds on x*q with both on the longer side",
          integer_bounds)
    assert prod(primes[32:39]) > 6*prod(primes[25:32])
    checked, matches = replacement_matches(primes[8:32],primes[32:],6,modulus,residues|{control})
    assert len(residues) == 50_254 and checked == 481_782
    assert all(r not in residues for _,_,r in matches) and ((113,131),137*149,control) in matches
    print("29+32, both on the longer side: tested",checked,"swap pairs, zero residue matches, recovered control")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    verify()

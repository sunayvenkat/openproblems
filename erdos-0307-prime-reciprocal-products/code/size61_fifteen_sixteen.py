"""Check bounded second-largest primes for short sides of sizes fifteen and sixteen."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import prod

from check_witness import is_prime
from odd_support_bounds import product_and_derivative
from size61_core_bound import mass_product_bound, possible_prefixes
from size61_five_against_56 import reciprocal_sum
from size61_height import opposite_tails
from size61_large_fourth import bounded_partners
from size61_tail_placements import lower_mass, rank_limits, tail_bases
from two_prime_members import odd_prime_blocks


def large_cores(pool, slots, fixed, threshold):
    products = [1]
    for p in pool:
        products.append(products[-1]*p)
    def visit(stop,left,a,da):
        if not left:
            if a > threshold:
                yield a,da
            return
        for j in range(stop-1,left-2,-1):
            if a*products[j+1] <= threshold*products[j+1-left]:
                break
            p = pool[j]
            yield from visit(j,left-1,a*p,da*p+a)
    yield from visit(len(pool),slots,*product_and_derivative(fixed))


def fifteen_opposite(primes):
    baseline = primes[:59]
    d0, cap = prod(baseline), 2**94
    eta = Fraction(1,10**15)
    assert 1597**14 * 10**15 < 10**61
    tail = Fraction(1,100_001)+eta
    low = lower_mass(reciprocal_sum(baseline)+tail)-eta
    patterns = []
    for count in range(1,9):
        for fixed in combinations(baseline[:8],count):
            mass, slots = reciprocal_sum(fixed), 14-count
            bound = prod(fixed)*mass_product_bound(baseline[8:8+slots],baseline[-slots:],low-mass)
            if fixed[0] == 2 and mass < 1/low and 3*bound > cap:
                patterns.append((fixed,slots,mass))
    assert [f for f,_,_ in patterns] == [(2,3,r) for r in (5,7,11,13)]
    bases = checked = 0
    sectors = Counter()
    for d,derivative,factors in tail_bases(primes,100_000):
        assert d < 3*d0 and factors[:8] == baseline[:8]
        total = Fraction(derivative,d)+tail
        if total <= 2:
            continue
        bases += 1
        low = lower_mass(total)-eta
        pool = factors[8:]
        for fixed,slots,mass in patterns:
            bound = prod(fixed)*mass_product_bound(pool[:slots],pool[-slots:],low-mass)
            if mass >= 1/low or bound <= cap:
                continue
            sectors[fixed] += 1
            for a,da in large_cores(pool,slots,fixed,cap):
                checked += 1
                b = d//a
                tails = opposite_tails(a,da,b,(derivative-da*b)//a)
                if tails:
                    raise ArithmeticError(f"Verify the integral tails {tails} for base {factors}, core {a}")
    assert bases == 51_444 and sectors == {(2,3,7):8808,(2,3,11):1246} and checked == 66_273
    print("15+46 with opposite tails, 100001..1000000:",bases,"bases,",checked,"cores, zero integral pairs")


def ordinary_bound(factors, length, fixed, required):
    slots = length-len(fixed)
    return prod(fixed)*mass_product_bound(factors[8:8+slots],factors[-slots:],required)


def fifteen_small_primes(primes):
    baseline = primes[:59]
    mass59 = reciprocal_sum(baseline)
    eta = Fraction(1,10**20)
    assert 9*prod(primes[:46]) > 60*277**13*10**40
    assert 9*prod(primes[:46]) > 60*277**14*10**20

    # If 2, 3 and 5 are together, the entire 46-prime partner is bounded.
    peak = reciprocal_sum(primes[3:49])
    limit = 1//(peak+1/peak-mass59-eta)
    assert peak < 1 and limit == 330
    count = 0
    for b,db in bounded_partners([p for p in primes[3:] if p<=limit],46,
                                 lower_mass(mass59+Fraction(1,311)+eta)):
        count += 1
        assert (31*db-30*b)%900, f"Check the forced partner of {b}"
    assert count == 207
    print("15+46 with 2, 3 and 5 together: 207 partners through 317, zero modular matches")
    peak45 = reciprocal_sum(primes[3:48])
    assert peak45 < 1 and peak45+1/peak45 > mass59+Fraction(1,311)+Fraction(311,190_000_000)
    print("Every size-61 witness puts at least one of 3 and 5 opposite 2")

    cap = Fraction(21,20)
    assert mass59+Fraction(1,10**6)+eta < cap+1/cap
    for r,limit in ((3,152*10**35),(5,178*10**37)):
        # AM-GM on the eleven remaining reciprocals gives a lower bound for a.
        lower_a = 2*r*(11/(cap-Fraction(1,2)-Fraction(1,r)))**11
        assert 3*prod(baseline)*cap < (limit*lower_a)**2
        print(f"15+46 with both tails, short side containing 2 and {r}: q < {limit}")

    patterns = []
    for n in range(6):
        for other in combinations(primes[3:8],n):
            f = (2,*other)
            patterns.append((f,reciprocal_sum(f)))

    for same,l,h,bits in ((False,311,10**6,91),(True,311,509,93),(True,510,1000,92),
                          (True,1001,5000,91),(True,5001,10000,91)):
        tail = Fraction(1,l)+eta
        low = lower_mass(mass59+tail)-(tail if same else eta)
        cap = max(ordinary_bound(baseline,13 if same else 14,f,low-weight) for f,weight in patterns)
        assert (h if same else 1)*6*cap < 2**bits

    # For both remaining q ranges the bound on qa gives a > floor(2^94 / 10^6).
    threshold = 2**94//10**6
    tail = Fraction(1,10001)+eta
    low = lower_mass(mass59+tail)-tail
    patterns = [(f,m) for f,m in patterns if 6*ordinary_bound(baseline,13,f,low-m)>threshold]
    assert len(patterns) == 5
    top = 1//(2-tail-reciprocal_sum(baseline[:58]))
    pool = [p for p in primes if p<=top]
    bases = tested = eligible = 0
    assignments = Counter()
    for d,dd in bounded_partners(pool,59,2-tail):
        bases += 1
        factors = [p for p in pool if d%p==0]
        assert factors[:8] == baseline[:8]
        low = lower_mass(Fraction(dd,d)+tail)-tail
        for f,m in patterns:
            if ordinary_bound(factors,13,f,low-m) <= threshold:
                continue
            assignments[f] += 1
            for a,da in large_cores(factors[8:],13-len(f),f,threshold):
                tested += 1
                if da*low.denominator <= a*low.numerator:
                    continue
                eligible += 1
                b = d//a
                db = (dd-b*da)//a
                assert db%a, f"Check xq = {db//a} for base {d} and short core {a}"
    assert assignments == {(2,7,11,13,17,19):63}
    assert (bases,tested,eligible) == (67_022,3_658_767,186_829)
    print("15+46 omitting 3 and 5 through q=1000000:",bases,"upper-range bases,",
          eligible,"mass-eligible cores, zero integral tail products")


def fifteen_opposite_without_three(primes):
    baseline = primes[:59]
    mass58, d0 = reciprocal_sum(primes[:58]), prod(baseline)
    patterns = []
    for n in range(6):
        for other in combinations(primes[3:8],n):
            f = (2,5,*other)
            patterns.append((f,reciprocal_sum(f)))
    ranks = bases = tested = eligible = 0
    assignments = Counter()
    for low_q,high_q,bits in ((311,509,93),(510,1000,92),(1001,100000,91)):
        threshold = 2**bits
        for i,t in enumerate(primes[58:],58):
            if t>=high_q:
                break
            q0 = max(low_q,t+1)
            ratio,mass = rank_limits(primes,i,q0,mass58,d0)
            if not ratio:
                continue
            fixed = [(f,w) for f,w in patterns if ratio*ordinary_bound(baseline,14,f,mass-w)>threshold]
            if not fixed:
                continue
            assert low_q == 1001
            ranks += 1
            tail = Fraction(1,q0)+Fraction(1,10**20)
            for small,derivative in bounded_partners(primes[:i],58,2-tail-Fraction(1,t)):
                d,dd = small*t,derivative*t+small
                bases += 1
                lower = lower_mass(Fraction(dd,d)+tail)-Fraction(1,10**20)
                factors = [p for p in primes[:i+1] if d%p==0]
                assert factors[:8] == baseline[:8]
                for f,w in fixed:
                    if ordinary_bound(factors,14,f,lower-w) <= threshold:
                        continue
                    assignments[f] += 1
                    for a,da in large_cores(factors[8:],14-len(f),f,threshold):
                        tested += 1
                        if da*lower.denominator <= a*lower.numerator:
                            continue
                        eligible += 1
                        b = d//a
                        assert not opposite_tails(a,da,b,(dd-da*b)//a), f"Check base {d} and core {a}"
    assert assignments == {(2,5,7,11):8} and (ranks,bases,tested,eligible) == (114,732_665,24,23)
    print("15+46 opposite tails with 5 and without 3 through q=100000:",bases,
          "refined bases,",eligible,"mass-eligible cores, zero integral pairs")


def fifteen_ordinary_caps(primes, low, stop_t):
    """Bound each ordinary product for q >= low and third-largest prime t < stop_t."""
    baseline = primes[:59]
    h58, d0 = reciprocal_sum(primes[:58]), prod(baseline)
    opposite, same = {3:0,5:0}, {3:0,5:0}
    for i,t in enumerate(primes[58:],58):
        if t >= stop_t:
            break
        q0 = max(low,t+1)
        ratio,mass = rank_limits(primes,i,q0,h58,d0)
        if not ratio:
            continue
        for r in (3,5):
            for n in range(6):
                for extra in combinations(primes[3:8],n):
                    fixed = (2,r,*extra)
                    w = reciprocal_sum(fixed)
                    if w>=1/mass:
                        continue
                    bound = ratio*ordinary_bound(baseline,14,fixed,mass-w)
                    opposite[r] = max(opposite[r],int(bound))
                    bound = ratio*ordinary_bound(baseline,13,fixed,mass-w-Fraction(1,q0))
                    same[r] = max(same[r],int(bound))
    return opposite,same


def fifteen_bounded_caps(primes):
    # Each entry bounds the ordinary product with both tails on the short side, first with 3, then with 5.
    intervals = ((311,509,89,85),(510,1000,89,85),(1001,10000,88,84),
                 (10001,100000,87,83),(100001,10**6,87,83))
    for low,high,bits3,bits5 in intervals:
        opposite,same = fifteen_ordinary_caps(primes,low,high)
        assert opposite[3]<2**97 and same[3]<2**bits3 and same[5]<2**bits5
        print(f"15+46 at {low}..{high}, opposite core with 3 and same-side ordinary cores with 3 or 5:",
              [opposite[3],same[3],same[5]])


def fifteen_below_two(primes):
    tail_mass = Fraction(1,10**6)+Fraction(1,10**20)
    minimum = 2-tail_mass
    top = 1//(minimum-reciprocal_sum(primes[:58]))
    pool = [p for p in primes if p<=top]
    mass = lower_mass(2+tail_mass)
    fixed_sets = []
    for r in (3,5):
        for k in range(9):
            for rest in combinations(primes[3:11],k):
                fixed = (2,r,*rest)
                weight = reciprocal_sum(fixed)
                if weight<1/mass:
                    fixed_sets.append((r,len(fixed),prod(fixed),weight))
    caps = {(r,same):0 for r in (3,5) for same in (False,True)}
    limits = []
    above = 0
    seven_bases = {10:0,11:0}
    for base,derivative in bounded_partners(pool,59,minimum):
        delta = 2*base-derivative
        if delta<=0:
            assert -10**11*delta>714*base
            above += 1
            largest = [p for p in reversed(pool) if base%p==0][:11]
            least = Fraction(41,42)+reciprocal_sum(largest[:10])
            total = Fraction(derivative,base)+tail_mass
            assert least>1
            for length,s in ((10,least),(11,least+Fraction(1,largest[10]))):
                seven_bases[length] += s+1/s<total
            continue
        last = base//delta
        # Above last, even the next integer would force x below the known lower bound.
        assert 0<base-delta*last and base*(last+1)<10**20*(delta*(last+1)-base)
        limits.append(last)
        free = [p for p in pool if p>31 and base%p==0]
        for r,length,product,weight in fixed_sets:
            if base%product:
                continue
            for same in (False,True):
                slots = 14-int(same)-length
                if weight+reciprocal_sum(free[-slots:])>=1/mass:
                    continue
                required = mass-Fraction(1,10**20)-int(same)*Fraction(1,10**6)-weight
                cap = int(product*mass_product_bound(free[:slots],free[-slots:],required))
                caps[r,same] = max(caps[r,same],cap)
    assert above==49_961 and len(limits)==147 and max(limits)==113_698_668
    assert seven_bases=={10:28_601,11:18_411}
    print("For prefix (2,3,7), bases passing the lower mass on the short side:",seven_bases)
    exponents = {key:value.bit_length() for key,value in caps.items()}
    assert exponents=={(3,False):92,(3,True):84,(5,False):88,(5,True):80}
    endpoints = (10**6,4*10**6,16*10**6,50*10**6,max(limits))
    counts = dict.fromkeys((*endpoints,*limits),0)
    for _,_,block in odd_prime_blocks(max(limits)):
        block = list(block)
        for end in counts:
            counts[end] += bisect_right(block,end)
    supports = [sum(counts[min(last,hi)]-counts[lo] for last in limits if last>lo)
                for lo,hi in zip(endpoints,endpoints[1:])]
    assert supports==[14_022_623,15_387_681,9_495_826,4_081_242]
    print(f"15+46 below mass two: {len(limits)} bases, q <= {max(limits)}, ordinary caps {caps}, supports {supports}")


def sixteen_same(primes, low, high, bits):
    baseline = primes[:59]
    d0 = prod(baseline)
    mass58 = reciprocal_sum(baseline[:58])
    assert 1000**15 * 10**12 < 10**61
    fixed_parts = [(prod(f),reciprocal_sum(f),14-k) for k in range(8)
                   for f in combinations(baseline[1:8],k)]
    refined = 0
    for i,t in enumerate(primes[58:],58):
        if t >= high:
            break
        q_low = max(low,t+1)
        ratio, mass = rank_limits(primes,i,q_low,mass58,d0)
        if not ratio:
            continue
        exact = {}
        for fixed,weight,slots in fixed_parts:
            lower, upper = baseline[8:8+slots], baseline[-slots:]
            cap = mass_product_bound(lower,upper,mass-Fraction(1,q_low)-weight)
            if high*ratio*fixed*cap <= 2**bits:
                continue
            refined += 1
            if not exact:
                exact = {q:rank_limits(primes,i,q,mass58,d0) for q in primes if q_low <= q <= high}
            for q,(r,m) in exact.items():
                cap = mass_product_bound(lower,upper,m-Fraction(1,q)-weight)
                assert q*r*fixed*cap < 2**bits
    print(f"16+45 with both tails on the short side, {low}..{high}: "
          f"{refined} rank and small-prime assignments refined, d < 2^{bits}")


def sixteen_same_bases(primes):
    baseline = primes[:59]
    assert 6*277**14*10**24 < 10**61
    tail = Fraction(1,1001)+Fraction(1,10**12)
    low = lower_mass(reciprocal_sum(baseline)+tail)
    assert low-tail > Fraction(942,1000) and 1/low < Fraction(1060,1000)
    cap = 6*mass_product_bound(baseline[1:15],baseline[-14:],low-tail)
    assert cap*10**36 < 10**61
    eta = Fraction(1,10**18)
    assert reciprocal_sum(baseline[:58])+Fraction(2,1588)+eta < 2
    count = 0
    for i,t in enumerate(primes[58:],58):
        if t > 1587:
            break
        required = 2-Fraction(1,t)-Fraction(1,max(t,1001))-eta
        count += sum(1 for _ in bounded_partners(primes[:i],58,required))
    assert count == 782_354
    print("16+45 with both tails on the short side, q > 1000:",count,"distinct bases, x > 10^18")


def opposite_prefixes(primes):
    for size in (15,16):
        assert 9*prod(primes[:61-size]) > 60*277**(size-1)*10**20
        prefixes = possible_prefixes(primes,size,False)
        if size == 15:
            same = possible_prefixes(primes,size,True)
            assert {s:r for s,r in same.items() if s>5} == {7:[11,13,17,19],11:[13]}
            assert {s:r for s,r in prefixes.items() if s>5} == {7:[11,13,17,19],11:[13,17]}
        if size == 16:
            assert reciprocal_sum(primes[2:17])+Fraction(1,10**20) < Fraction(952,1000)
            assert prefixes == {5:[7,11,13],7:[11]}
        print(f"{size}+{61-size}, opposite tails above one million, second and third primes:",prefixes)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    pool = [5,7,11,13,17]
    assert set(large_cores(pool,3,(2,3),6000)) == {
        product_and_derivative((2,3,*s)) for s in combinations(pool,3) if 6*prod(s)>6000}
    primes = [p for p in range(2,1600) if is_prime(p)]
    fifteen_opposite(primes)
    fifteen_small_primes(primes)
    fifteen_opposite_without_three(primes)
    fifteen_bounded_caps(primes)
    fifteen_below_two(primes)
    sixteen_same(primes,311,509,93)
    sixteen_same(primes,510,1000,92)
    sixteen_same_bases(primes)
    opposite_prefixes(primes)

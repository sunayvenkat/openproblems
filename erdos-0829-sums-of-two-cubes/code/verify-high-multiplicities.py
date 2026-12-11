"""Exact examples for High multiplicities in cube sums. Run with Python 3.9+."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod


def factor(n):
    """Prime exponents by trial division; all large fixtures have small factors."""
    factors = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        factors[n] = 1
    return factors


def divisors(n):
    values = [1]
    for p, e in factor(n).items():
        values = [v*p**k for v in values for k in range(e+1)]
    return values


def marks(n):
    pairs = []
    for s in divisors(n):
        delta, remainder = divmod(4*(n//s) - s*s, 3)
        if remainder or delta < 0:
            continue
        d = isqrt(delta)
        if d*d == delta and s > d and (s-d) % 2 == 0:
            a, b = (s-d)//2, (s+d)//2
            assert a**3+b**3 == n
            pairs.append((a, b))
    return sorted(pairs)


def check_box():
    # Independent direct enumeration of positive unordered cube pairs up to bound.
    bound = 32768
    direct = defaultdict(list)
    for a in range(1, 33):
        for b in range(a, 33):
            n = a**3+b**3
            if n <= bound:
                direct[n].append((a, b))
    assert 33**3 > bound
    for n in range(1, bound+1):
        assert marks(n) == direct.get(n, [])
    repeats = sum(len(rows) >= 2 for rows in direct.values())
    print(f"All {bound} fibers checked; {len(direct)} nonempty, {repeats} with repeated sums.")


def check_buckets():
    checks = nondividing = 0
    for n in range(1, 257):
        dn = divisors(n)
        for G in range(1, 129):
            h = gcd(n, G)
            buckets = defaultdict(list)
            for s in dn:
                u = gcd(s, G)
                v = s//u
                assert G % u == 0 and (n//h) % v == 0
                buckets[v].append(u)
            assert set(buckets) == set(divisors(n//h))
            for v, entries in buckets.items():
                # Every p dividing v forces the full p-part of h into u.
                expected = {u for u in divisors(h) if gcd(v, h//u) == 1}
                assert set(entries) == expected
            checks += 1
            nondividing += n % G != 0
    print(f"All {checks} divisor-bucket maps checked, including {nondividing} with G not dividing n.")


def normalized_four(n, rows):
    rows = sorted((tuple(sorted(p)) for p in rows), key=sum)
    assert len(rows) == len(set(rows)) == 4
    sums = [a+b for a, b in rows]
    m = gcd(*sums)
    u = tuple(s//m for s in sums)
    y = tuple(Fraction(b-a, m) for a, b in rows)
    T = Fraction(4*n, m**3)
    assert gcd(*u) == 1 and len(set(u)) == 4
    for i in range(4):
        assert y[i]**2 == (T-u[i]**3)/(3*u[i])
    for size in (3, 4):
        for subset in combinations(range(4), size):
            quotient_y = prod(y[i] for i in subset)
            assert quotient_y**2 == prod((T-u[i]**3)/(3*u[i]) for i in subset)

    # Rebuild the primitive eight-coordinate tuple from its rational ratios.
    rational = [((ui-yi)/2, (ui+yi)/2) for ui, yi in zip(u, y)]
    scale = lcm(*(x.denominator for pair in rational for x in pair))
    rebuilt = [(int(a*scale), int(b*scale)) for a, b in rational]
    common = gcd(*(x for pair in rows for x in pair))
    assert rebuilt == [(a//common, b//common) for a, b in rows]
    cf = factor(n)
    core = prod(p**(e % 3) for p, e in cf.items())
    multiplier = prod(p**(e//3) for p, e in cf.items())
    assert T/(4*core) == Fraction(multiplier, m)**3
    return m, u, y, T, core


def check_four_way():
    examples = [
        (2724248230569896697541,
         [(3515718, 13891669), (7975069, 13039368),
          (8518752, 12818077), (10230894, 11824693)]),
        (6963472309248,
         [(2421, 19083), (5436, 18948), (10200, 18072), (13322, 16630)]),
    ]
    for n, expected in examples:
        rows = marks(n)
        assert rows == expected
        m, u, y, T, core = normalized_four(n, rows)
        scaled = [(6*b, 6*a) for a, b in rows]
        assert normalized_four(6**3*n, scaled) == (6*m, u, y, T, core)
        # The extra prime 11 keeps G from dividing either input. A factor of
        # five in every original coordinate places the scaled rows in bucket 5.
        G = 11*lcm(*(sum(p) for p in rows))
        assert n % 11 and G % 5 and (5**3*n) % G
        assert {sum(p)//gcd(sum(p), G) for p in rows} == {1}
        assert {5*sum(p)//gcd(5*sum(p), G) for p in rows} == {5}
        print(f"n={n}: exactly four positive pairs among {len(divisors(n))} divisors; "
              f"m={m}, core={core}, T={T}, u={u}, y={tuple(map(str, y))}.")
    assert any(yi.denominator > 1 for yi in normalized_four(examples[1][0], examples[1][1])[2])


def check_pell():
    # 19 and 13 are the two represented sums at 1729, with base difference 1.
    U, V = 19, 13
    k = 3*V*(U**3-V**3)
    x, g = 3*V*11, 1
    unit_x, unit_y = 349649, 820
    assert unit_x*unit_x-k*unit_y*unit_y == 1
    for expected_n in (1729, 591768663634871801351):
        assert x*x-k*g*g == 9*U*V and x % (3*V) == 0
        d = x//(3*V)
        s, t = U*g, V*g
        assert s % 2 == 1 and (t-d) % 2 == 0 and t > d
        first, second = ((s-1)//2, (s+1)//2), ((t-d)//2, (t+d)//2)
        assert sum(a**3 for a in first) == sum(a**3 for a in second) == expected_n
        print(f"Pell collision at n={expected_n}: {first} and {second}, g={g}.")
        x, g = unit_x*x+k*unit_y*g, unit_y*x+unit_x*g


def check_ternary():
    p, common = 127241889823, 3988
    assert p % 9 == 1 and factor(p) == {p: 1}
    n = p-common**3
    base = [(167, 436), (228, 423), (255, 414)]
    assert marks(87539319) == base
    expected = [(9*a, 9*b, common) for a, b in base]
    assert n == 9**3*87539319
    assert [(a, b, common) for a, b in marks(n) if b < common] == expected
    # Find the actual maximum over all possible strictly largest coordinates.
    cubes = {}
    k = 1
    while k**3 < p:
        cubes[k**3] = k
        k += 1
    counts = Counter()
    for t_cube, t in cubes.items():
        residual = p-t_cube
        if residual > 2*(t-1)**3:
            continue
        for a_cube, a in cubes.items():
            if a >= t or 2*a_cube > residual:
                break
            b = cubes.get(residual-a_cube)
            if b is not None and b < t:
                counts[t] += 1
    assert counts[common] == 3
    most = max(counts.values())
    maxima = sorted(t for t in counts if counts[t] == most)
    assert most == 3 and maxima == [common] and sum(counts.values()) == 4
    print(f"Prime p={p}: fixed-coordinate triples {expected}. "
          f"All {sum(counts.values())} strict-maximum triples give b(p)={most} at {maxima}.")


def quadratic_family(r, w):
    first = w*w + 26*r*w + 84*r*r, 12*w*w + 88*r*w + 168*r*r
    second = 9*w*w + 58*r*w + 84*r*r, 10*w*w + 80*r*w + 168*r*r
    f1 = 13*w*w + 114*r*w + 252*r*r
    f2 = 19*w*w + 138*r*w + 252*r*r
    f3 = w*w + 6*r*w + 12*r*r
    return first, second, 7*f1*f2*f3


def check_four_variables():
    for r in range(7):
        for w in range(1, 8):
            first, second, f = quadratic_family(r, w)
            assert min(*first, *second) > 0 and sorted(first) != sorted(second)
            assert sum(a**3 for a in first) == sum(b**3 for b in second) == f
    # The local choice (r,w,t,v)=(0,1,1,0) has squarefree F and gives k=1.
    f0 = quadratic_family(0, 1)[2]
    assert f0 == 1729 and factor(f0) == {7: 1, 13: 1, 19: 1} and 1**3+f0*0**3 == 1
    counts = {}
    for p in (5, 11, 13, 19, 31, 37):
        cubes = [x**3 % p for x in range(p)]
        roots = Counter(cubes)
        direct = 0
        for r in range(p):
            for w in range(p):
                f = quadratic_family(r, w)[2] % p
                direct += sum((t3+f*v3) % p == 0 for t3 in cubes for v3 in cubes)
        # v=0 forces t=0. For nonzero v, (t/v)^3=-F, with p-1 choices of v.
        # Homogeneity of degree six preserves each root count on a projective line.
        directions = [quadratic_family(r, 1)[2] for r in range(p)] + [quadratic_family(1, 0)[2]]
        predicted = p*p + (p-1)*(1 + (p-1)*sum(roots[-f % p] for f in directions))
        assert direct == predicted
        counts[p] = direct
    first, second, f = quadratic_family(1, 1)
    t = 274
    k = t**3+f
    assert all(e == 1 for e in factor(f).values()) and k == 41187287 and factor(k) == {k: 1}
    assert t > max(*first, *second)
    print(f"49 positive two-pair constructions; unrestricted four-variable zero counts {counts}.")
    print(f"At F={f}, the prime k={k} has triples {(*first, t)} and {(*second, t)}.")


if __name__ == "__main__":
    check_box()
    check_buckets()
    check_four_way()
    check_pell()
    check_ternary()
    check_four_variables()

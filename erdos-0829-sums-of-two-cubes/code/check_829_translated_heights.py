"""Check three height directions, a translated line, and the rank-eleven input."""

from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm, prod

from check_829_cm_annihilator import add as add_mod, factors
from check_829_rank_two_prime_minima import (
    BASES, SCALE, add, fermat, height_bounds, linear_bounds, multiples,
)


def check_three_directions():
    d, m = 19, 210
    t, g = (fermat(d, point) for point in BASES[d])
    directions = ((0, 2), (1, 1), (1, 2))
    t_steps = multiples(d, t, 1)
    g_steps = multiples(d, g, 2)
    points = tuple(add(d, t_steps[i], g_steps[j]) for i, j in directions)
    assert all(i*l != j*k for (i, j), (k, l) in combinations(directions, 2))
    assert points == ((92, 33, 35), (5, 3, 2), (1, 8, 3))
    n = d*m**3
    assert n == 175959000 and 560**3 <= n < 561**3
    cubes = {a**3: a for a in range(1, 561)}
    found = {(a, cubes[n-cube]) for cube, a in cubes.items()
             if n-cube in cubes and a <= cubes[n-cube]}
    assert found == {(70, 560), (198, 552), (315, 525)}
    for u, v, q in points:
        assert gcd(u, v) == 1 and m % q == 0
        assert (min(u, v)*(m//q), max(u, v)*(m//q)) in found

    # Intervals use SCALE times H/log(2), so positivity of this lower
    # determinant certifies rational independence of the two generators.
    a, b, c = (height_bounds(p, 4) for p in (t, g, points[1]))
    cross = max(abs(c[0]-a[1]-b[1]), abs(c[1]-a[0]-b[0]))
    assert 4*a[0]*b[0] - cross**2 == 8900990720
    ranges = sorted(height_bounds(p, 4) for p in points)
    assert all(hi < lo for (_, hi), (lo, _) in zip(ranges, ranges[1:]))
    return n


def check_translated_line():
    d = 19
    t, g = (fermat(d, point) for point in BASES[d])
    steps = multiples(d, g, 24)
    rows = {j: add(d, t, steps[j]) for j in range(-12, 13)}
    for u, v, q in rows.values():
        assert u**3 + v**3 == d*q**3 and gcd(u, v) == 1
    denominators = [point[2] for point in rows.values()]
    excess = prod(denominators) // lcm(*denominators)
    assert excess == 14759708461056
    reconstructed = 1
    for p, _ in factors(excess):
        level = p
        while True:
            hits = [j for j, point in rows.items() if point[2] % level == 0]
            if len(hits) < 2:
                break
            order = next(k for k in range(1, 25) if steps[k][2] % level == 0)
            assert hits == [j for j in rows if (j - hits[0]) % order == 0]
            reconstructed *= p**(len(hits) - 1)
            level *= p
    assert reconstructed == excess

    positive = [j for j, point in rows.items() if min(point[:2]) > 0]
    m = lcm(*(rows[j][2] for j in positive))
    intervals = [height_bounds(point, 4) for point in (t, g, add(d, t, g))]
    # For a positive point w = -(uv)^3/(u^3+v^3)^2 has height <= 2 log(n).
    # The rational doubling estimate at iteration zero gives H/log(2) <= log2(n)/3 + 1.
    cap = SCALE * ((d*m**3).bit_length() + 4) // 3
    # j^2 H(G) <= 2(H(T+jG) + H(T)) bounds the entire infinite line.
    last = isqrt(2*(cap + intervals[0][1]) // intervals[1][0])
    steps = multiples(d, g, last)
    found = []
    height_ranges = []
    for j in range(-last, last + 1):
        u, v, q = add(d, t, steps[j])
        if min(u, v) > 0 and m % q == 0:
            found.append(j)
            height_ranges.append(linear_bounds((1-j, j*j-j, j), intervals))
    assert found == positive == [-9, -8, -4, -3, 1, 2, 6, 7, 11, 12]
    ordered = sorted(height_ranges)
    assert all(hi < lo for (_, hi), (lo, _) in zip(ordered, ordered[1:]))

    prime = 3169
    assert all(prime % k for k in range(2, isqrt(prime) + 1))
    q = rows[11][2]
    assert q == 26770830469629104254140546433706563425249863961
    assert q % prime == 0 and q % (prime*prime) != 0
    x, y, w = g
    reduced = (-x*y*pow(w, -2, prime) % prime,
               (x**3*pow(w, -3, prime) - d*pow(2, -1, prime)) % prime)
    assert multiply_mod(prime, reduced, 1057) is None
    assert all(multiply_mod(prime, reduced, k) is not None for k in (7, 151))
    (lt, ut), (lg, ug), (ls, us) = intervals
    twice_cross = max(abs(ls-ut-ug), abs(us-lt-lg))
    lower_det4 = 4*lt*lg - twice_cross**2
    _, upper_height = linear_bounds((-10, 110, 11), intervals)
    assert 4*upper_height**2 < 82**2*lower_det4
    return len(found), last, excess


# Elkies and Rogers, arXiv:math/0403116, p. 10, on y^2+y=x^3+(d^2-1)/4.
RANK_ELEVEN_CORE = 13293998056584952174157235
RANK_ELEVEN_POINTS = (
    (-30156002278649820, 4093799681127459731025817),
    (11364087102067560, 6756491872572362690626342),
    (-20835788771691894, 5927660006237675713476241),
    (1134264920569989390, 1208031685828825118221478017),
    (8907565209691176834, 26585114133655761890666064910),
    (111849199886121334, 37992674604901443769570910),
    (11724873521668020, 6767159346634715672034457),
    (Fraction(-138658831412368575, 4), Fraction(12719819443574268333325811, 8)),
    (165971060901522240, 67941788876402816577138982),
    (994768217796990, 6647073075327662243966017),
    (Fraction(532896351059436225, 16), Fraction(576457310785324883248677823, 64)),
)


def multiply_mod(p, point, scalar):
    result = None
    while scalar:
        if scalar % 2:
            result = add_mod(p, result, point)
        point = add_mod(p, point, point)
        scalar //= 2
    return result


def order_five_row(p):
    def reduce_coordinate(a):
        return a.numerator * pow(a.denominator, -1, p) % p

    half = pow(2, -1, p)
    points = [(reduce_coordinate(x), (reduce_coordinate(y) + half) % p)
              for x, y in RANK_ELEVEN_POINTS]
    assert all((y*y-x**3-(RANK_ELEVEN_CORE*half)**2) % p == 0 for x, y in points)
    # Cubing permutes F_p. The good reduced curve has precisely p+1 points.
    images = [multiply_mod(p, point, (p+1)//5) for point in points]
    generator = next((point for point in images if point is not None), None)
    if generator is None:
        return [0]*len(points)
    logs = {multiply_mod(p, generator, k): k for k in range(5)}
    assert len(logs) == 5 and multiply_mod(p, generator, 5) is None
    return [logs[point] for point in images]


def check_rank_eleven():
    d = RANK_ELEVEN_CORE
    assert d == prod((3, 5, 7, 13, 19, 23, 31, 43, 59, 61, 73, 79, 103, 109, 157, 457))
    assert all(y*y+y == x**3+(d*d-1)//4 for x, y in RANK_ELEVEN_POINTS)
    assert d % 11 and (11+1) % 5  # good reduction at 11 rules out rational 5-torsion
    pivots = {}
    primes = []
    for p in range(29, 5000, 30):
        if d % p == 0 or any(p % k == 0 for k in range(2, isqrt(p)+1)):
            continue
        row = order_five_row(p)
        for i, entry in enumerate(row):
            if not entry:
                continue
            if i not in pivots:
                inverse = pow(entry, -1, 5)
                pivots[i] = [v*inverse % 5 for v in row]
                primes.append(p)
                break
            row[:] = [(v-entry*w) % 5 for v, w in zip(row, pivots[i])]
        if len(pivots) == len(RANK_ELEVEN_POINTS):
            break
    assert len(pivots) == 11
    return primes


if __name__ == "__main__":
    print(f"Three distinct heights on three directions of one rational plane at n = {check_three_directions()}.")
    count, last, excess = check_translated_line()
    print(f"Core 19: {count} heights on the entire translated line, certified through |j| <= {last}.")
    print(f"Product divided by lcm in the 25-point signed interval: {excess}.")
    print("At T+11G, prime 3169 has order 1057 and the full-plane determinant bound is below 82.")
    print("Independent rows modulo 5 on the rank-eleven curve:", check_rank_eleven())

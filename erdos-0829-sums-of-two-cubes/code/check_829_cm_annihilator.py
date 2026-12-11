"""Check joint prime tests and CM annihilator identities on cubic twists."""

from math import gcd, isqrt, lcm

from check_829_rank_two_prime_minima import (
    BASES, add as add_rational, fermat, height_bounds, linear_bounds, multiples,
)


def check_cover():
    d = 114589
    points = [(719, 1656, 35), (3, 340, 7), (467, 658, 15)]
    for a, b, q in points:
        assert a**3 + b**3 == d*q**3 and gcd(a, b) == 1 and 105 % q == 0
    assert height_bounds(points[0])[0] > max(height_bounds(p)[1] for p in points[1:])
    # The uniform height intervals give q(W) <= 35*sqrt(3)/2^(1/3) < 49.
    assert 27*35**6 < 4*49**6
    at_seven = []
    for q in range(7, 49, 7):
        n = d*q**3
        s = 1
        while s**3 <= 4*n:
            if n % s == 0:
                disc = 4*(n//s) - s*s
                z = isqrt(disc//3)
                if 3*z*z == disc and (s-z) % 2 == 0 and gcd((s-z)//2, (s+z)//2) == 1:
                    at_seven.append(((s-z)//2, (s+z)//2, q))
            s += 1
    assert at_seven == [points[1], points[0]]
    residues = [(a*pow(b, -1, 343) % 343, b*pow(a, -1, 343) % 343)
                for a, b, _ in at_seven]
    assert residues == [(342, 342), (325, 19)]
    assert {z for z in range(343) if (z**3+1) % 343 == 0} == {19, 325, 342}


def add(p, a, b):
    if a is None:
        return b
    if b is None:
        return a
    x, y = a
    u, v = b
    if x == u:
        if (y+v) % p == 0:
            return None
        slope = 3*x*x*pow(2*y, -1, p) % p
    else:
        slope = (v-y)*pow(u-x, -1, p) % p
    z = (slope*slope-x-u) % p
    return z, (slope*(x-z)-y) % p


def check_planar_indices():
    d = 37
    a, b = (fermat(d, entry) for entry in BASES[d])
    aa, bb = multiples(d, a, 7), multiples(d, b, 8)
    intervals = [height_bounds(w, 4) for w in (a, b, add_rational(d, a, b))]

    def vector(x, y):
        return add_rational(d, aa[x], bb[y])

    def bounds(x, y):
        return linear_bounds((x*x-x*y, y*y-x*y, x*y), intervals)

    target, complement = (7, -3), (-2, 1)
    assert target[0]*complement[1] - target[1]*complement[0] == 1
    u, v, q = vector(*target)
    assert min(u, v) > 0 and gcd(u, v) == 1 and u**3+v**3 == d*q**3
    lower, upper = bounds(*target)
    x, y, z = vector(*complement)
    for p, order, cm_order, omega, witness in (
        (241, 38, 76, 15, (6, -8)), (313, 28, 112, 98, (0, 4)),
    ):
        assert all(p % k for k in range(2, isqrt(p)+1)) and p % 3 == 1
        assert q % p == 0 and vector(*witness)[2] % p == 0
        assert bounds(*witness)[1] < lower
        # Translate y^2-dy=x^3 to short Weierstrass form before adding.
        image = (-x*y*pow(z, -2, p) % p, (x**3*pow(z, -3, p)-d*pow(2, -1, p)) % p)
        assert (omega*omega+omega+1) % p == 0
        line = {None}
        multiple = image
        while multiple not in line:
            line.add(multiple)
            multiple = add(p, multiple, image)
        assert multiple is None and len(line) == order
        rotation = (omega*image[0] % p, image[1])
        multiple = rotation
        coset_order = 1
        while multiple not in line:
            multiple = add(p, multiple, rotation)
            coset_order += 1
        assert order*coset_order == cm_order

    (la, ua), (lb, ub), (ls, us) = intervals
    cross = max(abs(ls-ua-ub), abs(us-la-lb))
    det4 = 4*la*lb-cross**2
    assert det4 == 16024177664 and upper == 3266240
    assert lcm(38, 28) == 532 and 52**2*det4 > 4*upper**2


def check_cm_multiples():
    first, second = (1, 12, 1), (9, 10, 1)
    assert all(x**3+y**3 == 1729 for x, y, _ in (first, second))
    (la, ua), (lb, ub), (ls, us) = [
        height_bounds(point, 3) for point in (first, second, add_rational(1729, first, second))
    ]
    cross = max(abs(ls-ua-ub), abs(us-la-lb))
    assert 4*la*lb-cross**2 > 0
    assert ua < lb
    p = 37
    half = 1729*pow(2, -1, p) % p
    for left, right, omega in ((first, second, 10), (second, first, 26)):
        x, y, _ = left
        u, v, _ = right
        assert (omega*omega+omega+1) % p == 0
        image = (-x*y % p, (x**3-half) % p)
        rotated = (-omega*u*v % p, (u**3-half) % p)
        assert add(p, image, rotated) is None
    for p, omega in ((151, 118), (193, 108)):
        assert all(p % k for k in range(2, isqrt(p)+1)) and 1729 % p
        assert (omega*omega+omega+1) % p == 0
        for point, k in ((first, 5), (second, 7)):
            x, y, _ = point
            image = (-x*y % p, (x**3-1729*pow(2, -1, p)) % p)
            rotated = (omega*image[0] % p, image[1])
            multiple = None
            for _ in range(k):
                multiple = add(p, multiple, image)
            if point == first:
                assert add(p, multiple, add(p, rotated, rotated)) is None
            else:
                assert multiple == rotated
    points = multiples(1729, first, 30)
    positive_divisors = [j for j in range(1, 31) if 30 % j == 0 and min(points[j]) > 0]
    assert positive_divisors == [1, 10, 30]
    for j in positive_divisors:
        assert points[30][2] % points[j][2] == 0
        assert multiples(1729, points[j], 30//j)[30//j] == points[30]

    # At 271 the rational order-five line generates the full inert CM module.
    p, omega = 271, 28
    x, y, _ = first
    image = (-x*y % p, (x**3-1729*pow(2, -1, p)) % p)
    assert (omega*omega+omega+1) % p == 0 and image == (259, 85)
    multiple = image
    for expected in (image, (106, 87), (106, 184), (259, 186)):
        assert multiple == expected
        multiple = add(p, multiple, image)
    assert multiple is None and omega*image[0] % p == 206


def check_three_reductions():
    d, p, m = 19, 13, 131009970
    a, b = (fermat(d, entry) for entry in BASES[d])
    aa, bb = multiples(d, a, 2), multiples(d, b, 5)
    rows = [((-2, -5), (191021, 214203, 95978)), ((0, 2), (92, 33, 35)),
            ((1, 2), (1, 8, 3))]
    intervals = []
    for (i, j), point in rows:
        assert add_rational(d, aa[i], bb[j]) == point
        x, y, q = point
        assert x**3+y**3 == d*q**3 and gcd(x, y) == 1 and m % q == 0 and q % p
        image = (-x*y*pow(q, -2, p) % p, x**3*pow(q, -3, p) % p)
        assert image == (2, 1)
        intervals.append(height_bounds(point, 3))
    fourth = (3, 5, 2)
    intervals.append(height_bounds(fourth, 3))
    intervals.sort()
    assert all(left[1] < right[0] for left, right in zip(intervals, intervals[1:]))
    (i, j), (u, v), (s, t) = [coefficients for coefficients, _ in rows]
    assert (u-i)*(t-j) - (v-j)*(s-i) == -7
    assert lcm(p, *(point[2] for _, point in rows)) == m

    n = d*m**3
    divisors = [1]
    for prime, exponent in factors(n):
        divisors = [s*prime**a for s in divisors for a in range(exponent+1)]
    found = set()
    for s in divisors:
        if not n <= s**3 <= 4*n:
            continue
        discriminant = 4*(n//s)-s*s
        difference = isqrt(discriminant//3)
        if 3*difference**2 == discriminant and (s-difference) % 2 == 0:
            left, right = (s-difference)//2, (s+difference)//2
            common = gcd(left, right)
            found.add((left//common, right//common, m//common))
    expected = {(min(x, y), max(x, y), q) for _, (x, y, q) in rows}
    assert len(divisors) == 32768 and found == expected | {fourth}


def factors(n):
    for ell in range(2, isqrt(n)+1):
        if ell*ell > n:
            break
        if n % ell == 0:
            e = 0
            while n % ell == 0:
                n //= ell
                e += 1
            yield ell, e
    if n > 1:
        yield n, 1


def check_taxicab_roots():
    d = 82652823799
    target = (107839, 362753, 84)
    u, v, q = target
    n = d*q**3
    assert n == 48988659276962496 == u**3 + v**3
    assert gcd(u, v) == 1 and all(e == 1 for _, e in factors(d))
    earlier = [(1847, 17417, 4), (16537, 23711, 6), (51323, 85738, 21),
               (-24328, 25525, 3), (2636, 4007, 1)]
    lower, _ = height_bounds(target)
    oriented = []
    for a, b, w in earlier:
        assert a**3+b**3 == d*w**3 and gcd(a, b) == 1 and q % w == 0
        assert height_bounds((a, b, w))[1] < lower
        oriented.extend([(a, b, w), (b, a, w)])
    for p, e in factors(n):
        modulus = p**e
        assert any(d*w**3 % modulus == 0 and (u*b-v*a) % modulus == 0
                   for a, b, w in oriented)
    for p, e in factors(q):
        assert any(a > 0 and b > 0 and w % (p**e) == 0 and (u*b-v*a) % (p**(3*e)) == 0
                   for a, b, w in oriented)

    # Signed competitors have denominator <116. The two tests force 12 to divide it.
    assert 27*q**6 < 4*116**6
    assert (u*pow(v, -1, 64) % 64, u*pow(v, -1, 27) % 27) == (63, 17)
    passing = []
    for w in range(12, 116, 12):
        rhs = d*w**3
        divisors = [1]
        for p, e in factors(rhs):
            divisors = [s*p**j for s in divisors for j in range(e+1)]
        for s in divisors:
            if s**3 > 4*rhs:
                continue
            disc = 4*(rhs//s)-s*s
            z = isqrt(disc//3)
            if 3*z*z != disc or (s-z) % 2:
                continue
            a, b = (s-z)//2, (s+z)//2
            if gcd(a, b) == 1:
                passing.extend((x, y, w) for x, y in ((a, b), (b, a))
                               if (u*y-v*x) % (64*27) == 0)
    assert passing == [target]


def split_generator(ell):
    for b in range(1, isqrt(4*ell//3)+1):
        disc = 4*ell - 3*b*b
        t = isqrt(disc)
        if t*t == disc and (t+b) % 2 == 0:
            return (t+b)//2, b
    raise AssertionError(ell)


def divide(z, lam, norm):
    x, y = z
    a, b = lam
    u, v = x*(a-b) + y*b, y*a - x*b
    assert u % norm == v % norm == 0
    return u//norm, v//norm


def check_reduction(p):
    d = 1729
    half = d*pow(2, -1, p) % p
    a = (-12 % p, (1-half) % p)  # Isogeny image of (1,12), with y translated.
    omega = next(w for w in range(2, p) if (w*w+w+1) % p == 0)
    omega_a = (omega*a[0] % p, a[1])
    line = {None: 0}
    pt = a
    while pt not in line:
        line[pt] = len(line)
        pt = add(p, pt, a)
    j = len(line)
    assert pt is None
    pt, t = omega_a, 1
    while pt not in line:
        pt = add(p, pt, omega_a)
        t += 1
    c = line[pt]  # t*omega*A = c*A.

    def kills(x, y):
        return y % t == 0 and (x + c*(y//t)) % j == 0

    # Reconstruct the Frobenius from its trace, norm, and zero differential.
    squares = {i*i % p for i in range(1, p)}
    order = 1
    for x in range(p):
        rhs = (x**3 + half*half) % p
        order += 1 if rhs == 0 else 2*int(rhs in squares)
    trace = p+1-order
    s = isqrt((4*p-trace*trace)//3)
    assert 3*s*s == 4*p-trace*trace and (trace+s) % 2 == 0
    frobenius = [((trace+y)//2, y) for y in (s, -s) if ((trace+y)//2+y*omega) % p == 0]
    assert len(frobenius) == 1
    x, y = frobenius[0]
    assert kills(x-1, y)

    # Reconstruct the deficiency ideal's norm from its individual prime factors.
    deficiency = 1
    for ell, e in factors(j):
        if ell % 3 == 2:
            continue
        if ell == 3:
            primes_above, e = [(1, -1)], 1
        else:
            u, v = split_generator(ell)
            primes_above = [(u, v), (u-v, -v)]
        for lam in primes_above:
            z = (j, 0)
            for _ in range(e):
                z = divide(z, lam, ell)
                if kills(*z):
                    deficiency *= ell
    assert j*t*deficiency == j*j
    return deficiency


if __name__ == "__main__":
    check_cover()
    check_taxicab_roots()
    check_planar_indices()
    check_cm_multiples()
    check_three_reductions()
    primes = [p for p in range(7, 5000, 3) if 1729 % p and all(p%i for i in range(2, isqrt(p)+1))]
    deficiencies = [check_reduction(p) for p in primes]
    print("Both joint prime tests checked. At", len(primes), "good split primes,",
          sum(v > 1 for v in deficiencies), "annihilator deficiencies exceeded one.")
    print("On the core 37, indices 38 and 28 have joint index 532 above the height cutoff 52.")
    print("On the core 1729, CM scalars of norms 19 and 57 kill the two integral points"
          " at the same places over 151 and 193.")
    print("On the core 19, all four heights were checked. Three share a nonzero reduction at 13.")

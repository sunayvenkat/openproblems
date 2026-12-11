"""Exact checks for the division-by-three map and the signed primitive norm product."""

from fractions import Fraction
from math import gcd, isqrt, lcm

from check_829_cm_annihilator import factors
from check_829_rank_two_prime_minima import BASES, add, fermat, height_bounds, multiples, remove_shared_primes


def check_isogeny():
    count = 0
    for p in (7, 13, 19, 31, 37, 43, 61, 67, 73, 79, 97, 103):
        omega = next(w for w in range(2, p) if (w*w+w+1) % p == 0)
        for u in range(p):
            for v in range(p):
                if (u**3+v**3-1) % p:
                    continue
                # The chord goes through (u,v) and -g(u,v) = (omega*v,omega*u).
                a, b = omega*v % p, omega*u % p
                if (u, v) == (a, b):
                    continue
                left = (u*u*a+v*v*b-1) % p
                right = (u*a*a+v*b*b-1) % p
                x, y = (right*v-left*b) % p, (right*u-left*a) % p
                if x == y == 0:
                    continue
                assert (x*(omega*v**3-u**3)-y*(omega*u**3-v**3)) % p == 0
                assert (omega*(x+omega*omega*y)*v**3-(x+omega*y)*u**3) % p == 0
                count += 1
    return count


def check_primitive_products(d, generator, limit):
    points = multiples(d, generator, limit)
    norms = {}
    for j in range(1, limit+1):
        u, v, q = points[j]
        assert u**3+v**3 == d*q**3
        norms[j] = u*u-u*v+v*v
    for j in range(1, limit//3+1):
        u, v, _ = points[j]
        sextic = u**6+u**3*v**3+v**6
        if (u-v) % 3 == 0:
            assert sextic % 3 == 0 and sextic % 9 != 0
            sextic //= 3
            assert norms[3*j] == sextic**3
        else:
            assert norms[3*j] == 3*sextic**3
        assert points[3*j][2] % sextic == 0
    mixed = 0
    for j in range(2, limit+1):
        primes = [p for p, _ in factors(j)]
        mobius_terms = [(1, 1)]
        for p in primes:
            if p != 3:
                mobius_terms += [(p*b, -sign) for b, sign in mobius_terms]
        norm_product = Fraction(1)
        for b, sign in mobius_terms:
            norm_product *= Fraction(norms[j//b])**sign
        assert norm_product.denominator == 1

        # Keep the full norm valuation at each new good prime, without factoring it.
        new_norm = remove_shared_primes(norms[j], 3*d)
        for p in primes:
            new_norm = remove_shared_primes(new_norm, points[j//p][2])
        surplus, remainder = divmod(norm_product.numerator, new_norm)
        assert remainder == 0
        for p, exponent in factors(surplus):
            assert (p == 3 and exponent == 1) or (p != 3 and p in primes and exponent == 3)
        u, v, _ = points[j]
        mixed += u*v < 0
    return mixed


def curve_order(p, d):
    cube_counts = [0] * p
    for x in range(p):
        cube_counts[pow(x, 3, p)] += 1
    return 3 + sum(count * cube_counts[(d - z) % p] for z, count in enumerate(cube_counts))


def check_division_primes(groups, limit, prime_limit):
    primes = [p for p in range(5, prime_limit + 1, 2)
              if all(p % i for i in range(2, isqrt(p) + 1))]
    orders = {}
    counts = {2: 0, 3: 0}
    for d, generator in groups:
        points = multiples(d, generator, limit)
        for j in range(3, limit + 1):
            u, v, q = points[j]
            for ell, exponent in factors(j):
                if ell == 3:
                    form = u*u-u*v+v*v
                    core = 1
                    group_divisor = 3**(2*exponent+1)
                    modulus = 3**(exponent+1)
                elif ell == 2 and exponent >= 2:
                    x, y, _ = points[j//4]
                    f, g = y*(2*x**3+y**3), -x*(x**3+2*y**3)
                    form = f*f+f*g+g*g
                    c, e, _ = points[j//2]
                    assert form == gcd(f, g)**2 * (c*c+c*e+e*e)
                    core = 2
                    modulus = 2**exponent
                    group_divisor = modulus**2
                else:
                    continue
                for p in primes:
                    if form % p:
                        continue
                    assert p % 3 == 1 and q % p == 0 and d % p and (u*u-u*v+v*v) % p == 0
                    reduced_q, reduced_form = q, form
                    while reduced_q % p == 0:
                        reduced_q //= p
                        reduced_form, remainder = divmod(reduced_form, p**3 if ell == 3 else p)
                        assert remainder == 0
                    assert reduced_form % p
                    assert pow(d * pow(core, -1, p), (p-1)//3, p) == 1
                    assert (p-1) % modulus == 0 and p+1+isqrt(4*p) >= group_divisor
                    if (p, core) not in orders:
                        orders[p, core] = curve_order(p, core)
                    assert orders[p, core] % group_divisor == 0
                    counts[ell] += 1
    return counts


def check_small_numerators():
    checked = 0
    exceptions = []
    for u in range(-14, 15):
        for v in range(u, 15):
            total = u**3 + v**3
            if total <= 0 or gcd(u, v) != 1:
                continue
            d, q = 1, 1
            for p, exponent in factors(total):
                d *= p**(exponent % 3)
                q *= p**(exponent // 3)
            if d in (1, 2):
                continue
            points = multiples(d, (u, v, q), 15)
            earlier_numerators = Fraction(12*d*q, u+v).numerator
            for j in range(2, 16):
                x, y, den = points[j]
                new_norm = remove_shared_primes(x*x-x*y+y*y, 3*d)
                for ell, _ in factors(j):
                    new_norm = remove_shared_primes(new_norm, points[j//ell][2])
                numerator = Fraction(12*d*den, x+y).numerator
                assert gcd(new_norm, earlier_numerators) == 1
                assert remove_shared_primes(new_norm, numerator) == 1
                if new_norm == 1:
                    exceptions.append((d, u, v, j, earlier_numerators, numerator))
                earlier_numerators *= numerator
                checked += 1
    assert exceptions == [(7, -1, 2, 2, 84, 28)]
    return checked


def check_generator_reductions():
    a, b = (fermat(37, point) for point in BASES[37])
    b_multiples = multiples(37, b, 3)
    expected = (
        ((4, -3, 1), (241757, 333667, 111492), (1, 15, 0), 4040, (12, 7)),
        ((-61, 69, 14), (19082911685529259, 49051281534447149, 15003720933583914),
         (14, 8, 0), 2820, (8, 11)),
    )
    denominators = []
    roots = []
    for index, (generator, triple, residues, root, reduction) in enumerate(expected, start=1):
        assert add(37, a, b_multiples[-index]) == generator
        x, y, den = generator
        assert (-x*y*pow(den, -2, 19) % 19, x**3*pow(den, -3, 19) % 19) == reduction
        points = multiples(37, generator, 3)
        assert points[3] == triple
        assert tuple(points[i][2] % 19 for i in range(1, 4)) == residues
        u, v, q = triple
        assert u**3 + v**3 == 37*q**3 and 0 < u < v and gcd(u, v) == 1
        assert q % 19**2 and (u*u - u*v + v*v) % 19 == 0
        assert u * pow(v, -1, 19**3) % 19**3 == root
        denominators.append(q)
        roots.append(root)
    assert roots[0] * roots[1] % 19**3 == 1
    assert lcm(*denominators) == 4891213024348355964

    h_first, h_b, h_sum = (height_bounds(g, 3) for g in ((4, -3, 1), b, a))
    cross = max(abs(h_sum[0] - h_first[1] - h_b[1]), abs(h_sum[1] - h_first[0] - h_b[0]))
    assert cross <= 20416 < h_first[0] and h_first[1] < h_b[0]

    first = add(37, a, b)
    second = add(37, multiples(37, a, 4)[4], b_multiples[-3])
    for generator, depth in ((first, 3), (second, 2)):
        x, y, den = generator
        assert (-x*y*pow(den, -2, 7) % 7, x**3*pow(den, -3, 7) % 7) == (5, 1)
        doubled_den = add(37, generator, generator)[2]
        assert doubled_den % 7**depth == 0 and doubled_den % 7**(depth + 1)
    difference = add(37, second, (first[1], first[0], first[2]))
    assert difference[2] == 5318607 and difference[2] % 49 == 0 and difference[2] % 343


if __name__ == "__main__":
    check_generator_reductions()
    anchor = (9, 10, 1)
    translate = add(1729, anchor, multiples(1729, (1, 12, 1), 3)[3])
    assert translate == (1824341643, 1354057226, 170398403)
    for u, v, q in (anchor, translate):
        assert q % 13 and (u*pow(v, -1, 13)) % 13 == 10
        assert (u*u-u*v+v*v) % 13 == 0 and (u*u-u*v+v*v) % 169 != 0
    groups = [(d, fermat(d, generator)) for d, basis in BASES.items() for generator in basis]
    groups.extend([(1729, (1, 12, 1)), (82652823799, (107839, 362753, 84))])
    limit = 30
    mixed = sum(check_primitive_products(d, generator, limit) for d, generator in groups)
    checked = check_division_primes(groups + [(9, (1, 2, 1))], limit, 10000)
    print(f"{check_isogeny()} isogeny chords, {len(groups)*(limit//3)} tripling identities,"
          f" and {len(groups)*(limit-1)} primitive products passed, including {mixed} mixed-sign multiples.")
    print(f"Fixed-curve order tests passed at {checked[3]} tripling and {checked[2]} quadrupling"
          " prime incidences below 10000.")
    print(f"{check_small_numerators()} signed numerator comparisons passed; the only exception"
          " was index two on the core 7 (numerators 84 and 28).")
    print("The prime 19 first occurs at index three on both independent lines on the core 37.")
    print("A shared reduction at 7 gives exact depth two on the generator difference.")

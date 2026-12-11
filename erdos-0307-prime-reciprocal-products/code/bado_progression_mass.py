"""Verify reciprocal-mass bounds and near matches on the 335 saved progressions."""

import json
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path

from flint import arb, ctx, fmpz_mat

from bado_42_66 import pair_products
from cardinality_congruences import tail_class
from check_witness import is_prime, witness_identities
from size69_replacements import three_replacements
from test_size61_progressions import mass, prime_table


RESULTS = Path(__file__).resolve().parents[1] / "results"


def mass_bounds(records):
    primes = prime_table(100_000)
    small = [p for p in primes if p <= 73]
    odd_example = primes[1:1414]
    assert len(odd_example) == 1413 and sum(2**64 // p for p in odd_example) > 2**65
    gaps = {}
    for core, row in records.items():
        d = prod(core)
        u = sum(d // p for p in core)
        fixed = [p for p in small if p not in core]
        f = prod(fixed)
        b = int(row["residue_mod_8_times_modulus_squared"])
        assert len(fixed) == 17 and int(row["modulus"]) == f > u
        assert gcd(b, 8*f*f) == 1 and (d + u*b) % f == 0
        assert gcd((d + u*b) // f, f) == gcd(d*u, f) == 1
        gaps[core] = Fraction(d, u) - mass(fixed)
    low, high = min(gaps, key=gaps.get), max(gaps, key=gaps.get)
    assert len(gaps) == 335 and low == (2, 3, 7, 41) and high == (2, 59, 61, 71)
    assert Fraction(2434, 10000) < gaps[low] <= gaps[high] < Fraction(6176, 10000)
    with ctx.workprec(128):
        for core, s, bound in [(low, 1600, -76), (high, 28000, -1548)]:
            threshold = gaps[core] - Fraction(1, 1000)
            log_bound = -arb(s * threshold.numerator) / threshold.denominator + arb(4*s) / 100_000
            for p in primes:
                if p > 73:
                    probability = arb(p - 1) / (p*(p - 1) - 1)
                    log_bound += (probability * (arb(s) / p).expm1()).log1p()
            exponent = log_bound / arb(10).log()
            assert exponent < bound
            print(f"Core {core}, log10 upper bound {exponent}.")


def two_prime_product_bounds(k, t, square):
    first = t // k + 1
    upper = first * (t * first + square) // (k * first - t)
    return upper, square * pow(k, -1, t) % t


def excludes_box(modulus, c1, c2, offset, box):
    """Certify that z = c1*x+c2*y+offset mod modulus misses an integer box."""
    widths = [max(1, hi-lo) for lo,hi in box]
    basis = fmpz_mat([[modulus*widths[0], 0, 0], [0, modulus*widths[1], 0],
                      [-(c1%modulus)*widths[0], -(c2%modulus)*widths[1], widths[2]]])
    for row in basis.lll().tolist():
        assert all(v%w==0 for v,w in zip(row,widths))
        normal = [int(v)//w for v,w in zip(row,widths)]
        x,y,z = normal
        assert (x+z*c1)%modulus==0 and (y+z*c2)%modulus==0
        low = sum(min(v*l,v*h) for v,(l,h) in zip(normal,box))-z*offset
        high = sum(max(v*l,v*h) for v,(l,h) in zip(normal,box))-z*offset
        if -(-low//modulus) > high//modulus:
            return True
    return False


def all_two_pair_extensions(a, b, db, common):
    gap = a-db
    h = b*gap
    alpha, beta = Fraction(b,gap), Fraction(a*db,h)
    shift, t0, constant = int(beta), int(alpha), Fraction(a*a,gap*gap)
    bound_r = (1+2*Fraction(a,b)**2)/(1/alpha-Fraction(1,t0+1))
    limit = int(bound_r)-shift
    assert bound_r<10**234
    k0 = h*(shift+1)-a*db
    assert 2*b*(b*(shift+1)+a) < 10**235*k0
    assert (a*10**234)**2 < 10**588*k0
    min_s = b*common
    assert (b*10**295)**2 + a*10**234*(db*10**295+b) < min_s*h

    prime = b//common
    theta = -(gap//common)*pow(a*db,-1,prime)%prime
    split = 10**47
    assert excludes_box(prime,2*theta*shift,theta,theta*shift**2,
                        ((1,split),(1,split**2),(1,10**100)))
    # A real point on the same congruence checks the offset and closed endpoints.
    residue = theta*(shift+7)**2%prime
    assert not excludes_box(prime,2*theta*shift,theta,theta*shift**2,
                            ((7,7),(49,49),(residue,residue)))

    f, e = b*b-h*t0, a*db-h*shift
    c = a*b+b*b*shift+a*db*t0-h*shift*t0
    first = 1
    tested = empty = 0
    while first<=limit:
        last = min(limit,2*first-1,split if first<=split else limit)
        low = max(1,int(alpha+constant/(shift+last-beta))-t0)
        high = int(alpha+(constant+1)/(shift+first-beta))-t0
        if low<=high:
            t, r = t0+high, shift+last
            lower_s = min_s*10**100-10**234 if first<=split else min_s
            max_k = ((b*t)**2+a*r*(db*t+b))//lower_s
            assert max_k<h
            if max_k>=1:
                assert excludes_box(h,-f,-e,-c,((first,last),(low,high),(1,max_k))), (first,last)
                tested += 1
            else:
                empty += 1
        else:
            empty += 1
        first = last+1
    assert tested==777
    print(f"Two new primes per side excluded at every height in {tested} certified boxes "
          f"and {empty} empty intervals.")


def three_and_two_limits(a, b, db):
    """Bound the first two of three new primes on the five-prime side."""
    gap = a - db
    h = b * gap
    alpha, beta = Fraction(b, gap), Fraction(a * db, h)
    constant = Fraction(a*a, gap*gap)
    m, n = int(beta), int(alpha)
    ratio_squared = Fraction(a, b)**2
    bound_r = (1 + 3*ratio_squared) / (1/alpha - Fraction(1, n+1))
    assert bound_r < 131 * 10**232

    f, e = b*b - h*n, a*db - h*m
    offset = a*b + b*b*m + a*db*n - h*m*n
    first, limit = 1, int(bound_r) - m
    excluded = empty = 0
    while first <= limit:
        last = min(2*first - 1, limit)
        max_t = int(alpha + constant/(m+first-beta)) + 1
        max_k = int((1 + 2*ratio_squared) * b*(b*(m+last)+a) * max_t / 10**715)
        assert 0 < max_k < h
        low = max(1, int(alpha + constant/(m+last-beta)) - n)
        high = int(alpha + (constant + Fraction(max_k, h))/(m+first-beta)) - n
        if low > high:
            empty += 1
        else:
            assert excludes_box(h, -f, -e, -offset, ((first, last), (low, high), (1, max_k)))
            excluded += 1
        first = last + 1
    assert (excluded, empty) == (776, 2)
    print("Three plus two: r < 1.31e234 and s < 1e715 in the 74-prime extension.")


def near_match_extensions(a, b, db, largest_partner_prime):
    gap = a - db
    common = gcd(b, gap)
    assert common == b // largest_partner_prime and gcd(a*a, gap) == 390**2
    assert b * common > 990 * 10**723
    first = a*db // (b*gap) + 1
    assert first > 397 * 10**114 and b // gap > 490 * 10**114
    smallest_q = b // gap + 1
    residual = Fraction(gap, b) - Fraction(1, smallest_q)
    assert (1 + 2 * Fraction(a,b)**2) / residual < 10**234
    checked = 0
    for r in range(first, first + 65_536):
        if gcd(r, a*b) > 1:
            continue
        d, dd = a*r, b*r+a
        upper, residue = two_prime_product_bounds(b*d-db*dd, b*dd, d*d)
        assert upper < residue, (r, upper, residue)
        checked += 1
    assert checked == 6394
    print("Two primes added to each side: first 65,536 possible integers for r excluded, "
          "including 6,394 coprime values.")
    all_two_pair_extensions(a, b, db, common)
    three_and_two_limits(a, b, db)


def near_matches(records):
    rows = json.loads((RESULTS / "size69-near-matches.json").read_text())
    core = (2, 3, 5, 13)
    d, u = prod(core), sum(prod(core) // p for p in core)
    base = [p for p in prime_table(283) if p not in core]
    base += [673, 47791, 318057683, 16293364496580371, 5724633556188872644412482652477]
    f = prod(base)
    k, t = d*f - u*sum(f // p for p in base), u*f
    bound, residue = two_prime_product_bounds(k, t, d*d)
    assert (10**6 * bound // t, 10**6 * residue // t) == (87118, 239297)
    assert 0 < bound < residue < t
    assert len(rows) == 2
    record = records[core]
    modulus = 8 * int(record["modulus"])**2
    for row, sign, offset, periods in zip(rows, (-1, 1), (617, -163), (9110, 10229)):
        p, q = tuple(map(int, row["p"])), list(map(int, row["q"]))
        x, y, v = p[-1], q[-2], q[-1]
        assert p[:-1] == core and q[:-2] == base and len(q) == 64
        assert base[-1] < y < v < x and y == t // k + offset
        assert (len(str(x)), len(str(v))) == (486, 251)
        lift_modulus = d*d*f*y
        assert ((k*y - t)*v - u*f*y - d*d) % lift_modulus == 0
        assert (f*y*v - d - 5*u) % (8*u) == 0
        period = lift_modulus * (8*u // gcd(lift_modulus, 8*u))
        assert v // period == periods
        assert x % modulus == int(record["residue_mod_8_times_modulus_squared"])
        assert tail_class(core, len(q)) == (x % 8, 8)
        (first, e), (second, m) = witness_identities(p, q)
        assert first == e and second != m
        divisor, small_side_products = (73_124_693, 23) if sign < 0 else (1021, 47)
        assert is_prime(divisor) and second % divisor == 0
        assert second // divisor % divisor != e % divisor
        assert three_replacements(q, p) == (10_080, 252)
        assert three_replacements(p, q) == (640, small_side_products)
        delta = first * second - e * m
        error = mass(p) * mass(q) - 1
        assert error == Fraction(delta, e*m) and 0 < sign*error < Fraction(3, 10**117)
        assert delta % (d*f*y)**2 == 0 and delta % x != 0 and delta % (v*v) != 0
        print(f"69 primes, product minus 1 approximately {float(error):+.8e}, exact rejection.")
        if error < 0:
            near_match_extensions(m, e, second, v)
    print("No pair of final integers can complete the common 62-prime partner prefix.")


def greedy_endings(cores):
    small = prime_table(73)
    singles = pairs = divisions = products = 0
    for core in cores:
        d = prod(core)
        u = sum(d // p for p in core)
        fixed = [p for p in small if p not in core]
        f = prod(fixed)
        k, t = d*f - u*sum(f // p for p in fixed), u*f
        size, last = len(fixed), 73
        while k * 10**65 >= t:
            first = max(last + 1, t // k + 1)
            if size % 2:
                singles += 1
                value, remainder = divmod(t + d*d, k)
                assert remainder or value <= last, (core, value)
            else:
                pairs += 1
                if k*first*first <= 2*t*first + d*d:
                    bound = first * (t*first + d*d) // (k*first - t)
                    residue = d*d * pow(k, -1, t) % t
                    count = (bound - residue) // t + 1
                    split = first + isqrt(count)
                    for y in range(first, split):
                        divisions += 1
                        z, remainder = divmod(t*y + d*d, k*y - t)
                        assert remainder or z <= y, (core, y, z)
                    for v, total in pair_products(k, t, d*d, split):
                        products += 1
                        disc = total*total - 4*v
                        assert disc < 0 or isqrt(disc)**2 != disc, (core, v, total)
            p = first if first % 2 else first + 1
            while (d*u) % p == 0 or not is_prime(p):
                p += 2
            k, t = p*k - t, p*t
            size, last = size + 1, p
    assert (singles, pairs, divisions, products) == (28109, 27940, 441050, 256998)
    print(f"{singles:,} one-prime endings and {pairs:,} two-prime endings excluded after greedy prefixes.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificates.")
    rows = (RESULTS / "size61-progressions.jsonl").read_text().splitlines()
    records = {tuple(row["core"]): row for row in map(json.loads, rows)}
    mass_bounds(records)
    near_matches(records)
    greedy_endings(records)

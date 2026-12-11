"""Certify exclusions for seven- and eight-prime members of small total size."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod

from check_witness import is_prime
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from size61_progressions import check_partners


def odd_eight(primes, total, lower_mass):
    partner_size = total - 8
    correction = Fraction(1, 10**8)
    assert prod(primes[:partner_size]) > 8 * (10**8)**7
    assert lower_mass + 1 / lower_mass > reciprocal_sum(primes[:total - 1]) + correction
    limit = 1 // (lower_mass - reciprocal_sum(primes[1:7]) - correction)
    pool = [p for p in primes if 3 <= p <= limit]
    high = reciprocal_sum(primes[:total + 1])
    forced = prod(p for p in primes[:total] if high - Fraction(1, p) <= 2)
    stats = Counter()
    for d, u in bounded_partners(pool, 7, lower_mass - correction):
        if gcd(u, forced) > 1:
            stats["forced divisor"] += 1
            continue
        eligible = [p for p in primes if d % p and u % p][:partner_size]
        assert len(eligible) == partner_size
        lower = Fraction(d, u) * (1 - Fraction(d, prod(eligible)))
        if reciprocal_sum(eligible) < lower:
            stats["mass"] += 1
            continue
        gap = lower - reciprocal_sum(eligible[:-2])
        assert gap > 0
        prunes, divisions = check_partners(d, u, lower, 2 // gap, partner_size)
        stats["partner equation"] += 1
        stats["product exclusions"] += prunes
        stats["terminal divisions"] += divisions
    return limit, stats


def five_prime_tables(pool, lower, upper):
    """Index the two unfixed reciprocals modulo the square of the first three primes."""
    for i, p in enumerate(pool[1:-3], 1):
        if Fraction(1, 2) + reciprocal_sum(pool[i:i + 4]) < lower:
            break
        for j in range(i + 1, len(pool) - 2):
            q = pool[j]
            fixed_mass = reciprocal_sum((2, p, q))
            if fixed_mass + reciprocal_sum(pool[j + 1:j + 3]) < lower:
                break
            c, u = fixed_mass.denominator, fixed_mass.numerator
            modulus = c * c
            others = pool[j + 1:]
            inverses = {r: pow(r, -1, modulus) for r in others}
            table = defaultdict(list)
            for r, t in combinations(others, 2):
                mass = fixed_mass + Fraction(1, r) + Fraction(1, t)
                if lower <= mass <= upper:
                    table[(inverses[r] + inverses[t]) % modulus].append((c * r * t, mass.numerator))
            yield c, u, modulus, c * pow(u, -1, modulus) % modulus, table


def seven_with_two_large(primes):
    correction = Fraction(1, 10**9)
    last_two = correction + Fraction(1, 1600)
    low, high = Fraction(926, 1000), Fraction(108, 100)
    assert prod(primes[:54]) > 7 * (10**9)**6
    assert reciprocal_sum(primes[:60]) + correction < min(low + 1 / low, high + 1 / high)
    target = 2 - last_two
    limit = 1 // (target - reciprocal_sum(primes[:58]))
    assert limit == 1574 and primes[-1] >= limit
    pool = [p for p in primes if p <= limit]
    tables = list(five_prime_tables(pool, low - last_two, high))
    assert len(tables) == 10
    bases = splits = integral_products = integral_sums = 0
    for base, derivative in bounded_partners(pool, 59, target):
        bases += 1
        for c, u, modulus, required, table in tables:
            f, remainder = divmod(base, c)
            if remainder:
                continue
            df = (derivative - u * f) // c
            residue = (df * pow(f, -1, modulus) - required) % modulus
            for a, da in table.get(residue, ()):
                b, remainder = divmod(base, a)
                if remainder:
                    continue
                splits += 1
                db = (derivative - da * b) // a
                xy, remainder = divmod(db, a)
                if remainder:
                    continue
                integral_products += 1
                root_sum, remainder = divmod(b - da * xy, a)
                if remainder or root_sum <= 0:
                    continue
                integral_sums += 1
                delta = root_sum**2 - 4 * xy
                if delta >= 0 and isqrt(delta)**2 == delta:
                    raise ArithmeticError(f"Check integer roots for a={a} and b={b}.")
                print(f"Only integral sum and product: a={a}, b={b}, discriminant mod 32={delta % 32}.")
    return bases, splits, integral_products, integral_sums


def seven_without_three(primes):
    minimum = Fraction(926, 1000) - Fraction(1, 10**9)
    assert reciprocal_sum((2, 7, 11, 13, 17, 19)) < minimum
    pool = [p for p in primes if 7 <= p <= 1600]
    required = prod(p for p in primes if p <= 73)
    h58 = reciprocal_sum(primes[:58])
    forced = mass = partners = prunes = divisions = 0
    for a, derivative in bounded_partners(pool, 4, minimum - Fraction(7, 10)):
        d, u = 10 * a, 7 * a + 10 * derivative
        if gcd(u, required) > 1:
            forced += 1
            continue
        eligible = [p for p in primes if d % p and u % p][:54]
        assert len(eligible) == 54
        lower = Fraction(d, u) * (1 - Fraction(d, prod(eligible)))
        if reciprocal_sum(eligible) < lower:
            mass += 1
            continue
        gap = max(lower - reciprocal_sum(eligible[:-2]), lower + Fraction(u, d) - h58)
        assert gap > 0
        products, terminal = check_partners(d, u, lower, 2 // gap, 54)
        partners += 1
        prunes += products
        divisions += terminal
    return forced, mass, partners, prunes, divisions


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    primes = [p for p in range(2, 2000) if is_prime(p)]
    for total, bound, limit, counts in [(61, Fraction(926, 1000), 43, (4, 2, 4, 4, 0)),
                                        (62, Fraction(9074, 10000), 219, (23, 8, 36, 45785, 224583))]:
        reached, stats = odd_eight(primes, total, bound)
        assert reached == limit
        keys = ["forced divisor", "mass", "partner equation", "product exclusions", "terminal divisions"]
        assert tuple(stats[key] for key in keys) == counts
        print(f"Odd eight at size {total}: {dict(stats)}; zero remaining.")
    counts = seven_with_two_large(primes)
    assert counts == (292066, 1545850, 224, 1)
    print(f"Seven-prime member with second largest above 1600: {counts}, zero square discriminants.")
    counts = seven_without_three(primes)
    assert counts == (24249, 13367, 4571, 5974444, 29520363)
    print(f"Seven-prime member omitting 3 with second largest at most 1600: {counts}, zero remaining.")

"""Rule out a second-largest partner prime through 151 at every cardinality."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, prod

from check_witness import is_prime
from size61_five_against_56 import reciprocal_sum
from size61_height import opposite_tails
from size61_large_fourth import bounded_partners


def tail_residue(a, da, f, df):
    """Residue of q modulo a² for a divisor a of d coprime to F'."""
    return f * da * pow(a * f - da * df, -1, a * a) % (a * a)


def possible_splits(small, rough, minimum_product):
    j = prod(small)
    max_missing = isqrt((j * j * (reciprocal_sum(small) + Fraction(1, 2))) // minimum_product)
    assert max_missing == 1176
    for missing in range(1, max_missing + 1):
        if j % missing:
            continue
        f = j // missing
        factors = [p for p in small if f % p == 0]
        df = sum(f // p for p in factors)
        eligible = [p for p in rough if df % p]
        for a in range(1, missing + 1):
            if missing % a or gcd(a, df) > 1:
                continue
            a_factors = [p for p in small if a % p == 0]
            da = sum(a // p for p in a_factors)
            r = tail_residue(a, da, f, df)
            lower = factors[-1] + 1
            q_min = lower + (r - lower) % (a * a)
            cap = df + Fraction(f, q_min)
            product = a
            for n, p in enumerate(eligible):
                if product * p >= cap:
                    break
                product *= p
            else:
                raise ArithmeticError("More eligible primes are needed to bound the count.")
            required = 59 - len(factors) - len(a_factors)
            if n < required:
                continue
            mass = Fraction(da, a) + reciprocal_sum(eligible[:n]) + Fraction(1, q_min)
            if mass * (Fraction(df, f) + Fraction(1, q_min)) < 1:
                continue
            assert a == missing and len(a_factors) == 3 and required == n == 23
            yield a, da, f, df, q_min


def check_penultimate():
    primes = [p for p in range(2, 801) if is_prime(p)]
    small = [p for p in primes if p <= 151]
    rough = [p for p in primes if p > 151]
    cases = list(possible_splits(small, rough, prod(primes[:59])))
    assert [case[0] for case in cases] == [66, 70, 102, 174, 246, 282, 318, 354, 426, 498]
    cutoff = 10**9
    most_rows = 0
    for a, da, f, df, q_min in cases:
        # At least three of the 23 rough primes must be at most 500.
        assert a * 157**2 * 501**21 > df + Fraction(f, q_min)
        hits = Counter()
        for p in rough:
            if p > 500 or df % p == 0:
                continue
            r = tail_residue(p, 1, f, df)
            # q_min already represents the class modulo a².
            lift = (r - q_min) * pow(a * a, -1, p * p) % (p * p)
            first = q_min + a * a * lift
            hits.update(range(first, cutoff + 1, (a * p)**2))
        most_rows = max(most_rows, max(hits.values(), default=0))
    assert most_rows == 1

    minimum = 2 - Fraction(2, cutoff)
    largest = int(1 / (minimum - reciprocal_sum(primes[:58])))
    assert largest == 793
    pool = [p for p in rough if p <= largest]
    count = 0
    for v, dv in bounded_partners(pool, 23, minimum - reciprocal_sum(small)):
        count += 1
        for a, da, f, df, _ in cases:
            assert opposite_tails(a * v, da * v + a * dv, f, df) is None
    assert count == 49_961
    print(f"{len(cases)} splits. Through {cutoff:,}, at most {most_rows} of three required rows hold.")
    print(f"Above {cutoff:,}, {count:,} base sets checked. Zero integral pairs of tails.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    assert tail_residue(2, 1, 5, 1) == 1 and opposite_tails(2, 1, 5, 1) == (3, 1)
    check_penultimate()

"""Test consecutive eligible inner primes in all six d=2 defect branches."""

from collections import Counter
from fractions import Fraction

from flint import fmpz

from cardinality_congruences import jacobi
from check_witness import is_prime
from odd_support_bounds import product_and_derivative
from size61_nine_opposite import farey_successor
from two_prime_members import odd_prime_blocks


def product_below(deficit, count, low, high, residue):
    """Bound the product of all free primes for this interval of first primes."""
    low = max(low, 1 // deficit + 1)
    high = min(high, (count + 1) // deficit)
    if high < low:
        return True
    cap = 1
    gap = deficit
    for used in range(count):
        maximum = (count - used + 1) // gap
        cap *= min(high, maximum) if used == 0 else maximum
        if cap >= residue:
            return False
        if used + 1 < count:
            gap = deficit - Fraction(used + 1, low)
            if gap <= 0:
                # The partial reciprocal sum lies strictly below deficit and has denominator at most cap.
                best = deficit.limit_denominator(cap)
                if best >= deficit:
                    best = -farey_successor(-best, cap)
                gap = deficit - best
    return True


def exclude_range(deficit, count, low, high, residue, modulus, fixed, stats):
    pending = [(low, high)]
    while pending:
        lo, hi = pending.pop()
        if product_below(deficit, count, lo, hi, residue):
            stats["certified intervals"] += 1
        elif lo < hi:
            middle = (lo+hi)//2
            pending.extend(((lo, middle), (middle+1, hi)))
        elif is_prime(lo):
            if fixed:
                raise ArithmeticError(f"Unresolved second free prime {lo}, first {fixed}")
            remaining_deficit = deficit - Fraction(1, lo)
            if remaining_deficit > 0:
                stats["fixed first primes"] += 1
                next_residue = residue * int(pow(fmpz(lo), -1, fmpz(modulus))) % modulus
                exclude_range(remaining_deficit, count - 1, lo + 1, count // remaining_deficit,
                              next_residue, modulus, lo, stats)


def check_prefixes(primes, crossing, defect, free, minimum, classes):
    start = crossing-free
    modulus, derivative = product_and_derivative(primes[:start])
    f, df = modulus, derivative
    assert f > defect*(1 << 96)
    residue = -defect*int(pow(fmpz(derivative), -1, fmpz(modulus))) % modulus
    stats = Counter()
    for n in range(start, crossing):
        if n == crossing-1:
            assert (2*f-df)*(1 << 96) > f
        if n+free >= minimum and (n+free) % 8 in classes:
            stats["prefixes"] += 1
            deficit = Fraction(2*f-df, f)
            lo = max(primes[n], 1//deficit+1)
            exclude_range(deficit, free, lo, (free+1)//deficit, residue, modulus, 0, stats)
        p = primes[n]
        residue = residue*int(pow(fmpz(p), -1, fmpz(modulus))) % modulus
        f, df = f*p, df*p+f
    assert df > 2*f
    return stats


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    primes = [3]
    for _, _, block in odd_prime_blocks(500_000):
        primes.extend(block)
    for n in range(1, 48, 2):
        for c, expected in ((1, 1), (2, 0 if n % 4 == 1 else 2), (4, (n-3) % 8)):
            assert (3-(c+1)*n+2*(1-jacobi(-c, n))) % 8 == expected
        if n % 3 == 2:
            assert jacobi(-3, n) == -1 and (3-4*n+4) % 8 == 3
    for skip_three, crossing, c, free, minimum, classes in (
            (False, 1412, 1, 10, 1417, (1,)),
            (False, 1412, 2, 10, 1416, (0,)),
            (False, 1412, 4, 8, 1414, (0, 2, 4, 6)),
            (True, 40259, 2, 10, 40266, (2,)),
            (True, 40259, 3, 10, 40267, (3,))):
        stats = check_prefixes(primes[int(skip_three):], crossing, c, free, minimum, classes)
        print(f"Defect {c}, least eligible prime {primes[int(skip_three)]}, {free} free: {dict(stats)}",
              flush=True)

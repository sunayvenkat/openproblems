"""Check the 64- and 72-partner-prime cases for two primary pseudoperfect cores."""

from fractions import Fraction
from itertools import accumulate
from math import prod

from check_witness import is_prime
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners


def check_tails(d, size, primes, lower, third, limit):
    u = d - 1
    # Round the available mass up and the required mass down.
    scale = 2**96
    sums = [0, *accumulate((scale + p - 1) // p for p in primes)]
    target = scale * lower.numerator // lower.denominator
    assert primes[-size] > third
    finite_prunes = prefixes = max_last = 0

    def visit(i, left, mass, k, t, large):
        nonlocal finite_prunes, prefixes, max_last
        # k = d*f - u*f' and t = u*f for the selected prefix.
        if left == 2:
            if not large:
                raise ArithmeticError("Finite range has an unresolved two-prime tail")
            prefixes += 1
            y = max(primes[i], t // k + 1)
            upper = (t * y + d * d) // (k * y - t)
            max_last = max(max_last, upper)
            if upper > limit:
                raise ArithmeticError(f"Unresolved largest prime for prefix {t // u}")
            return
        if not large:
            upper = limit**2 * third**(left - 2)
            if upper < t and d * d * pow(k, -1, t) % t > upper:
                finite_prunes += 1
                return
        small_slots = left - 1 if large else left
        last_mass = (scale + limit - 1) // limit if large else 0
        while primes[i] <= third and mass + sums[i + small_slots] - sums[i] + last_mass >= target:
            p = primes[i]
            new_k = k * p - t
            if new_k > 0:
                visit(i + 1, left - 1, mass + sums[i + 1] - sums[i], new_k, t * p, large)
            i += 1

    for large in (False, True):
        visit(0, size, 0, d, u, large)
    return finite_prunes, prefixes, max_last


def check_sector(core, size, limit):
    d = prod(core)
    u = sum(d // p for p in core)
    assert u == d - 1 and all(is_prime(p) for p in core)
    primes = [p for p in range(2, 4001) if is_prime(p) and (d * u) % p]
    # x is larger than every core prime. This first bound forces 21 partner primes.
    assert reciprocal_sum(primes[:20]) < Fraction(d * max(core), d + u * max(core))
    first_mass = reciprocal_sum(primes[:size - 3])
    assert first_mass < Fraction(d, u) * (1 - Fraction(d, prod(primes[:21])))

    lower = Fraction(d, u) * (1 - Fraction(d, prod(primes[:size - 2])))
    last = 1 // (lower - first_mass)
    count = 0
    assert last < primes[-1]
    for e, derivative in bounded_partners([p for p in primes if p <= last], size - 2, lower):
        count += 1
        if u * derivative == d * (e - d):
            raise ArithmeticError(f"Completion for d={d}, e={e}")
    print(f"d={d}, {size - 2} primes: largest at most {last}, {count} sets, zero equalities.")

    lower = Fraction(d, u) * (1 - Fraction(d, prod(primes[:size])))
    third = 3 // (lower - first_mass)
    prunes, prefixes, max_last = check_tails(d, size, primes, lower, third, limit)
    print(f"{size} primes: third largest at most {third}.")
    print(f"Largest at most {limit}: {prunes} prefix congruence exclusions.")
    print(f"Largest above {limit}: {prefixes} two-prime tails, largest bound {max_last}.")
    print(f"At least {size + 2} partner primes, {size + 3 + len(core)} in total.")


if __name__ == "__main__":
    check_sector((2, 3, 7), 64, 10**12)
    check_sector((2, 3, 11, 23, 31, 47059), 72, 10**18)

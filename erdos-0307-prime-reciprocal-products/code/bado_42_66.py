"""Exclude 66 partner primes in Bado's d=42 sector."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import accumulate, takewhile
from math import gcd, isqrt, prod

from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from size61_progressions import eligible_primes


def approximation_gap(k, t, product_cap):
    """Return (delta, b) with |k/t - a/b| minimal for denominators up to the cap."""
    closest = Fraction(k, t).limit_denominator(product_cap)
    return abs(k * closest.denominator - t * closest.numerator), closest.denominator


def pair_products(k, t, d_squared, first):
    """Yield (product, sum) candidates for distinct primes y,r with first <= y < r."""
    y = max(first, t // k + 1)
    if k * y * y > 2 * t * y + d_squared:
        return
    bound = y * (t * y + d_squared) // (k * y - t)
    residue = d_squared * pow(k, -1, t) % t
    for v in range(residue or t, bound + 1, t):
        yield v, (k * v - d_squared) // t


def check_66():
    d, u, size = 42, 41, 66
    a = Fraction(d, u)
    primes = list(takewhile(lambda p: p <= 4000, eligible_primes(d, u)))
    lower = a * (1 - Fraction(d, prod(primes[:size])))
    s61 = reciprocal_sum(primes[:61])
    fifth = 5 // (lower - s61)
    assert fifth < primes[-size]
    scale = 2**64
    sums = [0, *accumulate((scale + p - 1) // p for p in primes)]

    def search(slots, threshold, cutoff, prune):
        def visit(i, n, need, k, t):
            if prune(i, n, need, k, t):
                return
            while primes[i] <= cutoff and sums[i + n] - sums[i] >= need:
                p = primes[i]
                if p * k > t:
                    visit(i + 1, n - 1, need - (sums[i + 1] - sums[i]), p * k - t, p * t)
                i += 1

        visit(0, slots, threshold.numerator * scale // threshold.denominator, d, u)

    # Positive deficits for 62 or 63 primes give the fourth- and third-largest bounds.
    gap62 = Fraction(1, 10**5)
    last = 1 // (a - gap62 - s61)
    for f, derivative in bounded_partners(primes[:bisect_right(primes, last)], 62, a - gap62):
        if u * derivative < d * f:
            gap62 = min(gap62, a - Fraction(derivative, f))
    fourth = 4 // (gap62 - (a - lower))
    gap63 = Fraction(1, 10**12)

    def check_gap63(i, n, need, k, t):
        if n != 1:
            return False
        z = max(primes[i], t // k + 1)
        if (k * z - t) * gap63.denominator <= t * z:
            raise ArithmeticError(f"Unresolved 63-prime deficit after prefix {t // u}")
        return True

    second_of_63 = 2 // (a - gap63 - s61)
    search(63, a - gap63, second_of_63, check_gap63)
    third = 3 // (gap63 - (a - lower))
    assert (fifth, fourth, third) == (2042, 2598770, 3 * 10**12)
    print(f"Ranks five, four and three from the largest: at most {fifth}, {fourth}, {third}.")

    split, low, high = 10**12, 10**20, 10**30
    finite_count = low_count = 0

    def finite(i, n, need, k, t):
        nonlocal finite_count
        cap = split**4 * fifth**(n - 4)
        if cap < t and d * d * pow(k, -1, t) % t > cap:
            finite_count += 1
            return True
        if n == 4:
            raise ArithmeticError(f"Unresolved bounded tail for prefix {t // u}")
        return False

    search(size, lower, fifth, finite)
    print(f"Largest at most {split}: {finite_count} congruence exclusions.")

    def product_cap(i, n, need, caps):
        if n > 18:
            return prod(caps) * fifth**(n - len(caps))
        bound = 1
        for rank in range(1, n + 1):
            upper = caps[rank - 1] if rank <= len(caps) else fifth
            gap = need - (sums[i + n - rank] - sums[i])
            if gap > 0:
                upper = min(upper, rank * scale // gap)
            bound *= upper
        return bound

    def low_second(i, n, need, k, t):
        nonlocal low_count
        cap = product_cap(i, n, need, (low, third, fourth))
        if t > cap and cap**3 < 8 * t:
            delta, b = approximation_gap(k, t, cap)
            last_cap = (t + d * d) * b // delta
            full_cap = cap * last_cap
            if last_cap <= split or (full_cap < t and d * d * pow(k, -1, t) % t > full_cap):
                low_count += 1
                return True
        if n == 3:
            raise ArithmeticError(f"Unresolved low second-largest tail for prefix {t // u}")
        return False

    search(size - 1, lower - Fraction(1, split), fifth, low_second)
    print(f"Largest above {split}, second at most {low}: {low_count} prefix exclusions.")

    fourth_primes = list(takewhile(lambda p: p <= fourth, eligible_primes(d, u)))

    def two_large(floor, ceiling):
        pruned = fourth_checks = tails = products = 0

        def check(i, n, need, k, t):
            nonlocal pruned, fourth_checks, tails, products
            cap = product_cap(i, n, need, (third, fourth))
            y_cap = ceiling
            if t > cap and cap * cap < 8 * (ceiling or floor):
                delta, b = approximation_gap(k, t, cap)
                if delta * floor > 3 * t * b:
                    pruned += 1
                    return True
                if ceiling is not None:
                    y_cap = min(ceiling, (2 * t + d * d) * b // delta)
            if y_cap is not None:
                full = cap * y_cap
                if t > full and full**3 < 8 * t:
                    delta, b = approximation_gap(k, t, full)
                    last = (t + d * d) * b // delta
                    if last <= floor or (full * last < t and d * d * pow(k, -1, t) % t > full * last):
                        pruned += 1
                        return True
            if n != 2:
                return False
            first = bisect_left(fourth_primes, max(primes[i], t // k + 1))
            assert k * floor > 3 * t
            end = bisect_right(fourth_primes, 2 * t * floor // (k * floor - 3 * t))
            for w in fourth_primes[first:end]:
                kw, tw = k * w - t, t * w
                start_z = max(w + 1, tw // kw + 1)
                fourth_checks += 1
                if start_z > third or (kw * start_z - tw) * floor > 3 * tw * start_z:
                    continue
                if ceiling is None:
                    raise ArithmeticError(f"Unresolved high second-largest tail after {t // u}, {w}, {start_z}")
                end_z = third
                if kw * floor > 3 * tw:
                    end_z = min(end_z, tw * floor // (kw * floor - 3 * tw))
                for z in range(start_z, end_z + 1):
                    kz, tz = kw * z - tw, tw * z
                    if gcd(kz, tz) != 1:
                        continue
                    y = max(z + 1, floor + 1, tz // kz + 1)
                    if y > ceiling or kz * y * y > 2 * tz * y + d * d:
                        continue
                    tails += 1
                    for v, total in pair_products(kz, tz, d * d, y):
                        products += 1
                        disc = total * total - 4 * v
                        if disc >= 0 and isqrt(disc)**2 == disc:
                            raise ArithmeticError(f"Integer completion to check after {t // u}, {w}, {z}")
            return True

        search(size - 2, lower - Fraction(2, floor), fifth, check)
        interval = f"in ({floor}, {ceiling}]" if ceiling is not None else f"above {floor}"
        print(f"Second {interval}: {pruned} prefix exclusions, "
              f"{fourth_checks} fourth-prime checks, {tails} two-prime tails, {products} residue products.")

    two_large(high, None)
    two_large(low, high)
    print("No 66-prime partner for d=42. A witness in this sector requires at least 72 primes in total.")


if __name__ == "__main__":
    check_66()

"""Exact finite checks for Pointwise bounds for cube sums. Run with Python 3.9+."""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod


@lru_cache(maxsize=12000)
def factor(n):
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = 1
    return factors


def positive_rows(n):
    """Enumerate every possible coordinate sum, then check its discriminant."""
    divisors = [1]
    for p, e in factor(n).items():
        divisors = [s * p**j for s in divisors for j in range(e + 1)]
    rows = []
    for s in divisors:
        square, remainder = divmod(4 * (n // s) - s * s, 3)
        if remainder or square < 0:
            continue
        delta = isqrt(square)
        if delta * delta != square or s <= delta or (s - delta) % 2:
            continue
        a, b = (s - delta) // 2, (s + delta) // 2
        assert a**3 + b**3 == n
        rows.append((a, b))
    return sorted(rows)


def cube_root(n):
    lo, hi = 0, 1
    while hi**3 <= n:
        hi *= 2
    while hi > lo + 1:
        mid = (lo + hi) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return lo


def strip_selected(row, n, primes):
    a, b = row
    contents = factor(gcd(a, b))
    g = prod(p ** contents.get(p, 0) for p in primes)
    selected = prod(p ** factor(n)[p] for p in primes)
    j = selected // g**3
    reduced = a // g, b // g
    assert sum(v**3 for v in reduced) == (n // selected) * j
    for p in primes:
        if j % p == 0:
            assert all(v % p != 0 for v in reduced)
    return reduced, j


def check_alignment(n, left, right, primes):
    """Check the two-row instance of each fixed-label lcm cell."""
    (a, b), j1 = strip_selected(left, n, primes)
    (c, e), j2 = strip_selected(right, n, primes)
    weights = []
    for p in primes:
        u, v = factor(j1).get(p, 0), factor(j2).get(p, 0)
        if u and v and p != 3 and (a * e - b * c) % p:
            return False
        high, low = max(u, v), min(u, v)
        assert (high - low) % 3 == 0
        weights.append(p ** max(0, (high + 2 * low) // 3 - (p == 3)))
    j_star = lcm(j1, j2)
    t1, t2 = cube_root(j_star // j1), cube_root(j_star // j2)
    assert j1 * t1**3 == j2 * t2**3 == j_star
    det = t1 * t2 * (a * e - b * c)
    assert det != 0 and det % prod(weights) == 0
    assert prod(weights)**3 * 27 >= j_star * gcd(j1, j2)**2
    return True


def check_complete_lists():
    limit = 1_000_000
    direct = defaultdict(list)
    for a in range(1, cube_root(limit // 2) + 1):
        for b in range(a, cube_root(limit - a**3) + 1):
            direct[a**3 + b**3].append((a, b))
    for n in direct:
        assert positive_rows(n) == direct[n]
    for n in range(1, 32769):
        assert positive_rows(n) == direct.get(n, [])
    total = compatible = mixed = 0
    for n, rows in direct.items():
        if len(rows) < 2:
            continue
        primes = tuple(factor(n))
        for left, right in combinations(rows, 2):
            for count in range(1, len(primes) + 1):
                for selected in combinations(primes, count):
                    total += 1
                    if check_alignment(n, left, right, selected):
                        compatible += 1
                        mixed += (strip_selected(left, n, selected)[1]
                                  != strip_selected(right, n, selected)[1])
    assert mixed > 0
    print(f"{len(direct)} represented inputs through {limit:,} agree with direct cubing.")
    print(f"{total} selections on repeated rows; {compatible} compatible, "
          f"including {mixed} with different selected contents.")


def check_towers():
    # The first fixture has common factors outside S. The second includes p=3.
    towers = [(27, 91, (7, 13), 7, (9, 12), (23, 94)),
              (19, 21, (3, 7), 63, (5, 22), (328, 401))]
    for g, d, primes, m, initial, new in towers:
        n = g * d * m**3
        rows = positive_rows(n)
        u = cube_root(sum(a**3 for a in initial) // (g * d))
        assert g * d * u**3 == sum(a**3 for a in initial)
        assert m % u == 0 and tuple(v * (m // u) for v in initial) in rows
        assert new in rows and strip_selected(new, n, primes)[1] == d * m**3
        print(f"{n} has positive rows {rows}.")
        all_slopes = set()
        for i in range(7):
            for j in range(7):
                tower_input = g * d * (primes[0]**i * primes[1]**j)**3
                all_slopes.update(Fraction(a, b) for a, b in positive_rows(tower_input))
        top = g * d * prod(primes)**18
        assert all_slopes == {Fraction(a, b) for a, b in positive_rows(top)}
        print(f"Union over the 49 tested multipliers for G={g}, d={d}: "
              f"{len(all_slopes)} slopes, all present at their common multiple.")


def check_ramified_basis():
    # On each graded piece put y=1 and reduce x**3 to -1.
    def translated(power):
        coeff = [0, 0, 0]
        for j in range(power + 1):
            coeff[j % 3] += comb(power, j) * (-1)**(j // 3)
        return coeff

    determinant = 1
    for b in range(2, 25):
        x, y = translated(b), translated(b - 1)
        determinant *= abs(x[1] * y[2] - x[2] * y[1])
        assert determinant == 3 ** ((b - 1) * (b - 2) // 2)
    print("The exact ramified change-of-basis determinant agrees in degrees 2 through 24.")


def check_normalized_packet():
    n, multiplier, t = 87_539_319, 9, 4010
    residual = n * multiplier**3
    k = t**3 + residual
    assert k == 128_297_364_551 and t**3 > residual
    assert factor(k) == {k: 1}
    rows = positive_rows(residual)
    common = gcd(*(x for row in rows for x in row))
    assert common == multiplier
    assert all(a <= b < t for a, b in rows)
    assert [(a // common, b // common) for a, b in rows] == positive_rows(n)
    assert len(rows) == 3
    print(f"At prime {k}, the complete packet with t={t} has {len(rows)} rows "
          f"and normalized residual {residual // common**3}.")


if __name__ == "__main__":
    check_complete_lists()
    check_towers()
    check_ramified_basis()
    check_normalized_packet()

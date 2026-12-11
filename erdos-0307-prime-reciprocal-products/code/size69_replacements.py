"""Check all three replacements and locate the remaining four-replacement case."""

import json
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path

from flint import fmpz

from check_witness import is_prime, witness_identities
from odd_inner_prefix import product_below
from test_size61_progressions import prime_table


def deletions(primes, count):
    full = prod(primes)
    derivative = sum(full // p for p in primes)
    for removed in combinations(primes, count):
        f = prod(removed)
        retained = full // f
        yield removed, retained, (derivative - retained * sum(f // p for p in removed)) // f


def check_pair(m, dm, n, dn, least):
    """Exclude integer tails y <= z on m and a single tail on n. Return products tested."""
    g, c, square = m*n - dm*dn, m*dn, n*n
    if g <= 0 or gcd(g, c) != 1:
        return 0
    first = max(least, c // g + 1)
    other, remainder = divmod(c*first + square, g*first - c)
    if not remainder and other >= first:
        raise ArithmeticError(f"Integral tails {first}, {other} for retained products {m}, {n}")
    first += 1
    if g*first*first > 2*c*first + square:
        return 0
    upper = first * (c*first + square) // (g*first - c)
    residue = int(square * pow(fmpz(g), -1, fmpz(c)) % c) or c
    count = max(0, (upper - residue) // c + 1)
    if count:
        total = (g*residue - square) // c
        disc = fmpz(total*total - 4*residue)
        # Each next product adds c and its sum adds g, so the discriminant has constant second difference.
        change, second = fmpz(2*total*g + g*g - 4*c), fmpz(2*g*g)
        for i in range(count):
            if disc.is_square():
                root = int(disc.sqrt())
                s = total + i*g
                if s-root >= 2*first:
                    raise ArithmeticError(f"Integral tails {(s-root)//2}, {(s+root)//2} for {m}, {n}")
            disc += change
            change += second
    return count


def three_replacements(two, one):
    single_removals = list(deletions(one, 1))
    choices = products = 0
    for _, m, dm in deletions(two, 2):
        for _, n, dn in single_removals:
            products += check_pair(m, dm, n, dn, 2)
            choices += 1
    return choices, products


def check_fixed(m, dm, n, dn, least):
    """The complete side n forces the other product to be m times three new primes."""
    if dn % m:
        return
    value = dn // m
    derivative, rem = divmod(n - dm*value, m)
    if rem or derivative <= 0 or gcd(value, m*n) != 1:
        return
    for y in range(max(least, value // derivative + 1), 3*value // derivative + 1):
        if value % y:
            continue
        pair = value // y
        total, rem = divmod(derivative - pair, y)
        disc = total*total - 4*pair
        if not rem and disc >= 0:
            root = isqrt(disc)
            if root*root == disc and total-root > 2*y:
                raise ArithmeticError(f"Integral triple {y}, {(total-root)//2}, {(total+root)//2} for {m}, {n}")


def four_transfers(p, q, i):
    j = 4-i
    short = [entry for entry in deletions(p, i) if i != 1 or p[-1] not in entry[0]]
    choices = largest = placements = products = 0
    for gone_q, n, dn in deletions(q, j):
        for gone_p, m, dm in short:
            g, linear = m*n - dm*dn, j*dm*n + i*m*dn
            assert g > 0
            cap = (linear + isqrt(linear*linear + 4*g*i*j*m*n)) // (2*g)
            assert cap <= 58
            largest = max(largest, cap)
            choices += 1
            # Every prime through 58 already occurs. A genuine replacement below this cap changes sides.
            for on_short, removed in ((True, gone_q), (False, gone_p)):
                for z in removed:
                    if z > cap:
                        continue
                    placements += 1
                    a, da, b, db = (m*z, dm*z+m, n, dn) if on_short else (m, dm, n*z, dn*z+n)
                    left = i - int(on_short)
                    if left == 0:
                        check_fixed(b, db, a, da, z+1)
                    elif left == 3:
                        check_fixed(a, da, b, db, z+1)
                    elif left == 2:
                        products += check_pair(a, da, b, db, z+1)
                    else:
                        products += check_pair(b, db, a, da, z+1)
    return choices, largest, placements, products


def four_with_largest_removed(p, q):
    m = prod(p[:-1])
    dm = sum(m // r for r in p[:-1])
    closed = reused = 0
    remaining = []
    for removed, f, df in deletions(q, 3):
        g, c = m*f - dm*df, dm*f
        assert g > 0 and m*m < c
        beta = Fraction(g, c)
        residue = int(m*m * pow(fmpz(g), -1, fmpz(c)) % c)
        high = 4 // beta
        if product_below(beta, 3, 284, high, residue):
            closed += 1
            continue
        h = min(removed)
        low = 1 // beta + 1
        if low == h and product_below(beta, 3, h+1, high, residue):
            reused += 1
            continue
        assert low == h-59 and [r for r in range(low, h+1) if is_prime(r)] == [h]
        assert product_below(beta, 3, 2*h, high, residue)
        remaining.append((f, h))
    assert remaining == [(prod(q[:-3]), q[-3])]
    return closed, reused, remaining[0]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to check these exclusions.")
    rows = json.loads((Path(__file__).resolve().parents[1] / "results/size69-near-matches.json").read_text())
    survivors = []
    for i, row in enumerate(rows):
        p, q = (tuple(map(int, row[key])) for key in ("p", "q"))
        forward, reverse = witness_identities(p, q)
        assert forward[0] == forward[1] and reverse[0] != reverse[1]
        divisor = (73_124_693, 1021)[i]
        assert is_prime(divisor) and reverse[0] % divisor == 0
        assert (reverse[0] // divisor - forward[1]) % divisor
        assert set(prime_table(283)) <= set(p + q)
        assert three_replacements(q, p) == (10_080, 252)
        assert three_replacements(p, q) == (640, (23, 47)[i])
        for count, expected in ((1, (166_656, 58, 185_352, 0)),
                                (2, (20_160, 56, 28_500, (5_844_687, 5_844_694)[i])),
                                (3, (640, 14, 1_141, 0))):
            result = four_transfers(p, q, count)
            assert result == expected, (count, result)
            print(i+1, count, result, flush=True)
        closed, reused, survivor = four_with_largest_removed(p, q)
        assert (closed, reused) == (41_659, 4)
        survivors.append(survivor)
    assert survivors[0] == survivors[1]
    f, h = survivors[0]
    df = sum(f // r for r in q[:-3])
    d, u = 390, 433
    g, c = d*f - u*df, u*f
    a, b = g*(h+1)-c, c*(h+1)
    first_bound = b // a + 2
    product_bound = first_bound * (b*first_bound + d*d) // a
    assert 10**9 * product_bound // b == 21_378_093
    tested = products = 0
    for r in range(h+2, h+1_000_001, 2):
        if is_prime(r):
            tested += 1
            products += check_pair(f*r, df*r+f, d, u, r+1)
    assert (tested, products) == (14_219, 0)
    print(f"One common case. After {tested:,} prime tests, the smallest new long-side prime",
          "lies strictly between", h+1_000_000, "and", 2*h)

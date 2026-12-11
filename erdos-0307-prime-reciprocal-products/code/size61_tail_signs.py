"""Use the quadratic residues at the 59 ordinary primes to test the two largest."""

import sys
from array import array
from bisect import bisect_left, bisect_right
from collections import defaultdict
from fractions import Fraction
from math import isqrt, prod

from check_witness import is_prime
from size61_large_fourth import bounded_partners
from size61_member_gap import check_members, ordinary_bases
from size61_tail_placements import tail_bases
from two_prime_members import odd_prime_blocks


def sign_tables(primes):
    rows = []
    for j, p in enumerate(primes):
        squares = {r*r % p for r in range(p)}
        rows.append(bytes(0 if (2*i+1) % p in squares else 1 << (j % 8) for i in range(p)))
    return rows


def sign_words(rows, start, length):
    """Pack the Legendre tests for each consecutive odd integer into one word."""
    packed = bytearray(8*length)
    for byte in range((len(rows)+7)//8):
        column = 0
        for row in rows[8*byte:8*byte+8]:
            p = len(row)
            offset = ((start-1)//2) % p
            repeated = row*((offset+length+p-1)//p)
            column |= int.from_bytes(repeated[offset:offset+length], "little")
        packed[byte::8] = column.to_bytes(length, "little")
    words = array("Q")
    words.frombytes(packed)
    if sys.byteorder != "little":
        words.byteswap()
    return words


def signed_primes(rows, low, high):
    width = 1 << 18
    for start, _, primes in odd_prime_blocks(high, width):
        end = min(start+2*width, high+1)
        if end <= low:
            continue
        signs = sign_words(rows, start, (end-start+1)//2)
        for p in primes:
            if p >= low:
                yield p, signs[(p-start)//2]


def base_signature(product, primes):
    return sum((pow(product//p, (p-1)//2, p) == p-1) << j for j, p in enumerate(primes))


def check_low_mass(base, derivative, factors, start):
    c = 2*base - derivative
    end = (2*base-1)//c
    if end < start:
        return None
    assert c*start > base
    largest = (base*start-1)//(c*start-base)
    rows = sign_tables(factors[1:])
    target = base_signature(base, factors[1:])
    required = set()
    nq = nx = 0
    for _, sign in signed_primes(rows, start, end):
        required.add(target ^ sign)
        nq += 1
    for x, sign in signed_primes(rows, start+1, largest):
        if sign in required:
            raise ArithmeticError(f"Tail sign match at base {base}, x={x}. Check q in [{start}, {end}].")
        nx += 1
    return end, largest, nq, nx


def grouped_tables(primes):
    """Tabulate triples of Legendre symbols for ordinary-base derivatives."""
    tables = []
    for offset in range(0, len(primes), 3):
        group = primes[offset:offset+3]
        modulus = prod(group)
        rows = [bytes(pow(r, (p-1)//2, p) == p-1 for r in range(p)) for p in group]
        values = bytes(sum(row[v % p] << j for j, (p, row) in enumerate(zip(group, rows)))
                       for v in range(modulus))
        tables.append((modulus, values, offset))
    return tables


def check_small_largest(pool):
    fixed = [p for p in pool if 2 < p <= 127]
    assert len(fixed) == 30
    tables = grouped_tables(fixed)
    primes, signs = zip(*signed_primes(sign_tables(fixed), 311, 10**6))
    cap = 10**6
    results = []
    for low, high in ((311, 2000), (2001, 10000), (10001, 100000), (100001, cap)):
        q_indices = range(bisect_left(primes, low), bisect_right(primes, high))
        starts = [bisect_right(primes, max(primes[i], 190_000_000//primes[i])) for i in q_indices]
        needed = None
        if low == 311:
            # Store one bit per attainable 30-bit signature before indexing the largest base list.
            needed = bytearray(1 << 27)
            for i, start in zip(q_indices, starts):
                for other in signs[start:]:
                    key = signs[i] ^ other
                    needed[key >> 3] |= 1 << (key % 8)
            bases = ((d, a) for d, a, t in ordinary_bases(pool) if t < high and d*high*cap > 10**122)
        else:
            tail_mass = Fraction(1, low) + min(Fraction(1, low), Fraction(low, 190_000_000))
            bases = bounded_partners(pool, 59, 2-tail_mass)
        targets = defaultdict(list)
        count = matches = squares = 0
        for d, a in bases:
            count += 1
            key = 0
            for modulus, table, offset in tables:
                key |= table[a % modulus] << offset
            if needed is None or needed[key >> 3] & (1 << (key % 8)):
                targets[key].append((d, a))
        del needed
        indexed = sum(map(len, targets.values()))
        find = targets.get
        for i, start in zip(q_indices, starts):
            q, sign = primes[i], signs[i]
            for j, other in enumerate(signs[start:], start):
                found = find(sign ^ other)
                if found is None:
                    continue
                x = primes[j]
                for d, a in found:
                    matches += 1
                    gap = (a-2*d)*q*x + d*(q+x)
                    if gap > 0 and isqrt(gap)**2 == gap:
                        squares += 1
                        factors = [p for p in pool if d % p == 0]
                        if factors[-1] < q:
                            check_members(isqrt(gap), d*q*x, factors + [q, x])
        pairs = sum(len(primes)-start for start in starts)
        results.append((count, indexed, pairs, matches, squares))
    return results


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    primes = [p for p in range(2, 1600) if is_prime(p)]
    cases = []
    below = 0
    for base, derivative, factors in tail_bases(primes, 10**6):
        if derivative < 2*base:
            below += 1
            result = check_low_mass(base, derivative, factors, 120_000_000)
            if result is not None:
                cases.append(result)
    assert below == 293
    assert sorted(cases) == [(120_668_993, 121_345_488, 35_923, 72_259),
                             (227_397_336, 2_165_231_189, 5_665_835, 99_081_665)]
    print("For q >= 120,000,000 the 59 ordinary primes must have reciprocal sum above two.")
    print(cases)
    bounded = check_small_largest(primes)
    assert bounded == [(18_358_233, 241_704, 14_205_593, 243_211, 0),
                       (213_661, 213_661, 68_909_412, 13_862, 0),
                       (78_075, 78_075, 611_050_868, 44_023, 0),
                       (52_976, 52_976, 2_373_983_965, 116_736, 0)]
    print("At size 61 the largest prime exceeds one million.")
    print(bounded)

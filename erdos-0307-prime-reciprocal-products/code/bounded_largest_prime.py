"""Exclude all prime supports in a bounded pool by reciprocal mass and square residues."""

import argparse
from bisect import bisect_right
from fractions import Fraction
from itertools import combinations
from math import prod

from check_witness import is_prime


SCALE = 1 << 40


def parity_basis(primes, low_count):
    """Encode a support and its Legendre-symbol errors in the two halves of one integer."""
    n = len(primes)
    rows = [sum(1 << j for j, q in enumerate(primes)
                if q != p and p != 2 and pow(q, p // 2, p) == p - 1) for p in primes]
    low = (1 << low_count) - 1

    def errors(bits):
        return sum((bin(row & bits).count("1") % 2) << i for i, row in enumerate(rows))

    def encode(bits):
        return bits | (errors(bits) << n)

    pivots = {}
    kernel = [0]
    for i in range(low_count, n):
        bits = 1 << i
        residual = errors(bits) & low
        while residual:
            pivot = (residual & -residual).bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = residual, bits
                break
            row, flip = pivots[pivot]
            residual ^= row
            bits ^= flip
        else:
            word = encode(bits)
            kernel += [entry ^ word for entry in kernel]

    def correction(residual):
        bits = 0
        for i in sorted(pivots):
            if residual >> i & 1:
                row, flip = pivots[i]
                residual ^= row
                bits ^= flip
        return bits

    def corrected(bits):
        return encode(bits ^ correction(errors(bits) & low))

    start = corrected(low)
    omit = [corrected(1 << i) for i in range(low_count)]
    free = [encode(correction(1 << i)) if i in pivots else 0 for i in range(low_count)]
    return start, omit, free, kernel


def enumerate_half(primes, low_count, allowance, minimum):
    n = len(primes)
    start, omit, free, kernel = parity_basis(primes, low_count)
    weights = [SCALE // p for p in primes]
    split = max(0, low_count - 8)

    # Tabulate the last eight low-prime choices and all free high-prime directions.
    suffix = [(0, word) for word in kernel]
    for i in range(split, low_count):
        more = [(cost + weights[i], word ^ omit[i]) for cost, word in suffix
                if cost + weights[i] <= allowance]
        if free[i]:
            more += [(cost, word ^ free[i]) for cost, word in more]
        suffix += more
    suffix.sort()
    costs = [cost for cost, _ in suffix]
    full = (1 << len(suffix)) - 1
    checks = []
    for i, p in enumerate(primes):
        if p == 2 or (i < low_count and free[i]):
            continue
        forbidden = [bytearray((len(suffix) + 7) // 8) for _ in range(4)]
        for j, (_, word) in enumerate(suffix):
            pair = ((word >> i) & 1) + 2 * ((word >> (i + n)) & 1)
            # A row fails only when the combined presence and error bits are both one.
            forbidden[3 ^ pair][j // 8] |= 1 << (j % 8)
        allowed = [full ^ int.from_bytes(group, "little") for group in forbidden]
        checks.append((1 << i, 1 << (n + i), allowed))

    survivors = set()
    calls = square_rows_passed = 0
    upper_weights = [(SCALE + p - 1) // p for p in primes]
    threshold = int(minimum * SCALE)

    def visit(first, remaining, prefix):
        nonlocal calls, square_rows_passed
        calls += 1
        mask = (1 << bisect_right(costs, remaining)) - 1
        for present, error, allowed in checks:
            mask &= allowed[bool(prefix & present) + 2 * bool(prefix & error)]
            if not mask:
                break
        while mask:
            bit = mask & -mask
            mask ^= bit
            support = prefix ^ suffix[bit.bit_length() - 1][1]
            square_rows_passed += 1
            indices = [i for i in range(n) if support >> i & 1]
            if sum(upper_weights[i] for i in indices) > threshold:
                selected = tuple(sorted(primes[i] for i in indices))
                if sum(Fraction(1, p) for p in selected) > minimum:
                    survivors.add(selected)
        for i in range(first, split):
            rest = remaining - weights[i]
            if rest >= 0:
                child = prefix ^ omit[i]
                visit(i + 1, rest, child)
                if free[i]:
                    visit(i + 1, rest, child ^ free[i])

    visit(0, allowance, start)
    return survivors, (calls, square_rows_passed)


def check_pool(primes, minimum=2):
    budget = sum((SCALE + p - 1) // p for p in primes) - int(minimum * SCALE)
    if budget < 0:
        return set(), []
    forced = [p for p in primes if SCALE // p > budget]
    others = [p for p in primes if SCALE // p <= budget]
    middle = (len(others) + 1) // 2
    first, second = others[:middle], others[middle:]
    first_allowance = budget * 76 // 100
    survivors, stats = set(), []
    for low, high, allowance in [(first, second, first_allowance),
                                  (second, first, budget - first_allowance)]:
        found, counts = enumerate_half(forced + low + high, len(forced) + len(low),
                                       allowance, minimum)
        survivors.update(found)
        stats.append(counts)
    return survivors, stats


def check_small_pool():
    primes = [p for p in range(32) if is_prime(p)]
    for minimum in (Fraction(1, 2), Fraction(7, 8), Fraction(5, 4)):
        direct = set()
        for count in range(1, len(primes) + 1):
            for support in combinations(primes, count):
                value = prod(support)
                if sum(value // p for p in support) <= minimum * value:
                    continue
                if all(p == 2 or (value // p) % p in {r * r % p for r in range(1, p)}
                       for p in support):
                    direct.add(support)
        found, _ = check_pool(primes, minimum)
        assert found == direct
        if minimum == Fraction(1, 2):
            assert len(found) > 1


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("limit", type=int, nargs="?", default=479)
    limit = parser.parse_args().limit
    check_small_pool()
    primes = [p for p in range(2, limit + 1) if is_prime(p)]
    found, stats = check_pool(primes)
    for i, (prefixes, signs) in enumerate(stats, 1):
        print(f"Pass {i}: {prefixes:,} prefixes, {signs:,} supports passing the square rows.")
    print(f"Primes through {limit}: {len(found)} supports pass every square row and mass > 2.")
    for support in sorted(found):
        print("Remaining support:", *support)

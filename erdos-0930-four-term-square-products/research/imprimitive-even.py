"""Exclude imprimitive balancing numbers T_h(t) for a bounded interval of bases.

Every h and every Pell index j are allowed. Run with Python 3.9 or later.
"""

import argparse
from fractions import Fraction
from math import gcd, isqrt, log
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
FIELD = run_path(str(HERE / "search_four_blocks.py"))
FORBIDDEN = (2, 3)


def pell_residues(prime, parity):
    initial = (1, 35 % prime) if parity else (0, 6 % prime)
    a, b = initial
    values = set()
    while True:
        values.add(a)
        a, b = b, (34 * b - a) % prime
        if (a, b) == initial:
            return values


def prime_rows(prime):
    pell = [pell_residues(prime, parity) for parity in (0, 1)]
    rows = [bytearray(prime), bytearray(prime)]
    squares = {i * i % prime for i in range(prime)}
    for order in (prime - 1, prime + 1):
        rough = order
        for divisor in FORBIDDEN:
            while rough % divisor == 0:
                rough //= divisor
        smooth = order // rough
        g = FIELD["group_generator"](order, prime, squares)
        a, b = 1, g
        trace_orders = []
        for i in range(order // 2 + 1):
            trace_orders.append((a, smooth // gcd(i, smooth), order // gcd(i, order)))
            a, b = b, (2 * g * b - a) % prime
        for parity in (0, 1):
            target_orders = {full for v, _, full in trace_orders if v in pell[parity]}
            for v, sm, full in trace_orders:
                if any(full % target == 0 and gcd(full // target, sm) == 1
                       for target in target_orders):
                    rows[parity][v] = 1
    return rows


def check_rows():
    forbidden = 1
    for p in FORBIDDEN:
        forbidden *= p
    for p in FIELD["small_primes"](3, 31):
        rows = prime_rows(p)
        for parity in (0, 1):
            pell = pell_residues(p, parity)
            for t in range(p):
                a, b = 1, t
                trace_values = []
                while True:
                    trace_values.append(a)
                    a, b = b, (2 * t * b - a) % p
                    if (a, b) == (1, t):
                        break
                period = len(trace_values)
                expected = any(v in pell and gcd(h, gcd(period, forbidden)) == 1
                               for h, v in enumerate(trace_values))
                assert rows[parity][t] == expected
            _, prepared = quotient_masks(64, 16000, [(p, rows[parity])])
            phase_masks = prepared[0][1]
            for r in range(p):
                for k in range(251):
                    assert ((phase_masks[r] >> k) & 1) == rows[parity][(r + 64*k) % p]


def primitive_balancing(t):
    return isqrt(8 * t * t + 1) ** 2 == 8 * t * t + 1


def quotient_masks(modulus, limit, tables):
    """For a fixed wheel residue r, sieve all k with t = r + modulus*k."""
    width = limit // modulus + 1
    mask = (1 << width) - 1
    prepared = []
    for p, row in tables:
        inverse = pow(modulus, -1, p)
        period = sum(int(row[(modulus * k) % p]) << k for k in range(p))
        copies = (width + p - 1) // p
        repeat = ((1 << (copies * p)) - 1) // ((1 << p) - 1)
        phase_masks = []
        for r in range(p):
            shift = r * inverse % p
            rotated = (period >> shift) | ((period & ((1 << shift) - 1)) << (p - shift))
            phase_masks.append((rotated * repeat) & mask)
        prepared.append((p, phase_masks))
    return mask, prepared


def sieve(limit):
    primes = FIELD["small_primes"](3, 997)
    by_prime = {p: prime_rows(p) for p in primes}
    for parity in (0, 1):
        modulus = 2
        residues = [parity]
        rest = []
        ranked = sorted(primes, key=lambda p: log(sum(by_prime[p][parity])) / log(p))
        for p in ranked:
            row = by_prime[p][parity]
            possible = [i for i, allowed in enumerate(row) if allowed]
            if modulus * p > 10**11 or len(residues) * len(possible) > 300_000:
                rest.append((p, row))
                continue
            inverse = pow(modulus, -1, p)
            residues = [r + modulus * (((a - r) * inverse) % p)
                        for r in residues for a in possible]
            modulus *= p
        rest.sort(key=lambda pair: Fraction(sum(pair[1]), pair[0]))
        mask, prepared = quotient_masks(modulus, limit, rest[:24])
        last_tables = rest[24:]
        live = []
        for r in residues:
            if r > limit:
                continue
            quotients = mask
            for p, row in prepared:
                quotients &= row[r % p]
                if not quotients:
                    break
            while quotients:
                bit = quotients & -quotients
                t = r + (bit.bit_length() - 1) * modulus
                if 2 <= t <= limit and all(row[t % p] for p, row in last_tables):
                    live.append(t)
                quotients ^= bit
        live.sort()
        print(f"Base parity {parity}, primes through 997: {len(live)} survivors.", flush=True)
        last = 997
        for p in FIELD["small_primes"](1000, 8300):
            if all(primitive_balancing(t) for t in live):
                break
            row = prime_rows(p)[parity]
            live = [t for t in live if row[t % p]]
            last = p
        balancing = [t for t in live if primitive_balancing(t)]
        nonbalancing = [t for t in live if not primitive_balancing(t)]
        print(f"Through p={last}: {len(balancing)} balancing bases, "
              f"{len(nonbalancing)} other bases.", flush=True)
        print(f"Balancing bases: {balancing}.", flush=True)
        assert not nonbalancing


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10**12)
    bound = parser.parse_args().limit
    if not 2 <= bound <= 10**12:
        parser.error("The certified interval is 2 through 10^12.")
    check_rows()
    sieve(bound)

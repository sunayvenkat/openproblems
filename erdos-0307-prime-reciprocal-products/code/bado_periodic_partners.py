"""Check partners with a change of residue classes followed by three free primes."""

from bisect import bisect_left, bisect_right
from itertools import accumulate, combinations
from math import prod

from bado_omitted_primes import three_prime_cap
from bado_partner_counts import recorded_cores
from test_size61_progressions import prime_table


SCALE = 1 << 400


def layouts():
    yield 3, (1,)
    yield 3, (2,)
    for n in (2, 3, 4):
        for residues in combinations((1, 3, 5, 7), n):
            yield 8, residues


def check_core(core, required, selected, sums, early, complement):
    d = prod(core)
    u = sum(d // p for p in core)
    fixed = [p for p in required if p not in core]
    target = SCALE * d // u - sum(SCALE // p for p in fixed)
    assert all((d * u) % p for p in fixed) and d*d < u * prod(fixed)
    assert sum(SCALE // p for p in early if u % p) > target + 1
    blocked = [i + 1 for i, p in enumerate(selected[:bisect_right(selected, u)]) if u % p == 0]
    removed = [0, *accumulate(SCALE // selected[i - 1] for i in blocked)]
    plateaus = [sums[i] - removed[k + 1] for k, i in enumerate(blocked)]

    def first_at_least(value):
        return bisect_left(sums, value + removed[bisect_left(plateaus, value)])

    def first_above(value):
        return bisect_right(sums, value + removed[bisect_right(plateaus, value)])

    assert first_above(target + 1) <= len(selected)
    other = [p for p in complement if u % p]
    roundoff = len(selected) + len(other) + len(fixed) + 1
    tails = []
    sites = largest = 0
    for n, h in enumerate([73, *other]):
        if n:
            target -= SCALE // h
        start = bisect_right(selected, h)
        if sums[start] - removed[bisect_right(blocked, start)] > target + 1:
            break
        sites += 1
        stop = first_above(target + 1)
        lower = start
        while lower < stop:
            t = max(h, selected[lower - 1] if lower else h)
            allowance = (4 * SCALE + t) // (t + 1)
            next_lower = first_at_least(target - allowance - roundoff)
            if next_lower <= lower:
                break
            lower = next_lower
        for j in range(lower, stop):
            if j > start and u % selected[j - 1] == 0:
                continue
            omitted = bisect_right(blocked, j)
            size = len(fixed) + n + j - omitted
            if (size + 3) % 2:
                continue
            t = max(h, selected[j - 1] if j else h)
            scaled = target - sums[j] + removed[omitted]
            low, high = scaled - size, scaled + 1
            if high <= 0 or low * (t + 1) > 4 * SCALE:
                continue
            tails.append((n, j, three_prime_cap(low, high, SCALE, t + 1)))
            largest = max(largest, t)
    if not tails:
        return sites, 0, 0

    # Use a common selected divisor for all these endpoints, then extend its cofactor.
    used = min(100, min(j for _, j, _ in tails))
    factors = fixed + [p for p in selected[:used] if u % p]
    modulus = prod(factors)
    derivative = sum(modulus // p for p in factors)
    coefficient = -d*d * pow(u * derivative, -1, modulus) % modulus
    products = {}
    value = 1
    for j in sorted({j for _, j, _ in tails}):
        for p in selected[used:j]:
            if u % p:
                value = value * p % modulus
        products[j] = value
        used = j
    other_products = [1]
    for p in other[:sites - 1]:
        other_products.append(other_products[-1] * p % modulus)
    for n, j, cap in tails:
        cofactor = other_products[n] * products[j]
        residue = coefficient * pow(cofactor, -1, modulus) % modulus
        assert 0 < residue and cap < residue, (core, n, j)
    return sites, len(tails), largest


def certificate():
    pool = prime_table(6_500_000)
    required = pool[:bisect_right(pool, 73)]
    rest = pool[len(required):]
    early = rest[:700]
    cores = recorded_cores()
    for modulus, residues in layouts():
        selected = [p for p in rest if p % modulus in residues]
        complement = [p for p in early if p % modulus not in residues]
        sums = [0, *accumulate(SCALE // p for p in selected)]
        sites = tails = largest = 0
        for core in cores:
            n, count, t = check_core(core, required, selected, sums, early, complement)
            sites += n
            tails += count
            largest = max(largest, t)
        yield modulus, residues, sites, tails, largest


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the exclusions.")
    rows = list(certificate())
    total_sites = sum(row[2] for row in rows)
    total_tails = sum(row[3] for row in rows)
    largest = max(row[4] for row in rows)
    assert (len(rows), total_sites, total_tails, largest) == (13, 275_940, 555_688, 6_199_429)
    for modulus, residues, sites, tails, t in rows:
        print(f"Modulo {modulus}, {residues}: {sites:,} cutoffs, {tails:,} tails, endpoint through {t:,}.")
    print(f"{total_sites:,} cutoffs, {total_tails:,} tails. Zero completions.")

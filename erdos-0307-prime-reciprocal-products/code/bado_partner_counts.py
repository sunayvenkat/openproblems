"""Partner cardinalities for the 335 four-prime cores in the size-61 ledger."""

import json
from bisect import bisect_left
from collections import Counter
from itertools import accumulate, combinations
from math import isqrt, prod
from pathlib import Path

from bado_42_66 import approximation_gap, pair_products
from test_size61_progressions import prime_table


def recorded_cores():
    ledger = Path(__file__).resolve().parents[1] / "results" / "size61-progressions.jsonl"
    cores = [tuple(json.loads(line)["core"]) for line in ledger.read_text().splitlines()]
    assert len(cores) == len(set(cores)) == 335
    return cores


def exclude_count(d, u, primes, sums, scale, target, size, cutoff):
    """Search increasing primes up to cutoff and bound every larger prime."""
    correction = d * d
    outside_weight = (scale + cutoff) // (cutoff + 1)
    counts = Counter()
    assert primes[-size - 1] > cutoff

    def visit(i, n, k, t, need, outside):
        counts["prefixes"] += 1
        slots = n - outside
        goal = need - outside * outside_weight
        if sums[i + slots] - sums[i] < goal:
            return
        while slots and sums[i + slots + 1] - sums[i + 1] < goal:
            p = primes[i]
            if p > cutoff or p * k <= t:
                return
            k, t = p * k - t, p * t
            weight = sums[i + 1] - sums[i]
            need -= weight
            goal -= weight
            i += 1
            n -= 1
            slots -= 1
        if n == 0:
            if k == correction:
                raise ArithmeticError(f"Exact partner for d={d}, e={t // u}")
            return
        if n == 1:
            counts["divisions"] += 1
            p, remainder = divmod(t + correction, k)
            if not remainder and p >= primes[i] and (p > cutoff) == bool(outside):
                raise ArithmeticError(f"Integer completion for d={d}, prefix={t // u}, p={p}")
            return

        cap = 1
        for rank in range(1, slots + 1):
            gap = goal - (sums[i + slots - rank] - sums[i])
            upper = min(cutoff, rank * scale // gap) if gap > 0 else cutoff
            if upper < primes[i + slots - rank]:
                return
            cap *= upper
            if cap >= t:
                break
        for remaining in range(outside, 0, -1):
            if cap >= t:
                break
            used = n - remaining
            if used == 0:
                delta, denominator = k, 1
            elif used == 1:
                first = max(primes[i] if slots else cutoff + 1, t // k + 1)
                delta, denominator = k * first - t, first
            elif cap * cap < 32 * t:
                delta, denominator = approximation_gap(k, t, cap)
                assert delta > 0
            else:
                # The cap is too loose for this pruning step. Enumerate the prefix.
                cap = t
                break
            upper = (remaining * t + correction) * denominator // delta
            if upper <= cutoff or upper < primes[i]:
                counts["range"] += 1
                return
            cap *= upper
        if cap < t and cap < (correction * pow(k, -1, t) % t or t):
            counts["congruence"] += 1
            return

        if n == 2:
            first = max(primes[i], cutoff + 1 if outside == 2 else 2)
            for v, s in pair_products(k, t, correction, first):
                discriminant = s * s - 4 * v
                if s > 0 and discriminant > 0 and isqrt(discriminant)**2 == discriminant:
                    raise ArithmeticError(f"Integral two-prime tail for d={d}, prefix={t // u}, product={v}")
            return
        if not slots:
            raise ArithmeticError(f"Unresolved outside primes for d={d}, prefix={t // u}, n={n}")
        while primes[i] <= cutoff and sums[i + slots] - sums[i] >= goal:
            p = primes[i]
            if p * k > t:
                visit(i + 1, n - 1, p * k - t, p * t,
                      need - (sums[i + 1] - sums[i]), outside)
            i += 1

    for outside in range(size + 1):
        if sums[size - outside] + outside * outside_weight < target:
            break
        visit(0, size, d, u, target, outside)
    return counts


def certificate():
    cutoff = 10**6
    scale = 2**70
    pool = prime_table(1_020_000)
    weights = {p: (scale + p - 1) // p for p in pool}
    lower_product = prod(pool[:56])
    recorded = set(recorded_cores())
    small = [p for p in pool if 2 < p <= 73]
    others = 0
    for triple in combinations(small, 3):
        core = (2, *triple)
        if core in recorded:
            continue
        d = prod(core)
        u = sum(d // p for p in core)
        first = [p for p in pool[:100] if (d * u) % p][:58]
        assert len(first) == 58 and scale * d**2 < u * lower_product
        assert sum(weights[p] for p in first) < scale * d // u - 1
        others += 1
    assert others == 805
    assert sum(weights[p] for p in pool[1:65]) < 2 * scale
    for core in sorted(recorded):
        d = prod(core)
        u = sum(d // p for p in core)
        assert scale * d**2 < u * lower_product
        target = scale * d // u - 1
        primes = [p for p in pool if (d * u) % p]
        sums = [0, *accumulate(weights[p] for p in primes)]
        size = bisect_left(sums, target)
        size += size % 2
        assert size >= 56 and sums[size - 2] < target
        assert u * (sums[size] - size) > d * scale
        counts = exclude_count(d, u, primes, sums, scale, target, size, cutoff)
        if size == 56:
            counts += exclude_count(d, u, primes, sums, scale, target, 58, cutoff)
        yield core, size, counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    levels = Counter()
    total = Counter()
    for core, size, counts in certificate():
        levels[size] += 1
        total.update(counts)
    assert sum(levels.values()) == 335 and levels[56] == 28 and levels[58] == 19
    assert (min(levels), max(levels)) == (56, 530)
    print(f"{sum(levels.values())} first even partner counts and {levels[56]} additional size-58 cases excluded.")
    print("The other 805 small cores fall short with 58 partner primes.")
    print(f"First even counts range from {min(levels)} through {max(levels)}. {dict(total)}")

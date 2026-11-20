"""Finite tail certificates for one base tuple, not a solution of #124."""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path


def subset_bits(coins):
    bits = 1
    for coin in coins:
        bits |= bits << coin
    return bits


def central_threshold(bits, total):
    missing = ((1 << (total // 2 + 1)) - 1) & ~bits
    return missing.bit_length()


def certificate(bases, cutoff, limit):
    density = sum((Fraction(1, d - 1) for d in bases), Fraction())
    removed = sum((Fraction(d ** cutoff, d - 1) for d in bases), Fraction())
    assert density > 1
    coins = []
    for base in bases:
        value = base ** cutoff
        while value <= 2 * max(bases) * limit:
            coins.append(value)
            value *= base
    coins.sort()
    bits = 1
    total = 0
    last_threshold = None
    for index, coin in enumerate(coins[:-1]):
        if coin > limit:
            break
        bits |= bits << coin
        total += coin
        threshold = central_threshold(bits, total)
        last_threshold = threshold
        following = coins[index + 1]
        if 2 * threshold <= total and (
                (density - 1) * following - removed >= 2 * threshold - 1):
            prefix = coins[:index + 1]
            assert bits == subset_bits(prefix)
            interval_mask = ((1 << (total - 2 * threshold + 1)) - 1) << threshold
            assert bits & interval_mask == interval_mask
            assert following >= threshold
            if threshold:
                assert not (bits >> (threshold - 1)) & 1
            return {"cutoff": cutoff, "certified": True,
                    "exact_threshold": threshold, "prefix_coins": prefix,
                    "prefix_sum": total, "next_coin": following,
                    "growth_density": str(density), "removed_constant": str(removed)}
    return {"cutoff": cutoff, "certified": False, "limit": limit,
            "last_central_threshold": last_threshold,
            "scope": "No certificate in this finite run; not an incompleteness result."}


def check():
    for coins in ([3, 4, 7], [9, 16, 27, 49], [2, 2, 3]):
        sums = {sum(row) for size in range(len(coins) + 1)
                for row in combinations(coins, size)}
        bits = subset_bits(coins)
        assert {n for n in range(sum(coins) + 1) if bits >> n & 1} == sums
        threshold = central_threshold(bits, sum(coins))
        assert all(n in sums for n in range(threshold, sum(coins) - threshold + 1))
    results = []
    for cutoff in range(1, 7):
        result = certificate((3, 4, 5), cutoff, 2 ** 25)
        results.append(result)
        print(json.dumps({k: v for k, v in result.items() if k != "prefix_coins"}),
              flush=True)
    output = {"full_solution": False, "bases": [3, 4, 5], "results": results,
              "limitation": "Only the six listed cutoffs are tested. No uniform-in-cutoff proof is supplied."}
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    check()

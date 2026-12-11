"""Test every support with second-largest prime 311, at any cardinality."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
from math import comb

from odd_support_bounds import product_and_derivative
from size61_missing_127 import check_tail_interval
from test_size61_progressions import prime_table


def cases(removed, counts):
    pool = prime_table(311)
    assert len(pool) == 64
    full, derivative = product_and_derivative(pool)
    ones = sum(p % 4 == 1 for p in pool)
    for omitted in combinations(pool[:-1], removed):
        if 2 in omitted:
            counts["all odd"] += 1
            continue
        f, df = product_and_derivative(omitted)
        b = full//f
        a = (derivative-b*df)//f
        low = max(487, 10**122//b+1, 1_000_001 if removed == 4 else 487)
        high = (b-1)//2
        if removed == 4:
            high = min(high, 918*10**61)
        if b + (a-2*b)*low <= 0 or high < low:
            counts["mass and height"] += 1
            continue
        x8 = (5-b)*a % 8
        if (ones-sum(p % 4 == 1 for p in omitted)+(x8 % 4 == 1)) % 4 != 2:
            counts["modulo 8"] += 1
            continue
        yield tuple(p for p in pool if p not in omitted), b, a, low, high


def check_case(case):
    return check_tail_interval(*case)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    args = parser.parse_args()
    if not __debug__ or args.workers < 1:
        parser.error("use assertions and at least one worker")
    with ProcessPoolExecutor(max_workers=args.workers) as workers:
        for removed in range(5):
            counts, work = Counter(), Counter()
            for reason, steps in workers.map(check_case, cases(removed, counts), chunksize=1):
                counts[reason] += 1
                work[reason] += steps
            assert sum(counts.values()) == comb(63, removed)
            print(f"{removed} omitted: {dict(counts)}, work {dict(work)}", flush=True)

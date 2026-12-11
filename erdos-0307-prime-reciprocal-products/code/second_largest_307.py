"""Exclude every support whose second-largest prime is exactly 307."""

import json
from collections import Counter
from itertools import combinations
from math import isqrt
from pathlib import Path

from odd_support_bounds import product_and_derivative
from second_largest_prime import verify_slope
from single_tail import single_tail
from test_size61_progressions import prime_table


def check():
    path = Path(__file__).resolve().parents[1] / "results" / "second-largest-307.jsonl"
    records = {}
    for line in path.read_text(encoding="ascii").splitlines():
        record = json.loads(line)
        key = tuple(record["omitted"])
        assert key not in records
        records[key] = record
    pool = prime_table(307)
    counts = Counter()
    for n in range(4):
        for omitted in combinations(pool[:-1], n):
            primes = tuple(p for p in pool if p not in omitted)
            d, a = product_and_derivative(primes)
            counts["bases"] += 1
            if 479*(a-2*d) + d <= 0:
                counts["mass"] += 1
                continue
            assert d % 2 == 0 and a % 2 == 1
            x8 = (5-d)*a % 8
            if (sum(p % 4 == 1 for p in primes) + (x8 % 4 == 1)) % 4 != 2:
                counts["modulo 8"] += 1
                continue
            if a < 2*d:
                for x in range(480, (d-1)//(2*d-a) + 1):
                    plus = d + (a+2*d)*x
                    minus = d + (a-2*d)*x
                    assert isqrt(plus)**2 != plus or isqrt(minus)**2 != minus
                counts["finite tail"] += 1
                continue
            record = records.pop(omitted)
            if record.get("cubic"):
                splits, work = single_tail(primes, 480)
                if splits:
                    raise ArithmeticError(f"Inspect integer completions on {omitted}: {splits}")
                counts["cubic"] += 1
                counts.update(work)
            else:
                verify_slope(d, a, record, counts)
    assert not records and counts["bases"] == 39774
    assert counts["bases"] == sum(counts[k] for k in (
        "mass", "modulo 8", "finite tail", "nonsquare divisor", "full roots", "cubic"))
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    print(dict(check()), flush=True)

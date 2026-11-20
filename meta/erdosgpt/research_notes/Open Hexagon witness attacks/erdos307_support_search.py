"""Exact finite witness search; a negative result covers only the stated supports."""
import itertools
import json
import math
from pathlib import Path
import time


def primes_through(limit):
    return [p for p in range(2, limit + 1)
            if all(p % d for d in range(2, math.isqrt(p) + 1))]


def verify_partition(left, right):
    if not left or not right or set(left) & set(right):
        return False
    a, b = math.prod(left), math.prod(right)
    return sum(a // p for p in left) * sum(b // q for q in right) == a * b


def recover(support, product, numerator):
    low, high = numerator - 2 * product, numerator + 2 * product
    if low < 0:
        return None, False, False
    d = math.isqrt(low)
    if d * d != low:
        return None, False, False
    s = math.isqrt(high)
    if s * s != high or (s + d) % 2:
        return None, True, False
    a, b = (s - d) // 2, (s + d) // 2
    assert a * b == product
    left = [p for p in support if a % p == 0]
    right = [p for p in support if b % p == 0]
    if math.prod(left) == a and math.prod(right) == b and verify_partition(left, right):
        return {"P": left, "Q": right, "M": str(a), "N": str(b)}, True, True
    return None, True, True


assert primes_through(20) == [2, 3, 5, 7, 11, 13, 17, 19]
assert not verify_partition([2, 3], [5, 7])
assert not verify_partition([2], [2])
assert not verify_partition([], [2, 3])
# Check the square detector and fraction arithmetic with positive rational toy data.
assert recover([2, 3], 6, 13) == (None, True, True)
assert recover([2, 3], 6, 5) == (None, False, False)

primes = primes_through(400)
started = time.time()
results = []
for count in range(65, 70):
    pool = primes[:count]
    whole = math.prod(pool)
    terms = [whole // p for p in pool]
    total = sum(terms)
    stats = {"pool_count": count, "support_count": count - 4,
             "largest_prime": pool[-1], "enumerated": 0, "mass_above_two": 0,
             "minus_squares": 0, "both_squares": 0, "witness": None}
    for omitted in itertools.combinations(range(count), 4):
        stats["enumerated"] += 1
        removed = math.prod(pool[i] for i in omitted)
        product = whole // removed
        numerator = (total - sum(terms[i] for i in omitted)) // removed
        if stats["enumerated"] <= 5:
            support = [p for i, p in enumerate(pool) if i not in omitted]
            assert product == math.prod(support)
            assert numerator == sum(product // p for p in support)
        if numerator <= 2 * product:
            continue
        stats["mass_above_two"] += 1
        low = numerator - 2 * product
        d = math.isqrt(low)
        if d * d != low:
            continue
        stats["minus_squares"] += 1
        support = [p for i, p in enumerate(pool) if i not in omitted]
        witness, _, both = recover(support, product, numerator)
        stats["both_squares"] += both
        if witness:
            stats["witness"] = witness
            break
    results.append(stats)
    print(json.dumps(stats), flush=True)
    if stats["witness"]:
        break
output = {"scope": "All supports omitting exactly four primes from each initial pool of 65 through 69 primes",
          "seconds": time.time() - started, "results": results}
Path(__file__).with_suffix('.json').write_text(json.dumps(output, indent=2) + '\n')

"""Exact endpoint-divisor sieve for bounded length/gap, with all starts covered.

Every returned candidate is checked using the original two interval LCMs.
The time cap applies between complete gap cases; no timeout implies UNSAT.
"""

import json
from math import lcm
from pathlib import Path
import time


HERE = Path(__file__).resolve().parent


def smallest_factors(limit):
    spf = list(range(limit + 1))
    for p in range(2, int(limit ** 0.5) + 1):
        if spf[p] == p:
            for x in range(p*p, limit + 1, p):
                if spf[x] == x:
                    spf[x] = p
    return spf


def lcm_factors(start, length, spf):
    powers = {}
    for value in range(start, start + length):
        while value > 1:
            p = spf[value]
            exponent = 0
            while value % p == 0:
                exponent += 1
                value //= p
            powers[p] = max(powers.get(p, 0), exponent)
    return powers


def divisors(factors):
    values = [1]
    for p, exponent in factors.items():
        old = list(values)
        power = 1
        for _ in range(exponent):
            power *= p
            values.extend(x * power for x in old)
    return values


def run(maximum_gap=20000, seconds_per_length=8):
    spf = smallest_factors(maximum_gap + 10)
    for k in range(2, 5):
        for d in range(k, k + 4):
            value = lcm(*range(d-k+1, d+1))
            computed = divisors(lcm_factors(d-k+1, k, spf))
            assert len(computed) == len(set(computed))
            assert set(computed) == {x for x in range(1, value+1) if value % x == 0}
    records = []
    witness = None
    for k in (5, 6, 7, 8):
        started = time.monotonic()
        count = candidates = beyond_old_range = 0
        maximum_endpoint = 0
        completed_gap = k - 1
        for d in range(k, maximum_gap + 1):
            if time.monotonic() - started >= seconds_per_length:
                break
            left_divisors = divisors(lcm_factors(d-k+1, k, spf))
            right_lcm = lcm(*range(d, d+k))
            count += len(left_divisors)
            for a in left_divisors:
                if a < k or right_lcm % (a+d):
                    continue
                candidates += 1
                maximum_endpoint = max(maximum_endpoint, a+d)
                if a-k+d > 2000000:
                    beyond_old_range += 1
                first = lcm(*range(a-k+1, a+1))
                second = lcm(*range(a+d-k+1, a+d+1))
                if first == second:
                    witness = dict(k=k, gap=d, n=a-k, m=a-k+d, LCM=str(first))
                    break
            completed_gap = d
            if witness:
                break
        record = dict(k=k, complete_gaps_from=k, complete_gaps_through=completed_gap,
                      endpoint_divisors_tested=count, original_LCM_pairs_checked=candidates,
                      checked_pairs_beyond_prior_reported_m2000000=beyond_old_range,
                      maximum_second_endpoint_checked=maximum_endpoint,
                      elapsed_seconds=time.monotonic()-started)
        records.append(record)
        print(json.dumps(record), flush=True)
        if witness:
            break
    result = dict(records=records, witness=witness,
                  scope='All starts for every fully enumerated(k,d), via necessary endpoint divisors and exact original LCM checks; bounded gaps only.')
    (HERE / 'lcm_endpoint_results.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'witness': witness}), flush=True)


if __name__ == '__main__':
    run()

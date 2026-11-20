"""Verify the degree-37 principal ideals and the resulting restrictions on two four-term blocks."""

import gzip
import json
import runpy
from bisect import bisect_left
from itertools import groupby
from math import gcd, isqrt, lcm, prod
from pathlib import Path


folder = Path(__file__).resolve().parent
norm = runpy.run_path(str(folder / "prime-class-check.py"))["norm"]
small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
stages = (6733, 2267, 191, 3329, 103231, 11311, 47, 3541, 101, 401, 2801)


def remainder(coefficients, monic, q):
    terms = [c % q for c in coefficients]
    while len(terms) >= len(monic):
        lead = terms.pop()
        start = len(terms) - len(monic) + 1
        for i, c in enumerate(monic[:-1]):
            terms[start+i] = (terms[start+i] - lead*c) % q
    return terms


def residue_norm(factor, v, q):
    if len(factor) == 2:
        root = -factor[0]
        return (1 + 2*v*root + root*root) % q
    # Evaluate the factor modulo X^2+2vX+1, then take the quadratic norm.
    a, b = 0, 0
    for c in reversed(factor):
        a, b = (b-2*v*a) % q, (c-a) % q
    return (b*b - 2*v*a*b + a*a) % q


def verify_local(q, rows):
    assert q > 3 and q != 37 and all(q % d for d in range(2, isqrt(q) + 1))
    order = next(k for k in range(1, 37) if pow(q, k, 37) == 1)
    squares = bytearray(q)
    for a in range(q):
        squares[a*a % q] = 1
    values = range(q)
    used = set()
    for _, factor, generator in rows:
        d = len(factor) - 1
        assert tuple(factor) not in used and factor[-1] == 1
        used.add(tuple(factor))
        assert d == 1 or (d == order and order > 1)
        assert not any(remainder([-2] + [0]*36 + [1], factor, q))
        assert len(generator) == 37 and all(type(c) is int for c in generator)
        assert not any(remainder(generator, factor, q)) and abs(norm(generator)) == q**d
        values = [v for v in values if squares[residue_norm(factor, v, q)]]
    assert values == [1, q-1], (q, values)


def pell_residues(q):
    u, v = 1, 0
    for _ in range(q+1):
        yield v
        u, v = (3*u+8*v) % q, (u+3*v) % q
        if v == 0:
            return
    raise AssertionError("Pell period exceeded the torus order")


def rough_part(n):
    for prime in small_primes:
        while n % prime == 0:
            n //= prime
    return n


def trace_power(t, k, q):
    a, b = 1, t
    for bit in bin(k)[2:]:
        middle = (2*a*b-t) % q
        if bit == "0":
            a, b = (2*a*a-1) % q, middle
        else:
            a, b = middle, (2*b*b-1) % q
    return a


def verify_odd_index(periods):
    components = []
    sizes = []
    for q in stages:
        period = periods[q]
        divisors = {gcd(period, m) for m in components}
        exponents = {rough_part(q-1), rough_part(q+1)}
        local = [k for k, v in enumerate(pell_residues(q))
                 if (period % 2 or k % 2) and
                 any(trace_power(v, e, q) in (1, q-1) for e in exponents)]
        allowed = [k for k in local if all((k-1) % d == 0 or (k+1) % d == 0
                                           for d in divisors)]
        assert allowed == [1, period-1], (q, allowed)
        sizes.append(len(local))
        linked = [m for m in components if gcd(m, period) > 2]
        components = [m for m in components if m not in linked] + [lcm(period, *linked)]
    assert components == [32057588742379200]
    print("Odd-index sieve sizes before intersection:", sizes)
    return components[0]


def strong_period(periods):
    result = periods[13099]
    assert result % 2 == 0
    while True:
        following = lcm(result, *(d for d in periods.values() if gcd(result, d) > 2))
        if following == result:
            return result
        result = following


def least_root_above_one(primes):
    modulus = 2 * prod(primes)
    # Keep the residue odd. Each term switches the sign at exactly one odd prime.
    switches = [-2*(modulus//p)*pow(modulus//p, -1, p) % modulus for p in primes]
    def half(terms, initial):
        values = [initial]
        for term in terms:
            values += [(x+term) % modulus for x in values]
        return values
    middle = len(switches)//2
    right = sorted(half(switches[middle:], 0))
    best = modulus
    for a in half(switches[:middle], 1):
        index = bisect_left(right, (2-a) % modulus)
        v = (a + right[index % len(right)]) % modulus
        if 2 <= v < best:
            best = v
    assert 1 < best < modulus and best % 2 == 1 and best**2 % modulus == 1
    return best


if __name__ == "__main__":
    assert pow(2, 36, 37**2) != 1
    with gzip.open(folder / "class37-local.jsonl.gz", "rt", encoding="ascii") as f:
        witnesses = list(map(json.loads, f))
    periods = {}
    for q, rows in groupby(witnesses, key=lambda row: row[0]):
        assert q not in periods
        verify_local(q, rows)
        periods[q] = sum(1 for _ in pell_residues(q))
    assert len(periods) == 39 and len(witnesses) == 514
    print("Individually certified prime ideals:", len(witnesses), "over", len(periods), "primes")
    print("Unrestricted cofactor modulus:", verify_odd_index(periods))
    strong = strong_period(periods)
    assert strong == 1256998794820406054006136619592131842330822730761557868022702142400
    print("Even half-index or odd index 37 modulus:", strong)
    assert least_root_above_one([3, 5, 7]) == 29
    first = least_root_above_one(list(periods))
    assert first == 150581199944210281189917907035577411843755709896264247010348516384164311935041113942065184616885639940195070896398321447864330154902060824759907270896882662860961597191
    print("Least odd simultaneous root above 1:", first)
    runpy.run_path(str(folder / "odd-index-traces.py"))["mixed_trace_intervals"](37, 10**6)
    assert 34 * 37**2 * 10**6 < 4 * first
    print("All 262143 mixed trace distances exceed 1/1000000.")

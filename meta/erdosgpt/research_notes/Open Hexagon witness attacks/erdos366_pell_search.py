"""Exact bounded Pell-family search for a positive Erdos 366 witness."""
import json
from math import gcd, isqrt
from pathlib import Path

from sympy import factorint, perfect_power, primerange


PRIMES = list(primerange(2, 10001))


def squarefree(n):
    return all(n % (p * p) for p in PRIMES if p * p <= n)


def pell_unit(d):
    a0 = isqrt(d)
    assert a0 * a0 != d
    m, q, a = 0, 1, a0
    p0, p1, q0, q1 = 1, a, 0, 1
    while p1 * p1 - d * q1 * q1 != 1:
        m = q * a - m
        q = (d - m * m) // q
        a = (a0 + m) // q
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
    return p1, q1


def powerful_status(n):
    """Return certified true/false, or unknown if bounded factoring is incomplete."""
    rest = n
    for p in PRIMES:
        if p * p > rest:
            return rest == 1, None if rest == 1 else int(rest)
        exponent = 0
        while rest % p == 0:
            rest //= p
            exponent += 1
        if exponent == 1:
            return False, p
    if rest == 1 or perfect_power(rest):
        return True, None
    # A composite residual may remain. Never infer failure from incomplete factoring.
    factors = factorint(rest, limit=2000)
    assert rest == __import__('math').prod(int(p) ** e for p, e in factors.items())
    for p, e in factors.items():
        p = int(p)
        if e == 1 and p < 2**64:
            from sympy import isprime
            if isprime(p):
                return False, p
    if all(e >= 2 for e in factors.values()):
        return True, None
    return None, None


assert pell_unit(8) == (3, 1)
assert powerful_status(12168)[0] is True
assert powerful_status(12167)[0] is True
assert powerful_status(12)[0] is False
assert powerful_status(1)[0] is True

result = {"b_bound": 500, "x_bound": str(10**30), "index_bound": 60,
          "tested": 0, "above_known_n_bound": 0, "rejected": 0,
          "unresolved": [], "witnesses": []}
for b in range(2, 501):
    if not squarefree(b):
        continue
    d = b**3
    u, v = pell_unit(d)
    x, y = 1, 0
    for index in range(1, 61):
        x, y = u*x + d*v*y, v*x + u*y
        assert x*x - d*y*y == 1
        if x > 10**30:
            break
        result["tested"] += 1
        n = x*x - 1
        result["above_known_n_bound"] += n >= 10**22
        status, prime = powerful_status(x)
        if status is False:
            assert x % prime == 0 and x % (prime*prime) != 0
            result["rejected"] += 1
        elif status is True:
            assert n > 0 and n == b**3*y*y
            result["witnesses"].append({"b": b, "index": index,
                                        "x": str(x), "y": str(y), "n": str(n)})
        else:
            result["unresolved"].append({"b": b, "index": index, "x": str(x)})

output = Path(__file__).with_name("erdos366_pell_results.json")
output.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({k: len(v) if isinstance(v, list) else v for k, v in result.items()}))

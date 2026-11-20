"""Certify that no balancing number V_j > 1 is a 37th Chebyshev value."""

import gzip
import json
import runpy
import sys
from fractions import Fraction
from functools import cache
from math import factorial, gcd, lcm
from pathlib import Path


folder = Path(__file__).resolve().parent
lift = runpy.run_path(str(folder / "pell37-lifting.py"))
field = runpy.run_path(str(folder / "binary-neighbors.py"))
jacobi, next_witnesses = lift["jacobi"], lift["next_witnesses"]
quadratic_power, prime = field["quadratic_power"], field["prime"]
trace = runpy.run_path(str(folder / "class37-local.py"))["trace_power"]
certificate = Path(__file__).with_suffix(".jsonl.gz")
base = 46620
seed_tests = {
    1: (73, 223, 443, 593, 739, 1109, 1259, 1481, 1777, 2591, 4441, 4663,
        5179, 6659, 9323, 11987, 12433, 23311, 26641),
    3: (1997, 1999),
    5: (149, 40699, 66601),
    11: (1627, 3257, 9769, 17093, 24419, 26861, 36629),
    13: (2887, 6733, 9619, 14431, 28859, 32707, 60607),
    17: (7547, 8807, 14281, 18869, 44029),
    19: (12653, 25307, 29527, 30931, 42179),
    23: (10211, 23827, 40849, 47657, 51059),
    29: (32189, 32191, 60089, 75109, 128761, 240353),
    31: (2293, 11471, 13763, 18353, 55057, 57349, 68819),
    41: (6067, 9103, 72817, 82657, 91019, 254857),
    43: (3181, 9029, 19609, 25457, 66821, 534059),
    47: (4513, 13913, 17389, 41737, 62603, 73037),
}
seed = lcm(*(base*q for q in seed_tests))
seed_primes = [p for p in range(2, 48) if prime(p) and seed % p == 0]


def in_image(v, p):
    sign = jacobi(v*v-1, p)
    return sign == 0 or (p-sign) % 37 != 0 or trace(v, (p-sign)//37, p) == 1


def verify_seed():
    for q, primes in seed_tests.items():
        period = 2*base*q
        target = {(e+i*base*q) % period for e in (-1, 0, 1) for i in (0, 1)}
        if q == 1:
            candidates = set(range(period))
        else:
            candidates = {(e + base*i) % period for e in (-1, 0, 1) for i in range(2*q)}
        for p in primes:
            assert prime(p) and quadratic_power(3, 8, period, p) == (1, 0)
            allowed = cache(lambda v: in_image(v, p))
            if q == 1:
                values = []
                u, v = 1, 0
                while not values or (u, v) != (1, 0):
                    values.append(allowed(v))
                    u, v = (3*u+8*v) % p, (u+3*v) % p
                assert period % len(values) == 0
                candidates = {j for j in candidates if values[j % len(values)]}
            else:
                candidates = {j for j in candidates if allowed(quadratic_power(3, 8, j, p)[1])}
        assert candidates == target


def lucas_prime(n, k, q, previous):
    assert n-1 == k*q*previous and seed % k == 0
    divisors = {p for p in seed_primes if k % p == 0} | {q}
    unfactored = n-1
    for p in divisors:
        while unfactored % p == 0:
            unfactored //= p
    assert unfactored == 1
    for p in divisors:
        for a in range(2, 128):
            if pow(a, n-1, n) == 1 and gcd(pow(a, (n-1)//p, n)-1, n) == 1:
                break
        else:
            return False
    return True


def excluded(v, p):
    discriminant = (v*v-1) % p
    if jacobi(discriminant, p) != 1:
        return False
    root = pow(discriminant, (p+1)//4, p)
    return pow(v+root, (p-1)//37, p) != 1


def restrict(flags, q, previous, k, root):
    p = 1 + k*q*previous
    assert k > 0 and seed % k == 0 and k % q != 0
    assert p % 8 == 7 and p % 37 == 1 and root*root % p == 8
    assert lucas_prime(p, k, q, previous)
    beta = 3+root
    stride = pow(beta, k*previous, p)
    assert pow(stride, q, p) == 1
    step = pow(stride, pow(k, -1, q), p)
    inverse = pow(step, -1, p)
    multiplier = (step+inverse) % p
    denom = pow(2*root, -1, p)
    removed = 0
    # The two rows use the anchor indices 0 and 1. Oddness of T_37 covers -1.
    for e, flag in ((0, 1), (1, 2)):
        w, wbar = (beta, 3-root) if e else (1, 1)
        v0, v1 = e, (w*step-wbar*inverse)*denom % p
        for i in range(1, q):
            if flags[i] & flag and excluded(v1, p):
                flags[i] ^= flag
                removed += 1
            v0, v1 = v1, (multiplier*v1-v0) % p
        assert v1 == e
    return removed


def valuation_power(modulus, q):
    power = 1
    while modulus % (q*power) == 0:
        power *= q
    return power


def generate():
    cofactors = [74*i for i in range(1, 300001, 2) if seed % (74*i) == 0]
    modulus = seed
    with gzip.open(certificate, "wt", encoding="ascii") as out:
        for q in range(3, 3000, 2):
            if not prime(q) or q == 37:
                continue
            previous = valuation_power(modulus, q)
            while (previous*q).bit_length() <= 95:
                flags = bytearray([3])*q
                remaining = 2*(q-1)
                ks = []
                for k, root in next_witnesses(q, previous, cofactors):
                    removed = restrict(flags, q, previous, k, root)
                    if removed:
                        remaining -= removed
                        ks.append(k)
                    if not remaining:
                        break
                if remaining:
                    break
                out.write(json.dumps([q, previous, ks], separators=(",", ":")) + "\n")
                previous *= q
                modulus *= q
                if modulus > 2**8000:
                    return
            if q % 100 < 5:
                print("Reached", q, "with", modulus.bit_length(), "bits", flush=True)
    raise ArithmeticError("Insufficient certified lifts")


def verify():
    modulus = seed
    steps = primes = 0
    with gzip.open(certificate, "rt", encoding="ascii") as inp:
        for row in inp:
            q, previous, ks = json.loads(row)
            assert prime(q) and q > 2 and previous == valuation_power(modulus, q)
            flags = bytearray([3])*q
            for k in ks:
                p = 1+k*q*previous
                assert restrict(flags, q, previous, k, pow(8, (p+1)//4, p)) > 0
            assert not any(flags[1:]) and flags[0] == 3
            modulus *= q
            steps += 1
            primes += len(ks)
    assert modulus > 2**8000
    print(steps, "lifts,", primes, "prime witnesses,", modulus.bit_length(), "bits")


if __name__ == "__main__":
    lower_e = Fraction(2718, 1000)
    assert (768*37**3)**74 < lower_e**1300
    assert 1300**147 < lower_e**(1710-650)
    assert factorial(75)**2 < lower_e**505
    assert (48*148)**304 < lower_e**2700
    assert (2**8000-1)*4**4960 > 11**4960
    for p in (7, 73, 149, 223, 443):
        actual = {trace(t, 37, p) for t in range(p)}
        assert {v for v in range(p) if in_image(v, p)} == actual
        if p % 8 == 7 and p % 37 == 1:
            assert {v for v in range(p) if not excluded(v, p)} == actual
    verify_seed()
    if sys.argv[1:] == ["--generate"]:
        generate()
    else:
        assert not sys.argv[1:]
        verify()

"""Verify the congruence lifts for the Pell indices 2 and 37, using only integers."""

import gzip
import json
import sys
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path


seed_tests = {
    1: (7, 13, 19, 71, 83, 113, 127, 179, 197, 241, 281, 419, 601, 631, 1009),
    3: (53, 107, 433, 7561),
    5: (149, 151, 349),
    11: (23, 43, 89, 109, 131, 307, 461),
    13: (79, 181, 313),
    17: (67, 101, 103, 137, 409, 953),
    19: (37, 191, 227, 379, 457, 761),
    23: (47, 229, 643, 827, 1151, 1289, 1931),
    29: (173, 233, 347, 811, 2029, 4177, 6961, 7307),
    31: (61, 311, 557, 619, 1301, 1303, 1489),
    37: (223, 443, 593, 739, 1109, 1777, 2591, 6659),
}
seed = lcm(*(1260*q for q in seed_tests))
certificate = Path(__file__).with_suffix(".jsonl.gz")
target_bits = 15500


def jacobi(a, n):
    """Jacobi symbol for a positive odd denominator, which may be composite."""
    a %= n
    sign = 1
    while a:
        twos = (a & -a).bit_length() - 1
        a >>= twos
        if (twos & 1) and n % 8 in (3, 5):
            sign = -sign
        if a & n & 2:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def twice_trace37(t, n):
    z = 2*t % n
    d2 = (z*z - 2) % n
    d4 = (d2*d2 - 2) % n
    d5 = z*(d4 - d2 + 1) % n
    d9 = (d4*d5 - z) % n
    d10 = (d5*d5 - 2) % n
    d18 = (d9*d9 - 2) % n
    d19 = (d9*d10 - z) % n
    return (d18*d19 - z) % n


def verify_seed():
    for q, primes in seed_tests.items():
        period = 2520*q
        allowed = {j for j in range(1, period, 2) if q == 1 or j % 1260 in (1, 1259)}
        for p in primes:
            assert p > 2 and all(p % i for i in range(2, isqrt(p)+1))
            u, v = 1, 0
            passing = []
            while not passing or (u, v) != (1, 0):
                passing.append(jacobi(5+2*twice_trace37(v, p), p) != -1)
                u, v = (3*u+8*v) % p, (u+3*v) % p
                assert len(passing) <= period
            assert period % len(passing) == 0
            allowed = {j for j in allowed if passing[j % len(passing)]}
        assert allowed == {1, period//2-1, period//2+1, period-1}


def restrict(flags, q, previous, k, root):
    n = k*previous*q + 1
    assert n % 2 and 0 < root < n and root*root % n == 8 % n
    assert seed % k == 0 and gcd(k, q) == 1
    beta = (3 + root) % n
    stride = pow(beta, k*previous, n)
    assert pow(stride, q, n) == 1
    step = pow(stride, pow(k, -1, q), n)
    inverse = pow(step, -1, n)
    multiplier = (step + inverse) % n
    v0 = 1
    v1 = (beta*step - (3-root)*inverse) * pow(2*root, -1, n) % n
    removed = 0
    for d in range(1, q):
        mask = flags[d]
        if mask:
            four_t = 2*twice_trace37(v1, n)
            if mask & 1 and jacobi(5+four_t, n) == -1:
                flags[d] ^= 1
                removed += 1
            if mask & 2 and jacobi(5-four_t, n) == -1:
                flags[d] ^= 2
                removed += 1
        v0, v1 = v1, (multiplier*v1-v0) % n
    assert v1 == 1
    return removed


def next_witnesses(q, previous, cofactors):
    for k in cofactors:
        n = k*previous*q + 1
        if k % q == 0 or n % 8 != 7:
            continue
        if any(n != p and n % p == 0 for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)):
            continue
        root = pow(8, (n+1)//4, n)
        if root*root % n != 8 % n:
            continue
        stride = pow(3+root, k*previous, n)
        if stride != 1 and pow(stride, q, n) == 1:
            yield k, root


def generate():
    cofactors = [k for k in range(2, 100001, 4) if seed % k == 0]
    modulus = seed
    with gzip.open(certificate, "wt", encoding="ascii") as out:
        for q in range(3, 4000, 2):
            if any(q % p == 0 for p in range(3, isqrt(q)+1, 2)):
                continue
            previous = 1
            while modulus % (q*previous) == 0:
                previous *= q
            while (q*previous).bit_length() <= 100:
                flags = bytearray([3])*q
                missing = 2*(q-1)
                witnesses = []
                for k, root in next_witnesses(q, previous, cofactors):
                    removed = restrict(flags, q, previous, k, root)
                    if removed:
                        witnesses.append([k, root])
                        missing -= removed
                    if not missing:
                        break
                if missing:
                    break
                out.write(json.dumps([q, previous, witnesses], separators=(",", ":")) + "\n")
                previous *= q
                modulus *= q
                if modulus.bit_length() > target_bits:
                    return
            if q % 50 < 5:
                print("Reached prime", q, "and", modulus.bit_length(), "modulus bits", flush=True)
    raise ArithmeticError("The selected range did not attain the required modulus")


def verify():
    modulus = seed
    steps = witnesses = 0
    with gzip.open(certificate, "rt", encoding="ascii") as src:
        for line in src:
            q, previous, rows = json.loads(line)
            assert q >= 3 and q % 2 and all(q % p for p in range(2, isqrt(q)+1))
            expected = 1
            while modulus % (q*expected) == 0:
                expected *= q
            assert previous == expected
            flags = bytearray([3])*q
            for k, root in rows:
                assert restrict(flags, q, previous, k, root) > 0
            assert not any(flags[1:]) and flags[0] == 3
            modulus *= q
            steps += 1
            witnesses += len(rows)
    assert modulus > 2**target_bits
    print(steps, "lifts,", witnesses, "witnesses, final modulus bit length", modulus.bit_length())


def verify_height_constants():
    assert 2**39 + 1 == 3**2 * 2731 * 22366891
    assert 2**35 + 1 == 3 * 11 * 43 * 281 * 86171
    for p in (3, 11, 43, 281, 2731, 86171, 22366891):
        assert all(p % i for i in range(2, isqrt(p)+1))
    lower_e = Fraction(2718, 1000)
    assert (96*37**3)**148 * 2**1258 < lower_e**3160
    assert 22366891**8 < lower_e**136
    assert 3160**295 * 136**64 < lower_e**(4275-1580)
    assert (16*296*212)**430 < lower_e**5950
    assert 4276 < lower_e**9 and 297 < lower_e**10
    assert (2**15500-1) * 4**10380 > 11**10380


if __name__ == "__main__":
    for n in (7, 15, 23, 31, 71):
        for a in range(n):
            assert jacobi(a*a, n) == int(gcd(a, n) == 1)
            x, y = 2, 2*a
            for _ in range(36):
                x, y = y, (2*a*y-x) % n
            assert y % n == twice_trace37(a, n)
    verify_height_constants()
    verify_seed()
    if sys.argv[1:] == ["--generate"]:
        generate()
    else:
        assert not sys.argv[1:]
        verify()

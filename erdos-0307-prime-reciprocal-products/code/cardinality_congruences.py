"""Check the cardinality residues for an odd last prime in Bado's equation."""

from itertools import combinations
from math import isqrt, prod

from check_witness import is_prime, witness_identities


def tail_class(core, partner_size):
    """Return the necessary (residue, modulus), or None for impossible parity."""
    if 2 in core:
        if partner_size % 2:
            return None
        h = len(core)  # Number of odd primes after the last prime is included.
        return (partner_size - 2 * h * h - 3 * h - sum(core)) % 8, 8
    size = len(core) + 1
    if size % 2:
        if partner_size % 2 == 0:
            return None
        return (size + partner_size - 1 - sum(core)) % 8, 8
    weighted_sum = sum(p - 4 * (p % 4 == 3) for p in core)
    target = (4 * partner_size + 2 * size - 6 - weighted_sum) % 32
    return (target + 4 * (target % 4 == 3)) % 32, 32


def jacobi(a, n):
    sign = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def check_residues():
    primes = [p for p in range(2, 48) if is_prime(p)]
    checked = 0
    for size in range(2, 8):
        for member in combinations(primes, size):
            m = prod(member)
            e = sum(m // p for p in member)
            if e % 4 == 0:
                continue
            v, derivative = (e, m) if e % 2 else (e // 2, (m - e // 2) // 2)
            symbol = jacobi(derivative, v)
            assert symbol in (-1, 1)
            partner_size = (1 + v * (derivative - 1) + 2 * (1 - symbol) + (e % 2 == 0)) % 8
            for p in member:
                if p != 2:
                    residue, modulus = tail_class(tuple(q for q in member if q != p), partner_size)
                    assert p % modulus == residue
            checked += 1
    # In these exact Bado pairs the distinguished entry is 1.
    for core, partner in [((5,), (2, 3)), ((41,), (2, 3, 7)),
                          ((3, 11, 331), (2, 5, 1559)), ((47057,), (2, 3, 11, 23, 31))]:
        d, e = prod(core), prod(partner)
        assert sum(e // q for q in partner) == d and d + sum(d // p for p in core) == e
        residue, modulus = tail_class(core, len(partner))
        assert residue == 1 % modulus
    print(f"Cardinality residues agree with the Jacobi calculation on {checked:,} prime lists.")


def check_divisibility_threshold():
    last = 453_329
    sieve = bytearray([1]) * (last + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(last) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes((last - p * p) // p + 1)
    primes = [p for p, selected in enumerate(sieve) if selected]
    scale = 2**80
    lower = sum(scale // p for p in primes[:-1])
    assert len(primes) == 37_963 and primes[-1] == last
    assert (lower + len(primes) - 1)**2 < 8 * scale**2 < (lower + scale // last)**2
    print("Through 37,962 primes, mutual divisibility implies both exact identities.")


def check_deviations():
    primes = [p for p in range(3, 32) if is_prime(p)]
    checked = 0
    for size in range(1, 6):
        for member in combinations(primes, size):
            m = prod(member)
            dm = sum(m // p for p in member)
            weighted = sum(p - 4 * (p % 4 == 3) for p in member)
            for b in range(-32, 1):
                if (dm - b * m) % 4 != 2:
                    continue
                v = (dm - b * m) // 2
                dv = (m - (2 * b + 1) * v) // 2
                # Count residue from the odd factor's Jacobi formula.
                partner_size = (2 + v * (dv - 1) + 2 * (1 - jacobi(dv, v))) % 8
                difference = (weighted - 4 * partner_size - 2 * size + 6) % 32
                assert (difference == 0) == (b % 32 == 0)
                if b % 4 == 0:
                    assert difference == (3 * b) % 32
                checked += 1
    print(f"Deviation criterion agrees with {checked:,} signed Jacobi calculations.")


def check_local_tests():
    primes = (2, 3, 5, 7, 11, 13, 17)
    lifted_hits = 0
    for size in range(2, len(primes) + 1):
        for support in combinations(primes, size):
            for mask in range(1, 1 << (size - 1)):
                p = tuple(s for i, s in enumerate(support) if mask & (1 << i))
                q = tuple(s for s in support if s not in p)
                (dm, n), (dn, m) = witness_identities(p, q)
                error = dm * dn - m * n
                lifted = []
                for s in support:
                    num, den = (dn, n) if s in p else (dm, m)
                    residue = num * pow(den, -1, s * s) % (s * s)
                    assert (residue % s == 0) == (error % s == 0)
                    assert (residue == s) == (error % (s * s) == 0)
                    lifted.append(residue == s)
                lifted_hits += sum(lifted)
                assert all(lifted[size // 2:]) == (dm == n and dn == m)
    assert lifted_hits > 0
    assert 31 * pow(30, -1, 31**2) % 31**2 == 31**2 - 31
    print(f"Local tests agree with exact arithmetic, including {lifted_hits} prime-square hits.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the calculations.")
    check_residues()
    check_divisibility_threshold()
    check_deviations()
    check_local_tests()

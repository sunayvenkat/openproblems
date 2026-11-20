"""Necessary full two-descent tests for the prescribed odd-block coordinate."""

from itertools import combinations
from math import prod


def squarefree_primes(n):
    primes = set()
    candidate = 2
    while candidate * candidate <= n:
        while n % candidate == 0:
            n //= candidate
            primes ^= {candidate}
        candidate = 3 if candidate == 2 else candidate + 2
    if n > 1:
        primes.add(n)
    return primes


def local_class(n, p):
    exponent = 0
    while n % p == 0:
        n //= p
        exponent ^= 1
    return p**exponent * (n % (8 if p == 2 else 3))


def allowed_classes(u, v, p, exponent):
    """Return the squareclasses passing the two quadric tests mod p^exponent."""
    modulus = p**exponent
    squares = {z * z % modulus for z in range(modulus)}
    representatives = (1, 3, 5, 7, 2, 6, 10, 14) if p == 2 else (1, 2, 3, 6)
    multiples = {c: {c * z % modulus for z in squares} for c in representatives}
    classes = set()
    for z in range(modulus):
        charts = [(z, 1)]
        if z % p == 0:
            charts.append((1, z))
        for x, y in charts:
            f = (x*x - v*y*y) % modulus
            g = (4*v*y*y - x*x) % modulus
            for c in representatives:
                if f in multiples[c] and g in multiples[local_class(u*c, p)]:
                    classes.add(c)
    return classes


def legendre_one(n, p):
    return pow(n % p, (p - 1)//2, p) == 1


def surviving_classes(primes_u, primes_v):
    u, v = prod(primes_u), prod(primes_v)
    primelist = sorted({2, 3} | primes_u | primes_v)
    allowed2 = allowed_classes(u, v, 2, 8)
    allowed3 = allowed_classes(u, v, 3, 4)
    survivors = []
    for length in range(len(primelist) + 1):
        for primes_c in combinations(primelist, length):
            c = prod(primes_c)
            if local_class(c, 2) not in allowed2 or local_class(c, 3) not in allowed3:
                continue
            for p in primelist:
                if p <= 3:
                    continue
                c_unit = c//p if p in primes_c else c
                if p in primes_u:
                    symbol = 3 * v * c_unit * (u//p if p in primes_c else 1)
                else:
                    symbol = c_unit * (-v//p if p in primes_c else 1)
                if not legendre_one(symbol, p):
                    break
            else:
                survivors.append(c)
    return survivors


if __name__ == "__main__":
    real, coefficient = [1, 3], [0, 1]
    for k in range(2, 13):
        real.append(6 * real[-1] - real[-2])
        coefficient.append(6 * coefficient[-1] - coefficient[-2])
    for j in range(3, 24, 2):
        k = (j - 1)//2
        # (V_j-1)/2 = U_{k+1}V_k and (V_j+1)/2 = U_k V_{k+1}.
        u = squarefree_primes(real[k+1]) ^ squarefree_primes(coefficient[k])
        v = squarefree_primes(real[k]) ^ squarefree_primes(coefficient[k+1])
        assert not u & v
        passing = surviving_classes(u, v)
        print(f"j={j:2d}, u={prod(u)}, v={prod(v)}, surviving classes={len(passing)}")
        if j in (3, 13, 19, 23):
            assert not passing
        if j == 5:
            # The odd-block point at start 33 has -33*35 as its first class.
            assert 70 in passing

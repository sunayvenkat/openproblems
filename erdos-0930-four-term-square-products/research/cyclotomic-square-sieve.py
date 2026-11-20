"""Check the quadratic reciprocity identity and the two prime-modulus counts."""

from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path


pell = run_path(str(Path(__file__).with_name("search_four_blocks.py")))
chebyshev = pell["chebyshev"]
pell_eight = pell["pell_eight"]


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def primitive_factor(d, total):
    factors = {}
    for m in range(1, d + 1):
        if d % m == 0:
            proper = prod(v for e, v in factors.items() if m % e == 0)
            factors[m], remainder = divmod(total(m), proper)
            assert remainder == 0
    return factors[d]


def symbol_at_base(t, r, d, modulus):
    inverse = pow(r, -1, d)
    if inverse % 2 == 0:
        inverse += d
    z = pow(2, inverse, modulus)
    return jacobi(z * z + 2 * t * z + 1, modulus)


def reciprocity_checks():
    hits = Counter()
    for d in (5, 6, 7, 8, 10, 11, 13, 14, 15, 16, 21, 22, 24, 25,
              28, 32, 40, 56, 64, 72, 80, 88, 104, 120, 128):
        modulus = primitive_factor(d, lambda m: abs((-2)**m - 1))
        assert gcd(d, modulus) == 1
        for t in range(3, 82, 2):
            square = primitive_factor(d, lambda m: 2 * (chebyshev(t, m) - 1))
            norm = isqrt(square)
            assert norm * norm == square
            while norm % 2 == 0:
                norm //= 2
            for r in range(1, 46):
                if gcd(r, d) == 1:
                    direct = jacobi(5 + 4 * chebyshev(t, r), norm)
                    assert direct == symbol_at_base(t, r, d, modulus)
                    hits[direct] += 1
    assert set(hits) == {-1, 0, 1}
    return hits


def check_both_indices():
    prime = 43
    assert pell_eight(22, prime) == (42, 0) and pell_eight(44, prime) == (1, 0)
    assert [pell_eight(j, prime)[1] for j in (7, 15)] == [14, 14]
    roots = [u for u in range(1, prime) if (u * u - 28 * u + 1) % prime == 0]
    assert roots == [32, 39]
    assert all(pow(u, 7, prime) == 42 and pow(u, 2, prime) != 1 for u in roots)
    half_traces = {(pow(2, -1, prime) * (u + pow(u, -1, prime))) % prime
                   for u in range(1, prime) if pow(u, 7, prime) == 42 and u != 42}
    assert half_traces == {12, 14, 39}
    exponents = (1, 3, 5)
    surviving_bases = {t for t in half_traces for h in exponents
                       if chebyshev(t, h) % prime == 14
                       and symbol_at_base(t, 2 * h, 7, prime) >= 0}
    assert surviving_bases == {14}
    residues = [(5 + 4 * chebyshev(14, r)) % prime for r in exponents]
    assert residues == [18, 10, 32]
    assert [jacobi(v, prime) for v in residues] == [-1, 1, -1]
    assert symbol_at_base(14, 3, 7, prime) == -1


def balancing_checks():
    levels = ((16, 257, 64), (32, 65537, 4096))
    for d, prime, period in levels:
        assert pell_eight(period, prime) == (1, 0)
        assert pell_eight(period // 2, prime) != (1, 0)
    histogram = Counter()
    rejected = []
    later_level_only = []
    for j in range(1, 4096, 2):
        choices = set(range(1, 16, 2))  # odd residues modulo 32, up to sign
        for d, prime, _ in levels:
            t = pell_eight(j, prime)[1]
            allowed = {r for r in range(1, 16, 2)
                       if symbol_at_base(t, r, d, prime) >= 0}
            if d == 32 and not allowed:
                later_level_only.append(j)
            choices &= allowed
        histogram[len(choices)] += 1
        if not choices:
            rejected.append(j)
        if j == 5:
            assert 1 in choices and pell_eight(j) == (3363, 1189)
    assert later_level_only == [637, 1411, 2685, 3459]
    assert histogram == {0: 198, 1: 536, 2: 652, 3: 404, 4: 158,
                         5: 56, 6: 20, 7: 16, 8: 8}
    assert 107 in rejected
    assert sum(j % 4 == 3 for j in rejected) == 82
    for (d, prime, _), residue in zip(levels, (198, 57246)):
        t = pell_eight(107, prime)[1]
        assert (5 + 4 * chebyshev(t, 41)) % prime == residue
        assert jacobi(residue, prime) == 1 and symbol_at_base(t, 41, d, prime) == -1
    return histogram


if __name__ == "__main__":
    check_both_indices()
    print("Exact reciprocity checks by symbol:", dict(sorted(reciprocity_checks().items())))
    print("Odd balancing classes by surviving exponent count:", dict(sorted(balancing_checks().items())))

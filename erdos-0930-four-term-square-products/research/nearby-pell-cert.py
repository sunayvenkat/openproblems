"""Small and 17-smooth squarefree parts near four-block odd marks.

Python 3 with python-flint. All certificate bounds are checked by integer
determinants after the lattice basis has been returned. Run without -O.
"""

from decimal import Decimal, localcontext
from functools import cache
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import fmpz_mat


FINE = 10**510
SCALES = ((10**450, 10**82), (10**82, 10**18))


@cache
def scaled_log(scale, a, b=0, d=0):
    """Return an integer within 1 of scale times log(a+b sqrt(d))."""
    root = isqrt(d * FINE**2)
    low, high = a * FINE + b * root, a * FINE + b * (root + 1)
    with localcontext() as ctx:
        ctx.prec = 570
        lo = (Decimal(low) / FINE).ln().next_minus()
        hi = (Decimal(high) / FINE).ln().next_plus()
        center = (lo * scale).to_integral_value()
        assert center - 1 < (lo * scale).next_minus()
        assert (hi * scale).next_plus() < center + 1
        return int(center)


def convergents(d):
    a0 = isqrt(d)
    m, q, a = 0, 1, a0
    p0, p1, q0, q1 = 0, 1, 1, 0
    while True:
        p0, p1 = p1, a * p1 + p0
        q0, q1 = q1, a * q1 + q0
        yield p1, q1
        m = q * a - m
        q = (d - m * m) // q
        a = (a0 + m) // q


def norm_nine(d, b):
    yield 3, 0
    if d % 3 != 1:
        return
    if d < 82:
        possibles = ((isqrt(9 + d * v**2), v) for v in range(1, 3 * b))
    else:
        possibles = convergents(d)
    for u, v in possibles:
        if v >= 3 * b:
            break
        if u**2 == 9 + d * v**2:
            yield u, v


def test_basis(logs, coefficient):
    size = len(logs)
    rows = [[int(i == j) for j in range(size)] + [logs[i]] for i in range(size)]
    basis = fmpz_mat(rows)
    reduced, change = basis.lll(transform=True)
    assert abs(change.det()) == 1 and reduced == change * basis
    gram = reduced * reduced.transpose()
    previous = 1
    least = 1000
    for end in range(1, size + 1):
        minor = fmpz_mat([[gram[i, j] for j in range(end)] for i in range(end)])
        determinant = int(minor.det())
        assert determinant > (10 * coefficient)**2 * previous
        least = min(least, isqrt(determinant // previous).bit_length() - 1)
        previous = determinant
    return least


def squarefree_part(n):
    d = 1
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            n //= p
            d = d // p if d % p == 0 else d * p
    return d * n


def add_starts(starts, centers, d, k, unit, seed):
    a, b = unit
    u, v = seed
    while u <= 2 * 10**200 + 9:
        if (u - k) % 2 == 0 and v % 2 == 0:
            x = (u - k) // 2
            assert 4 * x * (x + k) == d * v**2
            for i in range(4 - k):
                if x - i > 10**8:
                    starts.add(x - i)
            if 10**8 - 100 < x < 10**100 + 101:
                centers.add(x)
        u, v = u * a + d * v * b, u * b + v * a


def main():
    count, least = 0, [1000, 1000]
    starts = set()
    centers = set()
    divisors = [1]
    for prime in (2, 3, 5, 7, 11, 13, 17):
        divisors += [d * prime for d in divisors]
    fields = set(divisors[1:]) | {d for d in range(2, 33) if squarefree_part(d) == d}
    for d in sorted(fields):
        a, b = next((p, q) for p, q in convergents(d) if p**2 - d * q**2 == 1)
        assert a.bit_length() <= 50 and b * b * d < a * a
        bases = [(1, 1, 2), (2, 0, 0)]
        if d != 2:
            bases.append((a, b, d))
        else:
            assert (a, b) == (3, 2)
        add_starts(starts, centers, d, 1, (a, b), (1, 0))
        add_starts(starts, centers, d, 2, (a, b), (2, 0))
        for u, v in norm_nine(d, b):
            assert u < 3 * 2**51 and u * u == 9 + d * v * v
            for index, (scale, coefficient) in enumerate(SCALES):
                logs = [scaled_log(scale, *base) for base in bases + [(u, v, d)]]
                least[index] = min(least[index], test_basis(logs, coefficient))
            add_starts(starts, centers, d, 3, (a, b), (u, v))
            count += 1
    print(f'{len(fields)} fields, {count} representatives, shortest bounds (bits) {least}')
    original = min(squarefree_part((33 + a) * (33 + b)) for a in range(4) for b in range(a + 1, 4))
    nearby = min((squarefree_part(x * (x + k)), x, k) for x in range(28, 39) for k in range(1, 4))
    assert original == 33
    print(f'Known pair: original minimum {original}, neighborhood minimum {nearby}')
    sieve = run_path(str(Path(__file__).with_name('mixed-search.py')))
    print(f'Original-block candidate starts above 10^8: {len(starts)}')
    little = set()
    wheel_primes = (7, 11, 13, 17)
    wheel = 7 * 11 * 13 * 17
    first = [(p, sieve['unrestricted_residues'](p)) for p in wheel_primes]
    residues = [n for n in range(wheel) if all(row[n % p] for p, row in first)]
    for x in centers:
        for a in (x - 100, x + 100):
            if a == x + 100 and (x - 100) // wheel == a // wheel:
                continue
            base = a - a % wheel
            for residue in residues:
                n = base + residue
                if x - 100 <= n <= x + 100 and n > 10**8:
                    little.add(n)
    print(f'Power-window centers: {len(centers)}, candidates after first four primes: {len(little)}')
    last_actual = None
    for prime in sieve['FIELD']['small_primes'](3, 30000):
        row = sieve['unrestricted_residues'](prime)
        if 0 in row:
            starts = {o for o in starts if row[o % prime]}
            little = {o for o in little if row[o % prime]}
        if not starts and last_actual is None:
            last_actual = prime
        if not starts and not little:
            print(f'No actual-block candidate through {last_actual}; no power-window candidate through {prime}.')
            break
    assert not starts and not little


if __name__ == '__main__':
    main()

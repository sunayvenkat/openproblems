"""Exact checks for the rotation gcd factorization. Run with Python 3.9+."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod


def quadratic(x, y):
    return x*x + x*y + y*y


def kappa(first, second):
    a, b = first
    c, d = second
    content = gcd(a, b, c, d)
    raw = gcd(quadratic(a, c), quadratic(b, d), a*b - c*d)
    value, remainder = divmod(raw, content**2)
    assert remainder == 0
    return value // gcd(3, value)


def check_box(limit=320):
    fibers = defaultdict(list)
    for a in range(1, limit + 1):
        for b in range(a, limit + 1):
            fibers[a**3 + b**3].append((a, b))
    common_gcds = Counter()
    classes = Counter()
    inputs = []
    for n, marks in fibers.items():
        for first, second in combinations(marks, 2):
            inputs.append(n)
            common = gcd(*first, *second)
            common_gcds[common] += 1
            reduced = n // common**3
            residue = reduced % 9
            group = "divisible by 3" if reduced % 3 == 0 else f"+/-{min(residue, 9-residue)} mod 9"
            classes[group] += 1
            s, t = sum(first), sum(second)
            exponent = 2 if residue in (2, 7) else 1
            rotation_product = kappa(first, second) * kappa(first, second[::-1])
            assert rotation_product * 3**exponent * common**2 * lcm(s, t) == n + s*t*(s+t)
    assert set(classes) == {"divisible by 3", "+/-1 mod 9", "+/-2 mod 9"}
    assert min(common_gcds) == 1 < max(common_gcds)
    assert kappa((1, 12), (9, 10)) == 13 and 1729 % 13 == 0
    assert kappa((64, 94), (1, 103)) == 73 and 1092728 % 73 != 0
    assert kappa((228, 423), (255, 414)) == kappa((228, 423), (414, 255)) == 13
    print(f"Coordinates through {limit}: {len(inputs)} comparisons on {len(set(inputs))} inputs, "
          f"{min(inputs)} through {max(inputs)}.")
    print(f"Common gcd 1 in {common_gcds[1]}, larger in {len(inputs)-common_gcds[1]}, "
          f"maximum {max(common_gcds)}. Reduced-input classes: {dict(sorted(classes.items()))}.")


def family(r, t):
    a = t*t + 26*r*t + 84*r*r
    b = 12*t*t + 88*r*t + 168*r*r
    c = 9*t*t + 58*r*t + 84*r*r
    d = 10*t*t + 80*r*t + 168*r*r
    f1 = 13*t*t + 114*r*t + 252*r*r
    f2 = 19*t*t + 138*r*t + 252*r*r
    f3 = t*t + 6*r*t + 12*r*r
    k = 13*t*t + 98*r*t + 196*r*r
    ell = 7*t*t + 54*r*t + 108*r*r
    z = 2*t*(t + 4*r)
    return (a, b), (c, d), (7, f1, f2, f3), k, ell, z


def check_family_identities():
    # Each difference of the two sides has degree at most six in each variable.
    # Seven distinct evaluations in each variable prove the polynomial identity.
    for r, t in product(range(7), repeat=2):
        (a, b), (c, d), factors, k, ell, z = family(r, t)
        assert (factors[1], factors[2]) == (a+b, c+d)
        assert a**3+b**3 == c**3+d**3 == prod(factors)
        assert quadratic(a, c) == k*ell and quadratic(b, d) == 4*k*ell
        assert a*b-c*d == -3*z*k and b-d == z

    # At p|t, L and K reduce to 108r² and 196r². At p|(t+4r) they
    # reduce to 4r² and 12r². Thus 42|r and (r,t)=1 give (K L,3z)=1.
    # A common coordinate prime would divide z and K L, and K is prime to 3.
    for r in range(42, 253, 42):
        for t in range(1, 100):
            if gcd(r, t) == 1:
                first, second, _, k, ell, z = family(r, t)
                assert gcd(k*ell, 3*z) == 1
                assert kappa(first, second) == k
    print("The seven-by-seven exact grid proves the displayed family identities "
          "by polynomial interpolation.")


def prime_factors(value):
    factors = []
    p = 2
    while p*p <= value:
        while value % p == 0:
            factors.append(p)
            value //= p
        p = 3 if p == 2 else p+2
    if value > 1:
        factors.append(value)
    return factors


def squarefree_factors(pieces):
    primes = sorted(p for piece in pieces for p in prime_factors(piece))
    return primes if len(set(primes)) == len(primes) else []


def find_example():
    """Minimize n in the positive 100-by-100 box, keeping 19 and 31 external."""
    hits = []
    for r, t in product(range(1, 101), repeat=2):
        if gcd(r, t) != 1:
            continue
        _, _, pieces, k, _, _ = family(r, t)
        n = prod(pieces)
        if n % 19 == 0 or n % 31 == 0:
            continue
        if any(n % p and (k % p or k % (p*p) == 0) for p in (7, 13, 19, 31)):
            continue
        if squarefree_factors(pieces):
            hits.append((n, r, t))
    assert hits
    _, r, t = min(hits)
    return r, t


def check_full_fiber(r, t):
    first, second, pieces, k, _, _ = family(r, t)
    n = prod(pieces)
    primes = squarefree_factors(pieces)
    assert primes and prod(primes) == n
    divisors = [1]
    for p in primes:
        divisors += [p*d for d in divisors]
    marks = []
    for s in divisors:
        discr, rem = divmod(4*(n//s) - s*s, 3)
        if rem or discr < 0:
            continue
        delta = isqrt(discr)
        if delta*delta == discr and (s-delta) % 2 == 0 and delta < s:
            a, b = (s-delta)//2, (s+delta)//2
            assert a**3+b**3 == n
            marks.append((a, b))
    expected = sorted([tuple(sorted(first)), tuple(sorted(second))])
    assert sorted(marks) == expected
    mods = kappa(first, second), kappa(first, second[::-1])
    assert mods == (k, 1)
    # p_* is the first good split prime for which every product A_i B_i differs.
    for p in range(7, 1000, 6):
        if n % p == 0 or prime_factors(p) != [p]:
            continue
        residues = {a*b % p for a, b in marks}
        if len(residues) == len(marks):
            break
        if p <= 31:
            assert k % p == 0 and k % (p*p) != 0
            root = next(w for w in range(2, p) if quadratic(w, 1) % p == 0)
            a, b = first
            assert tuple(x % p for x in second) in {
                (root*a % p, root**2*b % p), (root**2*a % p, root*b % p)}
    else:
        raise AssertionError("No distinguishing prime below 1000")
    assert p == 37
    print(f"r={r}, t={t}, n={n} = {' * '.join(map(str, primes))}")
    print(f"Full fiber {sorted(marks)}, M={len(marks)}, "
          f"kappas={mods}, K factors={prime_factors(k)}, p_*={p}.")


if __name__ == "__main__":
    check_box()
    check_family_identities()
    small = find_example()
    assert small == (9, 79)
    check_full_fiber(*small)
    check_full_fiber(252, 445)

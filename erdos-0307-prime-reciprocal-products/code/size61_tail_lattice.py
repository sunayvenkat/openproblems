"""Recover all opposite-side tails above a height using polynomial divisibility."""

from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, log2, prod

from flint import fmpz_mat, fmpz_poly

from size61_height import check_convergent_splits, opposite_tails
from size61_large_fourth import bounded_partners
from test_size61_progressions import mass, prime_table


HEIGHT = 10**275


def short_roots(d, derivative, center, bound, lower, upper, params):
    """Find every offset possible for a divisor in [lower, upper], or fail explicitly."""
    n, r, s = params
    weights = []
    for j in range(n):
        if j <= r - s:
            weights.append(bound**j * upper**(r - s - j))
        else:
            den = lower**(j - r + s)
            weights.append((bound**j + den - 1) // den)
    x = fmpz_poly([0, 1])
    f = x + center % d
    g = x + (center - derivative) % d
    basis = fmpz_mat(n, n)
    for j in range(n):
        power = 0
        while max(r - power, 0) + max(s - power, 0) > j:
            power += 1
        i, k = max(r - power, 0), max(s - power, 0)
        poly = d**power * f**i * g**k * x**(j - i - k)
        for col in range(j + 1):
            basis[j, col] = poly[col] * weights[col]

    roots = certified_integer_roots(basis, weights, d**r)
    return [h for h in roots if abs(h)*lower <= bound
            and (center + h) * (center + h - derivative) % d == 0]


def certified_integer_roots(basis, weights, limit):
    """Integer roots common to all rows whose weighted coefficient sum proves vanishing."""
    reduced, transform = basis.lll(transform=True)
    assert transform * basis == reduced
    common = None
    n = len(weights)
    for i in range(n):
        if not 0 < sum(abs(reduced[i, j]) for j in range(n)) < limit:
            continue
        coeffs = []
        for j, weight in enumerate(weights):
            value, remainder = divmod(reduced[i, j], weight)
            assert remainder == 0
            coeffs.append(value)
        poly = fmpz_poly(coeffs)
        common = poly if common is None else common.gcd(poly)
        if common.degree() == 0:
            return []
    if common is None:
        raise ArithmeticError("No polynomial certified this interval.")
    return [int(h) for h, _ in common.roots()]


def parameters(d, bound, lower, upper, max_degree):
    """Use a determinant estimate to pick a basis. Only the integer checks prove coverage."""
    ld, lc, lo, hi = map(log2, (d, bound, lower, upper))
    for n in range(3, max_degree + 1):
        best = None
        for r in range(1, n):
            for s in range(min(r, n-r) + 1):
                w = r - s
                twice_log_det = ((r*(r+1) + s*(s+1))*ld + n*(n-1)*lc +
                                 w*(w+1)*hi - (n-1-w)*(n-w)*lo)
                score = r*ld - twice_log_det/(2*n)
                if best is None or score > best[0]:
                    best = score, r, s
        if best[0] > 4 + n/4:
            return n, best[1], best[2]
    return None


def check_base(d, derivative, pool, height, cutoff):
    disc = derivative**2 - 4*d*d
    assert disc > 0
    counts = Counter()
    counts["convergent splits"] = check_convergent_splits(d, derivative, disc, pool, cutoff)
    root = isqrt(height * disc)
    lower = max(1, 9*root // (76*d*d))
    upper = isqrt(d)
    bound = 19*d**3 // (9*root) + 2*(upper + 1)
    centers = ((derivative + isqrt(disc)) // 2, (derivative - isqrt(disc)) // 2)
    pending = [(lower, upper)]
    while pending:
        lo, hi = pending.pop()
        params = parameters(d, bound, lo, hi, 10 if hi > 2*lo else 30)
        if params is None:
            middle = isqrt(lo*hi)
            if middle >= hi:
                raise ArithmeticError("No basis for a remaining divisor.")
            pending.extend([(lo, middle), (middle + 1, hi)])
            continue
        for center in centers:
            offsets = short_roots(d, derivative, center, bound, lo, hi, params)
            counts["lattices"] += 1
            counts["polynomial roots in range"] += len(offsets)
            for h in offsets:
                t = h + center
                b = gcd(t, d)
                a = d // b
                if not lo <= a <= hi or a <= 1 or abs(h)*a > bound:
                    continue
                da = sum(a // p for p in pool if a % p == 0)
                if b*da != t:
                    continue
                db = (derivative - t) // a
                xy = opposite_tails(a, da, b, db)
                if xy and min(xy) > cutoff and d*prod(xy) >= height:
                    raise ArithmeticError(f"Inspect possible tails for {a}, {b}, {xy}.")
    return counts


def certificate():
    pool = prime_table(793)
    cutoff = 10**9
    assert mass(pool[:61]) < Fraction(10, 9) + Fraction(9, 10)
    third = 3 // (2 - mass(pool[:58]))
    assert third == 2381
    # log(D/Pi_59) <= sqrt(277*t) (H_59-2+2/t); check endpoints by squaring.
    for t in (277, 2400):
        assert 277*t*(mass(pool[:59]) - 2 + Fraction(2, t))**2 < Fraction(8, 3)**2
    assert (15 * prod(pool[:59]) * cutoff)**2 < 10**247 < HEIGHT
    total = Counter()
    for d, derivative in bounded_partners(pool, 59, 2 - Fraction(2, cutoff)):
        assert 2*d*d < HEIGHT
        total.update(check_base(d, derivative, pool, HEIGHT, cutoff))
        total["bases"] += 1
    assert total["bases"] == 49961 and total["convergent splits"] == 1741
    assert total["polynomial roots in range"] == 0
    return total


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    # Make a root with a known split and check that the reduction recovers it.
    small = prime_table(71)
    d = prod(small)
    derivative = sum(d // p for p in small)
    a = prod(small[:6])
    t = (d // a) * sum(a // p for p in small[:6])
    assert 3 in short_roots(d, derivative, t-3, 8*a, a, a, (6, 4, 1))
    print(dict(certificate()), flush=True)
    print("Every size-61 witness has union product below 10^275.")

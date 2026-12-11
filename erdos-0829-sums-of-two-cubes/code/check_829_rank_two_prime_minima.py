"""Check denominator-prime minima on the eight full rank-two groups in EIS, Fig. 2."""

from math import gcd, isqrt


# Each entry is (x, y, z) for the Weierstrass point (x/z^2, y/z^3).
BASES = {
    19: ((156, 1908, 1), (228, 3420, 1)),
    37: ((84, 36, 1), (148, 1628, 1)),
    65: ((129, 567, 1), (156, 1404, 1)),
    124: ((372, 6696, 1), (2356, 114328, 1)),
    182: ((273, 2457, 1), (364, 5824, 1)),
    209: ((1596, 63612, 1), (532, 11476, 1)),
    218: ((1308, 47088, 1), (13881, 1534221, 5)),
    254: ((16257, 2072385, 2), (508, 10160, 1)),
}


def reduce_point(u, v, w):
    if w == 0:
        assert u == -v and u != 0
        return None
    common = gcd(gcd(u, v), w)
    if w < 0:
        common = -common
    return u // common, v // common, w // common


def fermat(d, point):
    x, y, z = point
    assert y**2 == x**3 - 432 * d**2 * z**6
    return reduce_point(36 * d * z**3 + y, 36 * d * z**3 - y, 6 * x * z)


def add(d, p, q):
    if p is None:
        return q
    if q is None:
        return p
    u, v, w = p
    a, b, c = q
    if p == q:
        return reduce_point(v * (2*u**3 + v**3), -u * (u**3 + 2*v**3), w * (v**3 - u**3))
    # Substitute s*p + t*q in the cubic and take the third intersection.
    left = u*u*a + v*v*b - d*w*w*c
    right = u*a*a + v*b*b - d*w*c*c
    return reduce_point(right*v - left*b, right*u - left*a, right*w - left*c)


def multiples(d, generator, limit):
    points = {0: None}
    for k in range(1, limit + 1):
        p = add(d, points[k - 1], generator)
        points[k] = p
        points[-k] = (p[1], p[0], p[2])
    return points


ROUNDS = 6
SCALE = 6 * 4**ROUNDS
HEIGHT_BITS = 1536


def height_bounds(point, rounds=ROUNDS):
    """Integer endpoints for SCALE times H/log(2), including the doubling tail."""
    u, v, _ = point
    a, b = -(u*v)**3, (u**3 + v**3)**2
    assert gcd(a, b) == 1
    for _ in range(rounds):
        a, b = a * (a - 2*b)**3, b * (4*a + b)**3
        g = gcd(gcd(a, 729), b)
        a, b = a // g, b // g
    bits = max(abs(a), abs(b)).bit_length()
    # log2(5832)/18 < 1. Scaled uncertainty in the limit is less than 6.
    unit = 4**(ROUNDS - rounds)
    return (bits - 7)*unit, (bits + 6)*unit


def linear_bounds(weights, intervals):
    lo = hi = 0
    for weight, (a, b) in zip(weights, intervals):
        lo += min(weight*a, weight*b)
        hi += max(weight*a, weight*b)
    return lo, hi


def remove_shared_primes(number, other):
    while (common := gcd(number, other)) > 1:
        number //= common
    return number


def check(d, basis):
    p, q = (fermat(d, x) for x in basis)
    intervals = [height_bounds(v) for v in (p, q, add(d, p, q))]
    (la, ua), (lb, ub), (ls, us) = intervals
    cross = max(abs(ls - ua - ub), abs(us - la - lb))
    det4 = 4*la*lb - cross**2
    assert det4 > 0
    # Smallest eigenvalue >= determinant / trace of the scaled Gram matrix.
    cutoff = SCALE * HEIGHT_BITS
    limit = isqrt(4 * (ua + ub) * cutoff // det4)
    aa, bb = multiples(d, p, limit), multiples(d, q, limit)
    rows = []
    for i in range(limit + 1):
        for j in range(1 if i == 0 else -limit, limit + 1):
            lo, hi = linear_bounds((i*i - i*j, j*j - i*j, i*j), intervals)
            if lo <= cutoff:
                u, v, w = add(d, aa[i], bb[j])
                assert u**3 + v**3 == d*w**3 and gcd(u, v) == 1
                for rounds in range(1, ROUNDS + 1):
                    if lo > cutoff or hi <= cutoff:
                        break
                    lower, upper = height_bounds((u, v, w), rounds)
                    lo, hi = max(lo, lower), min(hi, upper)
                assert lo > cutoff or hi <= cutoff, "unresolved height at the cutoff"
                if hi <= cutoff:
                    rows.append((lo, hi, (i, j), w, min(u, v) > 0))

    rows.sort()
    positive = integral = odd = 0
    failures = []
    unresolved = []
    for lo, hi, vector, w, is_positive in rows:
        if not is_positive:
            continue
        positive += 1
        if w == 1:
            integral += 1
            continue
        remaining = w
        for other_lo, _, other, den, _ in rows:
            if other_lo > min(hi, cutoff):
                break
            if other != vector:
                remaining = remove_shared_primes(remaining, den)
        if remaining > 1:
            odd += (isqrt(remaining)**2 != remaining)
            continue
        # A failure needs strictly shorter competitors, even in overlapping intervals.
        remaining = w
        for _, other_hi, _, den, _ in rows:
            if other_hi < lo:
                remaining = remove_shared_primes(remaining, den)
        if remaining == 1 and hi <= cutoff:
            failures.append((vector, w))
        else:
            unresolved.append((vector, w))
    return len(rows), positive, integral, odd, failures, unresolved


if __name__ == "__main__":
    taller, shorter = (103, 240, 7), (31, 246, 7)
    for u, v, w in (taller, shorter):
        assert u**3 + v**3 == 43489*w**3 and gcd(u, v) == 1
    assert height_bounds(taller)[0] > height_bounds(shorter)[1]
    totals = [0, 0, 0, 0]
    print("core  unsigned  positive  integral  odd-witness")
    for core, generators in BASES.items():
        unsigned, positive, integral, odd, failures, unresolved = check(core, generators)
        assert not failures and not unresolved and odd == positive - integral, (core, failures, unresolved)
        counts = [unsigned, positive, integral, odd]
        totals = [a + b for a, b in zip(totals, counts)]
        print(core, *counts, flush=True)
    print("total", *totals)

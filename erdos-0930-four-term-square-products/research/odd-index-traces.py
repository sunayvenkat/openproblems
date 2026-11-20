"""Exact trace separation and finite searches for individual odd prime indices."""
from itertools import product
from math import cos, floor, isqrt, pi

# A leading approximation only locates a test interval. All bounds are certified
# below by integer arithmetic, polynomial signs, and disjointness.
scale = 10**12


def cos_minpoly_sign(numerator, half_degree):
    # scale^k D_k(x) with D_k(2*cos(t)) = 2*cos(kt).
    previous, current = 2, numerator
    total = 1
    for _ in range(half_degree):
        total = scale * total + current
        previous, current = current, numerator*current - scale**2*previous
    return total


def mixed_trace_intervals(p, inverse_gap):
    half = (p - 1) // 2
    root = floor(2**(1/p) * scale)
    assert root**p < 2*scale**p < (root+1)**p
    gamma = [2*u*scale**(p-2) + u**(p-1) for u in (root, root+1)]
    roots = [floor(2*cos(2*pi*j/p)*scale) for j in range(1, half+1)]
    assert all(b+1 < a for a, b in zip(roots, roots[1:]))
    for a in roots:
        assert cos_minpoly_sign(a, half) * cos_minpoly_sign(a+1, half) < 0
    denominator = scale**p
    for signs in product((-1, 1), repeat=half):
        if all(s == 1 for s in signs):
            continue
        c = 1 + 2*sum(signs)
        low = scale + sum(min(s*a, s*(a+1)) for s,a in zip(signs,roots))
        high = scale + sum(max(s*a, s*(a+1)) for s,a in zip(signs,roots))
        limits = [c*g*u for g in gamma for u in (low, high)]
        least, greatest = min(limits), max(limits)
        k = least // denominator
        assert inverse_gap*(least-k*denominator) > denominator
        assert inverse_gap*((k+1)*denominator-greatest) > denominator


def target(v, p, modulus=0):
    before, current = 1, v
    for _ in range(1, p):
        before, current = current, 2*v*current-before
        if modulus:
            current %= modulus
    return 4*current + 5


def admissible(p, q):
    residues = {x*x % q for x in range(q)}
    return {v for v in range(q) if target(v, p, q) % q in residues}


def check(p, inverse_gap, cutoff):
    assert pow(2, p-1, p*p) != 1
    assert 34*p*p*inverse_gap < 4*cutoff
    mixed_trace_intervals(p, inverse_gap)
    wheel = 8*9*5*7*11
    starts = sorted(admissible(p, wheel))
    filters = [(q, admissible(p, q)) for q in (13, 17, 19, 23, 29, 31, 37, 41)]
    tested = 0
    hits = []
    for residue in starts:
        first = residue if residue else wheel
        for v in range(first, cutoff, wheel):
            if all(v % q in allowed for q, allowed in filters):
                tested += 1
                n = target(v, p)
                if isqrt(n)**2 == n:
                    hits.append(v)
    assert sorted(hits) == [1]
    print(f"p={p}, all {2**((p-1)//2)-1} mixed distances > 1/{inverse_gap}, "
          f"checked v<{cutoff}, final square tests={tested}, only v=1.")


if __name__ == "__main__":
    for parameters in [(5, 200, 100000), (7, 20, 10000), (11, 250, 300000),
                       (13, 125, 200000), (17, 500, 1250000), (19, 3000, 10000000),
                       (23, 3500, 16000000), (29, 26000, 190000000),
                       (31, 21000, 175000000)]:
        check(*parameters)


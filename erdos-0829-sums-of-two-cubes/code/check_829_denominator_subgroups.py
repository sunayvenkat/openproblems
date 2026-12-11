# Numeric attack on the facts used: subgroup (ultrametric) property of denominators on E': Y^2 - dY = X^3,
# and the relative-gcd repulsion log q(P-Q) >= log gcd(q(P),q(Q)).
from fractions import Fraction as F
from math import gcd, isqrt, log
import itertools, random, sys
d = int(sys.argv[1]) if len(sys.argv) > 1 else 1729
gens = [(1,12),(9,10)] if d == 1729 else eval(sys.argv[2])
a3 = -d
def phi(u, v): return (F(-u*v), F(u**3))
def neg(P): return None if P is None else (P[0], -P[1] - a3)
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0]:
        if P[1] + Q[1] + a3 == 0: return None
        lam = 3*P[0]**2 / (2*P[1] + a3)
    else: lam = (Q[1]-P[1]) / (Q[0]-P[0])
    nu = P[1] - lam*P[0]; x = lam*lam - P[0] - Q[0]
    return (x, -(lam*x + nu) - a3)
def mul(n, P):
    R, A = None, (P if n >= 0 else neg(P)); n = abs(n)
    while n:
        if n & 1: R = add(R, A)
        A = add(A, A); n >>= 1
    return R
def den(P):
    s = isqrt(P[0].denominator); assert s*s == P[0].denominator; return s
assert all(a**3 + b**3 == d for a, b in gens), 'generator not on curve'
G = [phi(F(a), F(b)) for a, b in gens]
pts = {}
B = 4
for c in itertools.product(range(-B, B+1), repeat=len(G)):
    if not any(c): continue
    R = None
    for ci, g in zip(c, G): R = add(R, mul(ci, g))
    if R is not None: pts[c] = R
keys = list(pts); random.seed(1)
viol = 0; checked = 0; nontriv = 0
for _ in range(4000):
    i, j = random.sample(keys, 2)
    P, Q = pts[i], pts[j]
    g = gcd(den(P), den(Q))
    for S in (add(P, neg(Q)), add(P, Q)):
        if S is None: continue
        checked += 1
        if den(S) % g: viol += 1
        if g > 1: nontriv += 1
assert viol == 0 and nontriv > 0, "subgroup property failed"
print(f"d={d}: {len(pts)} lattice points, {checked} sums/differences checked, {nontriv} with gcd>1, violations={viol}")

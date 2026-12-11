"""Checks for the fixed-rank CM exponent e_r = (r-1)(r+2)/(4(r+1)).

Part 1 (exact exponent algebra, fractions): the top per-level term T^(r-2) L^(1/(r+1)) meets the
  second-moment shell bound L^(1+r/2) T^(-r-2) at T1 = L^tau with value L^e_r; e_r = r/4 - 1/(2(r+1));
  T1 >= L^(1/4); every intermediate term T1^(k-2) L^(1-k/(r+2)), 3 <= k < r, and the inner terms
  L^(r/(r+2)) are strictly below L^e_r; comparison with the old higher-moment exponents.
Part 2 (arithmetic, exact): on E_d: Y^2 - dY = X^3 over F_p, p = 1 mod 3 good, the omega-closure J of
  the image S of rational points satisfies I <= J, J | gcd(e,h) e (e = exponent of S, h = smaller
  invariant factor), and J = I whenever E_d(F_p) is cyclic.
"""
from fractions import Fraction as F
from math import gcd

# ---------- Part 1 ----------
def old_exponent(r):
    best = F(r, 4)
    for j in range(2, r):
        if 2 * j < r:
            best = min(best, F(r * r * (r + 2), 4 * (r + 2 * j) * (r + 1 - j)))
    return best

for r in range(3, 13):
    tau = (1 + F(r, 2) - F(1, r + 1)) / (2 * r)          # crossover T1 = L^tau
    top = (r - 2) * tau + F(1, r + 1)                    # T1^(r-2) L^(1/(r+1))
    shell = 1 + F(r, 2) - (r + 2) * tau                  # L^(1+r/2) T1^(-r-2)
    e = F((r - 1) * (r + 2), 4 * (r + 1))
    assert top == shell == e, r
    assert F(r, 4) - e == F(1, 2 * (r + 1))
    assert tau >= F(1, 4)                                # B2 needs T >= A1 L^(1/4)
    assert F(r, r + 2) < e                               # inner terms carry only log(2L)
    for k in range(3, r):
        assert (k - 2) * tau + 1 - F(k, r + 2) < e, (r, k)
    # small-prime corollary: X = 2 sqrt(Y) L^(1/(2(r+1))) beats r/4 iff log_L Y < 4/(r+2) - 1/(r+1)
    ycrit = F(4, r + 2) - F(1, r + 1)
    val = lambda y: F(r * r - 4, 4 * r) + F(r + 2, 2 * r) * (y / 2 + F(1, 2 * (r + 1)))
    assert val(ycrit) == F(r, 4) and val(F(1, r + 1)) == e
    if r == 3:
        assert ycrit == F(11, 20)
    # square-free corollary: X = B L^(1/(r+1)) + (L^c/B)^(2/(r+2)), balanced in B
    c0 = F(r + 2, 2 * (r + 1))
    def sqf(c):
        logB = max(F(0), (2 * c - c0 * 2) / (r + 4))     # log_L B at the balance
        logX = max(F(1, r + 1) + logB, F(2, r + 2) * (c - logB))
        return F(r * r - 4, 4 * r) + F(r + 2, 2 * r) * logX
    cr = c0 + F(r * (r + 4), 2 * (r + 1) * (r + 2))
    assert sqf(cr) == F(r, 4) and sqf(c0) == e
    assert sqf(F(1)) == e + F(r + 2, r * (r + 4)) * (1 - c0)
    if r == 3:
        assert cr == F(23, 20) and sqf(F(1)) == F(5, 7)
    old = old_exponent(r)
    print(f"r={r}: e_r={e} ({float(e):.4f}), old={old} ({float(old):.4f}), "
          f"sharp lower={F(r, r + 2)}, {'new better' if e < old else 'old better'}")
    if r <= 6:
        assert e < old

# ---------- Part 2 ----------
def ec_add(P, Q, d, p):
    # y^2 + a3 y = x^3 with a3 = -d; None is the identity
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2 - d) % p == 0:
        return None
    if P == Q:
        lam = 3 * x1 * x1 * pow((2 * y1 - d) % p, -1, p) % p
    else:
        lam = (y2 - y1) * pow((x2 - x1) % p, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (-(lam * (x3 - x1) + y1) + d) % p
    return (x3, y3)

def span(gens, d, p):
    S = {None}
    frontier = [None]
    while frontier:
        new = []
        for P in frontier:
            for g in gens:
                Q = ec_add(P, g, d, p)
                if Q not in S:
                    S.add(Q); new.append(Q)
        frontier = new
    return S

def order(P, d, p):
    n, Q = 1, P
    while Q is not None:
        Q = ec_add(Q, P, d, p); n += 1
    return n

def primes(n):
    return [q for q in range(2, n) if all(q % s for s in range(2, int(q ** 0.5) + 1))]

d = 1729                                  # F_d: (1,12), (9,10); phi(u,v) = (-uv, u^3)
pts = [(1, 12), (9, 10)]
checked = noncyc = enlarged = 0
for p in primes(700):
    if p % 3 != 1 or d % p == 0:
        continue
    w = next(x for x in range(2, p) if pow(x, 3, p) == 1)
    allpts = [None] + [(x, y) for x in range(p) for y in range(p) if (y * y - d * y - x ** 3) % p == 0]
    N = len(allpts)
    expo = 1
    for P in allpts[1:]:
        o = order(P, d, p); expo = expo * o // gcd(expo, o)
    h = N // expo
    imgs = [((-u * v) % p, pow(u, 3, p)) for u, v in pts]
    S = span(imgs, d, p)
    I = len(S)
    J = len(span(imgs + [((w * x) % p, y) for x, y in imgs], d, p))
    e = 1
    for P in S:
        if P is not None:
            o = order(P, d, p); e = e * o // gcd(e, o)
    assert I <= J and J % I == 0 and (gcd(e, h) * e) % J == 0, (p, I, J, e, h)
    if h == 1:
        assert J == I, p
    else:
        noncyc += 1
        enlarged += J > I
    checked += 1
print(f"d=1729: {checked} good split primes < 700; {noncyc} noncyclic; "
      f"omega-closure enlarged the rational image at {enlarged} of them; all bounds hold.")
assert enlarged >= 1   # the enlargement is real (p = 157 in the CM note)
print("Fixed-rank CM exponent checks passed.")

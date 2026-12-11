"""Unembeddability proofs over R^3: python embed.py <n> <candidate file>

A graph is embeddable if its vertices map to pairwise non-collinear vectors of
R^3 with adjacent vertices orthogonal. Method (after Uijlen-Westerbaan): fix a
triangle as the standard basis, then place vertices one at a time. A vertex
with two placed neighbours is their cross product; a vertex with one placed
neighbour gets one new parameter. Leftover edges give polynomial equations.
A branch is DEAD when the equations are inconsistent, or when some pair of
placed vectors is collinear at every common zero of the equations. All
branches dead = unembeddable (a proof, up to trusting sympy). Anything else is
reported as UNDECIDED, never as embeddable.

Self-test: python embed.py selftest   (Peres' 33 vectors must not be refuted)
"""
import sys
from itertools import combinations, permutations, product
import sympy as sp
from scipy.optimize import linprog
from verify import decode

E3 = [(sp.Integer(1), 0, 0), (0, sp.Integer(1), 0), (0, 0, sp.Integer(1))]


def cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def positive(p, gens):
    """Sufficient test (never wrong when True) that p > 0 on all of R^k.
    Either every term is a positive multiple of a square and the constant is
    positive, or p = A x^2 + B x + C with 4AC - B^2 > 0 everywhere and A > 0 at
    the origin (then A never vanishes, so A > 0 everywhere)."""
    if not gens:
        return bool(p > 0)
    P = sp.Poly(p, *gens)
    if all(c > 0 and all(e % 2 == 0 for e in m) for m, c in P.terms()) and P.eval({g: 0 for g in gens}) > 0:
        return True
    for x in gens:
        if P.degree(x) == 2:
            A, B, C = sp.Poly(p, x).all_coeffs()
            if A.subs({g: 0 for g in gens}) > 0 and positive(sp.expand(4 * A * C - B**2), [g for g in gens if g != x]):
                return True
    return False


def nonneg(p, gens):
    """Sufficient test (never wrong when True) that p >= 0 on all of R^k: every
    term is a positive multiple of a square, or p = A x^2 + B x + C with
    A, C and 4AC - B^2 all >= 0 everywhere."""
    p = sp.expand(p)
    if not gens or p.is_number:
        return bool(p >= 0) if p.is_number else False
    P = sp.Poly(p, *gens)
    if all(c > 0 and all(e % 2 == 0 for e in m) for m, c in P.terms()):
        return True
    for x in gens:
        if P.degree(x) == 2:
            A, B, C = sp.Poly(p, x).all_coeffs()
            rest = [g for g in gens if g != x]
            if nonneg(A, rest) and nonneg(C, rest) and nonneg(4 * A * C - B**2, rest):
                return True
    return False


class Ideal:
    def __init__(self, eqs, params):
        self.eqs, self.params = eqs, params
        self.G = sp.groebner(eqs, *params, order="grevlex", domain=sp.QQ) if eqs and params else None
        self.one = any(sp.sympify(e).is_number and e != 0 for e in eqs) or (
            self.G is not None and (self.G.exprs == [1] or any(  # no real zero
                positive(g, params) or positive(-g, params) for g in self.G.exprs)))

    def nf(self, e):
        e = sp.expand(e)
        if self.G is None or e.is_number:
            return e
        return self.G.reduce(e)[1]

    def vec(self, v):
        """Reduce a vector and strip the common factor of its components.
        Dividing by the common factor is sound: where it vanishes the two
        vectors that defined v are collinear, so no embedding lives there."""
        v = [self.nf(c) for c in v]
        g = sp.gcd_list(v)
        if g != 0 and g != 1:
            v = [sp.cancel(c / g) for c in v]
        return tuple(v)


def even_cert(I):
    """Monomials that vanish at every real zero of I, or None. They are the
    support of some p = sum c_m m^2 in I with every c_m > 0: such a p is zero
    only where every m is. The support comes from an LP in floats; the
    certificate is then re-derived and checked in exact arithmetic."""
    if I.G is None:
        return None
    xs = [x for x in I.params if I.nf(x) != 0]
    mons = [sp.prod([x**e for x, e in zip(xs, es)]) for es in product(range(5), repeat=len(xs)) if sum(es) <= 4]
    nfs = [sp.Poly(I.nf(m**2), *I.params).as_dict() for m in mons]
    rows = sorted({k for d in nfs for k in d})
    A = [[float(d.get(r, 0)) for d in nfs] for r in rows] + [[1.0] * len(mons)]
    res = linprog([len(m.free_symbols) for m in mons], A_eq=A, b_eq=[0.0] * len(rows) + [1.0], method="highs-ds")
    if res.status != 0:
        return None
    S = [i for i, c in enumerate(res.x) if c > 1e-9]
    ns = sp.Matrix([[nfs[i].get(r, 0) for i in S] for r in rows]).nullspace() if rows else [sp.ones(len(S), 1)]
    if len(ns) != 1 or not (all(c > 0 for c in ns[0]) or all(c < 0 for c in ns[0])):
        return None
    return [mons[i] for i in S]


def real_factors(D, I):
    """Polynomials outside I, one of which vanishes at each real zero of D (D not in I).
    A factor whose terms are all positive multiples of squares vanishes only
    where each of its monomials does, so one variable of a monomial stands in for it."""
    out = []
    for f, _ in sp.factor_list(D)[1]:
        P = sp.Poly(f, *I.params)
        if all(c > 0 and all(e % 2 == 0 for e in m) for m, c in P.terms()):
            ms = [sp.prod([x**e for x, e in zip(I.params, m)]) for m in P.monoms()]
            ms = [m for m in ms if I.nf(m) != 0]  # not empty: otherwise f, hence D, is in I
            out += min(ms, key=lambda m: len(m.free_symbols)).free_symbols
        else:
            out.append(f)
    return out


def real_split(adj, vec, I):
    """Last resort before giving up: a monomial that vanishes at every real
    zero forces one of its variables to be zero there."""
    ms = even_cert(I)
    if ms is None:
        # g = A x^2 + B x + C with A >= 0 and D = 4AC - B^2 >= 0 everywhere:
        # 4A g = (2Ax + B)^2 + D, so D = 0 at every real zero of g
        # (where A = 0, D = -B^2 >= 0 forces B = 0 and again D = 0).
        for g in (I.G.exprs if I.G is not None else []):
            for x in I.params:
                if sp.degree(g, x) == 2:
                    A, B, C = sp.Poly(g, x).all_coeffs()
                    rest = [y for y in I.params if y != x]
                    for sg in (1, -1):
                        D = sp.expand(4 * A * C - B**2)
                        if I.nf(D) != 0 and nonneg(sg * A, rest) and nonneg(D, rest):
                            return all(dead(adj, vec, Ideal(I.eqs + [f], I.params), []) for f in real_factors(D, I))
        return False
    m = min(ms, key=lambda m: len(m.free_symbols))  # a constant m means no real zero at all
    return all(dead(adj, vec, Ideal(I.eqs + [x], I.params), []) for x in m.free_symbols)


def dead(adj, vec, I, todo, depth=0):
    """True if no real embedding extends this partial placement."""
    if I.one:
        return True
    # impose pending equations one at a time, branching over irreducible factors
    while todo:
        g = I.nf(todo[0])
        todo = todo[1:]
        if g == 0:
            continue
        if g.is_number:
            return True
        factors = [f for f, _ in sp.factor_list(g)[1]]
        return all(dead(adj, vec, Ideal(I.eqs + [f], I.params), todo, depth + 1) for f in factors)
    # split on a reducible basis element
    if I.G is not None:
        for g in I.G.exprs:
            fl = sp.factor_list(g)[1]
            if len(fl) > 1 or fl[0][1] > 1:
                rest = [e for e in I.G.exprs if e != g]
                return all(dead(adj, vec, Ideal(rest + [f], I.params), [], depth + 1) for f, _ in fl)
    vec = {v: I.vec(x) for v, x in vec.items()}
    if any(I.nf(dot(x, x)) == 0 for x in vec.values()):
        return True  # a real non-zero vector has x.x > 0
    for a, b in combinations(vec, 2):
        if all(I.nf(c) == 0 for c in cross(vec[a], vec[b])):
            return True  # a and b collinear on the whole solution set
    rest = [v for v in adj if v not in vec]
    if not rest:
        return real_split(adj, vec, I)
    v = max(rest, key=lambda x: len(adj[x] & vec.keys()))
    nb = sorted(adj[v] & vec.keys(), key=lambda u: sp.count_ops(vec[u]))
    if len(nb) >= 2:
        w = dict(vec)
        w[v] = I.vec(cross(vec[nb[0]], vec[nb[1]]))
        return dead(adj, w, I, [dot(w[v], vec[u]) for u in nb[2:]], depth)
    if len(nb) == 1:
        u = vec[nb[0]]
        ks = [k for k in range(3) if sp.sympify(u[k]).is_number and u[k] != 0]
        k = ks[0] if ks else min((k for k in range(3) if u[k] != 0), key=lambda k: sp.count_ops(u[k]))
        # if u[k] is not a constant the chart below misses the embeddings with u[k] = 0
        if not ks and not dead(adj, vec, Ideal(I.eqs + [u[k]], I.params), []):
            return False
        i, j = [x for x in range(3) if x != k]
        p, q = cross(u, E3[i]), cross(u, E3[j])  # independent where u[k] != 0
        a = sp.Symbol(f"a{len(I.params)}")
        I2 = Ideal(I.eqs, I.params + [a])
        w1 = dict(vec); w1[v] = tuple(sp.expand(p[c] + a * q[c]) for c in range(3))
        w2 = dict(vec); w2[v] = q
        return dead(adj, w1, I2, []) and dead(adj, w2, I, [])
    return False


def unembeddable(n, edges):
    adj = {v: set() for v in range(n)}
    for i, j in edges:
        adj[i].add(j); adj[j].add(i)
    # start from a triangle, or from an edge if the graph is triangle-free
    tri = next(((a, b, c) for a, b in edges for c in adj[a] & adj[b]), edges[0])
    return dead(adj, dict(zip(tri, E3)), Ideal([], []), [])


def selftest():
    s = sp.sqrt(2)
    rays = set()
    for base in [(0, 0, 1), (0, 1, 1), (0, 1, -1), (0, 1, s), (0, 1, -s),
                 (1, 1, s), (1, -1, s), (1, 1, -s), (-1, 1, s)]:
        for p in permutations(base):
            lead = next(c for c in p if c != 0)
            rays.add(tuple(sp.simplify(c * sp.sign(lead)) for c in p))
    rays = sorted(rays, key=str)
    assert len(rays) == 33, len(rays)
    edges = [(i, j) for i, j in combinations(range(33), 2) if sp.simplify(dot(rays[i], rays[j])) == 0]
    assert not unembeddable(33, edges), "refuted an embeddable graph"
    # triangle 0,1,2 plus a vertex adjacent to 0 and 1: it is forced onto vertex 2
    assert unembeddable(4, [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3)]), "missed a C4"
    print("selftest ok: Peres-33 graph (33 vertices, %d edges) not refuted" % len(edges))


if __name__ == "__main__":
    if sys.argv[1] == "selftest":
        selftest()
        sys.exit()
    n = int(sys.argv[1])
    graphs = [decode(n, l) for l in open(sys.argv[2]).read().split()]
    res = [unembeddable(n, e) for e in graphs]
    print(f"n={n}: {sum(res)} of {len(res)} candidates proved unembeddable over R^3; "
          f"undecided indices: {[i for i, r in enumerate(res) if not r]}")

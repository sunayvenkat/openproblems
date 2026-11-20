"""Exact interval interpolation for cubic projections of the ordered Erdos problem 931.

Usage: python cubic_grid_traces.py LATER_DEGREE LATER_LENGTH EARLIER_LENGTH
Outputs every possible first-trace degree and leading coefficient (binomial basis).
An earlier row may have one unrestricted trace. All others lie in [0,3(r-1)].
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb, cos, factorial, gcd, lcm, pi, prod
import sys


def bc(i, j):
    return comb(i, j) if i >= j else 0


def denominator_bound(k, d, hole):
    if hole is None or hole >= d + 1 or k - hole - 1 >= d + 1:
        return 1
    return gcd(*(bc(d + 1, hole - i) for i in range(k - d - 1)))


@lru_cache(None)
def dual_weights(nodes):
    d = len(nodes) - 1
    den = [prod(i - j for j in nodes if i != j) for i in nodes]
    q = lcm(*(abs(a) for a in den))
    return q, tuple(factorial(d) * q // a for a in den)


@lru_cache(None)
def node_patterns(nodes, j):
    if j == 0:
        return tuple((i,) for i in nodes)
    if len(nodes) == j + 1:
        return (nodes,)
    first, last = nodes[0], nodes[-1]
    # Approximation merely chooses valid interpolation inequalities. Every
    # inequality and every subsequent accept/reject operation is exact.
    proposals = []
    for shift in (-1, 0, 1):
        chosen = []
        for e in range(j + 1):
            z = first + (last - first) * (1 - cos(pi * e / j)) / 2 + shift
            lo = nodes.index(chosen[-1]) + 1 if chosen else 0
            hi = len(nodes) - (j - e)
            chosen.append(min(nodes[lo:hi], key=lambda i: abs(i - z)))
        proposals.append(tuple(chosen))
    proposals.extend((nodes[:j+1], nodes[-j-1:]))
    if j == 1 and len(nodes) <= 16:
        proposals.extend(combinations(nodes, 2))
    return tuple(dict.fromkeys(proposals))


def moments_polys(k, d, hole, possible, *, exact_degree=False, positive=False):
    """Enumerate P, with P(i) in given finite integral sets except at hole.

    Output is (denominator, binomial coefficient numerators). Numbers of rows
    in this problem always exceed the degree by at least two.
    """
    if k < d + 2:
        raise ValueError("insufficient marked integers for this routine")
    nodes = tuple(i for i in range(k) if i != hole)
    L = denominator_bound(k, d, hole)
    if not L:
        raise ValueError("unbounded denominator")
    polys = []
    vals = [set(possible[i]) if i != hole else set() for i in range(k)]
    if any(not vals[i] for i in nodes):
        return []
    ranges = [(L*min(vals[i]), L*max(vals[i])) if i != hole else (0,0) for i in range(k)]
    if exact_degree:
        for ns in node_patterns(nodes, d):
            q, ws = dual_weights(ns)
            lo = sum(w * ranges[i][0 if w>0 else 1] for i,w in zip(ns,ws))
            hi = sum(w * ranges[i][1 if w>0 else 0] for i,w in zip(ns,ws))
            if hi < q and (positive or lo > -q):
                return []
    combrows = [tuple(bc(i,j) for i in range(k)) for j in range(d+1)]
    checks = []
    for j in range(d+1):
        row = []
        for ns in node_patterns(nodes, j):
            q, ws = dual_weights(ns)
            lower = sum(w * ranges[i][0 if w>0 else 1] for i,w in zip(ns,ws))
            upper = sum(w * ranges[i][1 if w>0 else 0] for i,w in zip(ns,ws))
            row.append((ns, q, ws, lower, upper))
        checks.append(tuple(row))
    def recurse(j, partial, coeff, residue):
        low = high = None
        for ns,q,ws,lower,upper in checks[j]:
            off = sum(w * partial[i] for i,w in zip(ns,ws))
            a = -((off-lower)//q)
            b = (upper-off)//q
            low = a if low is None else max(low,a)
            high = b if high is None else min(high,b)
            if low>high: return
        if j==d and positive: low=max(low,1)
        rem = 0
        if hole is not None and j>=hole:
            rem = ((-1)**(j-hole)*bc(j,hole)*residue)%L
        lo = low+(rem-low)%L
        for a in range(lo, high+1, L):
            if j==d and exact_degree and a==0: continue
            p = [v + a*b for v,b in zip(partial,combrows[j])]
            if j==0:
                if all(p[i]%L==0 and p[i]//L in vals[i] for i in nodes):
                    polys.append((L,tuple([a]+coeff)))
            else:
                recurse(j-1,p,[a]+coeff,residue)
    for residue in range(L):
        recurse(d,[0]*k,[],residue)
    return polys


def value(poly,x):
    L, a = poly
    return Fraction(sum(u * bc(x,j) for j,u in enumerate(a)), L)


def traces(n,r,k,hole=None):
    return moments_polys(k,n//3,hole,[range(3*r-2)]*k,
                         exact_degree=(n%3==0),positive=(n%3==0))


if __name__ == '__main__':
    n,r,k = map(int,sys.argv[1:4])
    for h in [None]+list(range(k)):
        pol=traces(n,r,k,h)
        levels={max((j for j,a in enumerate(A) if a),default=0) for L,A in pol}
        lcs={Fraction(A[-1],L) for L,A in pol}
        print(h, len(pol), sorted(levels), sorted(lcs))


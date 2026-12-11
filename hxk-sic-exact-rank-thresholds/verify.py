# Exact (integer/rational) check of every finite claim in PROOF.md for a given rank r.
# Usage: python verify.py [r ...]      (default: 2 3 4 5)
import sys
from fractions import Fraction as Fr
from math import gcd, ceil
import numpy as np
import networkx as nx
from ceg import BASES


def base_datum(a):
    """Torus cover C_m x C_m (m = 3a, a odd) of the CEG basis graph K3 x K3, as a rank-1 datum in C^4.

    Returns dict: rays (integer vectors), edges (pairs of ray indices that must be orthogonal),
    w (weights), lam, alpha0, D, clique, colouring (list of independent sets, each of weight 2/(N-1)), N.
    """
    m = 3 * a
    N = m * m
    assert N % 2 == 1
    # ray shared by CEG bases i and j
    shared = {}
    for i in range(9):
        for j in range(i + 1, 9):
            c = set(BASES[i]) & set(BASES[j])
            if c:
                (x,) = c
                shared[(i, j)] = shared[(j, i)] = x
    # identify K3 x K3 with the CEG basis graph via the isomorphism found in ceg.py
    iso = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (1, 1): 3, (2, 0): 4, (2, 1): 5, (0, 2): 6, (1, 2): 7, (2, 2): 8}
    base = lambda v: iso[(v[0] % 3, v[1] % 3)]
    T = nx.cartesian_product(nx.cycle_graph(m), nx.cycle_graph(m))
    tedges = [tuple(sorted(e)) for e in T.edges()]
    idx = {e: k for k, e in enumerate(tedges)}
    rays = [shared[(base(u), base(v))] for u, v in tedges]  # KeyError here = not a cover
    inc = {v: [] for v in T.nodes()}
    for (u, v), k in idx.items():
        inc[u].append(k); inc[v].append(k)
    edges = set()
    for v, ks in inc.items():
        assert len(ks) == 4
        for p in range(4):
            for q in range(p + 1, 4):
                edges.add((min(ks[p], ks[q]), max(ks[p], ks[q])))
    # near-perfect matching M0 and its 2N images under translations and the swap
    M0 = [((x, y), (x + 1, y)) for y in range(m) for x in range(0, m - 1, 2)]
    M0 += [((m - 1, y), (m - 1, y + 1)) for y in range(0, m - 1, 2)]
    assert len(M0) == (N - 1) // 2
    col = []
    for sw in (0, 1):
        for dx in range(m):
            for dy in range(m):
                S = []
                for u, v in M0:
                    if sw:
                        u, v = u[::-1], v[::-1]
                    u = ((u[0] + dx) % m, (u[1] + dy) % m); v = ((v[0] + dx) % m, (v[1] + dy) % m)
                    S.append(idx[tuple(sorted((u, v)))])
                col.append(frozenset(S))
    nu = len(nx.max_weight_matching(T, maxcardinality=True))
    assert nu == (N - 1) // 2  # alpha(L(torus)) = (N-1)/2, as the parity argument says
    return dict(rays=rays, edges=edges, w=[Fr(1)] * len(rays), lam=Fr(N, 2), alpha0=Fr(N - 1, 2), D=4,
                clique=inc[(0, 0)], colouring=col, N=N)


def cone(d):
    """Coning lemma: datum in C^D -> datum in C^(D+1)."""
    D, n, N = d["D"], len(d["rays"]), d["N"]
    rays, w, edges = [], [], set()
    for i in range(D + 1):
        off = i * (n + 1)
        for x in d["rays"]:
            rays.append(tuple(x[:i]) + (0,) + tuple(x[i:]))
        rays.append(tuple(1 if t == i else 0 for t in range(D + 1)))  # apex e_i, index off+n
        w += list(d["w"]) + [d["alpha0"]]
        edges |= {(off + p, off + q) for p, q in d["edges"]}
        edges |= {(off + p, off + n) for p in range(n)}
    for i in range(D + 1):
        for j in range(i + 1, D + 1):
            edges.add((i * (n + 1) + n, j * (n + 1) + n))
    # fractional colouring: D+1 apex slots of (N-1)/2 steps, then the 2 leftover steps
    c, u = d["colouring"], (N - 1) // 2
    assert len(c) == D * u + 2
    col = []
    for i in range(D + 1):
        for q in range(u):
            S = {i * (n + 1) + n}
            for j in range(D + 1):
                if j != i:
                    slot = i if i < j else i - 1  # which of copy j's D blocks is used during apex slot i
                    S |= {j * (n + 1) + p for p in c[slot * u + q]}
            col.append(frozenset(S))
    for q in range(2):
        col.append(frozenset(j * (n + 1) + p for j in range(D + 1) for p in c[D * u + q]))
    return dict(rays=rays, edges=edges, w=w, lam=D * d["lam"] + d["alpha0"], alpha0=(D + 1) * d["alpha0"],
                D=D + 1, clique=list(d["clique"]) + [n], colouring=col, N=N)


def check_datum(d, exact_alpha=False):
    D, N = d["D"], d["N"]
    X = np.array(d["rays"], dtype=np.int64)
    n = len(X)
    G = X @ X.T
    E = np.array(sorted(d["edges"]))
    assert (G[E[:, 0], E[:, 1]] == 0).all(), "edge without orthogonality"
    nrm = np.diag(G)
    assert set(nrm) <= {1, 2, 4}
    # sum_b w_b P_b = lam * I, scaled by 4 to stay in integers
    cw = np.array([int(4 * w / int(q)) for w, q in zip(d["w"], nrm)], dtype=object)
    assert all(Fr(int(c)) == 4 * w / int(q) for c, w, q in zip(cw, d["w"], nrm))
    S = (X.astype(object).T * cw) @ X.astype(object)
    assert (S == int(4 * d["lam"]) * np.eye(D, dtype=object)).all(), "weighted frame identity fails"
    # clique of size D
    K = d["clique"]
    assert len(K) == D and all((min(p, q), max(p, q)) in d["edges"] for p in K for q in K if p != q)
    # fractional colouring: every set independent, every vertex covered >= (N-1)/2 times
    adj = np.zeros((n, n), dtype=bool)
    adj[E[:, 0], E[:, 1]] = adj[E[:, 1], E[:, 0]] = True
    cover = np.zeros(n, dtype=int)
    for S_ in d["colouring"]:
        ix = np.fromiter(S_, dtype=int)
        assert not adj[np.ix_(ix, ix)].any(), "colour class not independent"
        cover[ix] += 1
    assert cover.min() >= (N - 1) // 2
    T = Fr(2 * len(d["colouring"]), N - 1)  # upper bound on chi_f
    assert T == D + Fr(4, N - 1)
    assert d["lam"] > d["alpha0"]
    if exact_alpha:  # brute-force the weighted independence number
        H = nx.Graph(); H.add_nodes_from(range(n))
        H.add_edges_from((p, q) for p in range(n) for q in range(p + 1, n) if not adj[p, q])
        den = 1
        for w in d["w"]:
            den = den * w.denominator // gcd(den, w.denominator)
        for v in range(n):
            H.nodes[v]["weight"] = int(d["w"][v] * den)
        _, best = nx.max_weight_clique(H)
        assert Fr(best, den) <= d["alpha0"], (best, den, d["alpha0"])
    return T


def cycle_part(r):
    L = 2 * r + 1
    Ecoord = [frozenset((j * r + t) % L for t in range(r)) for j in range(L)]
    for j in range(L):
        assert not (Ecoord[j] & Ecoord[(j + 1) % L])  # E_j E_{j+1} = 0
    classes = [[j for j in range(L) if c in Ecoord[j]] for c in range(L)]
    for cl in classes:  # each coordinate class has r vertices and is independent in C_{2r+1}
        assert len(cl) == r and all((p - q) % L not in (1, L - 1) for p in cl for q in cl)
    assert nx.algorithms.approximation.maximum_independent_set(nx.cycle_graph(L)) is not None
    assert max(len(s) for s in nx.find_cliques(nx.complement(nx.cycle_graph(L)))) == r  # alpha(C_{2r+1}) = r


def run(r):
    D = 4
    while gcd(D, r) != 1:
        D += 1
    a = 1
    while (3 * a) ** 2 - 1 < 4 * (r - 1) * (2 * r + 1):
        a += 2
    d = base_datum(a)
    for _ in range(D - 4):
        d = cone(d)
    T = check_datum(d)
    cycle_part(r)
    chi_f_F = T * Fr(2 * r + 1, r)          # upper bound on chi_f(F)
    for s in range(1, r):                    # ranks below r: forced dimension vs. noncontextuality threshold
        dmin = 2 * s * D + ceil(Fr(s * D, r))
        assert dmin >= s * chi_f_F, (s, dmin, s * chi_f_F)
    ratio = d["lam"] / d["alpha0"]
    assert ratio > 1
    print(f"r={r}: D={D}, torus side m={3*a}, N={d['N']}, |V(B)|={len(d['rays'])}, |V(F)|={len(d['rays'])*(2*r+1)}, "
          f"dim={D*(2*r+1)}, chi_f(B)<={T}, SIC ratio>={ratio}  OK")


if __name__ == "__main__":
    # sanity: brute-force independence number of the CEG graph itself (18 rays); cone of it checked without brute force
    d0 = base_datum(1); check_datum(d0, exact_alpha=True)
    check_datum(cone(d0))
    print("small-case checks: OK", flush=True)
    for r in [int(x) for x in sys.argv[1:]] or [2, 3, 4, 5]:
        run(r)

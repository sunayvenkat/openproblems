# Check of the construction in paper.tex, with the Elford-Lisonek parity proofs as base.
# Combinatorial claims are checked exactly; vector identities in floating point (tolerance TOL).
# Usage: python verify_el.py [r ...]      (default: 2 3 4 5 6)
import sys
from fractions import Fraction as Fr
from math import gcd, ceil, cos, sin, pi, sqrt
import numpy as np

TOL = 1e-9
rng = np.random.default_rng(1)


def el_family(p, q):
    """Elford-Lisonek KS pair in R^4: N = pq bases B_i = {M^i a, M^(i-1) a, M^i b, M^(i-r) b}."""
    assert p % 2 == q % 2 == 1 and p >= 3 and q >= 3 and gcd(p, q) == 1
    for kp in range(1, p):
        for kq in range(1, q):
            if gcd(kp, p) == 1 and gcd(kq, q) == 1:
                c2 = -cos(2 * pi * (kp / p - kq / q)) / cos(2 * pi * (kp / p + kq / q))
                if c2 > 1e-6 and abs(c2 - 1) > 1e-6:
                    break
        else:
            continue
        break
    c = sqrt(c2)
    R = lambda m, s: np.array([[cos(2 * pi * s / m), -sin(2 * pi * s / m)], [sin(2 * pi * s / m), cos(2 * pi * s / m)]])
    M = np.kron(R(p, kp), R(q, kq))
    t = 2 * pi * kq / q
    a = np.array([(1 - c) * cos(t), (1 - c) * sin(t), -(1 + c) * sin(t), (1 + c) * cos(t)])
    b = np.array([c + 1, 0, 0, c - 1])
    N = p * q
    r = next(x for x in range(1, N) if x % p == 1 and x % q == q - 1)
    A = [np.linalg.matrix_power(M, i) @ a for i in range(N)]
    Bv = [np.linalg.matrix_power(M, i) @ b for i in range(N)]
    rays = [v / np.linalg.norm(v) for v in A + Bv]           # index i: M^i a ; N+i: M^i b
    bases = [[i, (i - 1) % N, N + i, N + (i - r) % N] for i in range(N)]
    edges = {(min(x, y), max(x, y)) for B in bases for x in B for y in B if x != y}
    # fractional colouring: rotations of a near-perfect matching of each Hamiltonian cycle
    # ray i (M^i a) is the edge {i, i+1} of the basis graph; ray N+i (M^i b) is the edge {i, i+r}.
    assert gcd(r, N) == 1 and r % N not in (1, N - 1)
    col = []
    for s in range(N):
        col.append(frozenset((s + 2 * j) % N for j in range((N - 1) // 2)))                # edges {x, x+1}
        col.append(frozenset(N + (s + 2 * j * r) % N for j in range((N - 1) // 2)))        # edges {x, x+r}
    return dict(rays=rays, edges=edges, w=[Fr(1)] * (2 * N), lam=Fr(N, 2), alpha0=Fr(N - 1, 2), D=4,
                clique=bases[0], colouring=col, N=N)


def cone(d):
    """Coning lemma with a random rotation of every copy (keeps the rays pairwise non-collinear)."""
    D, n, N = d["D"], len(d["rays"]), d["N"]
    rays, w, edges = [], [], set()
    for i in range(D + 1):
        off = i * (n + 1)
        U, _ = np.linalg.qr(rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D)))
        for x in d["rays"]:
            y = U @ x
            rays.append(np.concatenate([y[:i], [0], y[i:]]))
        e = np.zeros(D + 1, dtype=complex); e[i] = 1
        rays.append(e)
        w += list(d["w"]) + [d["alpha0"]]
        edges |= {(off + a, off + b) for a, b in d["edges"]}
        edges |= {(off + a, off + n) for a in range(n)}
    for i in range(D + 1):
        for j in range(i + 1, D + 1):
            edges.add((i * (n + 1) + n, j * (n + 1) + n))
    c, u = d["colouring"], (N - 1) // 2
    assert len(c) == D * u + 2
    col = []
    for i in range(D + 1):
        for s in range(u):
            S = {i * (n + 1) + n}
            for j in range(D + 1):
                if j != i:
                    slot = i if i < j else i - 1
                    S |= {j * (n + 1) + a for a in c[slot * u + s]}
            col.append(frozenset(S))
    for s in range(2):
        col.append(frozenset(j * (n + 1) + a for j in range(D + 1) for a in c[D * u + s]))
    return dict(rays=rays, edges=edges, w=w, lam=D * d["lam"] + d["alpha0"], alpha0=(D + 1) * d["alpha0"],
                D=D + 1, clique=list(d["clique"]) + [n], colouring=col, N=N)


def check_datum(d):
    D, N = d["D"], d["N"]
    X = np.array(d["rays"], dtype=complex)
    n = len(X)
    G = np.abs(X.conj() @ X.T)
    E = np.array(sorted(d["edges"]))
    assert G[E[:, 0], E[:, 1]].max() < TOL, "(D1) fails"
    wf = np.array([float(x) for x in d["w"]])
    S = (X.T * wf) @ X.conj()
    assert np.abs(S - float(d["lam"]) * np.eye(D)).max() < 1e-7, "(D2) fails"
    off = G - np.eye(n)
    assert off.max() < 1 - 1e-9, "two rays are collinear"
    K = d["clique"]
    assert len(K) == D and all((min(a, b), max(a, b)) in d["edges"] for a in K for b in K if a != b)
    adj = np.zeros((n, n), dtype=bool)
    adj[E[:, 0], E[:, 1]] = adj[E[:, 1], E[:, 0]] = True
    cover = np.zeros(n, dtype=int)
    for S_ in d["colouring"]:
        ix = np.fromiter(S_, dtype=int)
        assert not adj[np.ix_(ix, ix)].any(), "colour class not independent"
        cover[ix] += 1
    assert cover.min() >= (N - 1) // 2
    T = Fr(2 * len(d["colouring"]), N - 1)
    assert T == D + Fr(4, N - 1) and d["lam"] > d["alpha0"]
    return T


def run(r):
    D = 4
    while gcd(D, r) != 1:
        D += 1
    q = 5
    while gcd(q, 3) != 1 or 3 * q - 1 < 4 * (r - 1) * (2 * r + 1):
        q += 2
    d = el_family(3, q)
    for _ in range(D - 4):
        d = cone(d)
    T = check_datum(d)
    chi = T * Fr(2 * r + 1, r)
    for s in range(1, r):
        assert 2 * s * D + ceil(Fr(s * D, r)) >= s * chi
    print(f"r={r}: D={D}, N=3*{q}={d['N']}, |V(B)|={len(d['rays'])}, |V(F)|={len(d['rays'])*(2*r+1)}, "
          f"dim={D*(2*r+1)}, chi_f(B)<={T}, SIC ratio>={d['lam']/d['alpha0']}  OK", flush=True)


if __name__ == "__main__":
    for p, q in [(3, 5), (3, 7), (5, 7), (5, 9), (7, 11)]:   # the Elford-Lisonek theorem itself
        check_datum(el_family(p, q))
    print("Elford-Lisonek family: OK", flush=True)
    for r in [int(x) for x in sys.argv[1:]] or [2, 3, 4, 5, 6]:
        run(r)

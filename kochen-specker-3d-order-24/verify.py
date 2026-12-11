"""Independent check of ks.exe output: python verify.py <n> <candidate file>

Re-derives every property with separate code: C4-free, min degree 3, every
vertex in a triangle, no 010-colouring, and pairwise non-isomorphic.
"""
import sys
from itertools import combinations
import networkx as nx


def decode(n, bits):
    pairs = [(i, j) for j in range(n) for i in range(j)]
    assert len(bits) == len(pairs)
    return [p for p, b in zip(pairs, bits) if b == "1"]


def colourable(n, adj, tri):
    """Is there an independent set meeting every triangle?"""
    col = [None] * n

    def go(v):
        if v == n:
            return True
        if all(col[u] != 1 for u in adj[v] if u < v):
            col[v] = 1
            if go(v + 1):
                return True
        if not any(a < v and b < v and col[a] == 0 and col[b] == 0 for a, b in tri[v]):
            col[v] = 0
            if go(v + 1):
                return True
        col[v] = None
        return False

    return go(0)


def four_colourable(n, edges):
    """SMS also requires 4-colourability (true over R^3); used only to compare counts."""
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j); adj[j].add(i)
    col = [None] * n

    def go(v):
        if v == n:
            return True
        for c in range(4):
            if all(col[u] != c for u in adj[v]):
                col[v] = c
                if go(v + 1):
                    return True
        col[v] = None
        return False

    return go(0)


def check(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j); adj[j].add(i)
    assert all(len(adj[a] & adj[b]) <= 1 for a, b in combinations(range(n), 2)), "C4"
    assert all(len(a) >= 3 for a in adj), "degree"
    tri = [[(a, b) for a, b in combinations(sorted(adj[v]), 2) if b in adj[a]] for v in range(n)]
    assert all(tri), "vertex outside every triangle"
    assert not colourable(n, adj, tri), "010-colourable"


if __name__ == "__main__":
    n = int(sys.argv[1])
    graphs = [decode(n, l) for l in open(sys.argv[2]).read().split()]
    for e in graphs:
        check(n, e)
    G = [nx.Graph(e) for e in graphs]
    buckets = {}
    for g in G:
        buckets.setdefault(nx.weisfeiler_lehman_graph_hash(g), []).append(g)
    for b in buckets.values():
        assert not any(nx.is_isomorphic(a, c) for a, c in combinations(b, 2)), "isomorphic pair"
    print(f"n={n}: {len(graphs)} candidates verified, pairwise non-isomorphic; "
          f"edges {sorted(set(len(e) for e in graphs))}; "
          f"4-colourable: {sum(four_colourable(n, e) for e in graphs)}")

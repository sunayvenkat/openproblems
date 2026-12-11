"""Which candidates are edge-critical?  python crit.py <n> <candidate file>

A candidate G is edge-critical when G - e is 010-colourable for every edge e.
Any KS graph contains a spanning edge-critical non-colourable subgraph that is
still embeddable, so only edge-critical candidates need an embeddability test.
Prints the critical ones (same bit format) to stdout, a summary to stderr.
"""
import sys
from itertools import combinations
from verify import decode, colourable


def is_colourable(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j); adj[j].add(i)
    tri = [[(a, b) for a, b in combinations(sorted(adj[v]), 2) if b in adj[a]] for v in range(n)]
    return colourable(n, adj, tri)


if __name__ == "__main__":
    n = int(sys.argv[1])
    lines = open(sys.argv[2]).read().split()
    crit = 0
    for l in lines:
        e = decode(n, l)
        assert not is_colourable(n, e)
        if all(is_colourable(n, [f for f in e if f != g]) for g in e):
            crit += 1
            print(l)
    print(f"n={n}: {crit} of {len(lines)} candidates are edge-critical", file=sys.stderr)

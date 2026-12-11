"""graph6 list -> pattern file for `ks ... forbid`:  python mkpat.py minunemb.txt > minunemb.pat

Each output line: k m a1 b1 a2 b2 ... with vertices relabelled in BFS order,
so every vertex after the first has an earlier neighbour, and a < b.
"""
import sys
import networkx as nx

for l in open(sys.argv[1]).read().split():
    g = nx.from_graph6_bytes(l.encode())
    root = max(g, key=g.degree)
    order = [root] + [v for _, v in nx.bfs_edges(g, root)]
    assert len(order) == g.number_of_nodes(), "pattern must be connected"
    idx = {v: i for i, v in enumerate(order)}
    edges = sorted(tuple(sorted((idx[a], idx[b]))) for a, b in g.edges())
    print(len(order), len(edges), " ".join(f"{a} {b}" for a, b in edges))

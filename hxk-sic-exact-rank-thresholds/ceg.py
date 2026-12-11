# CEG 18-ray / 9-basis Kochen-Specker set in C^4 and its basis graph Gamma_0.
import itertools, numpy as np, networkx as nx
BASES = [
 [(0,0,0,1),(0,0,1,0),(1,1,0,0),(1,-1,0,0)],
 [(0,0,0,1),(0,1,0,0),(1,0,1,0),(1,0,-1,0)],
 [(1,-1,1,-1),(1,-1,-1,1),(1,1,0,0),(0,0,1,1)],
 [(1,-1,1,-1),(1,1,1,1),(1,0,-1,0),(0,1,0,-1)],
 [(0,0,1,0),(0,1,0,0),(1,0,0,1),(1,0,0,-1)],
 [(1,-1,-1,1),(1,1,1,1),(1,0,0,-1),(0,1,-1,0)],
 [(1,1,-1,1),(1,1,1,-1),(1,-1,0,0),(0,0,1,1)],
 [(1,1,-1,1),(-1,1,1,1),(1,0,1,0),(0,1,0,-1)],
 [(1,1,1,-1),(-1,1,1,1),(1,0,0,1),(0,1,-1,0)],
]
def canon(v):
    s = next(x for x in v if x != 0)
    return tuple(x * (1 if s > 0 else -1) for x in v)
BASES = [[canon(v) for v in b] for b in BASES]
if __name__ == "__main__":
    for b in BASES:
        for u, v in itertools.combinations(b, 2):
            assert np.dot(u, v) == 0
    rays = sorted({v for b in BASES for v in b})
    cnt = {r: [i for i, b in enumerate(BASES) if r in b] for r in rays}
    assert len(rays) == 18 and all(len(c) == 2 for c in cnt.values())
    G = nx.Graph(); G.add_nodes_from(range(9))
    for r, (i, j) in cnt.items():
        assert not G.has_edge(i, j); G.add_edge(i, j, ray=r)
    print("edges", sorted(G.edges()))
    for name, H in [("C9(1,2)", nx.circulant_graph(9, [1, 2])), ("C9(1,3)", nx.circulant_graph(9, [1, 3])),
                    ("C9(1,4)", nx.circulant_graph(9, [1, 4])), ("C9(2,3)", nx.circulant_graph(9, [2, 3])),
                    ("C9(3,4)", nx.circulant_graph(9, [3, 4])), ("C9(2,4)", nx.circulant_graph(9, [2, 4])),
                    ("K3xK3", nx.cartesian_product(nx.complete_graph(3), nx.complete_graph(3)))]:
        gm = nx.isomorphism.GraphMatcher(H, G)
        if gm.is_isomorphic():
            print("isomorphic to", name, "map", gm.mapping)
    print("triangles", sum(nx.triangles(G).values()) // 3, "edge-conn", nx.edge_connectivity(G))

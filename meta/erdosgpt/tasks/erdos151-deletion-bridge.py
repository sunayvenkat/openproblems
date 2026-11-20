"""Refute a proposed proof lemma for 151; this does not refute 151 itself."""

from itertools import combinations
from pathlib import Path
import json

import networkx as nx


def maximal_clique_masks(graph):
    return [sum(1 << v for v in clique) for clique in nx.find_cliques(graph) if len(clique) >= 2]


def clique_free(mask, cliques):
    return all(mask & clique != clique for clique in cliques)


def beta(graph):
    cliques = maximal_clique_masks(graph)
    for size in range(len(graph), -1, -1):
        for chosen in combinations(range(len(graph)), size):
            mask = sum(1 << v for v in chosen)
            if clique_free(mask, cliques):
                return size, list(chosen)
    raise AssertionError("The empty set must be clique-free")


def main():
    assert beta(nx.empty_graph(5))[0] == 5
    assert beta(nx.cycle_graph(5))[0] == 2
    assert beta(nx.complete_graph(5))[0] == 4

    graph = nx.icosahedral_graph()
    triangles = list(nx.find_cliques(graph))
    assert len(graph) == 12 and graph.number_of_edges() == 30
    assert len(triangles) == 20 and all(len(c) == 3 for c in triangles)
    assert all(degree == 5 for _, degree in graph.degree())
    for vertex in graph:
        link = graph.subgraph(graph[vertex])
        assert len(link) == 5 and nx.is_connected(link)
        assert all(degree == 2 for _, degree in link.degree())

    original, witness = beta(graph)
    assert original == 6
    # Odd links imply f_2 >= 12-t for a triangle transversal of size t.
    # Incidence counting gives 5t=20+f_2+2f_3 >= 32-t, hence t>=6.
    assert (20 + 12 + 5) // 6 == 6

    deletions = []
    for edge in sorted(tuple(sorted(e)) for e in graph.edges()):
        smaller = graph.copy()
        smaller.remove_edge(*edge)
        remaining = list(nx.find_cliques(smaller))
        assert len(remaining) == 18 and all(len(c) == 3 for c in remaining)
        after, selected = beta(smaller)
        assert after == 7
        mask = sum(1 << v for v in selected)
        assert clique_free(mask, maximal_clique_masks(smaller))
        assert len(selected) > original
        deletions.append({"edge": list(edge), "beta_after": after, "clique_free_witness": selected})

    connected = graph.copy()
    cycle_edges = [(u + 12, v + 12) for u, v in nx.cycle_graph(5).edges()]
    connected.add_edges_from(cycle_edges)
    connected.add_edge(0, 12)
    assert set(map(frozenset, connected.subgraph(range(12)).edges())) == set(map(frozenset, graph.edges()))
    connected_witness = witness + [14, 16]
    assert nx.is_connected(connected)
    assert beta(connected)[0] == 8
    assert clique_free(sum(1 << v for v in connected_witness), maximal_clique_masks(connected))
    for deletion in deletions:
        smaller = connected.copy()
        smaller.remove_edge(*deletion["edge"])
        selected = deletion["clique_free_witness"] + [14, 16]
        assert clique_free(sum(1 << v for v in selected), maximal_clique_masks(smaller))
        # Both component clique families remain maximal, giving the upper bound 7+2.
        component = graph.copy()
        component.remove_edge(*deletion["edge"])
        required = maximal_clique_masks(component) + [(1 << u) | (1 << v) for u, v in cycle_edges]
        assert set(required).issubset(set(maximal_clique_masks(smaller)))

    record = {
        "scope": "Counterexample to the proposed triangle-edge deletion reduction only; not to Erdos151.",
        "vertices": list(graph),
        "edges": sorted(sorted(e) for e in graph.edges()),
        "beta_before": original,
        "before_witness": witness,
        "before_upper_bound": "Every vertex link is C5. For a triangle transversal T of size t, f2>=12-t and 5t=20+f2+2f3, so 6t>=32 and t>=6. Thus beta<=6.",
        "triangle_edges_checked": len(deletions),
        "all_deletions_increase_beta": True,
        "deletions": deletions,
        "connected_extension": {
            "edges": sorted(sorted(e) for e in connected.edges()),
            "order": 17,
            "beta_before": 8,
            "before_witness": connected_witness,
            "beta_after_every_triangle_edge_deletion": 9,
            "after_witness_rule": "Append vertices14 and16 to the corresponding icosahedron witness. The five-cycle maximum is2, and all component maximal cliques remain maximal after adding the bridge0--12, proving the matching upper bounds8 and9.",
            "scope": "Also refutes the repair requiring connectedness and beta<n/2. It is not a counterexample to151.",
        },
    }
    out = Path(__file__).with_suffix(".json")
    out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: record[key] for key in
                      ("scope", "beta_before", "before_witness", "triangle_edges_checked", "all_deletions_increase_beta")}))


if __name__ == "__main__":
    main()

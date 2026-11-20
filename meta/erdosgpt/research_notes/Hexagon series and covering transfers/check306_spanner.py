"""Exact checks of source-derived sufficient spanners; no counterexample walk."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path('.research-tools/python').resolve()))
import networkx as nx


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'srg306_verified.json').read_text())
SOURCE = nx.read_graph6(HERE / 'srg306_55_4_11.g6')
LINE = [tuple(x) for x in DATA['vertices'][300:]]
CLASS = {v: LINE.index(tuple(p)) for v, p in enumerate(DATA['attached_line_points'])}


def maximal(graph):
    return [tuple(sorted(c)) for c in nx.find_cliques(graph) if len(c) >= 2]


def spanner(graph, cliques, class_edges):
    red = nx.Graph()
    red.add_nodes_from(graph)
    red.add_edges_from((u, v) for u, v in graph.edges()
                       if u < 300 and v < 300 and CLASS[u] != CLASS[v]
                       and tuple(sorted((CLASS[u], CLASS[v]))) in class_edges)
    for fiber in DATA['fibers']:
        selected = sorted(set(fiber) & set(graph))
        if len(selected) >= 2:
            red.add_edge(*selected[:2])
    selected_line = sorted(set(range(300, 306)) & set(graph))
    if len(selected_line) >= 2:
        red.add_edge(*selected_line[:2])
    red.add_edges_from(c for c in cliques if len(c) == 2)
    assert all(not set(red[u]) & set(red[v]) for u, v in red.edges())
    assert all(any(red.has_edge(u, v) for u, v in combinations(c, 2)) for c in cliques)
    return red


def check_five(name, selected):
    graph = SOURCE.subgraph(selected)
    cliques = maximal(graph)
    occupied = sorted({CLASS[v] for v in selected if v < 300})
    assert len(occupied) <= 5
    colors = dict(zip(occupied, range(len(occupied))))
    pairs = {tuple(sorted((u, v))) for u, v in combinations(occupied, 2)
             if (colors[u] - colors[v]) % 5 in (1, 4)}
    red = spanner(graph, cliques, pairs)
    return dict(name=name, vertices=len(graph), edges=graph.number_of_edges(),
                red_edges=red.number_of_edges(), maximal_cliques=len(cliques),
                triangle_free_and_hits_all_maximal_cliques_checked=True)


def check_six(name, selected):
    graph = SOURCE.subgraph(selected)
    cliques = maximal(graph)
    triangle_types = {tuple(sorted(CLASS[v] for v in c)) for c in cliques
                      if len(c) == 3 and all(v < 300 for v in c)
                      and len({CLASS[v] for v in c}) == 3}
    partitions = []
    for rest in combinations(range(1, 6), 2):
        left = {0, *rest}
        right = set(range(6)) - left
        if tuple(sorted(left)) not in triangle_types and tuple(sorted(right)) not in triangle_types:
            pairs = {tuple(sorted((u, v))) for u in left for v in right}
            red = spanner(graph, cliques, pairs)
            partitions.append(dict(left=sorted(left), right=sorted(right), red_edges=red.number_of_edges()))
    return dict(name=name, vertices=len(graph), edges=graph.number_of_edges(),
                cross_maximal_triangle_class_types=sorted(triangle_types),
                verified_spanner_partitions=partitions,
                scope='No partition found would mean this sufficient pattern is unknown, not a counterexample.')


def run():
    full_cliques = maximal(SOURCE)
    full_counts = dict(Counter(len(c) for c in full_cliques))
    records = []
    five = [v for v in range(300) if CLASS[v] != 5] + list(range(300, 306))
    records.append(check_five('all five attached classes plus all six special points', five))
    records.append(check_five('first67 vertices of the same five-class set', five[:67]))
    fibers = [next(f for f in DATA['fibers'] if CLASS[f[0]] == c) for c in range(6)]
    six = [v for f in fibers for v in f] + list(range(300, 306))
    records.append(check_six('one full K5 fiber per class plus all special points', six))
    records.append(check_six('full306 source graph', list(range(306))))
    result = dict(source=DATA['source'], graph_sha256=DATA['sha256'],
                  full_source_maximal_clique_size_counts=full_counts,
                  representative_checks=records,
                  scope='Exact sufficient-condition checks only. No universal source exclusion or 151 counterexample.')
    (HERE / 'srg306_spanner_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    run()

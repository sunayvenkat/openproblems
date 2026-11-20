"""Independently verify profile completeness via maximal independent sets.

The discovery script prunes while building independent transversals. This
checker instead enumerates maximal independent sets with Bron--Kerbosch,
then all subsets of every such set that can contain a transversal. Every
independent transversal extends to one of those maximal sets, so this checks
completeness of the recorded minimal profiles, as well as their witnesses.
"""

import hashlib
import itertools
import json
from pathlib import Path
import time

import networkx as nx


HERE = Path(__file__).resolve().parent


def mask_of(vs):
    return sum(1 << v for v in vs)


def verify_profiles(graph, maxima, profiles):
    masks = [mask_of(vs) for vs in profiles]
    assert len(masks) == len(set(masks))
    full = (1 << len(maxima))-1
    covers = {v: sum(1 << i for i, s in enumerate(maxima) if s >> v & 1)
              for v in graph}

    def coverage(vs):
        result = 0
        for v in vs:
            result |= covers[v]
        return result

    for vs in profiles:
        assert not graph.subgraph(vs).number_of_edges()
        assert coverage(vs) == full
        assert all(coverage([w for w in vs if w != v]) != full for v in vs)
    assert not any(not(a & b or a & c or b & c)
                   for a, b, c in itertools.combinations(masks, 3))

    maximal_count = 0
    covered_maximal_count = 0
    subsets_checked = 0
    for independent in nx.find_cliques(nx.complement(graph)):
        maximal_count += 1
        if coverage(independent) != full:
            continue
        covered_maximal_count += 1
        subsets = [(0, 0)]
        for v in independent:
            subsets += [(s | (1 << v), c | covers[v]) for s, c in subsets]
        subsets_checked += len(subsets)
        for s, c in subsets:
            if c == full:
                assert any(s & p == p for p in masks)
    return maximal_count, covered_maximal_count, subsets_checked


def main():
    started = time.monotonic()
    data = (HERE / 'erdos151-exoo39-matrix.txt').read_bytes()
    source = json.loads((HERE / 'erdos151-private-neighbours.json').read_text())
    assert hashlib.sha256(data).hexdigest() == source['source_sha256']
    assert source['all_741_pairs_checked'] and not source['three_disjoint_found']
    assert len(source['records']) == 741
    assert {tuple(r['deleted_pair']) for r in source['records']} == set(itertools.combinations(range(39), 2))
    rows = data.decode().splitlines()
    graph = nx.Graph()
    graph.add_nodes_from(range(39))
    graph.add_edges_from((u, v) for u in graph for v in range(u+1, 39) if rows[u][v] == '0')
    all_maximal = list(nx.find_cliques(nx.complement(graph)))
    assert max(map(len, all_maximal)) == 9
    global_maxima = [mask_of(s) for s in all_maximal if len(s) == 9]
    assert len(global_maxima) == 4511
    totals = [0, 0, 0]
    for i, record in enumerate(source['records'], 1):
        removed = mask_of(record['deleted_pair'])
        seed = graph.subgraph([v for v in graph if not(removed >> v & 1)])
        maxima = [s for s in global_maxima if not(s & removed)]
        assert len(maxima) == record['maximum_independent_sets'] > 0
        counts = verify_profiles(seed, maxima, record['minimal_transversals'])
        totals = [a+b for a, b in zip(totals, counts)]
        if i % 100 == 0:
            print(json.dumps({'verified_pairs': i, 'seconds': time.monotonic()-started}), flush=True)

    circ = json.loads((HERE / 'erdos151-circulant-extension.json').read_text())
    assert len(circ['seeds']) == 1
    c = circ['seeds'][0]
    full_graph = nx.from_graph6_bytes(c['graph6'].encode())
    assert len(full_graph) == 38 and all(d == 9 for _, d in full_graph.degree())
    assert all(not(set(full_graph[u]) & set(full_graph[v])) for u, v in full_graph.edges())
    max_circ = list(nx.find_cliques(nx.complement(full_graph)))
    assert max(map(len, max_circ)) == 9
    seed = full_graph.subgraph(range(1, 38))
    maxima = [mask_of(s) for s in nx.find_cliques(nx.complement(seed)) if len(s) == 9]
    assert len(maxima) == c['maximum_independent_sets_after_deletion']
    circ_counts = verify_profiles(seed, maxima, c['minimal_transversals'])
    result = {'scope': 'Independent completeness checks of finite private-neighbour profiles only; no full151 solution.',
              'all_checks_passed': True, 'exoo_pairs_verified': 741,
              'maximal_independent_sets_examined': totals[0],
              'maximal_sets_containing_transversals': totals[1],
              'subsets_of_those_maximal_sets_checked': totals[2],
              'circulant_profile_counts': circ_counts,
              'elapsed_seconds': time.monotonic()-started}
    (HERE / 'erdos151-private-verification.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()

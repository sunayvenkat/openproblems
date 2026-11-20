"""Exact necessary-condition search for four-vertex extensions of Exoo seeds.

If beta(G)<=a and H is an induced triangle-free subgraph with alpha(H)=a,
then for each new vertex v the old neighbours u for which vu is a maximal
edge form an independent set meeting every maximum independent set of H.
For adjacent new vertices these sets are disjoint. Thus a new triangle
requires three disjoint independent transversals of the maximum independent
sets of H. If the new graph is triangle-free, partitioning old/new vertices
gives a two-edge-colouring with both colours triangle-free. Retain the red
edges and every maximal edge: this is a triangle-free spanning graph hitting
every maximal clique. Its independence number is at most beta(G).

Consequently at order41, the theorem R(3,10)<=41 excludes the triangle-free
new-graph case. Absence of three disjoint transversals excludes all other
four-vertex extensions of that37-vertex seed. This is a family exclusion,
not an unrestricted proof of Erdos151. No floating-point infeasibility is
used in this checker.
"""

import hashlib
import itertools
import json
import time
from pathlib import Path

import networkx as nx


HERE = Path(__file__).resolve().parent


def vertices(mask):
    while mask:
        bit = mask & -mask
        mask ^= bit
        yield bit.bit_length()-1


def maximum_independent_masks(graph):
    sets = [sum(1 << v for v in s) for s in nx.find_cliques(nx.complement(graph))]
    size = max(map(int.bit_count, sets), default=0)
    return size, [s for s in sets if s.bit_count() == size]


def private_transversals(graph, maximum_sets):
    old = list(graph)
    full = (1 << len(maximum_sets))-1
    cover = {v: sum(1 << i for i, s in enumerate(maximum_sets) if s >> v & 1)
             for v in old}
    adj = {v: sum(1 << w for w in graph[v]) for v in old}
    minimal = []
    nodes = 0

    def search(left, chosen, covered):
        nonlocal nodes
        nodes += 1
        if covered == full:
            vs = list(vertices(chosen))
            for omitted in vs:
                other_cover = 0
                for v in vs:
                    if v != omitted:
                        other_cover |= cover[v]
                if other_cover == full:
                    return
            minimal.append(chosen)
            return
        while left:
            bit = left & -left
            left ^= bit
            v = bit.bit_length()-1
            search(left & ~adj[v], chosen | bit, covered | cover[v])

    search(sum(1 << v for v in old), 0, 0)
    assert len(minimal) == len(set(minimal))
    return minimal, nodes


def disjoint_triple(masks):
    compatible = [sum(1 << j for j, other in enumerate(masks)
                      if i < j and not(mask & other))
                  for i, mask in enumerate(masks)]
    for i in range(len(masks)):
        for j in vertices(compatible[i]):
            thirds = compatible[i] & compatible[j]
            if thirds:
                k = (thirds & -thirds).bit_length()-1
                return [masks[t] for t in (i, j, k)]
    return None


def calibrate():
    cases = 0
    for graph in nx.graph_atlas_g():
        n = len(graph)
        if not 1 <= n <= 6:
            continue
        independent = [mask for mask in range(1 << n)
                       if all(not(mask >> u & 1 and mask >> v & 1)
                              for u, v in graph.edges())]
        alpha = max(map(int.bit_count, independent))
        maxima = [s for s in independent if s.bit_count() == alpha]
        expected = {s for s in independent if all(s & t for t in maxima)
                    and all(any(not((s ^ (1 << v)) & t) for t in maxima)
                            for v in vertices(s))}
        actual, _ = private_transversals(graph, maxima)
        assert set(actual) == expected
        brute_three = any(not(a & b or a & c or b & c)
                          for a, b, c in itertools.combinations(actual, 3))
        assert (disjoint_triple(actual) is not None) == brute_three
        cases += 1
    return cases


def main():
    controls = calibrate()
    data = (HERE / 'erdos151-exoo39-matrix.txt').read_bytes()
    rows = data.decode().splitlines()
    assert len(rows) == 39 and all(len(row) == 39 for row in rows)
    assert all(rows[u][v] == rows[v][u] for u in range(39) for v in range(39))
    graph = nx.Graph()
    graph.add_nodes_from(range(39))
    graph.add_edges_from((u, v) for u in range(39) for v in range(u+1, 39)
                         if rows[u][v] == '0')
    assert all(not(set(graph[u]) & set(graph[v])) for u, v in graph.edges())
    alpha, maximum_sets = maximum_independent_masks(graph)
    assert alpha == 9 and len(maximum_sets) == 4511
    pairs = sorted(itertools.combinations(range(39), 2),
                   key=lambda d: sum(not(((1 << d[0]) | (1 << d[1])) & s)
                                     for s in maximum_sets))
    records = []
    started = time.monotonic()
    for pair in pairs:
        removed = (1 << pair[0]) | (1 << pair[1])
        seed = graph.subgraph([v for v in graph if not(removed >> v & 1)])
        maxima = [s for s in maximum_sets if not(s & removed)]
        assert maxima
        minimal, nodes = private_transversals(seed, maxima)
        assert all(all(mask & s for s in maxima) for mask in minimal)
        assert all(not seed.subgraph(list(vertices(mask))).number_of_edges()
                   for mask in minimal)
        triple = disjoint_triple(minimal)
        records.append({'deleted_pair': pair, 'maximum_independent_sets': len(maxima),
                        'minimal_transversals': [list(vertices(m)) for m in minimal],
                        'search_nodes': nodes, 'three_disjoint': triple is not None,
                        'triple': [list(vertices(m)) for m in triple] if triple else None})
        if len(records) % 100 == 0 or triple:
            print(json.dumps({'pairs_checked': len(records), 'triple_found': bool(triple),
                              'seconds': time.monotonic()-started}), flush=True)
        if triple:
            break
    result = {'scope': 'Exact necessary condition for induced37-vertex Exoo seeds and arbitrary four-vertex extensions; no full151 result.',
              'source': 'https://cs.indstate.edu/ge/SmallRamsey/r3.10.39',
              'source_sha256': hashlib.sha256(data).hexdigest(),
              'seed_edges': graph.number_of_edges(), 'seed_alpha': alpha,
              'atlas_controls': controls, 'all_741_pairs_checked': len(records) == 741,
              'three_disjoint_found': any(r['three_disjoint'] for r in records),
              'elapsed_seconds': time.monotonic()-started, 'records': records}
    (HERE / 'erdos151-private-neighbours.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'records'}), flush=True)


if __name__ == '__main__':
    main()

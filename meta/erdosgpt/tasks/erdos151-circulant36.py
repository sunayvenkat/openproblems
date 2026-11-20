"""Exhaust circulant36 connection sets of degree<=8 for beta<=8.

Every rejected multiplier class receives an explicit clique-free9-set.
Literal subset checks verify each witness independently of the clique finder.
No unrestricted graph census or solution of Erdos151 is claimed.
"""

import itertools
import json
import math
from pathlib import Path
import random
import time

import networkx as nx


HERE = Path(__file__).resolve().parent


def witness(graph, target, rng):
    cliques = [sum(1 << v for v in c) for c in nx.find_cliques(graph) if len(c) >= 2]
    forbidden = [[c ^ (1 << v) for c in cliques if c >> v & 1] for v in graph]

    def allowed(chosen, v):
        return all(chosen & rest != rest for rest in forbidden[v])

    order = list(range(1, len(graph)))
    for _ in range(64):
        rng.shuffle(order)
        chosen = 1
        for v in order:
            if allowed(chosen, v):
                chosen |= 1 << v
                if chosen.bit_count() == target:
                    return [u for u in graph if chosen >> u & 1]

    def search(chosen, left, need):
        if not need:
            return chosen
        if len(left) < need:
            return None
        for i, v in enumerate(left):
            if len(left)-i < need:
                break
            if allowed(chosen, v):
                found = search(chosen | (1 << v), left[i+1:], need-1)
                if found is not None:
                    return found
        return None

    # Translation symmetry lets every nonempty witness contain vertex0.
    found = search(1, list(range(1, len(graph))), target-1)
    return None if found is None else [v for v in graph if found >> v & 1]


def verify(graph, chosen):
    assert len(chosen) == len(set(chosen))
    for size in range(2, len(chosen)+1):
        for clique in itertools.combinations(chosen, size):
            if all(graph.has_edge(u, v) for u, v in itertools.combinations(clique, 2)):
                assert any(v not in clique and all(graph.has_edge(u, v) for u in clique)
                           for v in graph), (chosen, clique)


def main():
    rng = random.Random(15136)
    for graph, expected in ((nx.complete_graph(5), True), (nx.complete_graph(3), False)):
        found = witness(graph, 4, rng)
        assert (found is not None) == expected
        if found is not None:
            verify(graph, found)
    verify(nx.empty_graph(9), list(range(9)))
    units = [a for a in range(1, 36) if math.gcd(a, 36) == 1]
    seen = set()
    records = []
    raw = 0
    started = time.monotonic()
    for degree_pairs in range(5):
        for positive in itertools.combinations(range(1, 18), degree_pairs):
            for opposite in (False, True):
                if 2*degree_pairs+opposite > 8:
                    continue
                raw += 1
                canonical = (opposite, min(tuple(sorted(min(a*s % 36, 36-a*s % 36)
                                                          for s in positive)) for a in units))
                if canonical in seen:
                    continue
                seen.add(canonical)
                steps = set(positive) | {36-s for s in positive}
                if opposite:
                    steps.add(18)
                graph = nx.Graph()
                graph.add_nodes_from(range(36))
                graph.add_edges_from((v, (v+s) % 36) for v in graph for s in steps)
                assert all(d == len(steps) for _, d in graph.degree())
                found = witness(graph, 9, rng)
                if found is not None:
                    assert len(found) == 9
                    verify(graph, found)
                records.append({'positive_steps': positive, 'opposite': opposite,
                                'degree': len(steps), 'clique_free9': found})
                if len(records) % 100 == 0:
                    print(json.dumps({'classes': len(records), 'seconds': time.monotonic()-started}), flush=True)
    assert raw == sum(math.comb(17, k) for k in range(5))+sum(math.comb(17, k) for k in range(4))
    result = {'scope': 'All undirected circulant36 graphs of degree<=8 up to unit-multiplier equivalence only.',
              'raw_connection_sets': raw, 'multiplier_classes': len(records),
              'all_have_clique_free9': all(r['clique_free9'] is not None for r in records),
              'elapsed_seconds': time.monotonic()-started, 'records': records}
    (HERE / 'erdos151-circulant36.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'records'}))


if __name__ == '__main__':
    main()

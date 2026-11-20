"""Audit all triangle-free circulant38 seeds of degree<=9, then private sets.

A triangle-free graph of independence number9 has maximum degree<=9.
An undirected circulant38 connection set consists of pairs +/-s, 1<=s<=18,
and optionally19. All such sets of degree<=9 are enumerated, identifying
only multiplier-equivalent sets. This is not an unrestricted Ramsey census.
"""

import itertools
import json
import math
from pathlib import Path
import runpy
import time

import networkx as nx


HERE = Path(__file__).resolve().parent


def main():
    helpers = runpy.run_path(str(HERE / 'erdos151-private-neighbours.py'))
    units = [a for a in range(1, 38) if math.gcd(a, 38) == 1]
    seen = set()
    good = []
    degree_counts = {}
    started = time.monotonic()
    for k in range(5):
        for positive in itertools.combinations(range(1, 19), k):
            for opposite in (False, True):
                steps = set(positive) | {38-s for s in positive}
                if opposite:
                    steps.add(19)
                if any((a+b) % 38 in steps for a in steps for b in steps):
                    continue
                canonical = (opposite, min(tuple(sorted(min(a*s % 38, 38-a*s % 38)
                                                          for s in positive))
                                           for a in units))
                if canonical in seen:
                    continue
                seen.add(canonical)
                degree = len(steps)
                degree_counts[degree] = degree_counts.get(degree, 0)+1
                graph = nx.Graph()
                graph.add_nodes_from(range(38))
                graph.add_edges_from((v, (v+s) % 38) for v in graph for s in steps)
                assert all(d == degree for _, d in graph.degree())
                assert all(not(set(graph[u]) & set(graph[v])) for u, v in graph.edges())
                maximal = []
                for independent in nx.find_cliques(nx.complement(graph)):
                    if len(independent) >= 10:
                        break
                    maximal.append(independent)
                else:
                    assert max(map(len, maximal)) == 9
                    seed = graph.subgraph(range(1, 38))
                    alpha, maxima = helpers['maximum_independent_masks'](seed)
                    assert alpha == 9
                    minimal, nodes = helpers['private_transversals'](seed, maxima)
                    triple = helpers['disjoint_triple'](minimal)
                    good.append({'positive_steps': positive, 'opposite': opposite,
                                 'degree': degree, 'edges': graph.number_of_edges(),
                                 'alpha': 9, 'maximal_independent_sets': len(maximal),
                                 'graph6': nx.to_graph6_bytes(graph, header=False).decode().strip(),
                                 'deleted_vertex': 0, 'maximum_independent_sets_after_deletion': len(maxima),
                                 'minimal_transversals': [list(helpers['vertices'](d)) for d in minimal],
                                 'private_search_nodes': nodes, 'three_disjoint': triple is not None,
                                 'triple': [list(helpers['vertices'](d)) for d in triple] if triple else None})
    result = {'scope': 'Complete triangle-free circulant38 census up to multiplier equivalence at degree<=9; exact private-set condition only. No unrestricted151 result.',
              'profiles_by_degree': degree_counts, 'profiles_checked': len(seen),
              'seeds': good, 'elapsed_seconds': time.monotonic()-started}
    (HERE / 'erdos151-circulant-extension.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

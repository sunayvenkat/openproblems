"""Search three other finite circulant counterexample targets for Erdos151.

At orders23,28,41, respectively beta<=6,7,9 would refute the conjecture.
Witnesses proving beta>=7,8,10 instead only exclude these finite families.
"""

import itertools
import json
import math
from pathlib import Path
import random
import runpy
import time

import networkx as nx


HERE = Path(__file__).resolve().parent


def main():
    helpers = runpy.run_path(str(HERE / 'erdos151-circulant36.py'))
    cases = []
    rng = random.Random(151232841)
    for n, target in ((23, 7), (28, 8), (41, 10)):
        started = time.monotonic()
        units = [a for a in range(1, n) if math.gcd(a, n) == 1]
        seen = set()
        records = []
        raw = 0
        for k in range((target-1)//2+1):
            for positive in itertools.combinations(range(1, (n+1)//2), k):
                for opposite in ((False, True) if n % 2 == 0 else (False,)):
                    if 2*k+opposite > target-1:
                        continue
                    raw += 1
                    canonical = (opposite, min(tuple(sorted(min(a*s % n, n-a*s % n)
                                                              for s in positive)) for a in units))
                    if canonical in seen:
                        continue
                    seen.add(canonical)
                    steps = set(positive) | {n-s for s in positive}
                    if opposite:
                        steps.add(n//2)
                    graph = nx.Graph()
                    graph.add_nodes_from(range(n))
                    graph.add_edges_from((v, (v+s) % n) for v in graph for s in steps)
                    assert all(d == len(steps) for _, d in graph.degree())
                    found = helpers['witness'](graph, target, rng)
                    if found is not None:
                        assert len(found) == target
                        helpers['verify'](graph, found)
                    records.append({'positive_steps': positive, 'opposite': opposite,
                                    'degree': len(steps), 'clique_free_set': found})
        result = {'order': n, 'target_size': target, 'raw_connection_sets': raw,
                  'multiplier_classes': len(records),
                  'all_witnesses_found': all(r['clique_free_set'] is not None for r in records),
                  'elapsed_seconds': time.monotonic()-started, 'records': records}
        cases.append(result)
        print(json.dumps({k: v for k, v in result.items() if k != 'records'}), flush=True)
    data = {'scope': 'Finite circulant families only; no unrestricted151 solution.', 'cases': cases}
    (HERE / 'erdos151-circulant-jumps.json').write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()

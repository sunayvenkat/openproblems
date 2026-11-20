"""Search a finite circulant family for an Erdős 151 counterexample.

An infeasible numerical optimization is only a candidate requiring exact proof.
Every exclusion is accompanied by a directly checked clique-free vertex set.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path('.research-tools/python').resolve()))
from itertools import combinations
from math import gcd
import json
import random
import time
import networkx as nx
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array


def maximal_cliques(graph):
    return [frozenset(c) for c in nx.find_cliques(graph) if len(c) >= 2]


def valid(vertices, cliques):
    return all(not c <= vertices for c in cliques)


def feasible_set(graph, target, cliques, anchor=False):
    n = len(graph)
    rows, columns = [], []
    for i, clique in enumerate(cliques):
        for v in clique:
            rows.append(i)
            columns.append(v)
    rows.extend([len(cliques)] * n)
    columns.extend(range(n))
    matrix = coo_array((np.ones(len(rows)),
                        (np.array(rows, dtype=np.int32), np.array(columns, dtype=np.int32))),
                       shape=(len(cliques) + 1, n)).tocsc()
    low = np.zeros(n)
    if anchor:
        low[0] = 1
    result = milp(np.zeros(n), integrality=np.ones(n),
                  bounds=Bounds(low, np.ones(n)),
                  constraints=LinearConstraint(matrix,
                      np.array([-np.inf] * len(cliques) + [target]),
                      np.array([len(c) - 1 for c in cliques] + [np.inf])),
                  options={'time_limit': 2, 'mip_rel_gap': 0})
    if result.x is not None:
        vertices = {i for i, x in enumerate(result.x) if x > .5}
        if len(vertices) >= target and valid(vertices, cliques):
            return vertices, result.status
    return None, result.status


def greedy_set(n, cliques, rng, target):
    incidence = [[] for _ in range(n)]
    for c in cliques:
        for v in c:
            incidence[v].append(c)
    best = set()
    for trial in range(12):
        order = list(range(n))
        rng.shuffle(order)
        if trial == 0:
            order.sort(key=lambda v: sum(1 / (len(c) - 1) for c in incidence[v]))
        vertices = set()
        for v in order:
            vertices.add(v)
            if any(c <= vertices for c in incidence[v]):
                vertices.remove(v)
            elif len(vertices) >= target:
                assert valid(vertices, cliques)
                return vertices
        if len(vertices) > len(best):
            best = vertices
    assert valid(best, cliques)
    return best


def selfcheck():
    rng = random.Random(151)
    fixtures = [(nx.empty_graph(5), 5), (nx.cycle_graph(5), 2),
                (nx.complete_graph(3), 2), (nx.complete_graph(4), 3),
                (nx.disjoint_union(nx.complete_graph(3), nx.complete_graph(3)), 4)]
    for graph, expected in fixtures:
        cliques = maximal_cliques(graph)
        brute = max(len(s) for k in range(len(graph) + 1)
                    for s in map(set, combinations(range(len(graph)), k)) if valid(s, cliques))
        assert brute == expected
        witness, status = feasible_set(graph, expected, cliques)
        assert witness is not None and valid(witness, cliques)
        if expected < len(graph):
            witness, status = feasible_set(graph, expected + 1, cliques)
            assert witness is None and status == 2
        assert valid(greedy_set(len(graph), cliques, rng, expected), cliques)
    for _ in range(20):
        graph = nx.gnp_random_graph(7, .4, seed=rng.randrange(10**9))
        actual = set(maximal_cliques(graph))
        brute = set()
        for k in range(2, 8):
            for group in combinations(range(7), k):
                vertices = frozenset(group)
                if all(graph.has_edge(u, v) for u, v in combinations(group, 2)) and not any(
                        all(graph.has_edge(u, v) for u in group) for v in set(range(7)) - vertices):
                    brute.add(vertices)
        assert actual == brute


selfcheck()
started = time.time()
n, target = 42, 10
units = [i for i in range(1, n) if gcd(i, n) == 1]
rng = random.Random(131126151)
stats = {'graphs_checked': 0, 'excluded_by_neighborhood': 0,
         'excluded_by_greedy': 0, 'excluded_by_milp_witness': 0,
         'unknown': 0, 'numerical_infeasibility_candidates': 0}
records, seen = [], set()
for pair_count in range(5):
    for jumps in combinations(range(1, n//2), pair_count):
        for antipodal in (False, True):
            connection = set(jumps) | {n-j for j in jumps}
            if antipodal:
                connection.add(n//2)
            canonical = min(tuple(sorted(i*d % n for d in connection)) for i in units)
            if canonical in seen:
                continue
            seen.add(canonical)
            graph = nx.Graph()
            graph.add_nodes_from(range(n))
            graph.add_edges_from((v, (v+d) % n) for v in range(n) for d in connection)
            cliques = maximal_cliques(graph)
            stats['graphs_checked'] += 1
            neighborhood = set(graph.neighbors(0))
            assert valid(neighborhood, cliques)
            witness, method = None, None
            if len(neighborhood) >= target:
                witness, method = neighborhood, 'neighborhood'
            else:
                vertices = greedy_set(n, cliques, rng, target)
                if len(vertices) >= target:
                    witness, method = vertices, 'greedy'
                else:
                    witness, status = feasible_set(graph, target, cliques, anchor=True)
                    if witness is not None:
                        method = 'milp_witness'
                    elif status == 2:
                        stats['numerical_infeasibility_candidates'] += 1
                        print(json.dumps({'candidate_connections': canonical,
                                          'cliques': [sorted(c) for c in cliques]}), flush=True)
                    else:
                        stats['unknown'] += 1
            if witness is not None:
                assert len(witness) >= target and valid(witness, cliques)
                stats['excluded_by_' + method] += 1
            records.append({'connections': canonical,
                            'witness': sorted(witness) if witness is not None else None,
                            'method': method})
            if stats['graphs_checked'] % 200 == 0:
                print(json.dumps({**stats, 'seconds': time.time()-started}), flush=True)
output = {'n': n, 'target': target, 'stats': stats, 'records': records,
          'seconds': time.time()-started,
          'scope': 'Finite circulant family, at most four antipodal jump pairs plus the optional half-turn. Positive vertex-set witnesses are exact; numerical infeasibility requires independent exact certification. No universal theorem.',
          'checks': 'Five independently brute-forced fixtures, MILP feasibility/infeasibility controls, 20 independent maximal-clique enumeration checks, and direct verification of every saved witness.'}
Path('erdos151-circulant-42.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps({k: v for k, v in output.items() if k != 'records'}), flush=True)

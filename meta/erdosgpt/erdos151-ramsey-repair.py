"""Search Erdős 151 at n=41 by obstructing clique-free 10-sets.

Numerical infeasibility is a candidate, never a proof of a counterexample.
The starting graph is Exoo's public (3,11;46) adjacency list:
https://cs.indstate.edu/ge/RAMSEY/g.3.11.46
"""
import argparse
from itertools import combinations
import json
from pathlib import Path
import random
import sys
import time

sys.path.insert(0, str(Path('.research-tools/python').resolve()))
import networkx as nx
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array


def cliques(graph):
    return [sum(1 << v for v in c) for c in nx.find_cliques(graph) if len(c) >= 2]


def free(witness, constraints):
    return all(witness & c != c for c in constraints)


def solve(graph, constraints, target):
    n = len(graph)
    rows, columns = [], []
    for i, c in enumerate(constraints):
        columns.extend(v for v in range(n) if c >> v & 1)
        rows.extend([i] * c.bit_count())
    columns.extend(range(n))
    rows.extend([len(constraints)] * n)
    matrix = coo_array((np.ones(len(rows)), (np.array(rows, dtype=np.int32),
                                            np.array(columns, dtype=np.int32))),
                       shape=(len(constraints) + 1, n)).tocsc()
    result = milp(np.zeros(n),
                  integrality=np.ones(n), bounds=Bounds(np.zeros(n), np.ones(n)),
                  constraints=LinearConstraint(matrix,
                      [-np.inf] * len(constraints) + [target],
                      [c.bit_count() - 1 for c in constraints] + [np.inf]),
                  options={'time_limit': 3, 'mip_rel_gap': 0})
    if result.x is not None:
        vertices = [v for v, x in enumerate(result.x) if x > .5]
        witness = sum(1 << v for v in vertices[:target])
        if len(vertices) >= target and free(witness, constraints):
            return witness, result.status
    return None, result.status


def remaining(pool, constraints):
    masks = np.array(pool, dtype=np.uint64)
    valid = np.ones(len(pool), dtype=bool)
    for c in constraints:
        valid &= masks & np.uint64(c) != np.uint64(c)
    return np.flatnonzero(valid).tolist()


def repair(graph, witness, budget, rng):
    graph = graph.copy()
    vertices = [v for v in graph if witness >> v & 1]
    chosen = set(rng.sample(vertices, 2 if rng.random() < .25 else 3))
    graph.add_edges_from(combinations(chosen, 2))
    for v in set(graph) - chosen:
        if all(graph.has_edge(v, u) for u in chosen):
            graph.remove_edge(v, rng.choice(sorted(chosen)))
    for v in chosen:
        while graph.degree(v) > 9:
            graph.remove_edge(v, rng.choice(list(set(graph[v]) - chosen)))
    # Restore edge budget without extending the newly created maximal clique.
    for _ in range(400):
        if graph.number_of_edges() >= budget:
            break
        available = [v for v in graph if graph.degree(v) < 9]
        if len(available) < 2:
            break
        u, v = rng.sample(available, 2)
        if graph.has_edge(u, v):
            continue
        graph.add_edge(u, v)
        if any(all(graph.has_edge(w, x) for x in chosen) for w in set(graph) - chosen):
            graph.remove_edge(u, v)
    constraints = cliques(graph)
    assert max(dict(graph.degree()).values()) <= 9
    assert not free(witness, constraints)
    return graph, constraints


def run(restarts, steps, seed):
    rng = random.Random(seed)
    for fixture, expected in [(nx.cycle_graph(5), 2), (nx.complete_graph(3), 2),
                              (nx.empty_graph(5), 5)]:
        constraints = cliques(fixture)
        brute = max(mask.bit_count() for mask in range(1 << len(fixture)) if free(mask, constraints))
        assert brute == expected
        assert solve(fixture, constraints, expected)[0] is not None
        if expected < len(fixture):
            witness, status = solve(fixture, constraints, expected + 1)
            assert witness is None and status == 2
    adjacency = [set(map(int, line.split())) for line in Path('erdos151-exoo46.txt').read_text().splitlines()]
    assert len(adjacency) == 46
    assert all(v not in adjacency[v] and all(v in adjacency[u] for u in adjacency[v]) for v in range(46))
    original = nx.Graph()
    original.add_nodes_from(range(46))
    original.add_edges_from((v, u) for v in range(46) for u in adjacency[v])
    assert max(len(c) for c in nx.find_cliques(original)) == 2
    started = time.time()
    assert max(dict(original.degree()).values()) <= 10
    degree_ten = sum(1 << v for v in original if original.degree(v) == 10)
    closed = [(1 << v) | sum(1 << u for u in original[v]) for v in original]
    calls, accepted, seen_graphs, candidate, best_pool = 0, 0, set(), None, 0
    unknowns, endpoints = [], []
    for restart in range(restarts):
        while True:
            deleted = rng.sample(range(46), 5)
            covered = closed[deleted[0]] | closed[deleted[1]] | closed[deleted[2]] | closed[deleted[3]] | closed[deleted[4]]
            if degree_ten & ~covered == 0:
                break
        keep = sorted(set(range(46)) - set(deleted))
        graph = nx.convert_node_labels_to_integers(original.subgraph(keep))
        assert max(dict(graph.degree()).values()) <= 9
        constraints, pool = cliques(graph), []
        witness, status = solve(graph, constraints, 10)
        calls += 1
        assert witness is not None
        pool.append(witness)
        budget = graph.number_of_edges()
        for step in range(steps):
            available = remaining(pool, constraints)
            if not available:
                witness, status = solve(graph, constraints, 10)
                calls += 1
                if witness is None:
                    if status == 2:
                        candidate = dict(edges=sorted(map(sorted, graph.edges())),
                                         n=41, source_vertices=keep, restart=restart, step=step)
                        break
                    unknowns.append(nx.to_graph6_bytes(graph, header=False).strip().decode())
                    break
                assert witness not in pool
                pool.append(witness)
                available = [len(pool) - 1]
            witness = pool[rng.choice(available)]
            proposals = []
            for _ in range(6):
                altered, new_constraints = repair(graph, witness, budget, rng)
                encoded = nx.to_graph6_bytes(altered, header=False).strip().decode()
                count = len(remaining(pool, new_constraints))
                proposals.append((count + (.1 if encoded in seen_graphs else 0),
                                  rng.random(), altered, new_constraints, encoded))
            _, _, graph, constraints, encoded = min(proposals, key=lambda x: x[:2])
            seen_graphs.add(encoded)
            accepted += 1
            best_pool = max(best_pool, len(pool))
        if candidate is None:
            available = remaining(pool, constraints)
            if available:
                witness = pool[available[0]]
            else:
                witness, status = solve(graph, constraints, 10)
                calls += 1
                if witness is None and status == 2:
                    candidate = dict(edges=sorted(map(sorted, graph.edges())),
                                     n=41, source_vertices=keep, restart=restart, step='endpoint')
                elif witness is None:
                    unknowns.append(nx.to_graph6_bytes(graph, header=False).strip().decode())
            if witness is not None:
                assert witness.bit_count() == 10 and free(witness, constraints)
                endpoints.append(dict(edges=sorted(map(sorted, graph.edges())), n=41,
                                      witness=[v for v in graph if witness >> v & 1]))
        print(json.dumps(dict(restart=restart + 1, pool=len(pool), solver_calls=calls,
                              seconds=time.time() - started, candidate=candidate is not None)), flush=True)
        if candidate:
            break
    result = dict(seed=seed, restarts=restart + 1, accepted=accepted, solver_calls=calls,
                  distinct_graphs=len(seen_graphs), largest_witness_pool=best_pool,
                  candidate=candidate, unknown_graphs=unknowns, endpoints=endpoints, seconds=time.time() - started,
                  scope='Finite randomized repair search. Every feasible 10-set was checked directly. A numerical infeasibility candidate requires independent exact proof; no universal theorem is inferred.')
    Path(f'erdos151-ramsey-repair-{seed}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'endpoints'}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--restarts', type=int, default=20)
    parser.add_argument('--steps', type=int, default=250)
    parser.add_argument('--seed', type=int, default=141126151)
    args = parser.parse_args()
    assert args.restarts > 0 and args.steps > 0
    run(args.restarts, args.steps, args.seed)

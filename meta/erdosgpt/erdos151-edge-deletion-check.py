"""Exact obstruction to a tempting triangle-edge deletion lemma, not to Erdős 151."""
import json
from pathlib import Path


def constraints(adjacency):
    n = len(adjacency)
    result = []
    for mask in range(1 << n):
        if mask.bit_count() < 2:
            continue
        common = (1 << n) - 1
        clique = True
        for v in range(n):
            if mask >> v & 1:
                if mask & ~(adjacency[v] | (1 << v)):
                    clique = False
                    break
                common &= adjacency[v]
        if clique and not common:
            result.append(mask)
    return result


def beta(adjacency):
    cliques = constraints(adjacency)
    best = 0
    witness = 0
    for mask in range(1 << len(adjacency)):
        if mask.bit_count() > best and all(mask & c != c for c in cliques):
            best, witness = mask.bit_count(), mask
    return best, [v for v in range(len(adjacency)) if witness >> v & 1]


assert beta([6, 5, 3])[0] == 2
assert beta([18, 5, 10, 20, 9])[0] == 2
edges = set()
for i in range(5):
    upper, lower = 1 + i, 6 + i
    for u, v in [(0, upper), (11, lower), (upper, 1 + (i + 1) % 5),
                 (lower, 6 + (i + 1) % 5), (upper, lower),
                 (upper, 6 + (i - 1) % 5)]:
        edges.add(tuple(sorted((u, v))))
adjacency = [0] * 12
for u, v in edges:
    adjacency[u] |= 1 << v
    adjacency[v] |= 1 << u
assert len(edges) == 30 and all(a.bit_count() == 5 for a in adjacency)
assert len(constraints(adjacency)) == 20
assert all(c.bit_count() == 3 for c in constraints(adjacency))
original, witness = beta(adjacency)
assert original == 6
records = []
for u, v in sorted(edges):
    assert (adjacency[u] & adjacency[v]).bit_count() == 2
    altered = adjacency.copy()
    altered[u] &= ~(1 << v)
    altered[v] &= ~(1 << u)
    value, after_witness = beta(altered)
    assert value == 7
    records.append(dict(deleted_edge=[u, v], beta=value, witness=after_witness))
result = dict(graph='Icosahedron from two 5-cycles and two poles', edges=sorted(edges),
              beta=original, witness=witness, deletions=records,
              proof='For each graph, enumerate all 2^12 subsets to obtain every maximal clique and the exact maximum clique-free subset size.',
              conclusion='Deleting any triangle edge increases beta from 6 to 7. The proposed monotone edge-elimination lemma is false.',
              scope='Counterexample to an auxiliary proof shortcut only. This does not refute Erdős 151.')
Path('erdos151-edge-deletion-obstruction.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({k: v for k, v in result.items() if k not in ('edges', 'deletions')}))

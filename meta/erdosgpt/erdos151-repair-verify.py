"""Verify final repair-search witnesses using integer masks and no graph library."""
import json
from pathlib import Path


def check(n, edges, vertices):
    adjacency = [0] * n
    for u, v in edges:
        assert 0 <= u < v < n
        adjacency[u] |= 1 << v
        adjacency[v] |= 1 << u
    for subset in range(1 << len(vertices)):
        if subset.bit_count() < 2:
            continue
        clique = [vertices[i] for i in range(len(vertices)) if subset >> i & 1]
        if any(adjacency[u] >> v & 1 == 0 for i, u in enumerate(clique) for v in clique[i + 1:]):
            continue
        common = (1 << n) - 1
        for v in clique:
            common &= adjacency[v]
        if common == 0:
            return False
    return True


assert check(3, [(0, 1), (0, 2), (1, 2)], [0, 1])
assert not check(3, [(0, 1), (0, 2), (1, 2)], [0, 1, 2])
assert not check(3, [(0, 1)], [0, 1])
saved = json.loads(Path('erdos151-ramsey-repair-141126151.json').read_text())
assert saved['candidate'] is None and not saved['unknown_graphs']
assert len(saved['endpoints']) == saved['restarts']
for graph in saved['endpoints']:
    assert graph['n'] == 41 and len(set(graph['witness'])) == 10
    assert all(0 <= v < 41 for v in graph['witness'])
    assert max(sum(v in edge for edge in graph['edges']) for v in range(41)) <= 9
    assert check(graph['n'], graph['edges'], graph['witness'])
result = dict(endpoints_checked=len(saved['endpoints']), all_valid=True,
              method='Enumerate every subset of each saved 10-set. Every clique of size at least two has an extending vertex outside it.',
              scope='Exact integer checks of the saved final graphs only. No exhaustive search of all 41-vertex graphs or universal proof.')
Path('erdos151-repair-verification.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))

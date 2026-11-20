"""Check whether the saved repair endpoints fall under the five-color sufficient condition."""
import json
from pathlib import Path
import time


def coloring(adjacency, k, seconds=3):
    n = len(adjacency)
    colors = [-1] * n
    deadline = time.monotonic() + seconds

    def visit(left, used):
        if not left:
            return colors.copy()
        if time.monotonic() > deadline:
            raise TimeoutError
        masks = {v: {colors[w] for w in adjacency[v] if colors[w] >= 0} for v in left}
        v = max(left, key=lambda x: (len(masks[x]), len(adjacency[x])))
        for c in range(min(k, used + 1)):
            if c not in masks[v]:
                colors[v] = c
                result = visit(left - {v}, max(used, c + 1))
                if result is not None:
                    return result
        colors[v] = -1
        return None

    return visit(set(range(n)), 0)


assert coloring([{j for j in range(6) if j != i} for i in range(6)], 5) is None
assert coloring([{(i - 1) % 5, (i + 1) % 5} for i in range(5)], 2) is None
assert coloring([{(i - 1) % 5, (i + 1) % 5} for i in range(5)], 3) is not None
saved = json.loads(Path('erdos151-ramsey-repair-141126151.json').read_text())
records = []
for index, graph in enumerate(saved['endpoints']):
    adjacency = [set() for _ in range(graph['n'])]
    for u, v in graph['edges']:
        adjacency[u].add(v)
        adjacency[v].add(u)
    try:
        colors = coloring(adjacency, 5)
        status = 'five_coloring' if colors is not None else 'not_five_colorable'
    except TimeoutError:
        colors, status = None, 'unknown'
    if colors is not None:
        assert all(colors[u] != colors[v] for u, v in graph['edges'])
        red = [set() for _ in adjacency]
        for u, v in graph['edges']:
            if (colors[u] - colors[v]) % 5 in (1, 4) or not adjacency[u] & adjacency[v]:
                red[u].add(v)
                red[v].add(u)
        assert all(not red[u] & red[v] for u in range(len(red)) for v in red[u])
        # Any triangle has three distinct colors, and every such triple spans a C5 edge.
        assert all(any((colors[u] - colors[v]) % 5 in (1, 4)
                       for u, v in ((a, b), (a, c), (b, c)))
                   for a in range(len(red)) for b in adjacency[a] if b > a
                   for c in adjacency[a] & adjacency[b] if c > b)
    records.append(dict(index=index, status=status, colors=colors))
output = dict(records=records,
              proof='A proper five-coloring maps every triangle to three distinct vertices of C5. Red C5 edges form a triangle-free spanning subgraph and meet every clique of size at least three. Adding all maximal edges preserves triangle-freeness and meets the remaining maximal cliques.',
              scope='A sufficient condition only. Failure to find a five-coloring does not refute Erdős 151.')
Path('erdos151-five-color-filter.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps({status: sum(r['status'] == status for r in records)
                  for status in ('five_coloring', 'not_five_colorable', 'unknown')}))

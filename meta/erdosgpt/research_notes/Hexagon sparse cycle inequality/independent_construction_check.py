"""Independent exact checks of the three-terminal spectrum formula."""

from collections import deque
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json


def adjacency(n, edges):
    graph = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < v < n
        graph[u].add(v)
        graph[v].add(u)
    return graph


def cycles(graph):
    lengths = set()
    for start in range(len(graph)):
        def visit(path, used):
            for w in graph[path[-1]]:
                if w == start and len(path) >= 3 and path[1] < path[-1]:
                    lengths.add(len(path))
                elif w > start and w not in used:
                    visit(path + [w], used | {w})
        visit([start], {start})
    return lengths


def path_supports(graph, start, end, terminals):
    avoiding, through = set(), set()
    middle = (set(terminals) - {start, end}).pop()
    def visit(path, used):
        if path[-1] == end:
            if not (set(path[1:-1]) & set(terminals)):
                avoiding.add(len(path) - 1)
            if middle in path:
                through.add(len(path) - 1)
            return
        for w in graph[path[-1]] - used:
            visit(path + [w], used | {w})
    visit([start], {start})
    return avoiding, through


def parallel(n, edges, copies):
    assert all(not (u < 3 and v < 3) for u, v in edges)
    output = set()
    for c in range(copies):
        def image(v):
            return v if v < 3 else 3 + c * (n - 3) + v - 3
        output.update(tuple(sorted((image(u), image(v)))) for u, v in edges)
    order = 3 + copies * (n - 3)
    assert len(output) == copies * len(edges)
    assert len(output) - 2 * (order - 2) == copies * (len(edges) - 2 * (n - 3)) - 2
    return adjacency(order, output)


def connected_after_deletion(graph, removed):
    remaining = set(range(len(graph))) - set(removed)
    if not remaining:
        return True
    seen, queue = {min(remaining)}, deque([min(remaining)])
    while queue:
        for w in graph[queue.popleft()] & remaining:
            if w not in seen:
                seen.add(w)
                queue.append(w)
    return seen == remaining


def three_connected(graph):
    return len(graph) >= 4 and all(connected_after_deletion(graph, cut)
                                 for size in range(3)
                                 for cut in combinations(range(len(graph)), size))


assert cycles(adjacency(5, {(i, i + 1) for i in range(4)} | {(0, 4)})) == {5}
assert cycles(adjacency(4, set(combinations(range(4), 2)))) == {3, 4}
assert not cycles(adjacency(4, {(0, 3), (1, 3), (2, 3)}))

records = []
for name, n, edges, copies_to_check in [
    ("three_leaf_star", 4, {(0, 3), (1, 3), (2, 3)}, [1, 2, 3, 4]),
    ("K3_3", 6, {(u, v) for u in range(3) for v in range(3, 6)}, [2]),
]:
    graph = adjacency(n, edges)
    c = cycles(graph)
    supports = {pair: path_supports(graph, *pair, {0, 1, 2})
                for pair in combinations(range(3), 2)}
    assert all(p == {2} for p, _ in supports.values())
    assert all(r == (set() if name == "three_leaf_star" else {4})
               for _, r in supports.values())
    two = set(c)
    for p, r in supports.values():
        two |= {a + b for a in p for b in p}
        two |= {a + b for a in r for b in p}
    triple = {a + b + c for a in supports[(0, 1)][0]
              for b in supports[(1, 2)][0] for c in supports[(0, 2)][0]}
    for count in copies_to_check:
        assembled = parallel(n, edges, count)
        actual = cycles(assembled)
        expected = c if count == 1 else two if count == 2 else two | triple
        assert actual == expected
        if name == "K3_3":
            assert three_connected(graph) and three_connected(assembled)
        records.append({"base": name, "copies": count,
                        "order": len(assembled),
                        "edges": sum(map(len, assembled)) // 2,
                        "cycle_lengths": sorted(actual),
                        "harmonic_mass": str(sum(Fraction(1, ell) for ell in actual))})

assert records[1]["cycle_lengths"] == [4]
assert records[2]["cycle_lengths"] == records[3]["cycle_lengths"] == [4, 6]

pairs = list(combinations(range(5), 2))
petersen_edges = {(i, j) for i, j in combinations(range(10), 2)
                  if set(pairs[i]).isdisjoint(pairs[j])}
petersen = adjacency(10, petersen_edges)
assert len(petersen_edges) == 15 and all(len(v) == 3 for v in petersen)
assert three_connected(petersen)
triples = []
for terminal_tuple in combinations(range(10), 3):
    s = set(terminal_tuple)
    if any(v in petersen[u] for u, v in combinations(terminal_tuple, 2)):
        continue
    for u, v in combinations(terminal_tuple, 2):
        common = (petersen[u] & petersen[v]) - s
        assert common
    triples.append(list(terminal_tuple))
assert triples
assert Fraction(1, 10) + Fraction(1, 11) + Fraction(1, 12) == Fraction(181, 660) > Fraction(1, 4)
assert Fraction(1, 5) + Fraction(1, 20) == Fraction(1, 4)

result = {"status": "PASS; review diagnostics only; full target unresolved",
          "spectrum_records": records,
          "petersen": {"vertices": 10, "edges": 15, "three_connected": True,
                       "independent_terminal_triples": len(triples),
                       "all_pairs_have_S_avoiding_length_2_path": True}}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))

"""Exact certificates for one local induction obstruction, not a target search."""

from collections import deque
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from time import perf_counter
import json


def graph(n, edges):
    result = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v
        result[u].add(v)
        result[v].add(u)
    return result


def spectrum(adj):
    result = set()
    for start in range(len(adj)):
        def visit(path, used):
            for nxt in adj[path[-1]]:
                if nxt == start and len(path) >= 3:
                    result.add(len(path))
                elif nxt > start and nxt not in used:
                    visit(path + [nxt], used | {nxt})
        visit([start], {start})
    return result


def mass(lengths):
    return sum((Fraction(1, length) for length in lengths), Fraction())


def deleted(adj, vertex):
    return [neighbors - {vertex} if i != vertex else set()
            for i, neighbors in enumerate(adj)]


def check_cycle(adj, cycle):
    assert len(cycle) >= 3 and len(cycle) == len(set(cycle))
    assert all(cycle[(i + 1) % len(cycle)] in adj[v]
               for i, v in enumerate(cycle))


def connected_without(adj, removed):
    remaining = set(range(len(adj))) - set(removed)
    if not remaining:
        return True
    start = min(remaining)
    seen = {start}
    queue = deque([start])
    while queue:
        for nxt in adj[queue.popleft()] - set(removed) - seen:
            seen.add(nxt)
            queue.append(nxt)
    return seen == remaining


started = perf_counter()
deadline = started + 20


def exact_path(adj, start, end, length, forbidden=()):
    """Find one simple path; a wall-clock cap bounds any unsuccessful attempt."""
    distances = {end: 0}
    queue = deque([end])
    banned = set(forbidden)
    while queue:
        v = queue.popleft()
        for nxt in adj[v] - banned - distances.keys():
            distances[nxt] = distances[v] + 1
            queue.append(nxt)

    def visit(path, used, remaining):
        if perf_counter() >= deadline:
            raise TimeoutError("20-second certificate-construction cap")
        v = path[-1]
        if remaining == 0:
            return path if v == end else None
        if v == end or distances.get(v, length + 1) > remaining:
            return None
        if remaining == 1:
            return path + [end] if end in adj[v] and end not in used else None
        for nxt in sorted(adj[v] - used - banned - {end}):
            found = visit(path + [nxt], used | {nxt}, remaining - 1)
            if found is not None:
                return found
        return None

    return visit([start], {start} | banned, length)


def exact_cycle(adj, length):
    for start in range(len(adj)):
        for u, v in combinations(sorted(adj[start]), 2):
            path = exact_path(adj, u, v, length - 2, forbidden={start})
            if path is not None:
                return [start] + path
    return None


# Exhaustive small controls validate the spectrum routine and the cube assertion.
assert spectrum(graph(5, [(i, (i + 1) % 5) for i in range(5)])) == {5}
assert spectrum(graph(4, combinations(range(4), 2))) == {3, 4}
cube = graph(8, [(u, v) for u, v in combinations(range(8), 2)
                 if (u ^ v).bit_count() == 1])
assert spectrum(cube) == {4, 6, 8}
cube_cases = 0
for v in range(8):
    for x, y in combinations(sorted(cube[v]), 2):
        completed = deleted(cube, v)
        completed[x].add(y)
        completed[y].add(x)
        assert spectrum(completed) == set(range(3, 8))
        cube_cases += 1
assert mass({4, 6, 8}) == Fraction(13, 24)
assert mass(range(3, 8)) == Fraction(153, 140)

# Points and lines of the projective plane over F_3, derived directly.
vectors = [v for v in product(range(3), repeat=3)
           if any(v) and next(x for x in v if x) == 1]
assert len(vectors) == 13
edges = [(i, 13 + j) for i, p in enumerate(vectors)
         for j, line in enumerate(vectors)
         if sum(x * y for x, y in zip(p, line)) % 3 == 0]
plane = graph(26, edges)
assert len(edges) == 52 and all(len(neighbors) == 4 for neighbors in plane)
assert all(len(plane[u] & plane[v]) == 1
           for side in (range(13), range(13, 26))
           for u, v in combinations(side, 2))

# Fix exactly one matching of four edges; this is not a family enumeration.
removed = []
used = set()
for edge in edges:
    if not (set(edge) & used):
        removed.append(edge)
        used.update(edge)
    if len(removed) == 4:
        break
assert len(removed) == 4 and len(used) == 8
base = graph(26, [edge for edge in edges if edge not in removed])
assert sum(map(len, base)) // 2 == 48 == 2 * (26 - 2)
assert sorted(map(len, base)) == [3] * 8 + [4] * 18
assert all(connected_without(base, cut)
           for size in range(3) for cut in combinations(range(26), size))

# Bipartiteness and codegrees <=1 bound the ENTIRE unknown spectrum from above.
assert all(v >= 13 for u in range(13) for v in base[u])
assert all(len(base[u] & base[v]) <= 1
           for side in (range(13), range(13, 26))
           for u, v in combinations(side, 2))
upper = mass(range(6, 27, 2))
lower = mass(range(5, 13))
assert lower > upper

result = {"status": "constructing", "target_status": "unresolved",
          "cube_cases": cube_cases, "cube_mass": "13/24",
          "cube_completion_mass": "153/140", "plane_vectors": vectors,
          "removed_matching": removed, "edges": [edge for edge in edges if edge not in removed],
          "base_mass_upper": str(upper), "completion_mass_lower": str(lower),
          "vertex_certificates": []}

try:
    for v in range(26):
        remainder = deleted(base, v)
        even = {}
        for length in (6, 8, 10, 12):
            witness = exact_cycle(remainder, length)
            assert witness is not None, (v, length)
            check_cycle(remainder, witness)
            even[str(length)] = witness
        record = {"vertex": v, "degree": len(base[v]), "even_cycles": even,
                  "neighbor_pair_certificates": []}
        for x, y in combinations(sorted(base[v]), 2):
            assert y not in remainder[x]
            augmented = [set(neighbors) for neighbors in remainder]
            augmented[x].add(y)
            augmented[y].add(x)
            odd = {}
            for length in (5, 7, 9, 11):
                witness = exact_path(remainder, x, y, length - 1)
                assert witness is not None, (v, x, y, length)
                check_cycle(augmented, witness)
                odd[str(length)] = witness
            record["neighbor_pair_certificates"].append({"pair": [x, y], "odd_cycles": odd})
        result["vertex_certificates"].append(record)
    assert sum(len(r["neighbor_pair_certificates"])
               for r in result["vertex_certificates"]) == 132
    result["status"] = "PASS: every local completion increases harmonic mass; target unresolved"
except TimeoutError as error:
    result["status"] = "TERMINAL TIME LIMIT: partial certificates only; no universal conclusion"
    result["error"] = str(error)

result["elapsed_seconds"] = perf_counter() - started
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items()
                  if key not in {"plane_vectors", "edges", "vertex_certificates"}}))
assert result["status"].startswith("PASS"), result["status"]

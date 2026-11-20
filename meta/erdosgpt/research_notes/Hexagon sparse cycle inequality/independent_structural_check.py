"""Replay one saved certificate independently; no graph-family search."""

from fractions import Fraction
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from time import perf_counter
import json


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def adjacency(n, edges):
    rows = [0] * n
    for u, v in edges:
        assert 0 <= u < v < n
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return rows


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def connected(rows, active):
    reached = active & -active
    frontier = reached
    while frontier:
        neighbors = 0
        for vertex in bits(frontier):
            neighbors |= rows[vertex]
        frontier = neighbors & active & ~reached
        reached |= frontier
    return reached == active


def spectrum_by_subsets(rows, active):
    """Endpoint/subset dynamic program, rather than cycle-path enumeration."""
    lengths = set()
    for root in bits(active):
        allowed = active & ~((1 << (root + 1)) - 1)
        states = {(1 << root, root)}
        while states:
            following = set()
            for mask, last in states:
                size = mask.bit_count()
                if size >= 3 and rows[last] & (1 << root):
                    lengths.add(size)
                for nxt in bits(rows[last] & allowed & ~mask):
                    following.add((mask | (1 << nxt), nxt))
            states = following
    return lengths


def mass(lengths):
    return sum((Fraction(1, length) for length in lengths), Fraction())


def verify_cycle(vertices, length, active, edges):
    assert len(vertices) == length == len(set(vertices))
    assert all(active & (1 << vertex) for vertex in vertices)
    assert all(edge(vertices[i - 1], vertices[i]) in edges
               for i in range(length))


started = perf_counter()
folder = Path(__file__).parent
raw = (folder / "structural_completion_check.json").read_bytes()
saved = json.loads(raw)
assert saved["status"].startswith("PASS")

# Self-check the independent subset routine on a forest, a cycle and a clique.
assert spectrum_by_subsets(adjacency(4, {(0, 1), (1, 2), (2, 3)}), 15) == set()
assert spectrum_by_subsets(adjacency(5, {edge(i, (i + 1) % 5) for i in range(5)}), 31) == {5}
assert spectrum_by_subsets(adjacency(4, set(combinations(range(4), 2))), 15) == {3, 4}

cube_edges = {pair for pair in combinations(range(8), 2)
              if bin(pair[0] ^ pair[1]).count("1") == 1}
cube_rows = adjacency(8, cube_edges)
assert len(cube_edges) == 12
assert spectrum_by_subsets(cube_rows, 255) == {4, 6, 8}
cube_cases = 0
for vertex in range(8):
    active = 255 ^ (1 << vertex)
    remaining = {pair for pair in cube_edges if vertex not in pair}
    for pair in combinations(bits(cube_rows[vertex]), 2):
        completed = remaining | {edge(*pair)}
        assert len(completed) == 10
        assert spectrum_by_subsets(adjacency(8, completed), active) == set(range(3, 8))
        cube_cases += 1
assert cube_cases == saved["cube_cases"] == 24
assert mass({4, 6, 8}) == Fraction(saved["cube_mass"]) == Fraction(13, 24)
assert mass(range(3, 8)) == Fraction(saved["cube_completion_mass"]) == Fraction(153, 140)
assert Fraction(153, 140) - Fraction(13, 24) == Fraction(463, 840)

# The corrected gain term must exclude the full old spectrum, not just G-v.
theta = {(0, 2), (1, 2), (0, 3), (1, 3), (0, 4), (4, 5), (1, 5)}
theta_old = spectrum_by_subsets(adjacency(6, theta), 63)
theta_remainder = {pair for pair in theta if 0 not in pair}
theta_base = spectrum_by_subsets(adjacency(6, theta_remainder), 62)
theta_new = spectrum_by_subsets(adjacency(6, theta_remainder | {(2, 4)}), 62)
assert (theta_old, theta_base, theta_new) == ({4, 5}, set(), {4})
assert mass(theta_new) - mass(theta_old) == Fraction(-1, 5)
assert mass(theta_new - theta_base) - mass(theta_old - theta_new) == Fraction(1, 20)

# Normalize all nonzero vectors projectively, independently of producer filtering.
reps = set()
for vector in product(range(3), repeat=3):
    if vector == (0, 0, 0):
        continue
    leading = next(value for value in vector if value)
    reps.add(tuple((value * pow(leading, -1, 3)) % 3 for value in vector))
reps = sorted(reps)
assert reps == [tuple(vector) for vector in saved["plane_vectors"]]
plane_edges = {(i, 13 + j) for i, point in enumerate(reps)
               for j, line in enumerate(reps)
               if sum(point[k] * line[k] for k in range(3)) % 3 == 0}
assert len(reps) == 13 and len(plane_edges) == 52
matching = {(0, 14), (1, 13), (2, 16), (3, 15)}
assert matching == {tuple(pair) for pair in saved["removed_matching"]}
assert matching <= plane_edges and len({v for pair in matching for v in pair}) == 8
base_edges = plane_edges - matching
assert base_edges == {tuple(pair) for pair in saved["edges"]}
assert len(base_edges) == len(saved["edges"]) == 48
rows = adjacency(26, base_edges)
assert sorted(row.bit_count() for row in rows) == [3] * 8 + [4] * 18
assert all(u < 13 <= v for u, v in base_edges)
for side in (range(13), range(13, 26)):
    assert all((rows[u] & rows[v]).bit_count() <= 1 for u, v in combinations(side, 2))
active_all = (1 << 26) - 1
cut_cases = 0
for count in range(3):
    for removed in combinations(range(26), count):
        active = active_all ^ sum(1 << v for v in removed)
        assert connected(rows, active)
        cut_cases += 1
assert cut_cases == 352

records = saved["vertex_certificates"]
assert len(records) == 26 and {rec["vertex"] for rec in records} == set(range(26))
pair_certificates = path_witnesses = even_witnesses = completion_cases = 0
auxiliary_edge_counts = set()
for record in records:
    vertex = record["vertex"]
    degree = rows[vertex].bit_count()
    assert degree == record["degree"]
    active = active_all ^ (1 << vertex)
    remainder = {pair for pair in base_edges if vertex not in pair}
    assert set(record["even_cycles"]) == {"6", "8", "10", "12"}
    for length, cycle in record["even_cycles"].items():
        verify_cycle(cycle, int(length), active, remainder)
        even_witnesses += 1
    pairs = [edge(*pair) for pair in combinations(bits(rows[vertex]), 2)]
    certs = {edge(*item["pair"]): item for item in record["neighbor_pair_certificates"]}
    assert len(certs) == len(record["neighbor_pair_certificates"]) == len(pairs)
    assert set(certs) == set(pairs)
    for pair, certificate in certs.items():
        assert pair not in remainder
        assert set(certificate["odd_cycles"]) == {"5", "7", "9", "11"}
        augmented = remainder | {pair}
        auxiliary_edge_counts.add(len(augmented))
        for length, path in certificate["odd_cycles"].items():
            length = int(length)
            assert len(path) == length and (path[0], path[-1]) == pair
            assert vertex not in path
            assert all(edge(path[i - 1], path[i]) in remainder for i in range(1, length))
            verify_cycle(path, length, active, augmented)
            path_witnesses += 1
        pair_certificates += 1
    for additions in combinations(pairs, degree - 2):
        completed = remainder | set(additions)
        assert len(completed) == 46 == 2 * (active.bit_count() - 2)
        witness_pair = additions[0]
        for length, cycle in record["even_cycles"].items():
            verify_cycle(cycle, int(length), active, completed)
        for length, cycle in certs[witness_pair]["odd_cycles"].items():
            verify_cycle(cycle, int(length), active, completed)
        completion_cases += 1
assert (even_witnesses, pair_certificates, path_witnesses, completion_cases) == (104, 132, 528, 294)
assert auxiliary_edge_counts == {45, 46}
upper = mass(range(6, 27, 2))
lower = mass(range(5, 13))
assert upper == Fraction(saved["base_mass_upper"]) == Fraction(605453, 720720)
assert lower == Fraction(saved["completion_mass_lower"]) == Fraction(28271, 27720)
assert lower - upper == Fraction(129593, 720720) > 0

report = {"status": "PASS", "input_sha256": sha256(raw).hexdigest(),
          "cube_cases": cube_cases, "cut_cases": cut_cases,
          "even_cycle_witnesses": even_witnesses, "neighbor_pair_certificates": pair_certificates,
          "simple_path_witnesses": path_witnesses, "exact_density_completions": completion_cases,
          "auxiliary_edge_counts": sorted(auxiliary_edge_counts),
          "base_mass_upper": str(upper), "completion_mass_lower": str(lower),
          "strict_gap": str(lower - upper), "elapsed_seconds": perf_counter() - started}
(folder / "independent_structural_check.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report))

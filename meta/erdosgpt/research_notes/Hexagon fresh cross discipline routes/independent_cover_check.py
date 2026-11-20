"""Independent exact checks of the two examples in algebra.md."""

from collections import Counter, deque
from fractions import Fraction
from itertools import product
from pathlib import Path
import json


def edge(u, v):
    assert u != v
    return tuple(sorted((u, v)))


def cycle_edges(cycle):
    assert len(set(cycle)) == len(cycle)
    return [edge(cycle[i], cycle[(i + 1) % len(cycle)]) for i in range(len(cycle))]


def mul(g, h):
    x, y, z = g
    u, v, w = h
    return ((x + u) % 5, (y + v) % 5, (z + w + x * v) % 5)


def inverse(g):
    x, y, z = g
    return (-x % 5, -y % 5, (x * y - z) % 5)


identity = (0, 0, 0)
elements = list(product(range(5), repeat=3))
a, b = (1, 0, 0), (0, 1, 0)
h = mul(a, b)


def powers(g):
    result, v = [], identity
    while v not in result:
        result.append(v)
        v = mul(v, g)
    assert v == identity
    return result


assert mul(a, b) != mul(b, a)
assert len(powers(a)) == len(powers(b)) == len(powers(h)) == 5
for g in elements:
    assert mul(g, inverse(g)) == mul(inverse(g), g) == identity
generators = [a, inverse(a), b, inverse(b)]
assert len(set(generators)) == 4
seen, queue = {identity}, deque([identity])
while queue:
    g = queue.popleft()
    for s in generators:
        v = mul(g, s)
        if v not in seen:
            seen.add(v)
            queue.append(v)
assert seen == set(elements)

graph_edges = {edge(g, mul(g, s)) for g in elements for s in generators}
positive_a = [edge(g, mul(g, a)) for g in elements]
positive_b = [edge(g, mul(g, b)) for g in elements]
assert len(graph_edges) == 250
assert len(set(positive_a)) == len(set(positive_b)) == 125
assert set(positive_a).isdisjoint(positive_b)
assert set(positive_a) | set(positive_b) == graph_edges

unseen, alternating, alternating_counts = set(elements), [], Counter()
while unseen:
    x = min(unseen)
    coset = [mul(x, v) for v in powers(h)]
    assert len(set(coset)) == 5 and set(coset) <= unseen
    unseen.difference_update(coset)
    cycle = [w for v in coset for w in (v, mul(v, a))]
    assert len(cycle) == 10
    alternating_counts.update(cycle_edges(cycle))
    alternating.append(cycle)
assert len(alternating) == 25
assert alternating_counts == Counter({e: 1 for e in graph_edges})

unseen, generator_cycles, generator_counts = set(elements), [], Counter()
while unseen:
    x = min(unseen)
    cycle = [mul(x, v) for v in powers(a)]
    assert len(set(cycle)) == 5 and set(cycle) <= unseen
    unseen.difference_update(cycle)
    generator_counts.update(cycle_edges(cycle))
    generator_cycles.append(cycle)
assert len(generator_cycles) == 25
assert generator_counts == Counter({e: 1 for e in positive_a})
assert 125 > max(20, 4 * 5)
assert len(alternating) - 4 > 0 and len(generator_cycles) - 4 > 0
assert 125 + 4 == 129 and 2 * 125 + 4 == 254
assert Fraction(1, 5) + Fraction(1, 10) == Fraction(3, 10) > Fraction(1, 4)

square_counts = Counter()
for x, y in product(range(5), repeat=2):
    cycle = [(x, y), ((x + 1) % 5, y),
             ((x + 1) % 5, (y + 1) % 5), (x, (y + 1) % 5)]
    square_counts.update(cycle_edges(cycle))
assert len(square_counts) == 50 and set(square_counts.values()) == {2}
assert 25 - 4 * 2 > 0

result = {
    "status": "PASS; independent example checks, not a target solution",
    "heisenberg": {"order": 125, "generator_orders": [5, 5], "ab_order": 5,
                    "edges": 250, "alternating_10_cycles": 25,
                    "edge_partition": True, "generator_5_cycles": 25,
                    "a_edge_partition": True,
                    "after_four_insertions": {"vertices": 129, "edges": 254},
                    "guaranteed_unchanged_per_collection": 21,
                    "distinct_length_mass_lower_bound": "3/10"},
    "abelian_Z5_squared": {"vertices": 25, "edges": 50,
                           "square_representations": 25,
                           "representations_per_edge": 2,
                           "unchanged_representations_lower_bound": 17},
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))

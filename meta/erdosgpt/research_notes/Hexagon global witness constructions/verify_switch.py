"""Independent exact checks of the switch identity and the hand obstruction; no search."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")
data = json.loads(Path(__file__).with_name("subset_switch.json").read_text())
points = {tuple(p) for p in data["source_points"]}


def q(p):
    a, b = p
    return a*a + a*b + b*b


def distance(p, r):
    return q((p[0]-r[0], p[1]-r[1]))


def area(p, r, s):
    return (r[0]-p[0])*(s[1]-p[1])-(r[1]-p[1])*(s[0]-p[0])


origin = (0, 0)
outer = {(-2, 0), (0, 2), (2, -2)}
inner = points-outer-{origin}
central_lines = [sorted(p for p in points if area(origin, d, p) == 0)
                 for d in [(1, 0), (0, 1), (1, -1), (-2, 1), (-1, -1), (-1, 2)]]
assert sorted(len(line)-1 for line in central_lines) == [2, 2, 2, 3, 3, 3]
assert Counter(p for line in central_lines for p in line if p != origin) == Counter(points-{origin})
four_lines = [[p for p in points if p[j] == t] for j in [0, 1] for t in [-1, 1]]
four_lines += [[p for p in points if sum(p) == t] for t in [-1, 1]]
assert all(len(line) == 4 and all(area(*triple) == 0 for triple in combinations(line, 3))
           for line in four_lines)
assert Counter(p for line in four_lines for p in line) == Counter({p: 2 for p in inner})
red_units = {(-1, 1), (0, -1), (1, 0)}
blue_units = {(-1, 0), (0, 1), (1, -1)}
assert red_units == {tuple(F(a[j]+b[j], 2) for j in range(2)) for a, b in combinations(outer, 2)}
assert red_units | blue_units == {p for p in points if q(p) == 1}
hexagon_triangle = {(-2, 1), (1, -2), (1, 1)}
pair_constraints = []
for line in four_lines:
    if len(set(line) & hexagon_triangle) == 2:
        assert len(set(line) & red_units) == len(set(line) & blue_units) == 1
        pair_constraints.append(frozenset(set(line) & hexagon_triangle))
assert set(pair_constraints) == {frozenset(pair) for pair in combinations(hexagon_triangle, 2)}

for chosen in [{(-2, 0), (-1, 0), (1, 1)}, {(1, 0), (0, -1), (-1, 1)}]:
    centre = tuple(sum(F(p[j]) for p in chosen)/len(chosen) for j in range(2))
    moved = {p: tuple(2*centre[j]-p[j] for j in range(2)) if p in chosen else p for p in points}
    radii = {p: distance(p, centre) for p in chosen}
    mean_radius = sum(radii.values())/len(chosen)
    for p, r in combinations(chosen, 2):
        assert distance(moved[p], moved[r]) == distance(p, r)
    assert all(tuple(2*centre[j]-moved[p][j] for j in range(2)) == p for p in chosen)
    for outside in points-chosen:
        values = {p: distance(p, outside) for p in chosen}
        mean_distance = sum(map(F, values.values()))/len(chosen)
        for p in chosen:
            assert distance(moved[p], outside) == 2*mean_distance-values[p]+2*(radii[p]-mean_radius)
    assert sum(moved[p][0] for p in chosen) == sum(p[0] for p in chosen)
    assert sum(moved[p][1] for p in chosen) == sum(p[1] for p in chosen)
    assert sum(q(moved[p]) for p in chosen) == sum(q(p) for p in chosen)
print("PASS: exact switch identity, reflection isometry/involution, and six-line odd-cycle obstruction; no search")

"""Replay every saved changed-palette case, without generating a subset menu."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

root = Path(__file__).parent
raw = root.joinpath("changed_palette.json").read_bytes()
data = json.loads(raw)
source = [tuple(p) for p in data["source_points"]]
assert len(source) == len(set(source)) == 16
assert data["complete"] and data["visited"] == data["menu_size"] == 1024
records = data["records"]
assert len(records) == len({r["mask"] for r in records}) == 1024
D = {1, 3, 4, 7, 9, 12, 13}
C = D-{13}


def distance(p, q):
    a, b = p[0]-q[0], p[1]-q[1]
    return a*a+a*b+b*b


pairs = list(combinations(range(16), 2))
triples = list(combinations(range(16), 3))
assert {distance(source[i], source[j]) for i, j in pairs} == D
assert set(map(int, data["equilateral_triangles"])) == C
for value, triangle in data["equilateral_triangles"].items():
    assert {tuple(p) for p in triangle} <= set(source)
    assert {distance(p, q) for p, q in combinations(triangle, 2)} == {int(value)}
stars = [(tuple(centre), [tuple(p) for p in leaves]) for centre, leaves in data["thirteen_stars"]]
star_edges = {frozenset((centre, leaf)) for centre, leaves in stars for leaf in leaves}
assert star_edges == {frozenset((source[i], source[j])) for i, j in pairs if distance(source[i], source[j]) == 13}
star_points = {p for centre, leaves in stars for p in [centre]+leaves}
assert len(stars) == 3 and all(len(leaves) == 2 for _, leaves in stars) and len(star_points) == 9
assert set(map(tuple, data["free_vertices"])) == set(source)-star_points

distinct_hist = Counter()
palette_hist = Counter()
classes = Counter()
survivor_masks = []
for rec in records:
    mask, k = rec["mask"], rec["denominator"]
    assert 0 < mask < 65535 and k == mask.bit_count()
    chosen = [i for i in range(16) if (mask >> i) & 1]
    chosen_points = {source[i] for i in chosen}
    assert all(all((centre in chosen_points) != (leaf in chosen_points) for leaf in leaves)
               for centre, leaves in stars)
    centroid = [sum(Fraction(source[i][d], k) for i in chosen) for d in (0, 1)]
    points = [tuple(2*centroid[d]-p[d] for d in (0, 1)) if i in chosen else p
              for i, p in enumerate(source)]
    assert points == [tuple(Fraction(c, k) for c in p) for p in rec["coordinate_numerators"]]
    values = {distance(points[i], points[j]) for i, j in pairs}-{0}
    assert values == {Fraction(v, k*k) for v in rec["squared_distance_numerators"]}
    assert C <= values
    distinct = len(set(points))
    assert distinct == rec["distinct_points"] and len(values) == rec["palette_count"]
    distinct_hist[distinct] += 1
    palette_hist[len(values)] += 1
    if distinct == 16 and len(values) <= 7:
        assert values == D
        label = "X" if set(points) == set(source) else "-X"
        assert label == "X" or set(points) == {(-a, -b) for a, b in source}
        assert label == rec["class"]
        bad = [t for t in triples if
            (points[t[1]][0]-points[t[0]][0])*(points[t[2]][1]-points[t[0]][1]) ==
            (points[t[1]][1]-points[t[0]][1])*(points[t[2]][0]-points[t[0]][0])]
        assert bad == [tuple(t) for t in rec["collinear_triples"]] and len(bad) == 42
        classes[label] += 1
        survivor_masks.append(mask)

assert distinct_hist == {int(k): v for k, v in data["distinctness_histogram"].items()}
assert palette_hist == {int(k): v for k, v in data["palette_size_histogram"].items()}
assert distinct_hist[16] == 974 and classes == {"X": 22, "-X": 16}
assert len(survivor_masks) == 38
assert survivor_masks == [r["mask"] for r in data["survivors"]]
assert data["survivor_classes"] == classes and data["new_isometry_classes"] == 0
old = root.parent / "Hexagon global witness constructions" / "palette_component.json"
assert sha256(old.read_bytes()).hexdigest() == data["prior_fixed_palette_sha256"]
print("PASS: all 1024 saved reflections and full palettes; 38 complete triple lists; no subset menu generated")
print("Distinctness", dict(sorted(distinct_hist.items())))
print("Survivors", dict(classes))
print("SHA256", sha256(raw).hexdigest())

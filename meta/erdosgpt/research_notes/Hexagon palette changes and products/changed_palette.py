"""Exact 1,024-case changed-palette reduction; one 120-second-capped menu."""
from collections import Counter
from fractions import Fraction as F
import hashlib
from itertools import combinations
import json
from pathlib import Path
from time import monotonic

if not __debug__:
    raise RuntimeError("Run without -O")
started = monotonic()


def q(p):
    a, b = p
    return a*a+a*b+b*b


def distance(p, r):
    return q((p[0]-r[0], p[1]-r[1]))


def cross(p, r, s):
    return (r[0]-p[0])*(s[1]-p[1])-(r[1]-p[1])*(s[0]-p[0])


def canonical(points, k):
    forms = []
    for base in points:
        for other in points:
            a, b = other[0]-base[0], other[1]-base[1]
            if q((a, b)) != k*k:
                continue
            normal = []
            for p in points:
                x, y = p[0]-base[0], p[1]-base[1]
                normal.append((F((a+b)*x+b*y, k*k), F(-b*x+a*y, k*k)))
            forms += [tuple(sorted(normal)), tuple(sorted((x+y, -y) for x, y in normal))]
    assert forms
    return min(forms)


outer = {(-2, 0), (0, 2), (2, -2)}
source = sorted({(a, b) for a in range(-2, 3) for b in range(-2, 3)
                 if q((a, b)) in {0, 1, 3}} | outer)
index = {p: i for i, p in enumerate(source)}
pairs = list(combinations(range(16), 2))
triples = list(combinations(range(16), 3))
palette = {1, 3, 4, 7, 9, 12, 13}
forced = palette-{13}
triangles = {1: [(0, 0), (1, 0), (0, 1)],
             3: [(1, 0), (0, -1), (-1, 1)],
             4: [(-1, -1), (1, -1), (-1, 1)],
             7: [(-2, 0), (1, -2), (0, 1)],
             9: [(-2, 1), (1, -2), (1, 1)],
             12: [(-2, 0), (0, 2), (2, -2)]}
assert len(source) == 16 and set(triangles) == forced
assert all(set(t) <= set(source) and {distance(p, r) for p, r in combinations(t, 2)} == {d}
           for d, t in triangles.items())
stars = [((-2, 0), [(1, 1), (2, -1)]),
         ((0, 2), [(-1, -1), (1, -2)]),
         ((2, -2), [(-2, 1), (-1, 2)])]
assert {frozenset((p, r)) for p, r in combinations(source, 2) if distance(p, r) == 13} == {
    frozenset((centre, leaf)) for centre, leaves in stars for leaf in leaves}
star_vertices = {p for centre, leaves in stars for p in [centre]+leaves}
free = sorted(set(source)-star_vertices)
assert len(star_vertices) == 9 and len(free) == 7
masks = []
for centre_bits in range(8):
    selected = {p for j, (centre, leaves) in enumerate(stars)
                for p in ([centre] if centre_bits >> j & 1 else leaves)}
    for free_bits in range(128):
        chosen = selected | {p for j, p in enumerate(free) if free_bits >> j & 1}
        masks.append(sum(1 << index[p] for p in chosen))
assert len(set(masks)) == len(masks) == 1024

old_path = Path(__file__).parents[1]/"Hexagon global witness constructions"/"palette_component.json"
old_bytes = old_path.read_bytes()
old = json.loads(old_bytes)
assert old["complete"] and old["visited"] == 65534 and len(old["survivors"]) == 779
old_records = {r["mask"]: r for r in old["survivors"]}
assert len(old_records) == 779
records = []
new_classes = {}
complete = False
try:
    for mask in masks:
        if monotonic()-started > 120:
            raise TimeoutError("120-second menu cap")
        chosen = [i for i in range(16) if mask >> i & 1]
        k = len(chosen)
        total = tuple(sum(source[i][j] for i in chosen) for j in range(2))
        points = [tuple(2*total[j]-k*p[j] if mask >> i & 1 else k*p[j] for j in range(2))
                  for i, p in enumerate(source)]
        values = {distance(points[i], points[j]) for i, j in pairs}-{0}
        assert {k*k*d for d in forced} <= values
        assert all(distance(points[i], points[j]) == k*k*distance(source[i], source[j])
                   for i, j in combinations(chosen, 2))
        distinct = len(set(points))
        record = dict(mask=mask, denominator=k, coordinate_numerators=points,
                      distinct_points=distinct, squared_distance_numerators=sorted(values),
                      squared_distance_denominator=k*k, palette_count=len(values))
        if distinct == 16 and len(values) <= 7:
            bad = [t for t in triples if cross(*(points[i] for i in t)) == 0]
            record["collinear_triples"] = bad
            if values <= {k*k*d for d in palette}:
                assert mask in old_records
                assert old_records[mask]["coordinate_numerators"] == [list(p) for p in points]
                record["class"] = "X" if set(points) == {(k*a, k*b) for a, b in source} else "-X"
                assert record["class"] == "X" or set(points) == {(-k*a, -k*b) for a, b in source}
            else:
                key = canonical(points, k)
                if key not in new_classes:
                    new_classes[key] = len(new_classes)
                record["class"] = "changed_"+str(new_classes[key])
        records.append(record)
    complete = True
except TimeoutError:
    pass

survivors = [r for r in records if "class" in r]
result = dict(complete=complete, menu_size=1024, visited=len(records), source_points=source,
              old_palette=sorted(palette), forced_colours=sorted(forced), equilateral_triangles=triangles,
              thirteen_stars=stars, free_vertices=free,
              prior_fixed_palette_sha256=hashlib.sha256(old_bytes).hexdigest(),
              records=records, survivors=survivors, new_isometry_classes=len(new_classes),
              palette_size_histogram=dict(sorted(Counter(r["palette_count"] for r in records).items())),
              distinctness_histogram=dict(sorted(Counter(r["distinct_points"] for r in records).items())),
              survivor_classes=dict(Counter(r["class"] for r in survivors)),
              elapsed_seconds=monotonic()-started)
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({key: value for key, value in result.items() if key not in {
    "source_points", "equilateral_triangles", "thirteen_stars", "free_vertices", "records", "survivors"}}, indent=2))
raise SystemExit(0 if complete else 2)

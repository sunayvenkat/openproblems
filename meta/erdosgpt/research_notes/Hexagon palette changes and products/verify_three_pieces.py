"""Replay saved positive certificates; do not enumerate source partitions."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

root = Path(__file__).parent
raw = root.joinpath("three_pieces.json").read_bytes()
data = json.loads(raw)
old = root.parent / "Hexagon global witness constructions" / "subset_switch.json"
source_data = json.loads(old.read_text())
source = [tuple(p) for p in source_data["source_points"]]
source_triples = [tuple(t) for t in source_data["source_collinear_triples"]]
pairs = list(combinations(range(16), 2))
triples = list(combinations(range(16), 3))
assert data["complete"] and data["timeout_cursor"] is None
assert data["unpruned_partitions"] == 7_141_686
assert data["collinearity_pruned_full_partitions"] + data["proper_three_partitions"] == 7_141_686
assert data["proper_three_partitions"] == (data["collision_failures"] +
    data["over_seven_distance_failures"] + data["palette_survivors"])
assert data["fixed_palette_required"] is False
assert len(data["survivors"]) == data["palette_survivors"] == 162
assert len({tuple(rec["labels"]) for rec in data["survivors"]}) == 162
output_classes = Counter()

for rec in data["survivors"]:
    labels, blocks, den = rec["labels"], rec["blocks"], rec["denominator"]
    assert len(labels) == 16 and labels[0] == 0 and set(labels) == {0, 1, 2}
    assert all(labels[i] <= 1+max(labels[:i], default=-1) for i in range(16))
    assert blocks == [[i for i in range(16) if labels[i] == g] for g in range(3)]
    assert all(blocks)
    assert all(len({labels[i] for i in t}) > 1 for t in source_triples)
    points = []
    for i, p in enumerate(source):
        block = blocks[labels[i]]
        centroid = [sum(Fraction(source[j][d], len(block)) for j in block) for d in (0, 1)]
        points.append(tuple(2*centroid[d]-p[d] for d in (0, 1)))
    saved = [tuple(Fraction(c, den) for c in p) for p in rec["coordinate_numerators"]]
    assert saved == points and len(set(points)) == 16
    distances = Counter()
    for i, j in pairs:
        a, b = points[i][0]-points[j][0], points[i][1]-points[j][1]
        distances[a*a+a*b+b*b] += 1
    assert 0 not in distances and len(distances) <= 7
    assert distances == Counter({Fraction(int(d), den*den): m
                                  for d, m in rec["distance_multiplicities"].items()})
    assert set(distances) == {1, 3, 4, 7, 9, 12, 13}
    bad = [(i, j, k) for i, j, k in triples
           if (points[j][0]-points[i][0])*(points[k][1]-points[i][1]) ==
              (points[j][1]-points[i][1])*(points[k][0]-points[i][0])]
    assert bad == [tuple(t) for t in rec["collinear_triples"]]
    assert len(bad) == 42 and not rec["is_counterexample"]
    if set(points) == set(source):
        output_classes["X"] += 1
    elif set(points) == {(-a, -b) for a, b in source}:
        output_classes["-X"] += 1
    else:
        raise AssertionError("A new output set was omitted from the classification")

assert output_classes == {"X": 42, "-X": 120}
assert data["counterexamples"] == 0
print("PASS: all 162 saved reflections, 120 distances and 560 triples per reflection; outputs X:42, -X:120")
print("SHA256", sha256(raw).hexdigest())

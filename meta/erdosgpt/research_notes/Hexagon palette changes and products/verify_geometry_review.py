"""Independent replay of saved three-piece positives; no partition enumeration."""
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
root = Path(__file__).parent
raw = root.joinpath("three_pieces.json").read_bytes()
data = json.loads(raw)


def metric(p, r=(0, 0)):
    a, b = p[0]-r[0], p[1]-r[1]
    return F((2*a+b)**2+3*b*b, 4)


def area(p, r, s):
    return (r[0]-p[0])*(s[1]-p[1])-(r[1]-p[1])*(s[0]-p[0])


source = sorted({(a, b) for a in range(-2, 3) for b in range(-2, 3)
                 if metric((a, b)) in {0, 1, 3}} | {(-2, 0), (0, 2), (2, -2)})
assert [list(p) for p in source] == data["source_points"]
pairs = list(combinations(range(16), 2))
triples = list(combinations(range(16), 3))
source_bad = [t for t in triples if area(*(source[i] for i in t)) == 0]
assert len(source_bad) == 42 and sum(metric(p) for p in source) == 36
assert data["complete"] and data["timeout_cursor"] is None
assert data["unpruned_partitions"] == (3**16-3*2**16+3)//6 == 7_141_686
assert data["collinearity_pruned_full_partitions"] == 7_079_928
assert data["proper_three_partitions"] == 61_758
assert data["collision_failures"] == 3_918
assert data["over_seven_distance_failures"] == 57_678
assert data["palette_survivors"] == len(data["survivors"]) == 162
assert data["collision_failures"]+data["over_seven_distance_failures"]+162 == 61_758
assert 61_758+data["collinearity_pruned_full_partitions"] == data["unpruned_partitions"]
assert data["counterexamples"] == 0
classes = Counter()
seen = set()
for record in data["survivors"]:
    labels = record["labels"]
    assert len(labels) == 16 and tuple(labels) not in seen
    seen.add(tuple(labels))
    used = 0
    for label in labels:
        assert 0 <= label <= min(2, used)
        used = max(used, label+1)
    assert used == 3
    blocks = [[i for i in range(16) if labels[i] == g] for g in range(3)]
    assert blocks == record["blocks"] and all(blocks)
    assert all(len({labels[i] for i in t}) > 1 for t in source_bad)
    centres = [tuple(sum(F(source[i][j]) for i in block)/len(block) for j in range(2))
               for block in blocks]
    actual = [tuple(2*centres[labels[i]][j]-p[j] for j in range(2)) for i, p in enumerate(source)]
    scale = record["denominator"]
    assert [[F(c, scale) for c in p] for p in record["coordinate_numerators"]] == [list(p) for p in actual]
    assert len(set(actual)) == 16
    distances = Counter(metric(actual[i], actual[j]) for i, j in pairs)
    assert set(distances) == {1, 3, 4, 7, 9, 12, 13}
    assert distances == Counter({F(int(d), scale*scale): count
                                 for d, count in record["distance_multiplicities"].items()})
    assert set(distances) == {F(d, scale*scale) for d in record["squared_distance_numerators"]}
    bad = [list(t) for t in triples if area(*(actual[i] for i in t)) == 0]
    assert bad == record["collinear_triples"] and len(bad) == 42
    assert not record["is_counterexample"]
    assert all(metric(actual[i], actual[j]) == metric(source[i], source[j])
               for i, j in pairs if labels[i] == labels[j])
    assert all(tuple(2*centres[labels[i]][j]-actual[i][j] for j in range(2)) == p
               for i, p in enumerate(source))
    assert tuple(sum(p[j] for p in actual) for j in range(2)) == (0, 0)
    assert sum(metric(p) for p in actual) == 36 and sum(d*c for d, c in distances.items()) == 576
    if set(actual) == set(source):
        classes["X"] += 1
    else:
        assert set(actual) == {(-a, -b) for a, b in source}
        classes["-X"] += 1
assert classes == {"X": 42, "-X": 120}
result = dict(pass_replay=True, three_piece_sha256=hashlib.sha256(raw).hexdigest(),
              positives_replayed=162, pair_distances_checked=162*120,
              triple_determinants_checked=162*560, exact_output_classes=dict(classes),
              partition_menu_rerun=False,
              unclassified_monochromatic_partition_outputs=7_079_928,
              elapsed_seconds=monotonic()-started)
root.joinpath("geometry_review.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))

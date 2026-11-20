"""One complete, 75-second-capped centroid-reflection menu on the published seed."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from time import monotonic

if not __debug__:
    raise RuntimeError("Run without -O")
started = monotonic()


def q(p):
    a, b = p
    return a*a + a*b + b*b


def distance(p, r):
    return q((p[0]-r[0], p[1]-r[1]))


def area(p, r, s):
    return (r[0]-p[0])*(s[1]-p[1]) - (r[1]-p[1])*(s[0]-p[0])


points = sorted({(a, b) for a in range(-2, 3) for b in range(-2, 3)
                 if q((a, b)) in {0, 1, 3}} | {(-2, 0), (0, 2), (2, -2)})
pairs = list(combinations(range(16), 2))
triples = list(combinations(range(16), 3))
source_counts = Counter(distance(points[i], points[j]) for i, j in pairs)
collinear = [t for t in triples if area(*(points[i] for i in t)) == 0]
assert len(points) == 16 and len(pairs) == 120 and len(triples) == 560
assert source_counts == {1: 33, 3: 24, 4: 18, 7: 24, 9: 9, 12: 6, 13: 6}
assert len(collinear) == 42
edges = [sum(1 << i for i in t) for t in collinear]
survivors = []
pruned = 0
best = None
for mask in range(1, (1 << 16)-1):
    if monotonic()-started > 75:
        raise TimeoutError("75-second cap: menu incomplete")
    if any(mask & edge in (0, edge) for edge in edges):
        pruned += 1
        continue
    chosen = [i for i in range(16) if mask >> i & 1]
    k = len(chosen)
    total = tuple(sum(points[i][j] for i in chosen) for j in range(2))
    # All coordinates have common denominator k; retain integer numerators.
    moved = [tuple(2*total[j]-k*p[j] if mask >> i & 1 else k*p[j]
                   for j in range(2)) for i, p in enumerate(points)]
    assert all(distance(moved[i], moved[j]) == k*k*distance(points[i], points[j])
               for i, j in combinations(chosen, 2))
    assert all(2*total[j]-moved[i][j] == k*points[i][j]
               for i in chosen for j in range(2))
    distances = Counter(distance(moved[i], moved[j]) for i, j in pairs)
    bad_triples = [t for t in triples if area(*(moved[i] for i in t)) == 0]
    distinct = len(set(moved))
    item = dict(mask=mask, size=k, distinct=distinct, distance_count=len(distances)-int(0 in distances),
                collinear_triples=len(bad_triples))
    if distinct == 16 and len(distances) <= 7 and not bad_triples:
        item.update(coordinate_numerators=moved, denominator=k,
                    squared_distance_numerators=sorted(distances), squared_distance_denominator=k*k)
    survivors.append(item)
    score = (len(bad_triples) != 0, len(distances), len(bad_triples), mask)
    if best is None or score < best[0]:
        best = (score, item)

assert pruned + len(survivors) == 65534
result = dict(complete=True, menu_size=65534, complement_symmetry_used=False,
              source_points=points, source_distance_multiplicities=source_counts,
              source_collinear_triples=collinear, hypergraph_pruned=pruned,
              survivors=survivors, best=None if best is None else best[1],
              counterexamples=[x for x in survivors if x["distinct"] == 16
                               and x["distance_count"] <= 7 and not x["collinear_triples"]],
              elapsed_seconds=monotonic()-started)
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({key: value for key, value in result.items()
                  if key not in {"survivors", "source_points", "source_collinear_triples"}}, indent=2))
print("SURVIVORS", len(survivors), "COMPLETE")

"""One 75-second exact menu of source-palette-preserving centroid switches."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
from time import monotonic

if not __debug__:
    raise RuntimeError("Run without -O")
started = monotonic()
source = [tuple(p) for p in json.loads(Path(__file__).with_name("subset_switch.json").read_text())["source_points"]]
palette = {1, 3, 4, 7, 9, 12, 13}
pairs = list(combinations(range(16), 2))
triples = list(combinations(range(16), 3))


def q(p):
    a, b = p
    return a*a+a*b+b*b


def distance(p, r):
    return q((p[0]-r[0], p[1]-r[1]))


def cross(p, r, s):
    return (r[0]-p[0])*(s[1]-p[1])-(r[1]-p[1])*(s[0]-p[0])


def rotate(v, p):
    a, b = v
    x, y = p
    return a*x-b*y, b*x+(a+b)*y


def reflect(p):
    return p[0]+p[1], -p[1]


def check_time():
    if monotonic()-started > 75:
        raise TimeoutError("75-second cap")


origin_profile = Counter(q(p) for p in source)


def isometry(points, k):
    target = set(points)
    for i, base in enumerate(points):
        if Counter(distance(base, p) for p in points) != Counter({k*k*d: n for d, n in origin_profile.items()}):
            continue
        for j, other in enumerate(points):
            v = other[0]-base[0], other[1]-base[1]
            if q(v) != k*k:
                continue
            for reverse in [False, True]:
                check_time()
                mapped = []
                for p in source:
                    a, b = rotate(v, reflect(p) if reverse else p)
                    mapped.append((base[0]+a, base[1]+b))
                if set(mapped) == target:
                    return dict(origin_image=i, unit_image=j, reflected=reverse)
    return None


def canonical(points, k):
    forms = []
    for base in points:
        for other in points:
            v = other[0]-base[0], other[1]-base[1]
            if q(v) != k*k:
                continue
            inverse = reflect(v)
            normal = [tuple(F(c, k*k) for c in rotate(inverse, (p[0]-base[0], p[1]-base[1]))) for p in points]
            forms.extend([tuple(sorted(normal)), tuple(sorted(reflect(p) for p in normal))])
    assert forms
    return min(forms)


records = []
new_classes = {}
visited = 0
palette_failures = 0
complete = False
try:
    for mask in range(1, (1 << 16)-1):
        check_time()
        chosen = [i for i in range(16) if mask >> i & 1]
        outside = [i for i in range(16) if not mask >> i & 1]
        k = len(chosen)
        total = tuple(sum(source[i][j] for i in chosen) for j in range(2))
        scaled_palette = {k*k*d for d in palette}
        compatible = True
        for i in chosen:
            for j in outside:
                delta = tuple(2*total[t]-k*(source[i][t]+source[j][t]) for t in range(2))
                if q(delta) not in scaled_palette:
                    compatible = False
                    break
            if not compatible:
                break
        visited += 1
        if not compatible:
            palette_failures += 1
            continue
        points = [tuple(2*total[t]-k*p[t] if mask >> i & 1 else k*p[t] for t in range(2))
                  for i, p in enumerate(source)]
        assert len(set(points)) == 16
        assert {distance(points[i], points[j]) for i, j in pairs} <= scaled_palette
        assert all(distance(points[i], points[j]) == k*k*distance(source[i], source[j])
                   for i, j in combinations(chosen, 2))
        bad = [t for t in triples if cross(*(points[i] for i in t)) == 0]
        witness = isometry(points, k)
        record = dict(mask=mask, denominator=k, coordinate_numerators=points,
                      collinear_triples=len(bad), isometry=witness)
        if witness is None:
            key = canonical(points, k)
            if key not in new_classes:
                edges = [sum(1 << i for i in t) for t in bad]
                proper = None
                for colouring in range(1, 1 << 15):
                    check_time()
                    if all(colouring & edge not in (0, edge) for edge in edges):
                        proper = colouring
                        break
                new_classes[key] = dict(representative=record, proper_two_colouring=proper)
            record["new_class"] = list(new_classes).index(key)
        records.append(record)
    complete = True
except TimeoutError:
    pass

result = dict(complete=complete, menu_size=65534, visited=visited,
              criterion="sixteen distinct points and all cross squared distances in the fixed source palette",
              palette_failures=palette_failures, survivors=records,
              congruent_survivors=sum(r["isometry"] is not None for r in records),
              new_classes=list(new_classes.values()), elapsed_seconds=monotonic()-started)
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({key: value for key, value in result.items() if key not in {"survivors", "new_classes"}}, indent=2))
print("NONCONGRUENT CLASSES", len(new_classes))
raise SystemExit(0 if complete else 2)

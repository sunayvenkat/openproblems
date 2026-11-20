"""One exact finite inversion-orbit test for Hexagon2610.00534's 16 points."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import time

START = time.monotonic()
LIMIT = 75.0
OUT = Path(__file__).with_suffix(".json")


def q(p):
    a, b = p
    return a * a + a * b + b * b


def sub(p, r):
    return p[0] - r[0], p[1] - r[1]


def cross(p, r):
    return p[0] * r[1] - p[1] * r[0]


def inv(p):
    norm = q(p)
    assert norm != 0
    return p[0] / norm, p[1] / norm


def circumcentre(p, r, s):
    a, b = sub(r, p), sub(s, p)
    if cross(a, b) == 0:
        return None
    a0, a1 = 2 * a[0] + a[1], a[0] + 2 * a[1]
    b0, b1 = 2 * b[0] + b[1], b[0] + 2 * b[1]
    rhs0, rhs1 = q(r) - q(p), q(s) - q(p)
    determinant = a0 * b1 - a1 * b0
    return ((rhs0 * b1 - a1 * rhs1) / determinant,
            (a0 * rhs1 - rhs0 * b0) / determinant)


def serial(p):
    return [str(p[0]), str(p[1])]


def budget():
    if time.monotonic() - START > LIMIT:
        raise TimeoutError("75-second approved menu cap")


zero = (F(0), F(0))
e1, e2 = (F(1), F(0)), (F(0), F(1))
known = circumcentre(zero, e1, e2)
assert known == (F(1, 3), F(1, 3))
assert q(sub(known, zero)) == q(sub(known, e1)) == q(sub(known, e2))
assert circumcentre(zero, e1, (F(2), F(0))) is None
centre = (F(3, 2), F(1, 3))
ip, ir = inv(sub(zero, centre)), inv(sub(e1, centre))
assert q(sub(ip, ir)) == q(sub(zero, e1)) / (q(sub(zero, centre)) * q(sub(e1, centre)))

x = sorted({(F(a), F(b)) for a in range(-2, 3) for b in range(-2, 3)
            if q((a, b)) in (0, 1, 3)} | {(F(-2), F(0)), (F(0), F(2)), (F(2), F(-2))})
assert len(x) == len(set(x)) == 16 and zero in x
source_palette = Counter(q(sub(p, r)) for p, r in combinations(x, 2))
assert source_palette == {1: 33, 3: 24, 4: 18, 7: 24, 9: 9, 12: 6, 13: 6}
source_lines = [tuple(x.index(p) for p in triple) for triple in combinations(x, 3)
                if cross(sub(triple[1], triple[0]), sub(triple[2], triple[0])) == 0]
assert source_lines
v = [inv(p) for p in x if p != zero]
assert len(v) == len(set(v)) == 15

result = {
    "scope": "All finite non-pole Euclidean inversions of the one published 16-point set, up to post-similarity; no other configuration",
    "status": "running", "time_limit_seconds": LIMIT,
    "source_points_triangular": [serial(p) for p in x],
    "source_squared_palette_multiplicities": {str(k): count for k, count in sorted(source_palette.items())},
    "source_collinear_triple_count": len(source_lines),
    "inverse_nonzero_points": [serial(p) for p in v],
    "triples_considered": 0, "collinear_input_triples": 0,
    "circumcentres": [], "surviving_pinned_candidates": [], "witnesses": [],
}
try:
    centres = {}
    for ids in combinations(range(15), 3):
        budget()
        result["triples_considered"] += 1
        w = circumcentre(*(v[i] for i in ids))
        if w is None:
            result["collinear_input_triples"] += 1
            continue
        assert len({q(sub(w, v[i])) for i in ids}) == 1
        centres.setdefault(w, []).append(ids)
    result["unique_circumcentres"] = len(centres)
    for w, triples in sorted(centres.items()):
        budget()
        record = {"w": serial(w), "generating_triples": [list(ids) for ids in triples]}
        result["circumcentres"].append(record)
        if w == zero:
            record["status"] = "w_zero_similarity_limit"
            continue
        c = inv(w)
        record["inversion_centre"] = serial(c)
        if c in x:
            record["status"] = "pole_at_source_point"
            continue
        pinned = {q(sub(w, p)) for p in v}
        record["pinned_distance_count"] = len(pinned)
        if len(pinned) > 7:
            record["status"] = "pinned_palette_exceeds_seven"
            continue
        image = [inv(sub(p, c)) for p in x]
        assert len(set(image)) == 16
        distances = Counter(q(sub(p, r)) for p, r in combinations(image, 2))
        assert sum(distances.values()) == 120
        for i, j in combinations(range(16), 2):
            assert q(sub(image[i], image[j])) == q(sub(x[i], x[j])) / (q(sub(x[i], c)) * q(sub(x[j], c)))
        lines = [list(ids) for ids in combinations(range(16), 3)
                 if cross(sub(image[ids[1]], image[ids[0]]), sub(image[ids[2]], image[ids[0]])) == 0]
        assert len(list(combinations(range(16), 3))) == 560
        record.update({"status": "fully_checked", "global_squared_distance_count": len(distances),
                       "global_squared_palette_multiplicities": {str(k): count for k, count in sorted(distances.items())},
                       "collinear_triples": lines, "image_points": [serial(p) for p in image],
                       "distinctness_checked": 16, "pair_distances_checked": 120, "triples_checked": 560})
        result["surviving_pinned_candidates"].append(record)
        if len(distances) <= 7 and not lines:
            result["witnesses"].append(record)
    assert result["triples_considered"] == 455
    result["status"] = "complete_witness_found" if result["witnesses"] else "complete_no_witness_in_this_orbit"
except TimeoutError as error:
    result["status"] = "timeout_unknown_unfinished_orbit"
    result["error"] = str(error)
finally:
    result["elapsed_seconds"] = time.monotonic() - START
    result["centre_status_counts"] = dict(Counter(record["status"] for record in result["circumcentres"]))
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("status", "triples_considered", "collinear_input_triples", "unique_circumcentres", "centre_status_counts", "elapsed_seconds")}, indent=2))
    print(json.dumps({"surviving_pinned_candidates": len(result["surviving_pinned_candidates"]), "full_witnesses": len(result["witnesses"])}, indent=2))

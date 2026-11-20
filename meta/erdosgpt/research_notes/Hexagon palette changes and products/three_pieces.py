"""One exact, capped menu of simultaneous three-block centroid half-turns."""
from collections import Counter
from functools import cache
from itertools import combinations
import json
from math import lcm
from pathlib import Path
from time import monotonic

if not __debug__:
    raise RuntimeError("Run without -O")

started = monotonic()
limit_seconds = 120
root = Path(__file__).parent
source_path = root.parent / "Hexagon global witness constructions" / "subset_switch.json"
source_data = json.loads(source_path.read_text())
source = [tuple(p) for p in source_data["source_points"]]
n = len(source)
pairs = list(combinations(range(n), 2))
triples = list(combinations(range(n), 3))


def q(p):
    a, b = p
    return a*a + a*b + b*b


def distance(p, r):
    return q((p[0]-r[0], p[1]-r[1]))


def collinear(p, r, s):
    return (r[0]-p[0])*(s[1]-p[1]) == (r[1]-p[1])*(s[0]-p[0])


@cache
def completions(remaining, used):
    if not remaining:
        return int(used == 3)
    return used*completions(remaining-1, used) + (
        completions(remaining-1, used+1) if used < 3 else 0)


def empty_partition_count(size):
    def count(i, used):
        if i == size:
            return int(used == 3)
        return sum(count(i+1, max(used, colour+1))
                   for colour in range(min(3, used+1)))
    return count(0, 0)


def reflect_blocks(points, labels):
    counts = [labels.count(g) for g in range(3)]
    denominator = lcm(*counts)
    sums = [tuple(sum(points[i][j] for i in range(len(points)) if labels[i] == g)
                  for j in range(2)) for g in range(3)]
    result = [tuple(2*sums[g][j]*(denominator//counts[g])-denominator*p[j]
                    for j in range(2)) for p, g in zip(points, labels)]
    return denominator, result


assert n == 16 and len(set(source)) == 16
assert set(source) == {(a, b) for a in range(-3, 4) for b in range(-3, 4)
                       if q((a, b)) in {0, 1, 3}} | {(-2, 0), (0, 2), (2, -2)}
source_triples = [t for t in triples if collinear(*(source[i] for i in t))]
assert set(source_triples) == {tuple(t) for t in source_data["source_collinear_triples"]}
assert len(source_triples) == 42
assert {distance(source[i], source[j]) for i, j in pairs} == {1, 3, 4, 7, 9, 12, 13}
assert sum(q(p) for p in source) == 36
assert tuple(map(sum, zip(*source))) == (0, 0)
assert empty_partition_count(6) == completions(6, 0) == 90
assert completions(16, 0) == 7_141_686

control_labels = [i % 3 for i in range(n)]
control_denominator, control_points = reflect_blocks(source, control_labels)
assert all(distance(control_points[i], control_points[j]) == control_denominator**2*distance(source[i], source[j])
           for i, j in pairs if control_labels[i] == control_labels[j])
back_denominator, back_points = reflect_blocks(control_points, control_labels)
assert back_points == [tuple(control_denominator*back_denominator*c for c in p) for p in source]
assert tuple(map(sum, zip(*control_points))) == (0, 0)
assert sum(q(p) for p in control_points) == 36*control_denominator**2

# Pair masks update the forbidden-point mask of each partial colour block.
pair_forbidden = [[0]*n for _ in range(n)]
for a, b, c in source_triples:
    for i, j, k in ((a, b, c), (a, c, b), (b, c, a)):
        pair_forbidden[i][j] |= 1 << k
        pair_forbidden[j][i] |= 1 << k
addition = []
for i in range(n):
    table = [0]*(1 << i)
    for mask in range(1, 1 << i):
        bit = mask & -mask
        table[mask] = table[mask ^ bit] | pair_forbidden[i][bit.bit_length()-1]
    addition.append(table)

labels = [-1]*n
masks = [0, 0, 0]
banned = [0, 0, 0]
counts = [0, 0, 0]
sums = [[0, 0] for _ in range(3)]
stack = []
stats = dict(visited_prefixes=0, forbidden_prefix_prunes=0,
             collinearity_pruned_full_partitions=0, proper_three_partitions=0,
             collision_failures=0, over_seven_distance_failures=0,
             palette_survivors=0, counterexamples=0)
survivors = []
last_completed = None
timeout_cursor = None
complete = False


def check_time(i):
    global timeout_cursor
    if monotonic()-started >= limit_seconds:
        timeout_cursor = dict(next_index=i, active_prefix=labels[:i],
                              frontier=[dict(frame) for frame in stack],
                              block_masks=list(masks), block_sizes=list(counts),
                              block_sums=[list(s) for s in sums],
                              last_completed_labels=last_completed)
        raise TimeoutError("120-second internal cap")


def examine_leaf():
    global last_completed
    stats["proper_three_partitions"] += 1
    denominator = lcm(*counts)
    factors = [denominator//count for count in counts]
    points = [(2*sums[g][0]*factors[g]-denominator*p[0],
               2*sums[g][1]*factors[g]-denominator*p[1])
              for p, g in zip(source, labels)]
    if len(set(points)) != n:
        stats["collision_failures"] += 1
        last_completed = list(labels)
        return
    distances = set()
    for i, j in pairs:
        distances.add(distance(points[i], points[j]))
        if len(distances) > 7:
            stats["over_seven_distance_failures"] += 1
            last_completed = list(labels)
            return
    assert 0 not in distances
    assert tuple(map(sum, zip(*points))) == (0, 0)
    assert sum(distance(points[i], points[j]) for i, j in pairs) == 576*denominator**2
    assert all(len({labels[i] for i in t}) > 1 for t in source_triples)
    bad_triples = [t for t in triples if collinear(*(points[i] for i in t))]
    witness = dict(labels=list(labels), blocks=[[i for i in range(n) if labels[i] == g] for g in range(3)],
                   denominator=denominator, coordinate_numerators=points,
                   distance_multiplicities=dict(sorted(Counter(distance(points[i], points[j]) for i, j in pairs).items())),
                   squared_distance_numerators=sorted(distances),
                   collinear_triples=bad_triples, is_counterexample=not bad_triples)
    survivors.append(witness)
    stats["palette_survivors"] += 1
    stats["counterexamples"] += int(not bad_triples)
    last_completed = list(labels)


def visit(i, used):
    stats["visited_prefixes"] += 1
    if stats["visited_prefixes"] % 1024 == 0:
        check_time(i)
    if i == n:
        if used == 3:
            examine_leaf()
        return
    if used+n-i < 3:
        return
    stack.append(dict(index=i, used=used, next_colour=0))
    for colour in range(min(3, used+1)):
        stack[-1]["next_colour"] = colour
        new_used = max(used, colour+1)
        if banned[colour] & (1 << i):
            stats["forbidden_prefix_prunes"] += 1
            stats["collinearity_pruned_full_partitions"] += completions(n-i-1, new_used)
            continue
        old_mask, old_ban = masks[colour], banned[colour]
        masks[colour] = old_mask | (1 << i)
        banned[colour] = old_ban | addition[i][old_mask]
        counts[colour] += 1
        sums[colour][0] += source[i][0]
        sums[colour][1] += source[i][1]
        labels[i] = colour
        visit(i+1, new_used)
        masks[colour], banned[colour] = old_mask, old_ban
        counts[colour] -= 1
        sums[colour][0] -= source[i][0]
        sums[colour][1] -= source[i][1]
        stack[-1]["next_colour"] = colour+1
    stack.pop()


print("SELF-CHECKS PASS; starting one canonical three-partition menu", flush=True)
try:
    visit(0, 0)
    complete = True
except TimeoutError:
    pass
if complete:
    assert stats["proper_three_partitions"] + stats["collinearity_pruned_full_partitions"] == completions(n, 0)
assert stats["proper_three_partitions"] == (stats["collision_failures"] +
    stats["over_seven_distance_failures"] + stats["palette_survivors"])
result = dict(complete=complete, limit_seconds=limit_seconds,
              family="three nonempty unlabelled blocks, each reflected simultaneously through its own centroid",
              source_points=source, source_palette=[1, 3, 4, 7, 9, 12, 13],
              fixed_palette_required=False, unpruned_partitions=completions(n, 0),
              self_checks=dict(empty_six_point_partitions=90, source_triples=42,
                               reflection_isometry=True, reflection_involution=True,
                               centroid_and_second_moment=True),
              **stats, survivors=survivors, timeout_cursor=timeout_cursor,
              elapsed_seconds=monotonic()-started)
root.joinpath("three_pieces.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({key: value for key, value in result.items() if key not in {"source_points", "survivors"}}, indent=2), flush=True)
raise SystemExit(0 if complete else 2)

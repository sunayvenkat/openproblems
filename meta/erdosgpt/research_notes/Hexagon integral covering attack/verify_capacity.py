"""Standard-library verification of all finite amplification counterexamples."""
import itertools
import json
from pathlib import Path

folder = Path(__file__).parent

def verify(N, h, q, colouring):
    assert all(isinstance(c, int) and 0 <= c < q for c in colouring.values())
    for elements in itertools.combinations(range(N), h):
        cube = sum(1 << a for a in elements)
        assert {colouring[a] for a in range(1 << N) if a & cube == a} == set(range(q))

for filename in ("capacity_10_4_10.json", "capacity_5_3_7.json"):
    data = json.loads((folder / filename).read_text(encoding="utf-8"))
    colouring = {int(a): c for a, c in data["colouring"].items()}
    verify(data["N"], data["h"], data["q"], colouring)
    print(filename, "PASS")

# Four colours force the two singleton colours in every pair-cube to differ,
# and both to differ from the empty colour, renamed 0. Exhaust all 3^4 cases.
assert all(any(a[i] == a[j] for i, j in itertools.combinations(range(4), 2))
           for a in itertools.product((1, 2, 3), repeat=4))
verify(4, 2, 3, {a: a.bit_count() for a in range(16) if a.bit_count() <= 2})
print("M(4,2)=3 and p(2)=3: PASS")

# Explicitly check the corrected values, rather than confusing them with p(2).
verify(3, 2, 4, {0: 0, 1: 1, 2: 2, 4: 3, 3: 3, 5: 2, 6: 1})
matching_colours = {3: 5, 12: 5, 5: 6, 10: 6, 9: 7, 6: 7}
colouring = {0: 0, **matching_colours}
for i in range(4):
    colouring[1 << i] = i + 1
    colouring[15 ^ (1 << i)] = i + 1
verify(4, 3, 8, colouring)
print("M(3,2)=4 and M(4,3)=8: PASS (upper bounds are cube cardinalities)")

# A two-label-per-vertex cover with seven labels on every two-dimensional cube.
cycle = (3, 6, 12, 9)
lists = {0: {0, 1}}
for a in range(1, 16):
    if a.bit_count() == 1:
        lists[a] = {i + 2 for i, edge in enumerate(cycle) if a & edge == a}
    elif a.bit_count() == 2:
        lists[a] = {6} | {i + 2 for i, edge in enumerate(cycle) if edge == (15 ^ a)}
assert all(len(labels) <= 2 for labels in lists.values())
for cube in itertools.combinations(range(4), 2):
    mask = sum(1 << i for i in cube)
    assert set.union(*(labels for a, labels in lists.items() if a & mask == a)) == set(range(7))
print("L_2(4,2)>=7>2 M(4,2): PASS")

# Six colours on six points, using two groups of three points.
colouring = {0: 0}
for i in range(6):
    colouring[1 << i] = 1 if i < 3 else 2
for i, j in itertools.combinations(range(6), 2):
    if (i < 3) == (j < 3):
        c = 3 + (3 - i % 3 - j % 3)
    else:
        c = 3 + ((i % 3 + j % 3) % 3)
    colouring[(1 << i) | (1 << j)] = c
for elements in itertools.combinations(range(6), 3):
    cube = sum(1 << i for i in elements)
    if all(i < 3 for i in elements):
        colouring[cube] = 2
    elif all(i >= 3 for i in elements):
        colouring[cube] = 1
    else:
        missing = set(range(6)) - {c for a, c in colouring.items() if a & cube == a}
        assert len(missing) <= 1
        colouring[cube] = next(iter(missing), 0)
verify(6, 3, 6, colouring)
print("P(6,3): PASS; rules out a positive all-h halving increment at density 3/4")

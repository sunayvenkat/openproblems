"""Recompute the saved signed gaps without NumPy, SciPy or the search code."""
import itertools
import json
import math
from pathlib import Path


def determinant(a):
    answer = 0j
    for permutation in itertools.permutations(range(len(a))):
        inversions = sum(permutation[i] > permutation[j] for i in range(len(a)) for j in range(i + 1, len(a)))
        answer += (-1) ** inversions * math.prod(a[i][j] for i, j in enumerate(permutation))
    return answer


def hull(points):
    points = sorted(set(points))
    cross = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    halves = []
    for ordered in (points, points[::-1]):
        half = []
        for point in ordered:
            while len(half) >= 2 and cross(half[-2], half[-1], point) <= 0:
                half.pop()
            half.append(point)
        halves.append(half[:-1])
    return halves[0] + halves[1]


assert determinant([[1 + 1j, 2], [1j, 3 - 1j]]) == 4
assert hull([(0, 0), (1, 0), (0, 1), (.2, .2)]) == [(0, 0), (1, 0), (0, 1)]
results = []
for order in (5, 6):
    saved = json.loads(Path(f'mdo-spectral-lp-{order}-131126.json').read_text())
    case = saved['best_case']
    a, b = [[complex(*z) for z in case[key]] for key in ('a', 'b')]
    unitary = [[complex(*z) for z in row] for row in case['unitary']]
    unitarity_error = max(abs(sum(unitary[i][k] * unitary[j][k].conjugate() for k in range(order)) - (i == j))
                         for i in range(order) for j in range(order))
    assert unitarity_error < 1e-12
    matrix = [[sum(unitary[i][k] * b[k] * unitary[j][k].conjugate() for k in range(order)) + (a[i] if i == j else 0)
               for j in range(order)] for i in range(order)]
    value = determinant(matrix)
    products = [math.prod(a[i] + b[j] for i, j in enumerate(permutation))
                for permutation in itertools.permutations(range(order))]
    polygon = hull([(z.real, z.imag) for z in products])
    gaps = []
    for p, q in zip(polygon, polygon[1:] + polygon[:1]):
        direction = complex(q[1] - p[1], p[0] - q[0])
        direction /= abs(direction)
        gaps.append((direction.conjugate() * value).real - max((direction.conjugate() * z).real for z in products))
    gap = max(gaps) / max(map(abs, products))
    assert abs(gap - saved['best_normalized_signed_gap']) < 1e-9
    assert gap < 0
    results.append(dict(order=order, normalized_gap=gap, unitarity_error=unitarity_error))
output = dict(results=results, checks='Leibniz determinant, unitary inner products, all permutation products and a monotone-chain convex hull.',
              scope='Independent floating-point check of saved cases only; no universal or exact arithmetic claim.')
Path('mdo-spectral-lp-verification.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps(output))

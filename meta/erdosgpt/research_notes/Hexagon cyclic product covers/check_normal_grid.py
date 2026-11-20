"""The authorized 1,200-case exact scalar-hull check at the fixed known seed."""

import json
import time
from fractions import Fraction
from itertools import permutations
from pathlib import Path

import verify_normal_facet as exact


def product(values):
    real, imag = 1, 0
    for a, b in values:
        real, imag = real * a - imag * b, real * b + imag * a
    return real, imag


def cross(origin, a, b):
    return ((a[0] - origin[0]) * (b[1] - origin[1])
            - (a[1] - origin[1]) * (b[0] - origin[0]))


def hull(points):
    points = sorted(set(points))
    if len(points) <= 1:
        return points
    lower, upper = [], []
    for point in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], point) <= 0:
            lower.pop()
        lower.append(point)
    for point in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], point) <= 0:
            upper.pop()
        upper.append(point)
    return lower[:-1] + upper[:-1]


def separating_directions(boundary):
    if len(boundary) == 1:
        return [(1, 0), (-1, 0), (0, 1), (0, -1)]
    if len(boundary) == 2:
        dx = boundary[1][0] - boundary[0][0]
        dy = boundary[1][1] - boundary[0][1]
        return [(dx, dy), (-dx, -dy), (dy, -dx), (-dy, dx)]
    return [(b[1] - a[1], a[0] - b[0])
            for a, b in zip(boundary, boundary[1:] + boundary[:1])]


started = time.monotonic()
grid = [(-1, 0), (0, 1), (0, -1), (1, 1), (2, -1)]
weight_numerators = [int(w * 2401) for w in exact.weights]
checked = 0
outside = []
boundary_count = 0
hull_sizes = {}
largest_gap = None
for x, y in permutations(grid, 2):
    a = [(0, 0), (1, 0), x, y]
    for u, v, w in permutations(grid, 3):
        b = [(1, 0), u, v, w]
        vertices = [product((a[i][0] + b[p[i]][0], a[i][1] + b[p[i]][1])
                            for i in range(4)) for p in exact.perms]
        determinant_numerator = tuple(sum(weight * z[j]
                                          for weight, z in zip(weight_numerators, vertices))
                                      for j in range(2))
        boundary = hull(vertices)
        hull_sizes[len(boundary)] = hull_sizes.get(len(boundary), 0) + 1
        case_gap = None
        case_direction = None
        for dx, dy in separating_directions(boundary):
            numerator = (dx * determinant_numerator[0] + dy * determinant_numerator[1]
                         - 2401 * max(dx * z[0] + dy * z[1] for z in vertices))
            gap = Fraction(numerator, 2401 * (abs(dx) + abs(dy)))
            if case_gap is None or gap > case_gap:
                case_gap, case_direction = gap, (dx, dy)
        if largest_gap is None or case_gap > largest_gap:
            largest_gap = case_gap
        checked += 1
        if case_gap == 0:
            boundary_count += 1
        if case_gap > 0:
            aa = [exact.c(*z) for z in a]
            bb = [exact.c(*z) for z in b]
            b_matrix = exact.matrix_product(
                exact.matrix_product(exact.u, exact.diagonal(bb)), exact.adjoint(exact.u))
            total = [[exact.add((aa[i] if i == j else exact.c()), b_matrix[i][j])
                      for j in range(4)] for i in range(4)]
            assert exact.normal(exact.diagonal(aa)) and exact.normal(b_matrix)
            direct = exact.determinant(total)
            assert direct == tuple(Fraction(z, 2401) for z in determinant_numerator)
            dx, dy = case_direction
            direct_gap = (dx * direct[0] + dy * direct[1]
                          - max(dx * z[0] + dy * z[1] for z in vertices))
            assert direct_gap > 0
            outside.append({"a": a, "b": b,
                            "determinant": [str(z) for z in direct],
                            "separating_real_direction": [dx, dy],
                            "exact_direct_gap": str(direct_gap)})
assert checked == 1200
result = {"full_solution": False, "fixed_known_unitary_denominator": 7,
          "grid": grid, "a_pattern": "(0,1,x,y), x!=y",
          "b_pattern": "(1,u,v,w), u,v,w pairwise distinct",
          "cases_checked": checked, "outside_count": len(outside),
          "outside_cases": outside, "boundary_cases": boundary_count,
          "hull_vertex_counts": hull_sizes,
          "largest_l1_normalized_support_gap": str(largest_gap),
          "elapsed_seconds": time.monotonic() - started,
          "arithmetic": "Gaussian integers and exact rational support comparisons",
          "scope": "This one fixed unitary and finite spectral grid only."}
Path(__file__).with_name("normal_grid_checks.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result), flush=True)

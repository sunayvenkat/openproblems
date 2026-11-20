"""Independent cycle-component replay and one fixed Ferrers bridge test."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations
from pathlib import Path
from time import perf_counter
import json


def component_polynomials(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    cycles = Counter()
    for start in range(n):
        def visit(path, seen):
            for nxt in adj[path[-1]]:
                if nxt == start and len(path) >= 3 and path[1] < path[-1]:
                    cycles[(sum(1 << v for v in path), len(path))] += 1
                elif nxt > start and nxt not in seen:
                    visit(path + [nxt], seen | {nxt})
        visit([start], {start})
    by_min = defaultdict(list)
    for (mask, length), count in cycles.items():
        by_min[(mask & -mask).bit_length() - 1].append((mask, length, count))

    def add_shift(target, source, shift, factor):
        for degree, coefficient in source.items():
            target[degree + shift] += factor * coefficient

    @cache
    def z(mask):
        if not mask:
            return Counter({0: 1})
        v = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << v)
        result = z(rest).copy()
        for w in adj[v]:
            if rest & (1 << w):
                add_shift(result, z(rest ^ (1 << w)), 2, 1)
        for cycle_mask, length, count in by_min[v]:
            if cycle_mask & mask == cycle_mask:
                add_shift(result, z(mask ^ cycle_mask), length, 2 * count)
        return result

    full = (1 << n) - 1
    marks = defaultdict(Counter)
    for (mask, length), count in cycles.items():
        add_shift(marks[length], z(full ^ mask), length, 2 * count)
    return z(full), dict(marks), sum(cycles.values())


def cap_total(z, marks, t):
    if t is None:
        degree = max(z)
        mu = {length: Fraction(poly[degree], z[degree]) for length, poly in marks.items()}
    else:
        denominator = sum(coefficient * t ** degree for degree, coefficient in z.items())
        mu = {length: sum(coefficient * t ** degree for degree, coefficient in poly.items()) / denominator
              for length, poly in marks.items()}
    return sum((min(value, Fraction(2, length)) for length, value in mu.items()), Fraction())


def ferrers_total(q, seconds=30):
    """Two partial matchings; track open strands and singleton strands exactly."""
    started = perf_counter()
    states = {(0, 0, 0): [1, 0]}
    for i in range(q):
        following = {}
        remaining = q - i - 1

        def add(h, s, degree, z, marked, factor, closes=False):
            if not factor or h > remaining:
                return
            entry = following.setdefault((h, s, degree), [0, 0])
            entry[0] += factor * z
            entry[1] += factor * (marked + (z if closes else 0))

        for (h, s, degree), (z, marked) in states.items():
            for right in (0, 1):
                H, S = h + right, s + right
                add(H, S, degree, z, marked, 1)
                if H:
                    add(H - 1, S - 1, degree + 1, z, marked, S)
                    add(H - 1, S, degree + 1, z, marked, H - S, True)
                    add(H - 1, S - 2, degree + 1, z, marked, S * (S - 1))
                    add(H - 1, S - 1, degree + 1, z, marked, 2 * S * (H - S))
                    add(H - 1, S, degree + 1, z, marked, (H - S) * (H - S - 1))
        states = following
        if perf_counter() - started >= seconds:
            raise TimeoutError(f"Ferrers polynomial {q}: {seconds}-second cap")
    assert all(h == s == 0 for h, s, degree in states)
    return ({2 * degree: value[0] for (h, s, degree), value in states.items()},
            {2 * degree: value[1] for (h, s, degree), value in states.items() if value[1]},
            perf_counter() - started)


def powerset(values):
    values = list(values)
    return [set(group) for size in range(len(values) + 1) for group in combinations(values, size)]


started = perf_counter()
# The corrected gain/loss identity; the old mixed expression fails this tiny case.
mass = lambda values: sum((Fraction(1, value) for value in values), Fraction())
assert mass({4}) - mass({4}) == 0
assert mass({4} - set()) - mass({4} - {4}) == Fraction(1, 4)
set_cases = 0
for old in powerset({3, 4, 5}):
    for retained in powerset(old):
        for added in powerset({3, 4, 5}):
            assert mass(retained | added) - mass(old) == mass(added - old) - mass(old - (retained | added))
            set_cases += 1
assert set_cases == 216

# Independent elementary controls, including exclusion of a lone transposition.
assert component_polynomials(2, {(0, 1)})[:2] == (Counter({0: 1, 2: 1}), {})
z3, m3, c3 = component_polynomials(3, set(combinations(range(3), 2)))
assert z3 == {0: 1, 2: 3, 3: 2} and m3 == {3: {3: 2}} and c3 == 1
z5, m5, c5 = component_polynomials(5, {(min(i, (i + 1) % 5), max(i, (i + 1) % 5)) for i in range(5)})
assert z5 == {0: 1, 2: 5, 4: 5, 5: 2} and m5 == {5: {5: 2}} and c5 == 1

source_path = Path(__file__).with_name("permanent_cycle_check.json")
producer = json.loads(source_path.read_text())
graphs = {
    "cube": (8, {(u, v) for u, v in combinations(range(8), 2) if (u ^ v).bit_count() == 1}),
    "K2_6": (8, {(u, v) for u in (0, 1) for v in range(2, 8)}),
    "triangular_6_minus_one": (12, {(i, 6 + j) for i in range(6) for j in range(i + 1) if (i, j) != (5, 0)}),
}
replays = {}
for name, (n, edges) in graphs.items():
    z, marks, cycle_count = component_polynomials(n, edges)
    expected = producer["cases"][name]
    assert z == {int(degree): count for degree, count in expected["Z_coefficients"].items()}
    assert marks == {int(length): Counter({int(degree): count for degree, count in poly.items()})
                     for length, poly in expected["marked_coefficients"].items()}
    assert len(edges) == expected["edges"] == 2 * (n - 2)
    assert cap_total(z, marks, Fraction(1)) == Fraction(expected["capped_total_at_t_1"])
    assert cap_total(z, marks, None) == Fraction(expected["capped_total_at_infinity"])
    replays[name] = {"vertices": n, "edges": len(edges), "undirected_cycle_count": cycle_count,
                     "all_coefficients_match": True}

# The Ferrers transfer is checked against the separate cycle-component code.
small_q = 4
small_edges = {(i, small_q + j) for i in range(small_q) for j in range(i + 1)}
small_z, small_marks, _ = component_polynomials(2 * small_q, small_edges)
transfer_z, transfer_total, _ = ferrers_total(small_q)
assert transfer_z == small_z
assert transfer_total == sum(small_marks.values(), Counter())

output = {"status": "PASS: independent component-polynomial replay", "set_identity_cases": set_cases,
          "replays": replays, "ferrers_transfer_control_q": small_q}
try:
    q = 64
    z, total, elapsed = ferrers_total(q)
    n, edge_count = 2 * q, q * (q + 1) // 2
    a = max(a for a in range(1, q + 1) if a * (n - a) <= edge_count)
    benchmark = mass(range(1, a + 1)) - 1
    conditional_max = max((Fraction(total.get(degree, 0), count), degree) for degree, count in z.items())
    difference = {degree: benchmark * count - total.get(degree, 0) for degree, count in z.items()}
    output["single_ferrers_attempt"] = {
        "q": q, "vertices": n, "edges": edge_count, "a": a,
        "benchmark": str(benchmark), "Z_coefficients": z, "total_mark_coefficients": total,
        "conditional_mean_upper_bound": str(conditional_max[0]), "conditional_max_degree": conditional_max[1],
        "all_benchmark_difference_coefficients_positive": all(value > 0 for value in difference.values()),
        "elapsed_seconds": elapsed,
        "status": "uniform bridge falsified" if all(value > 0 for value in difference.values()) else "coefficient certificate inconclusive",
    }
except TimeoutError as error:
    output["single_ferrers_attempt"] = {"status": "TERMINAL TIME LIMIT; no conclusion", "error": str(error)}
output["elapsed_seconds"] = perf_counter() - started
Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({key: value for key, value in output.items() if key != "single_ferrers_attempt"}))
print(json.dumps({key: value for key, value in output["single_ferrers_attempt"].items()
                  if key not in {"Z_coefficients", "total_mark_coefficients"}}))

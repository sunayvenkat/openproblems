"""Exact checks for the failed prime-graph transfer; no search for a solution."""

from collections import deque
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import json


def primes_upto(n):
    return [p for p in range(2, n + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


def omega(n):
    count = 0
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            n //= p
            count += 1
    return count + (n > 1)


def check_incidence(n):
    # (I-S_p)^(-1) is applied by ascending row additions, retaining every p-power.
    z = [[int(m == a) for a in range(1, n + 1)] for m in range(1, n + 1)]
    for p in primes_upto(n):
        for m in range(p, n + 1, p):
            z[m - 1] = [x + y for x, y in zip(z[m - 1], z[m // p - 1])]
    assert z == [[int(m % a == 0) for a in range(1, n + 1)]
                 for m in range(1, n + 1)]
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            assert sum(z[m][a - 1] * z[m][b - 1] for m in range(n)) == n // lcm(a, b)


def check_distance(n):
    graph = [[] for _ in range(n + 1)]
    for p in primes_upto(n):
        for a in range(1, n // p + 1):
            graph[a].append(a * p)
            graph[a * p].append(a)
    for a in range(1, n + 1):
        distance = {a: 0}
        queue = deque([a])
        while queue:
            v = queue.popleft()
            for w in graph[v]:
                if w not in distance:
                    distance[w] = distance[v] + 1
                    queue.append(w)
        for b in range(1, n + 1):
            g = gcd(a, b)
            assert distance[b] == omega(a // g) + omega(b // g)


for size in (1, 2, 12, 30, 60, 120):
    check_incidence(size)
for size in (12, 30, 60, 120):
    check_distance(size)

tensor_cases = 0
for size in range(1, 19):
    for k in range(1, min(5, size) + 1):
        for window in combinations(range(1, size + 1), k):
            common_multiples = sum(all(m % a == 0 for a in window)
                                   for m in range(1, size + 1))
            assert common_multiples == size // lcm(*window)
            tensor_cases += 1

families = []
for t in (3, 4, 8, 16):
    n = 2 ** t
    window = sorted(prod(subset) for subset in combinations(range(n, n + 4), 2))
    assert len(set(window)) == comb(4, 2)
    q = prod(range(n, n + 4))
    assert lcm(*window) == q
    assert window[0] ** 2 < q < window[-1] ** 2
    a, b = n * (n + 1), (n + 1) * (n + 3)
    g = gcd(a, b)
    assert omega(a // g) + omega(b // g) >= t
    families.append({"t": t, "window": window, "lcm": q,
                     "pair": [a, b], "distance": omega(a // g) + omega(b // g)})

result = {"status": "PASS; identities and diagnostic families only; target unresolved",
          "incidence_sizes": [1, 2, 12, 30, 60, 120],
          "distance_sizes": [12, 30, 60, 120], "tensor_cases": tensor_cases,
          "six_term_families": families}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))

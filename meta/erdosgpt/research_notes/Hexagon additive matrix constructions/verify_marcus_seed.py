"""Exact integer checks for the known order-five POT seed; no search."""

from itertools import combinations
from math import comb, factorial


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


def permanent(a):
    """Subset DP over Gaussian integers, using only Python integer arithmetic."""
    n = len(a)
    dp = [(0, 0)] * (1 << n)
    dp[0] = (1, 0)
    for mask in range(1, 1 << n):
        row = mask.bit_count() - 1
        value = (0, 0)
        for col in range(n):
            if mask & (1 << col):
                value = add(value, mul(a[row][col], dp[mask ^ (1 << col)]))
        dp[mask] = value
    return dp[-1]


def minor(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


z = [(0, 1), (-1, 0), (0, -1), (1, 0), (0, 0)]
h = [[add((1, 0), mul((2, 0), mul(z[i], conj(z[j]))))
      for j in range(5)] for i in range(5)]
p = permanent(h)
assert p == (504, 0)

absolute_square = [[(a * a + b * b, 0) for a, b in row] for row in h]
q = permanent(absolute_square)
assert q[1] == 0
assert q[0] < p[0] ** 2

sets = list(combinations(range(5), 2))
complements = [tuple(i for i in range(5) if i not in s) for s in sets]
c2 = [[mul(permanent(minor(h, s, t)),
           permanent(minor(h, complements[i], complements[j])))
       for j, t in enumerate(sets)] for i, s in enumerate(sets)]
x = [(-1, 1), (0, 0), (1, 1), (0, -2), (-1, -1),
     (0, 0), (2, 0), (1, -1), (0, 2), (-2, 0)]
eigen_checks = []
for candidate in (x, list(map(conj, x))):
    result = [tuple(map(sum, zip(*(mul(v, w) for v, w in zip(row, candidate)))))
              for row in c2]
    eigen_checks.append(result == [mul((512, 0), v) for v in candidate])
assert any(eigen_checks)
assert sum(a * a + b * b for a, b in x) == 24

# For the canonical ten-block Gram realization of C_2(H), the two orthogonal
# sectors contain each original vector four and six times.  Its full permanent
# is the product of the Fock norms of P^4 and P^6, P=X^5-4XY^4.
def power_norm(s):
    return sum(comb(s, t) ** 2 * 16 ** t * factorial(5 * s - 4 * t)
               * factorial(4 * t) for t in range(s + 1))

block_permanent = permanent(c2)
full_permanent = power_norm(4) * power_norm(6)
assert block_permanent[1] == 0
assert full_permanent > block_permanent[0] > 0

print("per_H", p[0])
print("per_abs_H_square", q[0])
print("per_H_squared", p[0] ** 2)
print("C2_eigenvector_check_x_conjx", eigen_checks)
print("canonical_C2_block_permanent", block_permanent[0])
print("canonical_C2_full_permanent", full_permanent)
print("canonical_C2_gap", full_permanent - block_permanent[0])

"""Integer and rational verification for a prime-index-seven Pell exclusion."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt

# Coefficients in ascending powers of h, with h^7 = 2.
generators = {
    2: [0, 1], 3: [1, 1], 5: [1, 0, 1], 7: [1, 0, 0, -1],
    11: [1, 0, 0, 1, 1], 13: [1, 0, -1, 0, 1], 17: [1, 0, 0, 0, 1],
    19: [1, 0, -1, 1], 23: [1, 1, 0, -1], 31: [1, 0, 0, 0, 0, -1],
    37: [-1, 0, 0, 1, 1], 41: [1, 1, 0, 0, 0, -1],
    47: [1, 0, 0, 0, -1, 1, -1], 53: [1, 1, 0, 0, 0, 0, 1],
    59: [1, 1, -1, 0, -1], 61: [-1, 1, 1], 67: [1, 1, 0, 1],
    73: [1, 0, 0, 1, 0, 0, 1], 79: [-1, 1, 0, 0, 0, 0, 1],
    83: [1, 0, 1, 1], 89: [1, -1, 1, 0, 1],
}


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum((-1)**i * entry * determinant(
        [row[:i] + row[i+1:] for row in matrix[1:]])
        for i, entry in enumerate(matrix[0]) if entry)


def field_norm(coefficients):
    matrix = [[0] * 7 for _ in range(7)]
    for col in range(7):
        for power, coefficient in enumerate(coefficients):
            carry, row = divmod(col + power, 7)
            matrix[row][col] = coefficient * 2**carry
    return determinant(matrix)


# pi > 3.14. Square the Minkowski bound to stay rational.
bound_factor = (Q(400, 314)**3 * factorial(7) / 7**7)
assert bound_factor**2 * 7**7 * 2**6 < 92**2
primes = [n for n in range(2, 92)
          if all(n % d for d in range(2, isqrt(n) + 1))]
for ell in primes:
    roots = [a for a in range(ell) if (a**7 - 2) % ell == 0]
    assert len(roots) == int(ell in generators)
for ell, coefficients in generators.items():
    assert abs(field_norm(coefficients)) == ell
# Over the two unramified primes small enough for higher-degree ideals,
# the non-linear factors have degree ord_7(ell) = 6.
for ell in (3, 5):
    assert next(f for f in range(1, 7) if pow(ell, f, 7) == 1) == 6
print("Minkowski bound < 92; all 21 needed prime ideals are principal.")

# The three real numbers 2*cos(2*pi*j/7) are the roots of this cubic.
def cubic(x):
    return x**3 + x**2 - 2*x - 1


def bracket(n):
    return Q(n, 10**6), Q(n + 1, 10**6)


lo, hi = bracket(1104089)
assert lo**7 < 2 < hi**7
gamma = (2*lo + lo**6, 2*hi + hi**6)
cosines = [bracket(n) for n in (1246979, -445042, -1801938)]
assert all(cubic(a)*cubic(b) < 0 for a, b in cosines)
for signs in product((-1, 1), repeat=3):
    if signs == (1, 1, 1):
        continue
    c = 1 + 2*sum(signs)
    low = 1 + sum(min(sig*a, sig*b) for sig, (a, b) in zip(signs, cosines))
    high = 1 + sum(max(sig*a, sig*b) for sig, (a, b) in zip(signs, cosines))
    limits = [c*g*u for g in gamma for u in (low, high)]
    floor = min(limits).__floor__()
    assert floor + Q(1, 20) < min(limits) <= max(limits) < floor + 1 - Q(1, 20)
assert Q(34*7**2, 4*10000) < Q(1, 20)
print("All seven mixed-sign trace limits are more than 1/20 from the integers.")


def four_t7_plus_five(v):
    return 4*(64*v**7 - 112*v**5 + 56*v**3 - 7*v) + 5


assert [v for v in range(1, 10000)
        if isqrt(four_t7_plus_five(v))**2 == four_t7_plus_five(v)] == [1]
print("No integer v from 2 to 9,999 gives a square 4*T_7(v)+5.")


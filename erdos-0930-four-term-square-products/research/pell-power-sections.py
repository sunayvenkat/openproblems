"""Exact finite checks for the geometric Pell section theorem."""

from math import comb, gcd


def primitive_indices(order):
    return [a for a in range(1, order) if gcd(a, order) == 1]


def reduced_power(prime):
    """Coefficients of (1 - 34 X + X^2)^((p-1)/2) in F_p."""
    coefficients = [1]
    for _ in range((prime - 1) // 2):
        result = [0] * (len(coefficients) + 2)
        for i, value in enumerate(coefficients):
            result[i] += value
            result[i + 1] -= 34 * value
            result[i + 2] += value
        coefficients = [coefficient % prime for coefficient in result]
    return coefficients


def ordinary_at(order, prime):
    """Primitive Cartier block at a prime not dividing the rotation order."""
    assert gcd(prime, order) == 1
    coefficients = reduced_power(prime)
    return all(coefficients[(prime * a) // order] for a in primitive_indices(order))


def main():
    orders = [d for d in range(2, 290) if d % 17]
    exceptional = [
        d for d in orders
        if all((17 * a) % (2 * d) < d for a in primitive_indices(d))
    ]
    assert exceptional == [2, 4, 6, 8, 18]
    assert exceptional == [d for d in orders if ordinary_at(d, 17)]
    assert comb(8, 4) % 17 == 2

    assert reduced_power(7) == [1, 3, 6, 0, 6, 3, 1]
    assert not ordinary_at(2, 7)
    for d in exceptional[1:]:
        assert ordinary_at(d, 7)

    tail_exponents = {8 + 16 * i for i in range(9)}
    assert all(17 * i - j not in tail_exponents
               for i in range(1, 9) for j in range(1, 9))
    print(f"Checked {len(orders)} rotation orders and both Cartier matrices.")
    print(f"Ordinary primitive orders at 17 up to 289: {exceptional}.")
    print("At 7 the four new exceptions are ordinary; order 2 is supersingular.")
    print("The genus-eight tail at the prime 17 has zero Cartier matrix.")


if __name__ == "__main__":
    main()

"""Two-isogeny rank certificate for the twist belonging to (33, 1680)."""

from math import isqrt, prod


def is_square_class(value, representative):
    product = value * representative
    return product >= 0 and isqrt(product) ** 2 == product


def local_candidates(linear, constant, candidates, prime, exponent):
    modulus = prime**exponent
    squares = {z * z % modulus for z in range(modulus)}
    survivors = set()
    for divisor in candidates:
        assert constant % divisor == 0
        cofactor = constant // divisor
        for z in range(modulus):
            # The two charts are (M,e) = (z,1) and (1,z) with p | z.
            z2 = z * z
            if (divisor * z2**2 + linear * z2 + cofactor) % modulus in squares:
                survivors.add(divisor)
                break
            if z % prime == 0 and (cofactor * z2**2 + linear * z2 + divisor) % modulus in squares:
                survivors.add(divisor)
                break
    return survivors


if __name__ == "__main__":
    primes = (2, 3, 5, 7, 11, 17)
    d = prod(primes)
    divisors = {1}
    for prime in primes:
        divisors |= {prime * n for n in divisors}

    x, y = -73185, 9558675
    assert y * y == (x - d) * (x - 2 * d) * (x + 2 * d)
    assert is_square_class(x - 2 * d, -21)
    assert is_square_class(-2 * (1189 - 1), -66)
    assert is_square_class((-d) * (-66), 595)
    assert not any(is_square_class(-21, b) for b in (1, -d, -66, 595))

    original = divisors | {-n for n in divisors}
    dual = divisors.copy()
    for prime, exponent in zip(primes, (10, 4, 2, 2, 2, 2)):
        original = local_candidates(5*d, 4*d*d, original, prime, exponent)
        dual = local_candidates(-10*d, 9*d*d, dual, prime, exponent)
        print(f"mod {prime**exponent:4d}: {len(original):2d} original, {len(dual):2d} dual")
    assert original == {1, 105, 33, 154, 595, 1870, -2, -5, -21, -66, -255, -39270}
    assert dual == {1, 70, 22, 17, 561, 39270}
    print("The two image sizes are powers of two bounded by 8 and 4. Rank = 3.")

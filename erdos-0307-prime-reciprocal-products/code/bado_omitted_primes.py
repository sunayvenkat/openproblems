"""Allow two arbitrary omissions before three unrestricted partner primes."""

from bisect import bisect_left, bisect_right
from fractions import Fraction
from math import prod

from bado_partner_counts import recorded_cores
from test_size61_progressions import prime_table


def three_prime_cap(low, high, scale, first):
    """Bound y*z*w from a scaled interval for the positive deficit K/T."""
    assert 0 < low <= high
    min_y = max(first, scale // high + 1)
    max_y = 4 * scale // low
    gap = low * min_y - scale
    assert gap > 0, "interval too wide for the second prime"
    max_z = 3 * scale * min_y // gap
    denominator_cap = max_y * max_z
    closest = Fraction(low, scale).limit_denominator(denominator_cap)
    b = closest.denominator
    gap = abs(low * b - scale * closest.numerator) - (high - low) * b
    assert gap > 0, "interval too wide for the third prime"
    max_w = 2 * scale * b // gap
    return denominator_cap * max_w


def check_core(core, pool):
    scale = 2**400
    error = scale >> 128
    d = prod(core)
    u = sum(d // p for p in core)
    target = scale * d // u
    assert 2**128 * d**2 < u * prod(pool[:56])

    primes = []
    sums = [0]
    for p in pool:
        if (d * u) % p:
            primes.append(p)
            sums.append(sums[-1] + scale // p)
            if len(primes) > 3 and sums[-4] - sum(scale // q + 1 for q in primes[:2]) > target + 1:
                break
    else:
        raise ArithmeticError("Prime table ends before the reciprocal-sum bound")

    count = len(primes)
    base_size = min(120, bisect_left(sums, target - error - count - 10) - 4)
    assert base_size > 40
    base = prod(primes[:base_size])
    derivative = sum(base // p for p in primes[:base_size])
    assert u * (base // (primes[base_size - 1] * primes[base_size - 2])) > d**2
    inverses = [1]
    for p in primes[base_size:]:
        inverse_p = (1 + base * (-pow(base, -1, p) % p)) // p
        inverses.append(inverses[-1] * inverse_p % base)

    coefficients = {}
    totals = [0, 0, 0]

    def visit(holes, missing_mass, small_product, later_product):
        modulus = base // small_product
        if small_product not in coefficients:
            removed_derivative = sum(small_product // primes[i] for i in holes if i < base_size)
            derivative_left = (derivative - modulus * removed_derivative) // small_product
            coefficients[small_product] = -d**2 * pow(u * derivative_left, -1, modulus) % modulus
        coefficient = coefficients[small_product]

        lower = bisect_left(sums, target - error + missing_mass - count - 2) - 3
        first_j = max(lower, 53 + len(holes), holes[-1] + 2 if holes else 0)
        stop = bisect_right(sums, target + missing_mass + len(holes) + 1)
        assert first_j >= base_size and stop <= count - 2
        for j in range(first_j, stop):
            if (j - len(holes) + 3) % 2:
                continue
            low = target - sums[j] + missing_mass - j
            high = target + 1 - sums[j] + missing_mass + len(holes)
            if high <= 0:
                continue
            cap = three_prime_cap(low, high, scale, primes[j])
            residue = coefficient * inverses[j - base_size] * later_product % modulus
            assert 0 < residue and cap < residue, (core, holes, j)
            totals[len(holes)] += 1

        if len(holes) < 2:
            for i in range(holes[-1] + 1 if holes else 0, stop):
                p = primes[i]
                visit(holes + (i,), missing_mass + scale // p,
                      small_product * p if i < base_size else small_product,
                      later_product * p if i >= base_size else later_product)

    visit((), 0, 1, 1)
    return totals


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    pool = prime_table(1_350_000)
    totals = [0, 0, 0]
    for core in recorded_cores():
        totals = [a + b for a, b in zip(totals, check_core(core, pool))]
    assert sum(totals) == 14_410_531
    print(f"Zero, one and two omissions: {totals}. All {sum(totals):,} three-prime tails excluded.")

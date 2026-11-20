"""Exact all-height certificate for the normalized odd-index equations, 1<=n<=6000.

All logarithms are bounded by rational intervals with denominators 2**480.
The continued fraction only proposes integers. Each separation is then checked
directly against the proven intervals. Requires Python 3.8+, standard library.
"""

from math import comb, isqrt


PRECISION = 480
SCALE = 1 << PRECISION
INITIAL_BOUND = 10**40
TERMS = PRECISION // 3 + 1


def ceiling(numerator, denominator):
    return -(-numerator // denominator)


def atanh_log(numerator, denominator):
    """Enclose 2*atanh(numerator/denominator), where 0<=ratio<=1/3."""
    assert 0 <= 3 * numerator <= denominator
    low = SCALE * numerator // denominator
    high = ceiling(SCALE * numerator, denominator)
    square_low = low * low // SCALE
    square_high = ceiling(high * high, SCALE)
    sum_low = sum_high = 0
    for j in range(TERMS):
        divisor = 2 * j + 1
        sum_low += low // divisor
        sum_high += ceiling(high, divisor)
        low = low * square_low // SCALE
        high = ceiling(high * square_high, SCALE)
    # The omitted tail is at most (3/4)*9^(-TERMS) < 1/SCALE.
    assert 9**TERMS > SCALE
    return 2 * sum_low, 2 * sum_high + 1


LOG_TWO = atanh_log(1, 3)


def log_interval(scaled_lower, endpoint_error):
    """Enclose log(x) for scaled_lower <= SCALE*x <= scaled_lower+endpoint_error."""
    assert scaled_lower >= SCALE and endpoint_error >= 0
    exponent = scaled_lower.bit_length() - 1 - PRECISION
    unit = SCALE << exponent
    low, high = atanh_log(scaled_lower - unit, scaled_lower + unit)
    # log(x+delta)-log(x) <= delta/x <= delta because x>=1.
    return low + exponent * LOG_TWO[0], high + exponent * LOG_TWO[1] + endpoint_error


def quotients(m, center):
    """Fixed-point intervals for gamma=log(beta)/log(alpha), eta=log(sqrt(8))/log(alpha)."""
    scaled_a = isqrt(m * SCALE**2) + isqrt((m - 1) * SCALE**2)
    scaled_b = center * SCALE + isqrt(8 * m * SCALE**2)
    al, ah = log_interval(scaled_a, 2)
    bl, bh = log_interval(scaled_b, 1)
    assert al > SCALE
    gamma = (SCALE * bl // ah, ceiling(SCALE * bh, al))
    eta = (3 * SCALE * LOG_TWO[0] // (2 * ah), ceiling(3 * SCALE * LOG_TWO[1], 2 * al))
    return gamma, eta


def separate(gamma, eta):
    """Find p,q with ||q*eta|| - INITIAL_BOUND*|q*gamma-p| > 1/1000."""
    gl, gh = gamma
    el, eh = eta
    numerator, denominator = gl + gh, 2 * SCALE
    p0, p1 = 0, 1
    q0, q1 = 1, 0
    while denominator:
        partial, remainder = divmod(numerator, denominator)
        p0, p1 = p1, partial * p1 + p0
        q0, q1 = q1, partial * q1 + q0
        midpoint = q1 * (el + eh) % (2 * SCALE)
        distance = min(midpoint, 2 * SCALE - midpoint) - q1 * (eh - el)
        approximation = max(abs(q1 * gl - p1 * SCALE), abs(q1 * gh - p1 * SCALE))
        epsilon = distance - 2 * INITIAL_BOUND * approximation
        if 1000 * epsilon > 2 * SCALE:
            return q1, epsilon
        numerator, denominator = denominator, remainder
    raise ArithmeticError("No separation found at this precision.")


def odd_terms(seed_three, multiplier, bound):
    previous, current = 1, seed_three
    terms = [(1, 1)]
    for exponent in range(3, bound + 1, 2):
        terms.append((exponent, current))
        previous, current = current, multiplier * current - previous
    return terms


def direct_checks():
    for m in (3, 6, 10, 15, 36, 153):
        left = odd_terms(4 * m - 3, 4 * m - 2, 13)
        right = odd_terms(32 * m + 3, 32 * m + 2, 13)
        for exponent, value in left:
            exact = sum(comb(exponent, j) * m**((exponent - j - 1) // 2) * (m - 1)**(j // 2)
                        for j in range(0, exponent + 1, 2))
            assert value == exact
        for exponent, value in right:
            exact = sum(comb(exponent, j) * (8 * m + 1)**((exponent - j) // 2)
                        * (8 * m)**((j - 1) // 2) for j in range(1, exponent + 1, 2))
            assert value == exact
    for power in range(1, 15):
        low, high = log_interval(SCALE << power, 0)
        assert low <= power * LOG_TWO[0] <= power * LOG_TWO[1] <= high
    # Independent fast-converging identity log(2) = log(4/3) + log(3/2).
    l1, h1 = atanh_log(1, 7)
    l2, h2 = atanh_log(1, 5)
    assert max(LOG_TWO[0], l1 + l2) <= min(LOG_TWO[1], h1 + h2)


def main():
    direct_checks()
    maximum_bound = 0
    maximum_q = 0
    minimum_epsilon = 2 * SCALE
    count_left = count_right = 0
    matches = []
    for n in range(1, 6001):
        center = 2 * n + 3
        m = (center**2 - 1) // 8
        gamma, eta = quotients(m, center)
        q, epsilon = separate(gamma, eta)
        # alpha^2=2m-1+2sqrt(m(m-1))>4m-3, and alpha^t<1000q.
        alpha_lower = isqrt(4 * m - 3)
        assert alpha_lower >= 3
        bound, power = 0, 1
        while power * alpha_lower < 1000 * q:
            power *= alpha_lower
            bound += 1
        maximum_bound = max(maximum_bound, bound)
        maximum_q = max(maximum_q, q)
        minimum_epsilon = min(minimum_epsilon, epsilon)
        left = odd_terms(4 * m - 3, 4 * m - 2, bound)
        right = odd_terms(32 * m + 3, 32 * m + 2, bound)
        right_by_value = {value: s for s, value in right}
        assert len(right_by_value) == len(right)
        count_left += len(left) - 1
        count_right += len(right) - 1
        for t, value in left[1:]:
            s = right_by_value.get(value)
            if s is not None and 1 < s < t:
                matches.append((n, s, t))
    print("n from 1 through 6000; initial bound 10^40; precision 480 bits.")
    print(f"Largest convergent denominator: {maximum_q}")
    print(f"Smallest certified separation, rounded down to millionths: "
          f"{10**6 * minimum_epsilon // (2 * SCALE)}/1000000")
    print(f"Largest final t bound: {maximum_bound}")
    print(f"Nontrivial terms evaluated in the two recurrences: {count_left}, {count_right}")
    print(f"Nontrivial matches: {matches}")
    assert not matches


if __name__ == "__main__":
    main()

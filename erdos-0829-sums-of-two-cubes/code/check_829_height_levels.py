"""Compare the real height formula with independent rational elliptic doubling."""

from math import gcd, log


def real_integrals(endpoint, steps=512):
    # Integrate z-z(0), zeta-zeta(0), and the integral of (zeta-zeta(0)) dz.
    def derivatives(r, j):
        dz = (1 + r**3)**(-2 / 3)
        return dz, r * dz**2, j * dz

    step = endpoint / steps
    s = j = k = 0.0
    for i in range(steps):
        r = i * step
        d1 = derivatives(r, j)
        d2 = derivatives(r + step / 2, j + step * d1[1] / 2)
        d3 = derivatives(r + step / 2, j + step * d2[1] / 2)
        d4 = derivatives(r + step, j + step * d3[1])
        increments = [
            step * (a + 2 * b + 2 * c + d) / 6
            for a, b, c, d in zip(d1, d2, d3, d4)
        ]
        s += increments[0]
        j += increments[1]
        k += increments[2]
    return s, j, k


def real_height(u, v, boundary_integrals):
    # Both endpoints are torsion. Inversion r -> 1/r fixes r=1,
    # so the derivative of the archimedean Neron function vanishes there.
    s1, j1, k1 = boundary_integrals
    l0, l1 = log(3) / 4, log(2) / 3
    theta = 2 * (l1 - l0 - k1 + j1 * s1) / s1**2
    s, _, k = real_integrals(u / v)
    log_f = l0 + k - j1 * s + theta * (s1 * s - s**2 / 2)
    correction = 0 if (u - v) % 3 == 0 else log(3) / 4
    return log(u**3 + v**3) / 3 - log_f + correction


def doubling_height(u, v, iterations):
    # w = X^3 is rational even when X is cubic. Its x-height is h(w)/3.
    a, b = -(u * v)**3, (u**3 + v**3)**2
    assert gcd(a, b) == 1
    for _ in range(iterations):
        a, b = a * (a - 2 * b)**3, b * (4 * a + b)**3
        if b == 0:
            return 0.0  # A multiple is the origin.
        # For coprime inputs only 3 can cancel, to exponent at most six.
        factor = gcd(gcd(a, 3**6), b)
        a, b = a // factor, b // factor
    return log(max(abs(a), abs(b))) / (6 * 4**iterations)


if __name__ == "__main__":
    examples = [
        (1, 1), (1, 2), (2, 3), (1, 4), (1, 12), (9, 10), (1, 8),
        (3, 5), (5, 7), (4, 9), (17, 19), (19, 20), (1, 100), (97, 101),
    ]
    boundary = real_integrals(1)
    rounds = 7
    tail_bound = log(8 * 3**6) / (18 * 4**rounds)
    errors = [
        abs(real_height(u, v, boundary) - doubling_height(u, v, rounds))
        for u, v in examples
    ]
    assert max(errors) < tail_bound
    print(f"{len(examples)} primitive pairs; maximum discrepancy {max(errors):.8g}")
    print(f"Rigorous truncation bound for the rational doubling limit {tail_bound:.8g}")

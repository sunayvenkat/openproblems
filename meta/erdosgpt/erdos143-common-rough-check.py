"""Exact finite checks for common-parameter roughening, not a limit certificate."""

from fractions import Fraction as Q
from math import gcd, prod
from pathlib import Path
import json
import runpy

helpers = runpy.run_path(str(Path(__file__).with_name("erdos143-common-shift-check.py")))
valuation = helpers["valuation"]
is_prime = helpers["is_prime"]
minimum_distance = helpers["minimum_distance"]


def minimum_power_distance(points):
    return min(
        minimum_distance(source**r, h * target**s)
        for i, source in enumerate(points)
        for j, target in enumerate(points)
        if i != j
        for r in (1, 2)
        for s in (1, 2)
        for h in (1, 2)
    )


def main():
    private = [211, 223]
    assigned = [211, 223, 211]
    denominators = [223 * 13**2, 211**2 * 17, 223**2 * 19**3]
    targets = [Q(50003, 10), Q(63172, 10), Q(91237, 10)]
    points = []
    for p, s, target in zip(assigned, denominators, targets):
        r = int(target * s / p)
        while any(r % other == 0 for other in private):
            r += 1
        points.append(Q(p * r, s))
    assert sum((Q(1, p) for p in private), Q(0)) < Q(1, 100)
    assert minimum_power_distance(points) > 2
    assert all(x > 8 * p for x, p in zip(points, assigned))
    original_valuations = [[valuation(x, p) for p in private] for x in points]
    M = prod(private)
    parameter = Q(1, 7)
    intercepts = [x - parameter for x in points]
    records = []
    for Y in (47, 71, 101, 257):
        small_primes = [p for p in range(2, Y + 1) if is_prime(p)]
        exponents = {
            p: 1 + max(0, *(-valuation(x, p) for x in points))
            for p in small_primes if p not in private
        }
        B = prod(p**e for p, e in exponents.items())
        lower = Q(1, 10**12) * B / M**2
        upper = Q(2, 10**12) * B / M**2
        A = lower.numerator // lower.denominator + 1
        while gcd(A, B) != 1:
            A += 1
        assert lower < A < upper
        shift = Q(M**2 * A, B)
        t = parameter + shift
        new_points = [t + q for q in intercepts]
        assert new_points == [x + shift for x in points]
        assert [[valuation(x, p) for p in private] for x in new_points] == original_valuations
        quotients = []
        for x, p in zip(new_points, assigned):
            assert x.numerator % p == 0 and x.numerator % (p * p) != 0
            quotient = x.numerator // p
            assert all(quotient % prime for prime in small_primes)
            assert all(quotient % prime for prime in private)
            assert x.denominator % p != 0
            quotients.append(quotient)
        for p, e in exponents.items():
            assert all(valuation(x, p) == -e for x in new_points)
        distance = minimum_power_distance(new_points)
        assert distance > 2
        records.append({
            "Y": Y, "small_primes_excluded": len(small_primes),
            "denominator_bits": B.bit_length(),
            "numerator_quotient_bits": [u.bit_length() for u in quotients],
            "minimum_power_distance": str(distance),
            "extra_denominator_exponents": {
                p: e for p, e in exponents.items() if e > 1
            },
        })
    B = prod((2, 3, 5, 7, 11, 13))
    phi = prod((1, 2, 4, 6, 10, 12))
    counts = []
    for left, right in ((Q(1, 7), Q(2, 7)), (-Q(2, 7), -Q(1, 7)), (-Q(1, 100), Q(1, 100))):
        first = (left * B).numerator // (left * B).denominator + 1
        stop = (right * B).numerator // (right * B).denominator
        actual = sum(gcd(a, B) == 1 for a in range(first, stop + 1) if left < Q(a, B) < right)
        main_term = (right - left) * phi
        assert actual > 0 and abs(actual - main_term) <= 2**6
        counts.append({"actual": actual, "main_term": str(main_term)})
    result = {
        "roughening": records,
        "original_private_valuations": original_valuations,
        "reduced_fraction_interval_counts": counts,
        "scope": (
            "Finite exact checks of small-prime avoidance, private valuation preservation, "
            "height data, and geometry. No claim that the sampled Y reaches the final "
            "1/200 support budget. That limit and the dense G_delta theorem require the proof."
        ),
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

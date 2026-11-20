"""Finite exact checks of common-shift arithmetic; not an infinite certificate."""

from fractions import Fraction as Q
from pathlib import Path
import json
import runpy

helpers = runpy.run_path(str(Path(__file__).with_name("erdos143-power-check.py")))
minimum_distance = helpers["minimum_distance"]
is_prime = helpers["is_prime"]


def valuation(x, p):
    if not x:
        return float("inf")
    numerator, denominator = abs(x.numerator), x.denominator
    result = 0
    while numerator % p == 0:
        numerator //= p
        result += 1
    while denominator % p == 0:
        denominator //= p
        result -= 1
    return result


def geometry_minimum(points, cap):
    return min(
        minimum_distance(source, h * target)
        for i, source in enumerate(points)
        for j, target in enumerate(points)
        if i != j
        for h in range(1, cap + 1)
    )


def main():
    private = [211, 223]
    assert all(is_prime(p) for p in private)
    assert sum((Q(1, p) for p in private), Q(0)) < Q(1, 100)
    assigned = [211, 223, 211]
    denominators = [223, 211**2, 223**2]
    targets = [Q(50003, 10), Q(63172, 10), Q(91237, 10)]
    points = []
    for p, s, target in zip(assigned, denominators, targets):
        r = int(target * s / p)
        while any(r % other == 0 for other in private):
            r += 1
        points.append(Q(p * r, s))
    cap, tag = 3, 2
    assert all(x > 4 * tag * p for x, p in zip(points, assigned))
    assert geometry_minimum(points, cap) > tag
    original_valuations = [[valuation(x, p) for p in private] for x in points]
    parameter = Q(1, 7)
    intercepts = [x - parameter for x in points]
    modulus = private[0] * private[1]
    denominator = 1 + modulus * 10**18
    records = []
    for desired_shift in (Q(1, 1000), -Q(1, 1000), Q(17, 100000)):
        scaled = desired_shift * denominator / modulus**2
        coefficient = round(scaled)
        shift = Q(modulus**2 * coefficient, denominator)
        assert abs(shift - desired_shift) <= Q(modulus**2, 2 * denominator)
        assert all(valuation(shift, p) >= 2 for p in private)
        new_parameter = parameter + shift
        translated = [new_parameter + q for q in intercepts]
        assert translated == [x + shift for x in points]
        assert [[valuation(x, p) for p in private] for x in translated] == original_valuations
        for x, p in zip(translated, assigned):
            assert x.numerator % p == 0 and x.numerator % (p * p) != 0
            quotient = x.numerator // p
            assert all(quotient % other for other in private)
            assert x.denominator % p != 0
        minimum = geometry_minimum(translated, cap)
        assert minimum > tag
        records.append({"shift": str(shift), "minimum_distance": str(minimum)})
    b0, b = Q(5), Q(10**6)
    left, right = Q(-29, 10), Q(-28, 10)
    lower = (b - b0) / (right + b0)
    j = lower.numerator // lower.denominator + 1
    theta = (b - b0) / j - b0
    assert left < theta < right and theta + b0 > 2
    k = j + 1
    assert k * (theta + b0) == theta + b
    result = {
        "original_prime_valuations": original_valuations,
        "shift_tests": records,
        "ordered_coefficient_comparisons_over_all_positive_multipliers": 72,
        "fixed_set_collision": {"theta": str(theta), "k": k, "error": "0"},
        "scope": (
            "Finite rational arithmetic only. Centers remain rational; "
            "the dense G_delta parameter set and infinite divergent sums "
            "require the written tree proof."
        ),
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

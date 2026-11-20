"""Exact finite checks for rational power separation, not an infinite certificate."""

from fractions import Fraction as Q
from math import gcd, isqrt, lcm
from pathlib import Path
import json


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def minimum_distance(step, target):
    ratio = target / step
    lower = max(1, ratio.numerator // ratio.denominator)
    return min(abs(k * step - target) for k in (lower, lower + 1))


def root_and_residue_checks():
    p, q, degree, grid, radius = 5, 7, 3, 3, 1
    assert is_prime(p) and is_prime(q) and min(p, q) > max(grid, degree)
    records = []
    for r in range(1, degree + 1):
        modulus = (p * q) ** r
        units = [x for x in range(modulus) if gcd(x, p * q) == 1]
        for s in range(1, degree + 1):
            counts = {}
            for x in units:
                value = pow(x, s, modulus)
                counts[value] = counts.get(value, 0) + 1
            maximum = max(counts.values())
            assert maximum <= s * s
            for h in range(1, degree + 1):
                m = min(r, s)
                z_bound = radius * (p * q - 1) ** r // grid**m
                permitted = {z % modulus for z in range(-z_bound, z_bound + 1)}
                coefficient = -h * grid ** (s - m) * (p * q - 1) ** r
                assert gcd(coefficient, modulus) == 1
                bad = {
                    x for x in units
                    if coefficient * pow(x, s, modulus) % modulus in permitted
                }
                density = Q(len(bad), modulus)
                bound = s * s * (Q(2 * radius, grid**m) + Q(1, modulus))
                assert density <= bound
                for label in range(1, 301):
                    if gcd(label, p * q) != 1 or label % modulus in bad:
                        continue
                    base_power = Q(grid * p * q, p * q - 1) ** r
                    target = h * Q(grid * label) ** s
                    assert minimum_distance(base_power, target) > radius
                records.append({
                    "r": r, "s": s, "h": h, "maximum_unit_roots": maximum,
                    "bad_density": str(density), "density_bound": str(bound)
                })
    return records


def block_checks():
    grid, p, q, cap, radius = 11, 13, 1000000007, 3, 2
    labels = [101, 103, 107]
    assert all(is_prime(n) and gcd(n, grid) == 1 for n in labels)
    assert is_prime(p) and is_prime(q) and min(p, q) > max(grid, cap)
    baseline = [Q(grid * n) for n in labels]
    points = [Q(grid * n * p * q, p * q - 1) for n in labels]
    assert min(points) > 4 * radius * p
    distances = []
    for i, source in enumerate(points):
        for j, target in enumerate(points):
            if i == j:
                continue
            for r in range(1, cap + 1):
                for s in range(1, cap + 1):
                    for h in range(1, cap + 1):
                        before = minimum_distance(
                            baseline[i] ** r, h * baseline[j] ** s
                        )
                        after = minimum_distance(source**r, h * target**s)
                        assert before >= grid and after > radius
                        distances.append(after)
    return {
        "ordered_power_comparisons": len(distances),
        "minimum_distance_over_all_positive_multipliers": str(min(distances)),
        "required_radius": radius,
        "largest_displacement_from_integer": str(max(
            abs(x - y) for x, y in zip(points, baseline)
        )),
    }


def unit_period_checks():
    period = 30
    residues = {1, 7, 11, 13}
    density = Q(len(residues), period)
    assert density < Q(1, 4) and all(gcd(a, period) == 1 for a in residues)
    counts = {}
    for p in (2, 3, 5, 7, 11):
        combined = lcm(period, p * p)
        actual = sum(
            n % period in residues and n % (p * p) == 0
            for n in range(combined)
        )
        expected_density = Q(0) if period % p == 0 else density / (p * p)
        assert Q(actual, combined) == expected_density
        counts[p] = str(expected_density)
    rough_densities = {}
    for cap in range(1, 31):
        rough = Q(1)
        for p in range(2, cap + 1):
            if is_prime(p):
                rough *= Q(p - 1, p)
        assert rough >= Q(1, cap)
        rough_densities[cap] = str(rough)
    return {
        "period": period, "density": str(density),
        "square_divisibility_densities": counts,
        "rough_density_lower_bounds_checked": len(rough_densities),
    }


def main():
    result = {
        "root_and_residue_checks": root_and_residue_checks(),
        "within_block_check": block_checks(),
        "positive_density_unit_period_check": unit_period_checks(),
        "scope": (
            "Finite exact checks only. Infinite existence, arbitrary caps, "
            "density uniformity, and divergence require the written proof."
        ),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "residue_cases": len(result["root_and_residue_checks"]),
        "within_block": result["within_block_check"],
        "unit_period": result["positive_density_unit_period_check"],
        "scope": result["scope"],
    }, indent=2))


if __name__ == "__main__":
    main()

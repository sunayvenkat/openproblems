"""Bounded exact checks of the binary-kernel countermodel for 624 routes."""

from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path
import json
import random


def kernel_basis(rows, length):
    rows = rows[:]
    pivots = []
    next_row = 0
    for col in range(length):
        pivot = next((i for i in range(next_row, len(rows)) if rows[i] >> col & 1), None)
        if pivot is None:
            continue
        rows[next_row], rows[pivot] = rows[pivot], rows[next_row]
        for i in range(len(rows)):
            if i != next_row and rows[i] >> col & 1:
                rows[i] ^= rows[next_row]
        pivots.append(col)
        next_row += 1
    free = [j for j in range(length) if j not in pivots]
    basis = []
    for j in free:
        word = 1 << j
        for i, pivot in enumerate(pivots):
            if rows[i] >> j & 1:
                word |= 1 << pivot
        basis.append(word)
    return basis, len(pivots)


def minimal_kernel_supports(basis, h):
    words = [0]
    for vector in basis:
        words += [word ^ vector for word in words]
    candidates = sorted((word for word in words if 0 < word.bit_count() <= h), key=int.bit_count)
    minimal = []
    for word in candidates:
        if not any(prior & word == prior for prior in minimal):
            minimal.append(word)
    assert all(not (a & b == a) for a in minimal for b in minimal if a != b)
    return minimal


def check_kernel(h):
    length = 2 * h
    rng = random.Random(20261115 + h)
    rows = [rng.getrandbits(length) for _ in range(h - 1)]
    basis, rank = kernel_basis(rows, length)
    family = minimal_kernel_supports(basis, h)
    for word in family:
        assert all((word & row).bit_count() % 2 == 0 for row in rows)
    counts = Counter()
    middle_counts = {width: Counter() for width in (1, 2)}
    for word in family:
        weight = word.bit_count()
        outside = [j for j in range(length) if not (word >> j & 1)]
        relevant_widths = [width for width in middle_counts if abs(weight - h / 2) <= width]
        for extra in combinations(outside, h - weight):
            y = word | sum(1 << j for j in extra)
            counts[y] += 1
            for width in relevant_widths:
                middle_counts[width][y] += 1
    total = comb(length, h)
    assert len(counts) == total
    assert sum(counts.values()) == sum(comb(length - a.bit_count(), h - a.bit_count()) for a in family)
    return {
        "h": h,
        "ground_size": length,
        "parity_check_rows": rows,
        "matrix_rank": rank,
        "kernel_dimension": len(basis),
        "minimal_support_count": len(family),
        "minimal_support_rank_counts": dict(sorted(Counter(a.bit_count() for a in family).items())),
        "h_set_count": total,
        "full_cover_exact": len(counts) == total,
        "minimum_witness_count": min(counts.values()),
        "balanced_mass_numerator": sum(counts.values()),
        "balanced_mass_denominator": total,
        "balanced_mass": sum(counts.values()) / total,
        "middle_windows": {
            str(width): {
                "lower_rank": h / 2 - width,
                "upper_rank": h / 2 + width,
                "covered_h_sets": len(counter),
                "coverage_fraction": len(counter) / total,
                "balanced_mass": sum(counter.values()) / total,
            }
            for width, counter in middle_counts.items()
        },
    }


def check_pair_count_identity():
    # Compare the exact expectation with the product-of-rank-counts upper bound.
    length, v, colours = 10, 4, 5
    rng = random.Random(624)
    families = [[] for _ in range(colours)]
    for r in range(1, v + 1):
        for positions in combinations(range(length), r):
            mask = sum(1 << j for j in positions)
            families[rng.randrange(colours)].append(mask)
    exact_numerator = 0
    for family in families:
        for a in family:
            for b in family:
                union_size = (a | b).bit_count()
                if not (a & b) and union_size <= v:
                    exact_numerator += comb(length - union_size, v - union_size)
    rank_product_numerator = 0
    for family in families:
        sizes = Counter(a.bit_count() for a in family)
        for r in range(1, v + 1):
            for s in range(1, v - r + 1):
                rank_product_numerator += sizes[r] * sizes[s] * comb(length - r - s, v - r - s)
    assert exact_numerator <= rank_product_numerator
    for r in range(1, v + 1):
        for s in range(1, v - r + 1):
            left = comb(length, r) * comb(length, s) * comb(length - r - s, v - r - s)
            right = comb(length, v) * comb(v, r) * comb(v - r, s)
            assert left * comb(length - r, s) == right * comb(length, s)
    return {
        "ground_size": length,
        "restriction_size": v,
        "colours": colours,
        "exact_expectation": exact_numerator / comb(length, v),
        "rank_product_upper_bound": rank_product_numerator / comb(length, v),
        "binomial_factor_identity_verified": True,
    }


if __name__ == "__main__":
    results = {
        "kernel_countermodels": [check_kernel(h) for h in (6, 8, 10)],
        "disjoint_pair_check": check_pair_count_identity(),
        "scope": "Finite checks of proved lemmas; not a solution to Erdős 624.",
    }
    destination = Path(__file__).with_name("countermodel_checks.json")
    destination.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    for model in results["kernel_countermodels"]:
        print(f'h={model["h"]}: exact full cover, mass={model["balanced_mass"]:.6f}; middle +/-2 coverage={model["middle_windows"]["2"]["coverage_fraction"]:.6f}')
    print("Disjoint-pair product bound and coefficient identity verified.")
    print(destination)

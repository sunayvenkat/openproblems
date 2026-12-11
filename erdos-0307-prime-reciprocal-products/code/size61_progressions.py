"""Check the whole fifth-prime progression for each of the 335 size-61 cores."""

import argparse
import json
from fractions import Fraction
from itertools import combinations, count, islice
from math import gcd, prod
from pathlib import Path

from cardinality_congruences import tail_class
from check_witness import is_prime
from size61_five_against_56 import check_size_61_bounds, reciprocal_sum


def eligible_primes(d, u):
    excluded = d * u
    return (p for p in count(2) if excluded % p and is_prime(p))


def check_partners(d, u, lower, second_limit, size=56):
    """Exclude partners of the given size, solving for the largest prime exactly."""
    primes = []
    stream = eligible_primes(d, u)
    for p in stream:
        primes.append(p)
        if p > second_limit:
            break
    # Include enough successors to bound the mass after any allowed choice.
    primes.extend(islice(stream, size - 1))
    scale = prod(primes) * lower.denominator
    target = lower.numerator * (scale // lower.denominator)
    sums = [0]
    for p in primes:
        sums.append(sums[-1] + scale // p)

    product_prunes = last_checks = 0
    d_squared = d * d

    def visit(i, left, mass, k, t):
        # For the chosen product f, k = d*f - u*f' and t = u*f.
        nonlocal product_prunes, last_checks
        if left == 1:
            last_checks += 1
            r, remainder = divmod(t + d_squared, k)
            if remainder == 0 and r >= primes[i]:
                raise ArithmeticError(f"Integer completion needs verification: d={d}, f={t // u}, r={r}")
            return

        if mass + sums[i + left] - sums[i] < target:
            return
        gap = target - mass - (sums[i + left - 1] - sums[i])
        if gap > 0:
            # Bound the largest remaining prime, then the second largest, etc.
            vmax = scale // gap
            for rank in range(2, left + 1):
                gap = target - mass - (sums[i + left - rank] - sums[i])
                vmax *= (rank * scale) // gap
            if vmax < t and d_squared * pow(k, -1, t) % t > vmax:
                product_prunes += 1
                return

        while primes[i] <= second_limit and mass + sums[i + left] - sums[i] >= target:
            p = primes[i]
            next_k = k * p - t
            if next_k > 0:
                visit(i + 1, left - 1, mass + scale // p, next_k, t * p)
            i += 1

    visit(0, size, 0, d, u)
    return product_prunes, last_checks


def partner_exclusion(d, u, h58):
    first = tuple(islice(eligible_primes(d, u), 56))
    lower = Fraction(d, u) * (1 - Fraction(d, prod(first)))
    if reciprocal_sum(first) < lower:
        return {"excluded_by": "reciprocal sum"}
    gap = lower + Fraction(u, d) - h58
    assert gap > 0
    second_limit = 2 // gap
    prunes, checks = check_partners(d, u, lower, second_limit)
    return {"excluded_by": "partner equation", "second_largest_bound": second_limit,
            "product_prunes": prunes, "last_checks": checks}


def progressions():
    required = check_size_61_bounds()
    h58 = reciprocal_sum(islice(filter(is_prime, count(2)), 58))
    for triple in combinations(required[1:], 3):
        core = (2, *triple)
        d = prod(core)
        u = sum(d // p for p in core)
        other = tuple(r for r in required if r not in core)
        modulus = prod(other)
        if gcd(u, modulus) != 1:
            continue
        residue = -d * pow(u, -1, modulus) % modulus
        derivative = sum(modulus // r for r in other)
        cofactor_residue = -d * d * pow(u * derivative, -1, modulus) % modulus
        square = modulus**2
        lifted = (modulus * cofactor_residue - d) * pow(u, -1, square) % square
        tail_mod_8, _ = tail_class(core, 56)
        combined = lifted + square * ((tail_mod_8 - lifted) * pow(square, -1, 8) % 8)
        row = {"core": core, "residue": str(residue), "modulus": str(modulus),
               "residue_mod_modulus_squared": str(lifted),
               "residue_mod_8": tail_mod_8, "residue_mod_8_times_modulus_squared": str(combined)}
        row.update(partner_exclusion(d, u, h58))
        yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, help="write one JSON record per progression")
    args = parser.parse_args()
    rows = list(progressions())
    mass = sum(row["excluded_by"] == "reciprocal sum" for row in rows)
    assert len(rows) == 335 and mass == 307
    if args.ledger:
        with args.ledger.open("w", encoding="utf-8", newline="\n") as output:
            for row in rows:
                print(json.dumps(row), file=output)
    print(f"{mass} progressions excluded by the reciprocal-sum bound.")
    print(f"{len(rows) - mass} excluded by the exact partner equation.")
    print(f"0 of {len(rows)} progressions remain.")


if __name__ == "__main__":
    main()

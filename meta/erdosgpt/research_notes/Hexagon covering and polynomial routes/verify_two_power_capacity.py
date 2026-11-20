"""Exact weighted-capacity obstruction for an existing prime palette; no search."""

import json
import math
import time
from fractions import Fraction
from pathlib import Path


def prime_by_trial_division(n):
    if n < 2 or n % 2 == 0:
        return n == 2
    if n % 3 == 0:
        return n == 3
    limit = math.isqrt(n)
    divisor = 5
    while divisor <= limit:
        if n % divisor == 0 or n % (divisor + 2) == 0:
            return False
        divisor += 6
    return True


def powers(q):
    values = []
    value = 1
    while value not in values:
        values.append(value)
        value = 2 * value % q
    if value != 1:
        raise ValueError("noncyclic power table")
    return values


started = time.monotonic()
self_cases = 0
for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
    h = powers(q)
    d = len(h)
    t = sum((1 - x) % q in h for x in h)
    capacities = []
    for residue in range(q):
        pair_hits = sum((x + y) % q == residue for x in h for y in h)
        loop_hits = sum(2 * x % q == residue for x in h)
        capacities.append(Fraction(pair_hits, d * d) + Fraction(loop_hits, d))
        self_cases += 1
    if max(capacities) != Fraction(1, d) + Fraction(t, d * d):
        raise ValueError("weighted-capacity self-check")

folder = Path(__file__).parent
source = folder.parents[1] / "erdos9-cover-128-2.json"
saved = json.loads(source.read_text(encoding="utf-8"))
factorization = {int(p): exponent for p, exponent in saved["factorization"].items()}
if math.prod(p ** exponent for p, exponent in factorization.items()) != 2 ** 128 - 1:
    raise ValueError("factorization product")
records = []
bound = Fraction(0)
diagonal_capacity = Fraction(0)
cache = {}


def capacity_data(q):
    if q not in cache:
        if not prime_by_trial_division(q):
            raise ValueError(f"nonprime factor {q}")
        h = set(powers(q))
        counts = {}
        for x in h:
            for y in h:
                residue = (x + y) % q
                counts[residue] = counts.get(residue, 0) + 1
        cache[q] = (len(h), counts.get(1, 0),
                    max((hits for r, hits in counts.items() if r not in h), default=0))
    return cache[q]


for q in sorted(factorization):
    d, t, off_h = capacity_data(q)
    if 128 % d or d != int(saved["orders"][str(q)]):
        raise ValueError("multiplicative order")
    capacity = Fraction(1, d) + Fraction(t, d * d)
    bound += capacity
    diagonal_capacity += Fraction(1, d)
    records.append({"prime": q, "prime_by_trial_division": True,
                    "order": d, "loop_coset_pair_count": t,
                    "largest_off_H_pair_count": off_h,
                    "weighted_capacity": str(capacity)})
if not bound < 2:
    raise ValueError("this palette does not pass the analytic obstruction")


def refined_bound(primes):
    choices = []
    breakpoints = {Fraction(0), Fraction(1)}
    for q in primes:
        d, t, off_h = capacity_data(q)
        alpha, beta, delta = Fraction(t, d * d), Fraction(off_h, d * d), Fraction(1, d)
        choices.append((alpha, beta, delta))
        crossing = (beta - alpha) / (delta - alpha + beta)
        if 0 <= crossing <= 1:
            breakpoints.add(crossing)
    def value(weight):
        return sum(max(weight * delta + (1 - weight) * alpha, (1 - weight) * beta)
                   for alpha, beta, delta in choices)
    optimum = min((value(weight), weight) for weight in breakpoints)
    return {"prime_count": len(primes), "diagonal_weight": str(optimum[1]),
            "uniform_pair_weight": str(1 - optimum[1]),
            "exact_minimum_capacity": str(optimum[0]),
            "rigorous_palette_exclusion": optimum[0] < 1,
            "breakpoint_count": len(breakpoints),
            "all_breakpoints": [{"weight": str(w), "capacity": str(value(w))}
                                for w in sorted(breakpoints)]}


small_palette_path = source.with_name("erdos9-palette-61.json")
small_palette = json.loads(small_palette_path.read_text(encoding="utf-8"))["primes"]
if set(small_palette) != {n for n in range(3, 62) if prime_by_trial_division(n)}:
    raise ValueError("small-prime palette contents")
refinements = {"all_prime_orders_dividing_128": refined_bound(sorted(factorization)),
               "all_odd_primes_at_most_61": refined_bound(small_palette)}
result = {"full_solution": False, "verified": True,
          "method": "Uniform-pair plus uniform-diagonal capacity; no solver/search rerun.",
          "small_prime_residue_self_checks": self_cases,
          "prime_factorization_product_verified": True,
          "palette": records, "diagonal_capacity_sum": str(diagonal_capacity),
          "weighted_capacity_sum": str(bound), "required_for_full_cover": "at least 2",
          "strict_deficit": str(2 - bound),
          "rational_weight_refinements": refinements,
          "scope": "No residue assignment using primes with ord_q(2) dividing 128 is a full pair cover. Other palettes and Erdos9 remain unresolved.",
          "elapsed_seconds": time.monotonic() - started}
(folder / "two_power_capacity_checks.json").write_text(
    json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result), flush=True)

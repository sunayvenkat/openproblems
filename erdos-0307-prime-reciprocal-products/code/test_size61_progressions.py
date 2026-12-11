"""Independent verification of the recorded progressions and short-side exclusions."""

import json
import unittest
from fractions import Fraction
from itertools import accumulate, combinations
from math import gcd, isqrt, prod
from pathlib import Path


def prime_table(limit):
    sieve = [True] * (limit + 1)
    for p in range(2, limit + 1):
        if sieve[p]:
            for n in range(p * p, limit + 1, p):
                sieve[n] = False
    return [p for p in range(2, limit + 1) if sieve[p]]


def mass(primes):
    return sum(Fraction(1, p) for p in primes)


def audit_partner(d, u, primes, size=56):
    allowed = [p for p in primes if gcd(p, d * u) == 1]
    lower = Fraction(d, u) * (1 - Fraction(d, 2**size))
    if mass(allowed[:size]) < lower:
        return "reciprocal sum"
    assert allowed[-size] > 1600

    # Round each reciprocal up and the required sum down, allowing extra branches.
    scale = 2**52
    sums = [0]
    for p in allowed:
        sums.append(sums[-1] + (scale + p - 1) // p)
    target = lower.numerator * scale // lower.denominator
    split = 10000

    def visit(i, left, used, f, derivative, large):
        if left == 1:
            denominator = d * f - u * derivative
            if denominator > 0:
                r, rem = divmod(d * d + u * f, denominator)
                if rem == 0 and r >= allowed[i] and (r > split) == large:
                    raise AssertionError(f"Possible integer completion for d={d}, f={f}, r={r}")
            return
        if large:
            maximum = sums[i + left - 1] - sums[i] + (scale + split - 1) // split
        else:
            maximum = sums[i + left] - sums[i]
            upper_product = split * 1600**(left - 1)
            if upper_product < f and (-d * d * pow(u * derivative, -1, f)) % f > upper_product:
                return
        if used + maximum < target or d * f <= u * derivative or allowed[i] > 1600:
            return
        p = allowed[i]
        visit(i + 1, left - 1, used + sums[i + 1] - sums[i], f * p, derivative * p + f, large)
        visit(i + 1, left, used, f, derivative, large)

    for large in (False, True):
        visit(0, size, 0, 1, 0, large)
    return "partner equation"


class Size61ProgressionsTests(unittest.TestCase):
    def test_penultimate_interval(self):
        from size61_seven import penultimate_interval

        split = 1601
        for k, t, square in [(5, 1, 25), (81, 2, 41**2), (1, 1, split - 2),
                             (1, 2000, 25), (19, 31, 10**18)]:
            for large in (False, True):
                first, last = penultimate_interval(k, t, square, split, large)
                for z in range(1, 1601):
                    numerator, denominator = t * z + square, k * z - t
                    allowed = (denominator > 0 and numerator >= z * denominator
                               and (numerator > split * denominator) == large)
                    self.assertEqual(first <= z <= last, allowed)

    def test_short_side_cores(self):
        primes = prime_table(3100)
        for total, size, fixed, minimum, pool, expected in [
            (61, 53, (), Fraction(926, 1000) - Fraction(1, 10**8), primes[1:], (10, 4)),
            (62, 54, (), Fraction(9074, 10000) - Fraction(1, 10**8), primes[1:], (67, 23)),
            (61, 54, (2, 5), Fraction(926, 1000) - Fraction(1, 10**9),
             [p for p in primes if 7 <= p <= 1600], (42187, 24249)),
        ]:
            prefix = [0, *accumulate(Fraction(1, p) for p in pool)]
            forced = prod(p for p in primes[:total] if mass(primes[:total + 1]) - Fraction(1, p) <= 2)
            missing = total - size - len(fixed) - 1
            if total == 61:
                self.assertLess(mass(primes[:58]) + Fraction(2, 1600) + Fraction(1, 10**8), 2)

            # Select primes in decreasing order. The smallest available entries maximize the rest.
            def cores(stop, left, used, d):
                if left == 0:
                    yield d, used.numerator
                    return
                for i in range(left - 1, stop):
                    new_mass = used + Fraction(1, pool[i])
                    if new_mass + prefix[left - 1] < minimum:
                        break
                    yield from cores(i, left - 1, new_mass, d * pool[i])

            total_cores = blocked = 0
            for d, u in cores(len(pool), missing, Fraction(mass(fixed)), prod(fixed)):
                total_cores += 1
                if gcd(u, forced) > 1:
                    blocked += 1
                    continue
                if total == 62:
                    allowed = [p for p in primes if gcd(p, d * u) == 1]
                    lower = Fraction(d, u) * (1 - Fraction(d, 2**size))
                    if mass(allowed[:size]) >= lower:
                        self.assertGreater(lower - mass(allowed[:size - 2]), Fraction(2, 1600))
                self.assertIn(audit_partner(d, u, primes, size), ("reciprocal sum", "partner equation"))
            self.assertEqual((total_cores, blocked), expected)

    def test_partner_subset_threshold(self):
        from size61_large_fourth import bounded_partners

        primes = (2, 3, 5, 7)
        threshold = Fraction(8, 15)
        self.assertEqual(list(bounded_partners(primes, 2, threshold)),
                         [(6, 5), (10, 7), (14, 9), (15, 8)])
        self.assertEqual(list(bounded_partners(primes, 0, threshold)), [])

    def test_saved_cases(self):
        path = Path(__file__).resolve().parents[1] / "results" / "size61-progressions.jsonl"
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        by_core = {tuple(row["core"]): row for row in rows}
        self.assertEqual(len(rows), 335)
        self.assertEqual(len(by_core), len(rows))
        primes = prime_table(3000)
        required = [p for p in primes if p <= 73]
        self.assertGreater(2**56 - 73**4, 10**9 * 4 * 73**3)
        self.assertLess(mass(primes[:58]) + Fraction(2, 1600) + Fraction(1, 10**9), 2)
        for triple in combinations(required[1:], 3):
            core = (2, *triple)
            d, u = prod(core), mass(core).numerator
            other = [r for r in required if r not in core]
            if any(u % r == 0 for r in other):
                self.assertNotIn(core, by_core)
                continue
            with self.subTest(core=core):
                row = by_core.pop(core)
                self.assertEqual(len(other), 17)
                residue, lifted, modulus = 0, 0, 1
                for r in other:
                    local = next(z for z in range(r) if (u * z + d) % r == 0)
                    step = (local - residue) * pow(modulus, -1, r) % r
                    residue += step * modulus
                    local_square = -(u * d + r * d * d) * pow(u * u, -1, r * r) % (r * r)
                    lift_step = (local_square - lifted) * pow(modulus**2, -1, r * r) % (r * r)
                    lifted += lift_step * modulus**2
                    modulus *= r
                self.assertEqual((int(row["residue"]), int(row["modulus"])), (residue, modulus))
                self.assertEqual(int(row["residue_mod_modulus_squared"]), lifted)
                self.assertEqual(lifted % modulus, residue)
                combined = int(row["residue_mod_8_times_modulus_squared"])
                self.assertTrue(0 <= combined < 8 * modulus**2)
                self.assertEqual(combined % modulus**2, lifted)
                self.assertEqual(combined % 8, row["residue_mod_8"])
                self.assertEqual((combined + sum(triple)) % 8, 2)
                self.assertEqual(gcd(u * modulus**2, u * lifted + d), modulus)
                self.assertGreater(modulus, u)
                self.assertEqual(row["excluded_by"], audit_partner(d, u, primes))
        self.assertFalse(by_core)

    def test_fourth_prime_through_1600(self):
        primes = prime_table(3000)
        for t, expected in [(5, (124, 18, 88)), (7, (143, 14, 73)), (11, (151, 64, 15))]:
            blocked = bounded = searched = 0
            for y in (p for p in primes if 73 < p <= 1600):
                core = (2, 3, t, y)
                d = prod(core)
                u = sum(d // p for p in core)
                if any(u % p == 0 for p in primes[:21] if p not in core):
                    blocked += 1
                elif audit_partner(d, u, primes) == "reciprocal sum":
                    bounded += 1
                else:
                    searched += 1
            self.assertEqual((blocked, bounded, searched), expected)

    def test_two_unbounded_primes(self):
        primes = prime_table(1600)
        scale = 10**14
        sums = [0, *accumulate((scale + p - 1) // p for p in primes)]
        extra = Fraction(1, 1600) + Fraction(1, 10**9)
        threshold = (2 - extra) * scale
        target = threshold.numerator // threshold.denominator
        triples = [(6 * t, 5 * t + 6, mass((2, 3, t)) + extra) for t in (5, 7, 11)]
        counts = [0, 0, 0]

        # Enumerate the combined 59-prime support, independently of its partition.
        def visit(i, left, used, product, derivative):
            if left == 0:
                for j, (b, a, maximum) in enumerate(triples):
                    if product % b:
                        continue
                    e = product // b
                    v = (derivative - a * e) // b
                    if v * maximum.numerator < e * maximum.denominator:
                        continue
                    counts[j] += 1
                    h = b * e - a * v
                    delta = h * h - 4 * b**3 * v
                    if h > 0 and delta >= 0:
                        self.assertNotEqual(isqrt(delta)**2, delta)
                return
            if i + left > len(primes) or used + sums[i + left] - sums[i] < target:
                return
            p = primes[i]
            visit(i + 1, left - 1, used + sums[i + 1] - sums[i],
                  p * product, p * derivative + product)
            visit(i + 1, left, used, product, derivative)

        visit(0, 59, 0, 1, 0)
        self.assertEqual(counts, [10936, 62276, 0])

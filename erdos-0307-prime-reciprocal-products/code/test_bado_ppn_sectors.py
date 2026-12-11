"""Verify the two sector exclusions with fixed prefix lengths and mass gaps."""

import csv
import unittest
from fractions import Fraction
from itertools import accumulate
from math import prod
from pathlib import Path

from bado_42_66 import approximation_gap, pair_products
from test_size61_progressions import mass, prime_table


class BadoSectorTests(unittest.TestCase):
    def test_replacement_search_detects_integral_pairs(self):
        from size69_replacements import check_pair

        with self.assertRaisesRegex(ArithmeticError, "Integral tails 2, 7"):
            check_pair(3, 1, 41, 1, 2)
        with self.assertRaisesRegex(ArithmeticError, "Integral tails 3, 7"):
            check_pair(2, 1, 41, 1, 2)

    def test_inner_prime_product_cap(self):
        from odd_inner_prefix import product_below

        primes = (7, 11, 13, 17)
        product = prod(primes)
        deficit = sum(Fraction(1, p) for p in primes) + Fraction(1, 5 * product)
        self.assertFalse(product_below(deficit, len(primes), 7, 7, product))
        self.assertTrue(product_below(deficit, len(primes), 7, 7, 10**100))

    def audit(self, d, size, third, limit, stop_finite):
        u = d - 1
        primes = [p for p in prime_table(4000) if (d * u) % p]
        scale = 2**55
        sums = [0, *accumulate((scale + p - 1) // p for p in primes)]
        lower = Fraction(d, u) * (1 - Fraction(d, 3**size))
        self.assertLess(mass(primes[:size - 3]) + Fraction(3, third), lower)

        def check(large):
            threshold = lower - Fraction(1, limit) if large else lower
            target = scale * threshold.numerator // threshold.denominator
            gap = Fraction(d, u) - threshold
            remaining_product_bound = limit**2 * third**(stop_finite - 2)
            stop = 1 if large else stop_finite

            def visit(i, slots, used, f, derivative):
                if slots == stop:
                    k = d * f - u * derivative
                    if k <= 0:
                        return 0
                    if large:
                        t = u * f
                        y = max(primes[i], t // k + 1)
                        self.assertGreater((k * y - t) * gap.denominator, gap.numerator * t * y)
                    else:
                        residue = (-d**2 * pow(u * derivative, -1, f)) % f
                        self.assertGreater(residue, remaining_product_bound)
                    return 1
                if primes[i] > third or used + sums[i + slots] - sums[i] < target:
                    return 0
                p = primes[i]
                with_p = visit(i + 1, slots - 1, used + sums[i + 1] - sums[i],
                               p * f, p * derivative + f)
                return with_p + visit(i + 1, slots, used, f, derivative)

            return visit(0, size - 1 if large else size, 0, 1, 0)

        return check(False), check(True)

    def test_42(self):
        self.assertEqual(self.audit(42, 64, 1226, 2**44, 16), (1136, 1398934))

    def test_2214502422(self):
        self.assertEqual(self.audit(2214502422, 72, 1956, 2**61, 18), (3406, 53741757))

    def test_recorded_partner_bounds(self):
        from bado_partner_counts import recorded_cores

        path = Path(__file__).resolve().parents[1] / "results" / "core-partner-bounds.csv"
        primes = prime_table(6000)
        with path.open(newline="") as source:
            table = csv.reader(source)
            next(table)
            rows = [tuple(map(int, row)) for row in table]
        self.assertEqual([row[:4] for row in rows], sorted(recorded_cores()))
        for a, b, c, last, size, lower in rows:
            core = (a, b, c, last)
            d = prod(core)
            u = sum(d // p for p in core)
            eligible = [p for p in primes if (d * u) % p]
            self.assertGreater(len(eligible), size)
            self.assertLess(mass(eligible[:size - 2]), Fraction(d, u) - Fraction(1, 2**70))
            self.assertGreater(mass(eligible[:size]), Fraction(d, u))
            self.assertEqual(lower, max(60, size + 2))

    def test_partner_count_search_recovers_integer_completions(self):
        from bado_partner_counts import exclude_count

        for core, partner, cutoff, message in [
            ((5,), (2, 3), 5, "e=6"),
            ((41,), (2, 3, 7), 5, "prefix=6, p=7"),
            ((3, 11, 331), (2, 5, 1559), 5, "prefix=2, product=7795"),
            ((47057,), (2, 3, 11, 23, 31), 17, "prefix=66, product=713"),
        ]:
            d = prod(core)
            u = sum(d // p for p in core)
            e = prod(partner)
            self.assertEqual(u * sum(e // p for p in partner), d * (e - d))
            primes = [p for p in prime_table(500) if (d * u) % p]
            scale = 2**48
            sums = [0, *accumulate((scale + p - 1) // p for p in primes)]
            with self.subTest(core=core), self.assertRaisesRegex(ArithmeticError, message):
                exclude_count(d, u, primes, sums, scale, int(scale * mass(partner)),
                              len(partner), cutoff)

    def test_three_prime_product_bound(self):
        from bado_omitted_primes import three_prime_cap

        scale = 2**400
        for tail in ((2, 3, 7), (13, 17, 19), (193, 433, 6203), (11, 31, 4099)):
            v = prod(tail)
            deficit = mass(tail) + Fraction(1, 2**100 * v)
            low = int(scale * deficit)
            with self.subTest(tail=tail):
                self.assertGreaterEqual(three_prime_cap(low, low + 1, scale, tail[0]), v)

    def test_congruence_box_exclusion(self):
        from bado_progression_mass import excludes_box

        residues = {(-7*x + 12*y - 5) % 31 for x in range(-1, 3) for y in (3, 4)}
        excluded = {z for z in range(31) if excludes_box(
            31, -7, 12, -5, ((-1, 2), (3, 4), (z, z)),
        )}
        self.assertTrue(excluded)
        self.assertTrue(excluded.isdisjoint(residues))

    def test_four_prime_product_bound(self):
        from bado_four_final_primes import SCALE, four_prime_cap

        for tail in ((3, 5, 7, 11), (23, 29, 31, 37), (11, 31, 4099, 65537)):
            v = prod(tail)
            deficit = mass(tail) + Fraction(1, 2**100 * v)
            low = int(SCALE * deficit)
            with self.subTest(tail=tail):
                self.assertGreaterEqual(four_prime_cap(low, low + 1, tail[0]), v)

    def test_unrestricted_largest_prime_bound_on_relaxed_solutions(self):
        for core, partner in [
            ((5,), (2, 3)), ((41,), (2, 3, 7)), ((3, 11, 331), (2, 5, 1559)),
            ((47057,), (2, 3, 11, 23, 31)),
        ]:
            d, e = prod(core), prod(partner)
            u = sum(d // p for p in core)
            self.assertEqual((d + u, sum(e // p for p in partner)), (e, d))  # x=1
            k, t = d, u
            for i, p in enumerate(partner):
                g, r = prod(partner[i:-1]), partner[-1]
                self.assertEqual((g * r - d * d * pow(k, -1, t)) % t, 0)
                if t > g:
                    delta, b = approximation_gap(k, t, g)
                    self.assertGreater(delta, 0)
                    self.assertLessEqual(r, (t + d * d) * b // delta)
                if i == len(partner) - 2:
                    self.assertIn((p * r, p + r), pair_products(k, t, d * d, p))
                    self.assertEqual(list(pair_products(k, t, d * d, r + 1)), [])
                k, t = p * k - t, p * t

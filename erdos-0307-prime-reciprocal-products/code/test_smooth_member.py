import unittest
from fractions import Fraction
from itertools import combinations
from math import prod

from smooth_member import inspect_partner, matching_members, search, subset_sums
from test_size61_progressions import prime_table


class SmoothMemberTests(unittest.TestCase):
    def test_modular_search_against_direct_prime_subsets(self):
        middle = (13, 17, 19, 23, 29, 31, 37, 41)
        lefts = [(7,), (11,), (7, 11)]
        halves = [subset_sums(half, prod(middle)) for half in (middle[::2], middle[1::2])]
        for right in ((), (2,), (2, 3), (5,)):
            for height in (1, 90000, 10**20):
                expected = []
                for left in lefts:
                    for k in range(len(middle) + 1):
                        for tail in combinations(middle, k):
                            ps = left + tail
                            m = prod(ps)
                            n = sum(m // p for p in ps)
                            if m > height and all((n - q * m) % (q * q) == 0 for q in right):
                                expected.append((m, n))
                with self.subTest(right=right, height=height):
                    found = matching_members(middle, halves, right, lefts, height)
                    self.assertCountEqual(((m, n) for m, n, _ in found), expected)
                    if height == 1:
                        self.assertTrue(expected)

    def test_reverse_filter_accepts_actual_derivatives(self):
        known = (2, 3, 5, 7, 11, 13, 17)
        probe = prod(known)
        derivative = sum(probe // p for p in known)
        for factors in [(31,), (2, 3, 5), (2, 3, 19, 101), (19, 23, 29)]:
            n = prod(factors)
            m = sum(n // p for p in factors)
            cache = {}
            args = (n, probe, derivative, known, 0, len(factors), 0, cache)
            self.assertTrue(inspect_partner(m, *args))
            self.assertFalse(inspect_partner((m + 1) * n, *args))
        self.assertFalse(inspect_partner(30, 31, 31, 1, (31,), 0, 0, 0, {}))

    def test_bounded_search_with_nonempty_intermediate_results(self):
        self.assertEqual(search(167), (92, 3, 0))

    def test_direct_removal_of_primes_through_173(self):
        primes = prime_table(173)
        trial = prime_table(997)
        outside = [p for p in prime_table(1500) if p > 997]
        floor = 10**61

        def check_partner(m, n):
            g, dg, t = 1, 0, n
            for p in trial:
                if t % p == 0:
                    t //= p
                    if t % p == 0:
                        return
                    g, dg = g * p, dg * p + g
            if (m - dg * t) % g:
                return
            outside_product, mass = 1, Fraction(dg, g)
            for p in outside:
                if outside_product * p > t:
                    break
                outside_product *= p
                mass += Fraction(1, p)
            else:
                self.fail("outside prime table is too short")
            self.assertLess(mass, Fraction(m, n))

        def visit(start, m, n):
            if n > floor:
                check_partner(m, n)
            visited = 1
            for i in range(start, len(primes)):
                p = primes[i]
                smaller = m // p
                if smaller <= floor:
                    break
                visited += visit(i + 1, smaller, (n - smaller) // p)
            return visited

        whole = prod(primes)
        self.assertEqual(visit(0, whole, sum(whole // p for p in primes)), 174207)

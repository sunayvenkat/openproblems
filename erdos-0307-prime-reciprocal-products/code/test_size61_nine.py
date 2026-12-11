import unittest
from fractions import Fraction
from itertools import combinations
from math import gcd, prod
from pathlib import Path
from tempfile import TemporaryDirectory

from size61_nine import bounds, small_eighth
from size61_nine_large_tails import mass_table, mass_windows, permits_integer_tail
from size61_nine_opposite import farey_successor, nearest_large_root, verify_rows
from test_size61_progressions import prime_table


class NinePrimeSearchTests(unittest.TestCase):
    def test_consecutive_bounded_fractions(self):
        for bound in (1,7,23):
            values=sorted({Fraction(a,b) for b in range(1,bound+1) for a in range(2*b+1)})
            self.assertEqual([farey_successor(x,bound) for x in values[:-1]],values[1:])

    def test_residual_file_divisions_visit_each_row_once(self):
        data=b"| | 311 313\r\n| | 317\n| | 331 337"
        baseline=set(prime_table(300)[:59])
        with TemporaryDirectory() as folder:
            path=Path(folder)/"residuals.txt"
            path.write_bytes(data)
            for i in range(len(data)+1):
                results=[verify_rows(path,a,b,baseline,2**88,False,88)
                         for a,b in ((0,i),(i,len(data)))]
                self.assertEqual(sum(count for count,_ in results),5)
                self.assertFalse(any(found for _,found in results))

    def test_recovers_either_orientation_of_a_core_fraction(self):
        d = 102
        for u in (97, 107):
            product = d*d + 10**40*u*d
            slope, rem = divmod(product*(u*u+d*d) - d**4, u*d)
            self.assertEqual(rem, 0)
            expected = max(Fraction(u, d), Fraction(d, u))
            self.assertEqual(nearest_large_root(product, slope, 10**5), expected)

    def test_bounded_partner_recursion(self):
        primes = prime_table(2399)
        limits = bounds(primes)
        stats = small_eighth(primes, limits, cutoff=47)
        admissible = fixed_divisor = 0
        for other in combinations([p for p in primes if 3 <= p <= 47], 7):
            s = Fraction(1, 2) + sum(Fraction(1, p) for p in other)
            if limits[0] <= s < limits[1]:
                admissible += 1
                fixed_divisor += gcd(s.numerator, prod(primes[:27])) > 1
        self.assertEqual((stats["mass interval"], stats["forced divisor"]), (admissible, fixed_divisor))
        self.assertEqual((stats["in-range residue"], stats["last prime"]), (19, 1))

    def test_subset_index(self):
        weights = [60, 40, 24, 17, 10, 9, 7]
        for k in range(1, len(weights)+1):
            for low in range(58, 170, 13):
                expected = []
                for subset in combinations(range(len(weights)), k):
                    weight = sum(weights[i] for i in subset)
                    if 0 in subset and low <= weight <= low+11:
                        expected.append((weight << len(weights)) | sum(1 << i for i in subset))
                self.assertEqual(mass_table(weights, k, low, low+11), sorted(expected))

    def test_mass_windows_cover_rounding_in_both_directions(self):
        scale, epsilon = 2048, Fraction(1, 80)
        for d, derivative in ((30, 55), (100, 199), (30, 60), (30, 61)):
            total = Fraction(derivative, d)
            intervals = mass_windows(d, derivative, scale, epsilon)
            for weight in range(scale//2, 2*scale):
                s = Fraction(weight, scale)
                if 0 <= 1 - s*(total-s) <= epsilon:
                    for loss in (0, 7):
                        self.assertTrue(any(lo <= weight-loss <= hi for lo, hi in intervals))

    def test_integer_reciprocal_filter(self):
        scale = 100_003
        passed = 0
        for v in range(90_000, 111_000, 431):
            for total in range(2*scale-300, 2*scale+300, 19):
                center = Fraction((v-scale)**2 - (total-2*scale)*v, scale*v)
                allowed = permits_integer_tail(v, total, scale)
                if any(abs(Fraction(1, y)-center) <= Fraction(8, scale)
                       for y in (101, 251, 569, 997, 5003)):
                    self.assertTrue(allowed)
                    passed += 1
        self.assertGreater(passed, 0)
        self.assertFalse(permits_integer_tail(scale, 2*scale-1980, scale))

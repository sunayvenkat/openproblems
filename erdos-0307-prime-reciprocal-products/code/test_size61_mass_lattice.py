import unittest
from fractions import Fraction
from itertools import combinations, product
from math import prod

from check_witness import is_prime
from size61_mass_lattice import CUTOFF, mass_partitions, same_tails, subset_sums
from size61_tail_ratio import bounded_ordinary, ordinary_lower


class MassLatticeTests(unittest.TestCase):
    def test_ordinary_product_lower_bound(self):
        pool = (2,3,5,7,11,13,17,19,23)
        for primes in combinations(pool,5):
            if sum(Fraction(1,p) for p in primes)<Fraction(21,20):
                for length in (1,2,3):
                    self.assertLessEqual(ordinary_lower(primes[:length],5),prod(primes))
        self.assertIsNone(ordinary_lower((2,3,5,7),5))

    def test_bounded_ordinary_products(self):
        primes = (2, 3, 5, 7, 11, 13, 17)
        for count in (3, 4, 5):
            for cap in (2*3*17, 3*5*7*11, prod(primes)):
                expected = []
                for factors in combinations(primes, count):
                    a = prod(factors)
                    da = sum(a//p for p in factors)
                    if (2 in factors) == bool(count % 2) and a <= cap and 20*da < 21*a:
                        expected.append((a, da))
                self.assertCountEqual(bounded_ordinary(primes, count, cap), expected)

    def test_planted_partition_on_59_primes(self):
        primes = [p for p in range(2,278) if is_prime(p)]
        d = prod(primes)
        bits = tuple(int(i%5 in (0,2)) for i in range(len(primes)))
        total = sum(d//p for p,b in zip(primes,bits) if b)
        self.assertEqual(mass_partitions(d,primes,total,total,8*CUTOFF)[2],[bits])

    def test_planted_two_tail_divisions(self):
        self.assertEqual(same_tails(6,5,859,858),(11,13))
        self.assertIsNone(same_tails(6,5,859,857))

    def test_closed_intervals_against_all_subsets(self):
        for weights in ((7,), (3,3,5,11,21), (41,79,163,281,491,521,733,947),
                        tuple((10**46+3)//p for p in (2,3,5,7,11,13,17,19))):
            values = {bits:sum(b*w for b,w in zip(bits,weights))
                      for bits in product((0,1),repeat=len(weights))}
            planted = sum(weights[::2])
            for lo,hi in ((0,0),(planted,planted),(planted-3,planted+4),
                          (sum(weights),sum(weights)),(planted+1,planted)):
                with self.subTest(weights=weights,low=lo,high=hi):
                    found,_ = subset_sums(weights,lo,hi)
                    self.assertCountEqual(found,[bits for bits,s in values.items() if lo<=s<=hi])

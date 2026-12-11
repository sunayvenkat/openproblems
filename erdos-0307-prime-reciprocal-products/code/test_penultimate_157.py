import unittest
from fractions import Fraction

from penultimate_157 import compatible_primes, lower_fractions
from penultimate_partner_prime import tail_residue
from size61_height import opposite_tails


class PenultimateTests(unittest.TestCase):
    def test_farey_strip_against_every_denominator(self):
        for cap in (1, 5, 13, 25):
            for target in (Fraction(0), Fraction(1), Fraction(7, 10), Fraction(13, 4), Fraction(6, 157)):
                for width in (Fraction(1, 100), Fraction(1, 5), Fraction(2)):
                    direct = {Fraction(b, w) for w in range(1, cap+1) for b in range(4*w)
                              if target-width < Fraction(b, w) < target}
                    found = [Fraction(b, w) for b, w in lower_fractions(target, cap, width)]
                    self.assertEqual(found, sorted(direct, reverse=True))

    def test_partitioned_congruences_against_every_integer(self):
        rows = [(p, (37 if p < 13 else 127) % (p*p)) for p in (2, 5, 7, 11, 13, 17)]
        direct = {q for q in range(1, 3001, 9)
                  if sum(q % (p*p) == residue for p, residue in rows) >= 3}
        self.assertIn(37, direct)
        self.assertEqual(compatible_primes(3, 1, rows, 3, 2, 2, 1, 3000), direct)

    def test_actual_relaxed_pair_in_both_ranges(self):
        # Cambie's pair admits 1 in the list with product Fq.
        f, df, a, da = 33, 47, 2, 1
        q, x = 331, 1559
        self.assertEqual(q % 100, tail_residue(10, 7, f, df))
        target = Fraction(f, df) - Fraction(da, a)
        width = (1+Fraction(f, df)**2)/100
        self.assertIn((1, 5), lower_fractions(target, 24, width))
        self.assertEqual(opposite_tails(10, 7, f, df), (x, q))
        self.assertEqual(10*x, f+df*q)
        self.assertEqual(f*q, 10+7*x)

import unittest
from collections import Counter
from math import prod

from bado_reconstruct_partner import check_height, reference_residue
from partner_prime_defects import initial_candidates, recovered_defect, signature_minima
from test_size61_progressions import prime_table


class PartnerPrimeDefectsTests(unittest.TestCase):
    def test_unknown_defect_shares_a_prime_with_the_missing_part(self):
        # F includes 2 and omits 5. The reduced denominator is 5*5².
        factors = (2, 3, 7, 47)
        value = prod(factors)
        self.assertEqual(value - sum(value//p for p in factors), 5)
        reference = (3, 5, 7, 47)
        j = prod(reference)
        c = reference_residue(1, 1, j, sum(j//p for p in reference), 1)
        self.assertEqual(recovered_defect(1, j, c, 2000, 5), (1974, 5))
        self.assertIn((1974, 5), list(initial_candidates(1, j, c, 1974, 1)))

    def test_bounded_search_against_direct_enumeration(self):
        primes = prime_table(2010)
        expected = set()
        for value in range(6, 2001, 6):
            factors = [p for p in primes if value % p == 0]
            if prod(factors) == value and len(factors) >= 4 and len(factors) % 2 == 0:
                h = value - sum(value//p for p in factors)
                if 1 <= h <= 8:
                    expected.add((value, h))
        self.assertEqual(expected, {(1806, 1), (1974, 5)})
        found = set()

        def inspect(j, c, divisor=False):
            candidate = recovered_defect(1, j, c, 2000, 8, divisor=divisor)
            if candidate is not None:
                found.add(candidate)

        check_height(1, 1, primes, 4, 2000, Counter(), inspect,
                     lambda f, c: inspect(f, c, True), 8, fixed_count=2)
        self.assertEqual(found, expected)

    def test_largest_character_lower_bound(self):
        core = (2, 19, 43, 73)
        d = prod(core)
        u = sum(d//p for p in core)
        fixed = prod(p for p in prime_table(73) if p not in core)
        minima = signature_minima(core, u, fixed)
        self.assertEqual(len(minima), 32)
        self.assertEqual(minima[3, False, True, False], 1693)

import unittest
from fractions import Fraction

from size61_member_gap import fractions_miss, tail_interval


class MemberGapTests(unittest.TestCase):
    def test_fraction_exclusion_against_all_denominators(self):
        decisions = set()
        for c, d in ((3, 17), (7, 41), (9, 97), (5, 55)):
            for cap in range(1, 24):
                for scale in (10, 97, 1000):
                    miss = fractions_miss(c, d, cap, scale)
                    decisions.add(miss)
                    if miss:
                        for u in range(1, cap+1):
                            residue = c*u % d
                            self.assertGreater(min(residue, d-residue)*scale, d*u)
        self.assertEqual(decisions, {False, True})
        self.assertFalse(fractions_miss(3, 17, 17, 10**30))

    def test_tail_interval_including_equality_at_upper_mass(self):
        for c, d in ((5, 21), (8, 57), (1, 5)):
            for q in range(d//c+1, 2*d//c+1):
                for scale in (1, 6, 30, 100):
                    low, high = tail_interval(d, c, q, scale)
                    values = [x for x in range(q+1, 2*d*q+1)
                              if 0 < Fraction(1,q)+Fraction(1,x)-Fraction(c,d) <= Fraction(1,scale)]
                    self.assertEqual(list(range(low, high+1)), values)
        self.assertEqual(tail_interval(5, 1, 6, 30), (15, 29))

    def test_packed_signs_and_planted_pair(self):
        from check_witness import is_prime
        from size61_tail_signs import grouped_tables, sign_tables, sign_words, signed_primes

        primes = [p for p in range(3, 278) if is_prime(p)]
        rows = sign_tables(primes)
        def direct(n):
            return sum((pow(n, (p-1)//2, p) == p-1) << j for j, p in enumerate(primes))
        self.assertEqual(list(sign_words(rows, 355, 400)), [direct(n) for n in range(355, 1155, 2)])
        small = primes[:6]
        for n in (317, 439, 10**60+7):
            grouped = sum(table[n % modulus] << offset for modulus, table, offset in grouped_tables(small))
            self.assertEqual(grouped, direct(n) & ((1 << len(small))-1))
        target = direct(317) ^ direct(439)
        qs = list(signed_primes(rows, 311, 380))
        xs = list(signed_primes(rows, 383, 443))
        self.assertIn((317, 439), [(q, x) for q, u in qs for x, v in xs if u ^ v == target])

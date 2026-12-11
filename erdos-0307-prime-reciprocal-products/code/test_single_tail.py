import unittest
from fractions import Fraction
from itertools import combinations
from math import prod

from single_tail import cubic_roots, single_tail
from size61_tail_lattice import short_roots
from test_size61_progressions import prime_table


class SingleTailTests(unittest.TestCase):
    def test_small_bases_against_both_derivatives(self):
        for primes in ((2, 3, 5), (2, 3, 7, 41), (2, 3, 5, 7, 11)):
            for minimum in (1, 2):
                expected = set()
                for n in range(1, len(primes)):
                    for left in combinations(primes, n):
                        d, e = prod(left), prod(p for p in primes if p not in left)
                        x, rem = divmod(sum(e//p for p in primes if p not in left), d)
                        if not rem and x >= minimum and d + x*sum(d//p for p in left) == e:
                            expected.add((d, x))
                for known in (0, 1, len(primes)):
                    with self.subTest(primes=primes, minimum=minimum, known=known):
                        found, _ = single_tail(primes, minimum, known_count=known, bits=2)
                        self.assertEqual(found, expected)
        self.assertEqual(single_tail((2, 3, 5), 1)[0], {(5, 1)})
        self.assertEqual(single_tail((2, 3, 7, 41), 1)[0], {(41, 1)})

    def test_cubic_congruences_recover_both_signs(self):
        primes = prime_table(71)
        d, e = prod(primes[:6]), prod(primes[6:])
        base = d*e
        derivative = sum(base//p for p in primes)
        z = base**2 * pow(derivative, -1, base)
        value = derivative + e*((z-derivative)*pow(e, -1, d**3) % d**3)
        for order in (1, 2):
            for offset in (-7, 3):
                origin = value - offset
                roots = cubic_roots(base, (z-origin) % base**3, (derivative-origin) % base,
                                    Fraction(8, d**order), d, d, (8, 6, 3), order)
                self.assertIn(offset, roots)

    def test_opposite_tails_use_the_same_integer_root_check(self):
        primes = prime_table(71)
        base, d = prod(primes), prod(primes[:6])
        derivative = sum(base//p for p in primes)
        value = (base//d)*sum(d//p for p in primes[:6])
        self.assertIn(3, short_roots(base, derivative, value-3, 8*d, d, d, (6, 4, 1)))

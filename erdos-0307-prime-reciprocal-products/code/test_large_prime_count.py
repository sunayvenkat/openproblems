import unittest
from math import gcd, prod

from bado_reconstruct_partner import reference_residue
from odd_support_bounds import product_and_derivative
from size61_height import convergents
from test_size61_progressions import prime_table


def entry_residue(d, u, f, v):
    w = reference_residue(d, u, f, v)
    entry, remainder = divmod(f*w-d, u)
    assert remainder == 0
    return entry % (f*f)


class LargePrimeCountTests(unittest.TestCase):
    def test_replacing_the_unit_needs_many_primes(self):
        d, u, e = 10_923, 4_667, 15_590
        count = 47_749
        eligible = [p for p in prime_table(582_221) if d*u*e % p]
        self.assertEqual((len(eligible), eligible[-3:]), (count + 1, [582_203, 582_209, 582_221]))
        scale = 1 << 64
        ceilings = [(scale + p - 1)//p for p in eligible]
        upper = sum(ceilings[:count-1])
        self.assertEqual(upper, 30_249_571_261_168_630_820)
        denominator = 1 + u*e
        self.assertLess(upper * denominator, scale * d*d)
        self.assertGreater(sum(scale//p for p in eligible[:count]) * u*e, scale * d*d)

        largest = denominator * scale // (d*d * scale - denominator * upper)
        cutoff = denominator * scale // (denominator * sum(ceilings) - d*d * scale)
        fixed = [p for p in eligible[:count] if p <= cutoff]
        self.assertEqual((largest, cutoff, len(fixed)), (596_286, 568_792, 46_716))
        _, derivative = product_and_derivative(fixed)
        modulus = prod(fixed[:2000])
        residue = -d*d * pow(u*e*derivative, -1, modulus) % modulus
        self.assertGreater(residue, largest**(count - len(fixed)))

    def test_reconstructed_block_in_both_directions(self):
        self.assertIn((7, 10), convergents(33, 47, 47))
        self.assertEqual(entry_residue(33, 47, 10, 7), 331 % 100)
        self.assertEqual(entry_residue(10, 7, 33, 47), 1559 % (33*33))

    def test_large_entry_search_against_every_member(self):
        height, minimum, lower_factor = 50_000, 1000, 2
        primes = prime_table(height)
        derivative = [0] * (height+1)
        largest = [0] * (height+1)
        squarefree = bytearray([1]) * (height+1)
        for p in primes:
            for value in range(p, height+1, p):
                derivative[value] += value//p
                largest[value] = p
            for value in range(p*p, height+1, p*p):
                squarefree[value] = 0
        # At most six primes fit on a side, plus the optional entry 1.
        self.assertGreater(prod(primes[:7]), height)
        self.assertGreater(minimum, 7**2 * lower_factor**4)

        expected = set()
        for e in range(2, height+1):
            m = derivative[e]
            if not squarefree[e] or not 1 < m <= height or not squarefree[m]:
                continue
            if max(largest[m], largest[e]) < minimum:
                continue
            if derivative[m] == e:
                expected.add((0, min(m, e), max(m, e)))
            if derivative[m] + m == e:
                expected.add((1, m, e))
        self.assertEqual(expected, {(1, 10923, 15590), (1, 47057, 47058)})

        found = set()
        for d in range(1, height*lower_factor//minimum+1):
            if not squarefree[d]:
                continue
            for on_source, on_opposite in ((0, 0), (1, 0), (0, 1)):
                u = derivative[d] + on_source*d
                if not u:
                    continue
                last = min(height//d, (height-d)//u)
                for f in range(lower_factor, last//lower_factor+1):
                    if not squarefree[f] or gcd(d*u, f) != 1:
                        continue
                    v = derivative[f] + on_opposite*f
                    residue = entry_residue(d, u, f, v)
                    first = max(minimum//lower_factor, largest[d]+1, lower_factor*f)
                    first += (residue-first) % (f*f)
                    for s in range(first, last+1, f*f):
                        if largest[s] != s:
                            continue
                        source, opposite = d*s, d+u*s
                        if (not squarefree[opposite] or max(s, largest[opposite]) < minimum
                                or derivative[opposite] + on_opposite*opposite != source):
                            continue
                        if on_source:
                            found.add((1, source, opposite))
                        elif on_opposite:
                            found.add((1, opposite, source))
                        else:
                            found.add((0, min(source, opposite), max(source, opposite)))
        self.assertEqual(found, expected)

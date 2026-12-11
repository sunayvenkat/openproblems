import unittest
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod

from size61_core_residue import mass_cores
from size61_prefix_interval import opposite_mass_windows, prefix_candidates


class PrefixIntervalTests(unittest.TestCase):
    def test_fourteen_prime_cores_against_direct_subsets(self):
        prefix = (2,5,7)
        pool = (31,37,41,43,47,53,59,61,67,71,73,79,83,89)
        expected = set()
        for tail in combinations(pool,11):
            primes = prefix+tail
            a = prod(primes)
            derivative = sum(a//p for p in primes)
            if 951*a < 1000*derivative < 1050*a:
                expected.add((a,derivative))
        self.assertEqual(len(expected),225)
        self.assertEqual(set(mass_cores(prefix,pool,11)),expected)

    def test_opposite_mass_windows_agree_with_direct_integer_inequality(self):
        base,cap = 30,7
        for derivative in (56,60,65):
            for cutoff in (2,11,40,100):
                windows = list(opposite_mass_windows(base,derivative,cap,cutoff))
                max_defect = (cap**2+21*base//20)//cutoff
                for m in range(2*base+1):
                    s = Fraction(m,base)
                    defect = base*(s*s-derivative*s/base+1)
                    self.assertEqual(any(low<=s<=high for low,high in windows),0<defect<=max_defect)

    def test_recovered_cores_match_direct_subsets(self):
        common = (2,3,5,7,13,17)
        for fixed,same,factors in (((2,3),False,common),((2,5),False,common),((2,),True,common),
                                   ((2,3),True,(2,3,5,7,37,41)),((2,5),True,(2,3,5,7,23,29))):
            u = prod(factors)
            derivative = sum(u//p for p in factors)
            disc = derivative**2-4*u**2
            known = (*fixed,factors[-1]) if same else fixed
            remaining = [p for p in factors if p not in known]
            cap = 80
            outer = disc+4*u*(prod(known)*cap)**2
            top = isqrt(outer)
            expected = set()
            for n in range(len(remaining)+1):
                for free in combinations(remaining,n):
                    if prod(free)>cap:
                        continue
                    core = tuple(sorted((*known,*free)))
                    d = prod(core)
                    e = u//d
                    de = sum(e//p for p in factors if p not in core)
                    gap = abs(2*e*sum(d//p for p in core)-derivative)
                    if (isqrt(max(0,disc))<=gap<=top+int(top*top!=outer)
                        and all((de-p*e)%(p*p)==0 for p in fixed)):
                        expected.add(core)
            with self.subTest(fixed=fixed,same=same):
                self.assertTrue(expected)
                self.assertEqual({tuple(c) for c in prefix_candidates(factors,fixed,cap,same)},expected)

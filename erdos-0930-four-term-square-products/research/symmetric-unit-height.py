"""Exact comparisons in the conjugate-root height bound for a degree-37 mark."""

from fractions import Fraction
from math import factorial

e_lower = Fraction(2718, 1000)
e_upper = Fraction(2718282, 1000000)
exp_sum = sum(Fraction(1, factorial(i)) for i in range(13))
assert e_lower < exp_sum and exp_sum + Fraction(14, 13*factorial(13)) < e_upper
assert e_lower ** 4606 > 100 ** 1000
assert e_lower ** 16 > 2664 * 1399 and e_lower ** 8 > 2664
assert 2 ** 144 < e_lower ** 100
assert pow(2, 36, 37**2) != 1 and pow(2, 18, 37) != 1 and pow(2, 12, 37) != 1
assert pow(3, 18, 37) == 1 and pow(3, 9, 37) != 1 and pow(3, 6, 37) != 1
assert 2 ** 36 * 37 ** 38 < 100 ** 37
assert 2 ** 92200 > e_upper ** 63900
assert (27 * 10**12 + 3) < e_lower ** 35 and e_lower ** 15 > 2*64000

for d, s, log_upper in [(666, 374, 15010), (1332, 716, 30680), (2664, 1400, 63850)]:
    rank = s-1
    residue_factor = e_upper * Fraction(4606*d, 2000*(d-1))
    regulator = 2 * 5**d * residue_factor**(d-1) * 100**32
    basis = Fraction(factorial(rank)**2, 2**(rank-1)*d**rank)
    logarithms = 2*s*16*64 * (16*e_upper*d)**(3*rank+5)
    assert 3 * regulator * basis * logarithms < e_lower ** log_upper
    print(f"degree {d}, at most {s} places: log coefficient < {log_upper}")

print("log(j+1) < 63900 < 92200 log(2)")

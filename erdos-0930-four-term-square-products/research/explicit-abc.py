"""Check the arithmetic and the shorter finite range for conditional uniqueness."""

from fractions import Fraction as Q
from math import factorial, gcd, prod
from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    prime_sieve = run_path(str(here / "prime-class-check.py"))["primes_through"]
    primes = prime_sieve(224737)
    assert len(primes) == 20000 and primes[-1] == 224737
    assert prod(primes).bit_length() == 323520
    assert prod(primes[:12000]).bit_length() == 184260
    # Rational Taylor bounds for the strict logarithmic inequalities.
    def exp_bounds(x, terms=100):
        partial = sum(x**k / factorial(k) for k in range(terms))
        tail = x**terms / factorial(terms)
        return partial, partial + tail / (1 - x / (terms + 1))

    assert exp_bounds(Q(21))[1] < 1_500_000_000
    assert exp_bounds(Q(11))[1] < 2**16
    assert exp_bounds(Q(3))[0] > 20 and exp_bounds(Q(12, 5))[0] > 11
    assert exp_bounds(Q(3, 2))[1] < 5 and exp_bounds(Q(9))[0] > 5000
    assert exp_bounds(Q(42))[1] < 2**61 and exp_bounds(Q(59, 25))[0] > Q(21, 2)
    assert exp_bounds(Q(7, 4))[1] < Q(29, 5) and Q(14, 5)**2 < 8
    assert 4 - (3 + Q(2, 7))*Q(6, 5) == Q(2, 35)
    assert 4 - (3 + Q(2, 37))*Q(6, 5) - Q(1, 3) == Q(1, 555)
    assert 4 - (3 + Q(2, 37))*Q(13, 10) == Q(11, 370)
    assert 4 - (3 + Q(2, 37))*Q(72, 55) == Q(4, 2035)
    assert Q(4, 2035)*74998 > 9 and 24**72 * 162**55 < (5 * 5000)**55
    assert 24**6 * 162**5 < (5 * 2000)**5
    assert 4 - (3 + Q(2, 74))*Q(33, 25) == Q(4, 925)
    assert Q(4, 925)*43748 > 9 and 24**33 * 162**25 < (5 * 5000)**25

    for m in range(1, 10001):
        a, b, c = m**3*(m+2), (2*m+3)**3, (m+1)*(m+3)**3
        assert a + b == c and gcd(a, b) == gcd(m, 3)**3
    assert prod(range(33, 37))*prod(range(1680, 1684)) == 3361826160**2
    print("The coprime normalization checks, primorial and rational bounds pass.")

    phase = run_path(str(here / "mixed-search.py"))["relative_phase"]
    live = range(3, 50001, 2)
    for period, expected in ((720, 194), (2520, 7), (7920, 1)):
        live = phase(live, period, 5000)
        assert len(live) == expected
        print(f"Period {period} leaves {expected} even-block parameters.")
    assert live == [5]

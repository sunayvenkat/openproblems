"""Integer checks for the explicit Bennett constants and the known four-term pair."""

from fractions import Fraction
from math import isqrt, prod


def squarefree_part(n):
    result = 1
    p = 2
    while p*p <= n:
        while n % (p*p) == 0:
            n //= p*p
        if n % p == 0:
            result *= p
            n //= p
        p += 1
    return result*n


def verify():
    cutoff = 10**210
    assert 66**247 * 10**171 < 17**171 * cutoff**2
    assert 2080**247 < cutoff**5
    degree = Fraction(22, 13)
    window = Fraction(1, 19)
    assert 1-window-degree/2 == Fraction(25, 247)
    assert 1+3*window+degree/2 == Fraction(495, 247)
    assert 5**400 > 8*cutoff

    first, second = 33, 1680
    joint = prod(range(first, first+4))*prod(range(second, second+4))
    assert isqrt(joint)**2 == joint
    kernels = [[squarefree_part((first+a)*(second+b)) for b in range(4)]
               for a in range(4)]
    assert len({value for row in kernels for value in row}) == 16
    print("Bennett constants hold at n = 10^210.")
    print("Square classes for the known pair:")
    for row in kernels:
        print(row)


if __name__ == "__main__":
    verify()

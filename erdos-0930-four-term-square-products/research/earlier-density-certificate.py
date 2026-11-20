"""Exact periods and an unconditional density bound for four-term square products."""

from math import isqrt, lcm
from pathlib import Path
from runpy import run_path


folder = Path(__file__).resolve().parent
primes_through = run_path(str(folder / "prime-class-check.py"))["primes_through"]
bound = 10**11
small = primes_through(37)
trial_primes = primes_through(isqrt(bound))


def smooth_multiples(i, d):
    if i == len(small):
        yield d
        return
    while d <= bound:
        yield from smooth_multiples(i + 1, d)
        d *= small[i]


def trial_prime(n):
    for q in trial_primes:
        if q*q > n:
            break
        if n % q == 0:
            return False
    return True


def periods():
    for d in smooth_multiples(0, 4):
        if d < 50_010:
            continue
        p, ell = d - 1, 2*d - 1
        if any(p % q == 0 or ell % q == 0 for q in small[1:]):
            continue
        # Once p is prime, this order test proves that 2p+1 is prime too.
        if pow(2, p, ell) == 1 and trial_prime(p):
            yield p


def main():
    ps = sorted(periods())
    assert len(ps) == len(set(ps)) == 23_716
    modulus = lcm(*(2*(p+1) for p in ps))
    assert modulus.bit_length() == 312
    assert 10**1100 * modulus * 8**len(ps) < 9**len(ps)
    assert 10**1119 * modulus * 8**len(ps) < 9**len(ps)
    assert 10**1120 * modulus * 8**len(ps) > 9**len(ps)
    print("Prime periods:", len(ps), "least:", ps[0], "greatest:", ps[-1])
    print("Common exponent modulus:", modulus)
    print("The density bound lies strictly between 10^-1120 and 10^-1119.")


if __name__ == "__main__":
    main()

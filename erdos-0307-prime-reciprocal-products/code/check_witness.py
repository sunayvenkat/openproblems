"""Check a proposed pair of prime sets for Erdos #307."""

import argparse
import sys
from fractions import Fraction
from math import isqrt, prod


def is_prime(n):
    if type(n) is not int or n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    if n.bit_length() > 32:
        try:
            from flint import fmpz
        except ImportError:
            pass
        else:
            return bool(fmpz(n).is_prime())
    return all(n % d for d in range(3, isqrt(n) + 1, 2))


def validate_primes(values):
    seen = set()
    for value in values:
        if not is_prime(value):
            raise ValueError(f"{value!r} is not a prime integer")
        if value in seen:
            raise ValueError(f"{value} occurs more than once across the two lists")
        seen.add(value)


def forced_partner(p):
    """Return the certified prime factors of A(P), rejecting 1 and repeated factors."""
    p = tuple(p)
    if not p:
        raise ValueError("P must be nonempty")
    validate_primes(p)
    m = prod(p)
    n = sum(m // v for v in p)
    if n == 1:
        raise ValueError("A(P) is 1 and has no nonempty prime support")
    try:
        from flint import fmpz
    except ImportError:
        remaining, divisor = n, 2
        factors = []
        while divisor*divisor <= remaining:
            if remaining % divisor == 0:
                remaining //= divisor
                if remaining % divisor == 0:
                    raise ValueError(f"A(P) is divisible by {divisor} squared")
                factors.append(divisor)
            divisor = 3 if divisor == 2 else divisor + 2
        if remaining > 1:
            factors.append(remaining)
    else:
        factors = []
        for q, exponent in fmpz(n).factor():
            if exponent != 1:
                raise ValueError(f"A(P) is divisible by {q} squared")
            factors.append(int(q))
    if prod(factors) != n or not all(is_prime(q) for q in factors):
        raise ArithmeticError("could not certify the factorization of A(P)")
    return tuple(sorted(factors))


def witness_identities(p, q):
    """Return (A(P), M(Q)) and (A(Q), M(P)), or raise ValueError for invalid sets."""
    p, q = tuple(p), tuple(q)
    if not p or not q:
        raise ValueError("P and Q must both be nonempty")
    validate_primes(p + q)
    m, n = prod(p), prod(q)
    return (sum(m // v for v in p), n), (sum(n // v for v in q), m)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--p", type=int, nargs="+", action="extend", required=True, metavar="PRIME")
    parser.add_argument("--q", type=int, nargs="+", action="extend", metavar="PRIME",
                        help="partner primes (default: factor A(P) to obtain them)")
    args = parser.parse_args()
    try:
        q = args.q
        if q is None:
            q = forced_partner(args.p)
            print("Q =", *q)
        (a_p, m_q), (a_q, m_p) = witness_identities(args.p, q)
    except ValueError as error:
        print(f"REJECT: {error}")
        return 1

    forward_ok, reverse_ok = a_p == m_q, a_q == m_p
    print("A(P) = M(Q)", "PASS" if forward_ok else "FAIL")
    print("A(Q) = M(P)", "PASS" if reverse_ok else "FAIL")
    if forward_ok and reverse_ok:
        result = sum(Fraction(1, v) for v in args.p) * sum(Fraction(1, v) for v in q)
        if result != 1:
            raise ArithmeticError("independent reciprocal product disagrees with the identities")
        print(f"P = {args.p}, Q = {list(q)}")
        print(f"A(P) = M(Q) = {m_q}, A(Q) = M(P) = {m_p}")
        print(f"reciprocal product = {result.numerator}/{result.denominator}")
        print("ACCEPT")
        return 0
    print("REJECT")
    return 1


if __name__ == "__main__":
    # The local command accepts decimal prime candidates of any length.
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    raise SystemExit(main())

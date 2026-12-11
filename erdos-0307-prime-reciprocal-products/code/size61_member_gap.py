"""Separate the member products of every possible 61-prime witness."""

from array import array
from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from math import isqrt, prod

from check_witness import is_prime, witness_identities
from size61_five_against_56 import reciprocal_sum
from size61_large_fourth import bounded_partners
from two_prime_members import odd_prime_blocks


def ordinary_bases(primes):
    fixed = [p for p in primes if p <= 127]
    f = prod(fixed)
    df = sum(f // p for p in fixed)
    for j in range(58, len(primes)):
        t = primes[j]
        z = max(311, t)
        lower = 2 - Fraction(1, z) - Fraction(z, 190_000_000) - Fraction(1, t) - Fraction(df, f)
        for v, dv in bounded_partners(primes[len(fixed):j], 58-len(fixed), lower):
            yield f*t*v, (df*t+f)*v + f*t*dv, t


def fractions_miss(c, d, cap, scale):
    """Certify that no fraction with denominator <= cap is within 1/scale of c/d."""
    previous, remainder = d, c
    last_den, den = 0, 1
    while remainder:
        quotient, next_remainder = divmod(previous, remainder)
        next_den = quotient*den + last_den
        if next_den > cap:
            return remainder*scale > d*cap
        last_den, den = den, next_den
        previous, remainder = remainder, next_remainder
    return False


def tail_interval(d, c, q, scale):
    """All integers x > q with 0 < 1/q + 1/x - c/d <= 1/scale, for cq > d."""
    b, h = d*q, c*q-d
    return max(q+1, -(-(b*scale) // (h*scale+b))), (b-1)//h


def check_members(delta, union, pool):
    square = 4*union + delta*delta
    total = isqrt(square)
    if total*total != square or (total-delta) % 2:
        return
    m, n = (total-delta)//2, (total+delta)//2
    pset = [p for p in pool if m % p == 0]
    qset = [p for p in pool if n % p == 0]
    if prod(pset) != m or prod(qset) != n or not is_prime(pool[-1]):
        return
    if all(a == b for a, b in witness_identities(pset, qset)):
        assert reciprocal_sum(pset)*reciprocal_sum(qset) == 1
        raise ArithmeticError(f"Witness P={pset}, Q={qset}, products {m}, {n}, exact product 1/1")


def check_base(d, derivative, largest, primes, prime_q, stats):
    scale = 10**24
    c = 2*d-derivative
    if c < 0:
        assert -c*scale > d
        stats["above two"] += 1
        return
    pole, remainder = divmod(d, c)
    assert c > 1 and remainder
    first_q = max(311, largest+1)
    if first_q <= pole:
        assert remainder*scale > d*pole
    start, end = max(first_q, pole+1), (2*d-1)//c
    assert end <= 227_397_336
    if start > end:
        stats["initial exclusion"] += 1
        return

    def height_exceeds_cap(q):
        h = c*q-d
        return d*q >= 164*10**13*h or d*q*q >= 115*10**21*h

    if height_exceeds_cap(start):
        index = bisect_left(prime_q, start)
        if index < len(prime_q) and prime_q[index] <= end:
            assert not height_exceeds_cap(prime_q[index])
        stats["height refinements"] += 1

    def clears(q):
        return fractions_miss(c, d, d*q*q//(c*q-d), scale)

    if clears(start):
        stats["initial exclusion"] += 1
        return
    stop = start+1
    while stop <= end and not clears(stop):
        stop = start + 2*(stop-start)
    stop = min(stop, end+1)
    stats["refined bases"] += 1
    left, right = bisect_left(prime_q, start), bisect_left(prime_q, stop)
    stats["prime q"] += right-left
    for i in range(left, right):
        q = prime_q[i]
        low, high = tail_interval(d, c, q, scale)
        if low > high:
            continue
        stats["nonempty q"] += 1
        stats["all x"] += high-low+1
        b, h = d*q, c*q-d
        # The members have opposite parity, so their squared difference is 1 mod 8.
        low += ((b-1)*h-low) % 8
        stats["square tests"] += max(0, (high-low)//8+1)
        for x in range(low, high+1, 8):
            gap = b-h*x
            root = isqrt(gap)
            if root*root == gap:
                stats["squares"] += 1
                check_members(root, b*x, [p for p in primes if d % p == 0] + [q, x])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the certificate.")
    pool = [p for p in range(2, 1598) if is_prime(p)]
    prime_q = array("I", [2, 3])
    for _, _, block in odd_prime_blocks(227_397_336):
        prime_q.extend(block)
    counts = Counter()
    for base, derivative, t in ordinary_bases(pool):
        check_base(base, derivative, t, pool, prime_q, counts)
    assert (counts["above two"], counts["initial exclusion"], counts["refined bases"]) == (49_961, 18_262_221, 46_051)
    assert (counts["prime q"], counts["nonempty q"], counts["all x"], counts["square tests"], counts["squares"]) == (63_969_872, 2_958, 5_224_383, 653_060, 0)
    assert 577*prod(pool[:59])*(115*10**21)*10 < 100*9*(26*10**67)**2
    print(dict(counts))
    print("Every size-61 witness has |m-n| / sqrt(m*n) > 1e-12.")
    print("If deleting x leaves mass below two, x < 1.64e15 and q*x < 1.15e23.")

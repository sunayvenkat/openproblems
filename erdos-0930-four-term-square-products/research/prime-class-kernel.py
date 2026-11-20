"""Unconditional compact-test class-number certificates for X^29-2 and X^31-2."""

import argparse
import gzip
import json
from fractions import Fraction as Q
from itertools import compress
from math import isqrt
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
BASE = run_path(str(HERE / "prime-class-check.py"))
CAP = 1_000_000
BINS = 512
SCALE = 10**12


def weights(n):
    if n == 29:
        half = [7, 10, 12, 14, 16, 17, 18, 19, 19, 20, 20, 20, 20, 20]
        return half + half[::-1]
    assert n == 31
    half = [7, 10, 12, 13, 15, 16, 17, 18, 19, 19, 20, 20, 20, 20, 20]
    return half + half[-2::-1]


def log_interval(x):
    """Rational atanh series for log(x) on [1,2], including the positive tail."""
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    term = z
    lower = Q(0)
    for k in range(18):
        lower += 2*term/(2*k+1)
        term *= z*z
    return lower, lower + 2*term/(37*(1-z*z))


def floor_units(x):
    return x.numerator * SCALE // x.denominator


def ceil_units(x):
    return -floor_units(-x)


def arch_loss_upper(n, corr):
    slope = [a-b for a,b in zip(corr, corr[1:])]
    assert min(slope) >= 0 and corr[-1] == 0
    log2 = log_interval(Q(2))[0]

    def laplace(k):
        ratio = Q(1, 2**k)
        total = sum(value * ratio**i for i,value in enumerate(slope))
        return (1-ratio)*total/(k*k*log2*corr[0])

    limit = 100
    tail = 2*max(slope)/(corr[0]*log2*limit)
    return 2*sum(laplace(k) for k in range(1,limit,2)) + tail + Q(2,n)*laplace(1)


def segmented_primes(limit):
    small = BASE["primes_through"](isqrt(limit))
    for start in range(2,limit+1,1_000_000):
        stop = min(start+1_000_000,limit+1)
        live = bytearray([1])*(stop-start)
        for p in small:
            if p*p >= stop:
                break
            offset = max(p*p, ((start+p-1)//p)*p)-start
            if offset < len(live):
                live[offset::p] = bytes((len(live)-1-offset)//p+1)
        yield from compress(range(start,stop),live)


def polynomial_remainder(coeffs, divisor, q):
    assert divisor[-1] == 1
    rem = list(coeffs)
    while len(rem) >= len(divisor):
        leading = rem[-1] % q
        shift = len(rem)-len(divisor)
        for i, term in enumerate(divisor[:-1]):
            rem[shift+i] -= leading*term
        rem.pop()
    return tuple(c % q for c in rem)


def verify_extra(n):
    polynomial = [-2] + [0]*(n-1) + [1]
    verified = set()
    data = HERE / f"class{n}-extra.jsonl.gz"
    with gzip.open(data, "rt", encoding="ascii") as rows:
        for row in rows:
            q, factor, gen = json.loads(row)
            assert type(q) == int and 2 <= q <= CAP
            assert all(type(x) == int and 0 <= x < q for x in factor)
            assert len(gen) == n and all(type(x) == int for x in gen)
            f = len(factor)-1
            assert f >= 1 and q**f <= CAP
            assert not any(polynomial_remainder(polynomial, factor, q))
            assert not any(polynomial_remainder(gen, factor, q))
            assert abs(BASE["norm"](gen)) == q**f
            key = (q, f, tuple(factor))
            assert key not in verified
            verified.add(key)
    expected = {(q,f): count for q in BASE["primes_through"](CAP)
                for f,count in BASE["residue_degrees"](q,n)
                if q**f <= CAP and (f != 1 or q % n == 1)}
    counts = {}
    for q,f,_ in verified:
        counts[q,f] = counts.get((q,f),0)+1
    assert counts == expected
    return len(verified)


def mantissa_bin(x):
    j = x.bit_length()-1
    return j*BINS + ((x*BINS) >> j)-BINS


def prime_counts(n, steps):
    limit = 2**steps
    plus = [0]*(steps*BINS)
    minus = [0]*(steps*BINS)
    higher = {}
    for q in segmented_primes(limit-1):
        if q % n != 1:
            splits = 1
        else:
            splits = n if pow(2,(q-1)//n,q) == 1 else 0
        if splits:
            certified = q <= CAP and (splits == 1 or n == 31)
            counts = plus if certified else minus
            counts[mantissa_bin(q)] += splits
        if q*q >= limit:
            continue
        for f, count in BASE["residue_degrees"](q,n):
            size = q**f
            m = 2 if f == 1 else 1
            power = size**m
            certified = size <= CAP and (n == 31 or (f == 1 and count == 1))
            while power < limit:
                key = (mantissa_bin(power), m, certified)
                higher[key] = higher.get(key,0)+count
                power *= size
                m += 1
    return plus, minus, higher


def signed_prime_sum(n, corr):
    steps = len(corr)-1
    plus, minus, higher = prime_counts(n, steps)
    log2_lo, log2_hi = log_interval(Q(2))
    bounds = []
    for i in range(BINS+1):
        lo,hi = log_interval(Q(BINS+i,BINS))
        bounds.append((Q(max(0,floor_units(lo/log2_hi)),SCALE),
                       Q(min(SCALE,ceil_units(hi/log2_lo)),SCALE)))
    # Each bin encloses X=q^(fm). Its contribution uses log(X)/m, and
    # the autocorrelation is decreasing and linear between dyadic knots.
    lower = []
    upper = []
    for j in range(steps):
        drop = corr[j]-corr[j+1]
        for i in range(BINS):
            left, right = bounds[i][0], bounds[i+1][1]
            xmin, xmax = Q(2**j*(BINS+i),BINS), Q(2**j*(BINS+i+1),BINS)
            small = 4*log2_lo*(j+left)*(corr[j]-drop*right)/(n*corr[0]*(xmax+1))
            large = 4*log2_hi*(j+right)*(corr[j]-drop*left)/(n*corr[0]*(xmin+1))
            lower.append(Q(floor_units(small),SCALE))
            upper.append(Q(ceil_units(large),SCALE))
    total = sum(a*lo-b*hi for a,b,lo,hi in zip(plus,minus,lower,upper))
    for (k,m,certified), count in higher.items():
        total += count * (lower[k] if certified else -upper[k])/m
    return Q(floor_units(total),SCALE)


def check(n):
    principal = BASE["verify_generators"](n,CAP)
    extra = verify_extra(n) if n == 31 else 0
    a = weights(n)
    corr = [sum(x*y for x,y in zip(a,a[k:])) for k in range(len(a)+1)]
    loss = arch_loss_upper(n,corr)
    prime_sum = signed_prime_sum(n,corr)
    const = {29: Q(-894,1000), 31: Q(-965,1000)}[n]
    bound = Q(floor_units(const-loss+prime_sum),SCALE)
    print(f"Degree {n}: {len(principal)} singleton generators and {extra} additional generators.")
    print(f"Archimedean loss below {ceil_units(loss)}/{SCALE}.")
    print(f"Prime sum at least {prime_sum}; explicit-formula lower bound {bound}.")
    assert bound > 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("degree", type=int, choices=(29,31))
    check(parser.parse_args().degree)

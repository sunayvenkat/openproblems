"""Verify the signed Pell valuations and character periods in odd-pell-exponents.md."""

from math import lcm
from sympy import factorint, isprime, kronecker_symbol

A, B = [1], [0]
for j in range(1, 2502):
    a, b = A[-1], B[-1]
    A.append(a + 2*b)
    B.append(a + b)

def valuation(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

# Columns: q, exponent, 7 mod 8 witness, 5 mod 8 witness.
rows = [(3,1,7,5), (3,2,199,197), (3,3,7761799,53),
        (5,1,0,29), (5,2,0,1549), (7,1,239,0), (11,1,23,5741)]
tested = cancelled = 0
for q, e, p7, p5 in rows:
    m = q**e
    for p, seq in ((p7,A), (p5,B)):
        if p == 0:
            continue
        quotient = seq[m] // seq[m//q]
        expected = valuation(quotient,p)
        assert isprime(p) and expected % 2 and seq[m//q] % p
        for j in range(3, 2502, 2):
            for sign in (1,-1):
                n = j-sign
                if n % m == 0:
                    actual = valuation(A[j]*B[j]-sign,p)
                    assert actual == expected + valuation(n,p)
                    tested += 1
                    cancelled += (actual % 2 == 0)

def ring_power(exponent, modulus):
    x, y, a, b = 1, 0, 1, 1
    while exponent:
        if exponent % 2:
            x, y = (x*a+2*y*b) % modulus, (x*b+y*a) % modulus
        a, b = (a*a+2*b*b) % modulus, 2*a*b % modulus
        exponent //= 2
    return x,y

for a in range(1,1001):
    sf = 1
    for p, e in factorint(a).items():
        if e % 2:
            sf *= p
    delta = -sf if (-sf) % 4 == 1 else -4*sf
    modulus = abs(delta)
    period = lcm(8, *(2*(p-int(kronecker_symbol(2,p)))
                      for p in factorint(modulus) if p > 2))
    assert period <= 8*a and ring_power(period,modulus) == (1,0)
    q = period-1
    while not isprime(q):
        q += period
    x,y = ring_power(q,modulus)
    assert (x,y) == (modulus-1,1) and kronecker_symbol(delta,x) == -1
assert (tested, cancelled) == (3812, 268)
print(f"{tested} signed valuations, {cancelled} cancellations, 1000 discriminant checks.")


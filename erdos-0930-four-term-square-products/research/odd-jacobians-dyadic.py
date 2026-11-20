"""Exact dyadic square classes and two-descent for exponents 17, 19 and 23."""

import argparse
import ast
import json
from itertools import product
from pathlib import Path
from xml.etree import ElementTree


P = 17
ONE = (1,) + (0,) * (P-1)


def monomial(exponent):
    return tuple((2**(exponent//P) if i == exponent % P else 0) for i in range(P))


def mul(a, b, finite=True):
    c = [0] * P
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            index = i+j
            c[index % P] += x*y*(2 if index >= P else 1)
    return tuple(z % (4 if i else 8) if finite else z for i,z in enumerate(c))


def add(a, b):
    return tuple(x+y for x,y in zip(a,b))


def inv_one_plus(exponent):
    value = list(ONE)
    for k in range(1, 2*P//exponent+1):
        q, r = divmod(k*exponent, P)
        value[r] += (-1)**k * 2**q
    return tuple(value)


def local_bits(a):
    assert a[0] % 2
    bits = 0
    for m in range(1,2*P+1):
        q,r = divmod(m,P)
        if (a[r] >> q) & 1:
            if m % 2 or m == 2*P:
                step = inv_one_plus(m)
                bits |= 1 << m
            else:
                step = inv_one_plus(m//2)
                step = mul(step, step)
            a = mul(a, step)
    assert a == ONE
    return bits


def gf2_div(a, b):
    quotient = 0
    while a.bit_length() >= b.bit_length():
        k = a.bit_length()-b.bit_length()
        quotient ^= 1 << k
        a ^= b << k
    return quotient,a


def gf2_mul(a, b):
    total = 0
    while b:
        if b & 1:
            total ^= a
        b >>= 1
        a <<= 1
    return total


def poly(coeffs):
    return sum((c%2) << i for i,c in enumerate(coeffs))


def coeffs(n, degree):
    return [(n >> i) & 1 for i in range(degree+1)]


def naive_mul(a, b):
    output = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            output[i+j] += x*y
    return output


def dyadic_cyclotomic_factors():
    target = [(-1)**i for i in range(P)]
    factors = [a for a in range(257,512,2) if gf2_div(poly(target),a)[1] == 0]
    assert len(factors) == 2
    a,b = (coeffs(f, 8) for f in factors)
    for modulus in (2,4):
        residual = [(x-y)//modulus for x,y in zip(target,naive_mul(a,b))]
        correction = poly(residual)
        for u in range(256):
            v,remainder = gf2_div(correction ^ gf2_mul(u,factors[1]),factors[0])
            if not remainder:
                assert v < 256
                break
        else:
            raise AssertionError("failed Hensel lift")
        a = [x+modulus*y for x,y in zip(a,coeffs(u,8))]
        b = [x+modulus*y for x,y in zip(b,coeffs(v,8))]
        assert all((x-y) % (2*modulus) == 0 for x,y in zip(target,naive_mul(a,b)))
    return [tuple(f + [0]*8) for f in (a,b)]


def basis(vectors):
    reduced = {}
    for v in vectors:
        for bit,row in sorted(reduced.items(),reverse=True):
            if (v >> bit) & 1:
                v ^= row
        if v:
            reduced[v.bit_length()-1] = v
    return reduced


def residue(v, reduced):
    for bit,row in sorted(reduced.items(),reverse=True):
        if (v >> bit) & 1:
            v ^= row
    return v


def norm(a):
    rows = [list(mul(a,monomial(i),False)) for i in range(P)]
    pivot_prev = 1
    sign = 1
    for k in range(P-1):
        if rows[k][k] == 0:
            pivot = next(i for i in range(k+1,P) if rows[i][k])
            rows[k],rows[pivot] = rows[pivot],rows[k]
            sign *= -1
        pivot = rows[k][k]
        for i in range(k+1,P):
            for j in range(k+1,P):
                numerator = pivot*rows[i][j]-rows[i][k]*rows[k][j]
                assert numerator % pivot_prev == 0
                rows[i][j] = numerator//pivot_prev
        pivot_prev = pivot
    return sign*rows[-1][-1]


def primes(n):
    return [p for p in range(3,n+1,2)
            if all(p % q for q in range(3, int(p**0.5)+1, 2))]


def main():
    cyclo = dyadic_cyclotomic_factors()
    high = [add(ONE,add(monomial(P+n),monomial(2*P-n))) for n in range(1,9)]
    local = basis(local_bits(a) for a in cyclo+high)
    assert len(local) == 8
    source = Path(__file__).with_name("odd-jacobians-units17.xml")
    units = [tuple(ast.literal_eval(s.text)) for s in ElementTree.parse(source).findall(".//line") if s.text]
    assert len(units) == 9 and all(len(a) == P for a in units)
    norms = [norm(a) for a in units]
    assert all(abs(z) == 1 for z in norms)
    characters = [local_bits(a) for a in units]
    for ell in primes(199):
        for root in range(ell):
            if pow(root,P,ell) != 2:
                continue
            for i,a in enumerate(units):
                value = sum(c*pow(root,j,ell) for j,c in enumerate(a)) % ell
                assert value
                characters[i] = 2*characters[i] + (pow(value,(ell-1)//2,ell) != 1)
    assert len(basis(characters)) == 9
    allowed = []
    for exponents in product((0,1),repeat=9):
        sign = 1
        mod3 = 1
        local_class = 0
        for e,a,z in zip(exponents,units,norms):
            if e:
                sign *= z
                mod3 *= sum(c*(-1)**j for j,c in enumerate(a))
                local_class ^= local_bits(a)
        if sign == 1 and mod3%3 == 1 and not residue(local_class,local):
            allowed.append(exponents)
    print("Dimension of the exact dyadic image:",len(local))
    print("Independent global unit classes:",len(basis(characters)))
    print("Unit classes passing the norm, linear 3-prime and dyadic constraints:",allowed)


def mod3_mul(a, b):
    return tuple(c % 3 for c in mul(a, b, False))


def check_higher_degree():
    genus = (P-1)//2
    orbit = {sign * pow(2, i, P) % P for i in range(P) for sign in (1, -1)}
    assert len(orbit) == P-1
    cyclo = tuple((-1)**i for i in range(P))
    high = [add(ONE, add(monomial(P+n), monomial(2*P-n))) for n in range(1, genus+1)]
    local = basis(local_bits(a) for a in [cyclo, *high])
    assert len(local) == genus

    source = Path(__file__).with_name("odd-jacobians-units19-23.json")
    units = [tuple(-c for c in ONE)] + [
        tuple(a) for a in json.loads(source.read_text(encoding="ascii"))[str(P)]]
    assert len(units) == genus+1 and units[1] == add(monomial(1), units[0])
    assert all(len(a) == P and all(type(c) == int for c in a) for a in units)
    norms = [norm(a) for a in units]
    assert all(abs(v) == 1 for v in norms)
    raw = [local_bits(a) for a in units]
    assert len(basis(raw)) == genus+1
    constraints = [2*residue(v, local)+(n < 0) for v, n in zip(raw, norms)]
    sums = [0]
    for c in constraints:
        sums += [v ^ c for v in sums]
    kernel = [i for i, v in enumerate(sums) if not v]
    extra = {19: 876, 23: 326}[P]
    assert set(kernel) == {0, 2, extra, extra ^ 2}

    unit = ONE
    for i, a in enumerate(units):
        if extra & (1 << i):
            unit = mod3_mul(unit, a)
    assert sum(z*(-1)**i for i,z in enumerate(unit)) % 3 == 1
    degree3 = next(i for i in range(1, P) if pow(3, i, P) == 1)
    assert degree3 == {19: 18, 23: 11}[P]
    exponent = (3**degree3-1)//2
    power = ONE
    while exponent:
        if exponent & 1:
            power = mod3_mul(power, unit)
        unit = mod3_mul(unit, unit)
        exponent //= 2
    assert power == ONE
    print(f"p={P}, dyadic dimension {len(local)}, independent units {len(basis(raw))}, "
          f"surviving masks {kernel}, extra mask {extra} locally square above 3.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, choices=(17, 19, 23), default=17)
    P = parser.parse_args().prime
    ONE = (1,) + (0,)*(P-1)
    if P == 17:
        main()
    else:
        check_higher_degree()

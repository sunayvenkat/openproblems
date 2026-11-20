"""Exact all-exponent certificate for balancing indices within seven of a power of two."""

from functools import cache
from math import gcd, isqrt, lcm


SMALL = (2, 3, 5, 7, 11, 13)
TAIL, PERIOD, PHASE = 20, 60, 55_440
SHIFT = (1 << TAIL) * ((1 << PERIOD) - 1)

# Each list is a sequence of prime fields whose necessary exponent restrictions
# have empty simultaneous intersection for the indicated (offset, exponent).
FINAL = {
    (-7, 63): (184321, 449, 100673, 257, 769, 6337, 33601, 32257, 1409,
               86017, 9857, 63361, 21121, 134401, 9601, 14081),
    (-5, 62): (13313, 14561, 577, 18433, 2689, 32257, 6337, 9857, 177409,
               10753, 101377, 64513, 118273, 202753, 769, 449, 96097, 4993,
               14401, 33601, 7489, 8737, 9601, 14081, 79201),
    (-3, 61): (7489, 4993, 449, 193, 257, 577, 1249, 23041, 8737, 26881,
               39313, 13313, 64513, 23297, 279553, 838657),
    (-3, 62): (769, 14561, 577, 1409, 101377, 3457, 96097, 2689, 119809,
               9857, 7489, 8737, 329473, 192193, 576577, 257),
    (-1, 25): (23, 769, 43, 571, 881, 149, 449, 1601, 1321, 131, 463, 4159,
               307, 1231, 4549, 12601),
    (-1, 61): (5281, 97, 18433, 193, 3457, 1249, 37441, 3329, 202753, 4993,
               7489, 49921, 419329, 39937, 898561, 769, 449, 3169,
               641, 4801, 2689, 64513),
    (7, 54): (131, 83, 31, 59149, 6481, 149, 79, 181, 521, 1801, 1637, 937),
}


def prime(n):
    return n >= 2 and all(n % q for q in range(2, isqrt(n) + 1))


def quadratic_power(a, radicand, exponent, p):
    """Return the two coordinates of (a + sqrt(radicand))**exponent modulo p."""
    x, y, b = 1, 0, 1
    while exponent:
        if exponent % 2:
            x, y = (x*a + radicand*y*b) % p, (x*b + y*a) % p
        a, b = (a*a + radicand*b*b) % p, (2*a*b) % p
        exponent //= 2
    return x, y


def chebyshev(t, exponent, p):
    return quadratic_power(t, (t*t - 1) % p, exponent, p)[0]


@cache
def periodic_field(p):
    return prime(p) and quadratic_power(3, 8, SHIFT, p) == (1, 0)


@cache
def local_rule(p, j):
    v = quadratic_power(3, 8, j, p)[1]
    if v in (1, p-1):
        return None
    split = pow((v*v-1) % p, (p-1)//2, p) == 1
    group = p-1 if split else p+1
    rest = group
    for q in SMALL:
        while rest % q == 0:
            rest //= q
    if rest != 1:
        return None
    order = group
    for q in SMALL:
        while order % q == 0 and chebyshev(v, order//q, p) == 1:
            order //= q
    assert chebyshev(v, order, p) == 1
    return order, p, v


@cache
def square_at(p, v, residue):
    value = (5 + 4*chebyshev(v, residue, p)) % p
    return value == 0 or pow(value, (p-1)//2, p) == 1


def allowed(rule, e):
    order, p, v = rule
    return square_at(p, v, min(e % order, -e % order))


def verify():
    fields = [p for p in range(3, 10_001, 2) if periodic_field(p)]
    assert len(fields) == 209
    half_units = [e for e in range(1, PHASE//2+1) if gcd(e, PHASE) == 1]
    controls, survivors, tested = [], [], 0
    for b in (-7, -5, -3, -1, 1, 3, 5, 7):
        for k in range(1, TAIL+PERIOD):
            j = (1 << k) + b
            if j < 1:
                continue
            rules = sorted(row for p in fields if (row := local_rule(p, j))
                           and PHASE % row[0] == 0)
            possible = half_units
            for rule in rules:
                possible = [e for e in possible if allowed(rule, e)]
                if not possible:
                    break
            if j in (1, 5):
                assert 1 in possible
                controls.append((b, k))
            else:
                tested += 1
                if possible:
                    survivors.append((b, k))
    assert len(controls) == 6 and tested == 621 and set(survivors) == set(FINAL)
    print("Boundary controls:", controls)
    print("Other representatives, first-stage survivors:", tested, survivors)

    for (b, k), primes in FINAL.items():
        j = (1 << k) + b
        modulus, residues = 1, [0]
        peak = 0
        for p in primes:
            assert periodic_field(p)
            rule = local_rule(p, j)
            assert rule is not None
            new_modulus = lcm(modulus, rule[0])
            residues = [lift for e in residues for lift in range(e, new_modulus, modulus)
                        if gcd(lift, new_modulus) == 1 and allowed(rule, lift)]
            modulus = new_modulus
            peak = max(peak, len(residues))
        print((b, k), "fields, modulus, peak, survivors:", len(primes), modulus,
              peak, len(residues))
        assert not residues
    assert quadratic_power(3, 8, 5, 10_000) == (3363, 1189)
    assert 4*1189+5 == 69**2


if __name__ == "__main__":
    verify()

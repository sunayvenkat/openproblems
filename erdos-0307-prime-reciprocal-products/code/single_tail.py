"""Decide single-prime completions of a factored base using cubic congruences."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, log2, prod

from flint import fmpz_mat, fmpz_poly

from size61_tail_lattice import certified_integer_roots


@lru_cache(None)
def basis_choices(n, order):
    choices = []
    for s in range(n + 1):
        for r in range(3 * (n - s) + 1):
            if not r and not s:
                continue
            q, rem = divmod(r, 3)
            diagonal = 3*q*(q+1)//2 + rem*(q+1) + s*(s+1)//2
            w = r - s
            low_powers = sum(min(order*j, max(w, 0)) for j in range(n))
            high_powers = sum(max(order*j - w, 0) for j in range(n))
            choices.append((r, s, diagonal, low_powers, high_powers))
    return choices


def choose_basis(d, ratio, low, high, max_degree, order=2):
    ld, ll, lh = map(log2, (d, low, high))
    lc = log2(ratio.numerator) - log2(ratio.denominator)
    for n in range(3, max_degree + 1):
        scores = (((s - diag/n)*ld + (max(r-s, 0) - lp/n)*ll - hp*lh/n
                   - (n-1)*lc/2, r, s) for r, s, diag, lp, hp in basis_choices(n, order))
        score, r, s = max(scores)
        if score > 2 + n/4 + log2(n)/2:
            return n, r, s
    return None


def cubic_roots(base, root_three, root_one, ratio, low, high, params, order=2):
    """Cover offsets |h| <= ratio*v**order for a divisor low <= v <= high."""
    n, r, s = params
    w = r - s
    weights = []
    for j in range(n):
        num = ratio.numerator**j * low**min(order*j, max(w, 0)) * high**max(order*j-w, 0)
        den = ratio.denominator**j
        weights.append((num + den - 1)//den)
    x = fmpz_poly([0, 1])
    f, g = x - root_three, x - root_one
    basis = fmpz_mat(n, n)
    for j in range(n):
        power = 0
        while (max(r-power, 0)+2)//3 + max(s-power, 0) > j:
            power += 1
        i, k = (max(r-power, 0)+2)//3, max(s-power, 0)
        poly = base**power * f**i * g**k * x**(j-i-k)
        for col in range(j+1):
            basis[j, col] = poly[col] * weights[col]
    return certified_integer_roots(basis, weights, base**s * low**max(w, 0))


def convergent_denominators(num, den, cap):
    last, current = 1, 0
    while den:
        q, remainder = divmod(num, den)
        last, current = current, q*current + last
        if current > cap:
            break
        yield current
        num, den = den, remainder


def complete_split(base, primes, d, minimum):
    if d <= 1 or base % d:
        return None
    e = base // d
    if e <= d:
        return None
    u = sum(d//p for p in primes if d % p == 0)
    x, rem = divmod(e-d, u)
    if not rem and x >= minimum and sum(e//p for p in primes if e % p == 0) == d*x:
        return d, x
    return None


def single_tail(primes, minimum, known_count=7, bits=12):
    """Find all integral Bado completions above the stated floor, or raise on an uncertified interval."""
    D = prod(primes)
    A = sum(D//p for p in primes)
    disc = A*A - 4*D*D
    splits = set()
    counts = Counter()
    if minimum*(2*D-A) >= D:
        return splits, counts
    maximum = min(isqrt(A//minimum), isqrt(D-1))
    if disc > 0:
        root = isqrt(disc)
        centers = ((A-root)//2, (A+root)//2)
        cf_limit = min(maximum, isqrt(isqrt(root//4)))
        for sign in (-1, 1):
            for d in convergent_denominators(2*A + sign*isqrt(4*disc), 4*D, cf_limit):
                if (pair := complete_split(D, primes, d, minimum)):
                    splits.add(pair)
        order = 2
    else:
        cf_limit, centers, order = 1, (A//2,), 1
    if maximum <= cf_limit:
        return splits, counts
    chosen = primes[-known_count:] if known_count else ()
    P = prod(chosen)
    base = D//P
    z = D*D*pow(A, -1, D)
    divisors = [1]
    for p in chosen:
        divisors += [a*p for a in divisors]

    @lru_cache(None)
    def interval(low, high, scale):
        ratio = scale + Fraction(2, low**order)
        cap = ratio.numerator*high**order//ratio.denominator
        if cap <= 50 or low == high:
            return [(low, high, ratio, cap, None)]
        params = choose_basis(base, ratio, low, high, 16, order)
        if params:
            return [(low, high, ratio, cap, params)]
        middle = isqrt(low*high)
        return interval(low, middle, scale) + interval(middle+1, high, scale)

    for a in divisors:
        lo, hi = cf_limit//a+1, maximum//a
        if lo > hi:
            continue
        if base == 1:
            if lo <= 1 <= hi and (pair := complete_split(D, primes, a, minimum)):
                splits.add(pair)
            continue
        scale = Fraction(D, P*root) if disc > 0 else Fraction(isqrt(D)+1, P*a)
        b = P//a
        modulus = a**3*b
        residue = A + b*((z-A)*pow(b, -1, a**3) % a**3)
        inv = pow(modulus, -1, base**3)
        for center in centers:
            origin = center - (center-residue) % modulus
            root_three = (z-origin)*inv % base**3
            root_one = (A-origin)*inv % base
            for shift in range(((lo.bit_length()-1)//bits)*bits, hi.bit_length(), bits):
                left, right = 1 << shift, (1 << (shift+bits))-1
                for l, h, ratio, cap, params in interval(left, min(right, maximum), scale):
                    if l > hi or h < lo:
                        continue
                    if l == h:
                        if base % l == 0 and (pair := complete_split(D, primes, a*l, minimum)):
                            splits.add(pair)
                        continue
                    if params:
                        offsets = cubic_roots(base, root_three, root_one, ratio, l, h, params, order)
                        counts["lattices"] += 1
                    else:
                        offsets = range(-cap, cap+1)
                    for offset in offsets:
                        value = origin + modulus*offset
                        d = gcd(value, D)
                        if (value <= 0 or d % a or gcd(d, b) != 1 or
                                not max(l, lo) <= d//a <= min(h, hi)):
                            continue
                        if (pair := complete_split(D, primes, d, minimum)):
                            splits.add(pair)
    return splits, counts

"""Search the common retained primes of the two 69-prime examples exactly."""

import argparse
import json
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, isqrt, prod
from pathlib import Path

from flint import fmpz

from check_witness import is_prime
from odd_support_bounds import product_and_derivative
from size61_tail_lattice import parameters, short_roots


FIRST_FIVE = 14_893_056


def first_five_bounds(v, dv):
    lower = 27_752_660_288_878_535_599_489_109_209_123
    upper = 29_535_284_131_192_413_060_261_675_112_539
    assert lower*dv <= 5*v <= upper*dv
    for p, inside in ((lower-1, False), (lower, True), (upper, True), (upper+1, False)):
        fits = dv*p > v and (dv*p-v)**4 >= 256*v**3*p**5
        assert fits == inside
    return lower, upper


def factor_classes(modulus, c, g, residue, derivative, count):
    """Possible indices for a product of count units and its cofactor sum."""
    units = [a for a in range(1, modulus) if gcd(a, modulus) == 1]
    pairs = {(1, 0)}
    for _ in range(count):
        pairs = {(a*p % modulus, (b*p+a) % modulus) for a, b in pairs for p in units}
    return {k for k in range(modulus)
            if ((residue+c*k) % modulus, (derivative+g*k) % modulus) in pairs}


def factor_count_mod8(v, dv):
    symbol = int(fmpz(dv).jacobi(v))
    return (1 + v*(dv-1) + 2*(1-symbol)) % 8


def five_factor_window(f, d, u, g, c, residue, start, stop, divisors):
    """Verify the recorded inclusive interval where three or five factors are possible."""
    derivative = (g*residue-d*d)//c
    assert (residue+c*stop)*g**7 <= (7*c)**7
    assert c > 10**7*g
    for k, ell in divisors.items():
        assert start <= k <= stop and 1 < ell and ell*g < c and (residue+c*k) % ell == 0
    moduli = {j: {m: factor_classes(m, c, g, residue, derivative, j) for m in (64, 81, 5, 13)}
              for j in (3, 5)}
    small = fmpz.primorial_ui(10**7)
    candidates = []
    for k in range(start, stop+1):
        v = residue+c*k
        if v % 2 == 0 or gcd(v, d) != 1:
            continue
        j = factor_count_mod8(v, derivative+g*k)
        if j not in moduli or any(k % m not in allowed for m, allowed in moduli[j].items()):
            continue
        x = (f*v-d)//u
        if k not in divisors and pow(fmpz(2), x-1, x) == 1 and small.gcd(v) == 1 and not is_prime(v):
            candidates.append((k, j))
    return candidates


def remaining_levels(f, d, u, g, c, residue, stop, divisors):
    """Check each candidate x in the progression while V can have only three factors."""
    derivative, rem = divmod(g*residue - d*d, c)
    x0, rem_x = divmod(f*residue - d, u)
    assert not rem and not rem_x and derivative > 1 and x0 > 2
    assert (residue + c*(stop-1))*g**5 <= (5*c)**5
    assert c > 10**7*g
    small_factors = fmpz.primorial_ui(10**7)
    classes = {m: factor_classes(m, c, g, residue, derivative, 3) for m in (64, 81, 5, 13)}
    local = factor_count = fermat = small = supplied = prime = 0
    remaining = []
    for k in range(stop):
        if any(k % m not in allowed for m, allowed in classes.items()):
            continue
        local += 1
        v, dv = residue + c*k, derivative + g*k
        if factor_count_mod8(v, dv) != 3:
            continue
        factor_count += 1
        x = x0 + f*f*k
        if pow(fmpz(2), x-1, x) != 1:
            continue
        fermat += 1
        if small_factors.gcd(v) > 1:
            small += 1
        elif k in divisors:
            ell = divisors[k]
            assert 1 < ell and ell*g < c and v % ell == 0
            supplied += 1
        elif is_prime(v):
            prime += 1
        else:
            remaining.append(k)
    assert supplied == len(divisors)
    return remaining, (local, factor_count, fermat, small, supplied, prime)


def pair_residues(v, dv, modulus):
    units = [a for a in range(1, modulus) if gcd(a, modulus) == 1]
    residues = set()
    for a, b in combinations_with_replacement(units, 2):
        pair = a*b
        t = v * pow(pair, -1, modulus) % modulus
        if (pair + (a+b)*t - dv) % modulus == 0:
            residues.add(pair % modulus)
    return residues


def divisor_in_classes(v, dv, modulus, residues, center, bound, lower, upper, params):
    inverse = pow(modulus, -1, v)
    for residue in residues:
        target = center + (residue-center) % modulus
        offsets = short_roots(v, dv*inverse % v, target*inverse % v,
                              bound, lower, upper, params)
        for offset in offsets:
            divisor = target + modulus*offset
            if 1 < divisor < v and v % divisor == 0:
                return divisor
    return None


def three_factor_search(v, dv, split):
    """A witness with V'=dv yields a proper divisor in one of two covered ranges."""
    choices = ((1, 8, 16, 32, 64), (1, 3, 9, 27, 81), (1, 5, 25), (1, 7, 49),
               (1, 11), (1, 13), (1, 17), (1, 19))
    local = {m: pair_residues(v, dv, m) for group in choices for m in group if m > 1}
    plans = (tuple(m for m in group if m > 1) for group in product(*choices)
             if 25_000 <= prod(group) <= 150_000)
    # The modulus only affects the number and cost of lattices.
    moduli = min(plans, key=lambda ms: (prod(len(local[m]) for m in ms), -prod(ms)))
    modulus = prod(moduli)
    residues = [j for j in range(modulus) if all(j % m in local[m] for m in moduli)]
    low, cap = v//dv+1, 3*v//dv
    assert low <= split < cap

    # For r <= split use w=V/r and |w-center|*r = |V-center*r|.
    center = 2*v // (low+split)
    bound = (max(abs(v-center*low), abs(v-center*split)) + modulus*split + modulus-1) // modulus
    params = parameters(v, bound, low, split, 40)
    if params is None:
        raise ArithmeticError("No lattice parameters for the smaller-prime interval.")
    divisor = divisor_in_classes(v, dv, modulus, residues, center, bound, low, split, params)
    if divisor is not None:
        return len(residues), divisor

    # For r > split use w=rs. The maximum of z^2/(dv*z-v) is at an endpoint.
    maximum = max(2*v*z*z // (dv*z-v) for z in (split+1, cap))
    center = maximum//2
    bound = (maximum-center + 2*modulus-1) // modulus
    divisor = divisor_in_classes(v, dv, modulus, residues, center, bound, 1, 1, (21, 10, 10))
    return len(residues), divisor


def balanced_triples(g, c, constant, minimum, lo, hi):
    """Find ordered odd triples near 2c/g by enumerating even values of r+s."""
    assert hi >= lo > constant > 0 and g*lo > c and minimum > 0
    pair_bound = hi * (2*c*lo // (g*lo-c))
    k_bound = (c*pair_bound + constant) * pair_bound // minimum
    upper = max(z + Fraction(c*z, g*z-c) for z in (lo, hi)) + Fraction(k_bound, g*lo-c)
    first = 4*c // g + 1
    sums = range(first + first % 2, int(upper)+1, 2)
    windows = 0
    triples = []
    for total in sums:
        disc = total * (g*total-4*c)
        half_gap = isqrt((disc-1) // (4*g))
        while half_gap > 0 and 4*g*half_gap**2 >= disc-4*k_bound:
            windows += 1
            r, s = total//2-half_gap, total//2+half_gap
            if lo <= r <= hi:
                t, rem = divmod(c*r*s + constant, g*r*s-c*total)
                if not rem and t > s and t % 2 and r % 2 and r*s*t >= minimum:
                    triples.append((r, s, t))
            half_gap -= 1
    return len(sums), windows, triples


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=int, metavar="K", help="print the short side and forced partner data at index K")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify coverage.")
    assert (5, 7, 11) in balanced_triples(131, 302, 1, 385, 4, 6)[2]
    assert divisor_in_classes(385, 167, 3, [2], 74, 5, 5, 5, (4, 2, 1)) == 77
    assert divisor_in_classes(385, 167, 3, [2], 32, 1, 1, 1, (5, 2, 2)) == 35
    path = Path(__file__).resolve().parents[1] / "results/size69-near-matches.json"
    cores = []
    for row in json.loads(path.read_text()):
        p, q = (list(map(int, row[key])) for key in ("p", "q"))
        cores.append((p[:-1], q[:-3], q[-3]))
    assert len(cores) == 2 and cores[0] == cores[1]
    short, long, h = cores[0]
    d, u = product_and_derivative(short)
    f, df = product_and_derivative(long)
    g, c = d*f-u*df, u*f
    assert (d, u) == (390, 433) and 0 < g < c and g % 2 == c % 2 == 1
    residue = d*d * pow(g, -1, c) % c
    assert 0 < residue < c
    divisors = json.loads(path.with_name("size69-tail-divisors.json").read_text())
    divisors = {int(k): int(ell) for k, ell in divisors.items()}
    if args.candidate is not None:
        if args.candidate < 0:
            parser.error("the progression index must be nonnegative")
        v = residue + c*args.candidate
        x, rem = divmod(f*v-d, u)
        assert not rem
        print("P =", *short, x)
        print("x prime =", is_prime(x))
        print("V =", v)
        dv = (g*v-d*d)//c
        print("Required derivative of V =", dv)
        if v % 2 and gcd(v, dv) == 1:
            print("Required number of prime factors of V modulo 8 =", factor_count_mod8(v, dv))
        if args.candidate == FIRST_FIVE:
            print("Inclusive interval for each of the five factors =", first_five_bounds(v, dv))
        if args.candidate in divisors:
            ell = divisors[args.candidate]
            assert 1 < ell and v % ell == 0 and ell*g < c
            print("Excluded by divisor below the minimum possible prime factor =", ell)
        raise SystemExit(0)
    last_three = ((5*c)**5 // g**5-residue) // c
    assert last_three == 14_884_040
    levels, counts = remaining_levels(f, d, u, g, c, residue, last_three+1,
                                     {k: ell for k, ell in divisors.items() if k <= last_three})
    print("Progression levels after the elementary exclusions:", levels, flush=True)
    print("After local classes, factor count and Fermat, then trial, supplied and prime exclusions:", counts)
    assert len(levels) == 85 and counts == (244_882, 66_785, 986, 634, 242, 25)
    total_classes = 0
    for k in levels:
        v = residue + c*k
        dv = (g*v-d*d)//c
        classes, divisor = three_factor_search(v, dv, v//dv + 2*10**14)
        total_classes += classes
        print(f"k={k}  residue classes={classes}  possible divisor={divisor}", flush=True)
        assert divisor is None, (k, v, divisor)
    assert total_classes == 10_834
    stop = last_three + 200_000
    open_levels = five_factor_window(f, d, u, g, c, residue, last_three+1, stop,
                                     {k: ell for k, ell in divisors.items() if k > last_three})
    assert len(open_levels) == 13 and open_levels[0] == (14_908_272, 5)
    assert all(j == 5 and is_prime((f*(residue+c*k)-d)//u) for k, j in open_levels)
    print(f"Open indices through {stop:,} and required factor counts:", open_levels)
    minimum = residue + c*FIRST_FIVE
    first_five_bounds(minimum, (g*minimum-d*d)//c)
    assert (f*minimum-d)//u > 132*10**300
    lo = h + 3*10**19
    a, b = g*lo-c, c*lo
    s_bound = b//a + 2
    assert 2*h*(s_bound*(b*s_bound+d*d)//a) < minimum
    sums, windows, triples = balanced_triples(g, c, d*d, minimum, 2*h-10**19, 2*h-1)
    print("Even sums, possible square gaps, integral triples:", sums, windows, triples)
    assert (sums, windows, triples) == (8_734_184, 0, [])

"""Exclude both largest primes on the longer side of a 61-prime witness above a cutoff."""

from fractions import Fraction
from itertools import combinations
from math import isqrt, prod

from check_witness import forced_partner, is_prime, witness_identities
from size61_core_bound import mass_product_bound
from size61_five_against_56 import reciprocal_sum
from size61_tail_placements import mass_interval, replacement_matches, tail_bases


def verify(cutoff, sizes=(29,30)):
    primes = [p for p in range(2,1600) if is_prime(p)]
    baseline = primes[:59]
    d0 = prod(baseline)
    low, high = Fraction(952,1000), Fraction(105,100)
    largest_mass = sum(Fraction(1,p) for p in baseline)+Fraction(2,cutoff)
    assert largest_mass < min(low+1/low, high+1/high)
    bases = []
    for d,derivative,factors in tail_bases(primes,cutoff):
        assert d < 3*d0 and factors[:38] == baseline[:38]
        bases.append((d,factors,*mass_interval(d,derivative,cutoff)))
    largest = max(f[-1] for _,f,_,_ in bases)
    pool = [p for p in primes if p <= largest]
    print(f"{len(bases)} bases for q > {cutoff}",flush=True)

    for size in sizes:
        checked = patterns = mass_only = compatible = squarefree = 0
        tested_sides = set()
        for count in range(12):
            for fixed in combinations(baseline[:11],count):
                if (2 in fixed) != bool(size%2):
                    continue
                mass = sum(Fraction(1,p) for p in fixed)
                if mass >= high:
                    continue
                slots = size-count
                cut = 59-slots
                bound = prod(fixed)*mass_product_bound(baseline[11:11+slots],baseline[cut:],low-mass)
                if 3*high*bound**2 <= d0*cutoff**2:
                    continue
                patterns += 1
                assert cut <= 38
                eligible = bases
                if size == 30 and count == 4:
                    eligible = []
                    for d,f,minimum,maximum in bases:
                        bound = prod(fixed)*mass_product_bound(f[11:11+slots],f[cut:],minimum-mass)
                        if maximum*bound**2 > d*cutoff**2:
                            eligible.append((d,f,minimum,maximum))
                    if not eligible:
                        mass_only += 1
                        continue
                reference = prod(fixed)*prod(baseline[cut:])
                square = 3*high*reference**2/(d0*cutoff**2)
                cap = isqrt(square.numerator//square.denominator)+1
                # Each inserted prime p has a replacement at least as large as the first upper prime.
                anchors = [p for p in baseline[:cut] if p not in fixed
                           and (p <= 31 or cap*p < baseline[cut])]
                c = prod(anchors)
                modulus = c*c
                target = c*pow(sum(c//p for p in anchors),-1,c)
                assert all(target % (p*p) == p for p in anchors)
                inv = {p:pow(p,-1,modulus) for p in pool if p not in anchors}
                offset = sum(inv[p] for p in fixed)-target
                targets = {(offset+sum(inv[p] for p in f[cut:])) % modulus for _,f,_,_ in eligible}
                middle = [p for p in baseline[11:cut] if p not in anchors]
                tested, matches = replacement_matches(middle,pool[cut:],cap,modulus,targets)
                for added,removed,residue in matches:
                    for _,f,_,_ in eligible:
                        top = f[cut:]
                        if prod(top)%removed or (offset+sum(inv[p] for p in top))%modulus != residue:
                            continue
                        compatible += 1
                        side = (*fixed,*added,*(p for p in top if removed%p))
                        if side in tested_sides:
                            continue
                        tested_sides.add(side)
                        try:
                            partner = forced_partner(side)
                        except ValueError:
                            continue
                        squarefree += 1
                        checks = witness_identities(side,partner)
                        print(f"P={side}, forced Q={partner}, integer comparisons={checks}",flush=True)
                        if all(left == right for left,right in checks):
                            assert reciprocal_sum(side)*reciprocal_sum(partner) == 1
                            raise ArithmeticError(f"Witness P={side}, Q={partner}, identities={checks}, product=1/1")
                checked += tested
        if cutoff == 100_000:
            expected = {29:(32,2_805_124_445,0,0,0,0),30:(37,409_439_809,1,2,2,2)}
            assert (patterns,checked,mass_only,compatible,len(tested_sides),squarefree) == expected[size]
        print(f"{size}+{61-size}: {patterns} small-prime assignments, {checked} replacement pairs, "
              f"{mass_only} assignments excluded by the base product bound, {compatible} compatible residues, "
              f"{len(tested_sides)} distinct sides, {squarefree} squarefree forced partners, zero witnesses",flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled to verify the bounds.")
    verify(100_000)

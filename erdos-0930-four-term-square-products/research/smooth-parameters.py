"""Unconditional certificate for 67-smooth balancing indices of two four-term blocks."""

from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
SIEVE = run_path(str(HERE / "mixed-density.py"))
FIELD = SIEVE["FIELD"]
pell = FIELD["pell_eight"]
cheb = FIELD["modular_chebyshev"]
factors = FIELD["prime_divisors"]
primes_through = run_path(str(HERE / "prime-class-check.py"))["primes_through"]
SMALL = tuple(primes_through(31))
LIMIT = 200_000_000_000_000
CAPS = {13: 1, 29: 4, 31: 8, 41: 20, 43: 4, 47: 14, 53: 3, 59: 4, 61: 4, 67: 6}
NO_COMMON = (47, 53, 59)
EXCLUDED_J = (3, 7, 11, 17, 19, 23, 37)

# Prime, Lucas witness, and distinct prime divisors of prime - 1.
LUCAS = {
    423033954570737: (3, (2, 31)),
    1614665379055472925893: (2, (2, 47, 61, 3167, 165331, 268901047)),
    29650932712270018052031633886268559773:
        (2, (2, 19, 461, 45632773861643, 18545859816270203539)),
    45632773861643: (2, (2, 11, 5023, 412943857)),
    18545859816270203539: (3, (2, 3, 11, 320293, 292438356967)),
    292438356967: (3, (2, 3, 7, 31, 79, 307)),
    13888475643983: (5, (2, 43, 47237)),
    289343242583: (5, (2, 271, 2663, 200467)),
    289520360419688837729168233: (7, (2, 3, 47)),
    28973846233: (5, (2, 3, 17, 53)),
    5719394393: (3, (2, 59)),
    277775262143: (5, (2, 7, 61, 1433)),
    5067577807: (3, (2, 3, 61)),
    387885542740673: (3, (2, 67)),
    11238927304351193: (3, (2, 47, 59)),
}

# (divisor of j, inert prime, all distinct prime factors of its group order above 31)
WITNESSES = (
    (3, 7, ()), (7, 13, ()), (11, 23, ()), (17, 103, ()),
    (19, 37, ()), (23, 47, ()), (37, 223, ()), (13**2, 1013, ()),
    (29**5, 492267577, ()), (31**9, 423033954570737, ()),
    (41, 2297, (41,)), (41, 302663, (12611,)), (41**3, 413527, (51691,)),
    (41**11, 1614665379055472925893, (47, 61, 3167, 165331, 268901047)),
    (41**21, 29650932712270018052031633886268559773,
     (461, 45632773861643, 18545859816270203539)),
    (43, 11437, (953,)), (43**3, 159013, (631,)), (43**5, 13888475643983, (289343242583,)),
    (47**15, 289520360419688837729168233, (47,)),
    (53**4, 28973846233, (53,)), (59**5, 5719394393, (59,)),
    (61, 853, (71,)), (61**4, 277775262143, (53583191,)),
    (61**5, 5067577807, (316723613,)),
    (67**2, 454134173, (4936241,)), (67**3, 426481933, (35540161,)),
    (67**7, 387885542740673, (67,)), (47**8*59, 11238927304351193, (47, 59)),
)


def strip(n, divisors):
    for p in divisors:
        while n % p == 0:
            n //= p
    return n


@cache
def prove_prime(n):
    if n < 10**9:
        assert n >= 2 and all(n % k for k in range(2, isqrt(n)+1))
        return
    a, qs = LUCAS[n]
    assert pow(a, n-1, n) == 1 and strip(n-1, qs) == 1
    for q in qs:
        prove_prime(q)
        assert (n-1) % q == 0 and gcd(pow(a, (n-1)//q, n)-1, n) == 1


def group_order(p):
    return p - (1 if p % 4 == 1 else -1)


def pell_group(p):
    return p - (1 if p % 8 in (1, 7) else -1)


def power_caps():
    for index, ell, qs in WITNESSES:
        prove_prime(ell)
        assert pow(5, (ell-1)//2, ell) == ell-1 and pell(index, ell)[1] == 0
        group = group_order(ell)
        for q in qs:
            prove_prime(q)
            assert q > 31 and group % q == 0
        assert strip(group, SMALL + qs) == 1
    for p in NO_COMMON:
        order = pell_group(p)
        # j=p*k. Modulo p^2, beta^(p*k) depends only on k modulo order.
        assert pell(p*order, p*p) == (1, 0)
        for k in range(order):
            if gcd(k, gcd(order, 2*prod(EXCLUDED_J))) != 1:
                continue
            v = pell(p*k, p*p)[1]
            assert cheb(v, p, p*p) != v

    for n in (*EXCLUDED_J, *(q**(e+1) for q,e in CAPS.items()), 47**8*59):
        products = {1}
        for index, _, qs in WITNESSES:
            if n % index:
                continue
            choices = [q for q in qs if q not in NO_COMMON or n % q]
            products = {a*q//gcd(a,q) for a in products for q in choices}
        assert not products or min(products) >= LIMIT
    assert set(primes_through(67)) == set(CAPS) | set(EXCLUDED_J) | {2, 5}


def candidate_seeds():
    primes = tuple(CAPS)
    largest = prod(q**e for q,e in CAPS.items())
    rules = set()

    def add_rule(index, qs):
        choices = [q for q in qs if q not in NO_COMMON or index % q]
        if len(choices) <= 1:
            rules.add((index, choices[0] if choices else 0))

    for index, _, qs in WITNESSES:
        if largest % index == 0:
            add_rule(index, qs)
    for ell in primes_through(8_000_000):
        if ell == 2 or ell % 5 not in (2, 3):
            continue
        index = gcd(largest, pell_group(ell))
        if index == 1 or pell(index, ell)[1]:
            continue
        for q in primes:
            while index % q == 0 and pell(index//q, ell)[1] == 0:
                index //= q
        add_rule(index, [q for q in factors(group_order(ell)) if q > 31])

    by_prime = [[] for _ in primes]
    for index, q in rules:
        bucket = max(i for i,p in enumerate(primes) if index % p == 0)
        by_prime[bucket].append((index, q))
    seeds = {}

    def visit(seed, i, forced):
        if i == len(primes):
            seeds[seed] = forced
            return
        q = primes[i]
        for _ in range(CAPS[q]+1):
            current = forced | {r for index,r in by_prime[i] if seed % index == 0}
            if 0 in current or prod(current) >= LIMIT:
                break
            visit(seed, i+1, current)
            seed *= q

    visit(1, 0, set())
    return seeds


def survivors(seeds):
    primes = primes_through(14_000)[1:]
    modulus, period, tail = 3_603_600, 60, 3
    assert pow(5, tail+period, modulus) == pow(5, tail, modulus)
    fields = [p for p in primes if pell(modulus, p) == (1, 0)]
    powers = [pow(5, a, modulus) for a in range(tail+period)]
    residues = {(s*k % modulus-1)//2 for s in seeds for k in powers}
    for phase in (*SIEVE["PHASES"], 600):
        residues = SIEVE["apply_phase"](sorted(residues), fields, phase, True)
    last = (419, 991, 313, 131, 911, 937, 71, 571, 659, 1429)
    assert set(last) <= set(fields)
    residues = SIEVE["apply_phase"](residues, last, 360360, True)
    admitted = {2*k+1 for k in residues}
    live = [(s,a) for s in seeds for a,k in enumerate(powers) if s*k % modulus in admitted]
    print("Bounded seeds, initial Pell residues, surviving exponent classes:",
          len(seeds), len(admitted), len(live))

    orders = {}
    for p in primes:
        d = pell_group(p)
        for q in factors(d):
            while d % q == 0 and pell(d//q, p) == (1, 0):
                d //= q
        assert pell(d, p) == (1, 0)
        orders[p] = d

    for step in (60, 120, 240, 720):
        assert step % period == 0
        lifted = [(s,b) for s,a in live for b in
                  ([a] if a < tail else range(a, tail+step, period))]
        live = []
        for s,b in lifted:
            for p,d in orders.items():
                required = [q for q in seeds[s] if (p-1) % q == 0 or (p+1) % q == 0]
                if not required or (b >= tail and s*pow(5,b,d)*(pow(5,step,d)-1) % d):
                    continue
                v = pell(s*pow(5,b,d) % d, p)[1]
                if not all(SIEVE["allows_multiple_half_index"](v,p,q) for q in required):
                    break
            else:
                live.append((s,b))

        fields = [p for p,d in orders.items() if pow(5,tail+step,d) == pow(5,tail,d)]
        for phase in (*SIEVE["PHASES"], 600):
            masks = dict.fromkeys(live, SIEVE["phase_units"](phase))
            for p in fields:
                row = SIEVE["local_row"](p, phase, True)
                if row is None:
                    continue
                cycle, table = row
                for s,b in list(masks):
                    j = s*pow(5,b,2*cycle) % (2*cycle)
                    masks[s,b] &= table[(j-1)//2]
                    if not masks[s,b]:
                        del masks[s,b]
            live = list(masks)
        period = step
        print("Exponent modulus, classes before and after the tests:", step, len(lifted), len(live))
    return set(live)


if __name__ == "__main__":
    power_caps()
    result = survivors(candidate_seeds())
    print("Surviving (seed, exponent of five):", sorted(result))
    assert result == {(1, 0), (1, 1)}
    assert FIELD["block_product"](1680) == 2378**2 * FIELD["block_product"](33)


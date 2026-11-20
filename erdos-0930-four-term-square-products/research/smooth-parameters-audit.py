"""Countercheck every restrictive local mask using arithmetic in F_p[u]/(u²-D)."""

from functools import cache
from math import gcd
from pathlib import Path
from runpy import run_path

main = run_path(str(Path(__file__).with_name("smooth-parameters.py")))
sieve = main["SIEVE"]
old_row = sieve["local_row"]
old_power = sieve["allows_multiple_half_index"]
tables = 0
entries = 0


def coordinates(a, b, D, exponent, p):
    x, y = 1, 0
    while exponent:
        if exponent & 1:
            x, y = (x*a+D*y*b) % p, (x*b+y*a) % p
        a, b = (a*a+D*b*b) % p, 2*a*b % p
        exponent //= 2
    return x, y


@cache
def verify_table(p, L, arbitrary):
    global tables, entries
    assert arbitrary
    original = old_row(p, L, arbitrary)
    if original is None:
        return None
    period, row = original
    full = sieve["phase_units"](L)
    u, v = 3 % p, 1
    inspected = set()
    for mask in row:
        if mask != full and (v,mask) not in inspected:
            inspected.add((v,mask))
            D = (v*v-1) % p
            assert D != 0
            G = p-(1 if pow(D,(p-1)//2,p) == 1 else -1)
            assert main["strip"](G, (2,3,5,7,11,13,17)) == 1
            d = gcd(G,L)
            assert coordinates(v,1,D,d,p) == (1,0)
            for q in main["factors"](d):
                while d % q == 0 and coordinates(v,1,D,d//q,p) == (1,0):
                    d //= q
            x, y, pattern = 1, 0, 0
            for i in range(d):
                value = (4*x+5) % p
                if pow(value,(p-1)//2,p) in (0,1):
                    pattern |= 1 << i
                x, y = (x*v+D*y) % p, (x+y*v) % p
            assert (x,y) == (1,0)
            expected = full & (pattern * (((1 << L)-1)//((1 << d)-1)))
            assert mask == expected
        u, v = (17*u+48*v) % p, (6*u+17*v) % p
    # The pair of successive irrational coefficients fixes every later coefficient.
    assert (v, (6*u+17*v) % p) == (1,35 % p)
    tables += 1
    entries += len(inspected)
    return original


def verify_power(v,p,q):
    D = (v*v-1) % p
    G = p-(1 if pow(D,(p-1)//2,p) == 1 else -1)
    answer = not D or G % q != 0 or coordinates(v,1,D,G//q,p) == (1,0)
    assert old_power(v,p,q) == answer
    return answer


if __name__ == "__main__":
    for p in main["NO_COMMON"]:
        for k in range(main["pell_group"](p)):
            v = coordinates(3,1,8,p*k,p*p)[1]
            trace = coordinates(v,1,v*v-1,p,p*p)[0]
            if trace == v:
                assert gcd(k,gcd(main["pell_group"](p),2*main["prod"](main["EXCLUDED_J"]))) > 1
    sieve["local_row"] = verify_table
    sieve["apply_phase"].__globals__["local_row"] = verify_table
    sieve["allows_multiple_half_index"] = verify_power
    assert main["survivors"](main["candidate_seeds"]()) == {(1,0),(1,1)}
    print("Independently checked restrictive tables and distinct entries:", tables, entries)


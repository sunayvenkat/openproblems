"""Exact controls for a reciprocal-curve attempt at Erdos1192; no full solution.

For prime p>r, C_r={(t,t^2,...,t^(r-1),1/t):t!=0} has
E_r(C_r)<=2*r!*(p-1)^r. Newton's identities determine e_1,...,e_(r-1)
from the first r-1 coordinates. If the last coordinate z is nonzero,
e_r=e_(r-1)/z determines the multiset, giving at most r! orders.
If z=0, then e_(r-1)=0; there are at most (p-1) choices of e_r,
giving at most r!*(p-1) orders per target. There are at most (p-1)^(r-1)
exceptional ordered tuples: fixing r-1 nonzero parameters leaves an equation
linear in the last one, with nonzero constant term. Bound each square of a
fibre by its maximum times its size, separately in the two cases.

The four independently signed cubic curves, together with the origin, do
NOT form a 3-basis of F_p^3 for every p=3 mod 4. The exact missed target
(1,0,2) at p=79 is checked by every ordered pair of points, with the third
point determined by subtraction. This is a restricted-family obstruction.
"""

import itertools
import json
from collections import Counter
from math import factorial
from pathlib import Path


def curve_counts(p, r):
    points = [tuple(pow(t, j, p) for j in range(1, r)) + (pow(t, -1, p),)
              for t in range(1, p)]
    return Counter(tuple(sum(v[j] for v in vs) % p for j in range(r))
                   for vs in itertools.product(points, repeat=r))


def signed_curve(p):
    return {(t, a*t*t % p, b*pow(t, -1, p) % p)
            for t in range(1, p) for a, b in itertools.product((-1, 1), repeat=2)} | {(0, 0, 0)}


def target_count(points, target, p):
    return sum(tuple((target[j]-u[j]-v[j]) % p for j in range(3)) in points
               for u in points for v in points)


def main():
    energy_checks = []
    for p, r in ((7, 2), (7, 3), (7, 4), (7, 5), (11, 3), (11, 4), (31, 3)):
        assert p > r
        counts = curve_counts(p, r)
        generic = [v for k, v in counts.items() if k[-1] != 0]
        exceptional = [v for k, v in counts.items() if k[-1] == 0]
        assert sum(counts.values()) == (p-1)**r
        assert max(generic, default=0) <= factorial(r)
        assert max(exceptional, default=0) <= factorial(r)*(p-1)
        assert sum(exceptional) <= (p-1)**(r-1)
        energy = sum(v*v for v in counts.values())
        bound = 2*factorial(r)*(p-1)**r
        assert energy <= bound
        if r == 3:
            chi = 1 if pow(p-3, (p-1)//2, p) == 1 else -1
            assert energy == (p-1)*(7*p*p-31*p+48+4*chi)
        energy_checks.append({'p': p, 'r': r, 'energy': energy, 'bound': bound,
                              'max_generic': max(generic, default=0),
                              'max_exceptional': max(exceptional, default=0)})

    missed_checks = []
    for p, target in ((13, (0, 1, 0)), (73, (1, 28, 0)),
                      (79, (1, 0, 2)), (199, (1, 72, 21))):
        points = signed_curve(p)
        assert len(points) == 4*(p-1)+1
        representations = target_count(points, target, p)
        assert representations == 0
        missed_checks.append({'p': p, 'target': target, 'set_size': len(points),
                              'ordered_triples': representations,
                              'ordered_pairs_checked': len(points)**2})

    points = signed_curve(7)
    direct = Counter(tuple(sum(v[j] for v in vs) % 7 for j in range(3))
                     for vs in itertools.product(points, repeat=3))
    assert len(direct) == 7**3
    for target in ((0, 0, 0), (1, 0, 2), (0, 1, 0)):
        assert target_count(points, target, 7) == direct[target] > 0

    result = {'scope': 'Energy proof controls and exact failed-family witnesses; no full1192 solution.',
              'energy_checks': energy_checks, 'missed_targets': missed_checks,
              'positive_control': {'p': 7, 'set_size': len(points), 'image': len(direct)},
              'all_checks_passed': True}
    out = Path(__file__).with_name('erdos1192-reciprocal-exact-check.json')
    out.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

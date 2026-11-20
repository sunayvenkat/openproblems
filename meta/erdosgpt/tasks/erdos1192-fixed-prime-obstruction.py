"""Check a restricted obstruction; this does not solve Erdos problem 1192.

Let C be an injective integer-polynomial curve modulo N=p**(r*m), in r
coordinates. Its ordered r-sum energy is at least
    N**r * p**(m*(r-1)*(r-2)//2).
Indeed, the tuples with all parameters equal modulo p**m number
    R = p**(m*(r*r-r+1)).
For a fixed residue a, Taylor expansion modulo N uses only the r-1 vectors
p**(j*m)*C^[j](a), for j=1,...,r-1. Their coefficients need at most
p**((r-j)*m) values. Thus these tuples have at most
    I = p**(m*(1+r*(r-1)//2))
possible sums, including all p**m choices of a. Cauchy gives energy >= R**2/I.

Encoding canonical coordinate residues as base-N digits loses at most r**r
in this lower bound: each residue sum has at most r**r coordinate carry
vectors. Consequently fixed-prime polynomial lifting fails the required
uniform O(N**r) energy bound when r>=3. This says nothing about other curves,
growing primes, or arbitrary infinite bases.
"""

from collections import Counter
from itertools import product
import json
from pathlib import Path


def obstruction(p, r, m):
    assert p >= 2 and r >= 2 and m >= 1
    tuples = p ** (m * (r*r - r + 1))
    images = p ** (m * (1 + r*(r-1)//2))
    energy = p ** (m * (r*r + (r-1)*(r-2)//2))
    return tuples, images, energy


def check(p, r, m):
    n = p ** (r * m)
    same_residue_tuples, image_bound, lower = obstruction(p, r, m)
    points = [tuple(pow(t, j, n) for j in range(1, r + 1)) for t in range(n)]
    assert len(set(points)) == n
    group, scalar, restricted = Counter(), Counter(), Counter()
    for terms in product(points, repeat=r):
        totals = tuple(sum(term[j] for term in terms) for j in range(r))
        residue = tuple(value % n for value in totals)
        group[residue] += 1
        scalar[sum(value * n**j for j, value in enumerate(totals))] += 1
        if len({term[0] % (p**m) for term in terms}) == 1:
            restricted[residue] += 1
    group_energy = sum(count * count for count in group.values())
    scalar_energy = sum(count * count for count in scalar.values())
    assert sum(group.values()) == n**r
    assert sum(restricted.values()) == same_residue_tuples
    assert len(restricted) <= image_bound
    assert same_residue_tuples**2 == lower * image_bound
    assert group_energy >= lower
    assert scalar_energy * r**r >= group_energy
    return dict(p=p, r=r, m=m, N=n, lower_bound=lower,
                group_energy=group_energy, scalar_energy=scalar_energy,
                restricted_tuples=same_residue_tuples,
                restricted_image_size=len(restricted), image_bound=image_bound)


if __name__ == "__main__":
    rows = [check(*case) for case in [(2, 3, 1), (3, 3, 1), (2, 3, 2), (2, 4, 1)]]
    result = dict(full_solution=False, scope="fixed-prime integer-polynomial curves only",
                  exact_checks=rows)
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n",
                                               encoding="utf-8")
    print(json.dumps(result, indent=2))

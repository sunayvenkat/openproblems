"""Check orbit coverage, clique-free witnesses and independent H(n) bounds.

The witness test inspects every subset. A separate Bron--Kerbosch routine
checks independence upper bounds without the searcher's graph package.
"""

import itertools
import json
import math
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent


def circulant(n, steps):
    return [sum(1 << ((v+s) % n) for s in steps) for v in range(n)]


def independence(adjacency):
    full = (1 << len(adjacency))-1
    complement = [full ^ (1 << v) ^ a for v, a in enumerate(adjacency)]
    alpha = leaves = 0

    def visit(p, x, size):
        nonlocal alpha, leaves
        if not p:
            if not x:
                alpha = max(alpha, size)
                leaves += 1
            return
        pool = p | x
        pivot = max((v for v in range(len(adjacency)) if pool >> v & 1),
                    key=lambda v: (p & complement[v]).bit_count())
        candidates = p & ~complement[pivot]
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            v = bit.bit_length()-1
            visit(p & complement[v], x & complement[v], size+1)
            p ^= bit
            x |= bit

    visit(full, 0, 0)
    return alpha, leaves


def main():
    assert independence([0]*9) == (9, 1)
    assert independence([(63 ^ (1 << v)) for v in range(6)]) == (1, 6)
    assert independence(circulant(5, {1, 4})) == (2, 5)
    literal = runpy.run_path(str(HERE / 'verify-erdos151-circulant36.py'))['check']
    data = json.loads((HERE / 'erdos151-circulant-jumps.json').read_text())
    verified = []
    for case in data['cases']:
        n, target = case['order'], case['target_size']
        units = [u for u in range(1, n) if math.gcd(u, n) == 1]
        orbit = {}
        for index, row in enumerate(case['records']):
            steps = set(row['positive_steps']) | {n-s for s in row['positive_steps']}
            if row['opposite']:
                steps.add(n//2)
            assert len(steps) == row['degree'] < target
            chosen = row['clique_free_set']
            assert len(chosen) == target
            for u in units:
                key = frozenset(u*s % n for s in steps)
                if key in orbit:
                    assert orbit[key][0] == index
                orbit[key] = index, [u*v % n for v in chosen]
        checked = set()
        for k in range((target-1)//2+1):
            for pairs in itertools.combinations(range(1, (n+1)//2), k):
                for opposite in ((0, 1) if n % 2 == 0 else (0,)):
                    if 2*k+opposite >= target:
                        continue
                    steps = frozenset(set(pairs) | {n-s for s in pairs} | ({n//2} if opposite else set()))
                    assert steps not in checked and steps in orbit
                    literal(steps, orbit[steps][1], n)
                    checked.add(steps)
        assert checked == set(orbit) and len(checked) == case['raw_connection_sets']
        verified.append({'order': n, 'connection_sets': len(checked),
                         'classes': len(case['records']), 'witness_size': target,
                         'subsets_inspected': len(checked)*(1 << target)})
    bounds = []
    for n, steps, expected in ((23, {1, 3, 8, 15, 20, 22}, 7),
                               (28, {1, 3, 8, 14, 20, 25, 27}, 8),
                               (38, {1, 3, 5, 12, 19, 26, 33, 35, 37}, 9)):
        adjacency = circulant(n, steps)
        assert all(not(adjacency[u] & adjacency[v]) for u in range(n)
                   for v in range(u+1, n) if adjacency[u] >> v & 1)
        alpha, leaves = independence(adjacency)
        assert alpha == expected
        bounds.append({'order': n, 'alpha': alpha, 'maximal_independent_sets': leaves})
    old = circulant(38, {1, 3, 5, 12, 19, 26, 33, 35, 37})
    alpha36, leaves36 = independence([a & ((1 << 36)-1) for a in old[:36]])
    assert alpha36 == 9
    bounds.append({'order': 36, 'alpha': alpha36, 'maximal_independent_sets': leaves36})
    lifted = old+[old[0] | (1 << 39), (1 << 38) | (1 << 40), old[1] | (1 << 39)]
    for v in range(38):
        if old[0] >> v & 1:
            lifted[v] |= 1 << 38
        if old[1] >> v & 1:
            lifted[v] |= 1 << 40
    assert all(not(lifted[u] & lifted[v]) for u in range(41)
               for v in range(u+1, 41) if lifted[u] >> v & 1)
    alpha41, leaves41 = independence(lifted)
    assert alpha41 == 10
    bounds.append({'order': 41, 'alpha': alpha41, 'maximal_independent_sets': leaves41})
    result = {'cases': verified, 'triangle_free_upper_bound_examples': bounds,
              'all_checks_passed': True, 'scope': 'Four finite circulant families excluded; full151 remains open.'}
    (HERE / 'erdos151-circulant-jumps-verification.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

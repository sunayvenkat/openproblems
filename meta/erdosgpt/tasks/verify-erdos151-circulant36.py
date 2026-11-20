"""Independently expand every recorded orbit and check all4048 step sets.

Uses no graph package or canonical-minimum routine. For each nine-vertex
witness, all512 subsets are inspected directly for being a maximal clique.
"""

import itertools
import json
import math
from pathlib import Path


HERE = Path(__file__).resolve().parent


def check(steps, chosen, n=36):
    size = len(chosen)
    assert size == len(set(chosen))
    assert all(0 <= v < n for v in chosen)
    adjacency = [sum(1 << ((v+s) % n) for s in steps) for v in chosen]
    local = [sum(1 << j for j, w in enumerate(chosen) if adjacency[i] >> w & 1)
             for i in range(size)]
    clique = [False]*(1 << size)
    common = [0]*(1 << size)
    clique[0] = True
    common[0] = (1 << n)-1
    for mask in range(1, 1 << size):
        bit = mask & -mask
        i = bit.bit_length()-1
        rest = mask ^ bit
        clique[mask] = clique[rest] and rest & ~local[i] == 0
        common[mask] = common[rest] & adjacency[i]
        assert not(clique[mask] and mask.bit_count() >= 2 and not common[mask]), (steps, chosen, mask)


def main():
    data = json.loads((HERE / 'erdos151-circulant36.json').read_text(encoding='utf-8'))
    units = [u for u in range(1, 36) if math.gcd(u, 36) == 1]
    orbits = {}
    for index, row in enumerate(data['records']):
        steps = set(row['positive_steps']) | {36-s for s in row['positive_steps']}
        if row['opposite']:
            steps.add(18)
        assert len(steps) == row['degree'] <= 8
        for u in units:
            transformed = frozenset(u*s % 36 for s in steps)
            chosen = [u*v % 36 for v in row['clique_free9']]
            assert len(chosen) == 9
            if transformed in orbits:
                assert orbits[transformed][0] == index, 'Duplicate multiplier class'
            orbits[transformed] = index, chosen
    checked = set()
    for degree_pairs in range(5):
        for pairs in itertools.combinations(range(1, 18), degree_pairs):
            for opposite in (0, 1):
                if 2*degree_pairs+opposite > 8:
                    continue
                steps = frozenset(set(pairs) | {36-s for s in pairs} | ({18} if opposite else set()))
                assert steps not in checked and steps in orbits
                check(steps, orbits[steps][1])
                checked.add(steps)
    assert checked == set(orbits) and len(checked) == 4048
    result = {'all_step_sets': len(checked), 'multiplier_classes': len(data['records']),
              'subsets_inspected': 512*len(checked), 'all_witnesses_valid': True,
              'scope': 'Circulant36, degree<=8 only; not a full151 solution.'}
    (HERE / 'erdos151-circulant36-verification.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

"""Check the repair lemma on four explicit perfect difference sets.

These finite checks validate the indexed-conflict accounting, not the
asymptotic discrepancy estimate or the open Sidon-extension problem.
"""

from collections import Counter
from itertools import combinations_with_replacement
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
EXAMPLES = {2: [0, 1, 3], 3: [0, 1, 3, 9],
            4: [0, 1, 4, 14, 16], 5: [0, 1, 3, 8, 12, 18]}


def sidon(values, modulus=None):
    sums = [a+b for a, b in combinations_with_replacement(sorted(values), 2)]
    if modulus:
        sums = [x % modulus for x in sums]
    return len(sums) == len(set(sums))


def main():
    records = []
    checks = 0
    for q, source in EXAMPLES.items():
        modulus = q*q+q+1
        lookup = {}
        for u in source:
            for v in source:
                if u != v:
                    difference = (u-v) % modulus
                    assert difference not in lookup
                    lookup[difference] = (u, v)
        assert set(lookup) == set(range(1, modulus))
        assert sidon(source, modulus)
        minimum_cyclic_deletions = len(source)
        minimum_integer_deletions = len(source)
        external_points = 0
        for x in range(modulus):
            if x in source:
                continue
            external_points += 1
            equations = []
            paired = {}
            singles = []
            for z in source:
                u, v = lookup[(x-z) % modulus]
                assert x+v != z+u or (x not in {z, u} and v not in {z, u})
                assert v not in {z, u}
                quotient, remainder = divmod(z+u-x-v, modulus)
                assert remainder == 0 and quotient in {-1, 0, 1}
                equations.append((z, u, v, quotient))
                paired[z] = u
                singles.append(v)
            assert sorted(paired.values()) == sorted(source)
            assert all(paired[paired[z]] == z for z in source)
            assert max(Counter(singles).values()) <= 2
            assert all(sum(w in {z, u, v} for z, u, v, _ in equations) <= 4
                       for w in source)
            nonwrapping = sum(h == 0 for _, _, _, h in equations)
            negative_wraps = sum(h == -1 for _, _, _, h in equations)
            assert negative_wraps <= x
            for mask in range(1 << len(source)):
                retained = {source[i] for i in range(len(source)) if mask >> i & 1}
                deleted = len(source)-len(retained)
                if sidon(retained | {x}, modulus):
                    assert 4*deleted >= len(source)
                    minimum_cyclic_deletions = min(minimum_cyclic_deletions, deleted)
                if sidon(retained | {x}):
                    assert 4*deleted >= nonwrapping
                    minimum_integer_deletions = min(minimum_integer_deletions, deleted)
                checks += 1
        records.append(dict(q=q, modulus=modulus, source=source,
                            external_points=external_points,
                            minimum_cyclic_deletions=minimum_cyclic_deletions,
                            minimum_integer_deletions=minimum_integer_deletions))
    result = dict(subset_extension_checks=checks, records=records,
                  status='All exact structural and finite subset checks passed.',
                  scope='Four explicit source sets only; not a solution of Erdős44 or357.')
    (HERE/'sidon_repair_checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()

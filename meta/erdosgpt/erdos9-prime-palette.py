"""Constraint-generation search for a finite prime congruence cover.

Random checks find missing constraints; passing them is not a cover certificate.
"""
import argparse
import json
from math import lcm
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path('.research-tools/python').resolve()))
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array
from sympy import n_order, primerange


def run(bound, rounds, seconds, fermat=False):
    started = time.time()
    primes = list(primerange(3, bound + 1))
    if fermat:
        primes = sorted(set(primes) | {65537, 274177})
    tables, columns, choices, step = {}, {}, [], 1
    for p in primes:
        order = int(n_order(2, p))
        table = np.array([pow(2, a, p) for a in range(order)], dtype=np.int64)
        tables[p] = table
        residues = sorted({int((x + y) % p) for x in table for y in table})
        lookup = np.full(p, -1, dtype=np.int32)
        multiplier = pow(2, step, p)
        for r in residues:
            orbit, current = {r}, r * multiplier % p
            while current not in orbit:
                orbit.add(current)
                current = current * multiplier % p
            if r == min(orbit):
                lookup[r] = len(choices)
                choices.append((p, r))
        columns[p] = lookup
        step = lcm(step, order)
    pairs = sorted({(a, a + d) for a in range(256) for d in [0] + [2 ** i for i in range(11)]}
                   | {(a, b) for a in range(24) for b in range(a, 24)})
    rng = np.random.default_rng(141126009)
    records, last_trial, last_trial_pairs = [], None, []
    for round_index in range(rounds):
        left, right = np.array(pairs, dtype=np.int64).T
        rows, cols = [], []
        for pi, p in enumerate(primes):
            table = tables[p]
            residues = (table[left % len(table)] + table[right % len(table)]) % p
            variable = columns[p][residues]
            valid = np.flatnonzero(variable >= 0)
            rows.extend(valid.tolist())
            cols.extend(variable[valid].tolist())
            selected_columns = columns[p][columns[p] >= 0].tolist()
            rows.extend([len(pairs) + pi] * len(selected_columns))
            cols.extend(selected_columns)
        matrix = coo_array((np.ones(len(rows)), (np.array(rows, dtype=np.int32),
                                               np.array(cols, dtype=np.int32))),
                           shape=(len(pairs) + len(primes), len(choices))).tocsc()
        previous = set(last_trial or [])
        objective = np.array([-1. if choice in previous else 0. for choice in choices])
        result = milp(objective, integrality=np.ones(len(choices)),
                      bounds=Bounds(np.zeros(len(choices)), np.ones(len(choices))),
                      constraints=LinearConstraint(matrix, np.ones(matrix.shape[0]),
                          [np.inf] * len(pairs) + [1] * len(primes)),
                      options={'time_limit': seconds, 'mip_rel_gap': 0})
        record = dict(round=round_index + 1, constraints=len(pairs), status=int(result.status),
                      seconds=time.time() - started)
        if result.x is None:
            records.append(record)
            print(json.dumps(record), flush=True)
            break
        trial = [(p, r) for (p, r), x in zip(choices, result.x) if x > .5]
        assert len(trial) == len(primes) and len({p for p, _ in trial}) == len(primes)
        assert all(any((pow(2, a, p) + pow(2, b, p)) % p == r for p, r in trial)
                   for a, b in pairs)
        last_trial = trial
        last_trial_pairs = pairs.copy()
        sample = rng.integers(0, 2 ** 32, size=(100000, 2), dtype=np.int64)
        # Ordinary random pairs undersample the narrow dyadic classes left by Fermat factors.
        for v in range(12):
            start, end = v * 4000, (v + 1) * 4000
            sample[start:end, 1] = sample[start:end, 0] + (2 * sample[start:end, 1] + 1) * 2 ** v
        uncovered = np.ones(len(sample), dtype=bool)
        for p, r in trial:
            table = tables[p]
            uncovered &= (table[sample[:, 0] % len(table)] + table[sample[:, 1] % len(table)]) % p != r
        misses = np.flatnonzero(uncovered)
        record['random_uncovered_pairs'] = len(misses)
        records.append(record)
        print(json.dumps(record), flush=True)
        if not len(misses):
            break
        new_pairs = {tuple(sorted(map(int, sample[i]))) for i in misses[:256]}
        assert not new_pairs & set(pairs)
        pairs = sorted(set(pairs) | new_pairs)
    output = dict(prime_bound=bound, fermat_extra_primes=fermat, primes=primes, choices=len(choices), exponent_period=str(step),
                  records=records, last_sample_feasible_assignment=last_trial,
                  last_assignment_checked_pairs=last_trial_pairs,
                  full_cover_verified=False,
                  scope='Finite sampled necessary constraints only. A sample-feasible assignment is not a full cover, and numerical infeasibility is not independently certified.')
    suffix = '-fermat' if fermat else ''
    Path(f'erdos9-palette-{bound}{suffix}.json').write_text(json.dumps(output, indent=2) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--bound', type=int, default=257)
    parser.add_argument('--rounds', type=int, default=12)
    parser.add_argument('--seconds', type=float, default=15)
    parser.add_argument('--fermat', action='store_true')
    args = parser.parse_args()
    assert args.bound >= 3 and args.rounds > 0 and args.seconds > 0
    run(args.bound, args.rounds, args.seconds, args.fermat)

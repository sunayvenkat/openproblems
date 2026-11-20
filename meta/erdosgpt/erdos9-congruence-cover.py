"""Search finite congruence covers for prime + two powers of two.

A verified cover proves positive density after removing O((log x)^2)
prime-equality exceptions. Solver failure is not a proof of nonexistence.
"""
import argparse
from collections import defaultdict
import json
from math import lcm, prod
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path('.research-tools/python').resolve()))
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_array
from sympy import factorint, isprime, n_order
from sympy.ntheory.modular import crt


def options(period, primes, powers):
    pairs = [(a, b) for a in range(period) for b in range(a, period)] if powers == 2 else list(range(period))
    choices = []
    step = 1
    for p in primes:
        residues = [pow(2, a, p) for a in range(period)]
        covered = defaultdict(list)
        for i, pair in enumerate(pairs):
            r = (residues[pair[0]] + residues[pair[1]]) % p if powers == 2 else residues[pair]
            covered[r].append(i)
        # Shifting both exponents multiplies every selected residue by a power of two.
        multiplier = pow(2, step, p)
        for r, rows in sorted(covered.items()):
            orbit, current = {r}, r * multiplier % p
            while current not in orbit:
                orbit.add(current)
                current = current * multiplier % p
            if r == min(orbit):
                choices.append((p, r, rows))
        step = lcm(step, int(n_order(2, p)))
    return pairs, choices


def verify(period, selected, powers):
    assert len({p for p, _ in selected}) == len(selected)
    assert all(isprime(p) and p > 2 and pow(2, period, p) == 1 for p, _ in selected)
    pairs, _ = options(period, [], powers)
    for pair in pairs:
        if not any(((pow(2, pair[0], p) + pow(2, pair[1], p)) % p if powers == 2
                    else pow(2, pair, p)) == r for p, r in selected):
            return False
    return True


def run(period, seconds, powers):
    started = time.time()
    factors = {int(p): int(e) for p, e in factorint(2 ** period - 1).items()}
    assert all(isprime(p) for p in factors)
    assert prod(p ** e for p, e in factors.items()) == 2 ** period - 1
    primes = sorted(factors)
    pairs, choices = options(period, primes, powers)
    pindex = {p: i + len(pairs) for i, p in enumerate(primes)}
    rows, columns = [], []
    for j, (p, r, covered) in enumerate(choices):
        rows.extend(covered + [pindex[p]])
        columns.extend([j] * (len(covered) + 1))
    matrix = coo_array((np.ones(len(rows)), (np.array(rows, dtype=np.int32),
                                           np.array(columns, dtype=np.int32))),
                       shape=(len(pairs) + len(primes), len(choices))).tocsc()
    lower = np.ones(matrix.shape[0])
    upper = np.array([np.inf] * len(pairs) + [1] * len(primes))
    print(json.dumps(dict(period=period, powers=powers, primes=primes,
                          pairs=len(pairs), choices=len(choices), phase='solving')), flush=True)
    result = milp(np.zeros(len(choices)), integrality=np.ones(len(choices)),
                  bounds=Bounds(np.zeros(len(choices)), np.ones(len(choices))),
                  constraints=LinearConstraint(matrix, lower, upper),
                  options={'time_limit': seconds, 'mip_rel_gap': 0})
    selected = None
    if result.x is not None:
        trial = [(p, r) for (p, r, _), x in zip(choices, result.x) if x > .5]
        if verify(period, trial, powers):
            selected = trial
    record = dict(period=period, powers=powers, factorization=factors,
                  orders={p: int(n_order(2, p)) for p in primes},
                  pairs=len(pairs), choices=len(choices), solver_status=int(result.status),
                  message=result.message, verified_cover=selected,
                  seconds=time.time() - started,
                  scope='All prime divisors of 2^period-1 offered, one residue per prime. No conclusion outside this finite search; infeasibility is not independently certified.')
    record['symmetry'] = 'Simultaneous exponent shifts fix earlier residues after their orders have been included in step; one representative of each remaining orbit suffices.'
    if selected is not None:
        residue, modulus = map(int, crt([2] + [p for p, _ in selected], [1] + [r for _, r in selected]))
        assert residue % 2 == 1 and all(residue % p == r for p, r in selected)
        record.update(residue=residue, modulus=modulus)
    Path(f'erdos9-cover-{period}-{powers}.json').write_text(json.dumps(record, indent=2) + '\n')
    print(json.dumps(record), flush=True)


if __name__ == '__main__':
    # Published one-power covering: exponent periodicity 24.
    control_primes = [3, 5, 7, 13, 17, 241]
    assert verify(24, [(p, 7629217 % p) for p in control_primes], 1)
    assert not verify(24, [(p, 7629217 % p) for p in control_primes], 2)
    # Check the symmetry reduction on a fixed arbitrary vector of residues.
    test_residues = {p: 7629217 % p for p in control_primes}
    step = 1
    for p in control_primes:
        order = int(n_order(2, p))
        shift = min(range(order), key=lambda j: test_residues[p] * pow(2, j * step, p) % p)
        test_residues = {q: r * pow(2, shift * step, q) % q for q, r in test_residues.items()}
        step = lcm(step, order)
    allowed = {(p, r) for p, r, _ in options(24, control_primes, 1)[1]}
    assert all((p, r) in allowed for p, r in test_residues.items())
    assert verify(24, list(test_residues.items()), 1)
    parser = argparse.ArgumentParser()
    parser.add_argument('--period', type=int, default=60)
    parser.add_argument('--seconds', type=float, default=30)
    parser.add_argument('--powers', type=int, choices=[1, 2], default=2)
    args = parser.parse_args()
    assert args.period >= 2 and args.seconds > 0
    run(args.period, args.seconds, args.powers)

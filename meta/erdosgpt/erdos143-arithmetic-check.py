"""Exact finite checks of the rational-block algebra, not an infinite proof.

The toy blocks do not instantiate the analytic weight-selection lemma.
The complete argument is in erdos143-counterexample.tex.
"""
from fractions import Fraction
from math import prod
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent / '.research-tools' / 'python'))
from sympy import nextprime


def minimum_distance(step, target, positive=False):
    lower = target // step
    candidates = (max(1, lower), max(1, lower + 1)) if positive else (lower, lower + 1)
    return min(abs(k * step - target) for k in candidates)


assert minimum_distance(Fraction(2), Fraction(3), True) == 1
assert minimum_distance(Fraction(3), Fraction(6), True) == 0

scale, blocks, private = 48, [], []
for index in range(2):
    current = [a for block in blocks for a in block['points']]
    budget = Fraction(1, 100) - sum((Fraction(1, p) for p in private), Fraction())
    bound = max([scale, *private, budget.denominator // budget.numerator + 1,
                 *[block['q'] * scale * n for block in blocks for n in block['labels']]])
    p = int(nextprime(bound))
    assert p < 2**64
    private.append(p)
    start = max(2 * scale, 4 * p // scale + 1,
                int(max(current, default=Fraction()) // scale) + 2)

    def allowed(n):
        if any(n % prime == 0 for prime in private):
            return False
        for block in blocks:
            modulus = block['p'] * block['q']
            radius = (modulus - 1) // scale
            if min(n % modulus, (-n) % modulus) <= radius:
                return False
        return True

    while not (allowed(start) and allowed(start + 1)):
        start += 1
    labels = [start, start + 1]
    assert labels[1] % labels[0] != 0
    upper = scale * max(labels)
    multiplier, q = 1, 0
    while True:
        q = 1 + multiplier * prod(private)
        displacement = Fraction(upper, p * q - 1)
        if p * q >= 2 * scale and displacement < 1 and all(displacement < Fraction(1, a.denominator) for a in current):
            break
        multiplier += 1
    points = [Fraction(scale * n * p * q, p * q - 1) for n in labels]
    blocks.append(dict(p=p, q=q, labels=labels, points=points))
    assert all(a / p > 4 for a in points)
    assert min(points) > max(current, default=Fraction()) + 1
    assert sum((Fraction(1, prime) for prime in private), Fraction()) < Fraction(1, 100)
    assert all(block['q'] * scale * n % prime for block in blocks for n in block['labels'] for prime in private)

points = [a for block in blocks for a in block['points']]
pair_distances = [minimum_distance(a, b, True) for a in points for b in points if a != b]
assert all(distance > 1 for distance in pair_distances)

first = blocks[0]
modulus = first['p'] * first['q']
radius = (modulus - 1) // scale
step = Fraction(scale * modulus, modulus - 1)
for label in range(modulus):
    bad = min(label, (-label) % modulus) <= radius
    assert bad == (minimum_distance(step, Fraction(scale * label)) <= 1)
assert Fraction(2 * radius + 1, modulus) <= Fraction(3, scale)

new_scale = prod(block['q'] * scale * n for block in blocks for n in block['labels'])
assert new_scale >= 48 and all(new_scale % prime for prime in private)
grid_checks = 0
for block in blocks:
    for a in block['points']:
        for label in range(1, 201):
            if label % block['p']:
                assert minimum_distance(a, Fraction(new_scale * label)) > 4
                grid_checks += 1

result = dict(points=len(points), ordered_pairs_checked=len(pair_distances),
              multiplier_scope='For each ordered pair, the exact nearest positive integer multiplier minimizes the distance over all positive multipliers.',
              minimum_pair_distance=str(min(pair_distances)),
              all_residues_checked_for_first_block=modulus,
              reset_grid_checks=grid_checks,
              private_primes=private,
              scope='Exact local arithmetic only. Toy labels are consecutive integers, not analytic weight certificates. These checks do not prove the infinite theorem; that proof is separate.')
Path('erdos143-arithmetic-check.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))

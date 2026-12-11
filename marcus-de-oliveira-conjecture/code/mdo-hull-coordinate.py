"""Spectral coordinate LP using partial-product hulls instead of n! constraints.

The constraint reduction is exact over real arithmetic. This implementation
uses floating point; no negative search result is a universal MOC proof.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location('hull_search', Path(__file__).with_name('mdo-hull-unitary.py'))
search = importlib.util.module_from_spec(spec)
spec.loader.exec_module(search)
base, np = search.existing, search.np


def coordinate(a, b, unitary, direction, side, index, separation):
    spectrum, other = (a, b) if side == 0 else (b, a)
    transform = unitary if side == 0 else unitary.conj().T
    old, n = spectrum[index], len(a)
    fixed = np.delete(spectrum, index)
    states = {0: np.array([1. + 0j])}
    for mask in range(1, (1 << n) - 1):
        row = mask.bit_count() - 1
        states[mask] = search.hull(np.concatenate([
            (fixed[row] + other[j]) * states[mask ^ (1 << j)]
            for j in range(n) if mask >> j & 1]))
    slopes = [states[((1 << n) - 1) ^ (1 << j)] for j in range(n)]
    constants = np.concatenate([other[j] * slopes[j] for j in range(n)])
    slopes = np.concatenate(slopes)
    spectrum[index] = 0
    zero = base.determinant(spectrum, other, transform)
    spectrum[index] = 1
    slope = base.determinant(spectrum, other, transform) - zero
    spectrum[index] = old
    project = lambda z: (direction.conjugate() * z).real
    constant, x, y = project(zero - constants), project(slope - slopes), project(1j * (slope - slopes))
    angles = 2 * np.pi * np.arange(128) / 128
    rows = [np.column_stack((-x, -y, np.ones(len(x)))),
            np.column_stack((np.cos(angles), np.sin(angles), np.zeros(128)))]
    bounds = [constant, np.full(128, np.cos(np.pi / 128))]
    for j, value in enumerate(spectrum):
        if j == index:
            continue
        normal = np.array([(old - value).real, (old - value).imag]) / abs(old - value)
        rows.append(np.array([[-normal[0], -normal[1], 0]]))
        bounds.append(np.array([-separation - normal @ [value.real, value.imag]]))
    answer = base.linprog([0, 0, -1], A_ub=np.vstack(rows), b_ub=np.concatenate(bounds),
                          bounds=[(None, None)] * 3, method='highs',
                          options={'primal_feasibility_tolerance': 1e-9, 'dual_feasibility_tolerance': 1e-9})
    if not answer.success:
        raise RuntimeError(answer.message)
    new = complex(*answer.x[:2])
    actual = min(constant + x * new.real + y * new.imag)
    before = min(constant + x * old.real + y * old.imag)
    assert abs(actual - answer.x[2]) < 1e-7 and actual >= before - 1e-7
    assert abs(new) <= 1 + 1e-8
    assert min(abs(new - value) for j, value in enumerate(spectrum) if j != index) >= separation - 1e-8
    spectrum[index] = new
    return len(slopes)


def support(a, b, unitary):
    polygon = search.permutation_hull(a, b)
    normals = search.directions(polygon)
    value, scale = base.determinant(a, b, unitary), max(abs(polygon))
    gaps = ((normals.conjugate() * value).real - np.max((normals.conjugate()[:, None] * polygon).real, axis=1)) / scale
    index = int(np.argmax(gaps))
    return float(gaps[index]), normals[index], scale


def self_check():
    search.self_check()
    rng = np.random.default_rng(141126841)
    for n in (4, 5):
        a, b = .5 * (rng.uniform(-1, 1, (2, n)) + 1j * rng.uniform(-1, 1, (2, n)))
        unitary = base.sample_unitary(n, rng, 2)
        permutations = np.array(list(base.itertools.permutations(range(n))))
        gap, normal = base.support(a, b, unitary, permutations)
        check, direction, _ = support(a, b, unitary)
        assert abs(gap - check) < 1e-10
        for side in (0, 1):
            first_a, first_b, next_a, next_b = a.copy(), b.copy(), a.copy(), b.copy()
            base.coordinate(first_a, first_b, unitary, permutations, normal, side, 1, .01)
            coordinate(next_a, next_b, unitary, complex(*normal), side, 1, .01)
            objective = lambda x, y: min((complex(*normal).conjugate() * (base.determinant(x, y, unitary) - base.vertices(x, y, permutations))).real)
            assert abs(objective(first_a, first_b) - objective(next_a, next_b)) < 1e-7


def run(n, samples, cycles, seed):
    self_check()
    rng, beginning = np.random.default_rng(seed), time.time()
    best, best_case, constraints, updates = -np.inf, None, [], 0
    encode = lambda z: np.stack((np.asarray(z).real, np.asarray(z).imag), axis=-1).tolist()
    for sample in range(samples):
        while True:
            a, b = .65 * (rng.uniform(-1, 1, (2, n)) + 1j * rng.uniform(-1, 1, (2, n)))
            if all(min(abs(z[i] - z[j]) for i in range(n) for j in range(i)) >= .1 for z in (a, b)):
                break
        unitary = base.sample_unitary(n, rng, sample)
        for cycle in range(cycles):
            _, direction, _ = support(a, b, unitary)
            for side in rng.permutation(2):
                constraints.append(coordinate(a, b, unitary, direction, side, int(rng.integers(n)), .1))
            _, _, scale = support(a, b, unitary)
            unitary, count = search.ascend(a, b, unitary, direction, scale, 8)
            updates += count
            gap, _, _ = support(a, b, unitary)
            if gap > best:
                best = gap
                best_case = dict(a=encode(a), b=encode(b), unitary=encode(unitary), gap=gap, sample=sample, cycle=cycle)
            if best > 1e-7:
                break
        print(json.dumps(dict(samples=sample + 1, best=best, seconds=time.time() - beginning)), flush=True)
        if best > 1e-7:
            break
    result = dict(order=n, seed=seed, samples=sample + 1, cycles=cycles,
                  coordinate_updates=len(constraints), largest_coordinate_constraint_count=max(constraints),
                  unitary_updates=updates, best_normalized_signed_gap=best, best_case=best_case,
                  seconds=time.time() - beginning,
                  checks='Full-permutation LP optima agree with partial-hull LP for both sides at orders four and five; existing DP, tangent derivative, spectral separation and unitarity checks pass.',
                  scope='Finite floating-point search. No completeness or universal conclusion. Positive candidates require independent exact certification.')
    Path(f'mdo-hull-coordinate-{n}-{seed}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'best_case'}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('order', type=int, choices=range(4, 11))
    parser.add_argument('--samples', type=int, default=20)
    parser.add_argument('--cycles', type=int, default=12)
    parser.add_argument('--seed', type=int, default=141126841)
    args = parser.parse_args()
    assert args.samples > 0 and args.cycles > 0
    run(args.order, args.samples, args.cycles, args.seed)

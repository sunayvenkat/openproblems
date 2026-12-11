"""MOC search using convex-hull dynamic programming and unitary ascent.

The DP identity is exact; its implementation and this search use floating point.
A positive numerical candidate still needs an independent exact certificate.
"""
import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location('spectral', Path(__file__).with_name('mdo-spectral-lp.py'))
existing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(existing)
np, ConvexHull = existing.np, existing.ConvexHull


def hull(values):
    points = np.unique(np.column_stack((values.real, values.imag)), axis=0)
    if len(points) <= 2:
        return points[:, 0] + 1j * points[:, 1]
    centered = points - points[0]
    _, singular, axes = np.linalg.svd(centered, full_matrices=False)
    if singular[1] <= 1e-12 * max(singular[0], 1e-100):
        projection = centered @ axes[0]
        points = points[[np.argmin(projection), np.argmax(projection)]]
    else:
        points = points[ConvexHull(points).vertices]
    return points[:, 0] + 1j * points[:, 1]


def permutation_hull(a, b):
    states = {0: np.array([1. + 0j])}
    for mask in range(1, 1 << len(a)):
        row = mask.bit_count() - 1
        products = [(a[row] + b[j]) * states[mask ^ (1 << j)]
                    for j in range(len(a)) if mask >> j & 1]
        states[mask] = hull(np.concatenate(products))
    return states[(1 << len(a)) - 1]


def directions(polygon):
    if len(polygon) <= 2:
        vector = polygon[-1] - polygon[0] if len(polygon) == 2 else 1.
        vector = vector / abs(vector) if vector else 1.
        return np.array([vector, -vector, 1j * vector, -1j * vector])
    edges = np.roll(polygon, -1) - polygon
    return -1j * edges / abs(edges)


def retract(unitary, generator, step):
    identity = np.eye(len(unitary))
    return np.linalg.solve(identity - step * generator / 2,
                           (identity + step * generator / 2) @ unitary)


def gradient(a, b, unitary, direction, scale):
    transformed = (unitary * b) @ unitary.conj().T
    matrix = np.diag(a) + transformed
    value = np.linalg.det(matrix)
    try:
        adjugate = value * np.linalg.inv(matrix)
    except np.linalg.LinAlgError:
        adjugate = np.array([[(-1) ** (i + j) * np.linalg.det(
            np.delete(np.delete(matrix, j, axis=0), i, axis=1))
            for j in range(len(a))] for i in range(len(a))])
    differential = direction.conjugate() * (transformed @ adjugate - adjugate @ transformed) / scale
    generator = -(differential - differential.conj().T) / 2
    return float((direction.conjugate() * value).real / scale), generator, differential


def ascend(a, b, unitary, direction, scale, steps):
    completed = 0
    for _ in range(steps):
        value, generator, _ = gradient(a, b, unitary, direction, scale)
        norm = np.linalg.norm(generator)
        if norm < 1e-11:
            break
        generator /= norm
        step = 1.
        for _ in range(20):
            trial = retract(unitary, generator, step)
            new = (direction.conjugate() * existing.determinant(a, b, trial)).real / scale
            if new >= value + .01 * step * norm:
                break
            step *= .5
        else:
            break
        unitary = trial
        completed += 1
        if new - value < 1e-12:
            break
    assert np.linalg.norm(unitary @ unitary.conj().T - np.eye(len(a))) < 1e-9
    return unitary, completed


def self_check():
    rng = np.random.default_rng(141126)
    for n in (2, 4, 6, 7):
        a, b = rng.normal(size=(2, n)) + 1j * rng.normal(size=(2, n))
        polygon = permutation_hull(a, b)
        products = existing.vertices(a, b, np.array(list(itertools.permutations(range(n)))))
        tests = np.exp(2j * np.pi * np.arange(131) / 131)
        expected = np.max((tests.conj()[:, None] * products).real, axis=1)
        actual = np.max((tests.conj()[:, None] * polygon).real, axis=1)
        assert np.max(abs(expected - actual)) < 1e-10 * max(1., max(abs(products)))
    a, b = rng.normal(size=(2, 4)) + 1j * rng.normal(size=(2, 4))
    unitary = existing.sample_unitary(4, rng, 2)
    raw = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    tangent = (raw - raw.conj().T) / 2
    direction = .6 + .8j
    _, generator, differential = gradient(a, b, unitary, direction, 1.)
    expected = (np.trace(differential @ tangent)).real
    epsilon = 1e-6
    plus = existing.determinant(a, b, retract(unitary, tangent, epsilon))
    minus = existing.determinant(a, b, retract(unitary, tangent, -epsilon))
    actual = (direction.conjugate() * (plus - minus)).real / (2 * epsilon)
    assert abs(expected - actual) < 1e-6 * max(1., abs(expected))
    assert abs(np.trace(differential @ generator).real - np.linalg.norm(generator) ** 2) < 1e-8
    line = permutation_hull(np.array([1., 2., 3.]), np.array([-2., 0., 4.]))
    assert len(line) == 2 and max(abs(line.imag)) == 0


def run(n, samples, starts, steps, seed):
    self_check()
    rng, beginning = np.random.default_rng(seed), time.time()
    best, best_case, updates = -np.inf, None, 0
    encode = lambda z: np.stack((z.real, z.imag), axis=-1).tolist()
    records = []
    for sample in range(samples):
        if sample % 3 == 0:
            raw = rng.choice(np.arange(-80, 81), size=2 * n, replace=False) / 29
            circle = (1 + 1j * raw) / (1 - 1j * raw)
            radial = 1 + rng.normal(0, .12, 2 * n)
            a, b = circle[:n] * radial[:n], -circle[n:] * radial[n:]
            family = 'perturbed common circle'
        else:
            raw = rng.integers(-15, 16, size=(2, n, 2))
            a, b = (raw[:, :, 0] + 1j * raw[:, :, 1]) / 16
            family = 'Gaussian integer spectra / 16'
        tick = time.time()
        polygon = permutation_hull(a, b)
        normals = directions(polygon)
        scale = max(float(max(abs(polygon))), 1e-100)
        supports = np.max((normals.conj()[:, None] * polygon).real, axis=1)
        local_best = -np.inf
        for start in range(starts):
            unitary = existing.sample_unitary(n, rng, start)
            value = existing.determinant(a, b, unitary)
            gaps = ((normals.conj() * value).real - supports) / scale
            direction_index = int(np.argmax(gaps)) if start % 2 == 0 else int(rng.integers(len(normals)))
            unitary, count = ascend(a, b, unitary, normals[direction_index], scale, steps)
            updates += count
            value = existing.determinant(a, b, unitary)
            gaps = ((normals.conj() * value).real - supports) / scale
            index = int(np.argmax(gaps))
            gap = float(gaps[index])
            local_best = max(local_best, gap)
            if gap > best:
                best = gap
                best_case = dict(a=encode(a), b=encode(b), unitary=encode(unitary),
                                 determinant=encode(value), direction=encode(normals[index]),
                                 support=float(supports[index]), scale=scale, gap=gap,
                                 sample=sample, start=start, family=family)
            if best > 1e-7:
                break
        record = dict(sample=sample + 1, hull_vertices=len(polygon), family=family,
                      local_best=local_best, global_best=best, seconds=time.time() - tick)
        records.append(record)
        print(json.dumps(record), flush=True)
        if best > 1e-7:
            break
    result = dict(order=n, seed=seed, samples=len(records), starts=starts, step_limit=steps,
                  ascent_updates=updates, best_normalized_signed_gap=best, best_case=best_case,
                  records=records, seconds=time.time() - beginning,
                  checks='DP support equals full permutation enumeration through order seven; unitary tangent derivative and ascent sign checked; final unitarity checked.',
                  scope='Finite floating-point fixed-spectra search, with no global-optimality or universal claim. A positive candidate requires exact independent verification.')
    Path(f'mdo-hull-unitary-{n}-{seed}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('best_case', 'records')}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('order', type=int, choices=range(2, 15))
    parser.add_argument('--samples', type=int, default=20)
    parser.add_argument('--starts', type=int, default=8)
    parser.add_argument('--steps', type=int, default=150)
    parser.add_argument('--seed', type=int, default=141126130)
    args = parser.parse_args()
    assert args.samples > 0 and args.starts > 0 and args.steps > 0
    run(args.order, args.samples, args.starts, args.steps, args.seed)

"""Finite MOC counterexample search with fixed unitaries and spectral LP steps."""
import argparse
import itertools
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).parent / '.research-tools' / 'python'))
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull


def vertices(a, b, permutations):
    return np.prod(a[None, :] + b[permutations], axis=1)


def determinant(a, b, unitary):
    return np.linalg.det(np.diag(a) + (unitary * b) @ unitary.conj().T)


def support(a, b, unitary, permutations):
    products = vertices(a, b, permutations)
    points = np.column_stack((products.real, products.imag))
    polygon = points[ConvexHull(points).vertices]
    edges = np.roll(polygon, -1, axis=0) - polygon
    normals = np.column_stack((edges[:, 1], -edges[:, 0]))
    normals /= np.linalg.norm(normals, axis=1)[:, None]
    value = determinant(a, b, unitary)
    gaps = normals @ np.array([value.real, value.imag]) - np.max(normals @ points.T, axis=1)
    index = np.argmax(gaps)
    return gaps[index] / np.max(np.abs(products)), normals[index]


def coordinate(a, b, unitary, permutations, direction, side, index, separation):
    spectrum = a if side == 0 else b
    old = spectrum[index]

    def evaluate(z):
        spectrum[index] = z
        return determinant(a, b, unitary) - vertices(a, b, permutations)

    zero, one, imaginary = evaluate(0), evaluate(1), evaluate(1j)
    slope = one - zero
    assert np.max(np.abs(imaginary - zero - 1j * slope)) < 1e-9
    project = lambda z: direction[0] * z.real + direction[1] * z.imag
    constant, x, y = project(zero), project(slope), project(1j * slope)
    spectrum[index] = old
    # The polygon and supporting half-planes keep every LP step in the allowed set.
    angles = 2 * np.pi * np.arange(128) / 128
    disc = np.column_stack((np.cos(angles), np.sin(angles), np.zeros(128)))
    rows = [np.column_stack((-x, -y, np.ones(len(x)))), disc]
    bounds = [constant, np.full(128, np.cos(np.pi / 128))]
    for j, other in enumerate(spectrum):
        if j == index:
            continue
        offset = old - other
        assert abs(offset) >= separation - 1e-8
        normal = np.array([offset.real, offset.imag]) / abs(offset)
        rows.append(np.array([[-normal[0], -normal[1], 0]]))
        bounds.append(np.array([-separation - normal @ [other.real, other.imag]]))
    answer = linprog([0, 0, -1], A_ub=np.vstack(rows), b_ub=np.concatenate(bounds),
                     bounds=[(None, None)] * 3, method='highs',
                     options={'primal_feasibility_tolerance': 1e-9,
                              'dual_feasibility_tolerance': 1e-9})
    if not answer.success:
        raise RuntimeError(answer.message)
    new = complex(*answer.x[:2])
    actual = np.min(project(evaluate(new)))
    expected = answer.x[2]
    before = np.min(constant + x * old.real + y * old.imag)
    assert abs(actual - expected) < 1e-7
    assert actual >= before - 1e-7
    assert abs(new) <= 1 + 1e-8
    minimum_distance = min(abs(new - other) for j, other in enumerate(spectrum) if j != index)
    assert minimum_distance >= separation - 1e-8, (minimum_distance, answer.ineqlin.residual.min())
    return float(actual - before)


def circle_volume(a, b):
    z = np.r_[a[:3], -b[0]]
    return np.linalg.det(np.column_stack((abs(z) ** 2, z.real, z.imag, np.ones(4))))


def sample_unitary(n, rng, trial):
    if trial % 3 == 0:
        indices = np.arange(n)
        unitary = np.exp(2j * np.pi * np.outer(indices, indices) / n) / np.sqrt(n)
    elif n == 6 and trial % 3 == 1:
        # Symmetric Paley conference matrix on infinity and F_5.
        residues = {1, 4}
        conference = np.zeros((6, 6))
        conference[0, 1:] = conference[1:, 0] = 1
        for i in range(5):
            for j in range(5):
                if i != j:
                    conference[i + 1, j + 1] = 1 if (i - j) % 5 in residues else -1
        assert np.array_equal(conference @ conference, 5 * np.eye(6))
        t = rng.uniform(.15, 1.2)
        unitary = (np.eye(n) + 1j * t * conference) / np.sqrt(1 + 5 * t * t)
    else:
        unitary, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
    assert np.linalg.norm(unitary @ unitary.conj().T - np.eye(n)) < 1e-12
    return unitary


def run(n, restarts, rounds, seed):
    start = time.time()
    rng = np.random.default_rng(seed)
    permutations = np.array(list(itertools.permutations(range(n))))
    fixture = np.arange(1, n + 1) + 1j * np.arange(n)
    assert abs(determinant(fixture, fixture, np.eye(n)) - np.prod(2 * fixture)) < 1e-7
    best, witness, updates, completed = -np.inf, None, 0, 0
    for trial in range(restarts):
        while True:
            a, b = .65 * (rng.uniform(-1, 1, (2, n)) + 1j * rng.uniform(-1, 1, (2, n)))
            if abs(circle_volume(a, b)) < .02:
                continue
            if all(all(abs(z[i] - z[j]) >= .12 for i in range(n) for j in range(i)) for z in (a, b)):
                break
        unitary = sample_unitary(n, rng, trial)
        for round_index in range(rounds):
            previous, direction = support(a, b, unitary, permutations)
            coordinates = list(range(3, n)) + list(range(n + 1, 2 * n))
            if round_index % 2:
                coordinates.reverse()
            for variable in coordinates:
                coordinate(a, b, unitary, permutations, direction,
                           int(variable >= n), variable % n, .12)
                updates += 1
            gap, direction = support(a, b, unitary, permutations)
            if gap > best:
                best = float(gap)
                encode = lambda z: np.stack((z.real, z.imag), axis=-1).tolist()
                witness = dict(a=encode(a), b=encode(b), unitary=encode(unitary),
                               gap=best, circle_volume=float(circle_volume(a, b)), trial=trial)
            if best > 1e-6 or abs(gap - previous) < 1e-10:
                break
        completed += 1
        if completed % 25 == 0 or best > 1e-6:
            print(json.dumps(dict(completed=completed, best=best, seconds=time.time() - start)), flush=True)
        if best > 1e-6:
            break
    result = dict(order=n, seed=seed, completed=completed, coordinate_updates=updates,
                  best_normalized_signed_gap=best, best_case=witness, seconds=time.time() - start,
                  families='Fourier, random complex QR; order six also Paley conference',
                  checks='Unitarity, affine pencil, direct determinants, LP value, monotonicity, disc and spectral separation checked.',
                  scope='Finite floating-point search with fixed unitaries and three a-values plus one b-value pinned. No completeness, global optimality or exact counterexample certificate.')
    path = Path(f'mdo-spectral-lp-{n}-{seed}.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'best_case'}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('order', type=int, choices=[4, 5, 6])
    parser.add_argument('--restarts', type=int, default=250)
    parser.add_argument('--rounds', type=int, default=20)
    parser.add_argument('--seed', type=int, default=131126)
    args = parser.parse_args()
    assert args.restarts > 0 and args.rounds > 0
    run(args.order, args.restarts, args.rounds, args.seed)

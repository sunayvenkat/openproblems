"""Test a necessary first-order MOC condition at a common-circle spectrum.

A strict separating jet is converted to an actual finite spectral perturbation.
An unsuccessful finite test does not prove the jet condition or MOC.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location('spectral', Path(__file__).with_name('mdo-spectral-lp.py'))
existing = importlib.util.module_from_spec(spec)
spec.loader.exec_module(existing)
np, linprog = existing.np, existing.linprog


def jets(a, b, unitary, permutations):
    n = len(a)
    products = existing.vertices(a, b, permutations)
    phase = products[0] / abs(products[0])
    matrix = np.diag(a) + (unitary * b) @ unitary.conj().T
    value = np.linalg.det(matrix)
    assert np.max(abs((products / phase).imag)) < 1e-9
    assert abs((value / phase).imag) < 1e-9
    vertex_derivatives = np.zeros((len(products), 2 * n), dtype=complex)
    actual_derivatives = np.zeros(2 * n, dtype=complex)
    for i in range(n):
        other = np.prod(a[None, np.arange(n) != i] + b[permutations[:, np.arange(n) != i]], axis=1)
        vertex_derivatives[:, i] = a[i] * other
        vertex_derivatives[np.arange(len(products)), n + permutations[:, i]] = b[permutations[:, i]] * other
        minor = np.delete(np.delete(matrix, i, axis=0), i, axis=1)
        actual_derivatives[i] = a[i] * np.linalg.det(minor)
        rank_one = b[i] * np.outer(unitary[:, i], unitary[:, i].conj())
        actual_derivatives[n + i] = np.linalg.det(matrix + rank_one) - value
        test = .3 + .2j
        assert abs(np.linalg.det(matrix + test * rank_one) - value - test * actual_derivatives[n + i]) < 1e-8
    assert abs(np.sum(actual_derivatives) - n * value) < 1e-8
    assert np.max(abs(vertex_derivatives.sum(axis=1) - n * products)) < 1e-8
    points = np.column_stack(((products / phase).real, (vertex_derivatives / phase).imag))
    point = np.r_[(value / phase).real, (actual_derivatives / phase).imag]
    scale = max(np.max(abs(points)), np.max(abs(point)), 1e-12)
    points, point = points / scale, point / scale
    answer = linprog(np.r_[-point, 1], A_ub=np.column_stack((points, -np.ones(len(points)))),
                     b_ub=np.zeros(len(points)), bounds=[(-1, 1)] * len(point) + [(None, None)],
                     method='highs', options={'primal_feasibility_tolerance': 1e-9,
                                             'dual_feasibility_tolerance': 1e-9})
    if not answer.success:
        raise RuntimeError(answer.message)
    normal = answer.x[:-1]
    gap = point @ normal - np.max(points @ normal)
    assert abs(gap + answer.fun) < 1e-7
    assert gap >= -1e-8
    return float(gap), normal, phase


def run(n, samples, seed):
    start = time.time()
    rng = np.random.default_rng(seed)
    permutations = np.array(list(existing.itertools.permutations(range(n))))
    best, candidate = 0., None
    encode = lambda z: np.stack((z.real, z.imag), axis=-1).tolist()
    for trial in range(samples):
        parameters = rng.choice(np.arange(-40, 41), size=2 * n, replace=False)
        t = parameters / 11
        circle = (1 + 1j * t) / (1 - 1j * t)
        a, b = circle[:n], -circle[n:]
        raw = rng.integers(-8, 9, (n, n)) + 1j * rng.integers(-8, 9, (n, n))
        hermitian = raw + raw.conj().T
        h = hermitian / 8
        unitary = (np.eye(n) + 1j * h) @ np.linalg.inv(np.eye(n) - 1j * h)
        assert np.linalg.norm(unitary @ unitary.conj().T - np.eye(n)) < 1e-12
        if trial == 0:
            assert jets(a, b, np.eye(n), permutations)[0] < 1e-8
        gap, normal, phase = jets(a, b, unitary, permutations)
        best = max(best, gap)
        if gap > 1e-7:
            lam, radial = normal[0], normal[1:]
            for exponent in range(2, 9):
                epsilon = 10. ** -exponent
                perturbed_a, perturbed_b = a * (1 + epsilon * radial[:n]), b * (1 + epsilon * radial[n:])
                direction = phase * (epsilon * lam + 1j)
                actual = existing.determinant(perturbed_a, perturbed_b, unitary)
                products = existing.vertices(perturbed_a, perturbed_b, permutations)
                finite_gap = (direction.conjugate() * actual).real - np.max((direction.conjugate() * products).real)
                if finite_gap > 1e-9:
                    candidate = dict(parameters=parameters.tolist(), parameter_denominator=11,
                                     hermitian_numerator=encode(hermitian), hermitian_denominator=8,
                                     unitary=encode(unitary), radial=radial.tolist(), lam=float(lam),
                                     epsilon=epsilon, jet_gap=gap, finite_gap=float(finite_gap), trial=trial)
                    break
            if candidate:
                break
        if (trial + 1) % 250 == 0:
            print(json.dumps(dict(samples=trial + 1, best=best, seconds=time.time() - start)), flush=True)
    result = dict(order=n, seed=seed, completed=trial + 1, best_jet_separation=best,
                  candidate=candidate, seconds=time.time() - start,
                  scope='Finite floating-point common-circle first-order separation search. A positive finite candidate needs exact rational verification; no universal conclusion follows from no candidate.')
    Path(f'mdo-circle-tangent-{n}-{seed}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('order', type=int, choices=[4, 5, 6])
    parser.add_argument('--samples', type=int, default=2000)
    parser.add_argument('--seed', type=int, default=131126)
    args = parser.parse_args()
    assert args.samples > 0
    run(args.order, args.samples, args.seed)

"""Marcus tests on three internally disjoint paths with common endpoints.

Every edge carries a binary quadratic, hence a split block of size two.
Two Gaussian tensor networks evaluate the original and block permanents.
"""
import argparse
import importlib.util
import itertools
import json
import math
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location(
    "interpolation", Path(__file__).with_name("marcus-gaussian-interpolation.py"))
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
np, la = old.np, old.la
from scipy import optimize


def junction(degree, count):
    states = list(itertools.product(range(degree + 1), repeat=2))
    tensor = np.zeros((len(states),) * count)
    for indices in itertools.product(range(len(states)), repeat=count):
        left, right = (sum(states[i][j] for i in indices) for j in (0, 1))
        if left == right:
            tensor[indices] = math.factorial(left)
    return states, tensor


DATA = {d: (junction(d, 2)[0], junction(d, 2)[1], junction(d, 3)[1])
        for d in (1, 2)}


def edge(coefficients, denominator):
    degree = 1 if denominator else 2
    states = DATA[degree][0]
    lookup = {s: i for i, s in enumerate(states)}
    e = np.zeros((len(states), len(states)), complex)
    if denominator:
        a, b, c = coefficients
        for s, x in enumerate((np.sqrt(2) * a, np.sqrt(2) * c)):
            for t, y in enumerate((np.sqrt(2) * a, np.sqrt(2) * c)):
                e[lookup[1-s, 1-t], lookup[s, t]] += x * np.conj(y)
        e[lookup[0, 0], lookup[0, 0]] += abs(b)**2
    else:
        for s, x in enumerate(coefficients):
            for t, y in enumerate(coefficients):
                e[lookup[2-s, 2-t], lookup[s, t]] = x * np.conj(y)
    return e


def normalize(matrix):
    scale = abs(matrix).max()
    assert scale > 0 and np.isfinite(scale)
    return matrix / scale, math.log(scale)


def matrix_power(matrix, power):
    matrix, log_scale = normalize(matrix)
    result, result_scale = np.eye(len(matrix)), 0.0
    while power:
        if power & 1:
            result, extra = normalize(result @ matrix)
            result_scale += log_scale + extra
        power //= 2
        if power:
            matrix, extra = normalize(matrix @ matrix)
            log_scale = 2 * log_scale + extra
    return result, result_scale


def moment(coefficients, lengths, denominator):
    degree = 1 if denominator else 2
    _, internal, terminal = DATA[degree]
    paths, total_scale = [], 0.0
    for coefficient, length in zip(coefficients, lengths):
        e = edge(coefficient, denominator)
        power, scale = matrix_power(internal @ e, length - 1)
        path, extra = normalize(e @ power)
        paths.append(path)
        total_scale += scale + extra
    transformed = np.einsum('abc,ad,be,cf->def', terminal, *paths, optimize=True)
    value = np.sum(transformed * terminal)
    assert value.real > 0 and abs(value.imag) < 1e-7 * value.real, value
    return math.log(value.real) + total_scale


def evaluate(coefficients, lengths):
    return moment(coefficients, lengths, False) - moment(coefficients, lengths, True)


def direct(coefficients, lengths):
    edges, vertex = [], 2
    for coefficient, length in zip(coefficients, lengths):
        path = [0] + list(range(vertex, vertex + length - 1)) + [1]
        vertex += length - 1
        edges.extend((u, v, coefficient) for u, v in zip(path, path[1:]))
    pol = old.base.Polynomials(vertex, 2, len(edges))
    forms = np.zeros((len(edges), len(pol.basis(2))), complex)
    for i, (u, v, coefficient) in enumerate(edges):
        for s, c in enumerate(coefficient):
            alpha = [0] * vertex
            alpha[u], alpha[v] = 2-s, s
            forms[i, pol.basis(2).index(tuple(alpha))] = c * (np.sqrt(2) if s != 1 else 1)
    f = pol.product(forms)
    return np.vdot(f, f).real, old.base.permanent(forms.conj() @ forms.T).real


def check():
    rng = np.random.default_rng(131126)
    for lengths in ((2, 2, 2), (2, 2, 3)):
        for _ in range(2):
            coefficients = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
            p, q = direct(coefficients, lengths)
            assert abs(moment(coefficients, lengths, False) - math.log(p)) < 1e-9
            assert abs(moment(coefficients, lengths, True) - math.log(q)) < 1e-9
    print(json.dumps({"self_check": "both networks agree with independent Fock and permanent expansions"}), flush=True)


def run(samples, refinements, seed):
    check()
    start = time.time()
    rng = np.random.default_rng(seed)
    candidates, best = [], None
    for trial in range(samples):
        lengths = rng.choice((2, 3, 4, 5, 8, 12, 20, 32, 50, 100, 200), size=3)
        magnitudes = np.exp(rng.uniform(-5, 5, size=(3, 2)))
        holonomy = rng.uniform(-np.pi, np.pi, size=3) / lengths
        phase = rng.uniform(-np.pi, np.pi, size=3)
        # Half the samples have real local coefficients after a vertex phase change.
        if trial % 2:
            phase[:] = 0
        coefficients = np.stack((np.ones(3),
                                 magnitudes[:, 0] * np.exp(1j*(holonomy/2 + phase)),
                                 magnitudes[:, 1] * np.exp(1j*holonomy)), axis=1)
        coefficients /= la.norm(coefficients, axis=1)[:, None]
        gap = evaluate(coefficients, lengths)
        candidates.append((gap, tuple(int(x) for x in lengths), coefficients.copy()))
        if best is None or gap < best[0]:
            best = candidates[-1]
            print(json.dumps({"trial": trial, "log_ratio": gap, "lengths": best[1]}), flush=True)
        if gap < -1e-7:
            break
    for index, (_, lengths, coefficients) in enumerate(sorted(candidates, key=lambda x: x[0])[:refinements]):
        def unpack(x):
            c = x[:9].reshape(3, 3) + 1j*x[9:].reshape(3, 3)
            return c / la.norm(c, axis=1)[:, None]
        x = np.r_[coefficients.real.ravel(), coefficients.imag.ravel()]
        result = optimize.minimize(lambda x: evaluate(unpack(x), lengths), x,
                                   method='L-BFGS-B', options={'maxiter': 150, 'ftol': 1e-12})
        c = unpack(result.x)
        gap = evaluate(c, lengths)
        if gap < best[0]:
            best = gap, lengths, c
            print(json.dumps({"refinement": index, "log_ratio": gap, "lengths": lengths}), flush=True)
        if gap < -1e-7:
            break
    gap, lengths, coefficients = best
    output = {"samples": len(candidates), "refinements_requested": refinements,
              "seed": seed, "log_ratio": gap, "lengths": lengths,
              "coefficients": np.stack((coefficients.real, coefficients.imag), axis=-1).tolist(),
              "seconds": time.time() - start,
              "scope": "Finite floating-point search of split quadratics on simple theta graphs; strict violations require exact certification."}
    path = Path(f'marcus-theta-transfer-{seed}.json')
    path.write_text(json.dumps(output, indent=2))
    print(json.dumps({"file": str(path), "log_ratio": gap, "seconds": output['seconds']}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=3000)
    parser.add_argument('--refine', type=int, default=15)
    parser.add_argument('--seed', type=int, default=131126)
    args = parser.parse_args()
    assert args.samples > 0 and args.refine >= 0
    run(args.samples, args.refine, args.seed)

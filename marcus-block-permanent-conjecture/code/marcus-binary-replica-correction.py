"""Test the Gaussian-limit route using binary-quadratic replica cumulants.

A negative value would obstruct the stronger polynomial route; it would not
itself be a split-form Marcus counterexample.
"""
import argparse
import importlib.util
import json
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "interpolation", Path(__file__).with_name("marcus-gaussian-interpolation.py"))
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
np, la = old.np, old.la


def derivatives(pol, matrix, degree):
    matrix = np.asarray(matrix)
    if matrix.ndim == 1:
        matrix = matrix[:, None]
    target = {a: i for i, a in enumerate(pol.basis(degree - 2))}
    result = {}
    for a, b in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)):
        out = np.zeros((len(target), matrix.shape[1]), complex)
        for i, alpha in enumerate(pol.basis(degree)):
            beta = list(alpha)
            factor = beta[a]
            beta[a] -= 1
            factor *= beta[b]
            beta[b] -= 1
            if min(beta) >= 0:
                out[target[tuple(beta)]] = np.sqrt(factor) * matrix[i]
        result[a, b] = out
    return result


def correction(pol, matrix, degree):
    d = derivatives(pol, matrix, degree)
    result = sum(weight * d[pair].conj().T @ d[pair]
                 for pair, weight in (((0, 0), 1), ((2, 2), 1),
                                      ((0, 1), 2), ((1, 2), 2), ((1, 1), .5)))
    result += d[0, 2].conj().T @ d[1, 1] + d[1, 1].conj().T @ d[0, 2]
    assert la.norm(result - result.conj().T) < 1e-8 * max(1, la.norm(result))
    return (result + result.conj().T) / 2


def value(pol, forms):
    f = pol.product(forms)
    return correction(pol, f, pol.m)[0, 0].real / np.vdot(f, f).real


def check():
    pol = old.base.Polynomials(3, 1, 2)
    f = np.zeros(len(pol.basis(2)), complex)
    f[pol.basis(2).index((1, 0, 1))] = 1
    f[pol.basis(2).index((0, 2, 0))] = -np.sqrt(2)
    assert abs(correction(pol, f, 2)[0, 0] + 2) < 1e-12
    rng = np.random.default_rng(20261113)
    forms = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    pol = old.base.Polynomials(3, 1, 3)
    product = pol.product(forms)
    gaussian = np.vdot(product, product).real

    def replica_moment(copies):
        rep = old.base.Polynomials(2 * copies, 2, 3)
        features = np.zeros((3, len(rep.basis(2))), complex)
        for a in range(copies):
            for j, powers in enumerate(((2, 0), (1, 1), (0, 2))):
                alpha = [0] * (2 * copies)
                alpha[2*a:2*a+2] = powers
                features[j, rep.basis(2).index(tuple(alpha))] = 1 / np.sqrt(copies)
        f = rep.product(forms @ features)
        return np.vdot(f, f).real

    c1 = correction(pol, product, 3)[0, 0].real
    inferred = 4 * replica_moment(2) - replica_moment(1) - 3 * gaussian
    assert abs(c1 - inferred) < 1e-9 * max(1, abs(c1))
    print(json.dumps({"self_check": "negative nonsplit fixture and independent replica expansion agree"}), flush=True)


def run(m, restarts, cycles, seed):
    check()
    rng = np.random.default_rng(seed)
    pol = old.base.Polynomials(3, 1, m)
    best, witness, minima = float("inf"), None, []
    for trial in range(restarts):
        forms = rng.normal(size=(m, 3)) + 1j * rng.normal(size=(m, 3))
        forms /= la.norm(forms, axis=1)[:, None]
        previous = value(pol, forms)
        for cycle in range(cycles):
            for i in rng.permutation(m):
                other = pol.product(np.delete(forms, i, axis=0))
                multiplier = old.multiplier(pol, other, m - 1)
                p = multiplier.conj().T @ multiplier
                c = correction(pol, multiplier, m)
                _, vectors = la.eigh(c, p, subset_by_index=(0, 0), driver="gvx")
                forms[i] = vectors[:, 0] / la.norm(vectors[:, 0])
            result = value(pol, forms)
            assert result <= previous + 1e-8 * max(1, abs(previous))
            if abs(result - previous) < 1e-10:
                break
            previous = result
        minima.append(result)
        if result < best:
            best = result
            witness = np.stack((forms.real, forms.imag), axis=-1).tolist()
            print(json.dumps({"trial": trial, "coefficient": best, "cycle": cycle}), flush=True)
        if best < -1e-7:
            break
    path = Path(f"marcus-binary-replica-correction-{m}-{seed}.json")
    path.write_text(json.dumps({"m": m, "best": best, "minima": minima,
                               "forms": witness, "seed": seed,
                               "scope": "First replica correction only; not a Marcus witness."}, indent=2))
    print(json.dumps({"file": str(path), "best": best}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("m", type=int)
    parser.add_argument("--restarts", type=int, default=100)
    parser.add_argument("--cycles", type=int, default=50)
    parser.add_argument("--seed", type=int, default=131126)
    args = parser.parse_args()
    assert args.m >= 2
    run(args.m, args.restarts, args.cycles, args.seed)

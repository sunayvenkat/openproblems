"""Alternate spectral LP steps and unitary ascent; floating-point search only."""
import argparse
import importlib.util
import json
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location('unitary_search', Path(__file__).with_name('mdo-hull-unitary.py'))
search = importlib.util.module_from_spec(spec)
spec.loader.exec_module(search)
base, np = search.existing, search.np


def run(n, samples, cycles, seed):
    search.self_check()
    rng, beginning = np.random.default_rng(seed), time.time()
    permutations = np.array(list(base.itertools.permutations(range(n))))
    best, best_case, spectral_updates, unitary_updates = -np.inf, None, 0, 0
    encode = lambda z: np.stack((np.asarray(z).real, np.asarray(z).imag), axis=-1).tolist()
    for sample in range(samples):
        while True:
            a, b = .65 * (rng.uniform(-1, 1, (2, n)) + 1j * rng.uniform(-1, 1, (2, n)))
            if all(min(abs(spectrum[i] - spectrum[j]) for i in range(n) for j in range(i)) >= .1
                   for spectrum in (a, b)):
                break
        unitary = base.sample_unitary(n, rng, sample)
        for cycle in range(cycles):
            _, normal = base.support(a, b, unitary, permutations)
            direction = complex(*normal)
            products = base.vertices(a, b, permutations)
            before = (direction.conjugate() * base.determinant(a, b, unitary)).real - max((direction.conjugate() * products).real)
            for variable in rng.permutation(2 * n):
                base.coordinate(a, b, unitary, permutations, normal, int(variable >= n), variable % n, .1)
                spectral_updates += 1
            products = base.vertices(a, b, permutations)
            scale = max(abs(products))
            unitary, completed = search.ascend(a, b, unitary, direction, scale, 5)
            unitary_updates += completed
            after = (direction.conjugate() * base.determinant(a, b, unitary)).real - max((direction.conjugate() * products).real)
            assert after >= before - 2e-7
            gap, _ = base.support(a, b, unitary, permutations)
            if gap > best:
                best = float(gap)
                best_case = dict(a=encode(a), b=encode(b), unitary=encode(unitary), gap=best,
                                 sample=sample, cycle=cycle)
            if best > 1e-7:
                break
        if (sample + 1) % 10 == 0 or best > 1e-7:
            print(json.dumps(dict(samples=sample + 1, best=best, seconds=time.time() - beginning)), flush=True)
        if best > 1e-7:
            break
    result = dict(order=n, seed=seed, samples=sample + 1, cycle_limit=cycles,
                  spectral_updates=spectral_updates, unitary_updates=unitary_updates,
                  best_normalized_signed_gap=best, best_case=best_case, seconds=time.time() - beginning,
                  checks='Existing DP and gradient self-checks; affine spectral LP values, separation and disc checks; directional gap monotonicity and unitarity checks.',
                  scope='Finite floating-point search. No global completeness or universal result. Any positive candidate needs independent exact certification.')
    Path(f'mdo-joint-search-{n}-{seed}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'best_case'}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('order', type=int, choices=[4, 5, 6])
    parser.add_argument('--samples', type=int, default=100)
    parser.add_argument('--cycles', type=int, default=20)
    parser.add_argument('--seed', type=int, default=141126832)
    args = parser.parse_args()
    assert args.samples > 0 and args.cycles > 0
    run(args.order, args.samples, args.cycles, args.seed)

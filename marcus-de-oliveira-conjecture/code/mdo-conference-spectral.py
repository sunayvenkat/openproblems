"""MOC spectral search at the skew-conference unitary family.

The stronger compound-matching conjecture fails in this family. That failure
alone does not decide MOC; the determinant still needs a separating line.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location('spectral', Path(__file__).with_name('mdo-spectral-lp.py'))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
np = base.np


def run(samples, rounds, seed):
    clock = time.time()
    rng = np.random.default_rng(seed)
    conference = np.array([[0, 1, 1, 1], [-1, 0, 1, -1],
                           [-1, -1, 0, 1], [-1, 1, -1, 0]])
    assert np.array_equal(conference.T, -conference)
    assert np.array_equal(conference @ conference, -3 * np.eye(4))
    k = float([r.real for r in np.roots([16, -8, 4, -1]) if abs(r.imag) < 1e-12][0])
    theta = np.arccos(np.sqrt(1 - 3 * k))
    permutations = np.array(list(base.itertools.permutations(range(4))))
    best, case, updates = -np.inf, None, 0
    encode = lambda z: np.stack((z.real, z.imag), axis=-1).tolist()
    for trial in range(samples):
        angle = theta if trial % 3 == 0 else (theta + rng.normal(0, .18) if trial % 3 == 1
                                             else rng.uniform(0, np.pi))
        unitary = np.cos(angle) * np.eye(4) + np.sin(angle) * conference / np.sqrt(3)
        assert np.linalg.norm(unitary @ unitary.T - np.eye(4)) < 1e-12
        while True:
            a, b = .65 * (rng.uniform(-1, 1, (2, 4)) + 1j * rng.uniform(-1, 1, (2, 4)))
            if abs(base.circle_volume(a, b)) >= .02 and all(
                all(abs(z[i] - z[j]) >= .12 for i in range(4) for j in range(i)) for z in (a, b)):
                break
        for step in range(rounds):
            previous, direction = base.support(a, b, unitary, permutations)
            variables = [3, 5, 6, 7] if step % 2 == 0 else [7, 6, 5, 3]
            for variable in variables:
                base.coordinate(a, b, unitary, permutations, direction, int(variable >= 4), variable % 4, .12)
                updates += 1
            gap, direction = base.support(a, b, unitary, permutations)
            if gap > best:
                best = float(gap)
                case = dict(a=encode(a), b=encode(b), unitary=encode(unitary), angle=float(angle),
                            normalized_signed_gap=best, sample=trial, round=step)
            if best > 1e-7 or abs(gap - previous) < 1e-11:
                break
        if (trial + 1) % 25 == 0 or best > 1e-7:
            print(json.dumps(dict(samples=trial + 1, best=best, seconds=time.time() - clock)), flush=True)
        if best > 1e-7:
            break
    output = dict(order=4, seed=seed, samples=trial + 1, coordinate_updates=updates,
                  best_normalized_signed_gap=best, best_case=case, seconds=time.time() - clock,
                  scope='Finite floating-point search in a fixed real orthogonal family. No full MOC result or exact counterexample certificate.')
    Path(f'mdo-conference-spectral-{seed}.json').write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({k:v for k,v in output.items() if k != 'best_case'}), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--samples', type=int, default=500)
    parser.add_argument('--rounds', type=int, default=40)
    parser.add_argument('--seed', type=int, default=141126417)
    args = parser.parse_args()
    assert args.samples > 0 and args.rounds > 0
    run(args.samples, args.rounds, args.seed)

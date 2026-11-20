"""Test fixed curve coefficients across fields, rather than choosing them anew."""

from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
from runpy import run_path

helpers = run_path(str(Path(__file__).with_name("erdos1192-cubic-union-search.py")))
np, fftn, ifftn = helpers["np"], helpers["fftn"], helpers["ifftn"]
curve, check_witness = helpers["curve"], helpers["check_witness"]


def counts_for(prime, parameters, transforms):
    distinct = {(a % prime, b % prime) for a, b in parameters}
    transform = np.zeros((prime,) * 3, dtype=np.complex128)
    for pair in distinct:
        if pair not in transforms:
            indicator = np.zeros((prime,) * 3)
            for target in curve(prime, pair):
                indicator[target] = 1
            transforms[pair] = fftn(indicator)
        transform += transforms[pair]
    transform -= len(distinct) - 1
    numerical = ifftn(transform ** 3)
    rounded = np.rint(numerical.real)
    assert float(np.max(np.abs(numerical.real - rounded))) < 1e-6
    assert float(np.max(np.abs(numerical.imag))) < 1e-6
    counts = rounded.astype(np.int64)
    assert int(counts.min()) >= 0
    assert int(counts.sum()) == (len(distinct) * (prime - 1) + 1) ** 3
    return counts


def main():
    nonzero = [a for a in range(-5, 6) if a]
    pairs = [pair for pair in product(nonzero, repeat=2) if pair != (1, 1)]
    candidates = [[(1, 1), left, right] for left, right in combinations(pairs, 2)]
    stages = []
    output = Path(__file__).with_suffix(".json")
    # These primes all have 2 as a quadratic nonresidue, as in Ruzsa's
    # two-dimensional construction; this is only a candidate filter.
    for prime in (11, 13, 19, 29, 37, 43, 53, 59, 61):
        transforms = {}
        following = []
        exact_exclusions = 0
        for parameters in candidates:
            counts = counts_for(prime, parameters, transforms)
            if np.all(counts > 0):
                following.append(parameters)
            else:
                target = tuple(map(int, np.argwhere(counts == 0)[0]))
                values = set().union(*(curve(prime, pair) for pair in parameters))
                # A direct missing-sum witness makes every exclusion exact;
                # the FFT only locates a target to check.
                assert not any(tuple((target[i] - x[i] - y[i]) % prime
                                     for i in range(3)) in values
                               for x, y in product(values, repeat=2))
                exact_exclusions += 1
        if following and prime <= 19:
            counts = counts_for(prime, following[0], transforms)
            check_witness(prime, following[0], {
                "image": prime ** 3, "energy": int((counts * counts).sum())})
        candidates = following
        stages.append({"prime": prime, "survivors": len(candidates),
                       "exactly_verified_exclusions": exact_exclusions})
        output.write_text(json.dumps({
            "full_solution": False,
            "initial_candidates": len(pairs) * (len(pairs) - 1) // 2,
            "coefficient_range": "nonzero integers from -5 through 5",
            "stages": stages,
            "surviving_fixed_families": candidates,
            "scope": "Survival is finite evidence only; exclusion applies only to these fixed integer coefficient choices and these prime fields.",
        }, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(stages[-1]), flush=True)
        if not candidates:
            break

    named = {"weighted_3_4_6": [(3, 9), (4, 16), (6, 36)],
             "weighted_1_2_3": [(1, 1), (2, 4), (3, 9)],
             "weighted_1_4_minus3": [(1, 1), (4, 16), (-3, 9)],
             "common_cubic_1_2_3": [(1, 1), (2, 1), (3, 1)]}
    profiles = []
    for prime in (11, 13, 19, 29, 37, 43, 53, 59, 61, 83, 101, 107, 109):
        transforms = {}
        for name, parameters in named.items():
            counts = counts_for(prime, parameters, transforms)
            holes = np.argwhere(counts == 0)
            witnesses = holes[:3].tolist()
            values = set().union(*(curve(prime, pair) for pair in parameters))
            for target in witnesses:
                target = tuple(target)
                assert not any(tuple((target[i] - x[i] - y[i]) % prime
                                     for i in range(3)) in values
                               for x, y in product(values, repeat=2))
            profiles.append({"prime": prime, "family": name,
                             "holes": len(holes), "missing_targets": witnesses,
                             "energy_over_p_cubed": int((counts * counts).sum()) / prime**3})
        print(json.dumps({"prime": prime, "named_family_holes": {
            row["family"]: row["holes"] for row in profiles[-len(named):]}}), flush=True)
    record = json.loads(output.read_text(encoding="utf-8"))
    record["named_family_profiles"] = profiles
    output.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

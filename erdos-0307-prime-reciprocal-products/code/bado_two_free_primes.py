"""Check partners of any size with an initial prime segment and two free primes."""

from itertools import combinations
from math import gcd, isqrt, prod

from size61_five_against_56 import check_size_61_bounds
from size61_progressions import eligible_primes


def check_tail(k, t, d_squared, p):
    if k * p * p > 2 * t * p + d_squared:
        return 0, []
    lower = max(p, t // k + 1)
    upper = (t + isqrt(t * t + k * d_squared)) // k
    candidates = range(lower, upper + 1)
    completions = []
    for y in candidates:
        z, rem = divmod(t * y + d_squared, k * y - t)
        if rem == 0 and z > y:
            completions.append((y, z))
    return len(candidates), completions


def check_prefixes(d, u):
    k, t = d, u
    prefixes = trials = 0
    for p in eligible_primes(d, u):
        if k <= 0:
            break
        prefixes += 1
        tested, completions = check_tail(k, t, d * d, p)
        if completions:
            raise ArithmeticError(f"Integer completions for d={d}, f={t // u}: {completions}")
        trials += tested
        k, t = p * k - t, p * t
    return prefixes, trials


def main():
    # The known relaxed solutions (d,e) = (5,6), (41,42) have x=1.
    assert (2, 3) in check_tail(5, 1, 5**2, 2)[1]
    assert (3, 7) in check_tail(81, 2, 41**2, 3)[1]
    required = check_size_61_bounds()
    required_product = prod(required)
    cores = prefixes = trials = 0
    for triple in combinations(required[1:], 3):
        core = (2, *triple)
        d = prod(core)
        u = sum(d // p for p in core)
        if gcd(u, required_product // d) != 1:
            continue
        cores += 1
        count, tested = check_prefixes(d, u)
        prefixes += count
        trials += tested
    assert (cores, prefixes, trials) == (335, 60347, 2134838)
    print(f"{cores} cores, {prefixes} prefixes, {trials} integer trials, 0 completions.")


if __name__ == "__main__":
    main()

"""Exclude nonfundamental balancing numbers through Pell parameter 25,000."""

from math import isqrt
from pathlib import Path
from runpy import run_path


HERE = Path(__file__).resolve().parent
PELL = run_path(str(HERE / "search_four_blocks.py"))
LIMIT = 25_000


def balancing_residues(modulus):
    values = [0, 1]
    while len(values) <= LIMIT:
        values.append((6*values[-1] - values[-2]) % modulus)
    return values


def check_small_bases(primes):
    modulus = 2**61 - 1
    residues = set(balancing_residues(modulus)[2:])
    for base in range(2, 256):
        previous, current = 1, base
        for i in range(2, max(primes) + 1):
            previous, current = current, (2*base*current - previous) % modulus
            if i in primes:
                assert current not in residues, (base, i)


def filter_parameters(live, p, k, sign, q):
    # For a nondegenerate trace the discriminant determines the unique torus.
    # A p-th power there must have eigenvalue of order dividing 2k.
    assert q - sign == 2*k*p
    if len(live) > 800:
        values = balancing_residues(q)
        traces = (values[j] for j in live)
    else:
        traces = (PELL["pell_eight"](j, q)[1] for j in live)
    result = []
    for j, trace in zip(live, traces):
        disc = (trace*trace - 1) % q
        if (disc == 0 or pow(disc, (q-1)//2, q) != sign % q
                or PELL["modular_chebyshev"](trace, 2*k, q) == 1):
            result.append(j)
    return result


if __name__ == "__main__":
    sieve = run_path(str(HERE / "prime-class-check.py"))["primes_through"]
    primes = {p for p in sieve(2*LIMIT) if p >= 37}
    for p, k, sign in ((37, 1, -1), (37, 2, 1), (41, 1, 1), (41, 2, -1)):
        q = 2*k*p + sign
        image = {PELL["modular_chebyshev"](base, p, q) for base in range(q)}
        for sample in (range(2, 64), range(2, 1001)):
            direct = [j for j in sample if PELL["pell_eight"](j, q)[1] in image]
            assert filter_parameters(sample, p, k, sign, q) == direct
    check_small_bases(primes)
    largest_q = most_passes = exponents = 0
    for p in sorted(p for p in primes if 8*p < 3*LIMIT):
        live = list(range(8*p//3 + 1, LIMIT + 1))
        passes = 0
        for k in range(1, 1000):
            for sign in (-1, 1):
                q = 2*k*p + sign
                if any(q % d == 0 for d in range(2, isqrt(q) + 1)):
                    continue
                live = filter_parameters(live, p, k, sign, q)
                passes += 1
                largest_q = max(largest_q, q)
                if not live:
                    break
            if not live:
                break
        assert not live, (p, live)
        most_passes = max(most_passes, passes)
        exponents += 1
    assert (len(primes), exponents, most_passes, largest_q) == (5122, 1148, 26, 1568969)
    print(f"Checked 254 small bases and {len(primes)} eligible prime exponents.")
    print(f"Large bases: {exponents} prime exponents, at most {most_passes} tests "
          f"per exponent, largest test prime {largest_q}.")

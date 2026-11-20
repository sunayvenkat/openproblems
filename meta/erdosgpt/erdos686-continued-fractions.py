"""Search exact disjoint consecutive-product ratios via algebraic approximations.

This is a finite candidate search, not an exclusion theorem.  In particular,
the coefficient bound, denominator cutoff, and scale window limit coverage.
"""
import argparse
from decimal import Decimal, localcontext
import json
from math import gcd, isqrt, prod
from pathlib import Path
import time


def prime_after(n):
    while any(n % d == 0 for d in range(2, isqrt(n) + 1)):
        n += 1
    return n


def modular_tables(k):
    tables = []
    p = max(1009, 4 * k + 1)
    for _ in range(8):
        p = prime_after(p)
        fac = [1] * p
        for i in range(1, p):
            fac[i] = fac[i - 1] * i % p
        inv = [1] * p
        inv[-1] = pow(fac[-1], -1, p)
        for i in range(p - 1, 0, -1):
            inv[i - 1] = inv[i] * i % p
        table = [0 if i + k >= p else fac[i + k] * inv[i] % p
                 for i in range(p)]
        tables.append((p, table))
        p += 1
    return tables


def exact_witness(q, k, m, n):
    return (k >= 2 and n >= 0 and m >= n + k
            and prod(range(m + 1, m + k + 1))
            == q * prod(range(n + 1, n + k + 1)))


def search(q, k, digits):
    tables = modular_tables(k)
    count = exact_checks = 0
    seen = set()
    limit = 10 ** digits
    with localcontext() as ctx:
        ctx.prec = 2 * digits + 65
        alpha = (Decimal(q).ln() / k).exp()
        c = Decimal(k * k - 1) * (alpha - 1 / alpha) / 6
        bound = max(12, int(4 * c) + 4)
        tail = alpha
        prev_p, curr_p, prev_d, curr_d = 0, 1, 1, 0
        while True:
            a = int(tail)
            p, d = a * curr_p + prev_p, a * curr_d + prev_d
            if d > limit:
                break
            # Small products of coefficients capture good approximations far
            # beyond the convergents themselves; both adjacent-basis signs matter.
            pairs = [(p, d)]
            for r in range(1, bound + 1):
                for s in range(1, bound // r + 1):
                    pairs.append((r * p + s * curr_p, r * d + s * curr_d))
                    pairs.append((r * p - s * curr_p, r * d - s * curr_d))
            for M, N in pairs:
                if N <= 0 or M <= N or N > limit:
                    continue
                common = gcd(M, N)
                M, N = M // common, N // common
                if (M, N) in seen:
                    continue
                seen.add((M, N))
                defect = (alpha * N - M) * N
                if defect <= 0 or defect > 2 * c:
                    continue
                count += 1
                scale = int((c / defect).sqrt())
                minimum = max(1, (k + N) // N,
                              (2 * k + M - N - 1) // (M - N))
                # shortcut: the leading asymptotic suggests this scale window;
                # widen it or use exact monotone bisection for exclusion work.
                scales = set(range(max(1, scale - 3), scale + 5))
                scales.update(range(minimum, minimum + 4))
                for g in scales:
                    if g < minimum or (g * M - k - 1) % 2 or (g * N - k - 1) % 2:
                        continue
                    m, n = (g * M - k - 1) // 2, (g * N - k - 1) // 2
                    if any(t[m % prime] != q * t[n % prime] % prime
                           for prime, t in tables):
                        continue
                    exact_checks += 1
                    if exact_witness(q, k, m, n):
                        return {"q": q, "k": k, "m": str(m), "n": str(n),
                                "base_M": str(M), "base_N": str(N), "scale": g,
                                "candidate_bases": count, "exact_checks": exact_checks}
            fraction = tail - a
            if not fraction:
                break
            tail = 1 / fraction
            prev_p, curr_p, prev_d, curr_d = curr_p, p, curr_d, d
    return {"q": q, "k": k, "candidate_bases": count,
            "exact_checks": exact_checks, "witness": None}


def self_check():
    assert exact_witness(9, 3, 25, 11)
    assert exact_witness(2, 2, 19, 13)
    assert not exact_witness(4, 3, 2, 1)  # Overlapping blocks are rejected.
    for k in [2, 3, 8]:
        for p, table in modular_tables(k):
            for n in range(2 * p):
                assert table[n % p] == prod(range(n + 1, n + k + 1)) % p
    control = search(9, 3, 8)
    assert "m" in control and exact_witness(9, 3, int(control["m"]), int(control["n"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-k", type=int, default=128)
    parser.add_argument("--digits", type=int, default=40)
    parser.add_argument("--output", default="erdos686-continued-fractions.json")
    args = parser.parse_args()
    self_check()
    start = time.monotonic()
    results = []
    for q in [4, 25]:
        for k in range(2, args.max_k + 1):
            result = search(q, k, args.digits)
            results.append(result)
            if "m" in result:
                print(json.dumps({"exact_witness": result}), flush=True)
                break
            if k % 16 == 0:
                print(json.dumps({"q": q, "completed_k": k,
                                  "seconds": round(time.monotonic() - start, 2)}), flush=True)
        if "m" in result:
            break
    report = {"scope": "Finite continued-fraction candidate search, not exhaustive exclusion.",
              "max_k": args.max_k, "primitive_denominator_digits": args.digits,
              "seconds": time.monotonic() - start, "self_checks_passed": True,
              "results": results}
    Path(args.output).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"completed": True, "exact_witnesses": [r for r in results if "m" in r],
                      "candidate_bases": sum(r["candidate_bases"] for r in results),
                      "exact_checks": sum(r["exact_checks"] for r in results),
                      "seconds": round(report["seconds"], 2)}), flush=True)

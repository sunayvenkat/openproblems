"""Exact finite checks after the proved center bounds for k=6 and k=8."""
import json
from math import prod
from pathlib import Path


def Q(z, k):
    return prod(z + 2 * i - k - 1 for i in range(1, k + 1))


assert Q(54, 3) == 9 * Q(26, 3)  # Known disjoint positive control.
for z in range(30):
    assert 4 * Q(z, 6) == (2 * z**3 - 35 * z)**2 - 189 * z*z - 900
    assert Q(z, 8) == (z**4 - 42 * z*z + 105)**2 - 4096 * z*z

results = []
for q, a in [(4, 2), (25, 5)]:
    for k, cutoff in [(6, 400), (8, 200)]:
        checked = 0
        witnesses = []
        for N in range(k + 1, cutoff, 2):
            denominator = Q(N, k)
            for M in range(N + 2 * k, a * N, 2):
                checked += 1
                if Q(M, k) == q * denominator:
                    n, m = (N - k - 1) // 2, (M - k - 1) // 2
                    assert m >= n + k and n >= 0
                    assert prod(range(m + 1, m + k + 1)) == q * prod(range(n + 1, n + k + 1))
                    witnesses.append({"n": n, "m": m, "k": k, "q": q})
        # Independently recompute in the original variables, using monotonicity
        # and integer bisection rather than the centered polynomial or M cutoff.
        original_hits = []
        original_checks = (cutoff - k - 2) // 2 + 1
        for n in range(original_checks):
            target = q * prod(range(n + 1, n + k + 1))
            lo = hi = n + k
            while prod(range(hi + 1, hi + k + 1)) < target:
                hi = 2 * hi + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if prod(range(mid + 1, mid + k + 1)) < target:
                    lo = mid + 1
                else:
                    hi = mid
            if prod(range(lo + 1, lo + k + 1)) == target:
                original_hits.append({"n": n, "m": lo, "k": k, "q": q})
        assert original_hits == witnesses
        results.append({"q": q, "k": k, "center_cutoff_exclusive": cutoff,
                        "pairs_checked": checked,
                        "independent_original_variable_checks": original_checks,
                        "witnesses": witnesses})
report = {"scope": "Exact finite checks; universal fixed-length conclusions also use the analytic bounds in the companion TeX note.",
          "self_checks_passed": True, "results": results}
Path("erdos686-even-small-check.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report))

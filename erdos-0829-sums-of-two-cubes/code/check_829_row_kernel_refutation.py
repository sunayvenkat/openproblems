"""Check the row-kernel refutation of the fixed-rank hyperplane barrier, Theorem 4(2b).

Part 1 (asymptotic margins at the parameters the old verifier used, log L = 200):
  a nonzero w in ker(z_1) cap ker(L_j mod q) with ||w||^2 <= (r-1) q^(2/(r-1)) exists by
  pigeonhole, and it lies in every level of row j, so f(w) >= n_j log P >= (q/8) log P.
Part 2 (exact small instance): random linear forms mod a prime q, an explicit short kernel
  vector found by box pigeonhole, and the residue count n_j of a sphere slice, checked exactly.
"""
import math
import random
from itertools import product

# Part 1: margins at log L = 200, r = 8, 10, 12 (same scalings as Theorem 4(2b)).
for r in (8, 10, 12):
    logL = 200.0
    logq = 0.5 * logL + (r / 2 + 2) * math.log(logL)
    # primes of log-size log P ~ log L, as in Theorem 4(2b)
    # log of the pigeonhole bound (r-1) q^(2/(r-1)) on ||w||^2
    log_short = math.log(r - 1) + 2 * logq / (r - 1)
    # log of the forced weight (q/8) * log P carried by w
    log_forced = logq - math.log(8) + math.log(logL)
    margin = log_forced - log_short
    assert margin > 50, (r, margin)
    print(f"r={r}: log||w||^2 <= {log_short:.2f}, log f(w) >= {log_forced:.2f}, violation margin e^{margin:.1f}")

# Part 2: exact instance. Coordinates z = (z_1, z'), z' in Z^(r-1), ||z'||^2 Euclidean.
random.seed(829)
r, q = 6, 101          # rank 6, prime modulus 101
rows = 5
# sphere slice: z_1 = 1, ||z'||^2 = M
M = 30
slice_pts = [v for v in product(range(-6, 7), repeat=r - 1) if sum(x * x for x in v) == M]
k = len(slice_pts)
assert k > q, k
B = math.floor(q ** (1 / (r - 1)))
while (B + 1) ** (r - 1) <= q:
    B += 1
for j in range(rows):
    Lj = [random.randrange(q) for _ in range(r)]  # L_j(z) = sum Lj[i] z_i mod q
    val = lambda v: (sum(c * x for c, x in zip(Lj[1:], v))) % q
    # residues used on the slice by L_j(z) = Lj[0] + val(z')
    used = {(Lj[0] + val(v)) % q for v in slice_pts}
    n_j = len(used)
    # box pigeonhole in [0,B]^(r-1): two vectors with equal L_j value differ by w in ker z_1 cap ker L_j
    seen = {}
    w = None
    for v in product(range(B + 1), repeat=r - 1):
        s = val(v)
        if s in seen:
            w = tuple(a - b for a, b in zip(v, seen[s]))
            break
        seen[s] = v
    assert w is not None and any(w)
    assert val(w) == 0
    wn = sum(x * x for x in w)
    assert wn <= (r - 1) * B * B
    # w lies in ker(L_j - a z_1) for every residue a (its z_1 coordinate is 0)
    for a in used:
        assert (sum(c * x for c, x in zip(Lj[1:], w)) - a * 0) % q == 0
    print(f"row {j}: k={k} slice points use n_j={n_j} of q={q} residues; "
          f"w={w} has ||w||^2={wn} <= {(r-1)*B*B} and lies in all {n_j} row levels")
    assert n_j >= q // 8

print("Row-kernel refutation of Theorem 4(2b) checked.")

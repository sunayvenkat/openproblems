"""Exact checks of the neighborhood factorizations and norm identities."""

from itertools import combinations
from math import gcd, prod


limit = 1001


def recurrence(first, second, coefficient, previous_sign):
    values = [first, second]
    for _ in range(limit):
        values.append(coefficient * values[-1] + previous_sign * values[-2])
    return values


C = recurrence(1, 1, 2, 1)
P = recurrence(0, 1, 2, 1)
U = recurrence(1, 3, 6, -1)
V = recurrence(0, 1, 6, -1)


def sixfold_factors(m):
    """Return factors covered by (5) after the parity-dependent split."""
    u, p = U[m], P[m]
    if m % 2:
        return [u, 2*u-1, 2*u+1, 8*p*p-4*p-1, 8*p*p+4*p-1]
    return [u, 2*u-1, 2*U[m//2]-1, 2*U[m//2]+1, 2*U[2*m]-1]


for k in range(1, limit+1):
    e = (-1)**k
    assert C[k]*P[k] == V[k]
    assert C[k]**2 - 2*P[k]**2 == e
    assert 4*P[k]**2 - U[k] == -e
    assert 4*C[k]**2 - (2*U[k]+e) == e
    assert 8*P[k]**2 - (2*U[k]-e) == -e
    for s in [-1, 1]:
        assert (4*P[k]+s)**2 - 2*(8*P[k]**2+s*4*P[k]-1) == 3

branches = {"separate": 0, "shared-even": 0, "shared-odd": 0}
gcd_checks = 0
for j in range(5, limit+1):
    if gcd(j, 6) != 1:
        continue
    neighbors = (j-1, j+1)
    shared = next((n for n in neighbors if n % 12 == 0), None)
    if shared:
        m = shared // 12
        l = (2*j-shared) // 2
        scale = 8
        high = [U[l], U[2*m], 2*U[4*m]-1, *sixfold_factors(m)]
        branches["shared-odd" if m % 2 else "shared-even"] += 1
    else:
        l = next(n//4 for n in neighbors if n % 4 == 0)
        m = next(n//6 for n in neighbors if n % 6 == 0)
        scale = 8
        high = [U[l], U[2*l], *sixfold_factors(m)]
        branches["separate"] += 1
    low = [C[l], P[l], C[m], P[m]]
    assert len(high) == (8 if shared else 7)
    factors = low + high
    assert min(factors) >= 1
    assert gcd(V[j-1], V[j+1]) == 6
    assert scale*prod(factors) == V[j]**2-1 == V[j-1]*V[j+1]
    for first, second in combinations(factors, 2):
        common = gcd(first, second)
        for prime in [2, 3]:
            while common % prime == 0:
                common //= prime
        assert common == 1
        gcd_checks += 1

print(f"Norm identities verified at indices 1..{limit}.")
print(f"Neighboring factorizations verified: {branches}.")
print(f"Pairwise gcd checks away from 2 and 3: {gcd_checks}.")

for n in range(1, limit+1):
    w = n
    a = b = 0
    while w % 2 == 0:
        w //= 2
        a += 1
    while w % 3 == 0:
        w //= 3
        b += 1
    indexed = [(3**s*w, 2*U[3**s*w]+sign)
               for s in range(b) for sign in [-1, 1]]
    indexed.extend((2**i*w, U[2**i*w]) for i in range(a))
    indexed.extend((2**(i+1)*3**s*w, 2*U[2**(i+1)*3**s*w]-1)
                   for i in range(a) for s in range(b))
    count = a + 2*b + a*b
    assert len(indexed) == count
    assert 2**a*V[w]*prod(value for _, value in indexed) == V[n]
    indices_squared = prod(k*k for k, _ in indexed)
    assert indices_squared * 2**(a*(b+1)) * 3**(2*b*(a+1)) == (n*w)**count
    for first, second in combinations([V[w], *(v for _, v in indexed)], 2):
        common = gcd(first, second)
        for prime in [2, 3]:
            while common % prime == 0:
                common //= prime
        assert common == 1
print(f"All valuation-grid products and subscript products verified for N=1..{limit}.")

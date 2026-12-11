"""Adversarial verification of the claims in the Mersenne doubling paper.

Independent of paper_checks.py: factors 2^n-1 itself (via cyclotomic pieces) where feasible,
cross-checks the OEIS tables against each other, and stress-tests every lemma that admits a finite test.
Usage: python adversarial_checks.py   (needs sympy; reads ./oeis_cache written by paper_checks.py)
"""
import math, os, random, itertools, sys
from collections import Counter
from sympy import (isprime, factorint, primerange, divisor_count, divisors, cyclotomic_poly,
                   n_order, mobius, Poly, GF, symbols, factor_list, totient)

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (": " + str(info) if info else ""))
    if not ok:
        fails.append(name)


def table(num):
    out = {}
    for line in open(os.path.join(HERE, "oeis_cache", f"b{num}.txt")):
        s = line.split()
        if len(s) == 2 and s[0].isdigit():
            out[int(s[0])] = int(s[1])
    return out


# ---------- 1. Independent factorization of 2^n-1, n <= NMAX, through Phi_d(2) ----------
NMAX = 132
x = symbols("x")
phi_fac = {}
for d in range(1, NMAX + 1):
    v = int(cyclotomic_poly(d, 2))
    phi_fac[d] = factorint(v) if v > 1 else {}


def fac_mersenne(n):
    e = Counter()
    for d in divisors(n):
        for q, k in phi_fac[d].items():
            e[q] += k
    return e


Tind = {n: math.prod(k + 1 for k in fac_mersenne(n).values()) for n in range(1, NMAX + 1)}
for n in range(1, NMAX + 1):  # the factorization really multiplies back to 2^n-1
    assert math.prod(q**k for q, k in fac_mersenne(n).items()) == 2**n - 1
T, Om, W, Tp = table("046801"), table("046800"), table("085021"), table("046798")
check("own tau(2^n-1) == OEIS A046801 for n<=%d" % NMAX, all(Tind[n] == T[n] for n in Tind))
check("own omega(Phi_d(2)) == OEIS A085021 for d<=%d" % NMAX, all(len(phi_fac[d]) == W[d] for d in range(2, NMAX + 1)))
check("own omega(2^n-1) == OEIS A046800 for n<=%d" % NMAX, all(len(fac_mersenne(n)) == Om[n] for n in range(1, NMAX + 1)))

# ---------- 2. Cross-table consistency over the full range ----------
N = max(T)
check("table range", N == 1212 and max(Tp) >= 606, (N, max(Tp)))
check("T(2m) = T(m) tau(2^m+1) (A046801 vs A046798), all m<=606",
      all(T[2 * m] == T[m] * Tp[m] for m in range(1, 607)))
check("T(n) >= 2^omega(2^n-1) and T(n) <= (n+1)^omega, n<=1212",
      all(2 ** Om[n] <= T[n] <= (n + 1) ** Om[n] for n in range(1, N + 1)))
check("Bang-Zsigmondy: omega(2^n-1) >= tau(n)-2 (with -1 for n=1)",
      all(Om[n] >= divisor_count(n) - (2 if n % 6 == 0 else 1) for n in range(1, N + 1)))

f = [0] * (N + 1)
for k in range(1, N + 1):
    f[k] = f[k - 1] + T[k]
H = N // 2

# ---------- 3. Theorem 3.1 identity, brute force over odd moduli d ----------
def f_via_orders(n):
    return sum(n // n_order(2, d) for d in range(3, 2**n, 2)) + n  # d=1 has order 1
check("Thm 3.1: f(n) = sum_d floor(n/o(d)), n<=14", all(f_via_orders(n) == f[n] for n in range(1, 15)))
ok = True
for n in range(1, 9):
    cnt = sum(1 for d in range(3, 4**n, 2) if 2 * (n % n_order(2, d)) >= n_order(2, d))
    ok &= (f[2 * n] - 2 * f[n] == cnt)
check("Thm 3.1: f(2n)-2f(n) = #{d: {n/o(d)} >= 1/2}, n<=8", ok)

# ---------- 4. Part I lemmas and theorems on the full table ----------
def C(r):
    return sum(T[r >> j] for j in range((r & -r).bit_length()))

nonpow2 = [r for r in range(1, H + 1) if r & (r - 1)]
check("Lemma 4.1: C(r) <= T(2r)/3 for every non-power-of-2 r<=606", all(3 * C(r) <= T[2 * r] for r in nonpow2),
      "min slack ratio %.3f" % min(T[2 * r] / (3 * C(r)) for r in nonpow2))
check("Lemma 4.2: T(3*2^c) >= (3/2) 2^c T(2^c), c<=8",
      all(2 * T[3 * 2**c] >= 3 * 2**c * T[2**c] for c in range(1, 9)))
check("Lemma 4.3: T(2^(i+1)) >= 2T(2^i), i<=9", all(T[2**(i + 1)] >= 2 * T[2**i] for i in range(10)))
check("Thm 4.4: f(2n) >= 3f(n), all n<=606", all(f[2 * n] >= 3 * f[n] for n in range(1, H + 1)))
check("Thm 4.4: equality set is {1,2,4}", [n for n in range(1, H + 1) if f[2 * n] == 3 * f[n]] == [1, 2, 4])
# eq (3) decomposition f(n) = sum_{r in (n/2,n]} C(r)
check("eq.(2) decomposition f(n)=sum_R C(r), n<=606", all(sum(C(r) for r in range(n // 2 + 1, n + 1)) == f[n] for n in range(1, H + 1)))
ok = True
for a in range(5, 10):
    if 2**a > H:
        break
    bound = 4 - 16 / (3 * 2**(a - 2) + 4)
    ok &= all(f[2 * n] >= bound * f[n] for n in range(2**a, min(2**(a + 1), H + 1)))
check("Thm 4.6 bound on [2^a,2^(a+1)), a=5..9 (within table)", ok)
check("Cor 4.7: 4-16/28 = 24/7", abs((4 - 16 / 28) - 24 / 7) < 1e-15)
for a in range(5, 9):  # F_5..F_8: exhibit factors (compositeness), F_a = 2 mod 3 non-square
    Fa = 2**(2**a) + 1
    small = next(q for q in range(3, 10**7, 2) if Fa % q == 0) if a <= 6 else None
    check("F_%d composite" % a, (small is not None and small < Fa) if a <= 6 else pow(3, (Fa - 1) // 2, Fa) != Fa - 1)

D = lambda M: max(divisor_count(m) for m in range(1, M + 1))
ok = all(f[M * n] >= 2 ** (D(M) - 2) * f[n] for M in range(1, 13) for n in range(1, N // M + 1))
check("Prop 5.1: f(Mn) >= 2^(D(M)-2) f(n), M<=12, Mn<=1212", ok)
ok = True
otau = [0] + [divisor_count(k >> ((k & -k).bit_length() - 1)) for k in range(1, N + 1)]
for K in range(2, 8):
    thick = 0
    for n in range(1, H + 1):
        thick += T[n] if otau[n] >= K else 0
        ok &= thick * (2**(K - 1) - 1) <= f[2 * n] - f[n]
check("Thm 6.2: non-thin mass <= (f(2n)-f(n))/(2^(K-1)-1), K=2..7, n<=606", ok)
ok = all(Om[2 * m] - Om[m] >= divisor_count(m >> ((m & -m).bit_length() - 1)) - 1 for m in range(1, H + 1))
check("Lemma 2.3(b): omega(2^m+1) >= tau(odd part of m)-1, m<=606", ok)
check("Lemma 2.3(a): tau(2^m+1)>=4 unless m=2^i or m=3, m<=606",
      all(Tp[m] >= 4 for m in range(1, H + 1) if m & (m - 1) and m != 3) and Tp[3] == 3)

# ---------- 5. Part II elementary structure ----------
check("Lemma 7.1: 3 || 2^p+1, p<=5000", all((2**p + 1) % 3 == 0 and (2**p + 1) % 9 for p in primerange(5, 5000)))
check("Lemma 7.2(a): a_p = 3 mod 8, p<=5000", all(((2**p + 1) // 3) % 8 == 3 for p in primerange(5, 5000)))
ok, cnt = True, 0
for p in primerange(5, 400):  # every prime factor Q of a_p found below 2*10^6: order and mod-8 rule
    for m in range(1, 2 * 10**6 // (2 * p)):
        Q = 2 * p * m + 1
        if pow(2, p, Q) == Q - 1 and Q != 3:
            cnt += 1
            ok &= n_order(2, Q) == 2 * p and Q % 8 == (3 if m % 2 else 1)
check("Lemma 7.2(b,c): small prime factors of a_p (%d found)" % cnt, ok)
check("Cor 7.3: 4 | tau(2^p+1) for all prime 5<=p<=1128", all(Tp[p] % 4 == 0 for p in primerange(5, max(Tp) + 1)))
P4 = [p for p in primerange(5, max(Tp) + 1) if Tp[p] == 4]
check("P_4 = Wagstaff exponents (A000978) in [5,1128]",
      P4 == [5, 7, 11, 13, 17, 19, 23, 31, 43, 61, 79, 101, 127, 167, 191, 199, 313, 347, 701])
check("P_4 members: a_p prime (BPSW)", all(isprime((2**p + 1) // 3) for p in P4))
own = {p: len(factorint(2**p - 1)) for p in P4 if p <= 101}
check("omega(M_p) on P_4, p<=101, own factorization", all(own[p] == Om[p] for p in own), own)
check("Remark 11.2 data: omega(M_p)=3,3,5,8 at p=43,79,191,701", [Om[p] for p in (43, 79, 191, 701)] == [3, 3, 5, 8])
# Lemma 7.5 trivial bound: (2p)^k k! < 2^p for actual omega
check("Lemma 7.5 premise: (2p)^w w! < 2^p for w=omega(M_p), p<=1212",
      all((2 * p) ** Om[p] * math.factorial(Om[p]) < 2**p for p in primerange(5, N + 1)))

# ---------- 6. Theorem 10.1 (honest ideals) ----------
ok = True
for p in (5, 7, 11, 13):
    for k in range(1, p):
        Np = int(cyclotomic_poly(p, 2**k))
        ok &= Np == math.prod(int(cyclotomic_poly(d * p, 2)) for d in divisors(k))
        fa = factorint(Np)
        ok &= len(fa) >= divisor_count(k)
        ok &= all(n_order(2**k % q, q) == p for q in fa if q != p)
check("Thm 10.1: norm identity, order p, omega>=tau(k), p<=13, k<p", ok)
check("Thm 10.1 example: omega(Phi_13(2^12)) = 13", len(factorint(int(cyclotomic_poly(13, 2**12)))) == 13)

# ---------- 7. Theorem 11.1 (function field) random stress test ----------
random.seed(1)
ok, trials = True, 0
for ell in (3, 5, 7):
    for p in (3, 5, 7, 11, 13):
        if p == ell:
            continue
        fo = n_order(ell, p)
        for _ in range(6):
            dgr = random.randint(1, 3)
            coeffs = [1] + [random.randrange(ell) for _ in range(dgr)]
            a = Poly(coeffs, x, modulus=ell)
            am, ap_ = a**p - Poly(1, x, modulus=ell), a**p + Poly(1, x, modulus=ell)
            if am.is_zero or ap_.is_zero or am.degree() < 1:
                continue
            fm, fp = am.factor_list()[1], ap_.factor_list()[1]
            w_m, w_p = len(fm), len(fp)
            tau_p = math.prod(e + 1 for _, e in fp)
            ok &= w_m <= dgr * (1 + (p - 1) // fo) and w_p >= (p - 1) // fo
            ok &= w_m <= dgr * (1 + math.log2(tau_p))
            trials += 1
check("Thm 11.1 (1),(2),(3) over F_3,F_5,F_7 (%d random a)" % trials, ok)

# ---------- 8. Section 12 lemmas ----------
ok = True
for p, primes in ((11, [23, 89]), (29, [233, 1103, 2089]), (43, [431, 9719, 2099863])):
    Mp = 2**p - 1
    for _ in range(40):
        P = [random.randint(-3, 3) for _ in range(random.randint(2, 8))]
        if not any(P):
            continue
        Pz = Poly(P, x)
        if Pz.rem(Poly(cyclotomic_poly(p, x), x)).is_zero:
            continue
        lhs = sum(math.log(math.gcd(int(Pz.eval(2**j)), Mp)) for j in range(1, p))
        res = Poly(cyclotomic_poly(p, x), x).resultant(Pz)  # = +-Norm(P(zeta))
        rhs = math.log(abs(int(res))) if res != 0 else float("inf")
        ok &= lhs <= rhs + 1e-9 and rhs <= (p - 1) * math.log(sum(map(abs, P))) + 1e-9
check("Lemma 12.1 incidence/norm inequality, random P, p=11,29,43", ok)

ok = True
for _ in range(300):  # Lemma 12.2 on random N, s, D'
    Nn = random.randint(2, 10**6)
    divs = divisors(Nn)
    om = len(factorint(Nn))
    s = random.randint(2, Nn - 1) if Nn > 2 else 2
    if math.gcd(s, Nn) != 1 or om == 0:
        continue
    theta = math.log(s - 0.5) / math.log(Nn) if Nn > 1 else 0
    Dp = random.sample(divs, random.randint(1, len(divs)))
    R = len({d % s for d in Dp})
    ok &= theta * om < 1 + math.log2(R) + math.log2(len(divs) / len(Dp))
check("Lemma 12.2 divisor-lattice inequality, random tests (theta<=1)", ok)
th = math.log(99.5) / math.log(3)  # N=3, s=100, D'={1,3}: R=2, tau(N)/|D'|=1
check("Lemma 12.2 needs theta<=1: counterexample N=3, s=100 violates the unrestricted form",
      not (th * 1 < 1 + math.log2(2) + math.log2(2 / 2)), "theta=%.2f vs bound 2" % th)

ok = True  # Prop 12.3 brute force: #solutions = p^(J(w-1))
for p, J, w in ((3, 1, 2), (3, 2, 2), (5, 1, 3), (3, 1, 4), (5, 2, 2)):
    mod = p**(J + 1)
    target = (2**p - 1) % mod
    sols = sum(1 for ms in itertools.product(range(p**J), repeat=w) if math.prod(1 + 2 * p * m for m in ms) % mod == target)
    ok &= sols == p**(J * (w - 1))
check("Prop 12.3 solution count p^(J(w-1))", ok)
check("Sparse-multiple example gcd(2+2^30-2^11-2^12, M_43) = 9719", math.gcd(2 + 2**30 - 2**11 - 2**12, 2**43 - 1) == 9719)
check("Lemma 9.5: no product of r primes =7 (8), =2 (3) is = M_p (mod 24)",
      all(not (pow(7, r, 8) == 7 and pow(2, r, 3) == 1) for r in range(1, 50))
      and all((2**p - 1) % 8 == 7 and (2**p - 1) % 3 == 1 for p in primerange(3, 200)))

# ---------- 9. Numerical-data section, recomputed ----------
r = lambda n: f[2 * n] / f[n]
check("min_{32<=n<=606} f(2n)/f(n) = 14.256", round(min(r(n) for n in range(32, H + 1)), 3) == 14.256)
check("min_{150<=n<=300} = 256.1", round(min(r(n) for n in range(150, 301)), 1) == 256.1)
check("ratios at 8,16,32,64,128", [round(r(n), 3) for n in (8, 16, 32, 64, 128)] == [3.741, 5.337, 15.134, 18.446, 154.843])
fac397 = [2383, 6353, 50023, 53993, 202471, 5877983, 814132872808522587940886856743,
          1234904213576000272542841146073, 6597485910270326519900042655193]
check("M_397 = product of 9 primes, each 1 mod 794", math.prod(fac397) == 2**397 - 1 and all(isprime(q) and q % 794 == 1 for q in fac397))
check("max_{d<600} omega(Phi_d(2)) = 9 only at d=397", max(W[d] for d in range(2, 600)) == 9 and [d for d in range(2, 600) if W[d] == 9] == [397])
cp = {p: sum(1 for k in range(1, (p * p - 1) // (2 * p) + 1) if pow(2, p, 2 * p * k + 1) == 1 and isprime(2 * p * k + 1))
      for p in primerange(3, 6001)}
hist = sorted(Counter(cp.values()).items())
check("Gillies c_p histogram", hist == [(0, 436), (1, 264), (2, 65), (3, 16), (4, 1)], hist)
ext = [(math.log(2) / 2) * p / math.log(p) for p in (5987,)]
print("INFO extremal count (log2/2) p/log p at p=5987: %.1f (paper says 'about 236')" % ext[0])
print("INFO pigeonhole yields d | sum of at most 2T signed powers of 2 (paper writes T)")

print("\n%d FAIL(s)" % len(fails), fails)
sys.exit(1 if fails else 0)

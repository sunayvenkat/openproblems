# Binomial-divisibility transfer audit: Erdős 396

Research date: 15 November 2026. Result: the proposed Hexagon theorem does not close the pinned target. No complete proof or counterexample was obtained; no bounded random-prime search was run.

## What exactly must be proved, and what does the Hexagon theorem supply?

### Takeaway

The target asks for a falling block at the central index. The Hexagon theorem produces a short, independently chosen binomial divisor with a different location; its central specialization is outside its guaranteed parameter regime and points in the wrong direction.

### Cited Findings

- The live [396 target](https://conjectures.io/problems/erdos396-erdos-396) is `∀ k : ℕ, ∃ n, n.descFactorial (k+1) ∣ n.centralBinom`. Its source link is pinned to commit `7d1a8c9912747679d0093f6d1216420c33ee5ffa`. There is no explicit positivity guard on n, but the target's arithmetic forces n>k, as explained below.
- In [Hexagon 2610.00239v1](https://hexagonmath.org/pdf/2610.00239v1), rename the paper's fixed n to h and its selected k to t. Proposition 3.1 says: for every m>h≥2 there exists a positive multiple t of h! with `C(h+t,h) | C(m+t,t)` and `t≤h!((h+1)^(2ω(C(m,h)))+1)`. Theorem 3.2 gives an explicit threshold M_h above which t≤m−h. Corollary 3.4 gives t=O_(h,epsilon)(m^epsilon), for every fixed h and positive epsilon. These constants are not uniform as h grows.
- The proof uses the exact identity `C(m+t,t) C(m,h)=C(h+t,h) C(m+t,h+t)`. It chooses t=h!u so `C(h+t,h)=product_(j=1..h)(1+(h!/j)u)` is an integer polynomial with constant coefficient one, then chooses u to make that value coprime to C(m,h). The entire eight-page paper was read; its PDF and extracted text are preserved here.
- [Pomerance's primary paper](https://math.dartmouth.edu/~carlp/amm2015.pdf) distinguishes the forward and backward middle-binomial problems. The density-one forward-block results and a theorem about each individual backward factor do not establish simultaneous divisibility by the whole falling block.

### Inferences

If n≤k, the falling factorial n.descFactorial(k+1) is zero. A natural-number divisor zero divides an integer only when that integer is zero, whereas C(2n,n)>0. Thus n≤k cannot witness the pinned target. There is no zero-factor escape.

Put ell=k+1. For n≥ell,

`n.descFactorial(ell)=ell! C(n,ell)`.

Consequently a theorem proving only C(n,ell) divides the central binomial would still require the additional ell! prime powers. The main mismatch here is stronger: the prospective divisor in the Hexagon central specialization is C(n+ell,ell), with a **forward** block.

### Gaps

- No construction in the source places its short divisor block at the required falling block near its central index.
- No theorem in the source asserts the simultaneous backward prime-power inequalities required by 396.

## Can a factorial-identity substitution remove the parameter mismatch?

### Takeaway

The natural substitutions either demand a diagonal value that the theorem does not provide or reproduce forward-block divisibility after exact cancellation.

### Cited Findings

- The source explicitly says its constructed t is o(m) for fixed h and that freedom to choose a short t for a prescribed large m is essential. It does not prescribe t=m or another long diagonal length. [2610.00239v1, §§1.2–1.4 and Corollary 3.4](https://hexagonmath.org/pdf/2610.00239v1).

### Inferences

To identify the source's right side C(m+t,t) literally with C(2N,N), one must take m=t=N, up to the symmetry of the two lower arguments. Its guaranteed t=o(m) does not give that diagonal. Even if an appropriate diagonal witness were independently found, the source divisor would be C(N+h,h), representing `(N+1)...(N+h)/h!`, not the target's falling block.

Trying instead to align the prospective divisor with C(N,h) forces t=N−h. If the right-hand side is required to be central at t, its divisor becomes C(t+h,h), again a forward block. If one takes m=N+h to obtain the near-central coefficient C(2N,N−h), the relevant exact identity is

`C(2N,N−h)=C(2N,N) [N(N−1)...(N−h+1)]/[(N+1)...(N+h)]`.

Dividing this by C(N,h) cancels the entire desired falling product and leaves

`C(2N,N−h)/C(N,h) = C(2N,N)/C(N+h,h)`.

Thus this proposed reformulation proves exactly a forward-binomial divisibility condition, rather than recovering the missing falling factor.

There is a small exact illustration even on the central diagonal. With h=2 and N=6, the source's cancellation hypothesis holds:

`gcd(C(8,2),C(6,2))=gcd(28,15)=1`,

and indeed `28 | C(12,6)=924`. Nevertheless the falling product for target k=1 is `6·5=30`, which does not divide 924. This demonstrates the logical failure of the proposed implication; it is not a counterexample to the existential target, which may choose a different N.

The polynomial-avoidance lemma is sound for its stated use: its constant coefficient one prevents any prime from excluding every residue class, and elementary inclusion–exclusion supplies a permitted argument. Its success at choosing a small prospective divisor does not prescribe the prime factors of a long block near an independently large N.

### Gaps

- No alternative identity was found that puts the desired falling divisor on the cancellable side with an auxiliary factor that the source's coprimality sieve can control.
- Replacing a divisor by a nearby or larger binomial coefficient is not valid divisibility reasoning. No monotonicity argument was used to make that replacement.

## What arithmetic must a genuine construction overcome?

### Takeaway

Any sufficiently large witness needs a long block of numbers whose prime factors are all at most sqrt(2n), together with sufficient carries at every dividing prime. The smooth blocks exist unconditionally: a classical Chinese-remainder/cyclotomic construction supplies arbitrarily strong fixed smoothness. It can also handle every prescribed finite set of primes uniformly. The unresolved condition is simultaneous carry multiplicity at all newly appearing prime factors.

### Cited Findings

- Kummer's carry interpretation and the central-binomial valuation formula are recalled in [2610.00239v1, §1.3](https://hexagonmath.org/pdf/2610.00239v1). The exact inequalities below are independently derived applications, not results claimed by that paper.
- Balog and Wooley, [On strings of consecutive integers with no large prime factors](https://www.math.purdue.edu/~twooley/publ/1998%20consec.pdf), J. Austral. Math. Soc. (Series A) 64 (1998), 266–276, [DOI](https://doi.org/10.1017/S1446788700001750), prove a stronger smooth-string theorem in Theorem 1. Their Lemma 2.2 uses Chinese-remainder exponent choices and cyclotomic factorization. The fixed-length argument below is verified directly; it should not be presented as a new smooth-block theorem. More detail is preserved in `cyclotomic396.md`.

### Inferences

**Large-prime obstruction.** Suppose 0≤i≤k and a prime p divides n−i, with

`p>max(sqrt(2n),2k)`.

Write n=ap+i. Since p²>2n, the base-p expansion has only these two digits, and 2a<p. Also 2i<p. Adding n to itself in base p therefore has no carry, so

`v_p(C(2n,n))=0`.

But p divides the target product, a contradiction. In particular, if n>2k² then every prime factor of every n−i, 0≤i≤k, must be at most sqrt(2n). This smoothness is necessary, not sufficient: prime powers from all the factors still have to fit into the carry count.

**An exponential size constraint.** The falling factorial of length k+1 is a multiple of (k+1)!. Legendre's formula gives

`v_2(C(2n,n))=s_2(n)`,

where s_2 denotes binary digit sum. Therefore any witness must satisfy

`s_2(n) ≥ v_2((k+1)!) = k+1−s_2(k+1)`.

The smallest nonnegative integer with at least u binary ones is 2^u−1. Hence the explicit necessary bound

`n ≥ 2^(k+1−s_2(k+1))−1`.

This eventually exceeds 2k², so the smooth-block obstruction applies to **every** witness once k is sufficiently large. A finite construction restricted to small n cannot avoid that issue for the universal problem.

**Why the source's smallness is not the needed smoothness.** The polynomial divisor C(h+t,h) is small relative to m when t is chosen subpolynomially in m. Its prime factors are consequently small relative to that independent m. But its constituent numbers sit near t, while 396 requires the entire falling block near the central index n. Identifying those locations brings back the forbidden diagonal relation and loses the supplied subpolynomial freedom.

**Verified classical construction of the required smooth blocks.** Fix k and epsilon>0. For each b=1,...,k+1 choose a squarefree integer d_b, with the d_b pairwise coprime, such that phi(d_b)/d_b<epsilon. This is possible using disjoint finite blocks of primes, because the sum of prime reciprocals diverges even after removing finitely many primes. Put D=product_b d_b. For each prime p≤k+1, the Chinese remainder theorem gives an exponent E_p satisfying

`E_p ≡ v_p(b) (mod d_b)` for all b.

Increasing E_p by a multiple of D makes it arbitrarily large. Set A_0=product_(p≤k+1) p^E_p. Then A_0/b=U_b^d_b for a positive integer U_b. With A(t)=A_0 t^D one obtains

`A(t)−b=b product_(d|d_b) Phi_d(U_b t^(D/d_b))`.

Every displayed cyclotomic factor is an integer polynomial in t of degree

`(D/d_b) phi(d)≤D phi(d_b)/d_b<D epsilon`.

Its absolute value is O(A(t)^epsilon), with a constant depending only on the fixed construction. Thus for sufficiently large t every prime factor of A(t)−b is at most A(t)^(2epsilon). For n=A(t)−1 and 2epsilon<delta, enlarging t gives that every n−i, 0≤i≤k, is n^delta-smooth. Taking delta<1/2 removes the earlier large-prime-factor obstruction. This proves existence of infinitely many such smooth blocks; that existence is not an outstanding gap.

**Uniform small-prime carry control.** Increase E_p while preserving its class modulo D until E_p>max_b v_p(b) and E_p≥v_p((k+1)!). For every t≥1,

`v_p(A(t)−b)=v_p(b)`,

so the target product has valuation v_p((k+1)!). Meanwhile n=A(t)−1 has at least E_p trailing base-p digits equal to p−1, which give at least E_p carries when n is doubled. This proves the required divisibility inequalities simultaneously for every p≤k+1. Any additional fixed finite set of primes can be included in A_0: for p>k+1 take E_p to be a positive multiple of D. Such a prime divides A(t), but divides none of its k+1 neighbors. The perfect-power identities remain valid.

**Exact remaining bridge.** A new prime p>k+1 divides at most one neighbor A(t)−b. The required inequality is

`sum_(j≥1) [ {n/p^j}≥1/2 ] ≥ v_p(A(t)−b)`.

When p>2k, the first summand is zero, since n mod p=b−1≤k<p/2. All required carries must then occur at higher positions. Cyclotomic order congruences modulo p do not specify these higher digits. A fixed finite CRT condition cannot control the primes that first appear after choosing t. Likewise an elementary residue-class sieve over t≤T has no supplied uniform error estimate for all prime divisors of a high-degree polynomial value. No argument establishing the displayed inequality for every new prime factor simultaneously was obtained.

**Deterministic carry-free family.** The failure of smoothness alone is not merely a small numerical effect. Fix D≥2 with phi(D)/D<epsilon. For every sufficiently large prime p put n=(p+1)^D−1. The cyclotomic factors Phi_d(p+1), d|D, all have degree at most phi(D), so n is n^(2epsilon)-smooth for all sufficiently large p. But

`n=sum_(j=1..D) C(D,j) p^j`.

For p>2 max_j C(D,j), this is literally the base-p expansion; each digit is less than p/2. Doubling has no carry, hence p divides n while p does not divide C(2n,n). Infinitely many primes satisfy this bound. Thus even arbitrarily strong fixed smoothness inside a perfect-power-minus-one family does not force a required carry. This does not rule out carefully selected successful parameters in the simultaneous construction.

For a two-neighbor illustration, n=64 and n−1=63 have only prime factors 2,3,7, all below sqrt(128). Yet 64 has base-7 digits 121, doubling to 242 without carries, so 7 does not divide C(128,64).

No bounded search was needed for these deductions. The classical smoothness construction and finite-prime carry control are complete lemmas. The all-new-primes carry condition remains unresolved, so these observations are neither a full positive solution nor a disproof of 396.

### Gaps

- A full construction for every k, with simultaneous control of all prime factors and all carry multiplicities, remains absent.
- No value of k was proved to have no witness. Thus these obstructions do not disprove the target either.

# Hexagon series transfers: 269, 263, and 264

Research date: 15 November 2026. No complete solution of a still-open listed target was obtained. The two-prime case of 269 is a complete special case, but was already proved in a June 2026 forum post and does not close the catalogue's universal statement.

## Which exact targets and Hexagon theorems are actually involved?

### Takeaway

The two notions of irrationality sequence in 263 and 264 are different. The new square-root-of-three theorem concerns a weighted product series; its stronger growth threshold cannot be substituted into a theorem about ordinary reciprocal sums.

### Cited Findings

- [269's pinned target](https://conjectures.io/problems/erdos269-erdos-269-variants-irrational) quantifies over **every** finite set P of primes with at least two elements. If the positive P-smooth integers are listed increasingly, it asks that the sum of reciprocals of their running LCMs be irrational. [Its source](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/269.lean) includes the empty-prefix LCM term 1; this adds a rational constant to the usual indexing and does not affect irrationality.
- [263(i)](https://conjectures.io/problems/erdos263-erdos-263-parts-i) asks that every positive integer sequence b_n with b_n/2^(2^n) tending to 1 have irrational reciprocal sum. The comparison sequence is required to be positive and strictly increasing. This is **relative perturbation**, rather than arbitrary integer multiplication. [Exact definition](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/263.lean).
- [264(ii)](https://conjectures.io/problems/erdos264-erdos-264-parts-ii) instead quantifies over bounded integer sequences c_n, with c_n nonzero at every index and n!+c_n nonzero at every index. It asks that every sum of 1/(n!+c_n) be irrational. Negative perturbations are permitted. [Exact definition](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/264.lean).
- The full six-page [Hexagon 2611.00428v1](https://hexagonmath.org/pdf/2611.00428v1), Theorems 1.1–1.2, treats **Σ c_n/(a_n² a_(n+1))**. The general theorem requires nondecreasing positive integer a_n, positive integer c_n bounded by n^η eventually, a_n² a_(n+1)≥n^(1+τ) eventually, 0≤η<τ, and limsup log(a_n)/(sqrt(3))^n=infinity. The proof clears partial sums by (product through N of a_i²) times a_(N+1), then selects cumulative-logarithm peaks. The downloaded PDF and extracted text are preserved in this folder.
- [Hexagon 2610.00588v1](https://hexagonmath.org/pdf/2610.00588v1), Theorem 1.1, bounds the length of a **finite** Pierce remainder orbit with a fixed integer dividend. Theorem 6.2 constructs positive integral Hankel invariants specifically from that orbit's moment model. It does not assert irrationality of general positive infinite reciprocal sums.
- [Hexagon 2611.00101v1](https://hexagonmath.org/pdf/2611.00101v1), Theorems 1.1–1.2, concerns the fixed Baum–Sweet sequence over F2 and its explicitly described continued fractions. It is not a theorem that Hankel determinants of arbitrary low-complexity or rotation sequences are automatic.
- [Hexagon 2611.00432v1](https://hexagonmath.org/pdf/2611.00432v1) proves its three stated chi/Ti irrationality families. Proposition 3.1 requires rational polynomials P_h of degree at most h, controlled denominator clearing, exponentially small values at the target on the h² scale, and nonvanishing at every rational point for infinitely many h. Its moment construction has exact half-integer-pole identities expressing all required moments through **one target number plus rational quantities**. These identities are a substantive hypothesis to reproduce in another application.

### Inferences

- If the allowed b_n of 263 are substituted for a_n in the square-root-of-three theorem, their growth satisfies its condition, but the conclusion concerns Σ1/(b_n² b_(n+1)), not Σ1/b_n. Relative asymptotics impose no factorization of b_n as a product of consecutive integer quantities. For example, the prime number theorem permits choosing prime b_n asymptotic to 2^(2^n); the product structure cannot be assumed from asymptotics.
- For 264, log(n!) divided by (sqrt(3))^n tends to zero. Even the growth hypothesis fails when n! is used as a_n, before the mismatch of series is addressed.
- Positivity of a Hankel determinant alone is insufficient. An application of 2611.00432 must additionally produce rational polynomials in the actual target, denominator estimates, and nonvanishing with the exact quantifiers. A matrix of positive smooth-LCM kernel values is not such a polynomial family.
- The proof of 2611.00428 was inspected through all four steps, including irregular growth. No error in that proof was identified. The obstacle here is applicability to the pinned targets, rather than an alleged defect in the weighted theorem.

### Gaps

- No exact transformation of arbitrary relative perturbations in 263 into the weighted product series with suitably bounded **integer** numerators was obtained.
- No moment/pole identity for the smooth-LCM sum or factorial perturbations was found that supplies the rational-polynomial hypotheses of the chi/Ti determinant criterion.

## Can the smooth-LCM sum be reduced to a complete value theorem?

### Takeaway

The two-prime case reduces completely to one transcendental Hecke–Mahler value. Three primes already introduce a binary carry of unbounded separation rank, so the same finite-factor reduction does not extend. This is not a proof that every possible scalar-series reduction is impossible.

### Cited Findings

- [Bugeaud–Laurent, Theorem 1.1](https://arxiv.org/pdf/2203.12901) applies to an arbitrary irrational real slope theta in (0,1), intercept rho in [0,1), and nonzero algebraic alpha,beta satisfying the stated convergence condition. In particular, the Hecke–Mahler value F_(theta,0)(beta,alpha) is transcendental if |beta|<1 and |beta alpha^theta|<1. For rho=0 it recovers earlier results of Loxton and van der Poorten. It does **not** assert a corresponding value theorem for a correlated three-index cone.
- The primary exposition [Running least common multiples: distinct values and multiplicities](https://wcook04.github.io/practical-formal-verification/maths/papers/erdos269-running-lcm-reasoning-surface--complete.html) credits Steve Fan's 26 June 2026 post for the two-prime factorization and transcendence deduction. It explicitly leaves the original repeated sum open for three or more primes. It also proves arbitrary-order rank of the three-prime kernel, calculates surviving boundary terms in weighted finite differences, and distinguishes these obstacles from an irrationality proof. Its distinct-running-value results concern a different sum.

### Inferences

The following calculations were independently derived before locating Fan's prior argument. They are included to make the transfer and its limitation reviewable, without claiming novelty.

Write P={p_1,...,p_d}, lambda_i=log(p_i), and define

`H(x)=product_i p_i^floor(log(x)/log(p_i))`.

The running LCM through a P-smooth integer a is exactly H(a): every relevant prime power no larger than a is itself P-smooth and therefore has already occurred; no larger prime power can divide an earlier integer. Unique factorization gives the exact repeated sum

`R(P)=sum_(n in N^d) product_i p_i^(-floor((sum_j n_j lambda_j)/lambda_i))`.

It converges absolutely: H(a)≥a^d/(product_i p_i), so the sum is bounded by a constant times the convergent Euler product over the finite prime set with exponent d. This formula retains the multiplicities of equal running LCMs.

For P={p,q}, with p<q and theta=log(p)/log(q), define

`A=sum_(i>=0) p^(-i) q^(-floor(i theta))`,

`B=sum_(j>=0) q^(-j) p^(-floor(j/theta))`.

Floor addition by integers gives R({p,q})=AB. Partitioning the positive lattice quadrant along the irrational line j=i theta gives

`(p−1)A+(q−1)B=p+q−1`.

More explicitly, if F=F_(theta,0)(1/p,1/q), geometric summation gives

`A=p/(p−1)−(q−1)F`,

`B=1+(p−1)F`.

Here theta is irrational by unique factorization, both arguments are nonzero rational numbers, and the value theorem's convergence inequalities hold. Hence F, and therefore A, are transcendental. Since B is a nonconstant affine rational expression in A, AB is a nonconstant quadratic rational polynomial in A and is transcendental as well. This last polynomial step is essential: a product of two arbitrary transcendental numbers need not be irrational. The extra empty-prefix term in the pinned formal definition is harmless.

For P={p,q,r}, fix the exponent of r to zero. Put alpha=log_r(p), beta=log_r(q). The kernel factors only as

`K(i,j,0)=U(i)V(j) r^(-floor({i alpha}+{j beta}))`,

where U and V are the separate p-ray and q-ray running-LCM reciprocals. The final factor is 1 or 1/r and depends jointly on both exponents. For each N, density of the two individual irrational rotations lets one choose row and column phases with this carry equal to 0 on and above a diagonal and 1 below it. The resulting rescaled N×N matrix has determinant (1−1/r)^(N−1), which is nonzero. Thus there is no fixed finite decomposition of K into row functions times column functions, even allowing arbitrary real or complex factors.

A small concrete check is P={2,3,5}: H(1)=1, H(2)=2, H(3)=6, H(6)=60, so the kernel rectangle has determinant

`1/60−(1/2)(1/6)=−1/15`.

The arbitrary-order argument gives the stronger obstruction. It rules out finite **kernel separation**, while leaving open representations that arise only after summing, or an entirely different multivariate transcendence argument.

### Gaps

- No theorem located in this round proves transcendence or irrationality of the required correlated d-index value for arbitrary finite d≥3.
- Rationality of the complete d-prime sum does not imply rationality, algebraicity, or even a rational relation among its two-prime subseries. Such an implication would have to be proved; positivity of the remaining terms is insufficient.
- The ordinary linear independence of logarithms of distinct primes proves the elementary slope conditions. It does not supply algebraic slopes, an algebraic self-similar transformation matrix, or the hypotheses of higher-dimensional Mahler-method results.

## Do determinant, finite-difference, or recurrence refinements close the remaining gap?

### Takeaway

The investigated refinements preserve the actual arithmetic obstruction. None provides the universal irrationality conclusion, and the earlier two-prime result is not counted as a new solution.

### Cited Findings

- The exact source of 263 records that its known super-doubly-exponential criterion uses a growth scale strictly larger than 2, while the candidate has precisely a_n=2^(2^n). [Koizumi's 2025 theorem](https://arxiv.org/abs/2504.05933) gives an almost-everywhere conclusion for the base alpha; that statement cannot select alpha=2.
- [Kovač–Tao](https://arxiv.org/html/2406.17593v3) explicitly separates the different irrationality-sequence notions. Their negative Type 2 theorem assumes a_(n+1)/a_n² tending to zero, which fails at the exact square-growth candidate; their other results do not identify all allowed bounded factorial perturbations as irrational.

### Inferences

**Cleared tails.** Grouping the smooth-LCM series into prime-power jump blocks produces a bounded alphabet of integer radices but polynomially growing block numerators. Under a hypothetical rational value, a fixed integer multiple of each sufficiently late cleared tail is integral. Unlike the distinct-running-value sum, these cleared tails grow polynomially in the event index. Their integrality therefore does not put them in a finite state set or force periodicity of the prime-clock word.

**Higher finite differences.** An attempted route was to cancel the polynomial growth using high-order differences along near-returns of the logarithmic rotation. The issue is not merely that one has to take more differences. The actual block counts contain moving boundary strips from the smooth exponent lattice, and the common-denominator correction also changes with the index. An ordinary difference of the numerators is not a difference of tails at the same arithmetic scale. The exact weighted shifts retain extra strip contributions. I did not prove sparsity, sign, or a nonzero gap estimate for those contributions with the strength required for an irrationality criterion.

**Smoothness shortcut rejected.** One might try to model the cleared tail as a polynomial in the index with smooth torus-dependent coefficients, then take sufficiently many differences at a Diophantine near-return. No such differentiable finite representation has been established: irrational simplex counts have discontinuities at arbitrarily fine boundary phases. Assuming the high derivative bounds would insert the central missing result. This was not used as a proof.

**Hankel route.** The carry kernel supplies nonzero minors of every size, but these are determinants of known rational kernel entries. They are not polynomials in R(P). To reproduce the chi/Ti argument one needs exact identities expressing a suitable whole moment family through the single unknown R(P), and sufficiently efficient denominator clearing. Neither is implied by the kernel's large rank. Similarly, a rational number's finite Pierce orbit does not coincide with the infinite positive smooth-LCM expansion, so the finite-orbit length bound yields no contradiction here.

**263 and the square-root-of-three base.** Relative perturbations may be arbitrarily large in absolute value, although they are o(2^(2^n)). The allowed denominator could even be prime. No integer weighted-product encoding with polynomially bounded numerator was obtained. The observation that both growth scales are double exponential does not bridge the distinct series.

**264 includes an older hard instance.** Taking c_n=−1 from n=2 onward and adjusting the first two indices to avoid zero denominators reduces its asserted conclusion to irrationality of the factorial-minus-one series in problem 68, up to a rational finite prefix. The proposed general theorem therefore has to handle that genuine arithmetic instance as well. A proof for most perturbations or one favorable periodic perturbation would not suffice.

### Gaps

- The full universal repeated-LCM irrationality statement for all finite prime sets remains unproved here.
- No counterexample, full Type 2 irrationality proof for the exact base 2, or full bounded-perturbation factorial proof was obtained.
- No expensive bounded search was run: numerical values and finite denominator exclusions cannot decide these infinite-series quantifiers. The saved computations in this folder are source PDF extraction only.

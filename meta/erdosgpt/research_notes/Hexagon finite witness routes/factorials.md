# Factorial targets 1056 and 1072: exact definitions and attempted bridges

Research date: 15 November 2026. **No complete solution or counterexample to any of the three live targets was obtained.** The source definitions were checked before choosing a route. No fixed-prime theorem is used as a varying-prime asymptotic, no prime-free factorial is substituted for an ordinary factorial above p, and no finite search is presented as resolving an infinite quantifier.

## What exactly do the pinned factorial problems require?

### Takeaway

Problem 1056 is equivalent to unbounded multiplicity of a nonzero factorial residue below a varying prime. Problem 1072 concerns the first occurrence of the particular residue −1, with either an infinitude or a relative-density-one conclusion. These are different assertions.

### Cited Findings

- The [live 1056 target](https://conjectures.io/problems/erdos1056-erdos-1056) remains open. Its [pinned source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1056.lean) asks: for every integer k≥2, there exist a prime p and strictly increasing natural boundaries b_0<...<b_k such that the product of the integers in [b_j,b_(j+1)) is 1 modulo p, for every j=0,...,k−1. The live prose's modulus “n” is a typo; the mathematical definition uses p.
- The two live targets [1072(i)](https://conjectures.io/problems/erdos1072-erdos-1072-parts-i) and [1072(ii)](https://conjectures.io/problems/erdos1072-erdos-1072-parts-ii) remain open. Their [pinned source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1072.lean) defines f(p)=min{n≥0:n!+1≡0 mod p}. Part (i) requires infinitely many primes with f(p)=p−1. Part (ii) requires one subset P of the primes of relative density one such that f(p)/p→0 along P. Division in the pinned type is real division.
- [Hardy–Subbarao, 2002, Problem G, printed p.557](https://www.math.ualberta.ca/~subbarao/documents/2002_Pillai.pdf) states both questions and the belief that the extremal primes have counting function o(x/log x). This is a conjectural statement, not an established density theorem.

### Inferences

**Exact 1056 equivalence.** A product equal to 1 modulo p contains no multiple of p. Since the intervals are adjacent, their union lies wholly between two consecutive multiples of p. Subtract that common multiple from every boundary. The resulting boundaries satisfy 1≤b_0<...<b_k≤p, without changing any product modulo p. Put q_j=b_j−1. Then 0≤q_0<...<q_k≤p−1, and

`product_[b_j,b_(j+1)) n = q_(j+1)!/q_j! mod p`.

All factorials are invertible in this range, so the product conditions are equivalent to all k+1 values q_j! being equal. Conversely, any such equal-factorial fibre supplies the boundaries q_j+1. Thus if

`B(p)=max_(a∈F_p^×) #{0≤n<p:n!≡a mod p}`,

the full target is exactly sup_(p prime) B(p)=infinity. Its “Noll–Simmons” variant has the same unbounded-fibre content under these formal definitions. The allowed singleton interval {1} explains why the p=17 example can acquire an extra initial interval; this changes a finite count only.

**1072 conventions.** Wilson's theorem makes the defining set nonempty and gives f(p)≤p−1. For odd p, any solution has n<p, because n!≡0 once n≥p. The exceptional prime 2 has f(2)=0, since 0!=1. It does not affect either asymptotic question. Part (ii) means density relative to primes, not density within all positive integers. Equivalently, for every fixed eta>0, the primes with f(p)>eta p have relative density zero. A diagonal selection of increasing cutoffs converts those level-set statements into one density-one convergence set.

### Gaps

- No unbounded-fibre construction was found for 1056.
- Neither infinitely many extremal primes nor density-one sublinear first occurrence was established for 1072.

## Does the Hexagon factorial distribution theorem supply the needed uniformity?

### Takeaway

No. Its actual theorem fixes the prime moduli and distributes prime-free factorial parts while the index interval grows. The targets need ordinary factorials on the initial interval below a prime that itself grows. Even a uniform power-saving error of the displayed shape would not supply the required first occurrence on a prefix of length eta p.

### Cited Findings

- [Hexagon 2611.00310v1, Theorem 1.1](https://hexagonmath.org/pdf/2611.00310v1) defines E_p(n)=v_p(n!) and U_p(n)=n!/p^(E_p(n)). For a fixed finite prime set, fixed valuation moduli r_p, prime-power exponents b_p and index modulus Q, it counts prescribed joint residues on every [A,A+N), with main term N/[Q product_p(r_p phi(p^b_p))] and error C N^(1−delta). Both C and delta depend on those fixed parameters; only A and N vary. Theorem 1.2 treats the part coprime to a fixed composite modulus. Remark 1.4 explicitly excludes growing parameters.
- The seven-page paper's digit-window identity, character contraction, carry truncation and Fourier inversion were read. No stronger prime-uniform first-occurrence theorem is stated there. The earlier [NT archive audit](../Open%20Hexagon%20witness%20attacks/full_nt_archive_audit.md) had already flagged the fixed-prime limitation; this round checked the actual theorem and its proof interface.

### Inferences

Ordinary n! agrees with U_p(n) only when n<p. For example, p=3,n=8 gives E_3(8)=2, U_3(8)=4480≡1 mod3, but 8!≡0 mod3. Imposing E_p(n)≡0 modulo a fixed r does not impose E_p(n)=0. Thus the source's valuation congruence cannot recover the required initial interval.

Specializing its one-prime count to [0,eta p) would have main term approximately eta for a prescribed unit residue. The theorem provides no control of C(p),delta(p), and an error of size C(p)p^(1−delta(p)) does not give positivity of a main term of bounded size. Longer intervals, where the theorem does ensure many occurrences, are outside the ordinary-factorial unit range. Arbitrarily many prime-free returns can occur without forcing many equal ordinary factorials in any one p-block.

**Additional archive match check.** The 999-work metadata were searched for factorial, Wilson, finite-field, character-sum, permutation and orbit frameworks. The only direct factorial-distribution match is 2611.00310. [2611.00076](https://hexagonmath.org/abs/2611.00076v1) concerns exact Wilson multiplicity in F_q[t], not the integer factorial ordering. [2611.00135](https://hexagonmath.org/abs/2611.00135v1) concerns finite-field factorization algorithms. [2610.00643](https://hexagonmath.org/abs/2610.00643v1) concerns Davenport constants, which control arbitrary subsequences rather than adjacent blocks. None supplies the required integer-factorial fibres or first-occurrence theorem. No unverified Hecke zero-free claim was invoked.

### Gaps

- A new theorem controlling the initial ordinary-factorial segment uniformly over varying prime moduli is missing.
- The finite-field analogues do not identify their polynomial ordering with the natural ordering of the integers 1,...,p−1.

## Can prime averaging or a fixed algebraic construction close either target?

### Takeaway

The nearby published results do not provide the required prime coverage or unbounded factorial fibre. A direct algebraic construction with fixed interval lengths also fails to produce an infinite prime family: Schur irreducibility makes its common-root resultant nonzero. This is a proved obstruction to that construction, not a disproof of 1056.

### Cited Findings

- [Klurman–Munsch, Distribution of factorials modulo p, Theorem 2.1](https://archive.numdam.org/item/10.5802/jtnb.974.pdf) proves an average missing-value deficit of order at least log log x/log log log x. Its method uses the irreducible polynomials X(X+1)...(X+n−1)−1. A diverging deficit counts many repeated pairs, not necessarily a large single fibre.
- [Grebennikov–Sagdeev–Semchankau–Vasilevskii, On the sequence n! mod p](https://arxiv.org/pdf/2204.01153) gives lower bounds for the number of distinct factorial residues and represents every nonzero residue as a product of seven factorials with indices O(p^(6/7+epsilon)). It does not represent that residue by one factorial in the same range.
- [Lai, On the largest prime divisor of n!+1, Theorem 1.1](https://arxiv.org/pdf/2103.14894) proves limsup P(n!+1)/n>1+9 log2, with a positive-lower-density version for the indices. This selects large prime divisors of factorial shifts; it is not a density-one coverage theorem for prime moduli.

### Inferences

**The exact missing prime-coverage assertion.** For eta>0 set

`M_eta(X)=product_(1≤n≤floor(eta X)) (n!+1)`.

The full 1072(ii) statement is equivalent to demanding, for every fixed eta>0,

`#{prime p∈(X,2X]: p does not divide M_eta(X)}=o(X/log X)`.

Indeed, divisibility supplies f(p)≤eta X<eta p. Conversely f(p)/p≤eta implies f(p)≤2eta X on the dyadic interval, so p divides M_(2eta)(X). The harmless factor two disappears because the assertion ranges over every eta>0. Dyadic summation and the prime number theorem convert this to the relative-density formulation. The inspected fixed-prime distribution, value-set and large-prime-divisor results do not establish this coverage assertion.

Lai's theorem gives infinitely many distinct primes with f(p)/p bounded above by a fixed constant near 1/(1+9 log2). That remains far short of convergence to zero on a density-one set. Similarly a diverging deficit of factorial values is compatible with many disjoint pairs and maximum fibre size two. Neither result logically proves the pinned target.

**Fixed-length construction obstruction.** Let F_L(X)=product_(j=0..L−1)(X+j)−1. This polynomial is irreducible over Q. Here is a self-contained proof: if it had a nontrivial monic integer factorization g h, then at every X=−j the two integer values would multiply to −1. They would be opposite signs of one, so g+h would vanish at all L points. Its degree is less than L, hence g+h=0 identically, impossible for two monic polynomials. Gauss's lemma reduces rational factorization to this case.

Fix any sequence of at least two positive interval lengths with total length L, and let a<L be its first length. If every block has product one, the whole product and the first prefix both have product one. The starting point is consequently a common root modulo p of F_L and F_a. Their distinct irreducible degrees make them coprime over Q, so the integer resultant R=Res(F_L,F_a) is nonzero. Every witnessing prime for this fixed length pattern divides R. Thus a Chebotarev argument based on one common characteristic-zero root cannot produce the requested family. The interval lengths must vary to evade this obstruction; the target permits that variation, so no contradiction to 1056 follows.

More generally, for each fixed span L there is a nonzero product of these finitely many pairwise resultants such that, outside its finite set of prime divisors, no three equal factorials occur within any index window of span at most L. Counting many bounded-gap collision pairs therefore need not generate a long equal-factorial chain.

### Gaps

- No argument was found forcing an unbounded factorial fibre while permitting the required growing interval lengths.
- No uniform prime-coverage theorem for every eta>0 was proved, and no positive-density obstruction disproving it was proved.
- All outcomes here are exact scope checks and construction obstructions. None is counted as the genuinely new complete solution required by the user. No numerical factorial search or background process remains running.

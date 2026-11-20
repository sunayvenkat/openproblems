# Additive constructions: 749, 66 and the all-order1192 finite-basis problem

15 November 2026. **No genuinely new complete solution has been obtained.** The main attempt moved from749 to the uniform finite-basis construction for1192. No blind bounded search was run. The existing1192 gluing argument was independently audited rather than assumed. All new mathematical arguments below are written out; their novelty is not asserted.

## What exactly are the eligible targets and the usable Hexagon results?

### Takeaway

The three targets ask for different kinds of uniformity.749 requires lower density and a global pair bound;66 requires a pointwise asymptotic at every large integer;1192 requires a basis with bounded second moment for **every** fixed order. The actual Hexagon sources do not state the missing higher-order finite covering theorem.

### Cited Findings

- [Live749](https://conjectures.io/problems/erdos749-erdos-749) and its [pinned primary statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/749.lean) ask, for every epsilon>0, for a set A of natural numbers with lower natural density of A+A at least1−epsilon and ordered representation function r_A(n)=#{(a,b) in A²:a+b=n}=O_epsilon(1). An eventual bound is equivalent to a global bound after enlarging the constant for finitely many integers.
- [Live66](https://conjectures.io/problems/erdos66-erdos-66) and its [pinned statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/66.lean) require r_A(n)/log n to converge to one nonzero real constant along **all** natural n. Positivity forces that constant to be positive. A density-one asymptotic or two constant-factor bounds is insufficient.
- [Live1192](https://conjectures.io/problems/erdos1192-erdos-1192) and its [pinned statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1192.lean) require, for every integer r>=2, some A with every sufficiently large integer in rA and sum_(n<=x) f_r(n)²=O_r(x). Its f_r counts ordered tuples and allows repeated summands. The set and bound may depend on r. The primary source explicitly distinguishes Ruzsa's solved r=2 case from the all-order open question.
- Tomar, [Hexagon2611.00395v1](https://hexagonmath.org/pdf/2611.00395v1), Theorem1.1 and Corollary1.2, prove C1>=1.337 for a continuous autoconvolution extremal problem and deduce an asymptotic **upper** bound below1.2231 sqrt(gN) for large fixed g-Sidon sets in[1,N]. These theorems do not construct infinite sets or full higher-order finite bases. Its signed theorem also concerns an autoconvolution lower bound, not a representation construction.
- [Hexagon2610.00472v2](https://hexagonmath.org/pdf/2610.00472v2), Theorems1.1–1.2, counts parameters meeting two explicit trace conditions for the binary Welch function, via a Kloosterman sum. It proves failure of third-order sum-freedom for every relevant extension degree. It does not assert that three sums of its graph cover a group of the critical cardinality, or provide bases for every order. The trace/character-sum method is a possible finite-field framework, not an established transfer.

### Inferences

The primary general Sidon framework is [Cilleruelo–Ruzsa–Vinuesa, Generalized Sidon sets](https://arxiv.org/html/0909.5024), which distinguishes ordered and unordered representation conventions explicitly. The quadratic equation controlling sums of two curved graphs is exact; it can be used for constructions as well as upper bounds. The Hexagon inequality restricts possible parameters, but its constant cannot by itself contradict749, whose allowed representation bound grows with epsilon^{-1}.

No change to the authoritative preceding round was inferred from these overlaps. In particular, the earlier1192 finite reduction in `erdos1192-finite-reduction.tex` is a research artifact, not an independently published solution. It is audited below. The old finite moment-curve computations were read for scope but were not repeated or treated as an all-prime theorem.

### Gaps

- No inspected primary theorem supplies full r-fold coverage and critical O(group size) r-energy uniformly in the group size for every r>=3.
- This is a bounded targeted literature check, not a proof that no relevant theorem exists anywhere.
-66 was not promoted over1192: none of the finite constructions supplies its pointwise logarithmic asymptotic.

## Can the finite parabola construction give749 after a valid infinite assembly?

### Takeaway

The suggested finite model works, but stronger full-coverage finite two-bases have been known since Ruzsa. The missing issue is an infinite construction with controlled cross-scale pairs, rather than improving the density of one finite sumset.

### Cited Findings

- [Konyagin–Lev, The Erdős–Turán Problem in Infinite Groups, §1](https://math.haifa.ac.il/seva/Papers/ErTur.pdf) explicitly records Ruzsa's basis of F_p² with at most18 ordered representations and the consequence that every finite cyclic group has a two-basis with one absolute representation bound, independent of its order. The paper concerns groups; it does not transfer that assertion to the semigroup of nonnegative integers.
- [Tang, A note on a result of Ruzsa, II, Lemma2.3](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4CF73C55F601E88C1E2A95792322E2BD/S0004972710000353a.pdf/note_on_a_result_of_ruzsa_ii.pdf) gives an explicit union of three differently curved parabolas with full sum coverage and at most16 ordered representations, for the stated finite-field parameters. Its Theorem1.1 concerns a square-mean integer basis, not a global pointwise bound.
- [Cilleruelo–Trujillo, Infinite B2[g] sequences, introduction](https://citeseerx.ist.psu.edu/document?doi=a0e7a05c73bfbd262b7d0d38d6238390e1f3ac2f&repid=rep1&type=pdf) conjectures liminf A(x)/sqrt(x)=0 for **every fixed unordered g**; it says this is unknown even for g=2. Its theorem concerns a limsup. The vanishing liminf is proved for Sidon sets, corresponding to unordered g=1, but is not a proved obstruction for arbitrary g. The same quantifier distinction appears in [Cilleruelo, Probabilistic constructions of B2[g] sequences, introduction](https://citeseerx.ist.psu.edu/document?doi=8bbf0c92e5aaec5c24293bb642f0138efc9c0ba3&repid=rep1&type=pdf).
- The [749 discussion and status record](https://www.erdosproblems.com/forum/thread/749) reports that Bhalla already resolved the **upper-density** analogue in April2026. That reported result does not settle the lower-density target. Its proof was not independently reconstructed in this round.

### Inferences

**Verified finite model.** Fix a finite nonempty integer set C, k=|C|, and primes p large enough that all elements of D=C+C remain distinct modulo p. Put

`P_C={(x,x²+c):x in F_p,c in C} subset F_p²`.

For a target(u,v) and prescribed ordered c,d, the two parameters satisfy x+y=u and x²+y²=v−c−d. Eliminating y gives a nonzero quadratic, so there are at most two solutions. Consequently `r_(P_C)(u,v)<=2k²`.

Write z=2v−u² and let chi be the quadratic character, with chi(0)=0. The target is represented exactly when `chi(z−2e)>=0` for at least one e in D. Away from the |D| exceptional zeros, the missing indicator is `2^{−m} product_(e in D)(1−chi(z−2e))`, m=|D|. Expanding this product and applying the standard Weil bound to each nonempty squarefree product of distinct linear factors gives

`|P_C+P_C|/p² = 1−2^{−m}+O_C(p^{−1/2})`.

This proves the finite density assertion; it is not an integer lower-density theorem. Indeed the cited classical finite bases already give density one with an absolute representation bound.

**Necessary global counting.** If lower density(A+A)>=d>0, let m=A(x). Distinct sums at most x are at most m(m+1)/2. Thus, for every eta>0, eventually `m>=sqrt(2(d−eta)x)−1`; equivalently `liminf A(x)/sqrt(x)>=sqrt(2d)`. The earlier message's stronger shorthand `sqrt(2dx)−O(1)` is withdrawn: an exact lower-density boundary need only give an o(sqrt(x)) error. A749 construction would therefore also give quadratic growth for an infinite B2[g] set for some fixed g. For g>=2 this is a genuinely open construction issue, **not** a known impossibility theorem.

**Why separate finite bounds do not control a union.** Let S={3,3²,...,3^m}, T=3^{m+1}−S. Both S and T are Sidon sets, with ordered pair counts at most two. They lie in disjoint intervals, yet every one of the m complementary pairs sums to3^{m+1}; the union has at least2m ordered representations there. Hence no pointwise union bound follows from the two individual bounds. The L2 triangle argument used for1192 does not have an L-infinity counterpart.

**A precise sufficient interface.** Suppose blocks B_j lie in `[lambda^j,L lambda^j]`, lambda>1, and both `r_(B_j)<=G` and `r_(B_j,P_(j−1))<=H` hold globally, where P_(j−1) is the entire earlier union. A represented n has its largest block index in `n/(2L)<=lambda^j<=n`, only boundedly many choices. Thus the full union has a global pair bound depending only on G,H,lambda,L. Near-complete coverage at every scale would then address749. The required bound is against the **entire** earlier union, rather than each old block separately. No such augmentation theorem was proved.

**A rejected p-adic replacement.** Replacing F_p by Z/p^m and using the parabola does not retain a uniform representation bound. At the target(2a,2a²), all pairs `a+t,a−t` with `p^m|t²` are representations. There are `p^{floor(m/2)}` such t. This rules out the simple fixed-prime ring-tower repair; it does not rule out other carry constructions.

### Gaps

- Sparse scales can preserve small representation counts but do not supply the necessary lower-density estimate at intervening scales. A finite model alone supplies neither that estimate nor the cross-scale bound H.
- A positive answer for sufficiently large fixed g is not dismissed on the basis of the conjectured vanishing liminf.
- No749 construction or full disproof resulted.

## Is the1192 finite-to-integer bridge sound, and can a full finite r-basis now be constructed?

### Takeaway

The existing gluing bridge is valid with one constant uniform over all large dyadic moduli; neither carries nor block transitions introduce the previously suggested additional gap. The remaining finite construction was not completed. A new exact obstruction explains why fixed finite scalar dilations of the cubic moment curve cannot establish coverage at every large prime.

### Cited Findings

- Ruzsa's [primary publisher abstract for A just basis](https://link.springer.com/article/10.1007/BF01302934) expressly proves a nonnegative integer two-basis with sum_(n<=N)r_A(n)²=O(N), not merely a weaker first-moment assertion. The explicit primary [Tang2010 Theorem1.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4CF73C55F601E88C1E2A95792322E2BD/S0004972710000353a.pdf/note_on_a_result_of_ruzsa_ii.pdf) independently records a quantitative linear second-moment bound.
- The [pinned1192 source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1192.lean) identifies the all-order question as open. The primary order-two group theorem in [Konyagin–Lev](https://math.haifa.ac.il/seva/Papers/ErTur.pdf) is not a theorem about all r-fold sums.
- The source for the earlier local bridge is `erdos1192-finite-reduction.tex`; it is an unreviewed local artifact. The proof below was independently checked in this round. No claim of publication or novelty is made.

### Inferences

For a finite set B define `E_r(B)=sum_n(1_B^{*r}(n))²`; use cyclic convolution for `E_(r,q)`. Nonnegative coefficient monotonicity and the Fourier L^{2r} triangle inequality give

`E_r(union_i B_i)^{1/(2r)} <= sum_i E_r(B_i)^{1/(2r)}`.

The proof uses the Fourier transform of the **sum** of indicators and Minkowski, after pointwise coefficient domination by that sum. It does not compare absolute values of Fourier transforms pointwise.

**Audited finite-to-integer theorem.** Fix r>=2. The full integer assertion is equivalent to the existence of one K_r<infinity and j0 such that, for **every** j>=j0, a set `B_j subset Z/(2^j)` satisfies `rB_j=Z/(2^j)` and `E_(r,2^j)(B_j)<=K_r 2^j`.

For sufficiency put q=2^j, choose representatives B_j in[0,q), and define `V_j=union_(ell=1..4)(B_j+ell q) subset [q,5q)`. For `n in[2rq,4rq)`, choose r representatives whose sum s is congruent to n modulo q. Since `0<=s<=r(q−1)`, the integer `k=(n−s)/q` belongs to[r,4r]. It is a sum of r integers in[1,4], so n belongs to rV_j. These intervals tile a tail as q doubles. The basis property therefore holds across every block transition.

Integer equalities imply cyclic equalities, so `E_r(B_j)<=E_(r,q)(B_j)`. The energy triangle inequality gives `E_r(V_j)^{1/(2r)}<=4K_r^{1/(2r)}q^{1/(2r)}`. For A=union V_j, only q<=x can contribute to A intersect[0,x]; summing the geometric series yields

`sum_(n<=x)f_(r,A)(n)² <= 4^{2r}K_r(1−2^{−1/(2r)})^{−2r}x`.

For necessity, project `X=A intersect[0,2q]` modulo q. Its image covers all residues by r-sums, because integer sums cover[q,2q). Let u be the projected multiplicity function. Integer r-sums of X lie in[0,2rq], so each residue has at most2r+1 possible integer lifts. Cauchy–Schwarz gives `E_(r,q)(image X)<=E_(r,q)(u)<=(2r+1)E_r(X)=O_r(q)`. This proves the equivalence with the right uniform quantifier.

A single fixed modulus is insufficient. The trivial whole group has `E_(r,q)=q^{2r−1}`, so its required ratio K grows as q^{2r−2}. Direct digit products also multiply energy ratios: `E_r(B^d)/|G^d|=(E_r(B)/|G|)^d`. Letting a constant depend on digit depth invalidates the bridge.

**Audited finite-field route, including carries.** A uniform family `C_p subset F_p^r` with `rC_p=F_p^r`, `E_r(C_p)<=K_r p^r` for all large primes would suffice. Put R=r(p−1)+1, Q=R^r and encode coordinates in base R. Every coordinate sum of r points lies in[0,R−1], so no carry is possible and encoded integer energy is at most the field energy. To cover every n in[0,Q), choose the coordinate sums s_i congruent modulo p to its base-R digits n_i and add one correction `sum_i p delta_i R^i`, where `delta_i=(n_i−s_i)/p` and `|delta_i|<=r`. There are at most(2r+1)^r fixed corrections. Their union of translates has energy O_r(p^r), covers[0,Q) by r-sums, and lies in[-2Q,3Q]. For any large cyclic modulus q, choose p comparable to q^{1/r}; then q<=Q=O_r(q). Projection modulo q has only O_r(1) integer lifts per r-sum residue, hence cyclic energy O_r(q). Apply the dyadic theorem. A set of good primes with a fixed multiplicative interval bound suffices as well; every prime need not work.

**Moment curves meet the energy requirement but not automatically coverage.** For p>r, `Gamma_p={(t,t²,...,t^r):t in F_p}` has `E_r(Gamma_p)<=r!p^r`: Newton identities recover the unordered parameter multiset from its first r power sums. A union of m invertible linear images has energy at most `m^{2r}r!p^r` by the energy triangle inequality. Thus a bounded number of suitable curves would suffice if their r-sums covered the whole group. Singular fibres are allowed, provided their total squared mass remains O_r(p^r).

The r=2 complementary-discriminant mechanism is genuinely special. For Q_a={(x,a x²)} and a+b nonzero, a cross-sum has discriminant `(a+b)v−ab u²`, up to a square factor. Pairs with proportional discriminants of opposite quadratic character can cover each other's holes. A signed r=3 moment sum with weights(+1,+1,−1) instead leaves a quadratic splitting condition after rationally solving the isolated parameter. No higher-order universal analogue was proved by substituting extra scalar curves.

**Proved obstruction for fixed scalar cubic curves.** Let Lambda be any fixed finite subset of nonzero rational numbers. For all good primes put `C_p=union_(a in Lambda) a Gamma_p subset F_p³`. Then `3C_p` fails to be F_p³ for infinitely many primes.

To prove this, fix an ordered weight triple(a,b,c). A representation of a cubic-axis target(0,0,w) satisfies `ax+by+cz=0` and `ax²+by²+cz²=0`. Eliminating z gives a nonzero homogeneous binary quadratic: its xy coefficient is2ab/c, which is nonzero in characteristic zero. Hence there are at most two projective directions over the algebraic closure. Choose normalized algebraic coordinates v for all these finitely many directions for every triple, and put `delta=a v_1³+b v_2³+c v_3³`. Form one number field K containing those coordinates, a cube root of every nonzero delta, and a primitive cube root of unity.

There are infinitely many rational primes admitting a good F_p specialization of all these constants in a fixed localized integral model. This needs only Schur's elementary theorem, not an unproved splitting hypothesis: take an integral primitive element theta for K and its nonconstant integer minimal polynomial f. All constants are rational polynomials in theta with finitely many denominators. The prime divisors of f(n), as n varies, are infinite; outside finitely many bad primes, `theta -> n mod p` specializes every required identity. For completeness, if all divisors of all f(n) lay in a finite set of primes with product P, take f(n0)=a≠0. Then `f(n0+aPk)/a` is an integer congruent to1 modulo P and has absolute value greater than one for sufficiently large k, a contradiction.

At each such good prime all projective directions specialize and exhaust the quadratic's roots. Every represented cubic-axis value is consequently `delta t³`, a cube or zero. The primitive cube root of unity survives, so p=1 modulo3 and noncubes exist. Thus two nonzero cube classes on that axis are missed. This proves the stated infinite-prime obstruction.

Its limitations matter: coefficients may depend on p; an infinite bad prime set need not obstruct a deliberately chosen good prime subclass; and a codimension-two missing axis may be fillable at acceptable energy cost. The proof therefore invalidates an **all-large-primes inference from the fixed-dilation experiments**, not1192 or all possible moment-curve constructions. Restricting merely to p=2 modulo3 is also not justified by the old data: the stored width-two computation has generic missing targets at p503. It was not rerun here and is not used as a universal theorem.

### Gaps

- The independent audit found no error in the local uniform gluing theorem. Its essential uniform finite hypothesis remains unproved for every r>=3.
- Neither the bounded targeted primary literature search nor the symbolic weighted-moment attempts produced full finite coverage for every order. A rational mixed-sum parametrization with a rational inverse off a small exceptional locus remains a possible construction interface, not an established object.
- The fixed-dilation obstruction is a family theorem only. No global nonexistence theorem or new full listed solution is claimed. No computation or exact candidate remains pending.

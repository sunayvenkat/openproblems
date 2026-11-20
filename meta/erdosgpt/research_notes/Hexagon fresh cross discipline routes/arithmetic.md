# Arithmetic: Erdős 873 and the prime-cover incidence bridge

15 November 2026. **Terminal result: no complete proof or counterexample. The requested goal remains unresolved.** No claim of a new target solution, restricted target solution, or publication priority is made below. This was one focused attack on 873, distinct from the previous 677 LCM-collision searches.

## 1. What is the exact live target, and which apparent construction is already known?

### Takeaway

The target concerns every positive increasing sequence, every positive exponent, and every positive real threshold. Although the formal existential permits k=0, that value cannot witness the target: the empty LCM is 1 and F(A,X,0) is infinite for X>1. All arguments below use k≥1. The apparently promising central-binomial polynomial construction is explicitly present in the 1980 primary paper and was withdrawn as a novelty candidate.

### Cited Findings

- The [live Conjectures.io page](https://conjectures.io/problems/erdos873-erdos-873) displays no accepted solution or published contribution. Its exact pinned type is `True ↔ ∀ (a : ℕ → ℕ), ∀ ε > 0, 0 < a 0 → StrictMono a → ∃ k, ∀ X > 0, F a X k < X^ε`, with the appropriate extended-real coercions. Here F counts starts whose entire k-term LCM is strictly below X. The bound has no multiplicative constant or eventual-X qualifier. The allowed k may depend on both the sequence and ε.
- The [pinned source metadata](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-erdos873-erdos-873-abbd104d8bb85620eb513d77-formalized/source-metadata.json) records category `research open`, no proof link, and type SHA-256 `f65bfe32e4ca49963d561bbe51dc02312f9b260863cd7537acd49d813914419c`. The [manifest](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-erdos873-erdos-873-abbd104d8bb85620eb513d77-formalized/manifest.json) lists no known proof collision. These are catalogue/validator observations, not an independent global literature theorem.
- [Erdős and Szemerédi, 1980, printed p.122](https://www.renyi.hu/~p_erdos/1980-15.pdf), explicitly take k=binom(2l,l) and all l-fold products from consecutive blocks of 2l integers, obtaining exponent 1/(2l). The same page asks the arbitrary-small-exponent question. Thus that exact family is historical. It is not a new consequence of Hexagon or of this research.
- [Letendre, arXiv:2503.12146v1, Proposition 1 and Conjecture 2](https://arxiv.org/html/2503.12146v1), distinguishes a proved bound for divisors near n^θ in intervals of length n^(θ²−η) from the conjectured interval length n^(θ−η). The latter is not an available theorem.

### Inferences

For fixed k, put L_i=lcm(a_i,...,a_(i+k−1)). A good window is a set of divisors of ONE L_i<X. Different good windows may have different L_i. Bounding divisors of one integer does not alone bound the total number of windows.

The existing span argument has a genuine remaining issue at a_i approximately X^(1/2). Letendre's θ² length corresponds there to X^(1/4); packing such windows can leave a positive exponent near 1/4. Reoptimizing that same inequality cannot establish an exponent tending to zero. This attack did not discover an improvement of that estimate.

The equal-degree polynomial idea has an elementary degree interpretation: distinct monic degree-d divisors of a degree-D polynomial inject into d-subsets of its D roots, counted with multiplicity, so there are at most binom(D,d) of them. Specializing at integers loses that fixed-degree control. Integer divisors form a valuation-poset antichain, and many different L_i are still permitted. I did not find the required integer height substitute. No polynomial-only classification was developed after the primary-source correction.

### Gaps

The 1992 journal PDF at `https://hrj.episciences.org/125/pdf` repeatedly timed out; a direct shell request also failed DNS resolution. The full 1980 primary paper was accessible and supplied the decisive correction. I did not establish absence of every possible later resolution; the live pinned target and current Formal Conjectures main declaration both remain marked open.

## 2. What exact bridge connects the Hexagon prime graph with whole LCM windows?

### Takeaway

There is an exact all-orders incidence identity, retaining the actual consecutive windows. The Hexagon results control a different operator. Replacing the incidence product by a bounded number of prime-graph steps is invalid even for six-term windows at the critical square-root scale.

### Cited Findings

- [Hexagon 2610.00349v1, Proposition 4.1 and Theorem 5.1](https://hexagonmath.org/pdf/2610.00349v1), studies the graph with edges n—np for prime p and np≤N. Edges labelled p>sqrt(N) form disjoint stars; the residual small-prime adjacency has norm comparable to N^(1/4)/sqrt(log N). Its detailed extreme-spectrum formulas concern that adjacency, rather than common-divisor incidence.
- [Hexagon 2610.00358v1, main theorem](https://hexagonmath.org/pdf/2610.00358v1), extends ordered prime-cover spectral estimates into polynomial rank bands: for fixed 21/61<θ<1/2 and N^θ/log N≤a≤N^θ, the a-th positive adjacency eigenvalue squared equals π(N/a)+O_θ(a/log N). Neither stated theorem counts consecutive common-LCM windows.

### Inferences: exact incidence factorization

The following identities are derived here directly from unique prime factorization; they are not asserted to be new theorems in the literature.

On basis vectors e_a, 1≤a≤N, define S_p e_a=e_(pa) if pa≤N, and zero otherwise. These are oriented prime shifts. For different primes they commute: either the full product fits below N, in which case both intermediate products fit, or both orders give zero. Each S_p is nilpotent. Define the divisor-incidence matrix

    Z_N(m,a)=1 if a divides m, and 0 otherwise.

Then the exact finite identity is

    Z_N = product_(p≤N) (I−S_p)^(-1).

Indeed each inverse is the finite geometric series in S_p. In the product, unique factorization makes every multiplier d occur exactly once; the term sends e_a to e_(da) when da≤N. Thus the (m,a) entry is exactly the divisibility indicator.

For every k≥1 and positive a_1,...,a_k≤N, define

    T_(N,k)(a_1,...,a_k) = sum_(m≤N) product_(j=1)^k Z_N(m,a_j).

Counting common multiples gives

    T_(N,k)(a_1,...,a_k) = floor(N/lcm(a_1,...,a_k)).

For the window equivalence, extend Z_N(m,a) by zero for every positive column index a>N; the tensor is then defined for all positive tuples. In particular, for real X>0 take N=ceil(X)−1. A positive integer L is <X exactly when L≤N. The good starts counted by F are therefore EXACTLY those original consecutive windows for which T_(N,k)>0. A window containing an entry above N is automatically bad, and its extended tensor is zero. When N=0 all columns are zero and there are no good positive windows. This respects the strict inequality, all real thresholds, and the entire LCM rather than only pairwise LCMs.

The k=2 Gram identity is

    (Z_N^T Z_N)(a,b) = floor(N/lcm(a,b)).

The Hexagon graph adjacency is instead A_N=sum_p(S_p+S_p^T). Its spectrum and star decomposition do not by themselves bound the product defining Z_N or the ordered k-fold tensor T_(N,k). A transfer requires a proved estimate for that product/tensor, including its dependence on k and on the numerical ordering of the selected vertices. No such estimate was obtained.

### Inferences: bounded-path lifts fail uniformly

The exact graph distance in the prime-cover graph G_N is

    dist(a,b)=Omega(a/gcd(a,b))+Omega(b/gcd(a,b)),

where Omega counts prime factors with multiplicity. Each prime edge changes one valuation by one, proving the lower bound. The path from a down to gcd(a,b), then up to b, attains it and stays below max(a,b)≤N.

For every integer t≥1, let a=2^t, b=a+1, N=ab, X=N+1. They are coprime, so their two-term LCM is N<X. Yet dist(a,b)=t+Omega(b)≥t+1. Also a²<N<b², so these two divisors lie within distance one of sqrt(N). For any proposed path-radius bound R depending only on k=2, choosing t≥R violates it. This is a counterexample only to that lifting assumption, not to 873.

A six-term version also retains the critical 1/4 span. Let n=2^t with t≥2, and take all six pair-products of n,n+1,n+2,n+3, in increasing order:

    n²+n, n²+2n, n²+3n, n²+3n+2, n²+4n+3, n²+5n+6.

They are distinct. Their LCM is exactly Q=n(n+1)(n+2)(n+3). To see this prime by prime, each prime divides at most two of four consecutive integers, and one of the six pairs includes all factors divisible by that prime. Thus its valuation in the LCM is its full valuation in Q. Taking X=Q+1 makes this one good six-term window. All terms have size comparable to sqrt(Q), and its span is 4n+6, comparable to Q^(1/4).

The pair a=n(n+1), b=(n+1)(n+3) in that window has gcd n+1, because gcd(2^t,3)=1. Consequently dist(a,b)=t+Omega(n+3)≥t+1. Thus a bound R depending only on k=6 also fails: t≥max(2,R) suffices. Any finite list can be made the initial segment of an increasing infinite positive sequence, so these are genuine allowed windows. The six-term construction is a specialization of the historical product family; only its diagnostic role for the attempted transfer is used here.

### Gaps

An exact algebraic connection is not an analytic estimate. The factorization retains arbitrarily long prime paths and creates high-order common-multiple constraints. No argument here derives a decreasing exponent from the Hexagon adjacency spectrum, from pairwise LCM cliques, or from a divisor-poset antichain. None of the diagnostic families refutes the target.

## 3. What global estimate is still missing, and what exactly was verified?

### Takeaway

The sequence-dependent choice of k does not avoid a uniform packing problem. A block-concatenation argument turns persistent polynomial-size packings into ONE counterexample sequence. The necessary packing estimate is not proved.

### Cited Findings

- The exact all-X quantifiers used below are those of the [pinned target](https://conjectures.io/problems/erdos873-erdos-873). The historical construction and current small-interval source are cited above. The reductions and finite checks below are explicitly our deductions, not results attributed to those sources.

### Inferences: an exact global packing formulation

For integers k,N≥1, let P_k(N) be the maximum number of pairwise disjoint closed intervals with integer endpoints, each carrying k distinct positive integers whose LCM is at most N. One can take each interval to be the span of its witness integers. All witnesses lie in [1,N], so this is a finite maximum. Then

    P_k(N) ≤ sup_A F(A,N+1,k) ≤ k P_k(N).

For the first inequality, concatenate the witnesses in numerical order and extend the resulting finite sequence beyond N. Every witness block is consecutive in the resulting sequence and good. For the second, partition the good start indices modulo k. In each residue class the k-term index blocks are disjoint and ordered, so their numerical spans are disjoint. Each class therefore has at most P_k(N) starts. This keeps the original consecutive-window condition; arbitrary cliques are not substituted.

Put

    beta_k = limsup_(N→infinity) log(max(1,P_k(N)))/log N.

These numbers lie in [0,1] and are nonincreasing in k. The full pinned target is equivalent to lim_(k→infinity) beta_k=0. In fact, when that limit is zero, one obtains a k depending only on epsilon, uniformly over A.

Proof of the nontrivial converse. Suppose beta=lim beta_k>0. Choose c=beta/2 and epsilon=beta/4. For each stage j≥2 use k_j=j. Because beta_(k_j)>c, arbitrarily large N have P_(k_j)(N)>N^c. Let B be the last integer already placed in a finite prefix. At most B numerically disjoint witness intervals have left endpoint at most B, since these are distinct positive integer left endpoints. Choose such an N so large that N^c−B>(N+1)^epsilon, discard those at most B intervals, and append the remaining k_j-term witness blocks. Every appended entry exceeds B and is at most N; hence the new prefix maximum is at most N. Choose N increasing from stage to stage. This constructs one infinite increasing A, with future blocks always above the current prefix. For every fixed k and every later stage j≥k, each appended k_j-block still contains at least one consecutive good k-window in the final A: its first k entries suffice, and their LCM divides the block LCM. Thus

    F(A,N_j+1,k) > (N_j+1)^epsilon.

For every k there is a violating threshold, contradicting the pinned target for this ONE A and this fixed epsilon. This proves the converse without changing LCMs by translation or scaling.

For the forward direction from beta_k→0 to the target, choose k with beta_k<delta<epsilon. Eventually P_k(N)≤N^delta. For real X set N=ceil(X)−1<X. The exact threshold identity gives F(A,X,k)=F(A,N+1,k)≤kN^delta<X^epsilon for all sufficiently large X, uniformly over A. The next paragraph absorbs the finite thresholds.

### Inferences: finite-X absorption is required

More generally, suppose a legitimate argument yielded, for fixed A and some k≥1, an eventual estimate C X^delta(log X)^B with delta<epsilon. Choose X_0≥2 such that it is strictly below X^epsilon for all X≥X_0. Enlarge k to an integer K≥max(k,ceil(X_0)). Since the LCM of the first k entries divides the full K-entry LCM,

    F(A,X,K) ≤ F(A,X,k).

For 0<X<X_0, positivity and strict increase give a_(i+K−1)≥i+K≥K≥X_0>X, so F(A,X,K)=0. Hence the eventual estimate would give the exact strict bound for EVERY X>0. This step does not repair a missing exponent estimate; it only handles the final quantifiers after one exists.

### Final concentrated completion attempt: an exact square-root divisor reformulation

The final attempt used the exact common-multiple tensor and the packing quantity above, without replacing them by bounded prime paths. It produced the following equivalence, not the missing bound. The disjoint-dilate argument and the square-root normalization were independently cross-checked with the combinatorics researcher. No novelty claim is made for this reformulation.

Define the uniform relative divisor assertion U:

    For every rho>0 there is an integer C_rho such that, for every integer L≥2
    and every real u≥1, at most C_rho divisors of L lie in
    [u, u+u L^(−rho)].

**The full pinned 873 target is equivalent to U.**

First assume U. Choose k≥2 with k>C_rho. For a good k-block with LCM L≤N and first entry u, L≥2. Its span H must exceed u L^(−rho); otherwise its k distinct entries violate U. Thus H>u N^(−rho). In a numerically disjoint family whose left endpoints lie in [2^j,2^(j+1)), consecutive left endpoints are separated by more than 2^j N^(−rho). Each such range therefore contains at most 1+N^rho blocks. There are at most 1+floor(log_2 N) ranges. Hence

    P_k(N) ≤ (1+N^rho)(1+floor(log_2 N)),

so beta_k≤rho. Since this works for every rho>0, beta_k tends to zero. The already-proved packing equivalence and finite-X absorption yield the exact pinned target.

Conversely, suppose U fails at some fixed rho>0. Divisor counts in those intervals are then unbounded. They cannot be unbounded with L confined to a finite set, because the total number of divisors of each such L is finite. Therefore, for every fixed k there are arbitrarily large L with at least k distinct divisors in such an interval. Choose k of them and write their actual first and last values as alpha and beta. They satisfy

    beta−alpha ≤ u L^(−rho) ≤ alpha L^(−rho).

Let D=floor(L^rho/2). For d=1,...,D, multiply this fixed k-term divisor block by d. Consecutive spans are strictly disjoint, since

    (d+1)alpha−d beta = alpha−d(beta−alpha) ≥ alpha/2 > 0.

Their endpoints are integers. Each scaled block has LCM at most dL≤DL. Consequently

    P_k(DL) ≥ D.

As L tends to infinity along these examples, log D/log(DL) tends to rho/(1+rho). Thus beta_k≥rho/(1+rho) for EVERY fixed k. This contradicts beta_k→0, which was proved equivalent to the full target. The argument uses original divisor blocks and positive integer dilation; it makes no unjustified translation of LCMs.

**U is in turn equivalent to the square-root divisor assertion in Letendre's Conjecture 1.** The primary paper states that for every epsilon>0 there should be a uniform bound on the divisors of M in the closed interval [sqrt(M),sqrt(M)+M^(1/2−epsilon)]. It is labelled a conjecture, not a proved input. — [Letendre, Conjecture 1](https://arxiv.org/html/2503.12146v1)

To derive U from that square-root assertion, take a relative cluster and let alpha be its first divisor of L. Set q=L/alpha, an integer, and M=L². Each qd in the scaled cluster is a divisor of M, because

    M/(qd)=alpha(L/d)

is an integer. The first scaled divisor is q alpha=L=sqrt(M), EXACTLY. The full scaled width is at most

    q alpha L^(−rho)=L^(1−rho)=M^(1/2−rho/2).

The square-root assertion at epsilon=rho/2 gives C_rho uniformly, with no varying-theta or starting-point assumption.

In the other direction, take divisors in [sqrt(L),sqrt(L)+L^(1/2−epsilon)]. If there are any, let alpha be the first. Their span is at most L^(1/2−epsilon)≤alpha L^(−epsilon). U at rho=epsilon therefore bounds their count. L=1 contributes at most one and is absorbed in the constant. Both arguments retain closed endpoints; comparisons with versions that omit either endpoint change a count by at most two.

Thus the final exact chain is

    full 873 ⇔ beta_k→0 ⇔ U ⇔ the uniform square-root divisor conjecture.

This is the precise remaining full gap. The inspected Hexagon adjacency theorems do not prove the square-root divisor assertion. Neither does the product/tensor identity. No uniform cap C_rho or ordered packing estimate with exponent tending to zero has been established in this attempt.

### Verification and terminal state

- `873-source-metadata.json`, `873-manifest.json`, and `873-pinned-source.lean` preserve the exact primary GitHub text retrieved in this attack. They are evidence records, not a proof submission. No Lean build was run.
- The saved source-metadata file's SHA-256 is `bc63fe633c8e1e0fbb281554240c1af323dbb45a806877cec33315ff97f73594`, exactly matching the pinned manifest's trusted hash.
- `verify_873_incidence.py` independently constructs the finite prime-shift product by exact row additions and compares it with the divisibility matrix for N=1,2,12,30,60,120. It also checks every corresponding Gram entry.
- The checker directly counts common multiples for 43,776 strictly increasing tuples of distinct entries with N≤18 and 1≤k≤5, verifying the whole-LCM tensor identity on those instances. It does not enumerate every ordered tuple with repetitions; the analytic identity covers those too. Breadth-first graph distances are compared with the Omega formula for all pairs at N=12,30,60,120.
- Exact six-term diagnostic windows are saved for t=3,4,8,16, with LCMs 7920; 93024; 4396353024; and 18448432970814849024. Their selected pair distances are respectively 4,5,10,17. The script checks distinctness, full LCM, scale inequalities, and the distance lower bounds. `verify_873_incidence.json` records the completed PASS result. These are diagnostic checks, not a finite target search or a proof of the unbounded estimate.

The missing theorem is a uniform ordered incidence/packing estimate forcing beta_k→0, equivalently the square-root divisor assertion proved equivalent above. The Hexagon prime-star results have not supplied it. The polynomial family is already in the primary literature, and the bounded-path repair is false. There is no complete candidate, pending certificate, ongoing computation, or target solution to submit from this arithmetic branch. The final concentrated completion attempt is terminal with the full goal unachieved.

### Gaps

The analytic source papers' full spectral proofs were not independently replayed in Lean, and the full 873 packing estimate remains unproved. Skipped: new target menus and polynomial-only classification. Material risk: treating the exact incidence identity, finite checks, or the historical lower construction as a complete solution would overstate the result.

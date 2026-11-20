# Erdős 624: diagonal increments and random-kernel list barriers

Research date: 15 November 2026. **No complete solution or counterexample to Erdős 624 was obtained.** This continuation does not run a large SAT search or treat a finite example as an asymptotic result. It proves a random-kernel obstruction to the list-relaxation route, including at the actual growing dyadic scales.

## Do the available small profiles disprove the new diagonal guesses?

### Takeaway

No verified p(5)≥17 example or primary source for such an example was found in the cheap targeted search. The proposed diagonal monotonicity p(h+1)≤2p(h) and the proposed central-binomial upper bound remain unproved and were not falsified by the certificates obtained here.

### Cited Findings

- The [pinned mathematical target](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) requires ground size and number of colours to agree. This differs from the generalized capacities M(N,h) and L_K(N,h).
- The previous [amplification audit](amplification.md) proves p(2)=3 and verifies p(4)≥10, while explicitly refuting several generalized-capacity recursions. Its [standard-library verifier](verify_capacity.py) now also verifies the six-point, six-colour h=3 construction below.

### Inferences

The proposed bound

`p(h)≤C(h,floor(h/2))+h+1`

would indeed imply p(h)/2^h→0, since the central binomial coefficient is O(2^h/sqrt(h)) and (h+1)/2^h→0. At h=5 it predicts p(5)≤16, so any exact witness P(17,5) would refute it. No such witness was obtained or relied on in this round. At h=4 the proposed bound is 11; the ten-point witness from the previous round does not refute it.

The previously disproved generalized inequalities do not settle diagonal monotonicity. In particular M(5,3)≥7>2M(4,2) uses seven colours on five ground points. It is not a P(7,3) witness and cannot be substituted into the diagonal p recursion. This distinction was kept throughout this continuation.

Here is the explicit construction P(6,3), checked independently by the verifier. Split the ground into A_0,A_1,A_2 and B_0,B_1,B_2. Give the empty set colour 0, every A singleton colour 1, and every B singleton colour 2. Give a pair within either group indexed i,j the colour 3+(3−i−j), and a cross pair A_i B_j the colour 3+(i+j mod 3). A pure A triple has colour 2 and a pure B triple has colour 1. A mixed triple already sees colours 0,1,2 and at least two of 3,4,5: its two cross pairs have distinct colours. Give the triple the possibly missing colour among 3,4,5, or any colour if all are already present. Thus every triple-cube has all six colours.

This construction proves p(3)≥6. It does not prove the upper bound p(3)≤6, which was not needed for the results here.

### Gaps

- No primary p(5) profile strong enough to test the central-binomial guess was located. A search miss is not an upper bound or a claim that no such construction exists.
- No proof of eventual monotonicity of p(h)/2^h, or of p(h+1)≤2p(h), was found. A finite profile cannot establish eventual monotonicity.
- No large or unbounded SAT computation was launched for P(17,5), P(12,4), or later boundaries.

## What would a density-increment criterion need to prove?

### Takeaway

The density-increment formulation would close the full target if proved uniformly for sufficiently large h at each fixed positive density. Without the large-h qualification it is already false at P(6,3). No restriction-and-merge operation satisfying the qualified criterion was established.

### Cited Findings

- The exact criterion uses the same [ground=colours definition](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) as the live target.
- P(6,3) and p(2)=3 are proved directly above and checked in [verify_capacity.py](verify_capacity.py).

### Inferences

**Conditional full-solution criterion.** Suppose that for every fixed c∈(0,1] there are delta(c)>0 and h_0(c) such that whenever h≥h_0(c), P(n,h), and n≥c2^h, one can construct P(n',h−1) with

`n'≥(1/2+delta(c))n`.

Then p(h)/2^h→0. To prove this, fix c. Choose an integer t such that c(1+2delta(c))^t>1. If an input exists at h≥h_0(c)+t, the criterion can be applied t times using the same c and delta(c), because the normalized density increases at every step. It yields a final density at least c(1+2delta(c))^t>1, contradicting the elementary bound n≤2^h. Only t=O_c(1) steps are needed; the construction is applied while h remains above its required threshold. Consequently no density-c input exists at sufficiently large h, which is the complete target.

Conversely, if the complete target already holds, the antecedent P(n,h), n≥c2^h is absent for all sufficiently large h. The criterion then holds vacuously. Thus the qualified criterion is a mathematically sound reformulation of the remaining difficulty, not a result supplied by the finite covering theorem.

**Failure without the qualification.** Take any c≤3/4, n=6, h=3. P(6,3) has normalized density 3/4. Any positive increment demands n'≥(1/2+delta(c))6>3 and therefore n'≥4. But p(2)=3, so no such P(n',2) exists. This is an exact obstruction to the all-h formulation; it does not disprove an eventual h≥h_0(c) version.

The list restriction in the previous audit preserves all colours but does not produce the asserted n' ordinary colour classes. Individual sections can miss many colours, and the simultaneous packing of all colour families is essential. No section-selection or fixed merging argument overcoming that issue was proved here.

### Gaps

- The required operation producing more than n/2 ordinary colour classes after reducing h is missing.
- A proof using only individual covers or a single list-valued restriction would need additional cross-colour or cross-restriction information. The next section gives a rigorous obstruction to omitting that information.

## How strong is the random-kernel obstruction to list restriction?

### Takeaway

Random binary kernels produce many complete antichain covers with controlled multiple occupancy of each subset. For fixed r they give normalized list capacity tending to one half, and the same mechanism survives at growing dyadic scales matching the proposed restriction. Thus the list relaxation alone cannot prove the needed loss for every positive constant density.

### Cited Findings

- The previous [amplification audit](amplification.md) defines L_K(N,r), proves M(N+r,2r)≤L_(2^r)(N,r), and explains why a list-valued restriction is weaker than a full colouring on all 2r-cubes.
- All linear-algebra and probabilistic assertions below are derived explicitly. No unverified coding-theory existence theorem or asserted Hexagon asymptotic theorem is an input.

### Inferences

**Kernel-cover lemma.** Let B be any binary matrix with r−1 rows and N columns, N≥r. Let F_B be the inclusion-minimal nonempty supports of vectors in ker B, truncated to supports of size at most r. This is an antichain, and every r-set Y contains a member of F_B. Indeed, the coordinate subspace F_2^Y has dimension r and B has rank at most r−1, so its restricted kernel has a nonzero vector. Among the kernel supports contained in that vector's support, choose an inclusion-minimal one. It is nonempty, belongs to F_B, and is contained in Y.

Now choose B uniformly by taking all its entries as independent fair bits. For each fixed nonempty A, its incidence vector is nonzero, and each row dot product is an independent fair bit. Therefore

`Pr(A∈F_B)≤Pr(B 1_A=0)=mu_r:=2^(1−r)`.

No full-rank conditioning is needed; the rank-at-most-r−1 condition is enough for every covering assertion.

**Many independent covers.** Take q−1 independent such matrices, with labels 1,...,q−1. Give the empty set the single distinguished label 0. At a nonempty set A of size at most r, put exactly the labels whose minimal kernel family contains A. Put empty lists at larger sets. Every r-cube contains every label: label 0 occurs at the empty set, and the kernel-cover lemma supplies all other labels.

For fixed nonempty A, the occupancy X_A is a sum of independent Bernoulli variables, each with probability at most mu_r. Hence it is stochastically dominated by Bin(q−1,mu_r), with mean bound lambda=mu_r(q−1). The standard exponential-moment argument gives, for delta>0,

`Pr(X_A≥(1+delta)lambda)≤exp(−lambda[(1+delta)log(1+delta)−delta])`.

For completeness, E exp(tX_A)≤(1−mu_r+mu_r exp t)^(q−1)≤exp(lambda(exp t−1)); apply Markov's inequality and take exp t=1+delta. When 0<delta≤1 the displayed exponent is at most −lambda delta^2/3. There are at most (r+1)N^r relevant subsets, so a union bound controls the maximum occupancy. Dependence between different subsets is irrelevant to that union bound.

**Fixed-r consequence with ground=colours.** Fix r≥2, let q=N→∞, and set

`K=ceil(lambda+sqrt(6(r+1)lambda log N))`.

For sufficiently large N, delta=sqrt(6(r+1)log N/lambda) is at most one. The probability that some nonempty subset has load above K is at most (r+1)N^r N^(−2(r+1)), which tends to zero. The empty-set load is one. Thus for all sufficiently large N there is a valid list colouring with q=N colours and maximum list size K. In particular

`L_K(N,r)≥N`, and `N/(K 2^r)→1/2`.

This preserves a unique empty colour, complete covers, and the antichain property for every other colour. It relaxes only the disjointness of the colour families. The statement concerns multiple occupancy K growing with N; it is not an ordinary P(N,r) construction.

**Growing dyadic consequence.** Fix any alpha∈(0,1/2). For each r let

`N_r=floor(alpha 4^r)`, `q_r=N_r+r`, and `K_r=2^r`.

Use q_r−1 independent kernel families on N_r coordinates and the unique empty colour as above. Their mean occupancy satisfies

`lambda_r=2^(1−r)(q_r−1)~2alpha 2^r<K_r`.

Choose a fixed delta>0 with 1+delta<1/(2alpha). For all sufficiently large r, (1+delta)lambda_r<K_r. The exponential-moment bound gives

`Pr(X_A>K_r)≤exp(−c_alpha 2^r)`

for a positive constant c_alpha. The number of relevant subsets is at most (r+1)N_r^r=exp(O(r^2)), so the union bound tends to zero. Therefore, for all sufficiently large r,

`L_(2^r)(N_r,r)≥N_r+r`.

This exactly matches the list relaxation produced by fixing r coordinates in a hypothetical diagonal P(n,2r), with n=N_r+r and normalized density n/4^r→alpha. Consequently the relaxation admits every fixed density alpha<1/2 at these growing scales. It cannot, by itself, exclude all positive densities. In particular this obstruction is stronger than a fixed-r example whose parameters fail to reach the conjecture's regime.

This does not construct a full colouring witnessing P(n,2r). It gives a colouring satisfying the 2r-cubes containing one prescribed r-set, via the list-lifting identity, but it does not supply simultaneous compatibility for other choices of the prescribed r-set. That is precisely the missing global condition.

### Gaps

- No way was found to turn the multiple-occupancy construction into disjoint covers; no counterexample to Erdős 624 follows.
- No theorem forces a density increment from the compatibility of all restrictions. The qualified increment criterion and the original asymptotic target remain unproved.
- The completed results here are barriers to the proposed proof mechanisms, not a claimed partial substitute for the user's required complete solution.

# Accepted Sidon saturation as possible groundwork for Erdős 1192

15 November 2026. **No new complete listed solution was obtained.** Erdős 156 is already accepted; Erdős 1192 remains open. Reading the actual accepted construction reveals bounded mixed signed fibers, but also a rigorous energy obstruction to directly converting that construction into the required single-set basis. No numerical search or old curve menu was run.

## Which exact target remains eligible, and what are its quantifiers?

### Takeaway

Erdős 156 is already solved and cannot count as a new result. The separately checked all-order basis problem 1192 is still open, so the accepted saturation construction was inspected only as potential groundwork for that different target.

### Cited Findings

- The [live Erdős 156 page](https://conjectures.io/problems/erdos156-erdos-156), checked on 15 November 2026, records approval on 4 November 2026, passed Lean verification, approved conjecture review and payment.
- The [accepted result and review decision](https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570) explicitly identify the full bound: maximal Sidon subsets of {1,…,N} of size O(N^(1/3)). The review says the formal statement matches the intended problem. Certification was published on 6 November 2026; this differs from the 4 November review-approval date.
- The earlier local catalogue also marks `Erdos156.erdos_156` solved, with submissions disabled. Earlier broad notes already recorded its closure, although no dedicated saturation note existed.
- The [live Erdős 1192 page](https://conjectures.io/problems/erdos1192-erdos-1192), checked again on 15 November 2026, still offers the full target and records no result. Its [pinned formal definition](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/1192.lean) counts ordered tuples, allowing repetitions: f_r(A,n)=#{(a_1,…,a_r) in A^r: sum a_i=n}. It requires, for every integer r≥2, some A⊆N with f_r(A,n)>0 eventually and sum_{n≤x} f_r(A,n)^2=O_r(x). The same source distinguishes the already-known r=2 theorem from the all-order question.

### Inferences

The 156 status gate was reported immediately. Only after explicit coordinator steering was its accepted proof reused as a potential source for 1192. The prior finite-to-integer reduction remains background; it was not rerun or relabelled as a new solution. Neither a signed cover alone, a colored representation bound, nor the r=3 case alone would settle the all-order target.

### Gaps

This pass did not compile the accepted Lean payload. Its public source was downloaded and the construction lemmas below were read directly. Official acceptance excludes 156 from eligibility independently of this source audit.

## What does the accepted maximal-Sidon construction actually provide?

### Takeaway

The construction combines a short quadratic Sidon seed with widely placed, periodically labeled anchors, then completes maximally only in controlled exceptional regions. It supplies a signed triple covering mechanism with useful typed fibers, rather than a general maximal-B_h or all-order basis theorem.

### Cited Findings

- The [pinned primary problem source](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/156.lean) defines minMaximalSidonSet(N) as the minimum cardinality over the finite collection of maximal Sidon subsets of {1,…,N}. The asserted bound uses real exponent (1/3: R) and Big-O along N→∞.
- The [pinned shared definitions](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjecturesForMathlib/Combinatorics/Basic.lean) define Sidon by uniqueness of unordered two-term sums, allowing equal summands. Maximality requires A⊆{1,…,N}, the Sidon property, and failure of the Sidon property after adjoining every missing x in that interval. The same source states an exact insertion criterion.
- The [actual accepted source](https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570/solution/download), saved as [accepted156.lean](accepted156.lean), defines B_p={t+2p(t² mod p):0≤t<p}; it proves |B_p|=p and B_p⊂[0,2p²). A fixed finite covering alphabet and a periodic hitting word select tagged anchors. Nonmultiples of p in the interior have the form anchor+b−c with b,c∈B_p. Two short end intervals and the residue class 1 mod p are handled by maximal completion, giving at most 14p points. Bertrand's postulate supplies primes at every sufficiently large cubic scale. Relevant local lines are 405–575,1396–1409,2497–2511,3000–3043,3294–3312 and3487–3556; final scale selection is at3677–3718.

### Inferences

Equivalently, the target says there are constants C,N₀ such that for every N≥N₀ some inclusion-maximal Sidon A⊆{1,…,N} has |A|≤C N^(1/3). A construction on merely infinitely many scales does not automatically establish this statement.

For a Sidon A and x outside A, the insertion criterion unpacks exactly to

\[
A\cup\{x\}\text{ fails to be Sidon}
\quad\Longleftrightarrow\quad
2x\in A+A\ \text{ or }\ x\in A+A-A,
\]

where the last difference can be read in Z, or as the equation x+a=b+c with a,b,c∈A. The old-old sums cannot collide, two new sums x+a=x+b cancel trivially, and the remaining collisions are exactly these two cases. Thus omitting the 2x condition would weaken the true maximality test. This is definition unpacking, not a new result toward the active goal.

The relevant anchor formula, in the source's notation, is

\[
T_h=p\{K(2rh+(h^2\bmod r))+4p+T+\delta_h\}
+2p^2\epsilon_h,
\]

where K,T, the finite alphabet bound M≥δ_h, and a word period are fixed independently of p; ε_h∈{0,1}. The second prime r satisfies r≤p and p/r≤2D for a fixed D. The anchor set has at most p points. The proof's generic completion returns a set containing the translated seed B_p+1; that inclusion is discarded from the displayed final existential proposition but retained by the actual chosen completion.

There is a genuine bounded-fiber consequence for the **colored** convolution

\[
R(x)=\#\{(t,b,c)\in T\times B_p\times B_p:t+b-c=x\}.
\]

For x not divisible by p, b−c is nonzero, hence has at most one ordered representation for each anchor because B_p is Sidon. Candidate baseline values lie in an interval of width at most pM+6p². Consecutive baselines are at least Kp(r+1) apart, since the quadratic ruler increases by at least r+1. Thus

\[
R(x)\le J:=1+\left\lceil\frac{M+12D}{K}\right\rceil
\quad(p\nmid x).
\]

If p divides x, every anchor is a multiple of p and reduction modulo p forces b=c, since B_p has one mark per residue. Therefore R(x)=p at an anchor and is zero at other such x. It follows that

\[
\sum_x R(x)^2\le J|T|p^2+|T|p^2\le(J+1)p^3.
\]

This calculation is an inference from the inspected construction, not an asserted theorem from its source. It identifies bounded mixed signed fibers at the correct cubic scale, while preserving the source's excluded residue class.

### Gaps

The accepted finite sign-pattern argument handles its own integer carries and two-term uniqueness. It does not state a higher-order moment-curve cover or all-order collision theorem. The typed signed bound above is not the energy of the untyped union T∪B_p∪(−B_p), and the cover initially excludes the residue and boundary exceptions.

## Can this construction and the actual Hexagon theorems close 1192?

### Takeaway

No. The direct source-retaining construction has too much third energy, and a counting argument shows that pruning its short difference seed cannot repair this while retaining cubic coverage. The inspected Hexagon theorems do not remove that obstruction or supply an all-order replacement.

### Cited Findings

- [Hexagon 2611.00395, Theorem1.1 and Corollary1.2](https://hexagonmath.org/pdf/2611.00395v1), read in full at the statement level, establish a lower autoconvolution constant C₁≥1337/1000 and the corresponding limiting large-g Sidon upper constant σ≤sqrt(2000/1337)<1.2231. Theorem1.3 concerns a signed-function lower bound. These are lower collision/maximal-convolution inequalities, not an upper higher-energy estimate or a basis construction.
- [Hexagon 2610.00562, Lemma5.2 and Section5.2](https://hexagonmath.org/pdf/2610.00562v1), read together with the proof, give this precise finite-field deletion tool: for odd q, a Sidon C⊂F_q^d and subspaces U_j, one can retain C' of size at least |C|−(1/2)sum_j(q^(dim U_j)−1) so every quotient modulo U_j is injective on C'. Each nonzero Sidon difference identifies at most one ordered pair; deleting an endpoint for each forbidden opposite pair proves the bound. The paper applies it to the classical parabola {(x,x²):x∈F_{q^k}} and then to graph labels. It supplies pair-sum uniqueness and quotient separation, not saturation or higher-order energy control.

### Inferences

Define ordered additive energy E_j(B)=sum_n r_{j,B}(n)². For the accepted seed, sum_n r_{3,B_p}(n)=p³ and |3B_p|≤6p². Cauchy–Schwarz gives the exact general lower bound

\[
E_3(B_p)\ge\frac{p^6}{|3B_p|}\ge\frac{p^4}{6}.
\]

Translation preserves energy, and adjoining points cannot decrease it. Thus the displayed maximal completion, or an untyped signed union retaining this seed, cannot have E₃=O(p³) at the natural scale N=Θ(p³). Even if its blocks are moved by O(p³), the same collisions persist and their sums still occur by O(p³). A uniform dilation into a cyclic group does not erase existing additive equalities. This obstructs this direct transfer, not every possible use of the accepted theorem.

The obstruction survives pruning. Suppose |T|≤C_Tp and B lies in an interval of length≤C_Bp², while T+B−B covers at least c p³ distinct targets. Counting triples forces |B|≥sqrt(c/C_T)p. But |3B|≤3C_Bp²+1, so

\[
E_3(B)\ge\frac{|B|^6}{3C_Bp^2+1}\gg p^4.
\]

Therefore no pruning of a short difference seed within this architecture can yield both its required coverage and the single-set energy O(p³). The Hexagon quotient-deletion lemma cannot by itself overcome this cardinality-versus-concentration barrier. Similarly, a positive-density subset of its parabola still has the higher energy forced by its two-dimensional ambient group; B₂ uniqueness is not B_r control for r>2.

The precise missing bridge is a new spread-out or recoded construction that preserves all required coverage, controls every untyped r-fold sum, and works for every r≥2. Neither the finite hitting-word theorem nor the inspected Hexagon results prove that bridge. Merely obtaining bounded fibers for the desired mixed channel leaves the pure B_p channel untouched.

### Gaps

No full 1192 construction or counterexample was obtained. This pass audited the relevant actual Hexagon statements/proof segment, rather than treating titles as frameworks. It did not recheck the computer-assisted analytic certificates of00395, rerun the accepted Lean proof, repeat the exhausted torus/moment-curve menus, or assume a binary-XOR-to-cyclic transfer. The finite-to-integer reduction is not the remaining problem: all-order finite coverage with controlled untyped energy is. No computation remains pending.

# Distinct cycle spectra through a marked-permanent measure

15 November 2026. **Terminal outcome: no complete proof or counterexample to Erdős 65(ii).** The support-conversion lemma below is proved, but the required uniform expectation bound is not. Three exact diagnostic graphs test the actual finite-activity construction; they do not establish a graph theorem. No novelty or priority claim is made for the probability identities.

## 1. What full target and published groundwork were checked?

### Takeaway

The target compares graphs with exactly the same order and edge count. Its cycle-length sum counts each distinct simple-cycle length once. The current large-parameter result leaves every unhandled small smaller-part size with unbounded graph order.

### Cited Findings

- The [live pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii), checked during this turn, quantifies over finite simple G and complete bipartite graphs of the same positive order and positive edge count. Its sums are over the sets of cycle lengths. The card reports no complete attempts. Write a for the smaller positive bipartition size; the exact natural target is n≥2a, e(G)=a(n−a), and s(G)≥S_a=Σ_(j=2)^a 1/(2j). The a=1 benchmark is zero. The ≥ edge formulation follows by deleting surplus edges in the all-graphs formulation.
- [Milojević, Montgomery, Pokrovskiy and Sudakov, Theorem 1.2](https://arxiv.org/html/2609.26401v1), assumes that the smaller part a is sufficiently large and proves the stronger edge-threshold conclusion for e(G)>(a−1)(n−a+1). It does not replace that parameter assumption by large n for each fixed a.
- [Hexagon 2611.00028v1](https://hexagonmath.org/2611.00028v1) provides cycle-theoretic groundwork, but its own cycle multiplicity and short-cycle results require dense/Hamiltonian hypotheses. Those hypotheses have not been transferred to the linear-density sparse class.
- [Hexagon 2610.00729v1, Lemma 2.1 and Proposition 2.2](https://hexagonmath.org/pdf/2610.00729v1), gives a precise square-free polarization dictionary between trace expressions and cycle-weighted permutation sums. Keeping each vertex label once is what enforces disjoint cycles on distinct vertices. Its unpolarized determinant product also permits repeated indices; it is not a simple-cycle generating polynomial by itself.
- [Hexagon 2610.00731v1](https://hexagonmath.org/2610.00731v1) proves a sharp permanent upper bound for a specified entrywise transform of a nonnegative row-stochastic matrix. Its stated entropy/permanent bound does not state a lower bound for the marked simple-cycle marginals used below.

### Inferences

The previous round's smallest-counterexample reduction may be used as a restriction: a least-order fixed-a counterexample has n≥2a+1, minimum degree at least a+1, and is 3-connected. That reduction does not bound n. The probability model below is defined for every finite simple graph and makes no assumption that a shortening or completion operation decreases harmonic mass.

### Gaps

Neither a full sparse small-a theorem nor an order bound is available from these inputs. The permanent papers were used for their explicit algebraic/entropy interfaces, not treated as an automatic proof of the new expectation bound. Their full proof developments were not independently replayed in Lean.

## 2. Can multiplicity be converted into distinct-length mass exactly?

### Takeaway

Yes, provided a random packing satisfies a quantitative marginal cap. A marked permanent supplies an explicit distribution on genuine simple-cycle packings, and thinning enforces that cap. What remains is a lower bound on how much expected cycle mass survives thinning.

### Cited Findings

- The distinction between trace walks and square-free permutation cycles is explicit in [Hexagon 2610.00729v1, Section 2.2](https://hexagonmath.org/pdf/2610.00729v1). The identities below are proved directly, so no unproved trace-to-support conversion is imported.

### Inferences: the exact support-conversion lemma

Let P be any random collection of pairwise vertex-disjoint simple cycles of G. Let C_l(P) be the number of its components of length l, for l≥3. If

    E[C_l(P)] ≤ 2/l for every l,

then

    E[|P|] = Σ_(l in cycleLengths(G)) E[C_l(P)] ≤ 2s(G).

Thus E[|P|]≥H_a−1, where H_a=Σ_(j=1)^a 1/j, would prove s(G)≥(H_a−1)/2=S_a. This uses only supported lengths on the right; multiple cycles of the same length are paid for by their single marginal cap. The inequality is proved, but existence of a distribution with the required expectation is not assumed.

### Inferences: a fully specified marked-permanent distribution

Let A be the ordinary zero-diagonal adjacency matrix of G. For t≥0 set

    B(t)=I+tA,
    Z_G(t)=per(B(t)).

For t>0, choose a permutation pi with probability proportional to the product of B(t)_(v,pi(v)). Equivalently, admissible permutations have pi(v)=v or v adjacent to pi(v), and their weight is t raised to the number of moved vertices. Z_G(t)>0 because the identity contributes one.

A permutation component of length l≥3 visits distinct vertices and uses graph edges consecutively, so it gives a genuine simple cycle. Distinct permutation components are vertex-disjoint. Fixed points and transpositions are discarded. In particular a transposition is NOT a simple graph cycle and contributes no C_2 to the claimed packing.

For l≥3 let M_l(t) be the total permutation weight multiplied by the number of length-l components, and put mu_l(t)=M_l(t)/Z_G(t). Write U_l(G) for undirected simple cycles of length l, counted once up to cyclic order and reversal. Then

    M_l(t)=2t^l Σ_(C in U_l(G)) Z_(G−V(C))(t).

Proof: mark one component of a permutation. Each undirected l-cycle has exactly two orientations when l≥3. After choosing one orientation, the remaining admissible permutation is an arbitrary one on the complementary vertices, contributing the complementary permanent. Conversely these choices produce a unique marked permutation. A permutation with several length-l components appears once for every choice of the marked component, precisely as required. The factor two is not used for transpositions.

Equivalently introduce independent formal marks w_l on the permutation components of length l≥3. Differentiating the marked partition polynomial in w_l at all w=1 gives M_l. This is a cycle-weighted permutation polynomial with each vertex used once; the formalism matches the square-free interface of the cited Hexagon paper.

### Inferences: cap by thinning, then identify the full missing estimate

Given a sampled permutation, keep each of its actual l-cycles independently with probability

    q_l(t)=min(1,(2/l)/mu_l(t)),

with q_l=1 if mu_l=0. Keeping a subcollection preserves vertex-disjointness. The resulting expected length-l count is exactly min(mu_l(t),2/l). Therefore define

    F_G(t)=Σ_(l=3)^n min(mu_l(t),2/l).

The thinned packing has expected total F_G(t), and the proved support-conversion lemma yields

    s(G) ≥ F_G(t)/2.

The concrete sufficient estimate attacked in this round was

    For every a≥2, n≥2a and e(G)≥a(n−a),
    sup_(t>0) F_G(t) ≥ H_a−1.                         (*)

This is an explicit marked-permanent inequality, not a theorem established here. Proving (*) would complete the full target. It is stronger than merely writing the original cycle-length sum in different notation: it specifies one global one-parameter probability measure, its exact marginals, and an actual packing with the marginal cap. However, no proof that the density condition forces (*) was obtained. A failure of (*) on a graph with adequate s(G) would refute this sufficient mechanism only.

### Inferences: the endpoint t=infinity must be retained

All partition functions are finite polynomials with nonnegative coefficients. Each marked polynomial has degree at most the degree D of Z_G. Thus mu_l has a well-defined limit at infinity, equal to the ratio of their degree-D coefficients, with zero numerator allowed. The limiting permutation law is uniform over the admissible permutations with the maximum possible number of moved vertices. The thinned packing and F_G also have limits. At t=0 the packing is empty.

After compactifying t by t/(1+t), F_G is continuous on the closed interval including both endpoints. Hence its supremum over finite positive t equals a maximum after allowing t=0 and t=infinity. If the required value is attained only at infinity, the limiting finite-graph probability distribution is valid; it must not be claimed to be attained at a finite activity.

### Inferences: exact sharpness on complete bipartite graphs

For G=K_(a,b), a≤b, an admissible permutation moves r vertices on each side. Consequently

    Z_G(t)=Σ_(r=0)^a (a)_r (b)_r t^(2r),

where (a)_r is the falling factorial. At t=infinity it moves all a vertices on the smaller side and a selected a-set on the larger side. Conditional on the chosen vertex sets, the two bipartite bijections are independent uniform matchings. Their relative permutation on a elements is uniform. Its r-cycles have expected count 1/r. For r≥2 these correspond to graph cycles of length 2r; relative fixed points correspond only to discarded transpositions.

Thus mu_(2r)(infinity)=1/r=2/(2r) for 2≤r≤a, all relevant caps are saturated, and F_G(infinity)=H_a−1. The proposed sufficient bound has precisely the required sharp value on every complete bipartite extremizer.

For finite t, the number R of moved vertices on one side is random and mu_(2r)(t)=P(R≥r)/r. For a≥2 the identity always has positive probability, so F_G(t)<H_a−1. This explains why a finite-attainment claim would already fail on the intended extremizers.

### Gaps

A trace exponential before square-free extraction counts repeated-index walks, and cannot replace M_l. The positivity results in the cycle-weighted permanent paper concern specified semidefinite inputs/parameter regions; I+tA need not be positive semidefinite at the large activities needed by the sharp family. Its entrywise nonnegativity is enough to define our measure, but does not supply (*). A scalar permanent upper bound likewise does not bound all marked-to-unmarked ratios in the required direction without additional proved information.

## 3. What exact tests and completion attempt survived?

### Takeaway

The actual finite-activity model passes the three chosen diagnostics. The maximum-movement shortcut fails on a graph at the exact a=2 density. No uniform proof of (*) emerged, so the full objective remains unachieved.

### Inferences: the maximum-movement shortcut is false at the target density

Take a bipartite graph with left vertices L_0,...,L_5 and right vertices R_0,...,R_5. Join L_i to R_j exactly when j≤i, except omit L_5R_0. It has 12 vertices and 20 edges, exactly 2n−4. Its bipartite adjacency matrix is lower triangular with ones on the diagonal, so its only perfect matching is the diagonal: L_0 forces R_0, after which L_1 forces R_1, and so on. The omitted off-diagonal edge does not change this reasoning.

A fully moved admissible permutation consists of two perfect matchings, one in each direction, hence is unique and contains only six transpositions. Therefore F_G(infinity)=0. This falsifies the shortcut that the maximum-movement measure alone always supplies the expectation required by the density condition. The graph has cycles, including a K_(3,3) on L_3,L_4,L_5 and R_1,R_2,R_3, and is not a counterexample to 65(ii). Its minimum degree is one, so this example does not refute an infinity-only statement restricted to the previously reduced minimum-counterexample class. No such restricted statement is proved here.

Finite activity repairs this specific diagnostic: exact enumeration at t=1 gives F_G(1)=52/69>1/2. This is a check of one graph, not a general repair theorem.

### Exact completed artifacts

`permanent_cycle_check.py` enumerates only admissible permutations and extracts their actual component cycles, using fresh elementary code and exact integer/rational arithmetic. `permanent_cycle_check.json` records the terminal PASS output. There is no graph-family search, parameter grid, or background process. The three deliberately selected inputs are:

| Graph | n,m | Z_G(t) | F_G(1) | F_G(infinity) |
|---|---:|---|---:|---:|
| Cube | 8,12 | 1+12t²+54t⁴+124t⁶+81t⁸ | 11/17 | 17/18 |
| K_(2,6) | 8,12 | 1+12t²+60t⁴ | 30/73 | 1/2 |
| Triangular six-by-six graph minus L_5R_0 | 12,20 | 1+20t²+180t⁴+803t⁶+1396t⁸+428t¹⁰+t¹² | 52/69 | 0 |

The cube and triangular graph pass the needed a=2 numerical expectation at t=1. The sharp K_(2,6) case requires the limiting activity; its marginal is 30t⁴/(1+12t²+60t⁴), strictly below 1/2 for every finite t and equal to 1/2 in the limit.

The checker verifies Z_G(0)=1 and the degree-two coefficient e(G), the exact density condition, the sharp-family limit, and the unique maximum-movement triangular permutation. An unrestricted brute-force permutation enumeration on K_(2,2) independently checks the admissible-permutation count nine and the orientation/limit normalization. It is not an independent implementation of every larger polynomial, nor a Lean verification or a global maximization of F_G(t).

### Final completion attempt and remaining gap

The full attempted route was: exact cycle-weighted permutation enumeration, square-free separation of genuine simple cycles, exact length marginals, proved thinning, then a proposed global lower bound on the surviving expectation. The first four steps are complete. The last step (*) is not.

I tried to obtain that step from the cited permanent/entropy inequalities and the sparse density/minimum-counterexample restrictions. The available inputs did not yield a lower bound for Σ_l min(M_l(t)/Z_G(t),2/l), uniformly over the remaining unbounded graph class. In particular they do not control competition between permutations composed mainly of transpositions and those carrying genuinely different cycle lengths. The triangular exact-density diagnostic shows why maximizing moved support is inadequate; the complete bipartite computation shows why restricting the activity to a bounded range is inadequate.

No actual uniform proof is taking shape from the inspected inputs, and no deficient graph has been produced. This branch is terminal with (*) explicitly unproved. It is not claimed that (*) is equivalent to the target, nor that its three successful tests establish its truth. No old arithmetic target, further family menu, or additional restricted classification was pursued.

### Final focused round: analytic certificate boundary and independent review

The final round kept the same finite-activity measure. It did not replace the actual simple-cycle marginals by spectral closed-walk traces, presume perfect matchings from average degree, or add a graph menu.

One exact possible falsification certificate is now explicit. Put T_G(t)=Σ_(l≥3) M_l(t), so T_G(t)/Z_G(t) is the expected total number of genuine cycles BEFORE thinning. Because F_G(t)≤T_G(t)/Z_G(t), a valid graph and a rational b<H_a−1 with

    b Z_G(t)−T_G(t) ≥ 0 for all t≥0,

together with the same bound at infinity, would refute (*) on that graph. A coefficientwise nonnegative difference polynomial would be one sufficient certificate for the displayed all-activity inequality. Failure of that coefficient test is inconclusive; it is neither a proof of (*) nor a bridge counterexample. The independent spectrum review tried one fixed larger triangular graph and reported exactly that inconclusive outcome. I did not duplicate that calculation or infer its sign on an activity interval from mixed coefficients.

For a prospective uniform PROOF, controlling the unthinned expectation alone is insufficient. The cube already demonstrates the issue at the exact density: mu_4(infinity)=16/27>1/2, the unthinned total is 28/27, and the capped total is 17/18. The exact lost mass is 5/54. Thus a valid proof must control length-wise concentration, or prove that enough total expectation remains after these losses. The cited scalar permanent inequalities and the sparse degree restrictions have not supplied that control.

The construction-spectrum audit assigned in this final round is saved separately in `independent_construction_review.md`, with `independent_construction_check.py/.json`. It passes the exact C/P/R formula in both directions, all terminal-visit cases, density, sufficient connectivity, stabilization, Petersen rejection, and the harmonic necessary conditions. The independent exact checks are terminal and make no target-solution claim.

No uniform proof of (*) and no exact nondeficient graph falsifying (*) was obtained in this final round. The full Erdős 65(ii) inequality remains unachieved by this branch; all work here is terminal.

### Gaps

Skipped: a full marked-permanent lower bound, full cycle-gas optimization on arbitrary graphs, Lean replay, and novelty/priority validation. The material risk is promoting a correct probability construction or a successful finite diagnostic into an unsupported uniform theorem. The full goal remains unachieved.

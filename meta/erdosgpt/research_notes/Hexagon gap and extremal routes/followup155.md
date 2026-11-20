# One further optimality pass on Erdős155

15 November2026. **No full solution was found.** This pass uses the actual additive optimality slack, derives its exact collision-cover consequence, and records why neither a two-end independence argument nor first-order near-optimality supplies the missing compression. No new target or broad search was started; no process remains active.

## 1. What does bounded optimal record gap actually force?

### Takeaway

Near-optimality gives a compulsory collision for every cut shift that would beat the true optimum. Applying this to both endpoint deletions yields two collision covers. A proof must find a hole in at least one cover using their shared structure; uniqueness of differences alone does not do that.

### Cited Findings

- The exact target and notation are in [fresh_target.md](fresh_target.md) and the [upstream155 source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/155.lean). Write L_m for the minimum span of an m-mark Sidon ruler. The target is equivalent to `L_(m+1)−L_m→∞`.
- The actual Hexagon method is [2611.00395v1](https://hexagonmath.org/pdf/2611.00395v1), especially its39-bin positive-mass certificate. Its proved density consequence is for large ordered-representation parameter g, whereas ordinary Sidon is the fixed ordered case g=2. It states no bounded-slack stability or integer replacement theorem.

### Inferences

**Exact cut lemma.** Let B={b0<…<b_(m−1)} be Sidon with span L_m+δ. At a cut after b_j let P={b0,…,b_j}, Q={b_(j+1),…,b_(m−1)}, and define

`I=D(P)∪D(Q)`, `C=Q−P`, `g=b_(j+1)−b_j`.

For an integer0<s<g, shift Q left by s. All within-part differences remain unchanged. All cross differences remain distinct and positive, and become C−s. Therefore the shifted set is Sidon exactly when

`E_B(j,s):=|(C−s)∩I|=0`.

If s>δ, that would give span<L_m. Consequently actual near-optimality proves the fully quantified covering condition

`E_B(j,s)≥1 whenever δ<s<g`.

Now take an optimal(m+1)-mark ruler A={0=a0<a1<…<a_m=L_(m+1)} and assume `D_m=L_(m+1)−L_m≤D`. Put d=a1,e=a_m−a_(m−1). The two normalized endpoint deletions have exact slacks

`δ_left=D_m−d`, `δ_right=D_m−e`.

Both are nonnegative and at most D−1; d,e≤D and d≠e. Thus each deletion has the collision cover above for its own slack. This retains more information than a mere bounded endpoint pattern. The next step would have to contradict these simultaneous covers, rather than assume near-optimality itself makes a cut legal.

**Energy does not yet create a hole.** Write `ρ_B(t)=#{(a,b)∈B²:a−b=t}`. Sidon uniqueness gives ρ_B(0)=m and ρ_B(t)∈{0,1} for t≠0, hence

`sum_t ρ_B(t)²=2m²−m`.

The shifted energy `H_B(s)=sum_t ρ_B(t)ρ_B(t+s)` bounds E_B(j,s) from above and is at most2m²−m by Cauchy–Schwarz. For s that is a difference of B, it is already at least2m because of the terms t=0 and t=−s. These bounds neither force E_B(j,s)=0 nor contradict one collision per legal cut. In particular, the two covers are not probabilistically independent merely because opposite endpoints were deleted.

### Gaps

- A sufficient missing lemma for this cut method is: for each D, there exists M_D such that every optimal(m+1)-ruler with m≥M_D and D_m≤D has an endpoint deletion, a cut and an integer shift with `δ_endpoint<s≤D+1`, `s<g`, and E_B(j,s)=0. No such lemma was proved. The upper bound D+1 is a convenient bounded-shift version of the proposed method, not a known theorem.
- A more general deletion-and-refill method could succeed without this particular cut lemma. Neither method has been justified uniformly in m.

## 2. Can the two endpoint choices or a refill argument remove the collision?

### Takeaway

The same entirely interior witness can block both endpoint deletions, even when the candidate shift is large enough to beat the optimum for both. Refilling after deleting both endpoints requires avoiding a three-fold sumset and midpoint set, with no suitable uniform hole theorem available.

### Cited Findings

- The assertions here are elementary exact deductions from the Sidon definition, independently of the [Hexagon continuous relaxation](https://hexagonmath.org/pdf/2611.00395v1). They do not constitute an asymptotic counterexample to155.

### Inferences

**A counterexample to naive complementarity, with actual optima.** The ruler

`A={0,2,7,8,11}`

is optimal on five marks. Its ten positive differences are1,2,…,9,11. A five-mark ruler of span≤10 would have to use every difference1,…,10, whose sum is55. But for ordered five marks, the sum of all positive differences is an even integer: its coefficients on the marks are−4,−2,0,2,4. Hence L_5≥11, and A proves equality. Similarly `{0,1,4,6}` proves L_4=6, with the opposite inequality supplied by its six distinct positive differences. Thus D_4=5.

Deleting11 gives B_right={0,2,7,8}, slackδ_right=2. Deleting0 gives B_left={2,7,8,11}, span9 and slackδ_left=3. The cut2|7 has gap5 in both. The shift s=4 is legal as an order-preserving move and exceeds both slacks, but both resulting sets fail Sidon. The same original interior triple2,7,8 causes the failure: the cross difference7−2=5 becomes1, colliding with the unchanged within-part difference8−7=1. Removing either original endpoint leaves this witness intact.

This disproves the claim that the two endpoint deletions must have separate blocking witnesses, including for a shift that would suffice for both. It does not disprove an eventual compression theorem with a size threshold depending on D, or155 itself.

**Two-end deletion and refill.** For a Sidon core C, adding an integer x preserves Sidon exactly when

`x∉C+C−C` and `2x∉C+C`.

The first condition excludes a new mixed sum x+c equalling an old sum a+b, and also excludes x∈C. The second excludes a new diagonal sum2x equalling an old sum. These are exact conditions; no independence is asserted. Their naive forbidden-set bound is O(|C|³), larger than the O(m²) interval available at the optimal scale. The spatial-bin certificate supplies no pointwise vacancy in these sets. Sliding the core also has to preserve its own differences before this refill test is applied.

### Gaps

- The small optimal example is used only to invalidate a specific independence inference. It is not presented as evidence against an asymptotic statement.
- A successful refill lemma must exploit special structure of the two near-optimal truncations; counting possible forbidden triples alone is insufficient.

## 3. Why can first-order near-optimality not replace additive O(1) slack?

### Takeaway

There is an actual infinite family of asymptotically optimal integer Sidon rulers omitting the fixed difference2. Thus a proof cannot replace span≤L_m+O(1) by the much weaker ratio span/L_m→1, nor assume small differences are eventually present merely from asymptotic density.

### Cited Findings

- [Nathanson's primary account of Bose–Chowla, Theorem1](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2022-198.pdf), constructs a cyclic Sidon set of size q in Z/(q²−1) for every prime power q. The missing-difference description and cut below follow directly from that construction; no prime-distribution assumption is involved.

### Inferences

Let g generate F_(q²)* and θ have degree two over Fq. The cyclic Bose–Chowla set consists of logs of θ+t, t∈Fq. Its q(q−1) ordered nonzero differences are distinct. No quotient `(θ+x)/(θ+y)` with x≠y lies in Fq*: comparing θ coefficients would force the scalar to be1 and then x=y. There are exactly q²−q residues outside the scalar subgroup, so these differences are **all nonzero** residues except the nonzero multiples of q+1.

In particular, residue2 occurs exactly once. Let its pair be b,b+2 cyclically. The intermediate point b+1 cannot belong to the set, because that would give two occurrences of difference1. Thus this is a cyclic gap of length2. Cut the circle inside that gap and translate the resulting integer representatives to start at0. The resulting q-mark ruler has span

`(q²−1)−2=q²−3`.

Its positive integer differences omit2: the unique cyclic difference2 is now represented by the negative difference−(q²−3), and a second occurrence is prohibited by cyclic Sidon uniqueness. This holds for every prime power q, hence for an infinite unbounded family.

These rulers are asymptotically optimal in ratio. For completeness, the standard elementary lower bound can be recovered as follows. For an m-mark ruler of span L, take all differences a_(i+r)−a_i with1≤r≤u. There are `M=um−u(u+1)/2` distinct positive integers, so their sum is at least M(M+1)/2. Each consecutive gap is counted at most u(u+1)/2 times, giving

`L≥M(M+1)/(u(u+1))`.

Taking u of order sqrt(m) yields L_m≥m²−O(m^(3/2)). With the constructed q-mark span q²−3, this proves `(q²−3)/L_q→1`.

However, the available bound on the **additive** excess is only O(q^(3/2)); it does not place these rulers within a fixed additive constant of L_q. The construction therefore obstructs replacing the actual optimality information by asymptotic density, and proves nothing against155's record-gap limit.

The Hexagon39-bin method controls normalized macroscopic masses. Moving finitely many marks changes those masses by O(1/m), and its quadratic window values by O(1/m) at fixed bin count. This pass found no uniform way to recover the integer collision-cover information from that continuous certificate.

### Gaps

- Additive O(1) optimality is the unresolved resource, not first-order density. Neither the infinite Bose–Chowla omission construction nor the exact small optimal example supplies an infinite bounded sequence of true record gaps.
- No replacement lemma was proved, no complete155 solution is claimed, and the full user goal remains unresolved. This concludes the additional focused pass.

# Density increment, exact merging, and the cooling-code audit

## What would the proposed density increment actually prove?

### Takeaway

The proposed asymptotic increment would prove the full624 target, but no such increment was proved. Its all-h version is false, and a literal restriction followed by fixed colour-merging necessarily requires a new simultaneous good-section theorem.

### Cited Findings

The exact packing target is `p(h)=o(2^h)`, as proved from [624's primary statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) in [covering.md](../Hexagon%20series%20and%20covering%20transfers/covering.md). The completed integral estimate `p(h)≤(2/3+o(1))2^h` is proved in [integrality.md](integrality.md); the parent independently read its argument as valid. No literature novelty is claimed.

The finite certificate `P(6,3)` was checked independently here from the22 proper-subset colours printed in the [author's working report](https://www.erdosproblemaday.com/report/624); all20 triple cubes see all6 colours. The bound p(2)=3 has the elementary four-singleton proof recorded in [amplification.md](amplification.md). These finite checks are not used as an asymptotic theorem.

### Inferences

For every c>0, formulate the desired statement with explicit quantifiers: there exist δ(c)>0 and h0(c) such that, whenever h≥h0(c) and P(n,h) holds with n≥c2^h, one can construct P(n',h−1) with `n'≥(1/2+δ(c))n`.

This would close624. Keep the same c in successive applications; every subsequent density remains at least c, and increases by the fixed factor `1+2δ(c)`. After a fixed number T of steps it exceeds2/3 by a fixed margin, contradicting the proved asymptotic bound. Taking initial h sufficiently large keeps all T steps above h0(c). Even the trivial upper bound1 would suffice with a few more steps. Conversely, if624 is true, each such increment assertion is eventually vacuous. Thus the asymptotic increment is not a weaker established principle; in this formulation it is equivalent to the unresolved asymptotic conclusion.

The h0 qualification cannot be dropped. For any c≤3/4, P(6,3) satisfies n≥c2^h. Any positive increment would demand integer n'>3 at threshold2, contradicting p(2)=3. This does not refute an eventual increment.

**Exact fixed-merge interface.** Let f witness P(n,h), choose a ground restriction S, and write

`B_c(S)={Y⊂S:|Y|=h−1 and c is absent from f(2^Y)}`.

A fixed partition of the original colours into groups G1,...,Gm gives an m-colour (h−1)-cover on S if and only if

`intersection_(c in Gj) B_c(S)=empty` for every j.

Indeed, a new colour j is missing on Y exactly when all its old constituent colours are missing. This condition retains the full missing-pattern hypergraph; knowing only individual section sizes loses the necessary compatibility.

If m>n/2, let s be the number of singleton groups. Counting old colours gives `n≥s+2(m−s)`, hence

`s≥2m−n`.

Consequently a merge to m≥(1/2+δ)n requires at least2δn original colours that individually hit **every** (h−1)-set of S. A sufficient concrete bridge would find those many good singleton colours and a matching on the remaining colours, where an edge cd means `B_c(S) intersect B_d(S)=empty`. No theorem finding that good section and matching was established. A construction allowed to recolour arbitrarily is broader than this literal merge interface and needs its own proof.

This explains why the Hexagon outside-pencil method does not automatically give the increment. Its full-link classification belongs to one fixed covering family; the required missing-pattern constraints couple many different colour families on a common large restriction. The [uniform link/deletion identity](live_delta.md) contains no positive loss, and the binary-kernel example has bounded-mass, light one-colour covers whose bad sections cannot simply be assumed absent. List-valued restrictions also cannot be rounded by an unproved product rule; the corrected counterexamples are in [amplification.md](amplification.md).

### Gaps

The missing mathematical bridge is a simultaneous good-section/merge theorem, or a different construction of P(n',h−1), uniformly at every fixed positive density. Neither the valid2/3 estimate nor one-colour link compatibility supplies it.

## Is the constant bound already in the primary literature?

### Takeaway

The bounded audit found no primary source stating this exact2/3 asymptotic estimate, but this does not establish novelty. Existing published and page-reported constant-loss results require careful parameter distinctions.

### Cited Findings

The live [Erdős624 page](https://www.erdosproblems.com/624) was read and preserved as [erdos624-literature.html](erdos624-literature.html). It gives the historical logarithmic bounds and reports Alon's personal-communication constant image loss for maps on a ground set of size exactly2^h. It does not print a numerical2/3 bound. The original [1968 paper](https://www.renyi.hu/~p_erdos/1968-01.pdf) and the [cooling-code paper](https://ymchee66.github.io/home/PDF/coolingjournal.pdf) were also read by the CO agent; neither supplied that exact asymptotic constant. The1968 paper's set mapping has an additional exclusion condition; it cannot be silently identified with every unrestricted current colouring.

The [1999 publisher record](https://doi.org/10.1017/S0963548398003496) confirms Erdős's problem paper, but its full text was not obtained here. Exact searches for624/2/3 and cooling-codes/2/3 returned no matching primary theorem. Those search misses and inaccessible text are explicit limits of this novelty check.

### Inferences

A constant-loss theorem about the number of images on h-subsets of a2^h-element ground set is related but is not automatically the same as a bound on diagonal p(h) when its ground size is a smaller fixed fraction of2^h. Domain monotonicity of the general capacity goes in the wrong direction for that substitution. No new-result claim should rely on this literature audit alone.

### Gaps

No full survey of unpublished personal communications or inaccessible historical text is possible from these sources. The2/3 argument remains a rigorously derived intermediate bound with unestablished literature novelty, not a solution of624.

## Do general cooling-code bounds already settle the full limit?

### Takeaway

No quantifier-compatible full result was found. The unrestricted cooling-code upper bound, fixed-rate asymptotics, uniform-weight bounds and recent error-correcting bounds each leave a specific hypothesis gap.

### Cited Findings

[Chee–Etzion–Kiah–Vardy,2018](https://ymchee66.github.io/home/PDF/coolingjournal.pdf), SectionIV-C, bounds arbitrary-message codes by `C(N,t)≤2^(N−t)−1` in the nontrivial range. SectionVII studies a fixed relative t/N and supplies no uniform near-endpoint multiplicative loss. Its claim that h−1 information bits are optimal is an integer-bit consequence of strict inequality below2^h, not a theorem that every arbitrary-message code has at most2^(h−1) codesets.

The [primary low-power paper](https://personal.ntu.edu.sg/hmkiah/docs/papers/efficientLPCC.pdf), Theorem5, bounds a constant-weight-w code by

`M≤(N−w+1)/(t+1) * C(N−t−1,w−1)`.

It assumes every codeset consists of rank-w words. Its mixed-weight bound includes the large low-rank budget `sum_(i<w) C(N,i)` and does not provide the needed near-logarithmic unrestricted converse.

The recent primary papers [2608.08742](https://arxiv.org/abs/2608.08742), [2609.35061](https://arxiv.org/abs/2609.35061), and [2412.06223](https://arxiv.org/abs/2412.06223) establish bounds for constant/low-power **error-correcting** codes with specified relations such as e=w−2 or e=w−3. Those error-distance and rank restrictions are not supplied by624's disjoint mixed-rank antichain covers.

### Inferences

The exact translation is `t=N−h`; the target regime has h≈log2N and t/N→1. A theorem proved for fixed0<τ=t/N<1 cannot be evaluated at this moving endpoint without uniform estimates. Similarly, splitting a mixed-rank colour family into its uniform layers usually destroys coverage; the constant-weight theorem cannot be summed as if every layer covered all h-sets. No such transfer was made.

All work here is a bounded theory/literature audit. No density increment, general cooling converse, or full624 resolution was proved. No process remains running in this subtask.

### Gaps

The full target still requires a genuine cross-colour theorem. The next separate bounded task is a globally deformable47-term matrix-multiplication construction; it must not be confused with progress on the missing624 density increment.

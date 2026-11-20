# Gap constraints leave full targets unresolved

**No new complete solution of a still-open Conjectures.io problem was obtained.** This round compared Hexagon frameworks with Erdős 85, 153 and 155, then completed focused mathematical followups and independent reviews. The checked results sharpen necessary graph constraints, validate a continuous Sidon-gap model, and identify the exact optimality information missing from a ruler-compression argument. These are restricted deductions and barriers, not fulfillment of the user's complete-solution requirement. No candidate proof, computation or review remains pending.

## Graph monotonicity needs infinitely many matched drops

Erdős 85 asks whether the minimum-degree threshold forcing a four-cycle is eventually nondecreasing. Writing \(g(n)\) for the largest minimum degree of an \(n\)-vertex \(C_4\)-free graph, a negative solution needs arbitrarily large orders with \(g(n+1)<g(n)\). Hexagon establishes the drop at 48 and general odd-square structural lemmas, but its nonexistence proof at 49 additionally uses a finite SAT calculation. A single drop does not settle eventual monotonicity. ([Target](https://conjectures.io/problems/erdos85-erdos-85); [Hexagon source](https://hexagonmath.org/pdf/2611.00091v1))

The polarity construction gives \(g(q^2-1)=q\) for every power of two \(q\), while \(g(q^2)\in\{q-1,q\}\). A drop therefore needs nonexistence of a \(q\)-regular square-order graph. **Such a graph exists at \(q=4\); the cited compressed Ramsey table leaves \(q=8\) undecided.** The initial stronger reading was corrected. Hexagon's even-order stability theorem does not fill the gap: it requires \(q\ge10^{18}(b+1)^{16}\), while the proposed padding leaves a deficit of order \(q^2\). Its completion hypotheses also fail at the proposed omission scale. ([Ramsey source](https://arxiv.org/html/2409.12770v2); [stability theorem](https://hexagonmath.org/pdf/2611.00176v1); [exact reduction](../research_notes/Hexagon%20gap%20and%20extremal%20routes/graph_monotonicity.md))

For odd \(k\ge3\), suppose a \(C_4\)-free graph has \(k^2\) vertices and minimum degree at least \(k\). Let \(h\) count its degree-\(k+1\) vertices and let \(C\) be the adjacency matrix on its degree-\(k\) vertices. The independently reviewed block identities and strict Cauchy–Schwarz yield
\[
h^2+(3k+1)h<k^3.
\]
Put \(\lambda_\pm=(k\pm\sqrt{k^2-4h})/2\). Using the actual nonnegative unused-common-neighbour graph, a positive-vector Perron argument gives the residual eigenvalue restriction
\[
\lambda_-\le\theta^2\le k+\lambda_+-2,
\qquad \operatorname{nullity}(C)=h-1.
\]
The nonconstant low-degree profile and its irrational quadratic spectral factor are valid, but leave a substantial residual polynomial and do not force a contradiction. Moreover, the automatic polarity witnesses have even degree; an odd-degree obstruction would still need infinitely many matching preceding witnesses. ([Reviewed block and spectral proofs](../research_notes/Hexagon%20gap%20and%20extremal%20routes/review_graph_constraints.md))

## Continuous gap models do not supply Sidon sets

For a strong Sidon set \(A\), Erdős 153 asks whether the average squared consecutive gaps in the distinct sumset \(A+A\) must diverge with \(|A|\). The regime \(\operatorname{diam}(A)/|A|^2\to\infty\) follows from Cauchy–Schwarz; Liu's corrected theorem covers ratio tending to one. The unclosed regime is a fixed intermediate ratio \(\kappa>1\). A largest-gap bound, or a good central subinterval, does not control this full-range average. ([Target](https://conjectures.io/problems/erdos153-erdos-153); [Liu's corrected theorem and explicit remaining case](https://leon2k2k2k.github.io/assets/pdf/erdos/erdos153.pdf))

Hexagon's autoconvolution theorem bounds a peak and derives a large-generalized-multiplicity Sidon estimate. The gap localization instead produces a reciprocal-density expression,
\[
\liminf Q(A_n)\ge4\kappa^2\int_0^2\frac{ds}{(f*f)(s)}.
\]
Every Sidon weak limit obeys the necessary bound \(\|f\|_2^2\le\kappa\). For **every \(\kappa>1\)**, a suitably small positive \(\alpha<1/2\) makes the probability density \(f_\alpha(x)\propto[x(1-x)]^{-\alpha}\) satisfy that bound while its reciprocal-convolution integral remains finite. Its correlation and Fourier-positivity constraints also hold. The peak theorem therefore does not contradict this model. ([Hexagon theorem](https://hexagonmath.org/pdf/2611.00395v1); [scaling and cusp review](../research_notes/Hexagon%20gap%20and%20extremal%20routes/review_sidon_models.md))

The quantile construction makes actual integer point sets with the corresponding limiting density and uniformly bounded squared-gap average. The review checks endpoints, absolute continuity, rounding, distinctness and even-span adjustments. **These point sets are not proved to be Sidon sumsets.** Neither weak realizability nor fine-scale Sidon gap control follows. The result rules out using only the displayed continuous relaxations to force divergence; it does not rule out every continuous method or refute 153. ([Model and construction limitations](../research_notes/Hexagon%20gap%20and%20extremal%20routes/sidon_gaps.md))

## Optimal ruler gaps retain an additive-scale obstacle

Erdős 155 asks whether every fixed-length interval eventually contains at most one increase in the maximum Sidon cardinality. Equivalently, if \(L_m\) is the minimum span of an \(m\)-mark Sidon ruler, then \(L_{m+1}-L_m\to\infty\). This record-gap equivalence is already recorded in the catalogue; no novelty is claimed for it. ([Target and primary definition](https://conjectures.io/problems/erdos155-erdos-155); [exact reformulation](../research_notes/Hexagon%20gap%20and%20extremal%20routes/fresh_target.md))

The followup retains true additive optimality. For a ruler of span \(L_m+\delta\), cut it into consecutive parts \(P,Q\). A left shift \(s\) of \(Q\), smaller than the cut gap, preserves Sidonness exactly when
\[
((Q-P)-s)\cap(D(P)\cup D(Q))=\varnothing.
\]
Optimality forces a collision for every such \(s>\delta\). A bounded optimal record gap yields two endpoint deletions with bounded slacks and hence two compulsory collision covers. But the same interior witness can block both: the optimal ruler \(\{0,2,7,8,11\}\) gives an exact counterexample to naive independence of the two choices. No uniform collision-free compression or refill theorem was established. ([Complete cut and optimality argument](../research_notes/Hexagon%20gap%20and%20extremal%20routes/followup155.md))

Bose–Chowla also supplies an infinite family of \(q\)-mark integer rulers of span \(q^2-3\) omitting the fixed positive difference two. Their spans are asymptotically optimal in ratio, but not proved within \(O(1)\) of \(L_q\). Thus first-order density cannot replace the required additive slack. Hexagon's fixed-bin convolution certificate sees bounded mark changes only at vanishing normalized scale and supplies no exact unit-scale vacancy. ([Bose–Chowla primary account](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2022-198.pdf); [omission construction and scope](../research_notes/Hexagon%20gap%20and%20extremal%20routes/followup155.md))

## All checks ended without a full candidate

The coordinator reran both checkers successfully. The graph check verifies four known polarity deletions at \(q=2,4,8,16\), not square-order nonexistence. The Sidon check verifies ten endpoint-pattern examples and one hundred abstract record-gap examples, not optimal rulers or asymptotic counterexamples. The new block, cusp and optimality arguments received mathematical review; no external formal certificate was rebuilt. ([Graph record](../research_notes/Hexagon%20gap%20and%20extremal%20routes/check_graph_monotonicity.json); [Sidon record](../research_notes/Hexagon%20gap%20and%20extremal%20routes/check_sidon_gap_reductions.json))

Further work needs a genuinely different construction or a theorem closing an unrestricted quantifier. Repeating these finite examples, reviews or analytic relaxations would not supply the requested breakthrough. All three full targets remain unresolved by this investigation.

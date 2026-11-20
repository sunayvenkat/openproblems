# Review of circle curvature and the zero-block counterexample criteria

15 November 2026. **No blocking algebraic error or exact counterexample was found.** Both curvature-to-counterexample implications are valid under their exact exposure and normality hypotheses. The executed continuations provide no positive certificate. This review added symbolic and rational certificate checks, not another optimizer menu or source search.

## Are the circle coefficients and full exposed-face conditions valid for complex couplings?

### Takeaway

Yes. The two-block adjugate formula is polynomial and covers every complex cross direction, including singular block sums. The crossing simplification retains its stated unit-modulus hypothesis and support orientation. All three recorded exact examples pass the complete 24-product test.

### Cited Findings

The inspected records are [circle_faces.md](circle_faces.md), [crossing_circle_curvature.py](crossing_circle_curvature.py), [concentric_circle_curvature.py](concentric_circle_curvature.py) and their three accepted exact JSON outputs. The independent review implementation is [review_circle_zero_block.py](review_circle_zero_block.py), with [its PASS output](review_circle_zero_block_checks.json).

### Inferences

Let H_j=A_j+B_j, d_j=det H_j and C_j=adj H_j. The Taylor expansion along the halved Cayley path gives off-diagonal first terms E=XB₂−B₁X and F=B₂X*−X*B₁, and diagonal second terms

\[
N_1=XB_2X^*-\tfrac12\{XX^*,B_1\},\quad
N_2=X^*B_1X-\tfrac12\{X^*X,B_2\}.
\]

The second determinant coefficient is exactly

\[
q(X)=d_2\operatorname{tr}(C_1N_1)+d_1\operatorname{tr}(C_2N_2)
-\operatorname{tr}(C_1EC_2F).
\]

The review checker verifies this as a universal polynomial identity: the entries of H₁,H₂,B₁,B₂,X and a formally independent replacement for X* are symbolic, and the coefficient is recovered directly from all 24 determinant terms. No inverse or nonzero block determinant is assumed. Substituting the actual conjugate transpose therefore covers arbitrary complex X.

Each term has one X and one X*, so the supported scalar Im(ζq(X)) is the Hermitian quadratic form on all four complex column-major entries of X. The inspected Kronecker formula has the correct transpose ordering. Its Hermitian matrix is (ζM−(ζM)*)/(2i), not entrywise imaginary part. Thus its largest eigenvalue tests every complex coupling direction.

For the crossing specialization, |z|=1 is used when replacing Im(1/z) by −Im z. The factor Im z must remain in the formula; the explicit example uses z=i, so it equals one. The one-cross support formula has the stated sign (p_i r_k−q_j s_l) multiplied by the complementary two factors. Those factors need not be positive in a nested block; the exact vertex test correctly retains their signs.

Support orientation is also correct. In the crossing example φ(w)=−Im w, while the other 20 products have positive imaginary parts. In each concentric example the sign of ζ is fixed by all 20 nonpreserving products. A circle parameterization gives collinearity of the four preserving products, not automatic support of the full hull. The smaller-radius rejected attempt must remain rejected.

The review independently recomputes all 72 accepted example products and their support values using Gaussian rational arithmetic. Each has four zero and 20 strictly negative values. It also reconstructs the base determinant and its relative-interior position on the face. All twelve leading principal minors of the negative Hermitian curvature matrices are independently positive. These are checks of the three exact examples, not a universal circle-family theorem.

### Gaps

Negative curvature at these points excludes their fixed-spectrum local cross paths only. It does not control every pair of circles, distant unitaries or joint spectral deformations. The Hermitian-only scope of Hexagon2611.00117 remains unchanged; it is not an additional complex support theorem.

## Is the 3+1 formula polynomial, and when does its zero-block simplification apply?

### Takeaway

The formula holds without invertibility of M or s. The simplification Q=B₃ adj(M)A₃ requires both isolated eigenvalues to be zero, or an explicit opposite-translation gauge putting them there. The actual zero-block model imposes that condition.

### Cited Findings

The inspected derivation and program are [higher_order.md](higher_order.md) and [higher_order.py](higher_order.py). The review checker additionally verifies the generic identity and the fixed-unitary coefficient model used in [zero_block_search.py](zero_block_search.py).

### Inferences

Write A₀=diag(A₃,α), B₀=diag(B₃,β), M=A₃+B₃, s=α+β and T=βI−B₃. For K=[[0,v],[−v*,0]], the halved Cayley path has first off-block terms Tv and v*T. Its diagonal second terms are (vv*T+Tvv*)/2 and −v*Tv. The polynomial bordered identity

\[
\det\begin{pmatrix}M&u\\w&s\end{pmatrix}
=s\det M-w\operatorname{adj}(M)u
\]

therefore gives d₂=v*Qv, where

\[
Q=\frac{s}{2}\{T\operatorname{adj}M+\operatorname{adj}M\,T\}
-\det M\,T-T\operatorname{adj}M\,T.
\]

This is a polynomial derivation, so singular M and s=0 cause no gap. The independent symbolic check uses generic three-by-three M,T, independent formal v,w and a symbolic s, and expands the 24 determinant terms directly.

If α=β=0, then T=−B₃, and

\[
Q=\det M\,B_3-B_3\operatorname{adj}M B_3
=B_3\operatorname{adj}M A_3.
\]

The last equality uses adj(M)M=det(M)I, also valid when M is singular. If only α+β=0 in unshifted coordinates, the corresponding expression is instead (B₃−βI)adj(M)(A₃+βI). Opposite translation makes α and β both zero while preserving every pair sum and the matrix sum. The actual proposed model directly fixes both to zero, so its displayed simplification is valid.

For the exact counterexample criterion, there are six preserving products equal to zero and eighteen remaining products. If every remaining product satisfies Re P_σ≥0 exactly, the entire hull lies in Re w≥0. If some nonzero complex v has

\[
v^*\operatorname{Herm}(Q)v<0,
\quad \operatorname{Herm}(Q)=(Q+Q^*)/2,
\]

then Re det(A₀+W_δB₀W_δ*) is strictly negative for sufficiently small nonzero real δ. The unhalved path W_δ=(I+δK)(I−δK)^−1, used by the search, has coefficient 4v*Qv; the factor four changes no sign. Normality is preserved by unitary conjugation. This is strict separation from all 24 actual products and would be a full MOC counterexample. A singular base is allowed, and no relative-interior argument is needed for this outward implication.

The same logic applies to circles: exact Im(ζP_σ)≤0 for all products, zero supported base value, and an exact positive supported coefficient imply a full counterexample at sufficiently small rational coupling. For rational circle parameters one can use the Gaussian-rational multiplier ±1/(PQ), avoiding the square root in the numerically unit-normalized support multiplier.

### Gaps

An eigenvalue or Rayleigh value computed in floating point is not an exact coefficient certificate. Exact reconstruction must preserve exposure, a strict outward direction and normality, then verify one concrete nonzero rational coupling against the complete product list. None of the current records reaches that stage.

## Do the actual parameterizations and terminal records justify any stronger conclusion?

### Takeaway

They are valid restricted searches, with explicitly approximate feasibility. They found no candidate. One circle continuation aborted at an inadmissible trial; a tiny negative zero-block value also violates exposure. Neither is a solution or a global bound.

### Cited Findings

The reviewed continuations are [search_circle_faces.py](search_circle_faces.py), [circle_search_results.json](circle_search_results.json), [zero_block_search.py](zero_block_search.py) and [zero_block_search.json](zero_block_search.json). The separately authorized single-seed recovery is [circle_search_ordered_recovery.json](circle_search_ordered_recovery.json), with [its checks](circle_search_ordered_recovery_checks.json). No optimizer was launched by this reviewer.

### Inferences

The circle parameterization preserves its geometry exactly: rational stereographic unit-circle coordinates and rational half-angle block rotations give exact Gaussian-rational spectra/unitaries after reconstruction. The 20 support constraints and twelve within-circle/line point-separation constraints are all included. Bounds keep the crossing phase in the positive-imaginary half-circle, radii above one and rotations genuinely mixing. These boxes and floors restrict the search; they are not necessary conditions for all counterexamples.

The evaluator uses the polynomial adjugate curvature, so it remains defined at singular H_j. Point separation does not imply nonsingular H_j; no such hidden inference was used. The support multiplier and RMS product normalization have the correct derivatives, and their positive scale does not change signs. The raw degree-four directional interpolation gives its first derivative algebraically. At a repeated top eigenvalue, the selected Rayleigh derivative is a subgradient; it is not a differentiability or global convergence certificate.

The three circle starts finished. Crossing and nested cases reported success, with largest supported eigenvalues approximately −1.996·10^−6 and −2.074·10^−6. The ordered case aborted when a rejected infeasible trial had zero support anchor; its best point within the declared tolerances had eigenvalue −6.162·10^−5 and is not a converged endpoint. All these values are negative.

**Narrow recovery of that abort.** The repaired evaluator floors the anchor magnitude and RMS denominators at 10^−12 only, using the correct piecewise derivatives. On an active floor branch the denominator derivative is zero; the numerator derivative remains. This changes no objective, matrix, constraint or derivative on the original feasible region, including its declared tolerances: within the original boxes, each matched pair distance is at least sqrt(.015²−10^−8), so

\[
|P_{\rm id}|\ge(.015^2-10^{-8})^2=5.06205001\cdot10^{-8},
\quad \mathrm{RMS}(P)\ge|P_{\rm id}|/\sqrt{24}>10^{-8}.
\]

Both lower bounds strictly exceed the new cutoff. The point-gap constraints also explain why the zero-anchor trial was already inadmissible. At the cutoff the extension is only piecewise differentiable, but that locus is outside the tolerated feasible region. The recovery checks confirm a finite zero-anchor evaluation, the active-floor derivatives and agreement of the original feasible derivatives; I inspected the branch formulas. This is a repair of evaluation on rejected trials, not a new normalization of valid mathematical inputs.

Only the original ordered seed was rerun. It returned status4, “Inequality constraints incompatible,” after 46 iterations. Its terminal point is collapsed and infeasible, with minimum residual −0.000225 and extended objective zero. Its best point within the declared tolerances remains the same negative −6.162016869·10^−5 value. This is a failed local continuation, not a proof that the constraints are mathematically incompatible. The original abort remains in [circle_search_results_initial.json](circle_search_results_initial.json), which was checked to be byte-identical to the original three-case record. There was no positive candidate or additional menu.

The zero-block model fixes a₄=b₄=0, varies six complex spectral entries and three complex coupling entries, and constrains total spectral squared norm to six and ||v||² to one. Positive rescaling makes these normalizations harmless for a sign search within this family. Its eighteen nonpreserving constraints are complete; the six omitted products vanish identically. The fixed rational real U₃ restricts the unitary family. In that family Q is complex symmetric, but the objective correctly uses its Hermitian part and permits every complex v.

The optimizer minimizes Re(v*Qv), since the stored objective is its negative and is negated again for minimization. The spectral and coupling gradient conventions are consistent. The review symbolically verifies the entire weighted-polynomial matrix identity used by this evaluator at its fixed U₃, for six independent complex spectral variables, rather than relying only on two numerical controls.

All four zero-block starts reported success. The two positive-exposure-floor cases returned positive Rayleigh values near 10^−4. The best floor-zero negative value was −4.02·10^−15, simultaneously with a nonpreserving real product of −5.46·10^−15. Thus it does not satisfy exact exposure; both figures are at numerical error scale. The other floor-zero value was positive. The stated numerical feasibility tolerances do not turn these into exact faces. No reconstruction trigger was reached.

The exact reconstruction branch, if triggered, computes all actual products and tests the finite determinant against their true maximum support score. It does not declare success from the Taylor coefficient alone. Its fixed forty dyadic couplings are a bounded diagnostic, not a universal lower bound on how small a future certified coupling might need to be.

### Gaps

There is no exact outward candidate to reconstruct. The accepted curvature criteria remain valid conditional bridges, while the observed outcomes are finite failed searches. No global positivity theorem, new spectral chamber, priority claim or complete listed solution follows. All review checks and all reported continuation jobs are terminal.

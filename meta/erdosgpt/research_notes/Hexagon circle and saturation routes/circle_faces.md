# Crossing-line and concentric-circle block faces in Marcus–de Oliveira

15 November 2026. **The full conjecture is unresolved.** Three exactly checked faces in genuinely new two-circle geometries have strictly inward cross curvature. The approved constrained continuation and its narrow ordered-start recovery are terminal: two negative local endpoints and one failed local continuation, with no outward candidate. The original abort is retained separately.

## 1. Do the new circle geometries give genuine exposed faces of all 24 products?

### Takeaway

Yes. There is one crossing-line face and two concentric-circle faces. In each, exactly the four block-preserving products lie on the support line and the other 20 products lie strictly on its inward side. One smaller-radius concentric attempt fails this necessary test and is rejected.

### Cited Findings

- The [catalogue target](https://conjectures.io/problems/fulloldproblemscatalog-marcusdeoliveira-conjecture) asks for the determinant of the sum of arbitrary complex normal matrices to lie in the real convex hull of all eigenvalue-pairing products. Its exact formal definition and scope were audited in [normal_theory.md](../Hexagon%20matrix%20counterexample%20routes/normal_theory.md).
- Global Möbius covariance, with common nonzero multiplier for both the determinant and every vertex, is proved in [normal_matrices.md](../Hexagon%20cyclic%20product%20covers/normal_matrices.md). The transformation is \(a_i'=f(a_i)\), \(b_j'=-f(-b_j)\); no pole may occur on the relevant eigenvalues. Functional calculus preserves normality.
- The new exact crossing computation is [crossing_circle_curvature.py](crossing_circle_curvature.py) and [its output](crossing_circle_curvature.json).
- The two concentric computations are [concentric_circle_curvature.py](concentric_circle_curvature.py), [the ordered output](concentric_circle_curvature.json), and [the nested output](concentric_circle_nested.json). The failed radius-two ordered attempt is preserved in [concentric_circle_radius2_rejected.json](concentric_circle_radius2_rejected.json).

### Inferences

Write \(c=-b\), and let \(U_0=U_1\oplus U_2\), with both \(2\times2\) block unitaries genuinely mixing. Four block-preserving products are positive convex contributors to the block determinant. If the determinant is on a hull support line, all four must be on that line. The earlier nondegenerate product argument shows that this line passes through zero. It does not classify all pairs of supporting circles.

**Crossing lines.** Take

\[
 a=(1,4,4i,5i),\qquad b=(-2,-3,-i,-5i/4),\qquad
 U_1=U_2=\frac15\begin{pmatrix}3&-4\\4&3\end{pmatrix}.
\]

The support functional is \(\phi(w)=-\operatorname{Im}w\). The four preserving products are \(45/4,11,45,44\), while all 20 others have strictly positive imaginary part. Thus the block value lies in the relative interior of a genuine exposed real segment. The two supporting generalized circles are the real and imaginary axes; they are not parallel.

**Concentric ordered arcs.** Put \(u(t)=(1+it)/(1-it)\). On the inner unit circle use

\[
 a_{\rm in}=(u(1/5),u(2/5)),\qquad c_{\rm in}=(u(0),u(1/10)).
\]

Multiply these same lists by \(w=10(3+4i)/5\) to obtain the outer \(a,c\) lists. The second circle has radius 10 and the same center. Use block rotations

\[
 U_1=\frac15\begin{pmatrix}3&-4\\4&3\end{pmatrix},\qquad
 U_2=\frac1{13}\begin{pmatrix}5&-12\\12&5\end{pmatrix}.
\]

If \(P=(a_1-c_1)(a_2-c_2)\), \(Q=(a_3-c_3)(a_4-c_4)\), the support multiplier is a choice of sign of \(1/(PQ)\), fixed by the full 24-product test. The saved multiplier is

\[
 \zeta=\frac{26381}{125000}-\frac{64813}{4500000}i,\qquad
 \phi(w)=\operatorname{Im}(\zeta w).
\]

Exactly four support values vanish; the other 20 are strictly negative. Radius 2 with the same angles fails because the fully crossed products lie on the opposite side from some one-cross products. That configuration is not treated as a boundary.

**Concentric nested arcs.** On the inner circle use \(a_{\rm in}=(u(-1/2),u(1/2))\), \(c_{\rm in}=(u(-1/10),u(1/10))\). On the outer radius-two circle use

\[
 a_{\rm out}=2(u(1/5),u(3/10)),\qquad
 c_{\rm out}=2(u(-3/10),u(-1/5)).
\]

Use the same unequal block rotations above. The exact support multiplier is \(\zeta=-143117/256000\). Again exactly the four preserving products have zero support value, and every other product has strictly negative value.

### Gaps

- The three exact faces are examples, not a classification of exposed circle configurations.
- A circle parameterization makes the four preserving products collinear, but does not automatically make their line supporting. All 20 nonpreserving inequalities are essential; the rejected radius-two attempt demonstrates this.
- These examples are independent complex spectra. They do not supply an extension of the Hermitian-only Hexagon theorem.

## 2. What is the complete cross-direction curvature and what did the exact checks prove?

### Takeaway

The cross coefficient is an explicit quadratic form in all four complex entries of the coupling matrix. All three checked examples have negative-definite supported curvature. No real-only restriction on the cross direction is made.

### Cited Findings

- Both scripts above save complete \(4\times4\) Hermitian curvature matrices, exact positive leading principal minors of their negatives, and two direct commutator checks, including a genuinely complex cross direction.
- The old [parallel-line result](../Hexagon%20boundary%20jet%20attacks/block_boundary.md) is not reused as a theorem for these geometries.
- [Hexagon 2611.00117](https://hexagonmath.org/pdf/2611.00117v1) concerns mixed determinants of Hermitian tuples and their hyperbolicity cones. It does not assert the required scalar support inequality for arbitrary complex normal spectra.

### Inferences

For arbitrary \(2\times2\) blocks, write

\[
 H_j=A_j+B_j,\quad d_j=\det H_j,\quad C_j=\operatorname{adj}H_j,
\qquad
 K=\begin{pmatrix}0&X\\-X^*&0\end{pmatrix}.
\]

Use the rational unitary path

\[
 W_\varepsilon=(I+\varepsilon K/2)(I-\varepsilon K/2)^{-1},\qquad
 U_\varepsilon=W_\varepsilon U_0.
\]

Block parity makes the determinant even in \(\varepsilon\). Its second coefficient is

\[
\begin{aligned}
 Q(X)={}&d_2\operatorname{tr}
 \left[C_1\left(XB_2X^*-\tfrac12\{XX^*,B_1\}\right)\right]\\
 &+d_1\operatorname{tr}
 \left[C_2\left(X^*B_1X-\tfrac12\{X^*X,B_2\}\right)\right]\\
 &-\operatorname{tr}
 \left[C_1(XB_2-B_1X)C_2(B_2X^*-X^*B_1)\right].
\end{aligned}
\]

Here \(\{S,T\}=ST+TS\). The formula follows from \(B'(0)=[K,B_0]\) and the second coefficient \([K,[K,B_0]]/2\), or the two-block determinant expansion. It is polynomial, so it extends to singular block sums; no inverse is required in this displayed identity. The supported coefficient is \(\operatorname{Im}(\zeta Q(X))\). Every term is sesquilinear in \(X\), hence it has a unique Hermitian \(4\times4\) matrix on column-major \(\operatorname{vec}X\). Its largest eigenvalue controls every complex cross direction.

For the crossing-line model

\[
 a=(p_1,p_2,zq_1,zq_2),\qquad
 c=(r_1,r_2,zs_1,zs_2),\quad |z|=1,
\]

put \(P=\operatorname{diag}p\), \(Q=\operatorname{diag}q\),
\(R=U_1\operatorname{diag}r\,U_1^*\),
\(S=U_2\operatorname{diag}s\,U_2^*\).
If the two real block sums are invertible, set

\[
 J_1=(P-R)^{-1},\quad J_2=(Q-S)^{-1},\qquad
 T_1=-R-RJ_1R,\quad T_2=-S-SJ_2S.
\]

Then the general expression simplifies to

\[
 \operatorname{Im}(Q(X)/z^2)
 =\det(P-R)\det(Q-S)\operatorname{Im}z\,
 [\operatorname{tr}(J_1XT_2X^*)-
 \operatorname{tr}(J_2X^*T_1X)].
\]

For a one-cross vertex, the corresponding normalized support value is

\[
 \operatorname{Im}z\,
 (p_i r_k-q_j s_\ell)
 (p_{i'}-r_{k'})(q_{j'}-s_{\ell'}).
\]

Thus this geometry imposes product inequalities, rather than the old parallel-line sum inequalities. The explicit crossing example has a nested first block, so an unjustified positive-square-root argument would be invalid there.

For that example, the four leading principal minors of the negative curvature matrix are

\[
 \frac{15023}{1250},\quad
 \frac{5061993}{15625},\quad
 \frac{5863710243}{1562500},\quad
 \frac{358968206799}{6250000},
\]

all positive. The two concentric matrices likewise have four exactly positive Sylvester minors in their saved records. The general formula agrees with direct commutator calculations for \(X=E_{11}\) and \(X=\begin{pmatrix}1&i\\1+i&2-i\end{pmatrix}\) in each case. These prove strict inwardness at the checked points, not throughout their parameter chambers.

### Gaps

- Negative definiteness at three bases is not a universal circle-family curvature theorem.
- The final exact finite-\(\varepsilon\) scalar check is needed only for an outward candidate. No outward coefficient has yet been found.
- Local fixed-spectrum curvature does not prove the unrestricted determinant-hull conjecture.

## 3. What bounded continuation will test the actual remaining mechanism?

### Takeaway

The continuation used only the three certified starts and the supported cross-curvature objective. A separately authorized recovery repeated only the failed ordered start. Rational unit-circle coordinates would permit exact reconstruction of a positive candidate. None was found; both computations are finished and no process remains.

### Cited Findings

- The three starts and their exact support orientations are the terminal computations cited above.
- The required final certificate follows the all-permutation scalar criterion in [boundary_jets.md](../Hexagon%20boundary%20jet%20attacks/boundary_jets.md): normality plus exact strict separation from every product, rather than a surrogate compound inequality.
- The fixed continuation is [search_circle_faces.py](search_circle_faces.py), with pre-launch PASS output [circle_search_checks.json](circle_search_checks.json).
- Its initial terminal record is [circle_search_results.json](circle_search_results.json), preserved unchanged and copied to [circle_search_results_initial.json](circle_search_results_initial.json).
- The narrow ordered-start recovery is saved separately in [circle_search_ordered_recovery.json](circle_search_ordered_recovery.json), with [recovery checks](circle_search_ordered_recovery_checks.json). Crossing and nested optimization were not rerun.

### Inferences

For concentric circles, fix the first \(c\) point at 1 by a common rotation. Parameterize the other seven points as \(u(t)\) on the inner circle and \(R\,u(t)\) on the outer circle, with \(R>1\). The two block rotations use rational half-angle coordinates, with cosine \((1-v^2)/(1+v^2)\) and sine \(2v/(1+v^2)\). This gives ten real parameters. Every rational parameter choice gives exact Gaussian-rational spectra and exact rational block unitaries.

For crossing lines, fix \(p_1=1\), vary the other seven real point coordinates, set \(z=u(t)\) with positive imaginary part, and vary the same two rational block-rotation coordinates. This is also a ten-parameter family. The four preserving products stay exactly on a line in either parameterization.

For every evaluation, use the support multiplier with unit magnitude and the orientation fixed by the certified start. Enforce all 20 nonpreserving support inequalities, not merely the one-cross subset. Normalize both the curvature and scalar support values by a positive root-mean-square product scale. The objective is the largest eigenvalue of the complete Hermitian cross-curvature form. Point-separation and block-mixing bounds will prevent the optimization from silently replacing the required nondegenerate face by a collision or permutation.

The fixed coordinate bounds are \(t\in[-4,4]\), \(R\in[1.02,20]\) for the concentric model; seven free real coordinates in \([-8,8]\) and phase parameter \(t\in[0.05,5]\) for the crossing model; and block-rotation half-angle parameters in \([0.04,0.96]\). Each normalized nonpreserving support value must be at most \(-10^{-6}\). All six pairwise squared distances in each four-point block, after removing its radius/line phase, must be at least \(0.015^2\). These bounds restrict the tested family; no global completeness is claimed.

The model uses analytic derivatives of spectra, rotations, the support multiplier and the product scale. The raw cross matrix is a degree-four polynomial in its block inputs. Four evaluations along the linearized block direction extract its degree-one coefficient by the quartic-exact central interpolation rule. Its selected-eigenvector Rayleigh derivative is checked against independent small-step matrix differences. The maximum observed error is \(1.46\times10^{-10}\); the full support/gap Jacobian error is at most \(1.12\times10^{-9}\). Numerical matrices agree with the three saved exact matrices to at most \(8.89\times10^{-16}\). The nested start has a repeated largest eigenvalue, so there the selected Rayleigh derivative is explicitly treated as a subgradient; a differentiable largest-eigenvalue formula is not asserted.

The only approved menu uses the three certified starts, at most 250 SLSQP iterations each, under a 75-second overall optimization cap. Singular block sums are allowed: the evaluator uses the polynomial adjugate formula, not inverse-based expressions.

The actual command was

    C:/Users/sunay/AppData/Local/Python/pythoncore-3.14-64/python.exe research_notes/Hexagon circle and saturation routes/search_circle_faces.py --search

It exited zero in approximately 3.05 seconds for the full process, including self-checks. There was no live process handle. The actual local outcomes are:

| Certified start | Terminal status | Iterations | Best recorded supported top eigenvalue |
|---|---|---:|---:|
| Crossing lines | SLSQP local success | 48 | \(-1.9955195634\times10^{-6}\) |
| Ordered concentric | Aborted at a rejected zero-anchor trial | — | \(-6.1620168691\times10^{-5}\) |
| Nested concentric | SLSQP local success | 39 | \(-2.0741711596\times10^{-6}\) |

“Best feasible” in the machine record means satisfying all numerical constraint residuals to tolerance \(-10^{-8}\). The best residual minima are approximately \(-7.82\times10^{-17}\), \(-8.16\times10^{-10}\), and \(-5.67\times10^{-13}\), respectively. These are floating-point feasibility checks, not exact new exposed-face certificates. The endpoints approach the prescribed point-separation, support-floor and block-mixing boundaries.

The ordered run visited an infeasible trial where the chosen preserving product vanished and hence its support-phase normalization was undefined. The evaluator raised a recorded FloatingPointError and stopped that run. This is an algorithmic termination, not local convergence, not a proof of infeasibility, and not a theorem excluding that family. It was not silently repaired by launching another search.

**Authorized narrow recovery.** The original abort was first replayed and diagnosed in [circle_ordered_abort_diagnosis.json](circle_ordered_abort_diagnosis.json). Its coordinates are \((-4,-4,-4,4,-4,-4,4,20,0.04,0.84305\ldots)\). One matched inner factor is zero, the minimum squared point gap is zero, and the RMS product scale is about 60887.7. Thus the failure is an infeasible collision trial, rather than an undefined normalization at an admissible face. The diagnostic script retains the original normalization semantics explicitly; this replay was run before the extension.

The minimal evaluator change is a denominator floor at \(\eta=10^{-12}\). In the phase normalization replace \(|T|\) by \(\max(|T|,\eta)\), where \(T=P_{\rm id}\). In the RMS normalization replace its raw value by its maximum with \(\eta\). The derivative of a denominator is zero on its active constant-floor branch and is the previous derivative above the cutoff. At the threshold the extension is only piecewise differentiable; a branch derivative is chosen rather than a nonexistent smooth derivative.

These changes leave the mathematical formulas exactly unchanged at every feasible point. With gap \(d=0.015\), the original gap constraints give

\[
 |T|\ge R^2d^4\ge1.02^2d^4,\qquad
 {\rm RMS}(P_\pi)\ge |T|/\sqrt{24}.
\]

Even the tolerated feasible residual \(\tau=10^{-8}\) gives the weaker universal bounds

\[
 |T|\ge(d^2-\tau)^2>5.06\times10^{-8},\qquad
 {\rm RMS}(P_\pi)>1.03\times10^{-8}.
\]

Both exceed the cutoffs by over four orders of magnitude. A zero-anchor point now has a finite zero phase multiplier and fails the support-floor/gap constraints; it is not accepted as a supporting face.

The recovery self-check verifies finite values and derivatives at the diagnosed rejected trial, checks the active constant-floor derivative with a small exact-linear normalization example, and repeats the existing feasible ordered-start derivative and exact-matrix controls. The ordered feasible controls have the same errors as before: selected-Rayleigh derivative \(2.46\times10^{-12}\), constraint Jacobian \(2.67\times10^{-10}\), and exact-matrix comparison \(2.78\times10^{-17}\). The coordinator additionally reran the same implementation's three-start controls successfully; that was not an independent implementation or an optimizer rerun.

The sole recovery command was

    C:/Users/sunay/AppData/Local/Python/pythoncore-3.14-64/python.exe research_notes/Hexagon circle and saturation routes/search_circle_faces.py --recover-ordered

It used the same ordered start, bounds, constraints and 250-iteration limit, with a 70-second cap below the unused original allowance. It exited zero in approximately 2.63 seconds, including checks. After 46 iterations SLSQP returned status 4, “Inequality constraints incompatible,” at a collapsed, infeasible endpoint with objective zero and minimum residual \(-0.000225\). Its best tolerated-feasible point is unchanged, with largest supported curvature \(-6.1620168691\times10^{-5}\). This is a failed local continuation, not a certificate that the constraint system is infeasible: the exact starting face already proves feasibility. No further menu was run.

Any apparent positive endpoint must pass exact rational reconstruction of all spectra, the full 24-product support test, and an exact positive quadratic coefficient. A rational \(X\) and rational Cayley path must then yield a specific nonzero rational \(\varepsilon\) for which the actual determinant violates all 24 scalar products under one exact support functional. A floating eigenvalue alone does not count as a counterexample.

No positive coefficient reached the reconstruction trigger; no new finite-\(\varepsilon\) scalar candidate was therefore produced. An independent reviewer checked the general polynomial coefficient and the complex-direction/crossing-line conventions. This supplements the exact same-implementation checks above; it is not an independent rerun of the constrained optimization.

### Gaps

- Two negative local optima and a failed ordered recovery do not certify global curvature signs on either family.
- The parameter boxes, point gaps and support floors restrict what was searched. No completeness assertion is made.
- No finite-\(\varepsilon\) counterexample is claimed. No new menu is pending or planned in this round.
- The full objective remains unresolved.

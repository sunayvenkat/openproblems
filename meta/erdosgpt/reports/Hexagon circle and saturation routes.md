# Circle and saturation routes remain incomplete

**No complete solution to a currently open Conjectures.io problem was obtained.** This round developed exact circle-face and higher-order coupling formulas for Marcus–de Oliveira, ran expressly bounded continuations, and inspected an accepted Sidon saturation construction as possible groundwork for the still-open Erdős 1192. Restricted local exclusions, numerical endpoints and the already accepted Erdős 156 do not satisfy the user's requirement. No exact outward candidate or full basis construction resulted. All computations, the narrow recovery and independent reviews are now terminal.

## Exact circle faces retain inward curvature

The matrix target concerns arbitrary complex normal matrices and the real convex hull of **all** eigenvalue-pairing products. Hexagon's mixed-determinant theorem provides Hermitian cone machinery with a determinant multiplier, not the unrestricted complex scalar comparison. The new work therefore derives its coupling identities directly rather than importing an unsupported extension. ([Full target](https://conjectures.io/problems/fulloldproblemscatalog-marcusdeoliveira-conjecture); [Hexagon theorem](https://hexagonmath.org/pdf/2611.00117v1))

Three new exact exposed faces were verified: one crossing-line configuration and two concentric-circle configurations. Each has exactly four block-preserving products on its support line and all twenty others strictly inward. A smaller-radius ordered configuration failed that complete support test and remains rejected. The general second coefficient is a polynomial adjugate expression, valid for every complex cross direction and singular block sums. At the three accepted bases its supported Hermitian quadratic form is negative definite. This proves inward local coupling at those points, **not a universal circle-family theorem**. ([Faces, complete coefficient and exact certificates](../research_notes/Hexagon%20circle%20and%20saturation%20routes/circle_faces.md))

The numerical continuation used only those three starts. Crossing and nested runs reported local success, with best tolerated-feasible top curvatures about \(-1.996\times10^{-6}\) and \(-2.074\times10^{-6}\). The original ordered run aborted when an infeasible collision trial made its support anchor zero. That abort was preserved; it was neither convergence nor a mathematical infeasibility certificate.

Only the failed ordered start was recovered. A \(10^{-12}\) denominator floor extends evaluation on rejected trials while leaving the original feasible problem unchanged: even tolerated-feasible anchors and RMS scales exceed \(5.06\times10^{-8}\) and \(1.03\times10^{-8}\). Review checked this separation and the branch derivatives. Recovery ended after 46 iterations with status four, “Inequality constraints incompatible.” Its zero-objective endpoint is **infeasible**, with residual \(-0.000225\); its best tolerated-feasible curvature remains \(-6.162016869\times10^{-5}\). No further menu or positive candidate followed. ([Preserved initial record](../research_notes/Hexagon%20circle%20and%20saturation%20routes/circle_search_results_initial.json); [separate recovery](../research_notes/Hexagon%20circle%20and%20saturation%20routes/circle_search_ordered_recovery.json); [recovery review](../research_notes/Hexagon%20circle%20and%20saturation%20routes/review_circle_zero_block.md))

## Higher-order coupling supplies criteria, not a witness

Read-only diagnostics found proper-block patterns in the earlier floating endpoints. Those thresholds do not establish exact zeros. Independently, the classical small-order determinant argument shows that any fixed relative unitary splitting into blocks of order at most three satisfies MOC for every complex spectral pair: doubly stochastic permutation weights reproduce each small block, and the block representations multiply. This is classical groundwork, with no novelty claim. ([Self-contained argument](../research_notes/Hexagon%20circle%20and%20saturation%20routes/higher_order.md))

One exact noncommuting \(3+1\) saturation model was then coupled in every complex cross direction. Its supported quadratic form is strictly negative definite for the chosen fixed imaginary spectral direction. The resulting local inward theorem excludes that model and direction only; it does not cover the entire saturation face or arbitrary higher-order perturbations.

The zero-block specialization gives a sharper possible counterexample criterion. With both isolated eigenvalues zero, the coupling matrix simplifies polynomially to
\[
Q=B_3\operatorname{adj}(A_3+B_3)A_3.
\]
If all eighteen nonpreserving products have nonnegative real part and some direction satisfies \(\Re(v^*Qv)<0\), rational unitary coupling would produce a genuine full scalar separation. The formula remains valid when the block sum is singular. Exact exposure and a specific nonzero coupling would still require verification. ([Criterion and polynomial proof](../research_notes/Hexagon%20circle%20and%20saturation%20routes/higher_order.md))

All four zero-block starts finished with status zero. The positive-floor cases returned positive Rayleigh values near \(10^{-4}\). The apparent floor-zero negative value, \(-4.02\times10^{-15}\), simultaneously violates exposure by \(-5.46\times10^{-15}\); it is not an exact candidate. No reconstruction trigger was reached. These local runs prove no global curvature inequality. ([Terminal outcomes](../research_notes/Hexagon%20circle%20and%20saturation%20routes/zero_block_search.json))

## Accepted Sidon saturation leaves an untyped energy gap

Erdős 156 is already approved and cannot count as a new success. Its actual accepted source was read as potential groundwork for Erdős 1192, whose live target still asks, for **every \(r\ge2\)**, for an eventual integer basis with cumulative squared ordered representation count \(O_r(x)\). Repeated summands are allowed. The accepted Lean payload was not rebuilt. ([156 status and result](https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570); [1192 target](https://conjectures.io/problems/erdos1192-erdos-1192))

The accepted construction combines a short quadratic Sidon seed \(B_p\), with \(p\) points in \([0,2p^2)\), and at most \(p\) tagged anchors \(T\). Its signed channel \(T+B_p-B_p\) covers most of the cubic-scale interval. Inspection yields the useful **typed** estimate
\[
\sum_x\#\{(t,b,c)\in T\times B_p^2:t+b-c=x\}^{\,2}=O(p^3).
\]
That does not control all triples from one untyped union. In fact,
\[
E_3(B_p)\ge\frac{p^6}{|3B_p|}\ge\frac{p^4}{6},
\]
already exceeding the required \(O(p^3)\) scale. Keeping the seed inside a completion, adding components or uniformly dilating it preserves these collisions. ([Accepted source](https://conjectures.io/results/86a1df7c-3b48-45e9-b28c-1690a27a8570/solution/download); [typed-fibre derivation and energy obstruction](../research_notes/Hexagon%20circle%20and%20saturation%20routes/sidon_saturation.md))

Pruning the same short seed cannot repair this architecture: cubic coverage by \(O(p)\) anchors forces \(|B|=\Omega(p)\), and confinement to an \(O(p^2)\) interval still forces \(E_3(B)\gg p^4\). Hexagon's quotient-deletion lemma preserves pairwise Sidon uniqueness, not upper third energy or saturation. Its autocorrelation theorem gives lower peak/collision bounds and a large-multiplicity consequence, not an all-order covering construction. ([Deletion lemma](https://hexagonmath.org/pdf/2610.00562v1); [autocorrelation theorem](https://hexagonmath.org/pdf/2611.00395v1))

## Verification closes the jobs, not the conjectures

Independent review verified the generic two-block and \(3+1\) polynomial identities, all 72 scalar support values and twelve Sylvester minors. The coordinator reran that review checker and the three original circle controls successfully; these reruns were not new implementations or optimizer repetitions. The original abort archive is byte-identical to its preserved record. The sole optimizer repetition was the authorized failed-start recovery. ([Review and scope](../research_notes/Hexagon%20circle%20and%20saturation%20routes/review_circle_zero_block.md))

No process, review or exact candidate remains pending. A continuation needs a genuinely different mechanism: a strict normal-matrix separation or a spread-out/reencoded basis controlling every untyped \(r\)-fold channel at uniform scales. The finite-to-integer reduction is not the missing step; full coverage and energy control are. None has been established here, and no breakthrough claim is justified.

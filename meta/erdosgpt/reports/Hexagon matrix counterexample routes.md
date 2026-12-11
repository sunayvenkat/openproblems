# Matrix routes yield no complete solution

**No genuinely new complete solution of a still-open listed problem was obtained.** This round used Hexagon's permanent/Fock and mixed-determinant frameworks to test the Marcus block permanent and Marcus–de Oliveira conjectures. All bounded searches ended without a counterexample. A complete proof handles one restricted order-four specialization, and eight exact first-order certificates exclude a particular diagnostic at specified bases. Neither settles the unrestricted target or establishes novelty. All jobs and reviews are terminal; no candidate awaits exact reconstruction.

## Coefficient geometry gives valid Marcus tests

Hexagon's mixed-Gram identity converts the block permanent inequality into
\[
\left\|\prod_i f_i\right\|_{\mathrm{Fock}}^2
\ge \operatorname{per}[\langle f_i,f_j\rangle].
\]
Every homogeneous complex binary form factors into linear forms, so arbitrary normalized binary coefficients give legitimate Gram-rank-at-most-two inputs. This removes a parameterization constraint rather than proving an inequality. For ternary quadratics, imposing the determinant-zero condition on each symmetric coefficient matrix ensures factorability and gives the rank-at-most-three, three-block, block-size-two family. Numerical determinant residuals would still need exact reconstruction before a counterexample claim. ([Hexagon identity](https://hexagonmath.org/pdf/2611.00198v1); [binary reduction](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/fock_binary.md>); [ternary constraints](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/ternary_quadratics.md>))

The binary menu completed **68 starts**, with no strict violation; 23 higher-degree runs returned without convergence. The exact \(14/9\) calibration reproduced an already stated sharp rank-two result, not a new solution. The ternary menu completed **16 starts: ten successes, six iteration limits, zero endpoints failing the \(10^{-8}\) feasibility filter, and zero negative candidates**. Unguarded ternary runs approached rank-one equality; guarded runs stayed numerically above one. These are local observations, not global lower bounds or equality-clause counterexamples. ([Known frontier](https://yair-lavi.com/mincs-list/conjecture-9/index.html); [48 higher-degree starts](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/fock_binary_runs.json>); [20 degree-two starts](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/fock_binary_k2_runs.json>); [ternary record](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/ternary_quadratics_runs.json>))

The full source of Hexagon 2611.00429 was retrieved. Its finite-order quadratic and immanant results do not assert arbitrary Marcus. Likewise, the inspected permanent correlation theorem requires symmetrizable inverse M-matrices. Those hypotheses cannot be replaced by arbitrary complex PSD or normal inputs. ([Quadratic source](https://hexagonmath.org/src/2611.00429v1); [restricted correlation theorem](https://arxiv.org/html/2609.39979v1))

## Joint normal-matrix searches encounter equality boundaries

For Marcus–de Oliveira, a strict supporting-line separation of \(\det(D_a+UD_bU^*)\) from all permutation products would suffice. The search varied independent complex spectra and a general complex relative unitary. Its opposite-translation gauge, Cayley differential, cofactor objective and constraint Jacobians passed mathematical review. Hexagon's relevant cone theorem concerns **Hermitian** inputs and a determinant multiplier; it does not provide the required complex scalar-hull comparison. The current public problem page was fetched successfully, but its full audited Lean bundle was not rebuilt. ([Live target](https://conjectures.io/problems/fulloldproblemscatalog-marcusdeoliveira-conjecture); [Hexagon theorem](https://hexagonmath.org/pdf/2611.00117v1); [search audit](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/review_normal_search.md>))

The initial order-four run completed **32 stages** without positive direct separation. Eight epigraph cases followed; one was radially infeasible, while several others reached flat projected-payoff equality directions. Mixing and spectral separation alone did not ensure hull nondegeneracy. The four-case continuation added
\[
\frac{\operatorname{Var}_{\pi}(\Re P_\pi)}
 {1+\operatorname{mean}_{\pi}|P_\pi|^2}\ge10^{-3},
\qquad |U_{ij}|^2\ge10^{-3}\quad\text{for every entry}.
\]
It returned **two feasible negative endpoints and two infeasible iteration-limit endpoints**. These fixed floors restrict the experiment and have no universal theorem behind them. All reported candidate tests used the actual recomputed support gap, not smoothing or the epigraph objective. ([First results](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/normal_search.md>); [guarded outcomes](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/followup_normal_guards.md>))

The review also proves a real signed affine representation of the determinant by permutation products. Consequently, constant projected vertex payoffs force exactly the same determinant payoff: flat directions are equality traps. The coefficients can be negative, so this identity is not a convex-hull proof. ([Affine identity](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/review_normal_search.md>))

## The negative-isospectral subclass has an exact proof

For \(n=4\), take \(b=-a\), with arbitrary complex spectra and complex unitary \(U\). Define
\[
X=(a_1-a_2)(a_3-a_4),\quad
Z=(a_1-a_4)(a_2-a_3),\quad Y=X+Z,
\]
and let \(p,q,r\) be the squared absolute complementary minors \(U[12,34]\), \(U[13,24]\), \(U[14,23]\). The exact identity is
\[
\det(D_a-UD_aU^*)=rX^2+(p+r-q)XZ+pZ^2.
\]
Restricting to eigenvalue-collision hyperplanes gives the \(pZ^2\) and \(rX^2\) terms; divisibility by their four linear factors leaves one multiple of \(XZ\), fixed by a third collision. This proves the identity even with repeated eigenvalues. ([Complete proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/normal_theory.md>))

The permutation vertices are \(0,X^2,Y^2,Z^2,-XZ,XY,YZ\). In coefficient coordinates their hull is the truncated cube
\[
0\le p,q,r\le1,\qquad p+q+r\le2.
\]
Cauchy–Schwarz and row norms put every unitary minor triple in this cube. The displayed determinant is therefore a convex combination of actual permutation products. This completely proves the specialization, **not full Marcus–de Oliveira**.

If every squared unitary entry is at least \(s>0\), the representation can place weight at least \(s\) on zero. When \(X\ne0\) and \(Z/X\) is nonreal, zero is strictly interior to the seven-vertex hull, so the determinant is strictly interior too. The real/collinear boundary is outside this local exclusion. A limited priority screen found no explicit statement of this exact proof; **no novelty or priority claim follows**. ([Interior argument and limitations](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/normal_theory.md>))

## Exact jet certificates leave one untested boundary

At a real base with invertible \(H=D_{a^0}+UD_{b^0}U^*\), failure of convex containment for the joint vector \((\det H,\nabla\det H)\) would give a sufficient route to a true counterexample by adding independent imaginary perturbations to both spectra. All **eight tested positive-real base cases**—four distinct spectral base pairs, each with two unitary choices—instead have exact rational nonnegative weights matching the determinant and every spectral derivative. These certificates control that first-order criterion at those tested inputs, not higher orders or all real spectra. ([Criterion and exact records](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon matrix counterexample routes/normal_theory.md>))

The coordinator independently reviewed the mathematics and code and reran the same exact subclass checker, jet diagnostic, binary/ternary selfchecks and final guard-gradient checks. The optimizer menus were not rerun, and these executions are not independently implemented checkers. Session 94189 is closed with exit zero; no review remains pending.

The recorded next lead is **untested**: joint-jet analysis at a real negative-isospectral base with indefinite \(H\), perturbing both spectra independently. Zero pair sums require omitted-product derivatives; \(H^{-1}\) requires invertibility, otherwise cofactors are necessary. No feasibility, infeasibility or candidate is claimed there. The full objective remains unmet.

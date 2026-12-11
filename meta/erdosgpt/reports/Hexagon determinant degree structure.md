# Structural barriers leave determinant completions unresolved

**No genuinely new complete solution to a currently open conjectures.io problem was obtained.** This round proved uniform restrictions on matrix construction classes and Boolean determinant labels, but produced neither a full counterexample family nor a proof of the target. Source20 remains the live-open problem under investigation:
\[
\exists C,\varepsilon>0\ \forall n,f:\{0,1\}^n\to\{0,1\},\qquad
s(f)\le C\max(1,\deg_{\mathbb R}f)^{2-\varepsilon}.
\]
The constants must work uniformly over all finite Boolean functions, and degree is exact real multilinear degree. Researchers checked the advertised target; the expanded patched Lean definition remains unrecovered. The conclusions below concern the mathematical statement and make no formal-verification or breakthrough claim. ([Target](https://conjectures.io/problems/math30catalog-source20), [scope review](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/uniform_review.md>))

Hexagon 2610.00694v3 supplies derivative and Boolean-completion identities, not the missing matrix family or a subquadratic sensitivity theorem. The retained construction criterion is exact: if real \(M\) has diagonal one, rank \(r\), and every principal determinant of \(A=I-M\) lies in \(\{0,\pm1\}\), then
\[
g(x)=1-\det(I-\operatorname{diag}(x)M)^2
\]
is Boolean, has degree at most \(2r\), and sensitivity \(n\). An unbounded family with \(n\ge cr^2\) would refute the entire uniform target. A poor degree upper bound alone, however, cannot exclude unexpectedly low degree after Boolean reduction. ([Hexagon framework](https://hexagonmath.org/pdf/2610.00694v3), [criterion and limitations](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/uniform_review.md>))

## A diagonal rank invariant survives pivots

Define
\[
\rho(A)=\min_{\substack{D\text{ real diagonal}\\D_{ii}\ne0}}
\operatorname{rank}(D-A).
\]
This parameter is invariant under independent nonsingular diagonal row and column scalings and **admissible standard principal pivots**. Pivoting exchanges input and output coordinates in \(Ax=Dx\), replacing the pivoted diagonal entries by their reciprocals; this gives a kernel isomorphism and a bijection of the allowed diagonals. Arbitrary diagonal additions and independent row/column permutations are not claimed invariant. The standard pivot signs and nonsingularity conditions matter. ([Primary pivot convention](https://arxiv.org/pdf/1307.4272), [exact proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/uniform_review.md>))

Real skew-symmetric seeds satisfy \(\rho(A)\ge n/2\), since \((D-A)+(D-A)^T=2D\). Bipartite-support seeds satisfy the same bound through their nonsingular diagonal blocks. Thus scaling and pivoting cannot turn these seeds into the desired quadratic-size, low-rank family. Separate structural arguments handle principal deletions: they preserve diagonal equivalence to skew matrices or bipartite support after appropriate recoloring. **Deletion is not an equality invariant of \(\rho\).** These exclusions do not reach arbitrary real nonsymmetric principally unimodular matrices. ([Domains and hereditary arguments](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/native_matrices.md>))

## Two-sparse representations have a linear rank floor

A stronger companion theorem covers native network and binet constructions. Suppose \(B,N\in\mathbb R^{m\times n}\), \(B\) has **full column rank**, every column of both matrices has at most two nonzero entries, \(N=BA\), and \(A_{ii}=0\). Then
\[
\rho(A)\ge n/8.
\]
The proof needs neither integrality nor principal unimodularity. For nonsingular diagonal \(D\), set \(C=B(D-A)\). After deleting zero \(B\)-rows, at most \(n/2\) rows of \(C\) can vanish: each vanished row needs at least two incidences in \(B\), while no \(B\)-column can meet two such rows without contradicting injectivity and zero diagonal. At least \(n/2\) rows remain active, and each basis column of \(C\) covers at most four, giving the bound. ([Complete proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/native_matrices.md>))

The factorization class survives independent row/column re-pairings, diagonal scalings, standard pivots, and principal deletions. Deletion uses a quotient by a basis column that merges at most two coordinate positions; independence and two-sparsity survive. The lower bound applies when the resulting matrix has zero diagonal. These precise closures exclude the low-rank criterion for that class, rather than every low-degree Boolean postprocessing. ([Closure proofs](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/uniform_review.md>))

**An extension to every totally unimodular matrix remains unproved.** Seymour decomposition uses sums outside the established factor-class closures. The primary tour representation has a full-row-rank matrix, whereas the proof requires full column rank. The guard \(A=I-J\) satisfies \(\operatorname{rank}(I-A)=1\) and admits deficient or three-sparse representations, showing why those hypotheses cannot simply be weakened. Its principal determinants are \(1-|S|\), so it fails principal unimodularity and is not a counterexample to an all-TU claim. ([Seymour theorem](https://web.math.princeton.edu/~pds/papers/regular/paper.pdf), [binet/tour definitions and sums](https://arxiv.org/pdf/0901.0885), [gap analysis](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/native_matrices.md>))

## Vanishing odd principal values force full degree

A different theorem controls actual Boolean degree, including arbitrary labels. If a nonconstant Boolean function is constant on every odd-cardinality input, complement it if needed to obtain a nonzero function supported on even inputs. Its full multilinear coefficient is
\[
(-1)^n\sum_{|S|\ {\rm even}}h(1_S)\ne0.
\]
Its degree is therefore **exactly \(n\)**. Consequently every nonconstant Boolean scalar or vector labeling of principal-value tables that vanish on odd sets has full degree. This requires no prescribed empty-input value, interpolation polynomial, principal-unimodularity hypothesis, or sensitive basepoint. It covers the established skew/bipartite closures, so changing labels or moving the basepoint does not repair them. ([Proof and scope](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/uniform_review.md>))

More generally, if an observable is identically the same on every layer in a set \(L\), symmetrizing a nonzero Boolean complement gives a nonzero polynomial with \(|L|\) distinct roots. Thus degree is at least \(|L|\). When nonzero observable values require cardinality divisible by fixed \(p\ge2\), the bound is \(n-\lfloor n/p\rfloor\). These are **pointwise** layer conditions; cancellation only in the sum of principal minors on a layer is insufficient. Genuinely odd-order information remains outside the parity theorem. ([Layer-root argument](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/uniform_review.md>))

## Signed bases defeat the proposed scalar rigidity

The published binomial matrices have \(n_r=\binom{r+1}{2}\) and rank \(r\). This round proves that their top principal-minor form has both coefficient signs for **every \(r\ge4\)**. A rank-four determinant-\(-2\) seed and a determinant-one seed extend to each larger rank by triangular padding with first coordinates of preceding blocks. Thus common-base existence cannot justify a positive, noncancelling leading term. This invalidates that proof strategy without establishing cancellation for every power. ([Primary block formulas](https://arxiv.org/pdf/1208.2920v3), [uniform signed-seed proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/label_structure.md>))

Saved-table controls expose a sharper scalar-degree failure. At rank three, \(1_{\{F_3<0\}}=x_1x_3x_6\): Boolean degree and maximum sensitivity are three, although its minimum scalar interpolant has degree four. At rank four, the sign indicator has degree and maximum sensitivity ten, attained at the input whose 1-coordinates are \(\{3,5,9\}\). The first example defeats naive scalar-filtration rigidity; the second supplies no separation. Neither gives an unbounded sign-label formula or excludes labels at other basepoints. ([Exact controls](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/filtration_controls.json>))

## The missing family need not use coherent lifts

For arbitrary labels, block nesting gives the exact restriction
\[
h(F_r)=h(0)+\prod_{j=1}^{r-s}(1-z_j)\bigl(h(F_s)-h(0)\bigr).
\]
It propagates degree lower bounds only linearly. In particular, the normalized Boolean minima still satisfy \(D_r\ge r+4\) for \(r\ge4\), compatible with the needed \(O(r)\) scale. A coherent sequence of normalized binary labels with bounded additive degree cost would suffice, but its cross-block binary equations have no proved solution. **Coherence is not necessary**: noncoherent labels along unbounded ranks with degree \(r^{1+o(1)}\) and sensitivity \(r^{2-o(1)}\) would also close the counterexample route. ([Restriction and unproved lift condition](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/label_structure.md>))

All controls used existing rank-three/rank-four tables; no new ranks, determinant enumeration, optimizer, or label menu ran. Their exact transform, interpolation, convolution, and sensitivity checks passed. All research and reviews are terminal, with no complete candidate awaiting verification. The unrestricted native PU class, the all-TU extension, and uniform low-degree Boolean labels remain unresolved. Those boundaries identify the missing work; they do not fulfill the requested complete solution.

# Weighted completions expose the missing uniformity

**No genuinely new complete solution to a currently open conjectures.io problem was obtained.** This round developed and checked routes toward source20, the uniform subquadratic sensitivity-versus-degree problem. It proved restrictions on several concrete cellular and matrix constructions, established a valid determinant-based counterexample criterion, and certified three finite Boolean-completion minima. None supplies the required unbounded counterexample family or proves the conjecture. The live target remains open; its advertised mathematical statement is the scope used here, while the expanded patched Lean definition remains unrecovered. ([Target](https://conjectures.io/problems/math30catalog-source20), [scope audit](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/alphabet_audit.md>))

## Hexagon supplies completion identities, not the missing family

The full target asks whether there exist uniform constants \(C,\varepsilon>0\) such that every finite Boolean function satisfies
\[
s(f)\le C\max(1,\deg_{\mathbb R}f)^{2-\varepsilon}.
\]
Here degree means the exact degree of the unique real multilinear polynomial. A negative solution therefore requires an unbounded family defeating every proposed subquadratic exponent; fixed examples cannot settle constants left unspecified. Hexagon 2610.00694v3 supplies Boolean derivative/completion identities and relevant-variable bounds. Hexagon 2610.00514v1 supplies a degree-three local-degree potential estimate. Neither theorem constructs the uniform family needed here or implies the target inequality. ([00694v3](https://hexagonmath.org/pdf/2610.00694v3), [00514v1](https://hexagonmath.org/pdf/2610.00514v1))

The useful transfer is the insistence on **actual Boolean completion**: low-degree algebraic data must take the required values on the entire cube. For a sign-valued completion \(zA(y)+B(y)\), this entails \(A\in\{0,\pm1\}\), \(AB=0\), and \(A^2+B^2=1\). A promising derivative or geometric model without that completion does not solve source20. The work below tests this requirement rather than assuming it. ([Construction and scope](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/quotients.md>))

## Cellular dimension does not control Boolean degree

For a cellular Euler construction, the coefficient on vertex support \(T\) is the signed number of cells with exactly that support. Exact polynomial degree is the largest support with nonzero aggregate coefficient, not the largest cell dimension. The regular projective-crosspolytope quotient illustrates the difference:
\[
E_n(x)=\frac{1-\prod_{i=1}^{n}(1-2x_i)}2.
\]
This is a genuine Boolean parity construction with sensitivity \(n\), but its degree is also \(n\). Allowing arbitrary weighted supports without proving Booleanity merely restates a completion problem. ([Cellular proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/cellular.md>), [published cell models](https://link.springer.com/article/10.1007/s00454-025-00801-x))

The induced-span real-projective route has a uniform obstruction. For a loopless real matroid, rank parity has coefficient
\[
a_T=\frac{(-1)^{|T|+1}}2\,T_{M|T}(2,0).
\]
The Tutte evaluation counts arrangement regions and is positive on every nonempty restriction. Consequently the full-support coefficient never vanishes: the exact degree equals the number of elements, even when geometric rank is much smaller. Nonnegative sums retain the same top-coefficient sign. A finite \(K_5\) control checks all 1,024 values and confirms degree ten despite matroid rank four; the general proof, rather than that control, supplies the obstruction. ([Arrangement background](https://services.math.duke.edu/~ezra/PCMI2004/stanley.jcp.pdf), [proof and controls](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/cellular.md>))

The actual \(\mathbb{CP}^{m}\) staircase quotient has the appealing vertex count \(\binom{m+2}{2}\), but fails Booleanity uniformly. For every \(m\ge2\), the vertices represented by \((0,\ldots,0,2)\) and \((0,\ldots,0,1,1)\) cannot share a monotone-path cell. Their induced pair is two isolated points, with Euler characteristic **two**. Retaining both vertices while reweighting existing cells cannot repair the missing pair support. This excludes that source model, not every cellular or weighted completion. ([Exact argument](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/cellular.md>))

## A low-rank determinant criterion would refute source20

Let \(M\) be real, with diagonal one and rank \(r\), and put
\[
F_M(x)=\det(I-\operatorname{diag}(x)M),\qquad A=I-M.
\]
Principal-minor expansion gives \(\deg F_M\le r\) and \(F_M(1_S)=\det A[S]\). If \(A\) is principally unimodular, meaning every principal determinant is \(0\) or \(\pm1\), then \(f=1-F_M^2\) is Boolean, has degree at most \(2r\), and flips all \(n\) coordinates at zero. Thus an unbounded family with \(n\ge cr^2\) would refute the **entire uniform target**. No such family was constructed. ([Complete criterion](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/algebra.md>), [principal-unimodularity literature](https://www.math.uwaterloo.ca/~jfgeelen/Publications/pumatrices.pdf))

Several natural matrix classes cannot provide it. Skew-symmetric \(A\) makes \(I-A\) invertible. Bipartite support forces \(\operatorname{rank}(I-A)\ge n/2\); real symmetric zero-diagonal principally unimodular matrices reduce to that case. These arguments leave arbitrary real nonsymmetric matrices unresolved. ([Class restrictions](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/quotients.md>))

There is also a universal six-by-six obstruction under the additional fooling condition \(M_{ij}M_{ji}=0\): rank at most three and principal unimodularity would force a determinant at most \(-2\). The proof bounds directed triangles by eight, while the rank expansion requires more. The published binomial fooling matrices have size \(\binom{r+1}{2}\) and rank \(r\), but deleting their first block gives the preceding matrix exactly. Their forbidden rank-three principal minor therefore persists for every \(r\ge3\). This excludes their **literal principal-unimodular route only**. ([Primary construction, Section 5](https://arxiv.org/pdf/1208.2920v3), [obstruction and nesting](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/algebra.md>))

## Boolean relabeling leaves a precise uniform gap

Principal unimodularity is sufficient, not necessary. Let \(V_r\) be the determinant-value alphabet. Any labels \(y:V_r\to\{0,1\}\), with \(y(0)=1,y(1)=0\), give full sensitivity. Polynomial interpolation yields degree at most \(r(|V_r|-1)\); hence a quadratic-size family with \(|V_r|=r^{o(1)}\) would settle source20 negatively. But explicit principal triples in the binomial family realize every \(\pm k\), \(1\le k\le r-2\), proving \(|V_r|\ge2r-3\). This defeats that small-alphabet sufficient estimate. It **does not lower-bound multilinear degree after arbitrary labeling**: substitution and Boolean reduction can cancel high-degree terms. ([Reviewed implication and triples](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/alphabet_review.md>))

The prescribed finite menu determined the exact minimum \(D_r\) over all admissible Boolean labels:

| Rank | Variables | Alphabet size | Zero-test degree | Minimum \(D_r\) |
|---:|---:|---:|---:|---:|
| 2 | 3 | 2 | 2 | 2 |
| 3 | 6 | 5 | 5 | 5 |
| 4 | 10 | 17 | 10 | 8 |

An independently written standard-library checker recomputed all **1,096 principal determinants**, ranks, coefficients, and minimum-degree certificates. At rank three, both binary choices left by the degree-at-most-four equations force nonbinary labels. At rank four, degree at most seven forces the unique rational labeling \(y(v)=1-v\), which is not Boolean; the saved degree-eight assignment is exact. These are finite certificates, not optimizer failures or an asymptotic formula. ([Independent audit](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/alphabet_audit.md>), [PASS record](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/verify_determinant_labels.json>))

One analytic consequence does hold at every rank. Setting top-block coordinates \(2,\ldots,r\) to zero gives \(F_r=(1-x_1)F_{r-1}\). Every admissible completion consequently restricts to \(x_1+(1-x_1)g_{r-1}\), whose degree is exactly one larger. Thus
\[
D_r\ge D_{r-1}+1,\qquad D_r\ge r+4\quad(r\ge4).
\]
This remains compatible with \(D_r=O(r)\); it neither constructs nor excludes the desired full counterexample. ([Uniform proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon weighted Boolean completions/algebra.md>))

## The remaining task requires an unbounded construction

All computations and reviews are terminal, with no complete candidate awaiting verification. The precise unresolved possibilities are a general nonsymmetric principally unimodular family, or unbounded-rank admissible labels whose Möbius coefficients vanish above \(Cr\), or \(r^{1+o(1)}\). No such labels, and no superlinear lower bound excluding them, have been proved. No representation theorem for arbitrary Boolean functions was established, so even eliminating the whole route would not prove source20. This round is checked progress on the construction problem; the requested complete solution remains unachieved.

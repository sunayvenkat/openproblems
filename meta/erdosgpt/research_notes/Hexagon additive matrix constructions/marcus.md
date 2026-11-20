# Marcus block permanents: exact transfer audit

Status on 15 November 2026: **unresolved**. This round found neither a counterexample to the inequality/equality clause nor an unrestricted proof. It introduced no random numerical starts. The completed work is an exact reformulation, a checked canonical embedding of the known POT seed, and specific algebraic obstructions to several proposed transfers. These do not meet the user's requirement of a new full solution.

## What is the exact live target, and which Hexagon results apply?

### Takeaway

The target concerns every complex Hermitian PSD matrix in equal blocks. The relevant Hexagon results supply tensor and Gaussian methods, but none of their stated theorems proves this universal inequality or gives its required counterexample.

### Cited Findings

- The [live Marcus target](https://conjectures.io/problems/fulloldproblemscatalog-marcusblockpermanent-conjecture) asks, for integers m,k≥1 and PSD A of order mk, whether per G≤per A, where G_ij=per A_ij. For k≥2 with every diagonal block positive definite, it additionally requires equality exactly when all off-diagonal blocks vanish. The exact Lean definition was checked in the [pinned primary task source](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/staged/historical-open-20261023/statements/Statements.lean). In particular, k=1 does not activate the equality clause.
- Wanless records Marcus separately from POT, with Lieb's two-block theorem and a real-matrix partial result. His implication from Lieb's broader permanental dominance conjecture to Marcus does not run backwards from a POT counterexample. — [Wanless, Sections 1–2](https://arxiv.org/html/2202.01867v1).
- Hexagon 2611.00429 proposes a character-quadratic inequality, proves it through order five, and records implications towards Lieb dominance and Chollet. Its abstract does not assert unrestricted Marcus. — [Lavi, 2611.00429v1](https://hexagonmath.org/abs/2611.00429v1).
- Hexagon 2610.00727 proves a principal-submatrix permanent correlation inequality for inverse M-matrices symmetrizable by positive diagonal similarity. That hypothesis does not cover arbitrary complex PSD matrices. — [Sra, 2610.00727v1](https://hexagonmath.org/abs/2610.00727v1), [arXiv primary record](https://arxiv.org/abs/2609.39979v1).
- Hexagon 2611.00198 constructs complex rank-two order-twelve and real rank-three order-twenty-one violations of q_n(A)≤per A, where q_n sums |a_jn|² times the complementary principal permanent. Section 6 verifies that these examples nevertheless strictly satisfy the standard-character quadratic test from 2611.00429. — [Lavi, 2611.00198v1, Sections 2 and 6](https://hexagonmath.org/pdf/2611.00198v1).

### Inferences

The inequality and equality clause must be distinguished. A strict violation per G>per A settles the whole listed proposition negatively. A non-block-diagonal equality example also settles it negatively only if k≥2 and all diagonal blocks are positive definite. No such example was obtained.

The previous bounded experiments were read before this phase, rather than repeated: 4,523 general k=2 starts, 350 k=3 starts, and 8,313 rank-three order-seven Chollet starts found no witness. Their results, implementations and limitations are recorded in `../Open Hexagon witness attacks/counterexamples/permanent_counterexample_attack.md`. The observed ratio 192/13 is not a global bound. This phase used only deterministic exact arithmetic for one existing seed.

The Drury violation has the wrong permutation support for a direct relabelling into Marcus. Its q_n is the sum over permutations in which n lies in a two-cycle. This set omits the identity and is not a subgroup. Even after adding all permutations fixing n, the resulting set is not closed: (n i)(n j) is a three-cycle for i≠j. Any subgroup containing all transpositions (n j) is the entire symmetric group. Thus no same-index subgroup identification turns q_n into the Marcus block sum while retaining the missing long-cycle terms. This rules out that particular direct transfer; it does not rule out a more elaborate enlargement.

### Gaps

- The full PDF of 2611.00429 was not successfully retrieved in this phase; only its primary abstract and the pertinent comparison in 2611.00198 were used. No unstated theorem from it is assumed.
- The restricted correlation theorem of 2610.00727 supplies no arbitrary-PSD Gaussian association principle. Such an extension was not proved.
- The exact q_n violations are not Marcus violations. No valid enlargement isolating q_n without additional positive contributions was found.

## What tensor or Gaussian identity would make a genuine transfer possible?

### Takeaway

Marcus is a specific subgroup test on fully decomposable tensors. A negative Rayleigh direction of a Schur-power matrix is insufficient: its coefficients and the off-block Gram structure must also be realizable in this much narrower test.

### Cited Findings

- The subgroup/character formulation of Lieb dominance and the distinction between that formulation and POT are stated in [Wanless, Section 1](https://arxiv.org/html/2202.01867v1).
- The polynomial Gaussian/Fock identity expressing Gram permanents as norms of products of linear forms is used explicitly in [Lavi, 2611.00198v1, Section 2](https://hexagonmath.org/pdf/2611.00198v1).

### Inferences

**Exact wreath-subgroup identity.** Set N=mk, index the coordinates by (i,a), and let

\[
W=S_k\wr S_m\leq S_N,
\qquad |W|=(k!)^m m!.
\]

Expanding per G first over permutations of the m blocks, then over the internal k-coordinate permutations, gives exactly

\[
\operatorname{per}G
=\sum_{\sigma\in W}\prod_{r=1}^{N}A_{r,\sigma(r)}.
\tag{1}
\]

There is no extra multiplicity: each block-preserving permutation has one block permutation and one internal permutation for each source block.

Write A as the Gram matrix of vectors v_1,…,v_N and put ξ=v_1⊗⋯⊗v_N. For an acting permutation group K, let P_K be its orthogonal averaging projection. With either consistent inner-product convention, summing inverses gives

\[
\operatorname{per}A=N!\|P_{S_N}\xi\|^2,
\qquad
\operatorname{per}G=|W|\|P_W\xi\|^2.
\tag{2}
\]

Consequently the required operator test is

\[
\langle \xi,(N!P_{S_N}-|W|P_W)\xi\rangle\geq0
\quad\text{for every fully decomposable }\xi.
\tag{3}
\]

The operator is negative on the W-invariant subspace perpendicular to the fully symmetric subspace. This does **not** disprove (3), because a generic vector in that subspace is entangled. The distinction is already essential in the proved m=k=2 case: with W preserving the two pairs, take η=1122+2211 in the tensor-word basis of (C²)^{⊗4}. Then η−P_{S_4}η is a nonzero W-invariant vector orthogonal to the symmetric subspace, so the operator in (3) acts on it by −8. Lieb's two-block result still holds for all decomposable inputs. Therefore an arbitrary negative eigendirection cannot be substituted for ξ.

**Exact Fock reformulation.** Use the inner product linear in the first entry with

\[
\langle z^\alpha,z^\beta\rangle=\mathbf1_{\alpha=\beta}\alpha!.
\]

For a Gram vector v let ℓ_v(z)=∑_a v_a z_a, so that permanent expansion and Gaussian pairing give

\[
\left\langle\prod_a\ell_{v_a},\prod_b\ell_{w_b}\right\rangle
=\operatorname{per}[\langle v_a,w_b\rangle].
\]

For each block put f_i=∏_{a=1}^kℓ_{v_{ia}}. Marcus becomes precisely

\[
\boxed{\quad
\|f_1\cdots f_m\|^2\geq
\operatorname{per}[\langle f_i,f_j\rangle]_{i,j=1}^{m},
\quad f_i\text{ a product of }k\text{ linear forms}.
\quad}
\tag{4}
\]

Equivalently, the left side is E∏_i|f_i(Z)|² for a standard complex Gaussian vector Z. Gaussian positivity of individual norms does not by itself compare this moment with the permanent of their covariance matrix.

In two variables every homogeneous degree-k polynomial factors over C, so (4) is an exact alternative description of the rank-at-most-two subclass with arbitrary binary forms. In higher dimension, replacing the products of linear forms by arbitrary homogeneous polynomials enlarges the test class and needs justification.

**A valid, but still open, diagonal-sector transfer.** If B_1,…,B_k are PSD matrices of order m, reorder their direct sum into k slots per block. Then

\[
A_{ij}=\operatorname{diag}((B_1)_{ij},\ldots,(B_k)_{ij}),
\quad
G=B_1\circ\cdots\circ B_k,
\quad
\operatorname{per}A=\prod_{a=1}^k\operatorname{per}B_a.
\tag{5}
\]

For k=2 and B_2=conjugate(B_1), an exact Chollet counterexample would therefore give an exact Marcus counterexample, with positive definite diagonal 2-blocks whenever B_1 has positive diagonal. This transfer is valid; it does not supply the required Chollet witness.

### Gaps

- No construction sends the known entangled POT eigenvector into a fully decomposable ξ while preserving its negative gap and the required W test.
- A linear combination of Gram products cannot simply be declared one block Gram product. Its complete factorization is an additional algebraic constraint.
- No Gaussian inequality establishing (4) for arbitrary m,k and rank was proved. The known two-block theorem does not inductively reproduce the cross-block terms of the m-by-m permanent.

## Does an exact POT seed have the required off-block structure?

### Takeaway

There is a natural PSD block realization of the order-five POT counterexample's compound Gram matrix. Both permanents were computed exactly, and this realization has a very large **positive** Marcus gap. The direct coherent-polynomial replacement also fails a concrete factorization test.

### Cited Findings

- Tran Hoang Anh's rank-two POT example is H=vv*+uu*, with v=(1,1,1,1,1) and u=√2(i,−1,−i,1,0). It has per H=504, while C₂(H) has eigenvalue 512. The paper gives an eight-supported coefficient vector and the associated degree-(2,3) polynomial. — [Tran Hoang Anh, A simple counterexample to the permanent-on-top conjecture](https://arxiv.org/pdf/2101.03428).

### Inferences

**Canonical compound-to-block construction, with exact permanents.** Index ten blocks by the two-subsets I⊂[5]. Within block I, use the five vectors v_a⊗e_0 for a∈I and v_a⊗e_1 for a∉I, where e_0,e_1 are orthonormal and H is their original Gram matrix. This gives a PSD matrix A of order fifty in ten blocks of size five. The (I,J) block is, after its local coordinate orders are chosen, the direct sum of H[I,J] and H[Iᶜ,Jᶜ]. Hence

\[
G_{I,J}=\operatorname{per}H[I,J]\,
         \operatorname{per}H[I^c,J^c]
=C_2(H)_{I,J}.
\tag{6}
\]

This realizes precisely the compound Gram matrix with the offending POT eigenvalue, rather than merely a matrix of similar theme.

Each original vector occurs four times in sector 0 and six times in sector 1. The two sectors are orthogonal. Choosing the seed forms gives

\[
P(X,Y)=\prod_{a=1}^{5}\ell_{v_a}(X,Y)=X^5-4XY^4,
\qquad
\operatorname{per}A=\|P^4\|^2\|P^6\|^2,
\]

and the terms have distinct monomials, so

\[
\|P^s\|^2=
\sum_{t=0}^{s}\binom{s}{t}^{\!2}16^t(5s-4t)!(4t)!.
\tag{7}
\]

The deterministic checker `verify_marcus_seed.py` uses subset dynamic programming entirely in Gaussian integers for the permanents and integer factorial sums for (7). It returned:

```text
per H                         = 504
per(|H|²)                     = 32504
(per H)²                      = 254016
per G                         = 6093571311104768088211456
per A                         = 300234870661451654104770904416005653396035993600000000
per A - per G                 = 300234870661451654104770904409912082084931225511788544
```

The checker also verifies the C₂(H) eigenvalue 512 exactly. With the convention H_ij=1+2z_i conjugate(z_j), it is the conjugate of the coefficient vector below that is the eigenvector; this convention choice does not change any eigenvalue or permanent. The full permanent in (7), rather than 504 raised to the number of blocks, is the essential cost of this embedding. Thus 512>504 does not yield the required permanent comparison.

**Specific factorization obstruction.** In the unordered-pair order, the reported coefficient vector has

\[
x_{12}=-1+i,\quad x_{13}=0,\quad x_{14}=1+i,\quad x_{15}=-2i,
\]
\[
x_{23}=-1-i,\quad x_{24}=0,\quad x_{25}=2,
\quad x_{34}=1-i,\quad x_{35}=2i,\quad x_{45}=-2.
\]

Its squared norm is 24. The associated polynomial, in two independent copies of the binary variables, factors as

\[
\Psi=16\sqrt2\left(X_1^2Y_2^3
-2X_1Y_1X_2Y_2^2+Y_1^2X_2^2Y_2\right)
=16\sqrt2\,Y_2(X_1Y_2-Y_1X_2)^2.
\tag{8}
\]

The quadratic X₁Y₂−Y₁X₂ is irreducible over C: its symmetric coefficient matrix has rank four, whereas a product of two linear forms has rank at most two. Unique factorization therefore shows that Ψ is not a product of five linear forms. An invertible linear change of variables cannot change this conclusion. It cannot simply be inserted as a block polynomial in (4).

There is also a direct obstruction to the most basic product-polarization ansatz on the displayed coefficient vector. If x_ij+c were z_i z_j for scalars z_i, it would satisfy

\[
(x_{12}+c)(x_{34}+c)=(x_{13}+c)(x_{24}+c).
\]

In fact the left side minus the right side equals 2i for every c. Multiplying x by any nonzero scalar changes this obstruction to 2i times its square. Conjugating gives the conjugate obstruction. Thus adding a trivial constant coefficient vector does not repair this particular coefficient vector. This calculation does not classify every possible representation modulo a kernel or every enlarged construction.

Run completed successfully with:

```powershell
& 'C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe' 'research_notes/Hexagon additive matrix constructions/verify_marcus_seed.py'
```

There is no pending process or solver session from this phase.

The root agent subsequently reran `verify_marcus_seed.py` successfully and reproduced per H=504, per(|H|²)=32504 and the positive canonical-embedding gap. This was a rerun of the same checker, not an independently implemented verification.

### Gaps

- These positive-gap calculations exclude only the specified canonical seed embedding. They do not exclude other block constructions, other seeds, higher orders, or the full conjecture.
- The factorization obstruction is exact for (8) and the displayed affine coefficient line. It is not a universal theorem preventing all POT-to-Marcus embeddings.
- No PSD matrix with per G>per A was found. No non-block-diagonal equality example satisfying positive definite diagonal blocks was found. No unrestricted proof was found. The full requested result remains unresolved.

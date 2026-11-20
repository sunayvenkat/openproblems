# Marcus–de Oliveira: mixed determinants and an exact compound-facet bridge

15 November 2026. **Unresolved.** No full counterexample or general proof was obtained. This round read the exact target, inspected the pertinent Hexagon primary theorem, reused a known rational quaternion unitary, proved a quantitative sufficient transfer from its compound facet to the scalar hull, and ran one bounded deterministic fit plus the subsequently authorized1,200-case exact scalar-hull grid. Neither produced a counterexample. No process/session is pending.

## What is the exact target, and which earlier results must not be relabelled as its solution?

### Takeaway

The catalogue asks for the original scalar convex-hull assertion for arbitrary complex normal matrices. The known failure of simultaneous compound-marginal realization is a stronger, different statement and does not settle it.

### Cited Findings

- The exact [pinned task source](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/staged/historical-open-20261023/statements/Statements.lean) defines MarcusDeOliveira for every positive order n and complex matrices A,B satisfying AA*=A*A and BB*=B*B. Complete eigenvalue lists are specified by characteristic-polynomial factorization, including multiplicities. The conclusion is

  \[
  \det(A+B)\in\operatorname{conv}_{\mathbb R}
  \left\{\prod_i(a_i+b_{\sigma(i)}):\sigma\in S_n\right\}.
  \]

  The [live catalogue card](https://conjectures.io/problems/fulloldproblemscatalog-marcusdeoliveira-conjecture) is also recorded in the local `../Open Hexagon witness attacks/live-catalog.json` with status null and zero attempts. Direct page retrieval failed in this phase; the pinned mathematical definition was successfully fetched.
- The 2025 primary survey attributes the conjecture to Marcus1973 and de Oliveira1982 and still describes the unrestricted question as open. It records the n≤3 theorem and several specialized positive cases. — [Bebiano–da Providência, Revisiting the Marcus–de Oliveira Conjecture](https://www.mdpi.com/2227-7390/13/5/711).
- Drury's 1992 paper disproves a proposed convex representation of unitary compounds, rather than the original scalar conjecture. — [A counterexample to a question of Merikoski and Virtanen on the compounds of unitary matrices](https://doi.org/10.1016/0024-3795(92)90296-M). The precise compound-facet mechanism is reproduced in [Homadi's2017 thesis, Section3.1](https://etd.auburn.edu/bitstream/handle/10415/5587/My%20thesis.pdf?sequence=2).
- Kovačec's1999 primary abstract explicitly distinguishes its failed extension of a bilinear-form assertion from the still-open general normal-matrix problem. — [The Marcus-de Oliveira conjecture, bilinear forms, and cones](https://doi.org/10.1016/S0024-3795(97)10004-0).
- Holden's13September2026 primary working report gives signed order-four identities and a sharp real-orthogonal obstruction bound, explicitly leaving the final scalar-hull step on positive-obstruction branches unproved. Its rational quaternion example has squared coordinates(1,16,16,16)/49 and obstruction79/2401. — [A fourteen-term identity and a sharp orthogonal obstruction bound, Sections7–8 and abstract](https://github.com/ajt60gaibb/OpenProblemsInNLA/blob/main/references/holden-mi05-2026-09-13/report.tex). It is a partial working report, not a full resolution or independently refereed theorem used to settle MOC here.

### Inferences

After diagonalizing A and B separately, it suffices to consider

\[
D_U(a,b)=\det(D_a+UD_bU^*),\qquad
z_\sigma(a,b)=\prod_i(a_i+b_{\sigma(i)}),
\]

with U unitary. A finite strict separation

\[
\operatorname{Re}(\zeta D_U(a,b))>
\max_{\sigma}\operatorname{Re}(\zeta z_\sigma(a,b))
\tag{1}
\]

would disprove the full listed target. No assumption that A+B is normal is needed.

For diagonal D_a, Cauchy–Binet gives the exact exterior expansion

\[
D_U(a,b)=
\sum_{\substack{I,J\subseteq[n]\\|I|=|J|}}
\left(\prod_{i\notin I}a_i\right)
\left(\prod_{j\in J}b_j\right)|\det U[I,J]|^2.
\tag{2}
\]

A single probability distribution on permutations reproducing every minor square in(2) would prove hull containment simultaneously for all a,b. Its failure says that arbitrary real linear functionals of the compound data may separate. Equation(1) permits only the much more restricted functionals arising from the eigenvalue products. The missing bridge is exactly this restriction.

A workspace scan found earlier catalogue triage but no dedicated normal-matrix search script or recorded optimization to repeat. The one optimization below therefore targeted the specific rational compound obstruction and used no random seeds or scan over unitary matrices.

**Known-status distinction for the chosen seed.** None of the checked primary sources proves the scalar conjecture for every real orthogonal4-by-4 relative U and arbitrary complex spectra. The September2026 report explicitly leaves the positive-obstruction branch containing(5) unresolved; its sharp orthogonal bound is about the stronger common-weight obstruction, not scalar hull containment. Kovačec's1999 affirmative result for the prominent Drury similarity is in the A-Hermitian, B-normal setting, rather than arbitrary complex a,b. Orthogonality of the relative U does not make the normal matrices A,B Hermitian or scalar multiples of unitaries. The particular U(5) is also not a Householder reflection, since it is not Hermitian. Thus the finite direct check below was not justified by treating a solved orthogonal subclass as a fresh open target; its status was explicitly checked.

### Gaps

- The publisher's full1992 Drury PDF was inaccessible. The exact representative used below was reconstructed and checked directly, rather than accepted from a transcription of a secondary matrix display.
- The bounded priority screen found no full original-conjecture resolution in the inspected sources. This is not a certification that the entire literature has been exhaustively searched.
- A false compound, quantum-Birkhoff, or stronger-region conjecture cannot be announced as a counterexample to this scalar hull.

## What does the actual Hexagon mixed-determinant theorem say here?

### Takeaway

The Hexagon theorem is an actual theorem about hyperbolicity cones on Hermitian inputs, with a determinant multiplier. On the normal-matrix specialization relevant here, the real-variable pullback already has its elementary n-by-n determinantal cone representation; the new spectrahedral representation does not supply the complex scalar-hull comparison.

### Cited Findings

- [Sra, Hexagon2611.00117v1, primary PDF](https://hexagonmath.org/pdf/2611.00117v1), equation1.1, uses

  \[
  \eta(A_1,\ldots,A_m)=
  \sum_{S_1\sqcup\cdots\sqcup S_m=[d]}
  \prod_j\det A_j[S_j].
  \]

  Theorem1.1 represents its Hermitian-input hyperbolicity cone by a pencil ∑_jΦ_j(A_j), with unital completely positive coefficient maps. Its determinant is η times a further hyperbolic multiplier; the theorem is not an identity equating that determinant with η alone.
- AppendixC of the same primary paper answers four Borcea–Brändén questions about symmetric stable polynomials and their Schur coefficients. Its first counterexample is g(z)=∏_{i=1}^5(z_i+5∑_{j≠i}z_j). It does not present a Marcus–de Oliveira counterexample. — [2611.00117v1, AppendixC, TheoremC.1](https://hexagonmath.org/pdf/2611.00117v1).
- The archive metadata also identifies [2611.00197v1](https://hexagonmath.org/2611.00197v1), a normalized coefficient inequality for stable polynomials, and [2610.00728v1](https://hexagonmath.org/2610.00728v1), a positivity result for a double mixed discriminant under decomposable curvature. Neither stated result asserts arbitrary complex normal-matrix hull containment. These two metadata matches were not substituted for a missing theorem.

### Inferences

For diagonal D_a and any matrix B, principal-minor expansion gives

\[
\eta(D_a,B)=\sum_I a_{I^c}\det B[I]=\det(D_a+B).
\tag{3}
\]

Thus the apparent mixed-determinant connection is exact, rather than thematic. But when real variables x_i,y_j parametrize the Hermitian matrices D_x and UD_yU*, the resulting polynomial already is

\[
p_U(x,y)=\det\!\left(\sum_i x_i e_ie_i^*
                         +\sum_j y_j u_ju_j^*\right).
\tag{4}
\]

Its hyperbolicity cone in the component containing(x=1,y=0) is just the preimage of the PSD cone under the displayed n-by-n pencil. A second, larger pencil representing the same cone does not compare p_U evaluated at arbitrary complex a,b with the permutation products. Complexifying the polynomial identity involving a multiplier also does not turn a Hermitian cone inclusion into that scalar comparison.

There is a particularly concrete reason not to recycle AppendixC's first counterexample. For each complex z, set

\[
A(z)=\operatorname{diag}(z_i),\qquad
B(z)=\operatorname{diag}\!\left(5\sum_{j\ne i}z_j\right).
\]

These two matrices are diagonal, hence normal and commuting, and det(A(z)+B(z))=g(z). It is exactly the identity-permutation vertex of their MOC hull. Therefore the stable-Schur failure of g coexists with trivial satisfaction of the original MOC in this realization. The two inequalities cannot be identified.

### Gaps

- No universal implication from Theorem1.1 to(1) was derived.
- No claim is made that the unrelated coefficient or curvature results apply outside their stated hypotheses.
- The only concrete negative direction pursued below is the known compound-facet direction, and it still needs an eigenvalue-payoff realization.

## Can the compound obstruction be converted into one exact scalar separation?

### Takeaway

The transfer can be quantified completely: a specified uniform approximation error below79/2657 would certify a real counterexample. The bounded fit stayed far from that threshold and gave no scalar separation. The construction, signed coefficients and Möbius normalization are all checked exactly.

### Cited Findings

- The compound polytope and its non-coordinate facet are the subject of [Drury1992](https://doi.org/10.1016/0024-3795(92)90296-M); the concrete facet display used as a starting point is in [Homadi, Section3.1, equations3.6–3.9](https://etd.auburn.edu/bitstream/handle/10415/5587/My%20thesis.pdf?sequence=2).
- The elementary identity det(D_a+UD_bU*)=det((a_i+b_j)U_ij)/det U is also stated in the [2025 primary survey, Introduction](https://www.mdpi.com/2227-7390/13/5/711).

### Inferences

**Exact rational unitary.** Use

\[
U=\frac17\begin{pmatrix}
1&4&4&4\\
-4&1&4&-4\\
-4&-4&1&4\\
-4&4&-4&1
\end{pmatrix}.
\tag{5}
\]

Its integer numerator M satisfies MMᵀ=49I and det M=2401, so U is real orthogonal with determinant1.

The unitary itself is **not new**: it is the right-quaternion factor R((1,4,4,4)/7) in the September2026 primary report cited above, and belongs to the existing Drury compound-obstruction family. Its exact rational representative is reused here to make the scalar transfer and finite checks reviewable.

In the two-subset order(12,13,14,34,24,23), let

\[
F=\begin{pmatrix}
0&0&0&1&0&0\\
1&0&0&1&1&0\\
0&0&-1&0&0&0\\
0&0&0&0&0&0\\
0&0&0&0&0&0\\
0&0&0&0&0&0
\end{pmatrix}.
\]

For a permutation σ let P₂(σ)_{I,J}=1_{σ(I)=J} and put t_σ=tr(P₂(σ)F). Direct enumeration gives min t_σ=−1, max t_σ=1, with13 vertices at1. In contrast,

\[
\operatorname{tr}(|\wedge^2U|^2F)=2559/2401>1.
\tag{6}
\]

This is an exact compound-polytope separation, not a MOC separation.

**Exact signed affine representation, including its norm.** For this fixed U put

\[
w_\sigma=\operatorname{sgn}(\sigma)
                  \prod_i U_{i,\sigma(i)}.
\tag{7}
\]

Expanding the determinant of the entrywise product Z∘U, where Z_ij=a_i+b_j, proves

\[
D_U(a,b)=\sum_\sigma w_\sigma z_\sigma(a,b),
\qquad\sum_\sigma w_\sigma=\det U=1.
\tag{8}
\]

All24 weights are specified by this table; permutations are in one-line notation and every numerator has denominator2401:

| Numerator | Permutations |
|---:|---|
|1|1234|
|16|1243,1324,1432,2134,3214,4231|
|64|1342,2431,3124,4213|
|−64|1423,2314,3241,4132|
|256|2143,2341,2413,3142,3412,3421,4123,4312,4321|

Thus the signed measure's variation norm is2913/2401, its negative mass is256/2401, and

\[
\sum_\sigma w_\sigma t_\sigma=2559/2401.
\]

Its compound marginals are also exact. Summing(7) over permutations satisfying σ(I)=J gives the complementary-minor cofactor expression

\[
\sum_{\sigma:\sigma(I)=J}w_\sigma
=(-1)^{\sum I+\sum J}\det U[I,J]\det U[I^c,J^c]
=|\det U[I,J]|^2,
\tag{9}
\]

where the last equality is Jacobi's identity for the orthogonal determinant-one matrix U. The checker verifies all70 pairs(I,J) of equally sized subsets, including empty and full subsets. Hence the signed affine representation controls both the vertices and the actual unitary value; no unproved probability distribution has been inserted.

**Sufficient eigenvalue-payoff fit.** Suppose a,b,ζ and real c satisfy

\[
\max_\sigma\left|
\operatorname{Re}(\zeta z_\sigma(a,b))-c-t_\sigma
\right|\le\varepsilon.
\tag{10}
\]

By(8) and the variation norm,

\[
\begin{aligned}
\operatorname{Re}(\zeta D_U)-
\max_\sigma\operatorname{Re}(\zeta z_\sigma)
&\ge\frac{158}{2401}
-\left(1+\frac{2913}{2401}\right)\varepsilon.
\end{aligned}
\]

Therefore ε<158/5314=79/2657 is a rigorous sufficient condition for a true scalar counterexample. Fitting24 values alone would not justify this implication without(8); that identity is part of the proof here.

**Möbius normalization preserves the exact problem.** Let f(z)=(pz+q)/(rz+s), with Δ=ps−qr≠0 and no pole on the relevant eigenvalues. Define

\[
a_i'=f(a_i),\qquad b_j'=-f(-b_j).
\]

Then

\[
a_i'+b_j'=\frac{\Delta(a_i+b_j)}{(ra_i+s)(s-rb_j)}.
\]

Every vertex product is multiplied by the same nonzero factor

\[
K=\frac{\Delta^n}{\prod_i(ra_i+s)\prod_j(s-rb_j)}.
\tag{11}
\]

The entrywise determinant identity in(8) shows that D_U is multiplied by this same K, so the real convex-hull membership is unchanged. This transformation also preserves normality: A'=f(A) and B'=−f(−B) retain their unitary diagonalizations. It leaves the relative unitary U unchanged. For generic distinct a₁,a₂,−b₁ a Möbius map sends them to0,1,−1, yielding

\[
a=(0,1,x,y),\qquad b=(1,u,v,w).
\tag{12}
\]

This is a valid normalization for the bounded fit. The no-pole and distinctness qualifications must be retained; the finite computation is not a proof covering its limiting exceptions.

**Bounded computation and exact verification.** `fit_normal_facet.py` used the fixed U(5), parametrization(12), a complex separating factor ζ, a real offset c, and six explicitly listed deterministic seeds. It fitted(10) by least squares, with an analytic Jacobian checked against central differences. It did not scan U, orders, or random starts. Five fits reached the3,000-evaluation cap. The optimization portion took2.55seconds; the full launched command returned exit0 in3.97seconds, without a session handle. Its best observed uniform residual, including intermediate iterates, was0.3957482707, far above79/2657≈0.02973. The associated observed scalar separation was−0.2368550550. No numerical candidate called for rational reconstruction. `normal_facet_fit.json` records the seeds, outcomes and parameters; none is claimed globally optimal.

The separate standard-library checker `verify_normal_facet.py` uses exact rational complex arithmetic. It verified orthogonality, determinant1, all70 signed minor marginals, the facet value, the variation norm and threshold. On two explicit rational complex spectrum pairs it directly formed the normal matrix Udiag(b)U*, checked normality, evaluated det(A+B), and compared it with(8). It also checked all24 transformed vertices and the directly evaluated determinant against the common Möbius factor(11). All checks passed; `normal_facet_exact.json` records them. This is direct finite arithmetic checking, not a full original-conjecture proof or an independently implemented checker.

**Authorized direct scalar-hull grid.** After the facet fit, the root authorized exactly the following additional finite check at the same known U:

\[
\mathcal G=\{-1,i,-i,1+i,2-i\},\quad
a=(0,1,x,y),\ x\ne y\in\mathcal G,\quad
b=(1,u,v,w),\ u,v,w\in\mathcal G\text{ pairwise distinct}.
\]

There are20 choices of(x,y) and60 choices of(u,v,w), giving1,200 pairs; both spectra are pairwise distinct. `check_normal_grid.py` computes all24 Gaussian-integer vertex products and the actual determinant from the exact identity(8), forms their real planar convex hull with integer cross products, and checks its supporting inequalities by exact rational comparisons. This tests the original scalar hull, not the compound-facet approximation. A positive case would additionally require direct rational matrix-determinant/normality checking and an exact separating functional; there was no such case.

All1,200 determinant values were **strictly inside** their actual hulls: zero exterior cases and zero boundary cases. The hulls had4–9 vertices. For the outward supporting normals d, the largest value across the grid of

\[
\frac{d\cdot D_U-\max_\sigma d\cdot z_\sigma}{\|d\|_1}
\]

was exactly−4/49. `normal_grid_checks.json` records the full finite scope and hull-size counts. The grid portion took0.066seconds; the process, which first reruns the exact facet checker by import, returned exit0 in0.50seconds. It returned no session handle. This finite grid establishes nothing about untested spectra, other relative unitaries or the full conjecture.

The root agent subsequently reran `verify_normal_facet.py` and `check_normal_grid.py` successfully. The70 marginal checks, two direct determinant/Möbius cases, and all1,200 hull checks passed again, with normalized grid gap−4/49. These were reruns of the same implementations, **not independent checkers**.

Commands used:

```powershell
& 'C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe' 'research_notes/Hexagon cyclic product covers/fit_normal_facet.py'
& 'C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe' 'research_notes/Hexagon cyclic product covers/verify_normal_facet.py'
& 'C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe' 'research_notes/Hexagon cyclic product covers/check_normal_grid.py'
```

### Gaps

- The fixed-unitary fit found neither(10) at the sufficient threshold nor any positive direct separation. The authorized finite scalar grid likewise found no counterexample. Neither proves a counterexample impossible.
- No argument establishes the scalar hull for all U and all spectra, and no exact separating witness was found.
- The Hexagon framework was checked at its actual hypotheses; it does not close the missing scalar payoff bridge. This round does not satisfy the user's full-solution requirement.
- There are no pending processes or solver/session handles. No further fitting or new target was started after this bounded comparison.

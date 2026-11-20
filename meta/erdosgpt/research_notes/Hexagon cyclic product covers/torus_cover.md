# Cyclic product covers for Erdős 1192

Checked 15 November 2026. **No complete listed problem was resolved.** The all-order energy requirement is manageable for several new curves; full coverage is still missing. All computations below are exact symbolic calculations, not small-field coverage experiments. No computation remains running.

## 1. What exact finite construction would solve the listed problem, and which Hexagon method applies?

### Takeaway

For every order r, one needs full r-fold product bases in cyclic groups of order comparable to q^r, with r-fold multiplicative energy O_r(q^r). A bounded union of the curves below has the correct energy. Neither their separate energy bounds nor generic dominance establishes the required full coverage.

### Cited Findings

- The live [1192 target](https://conjectures.io/problems/erdos1192-erdos-1192) asks for **every r≥2**, an eventual integer basis with the cumulative squared ordered representation function O_r(x). It remains open; the pinned statement has source hash `deb84e4a73cad6e9d9b6f934a99d436ba2a0ba545694e0d16cca0f266636f5a8`.
- The audited [finite-to-integer reduction](../../../../erdos-1192-thin-additive-bases/notes/erdos1192-finite-reduction.tex) reduces this to uniformly bounded-energy full finite cyclic bases at comparable scales. Characteristic-two multiplicative groups are cyclic of order 2^(mr)−1, so the additive-group exponent-two objection does not apply. Suitable m in a fixed congruence class have bounded successive scale ratios.
- Bose–Chowla's polynomial argument gives r-Sidon sets `log(θ+Fq)` when θ has degree r; multiplication by a fixed unit, inversion, and group automorphisms preserve energy. See [Nathanson's proof, Theorem 1](https://www.theoryofnumbers.com/melnathanson/pdfs/nath2022-198.pdf).
- The actual Hexagon framework is trace/norm elimination followed by character counting. In [2611.00246v1, Proposition 5](https://hexagonmath.org/pdf/2611.00246v1), a quadratic norm-fibre count becomes a divisor convolution; Proposition 3 and Lemmas 7–8 convert reciprocal trace conditions to Kloosterman sums. Theorem 1 proves uniform convergence of a **second** factorial moment. It does not prove all factorial moments, nor any full additive or multiplicative basis theorem. This distinction is explicit in its final status paragraph.
- The earlier [Welch paper, 2610.00472v1, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2610.00472v1) likewise replaces a finite-field existence question by exact trace conditions and then a Kloosterman count. Its theorem concerns a particular binary power function, not 1192.

### Inferences

**An elementary all-order curve energy bound.** Let θ have degree r over Fq, with monic minimal polynomial `M(T)=T^r+…+m0`, and let a∈Fq*. Put

`C_a={t(θ+at):t∈Fq*}`.

This parameterization is injective because equality at two parameters makes `(t−s)θ` a base-field element. Every product has at most 2r! ordered r-representations, hence

`E_r(C_a) ≤ 2r!(q−1)^r`.

Proof: for an input tuple write P=∏t_i and `H(T)=P∏(T+at_i)`. If a second tuple, product Q, has the same value at θ, then its polynomial is `H−(P−Q)M`. Comparing constant terms gives

`(P−Q)[a^r(P+Q)−m0]=0`.

Thus Q has at most two possible values. Each determines the entire degree-r polynomial, and therefore at most r! ordered tuples. This proof is characteristic-independent. A bounded union of such curves, Bose lines, their inverses and multiplicative translates has energy O_r(q^r), by the Fourier L^(2r) triangle inequality. This is a proof of the energy assertion only.

The full scalar subgroup cannot simply be added: its energy is `(q−1)^(2r−1)`, larger than the permitted scale for r≥2.

### Gaps

- No full all-order product cover was found. The Hexagon norm/trace method gives a concrete language for testing coverage, but none of its cited theorems supplies the missing uniform cover.
- The order-two result is already known (Ruzsa, *A just basis*, 1990). A proof at r=3 alone would still leave the listed universal target unresolved.

## 2. Do the cubic and characteristic-two quadratic charts provide complementary covers?

### Takeaway

The proposed cubic is correct. In characteristic two a genuinely separated degree-two chart also exists. Its actual Artin–Schreier obstruction is not automatically linear in a scalar translate. The final exact calculation, including the norm-divisor residuals, found no complementary relation among all 252 translated mixed quadratic charts.

### Cited Findings

- The identities and the correct cubic Berlekamp invariant were checked in [torus_symbolic.py](torus_symbolic.py); results are in [torus_symbolic.json](torus_symbolic.json). The parent reran this same implementation successfully; this is not an independent implementation.
- The 18 original quadratic pole checks and nine inverse-overlap checks are in [f8_quadratic_classes.py](f8_quadratic_classes.py), [its exact data](f8_quadratic_classes.json), [f8_inverse_classes.py](f8_inverse_classes.py), and [its exact data](f8_inverse_classes.json). The parent reran these same implementations and separately reviewed the local valuation argument.
- The extended calculations are [f8_translate_relations.py](f8_translate_relations.py), [126-chart data](f8_translate_relations.json), [f8_full_mixed_relations.py](f8_full_mixed_relations.py), and [252-chart data](f8_full_mixed_relations.json).
- The final local-kernel/global-norm computation is [f8_global_norm_relations.py](f8_global_norm_relations.py), with [all local kernels and negative dual certificates](f8_global_norm_relations.json). It executed successfully in under two seconds; no process remains active.
- The finite-field point-count consequence used below is the [Lang–Weil estimate](https://kskedlaya.org/weil-cohom/chapter-8.html), Theorems 8.1.1 and 8.1.3; the original publication is [Lang–Weil, 1954](https://doi.org/10.2307/2372655).

### Inferences

**Verified cubic.** At r=3 write

`M(T)=T³+m2T²+m1T+m0`, `z=z0+z1θ+z2θ²`, `A=z1/z2`, `B=z0/z2`,

`K=z2(B−m1−A²+m2A)`, `L=z2(B(m2−A)−m0)`.

For a≠0 and z2≠0, a representation

`z=C_a(λ)(θ+x)/(θ+y)`, λ≠0,

is equivalent to a **nonzero** base-field root u of

`u³−Au²+(B−aK)u+aL=0`.

Indeed `λ=u/a`, `y=λ/z2−A+m2`, and `x=A−u+K/λ`. Comparing the θ² and θ coefficients gives these formulas, and the constant coefficient is exactly the cubic. The condition “nonzero” matters when L=0.

In characteristic two, for `F=u³+A u²+C u+D`, put Q=AC+D. When Q≠0 its Berlekamp invariant is

`Ber(F)=(A³D+ACD+C³+D²)/Q²`.

It is AS-equivalent to `1+(A²+C)³/Q²`. Trace one forces the cubic to have exactly one Fq-root; trace zero allows either three roots or no root. A quadratic cover realizing **this same AS class** would complement the cubic root cover, but an arbitrary rational parametrization of that cover is insufficient: its three torus factors must remain separated low-energy curves.

**Verified quadratic.** Put R(t)=θ+t. In characteristic two,

`z=R(t)²R(x)/R(y)`

reduces to

`a y²+b y+c=0`,

where

`U=z1+m2(1+z2)`, `V=z0+m1(1+z2)`,

`a=z1z2`, `b=Uz1+Vz2+z0`, `c=UV+m0(1+z2)`.

Then `x=U+z2y` and `t²=V+z1y`; squaring is bijective on Fq. When ab≠0 the criterion is `Tr(ac/b²)=0`. If b=0,a≠0, the pure-square equation is always soluble. If a=0,b≠0 it is linear. If a=b=0, it is soluble exactly when c=0. Other repeated-line charts also have a coordinate-hyperplane condition from solving for y; this must not be discarded.

Choose `M=T³+T+1` and q=2^m with 3∤m. For target scaling z↦vz, v∈Fq*, set

`B1=z0+z2`, `B2=z1²+z2²+z0z2`, `C1=z1+z2`, `C2=z1(z0+z2)`.

The obstruction is

`a(v²C2+vC1+1)/(vB2+B1)²`.

When B2≠0 its trace has the form

`Tr(c0+d0/(v+e0))`,

where `e0=B1/B2`, `c0=aC2/B2²`, and

`d0=(aC1+sqrt(a N0))/B2²`, `N0=C2B1²+C1B1B2+B2²`.

This reciprocal dependence explains why a fixed F2-linear collection of v does not automatically provide an odd trace relation. No assertion about arbitrary base-field scalar translates is needed for the certified results below.

**The finite F8 line configuration.** Modulo Fq shifts there are three Bose lines, represented by θ, θ², θ²+θ. Two numerator lines (with repetition) and one denominator line give 18 quadratic charts. Their AS poles are distinct absolutely irreducible quadrics. Every single leading residue is nonsquare. Inverting z gives 18 additional charts; exactly nine pole overlaps occur, with nonsquare combined leading residues as well. Therefore all 36 AS classes are geometrically independent. A boundary `h²+h` with valuation −2 would have square leading residue, proving the assertion. Lang–Weil then gives generic targets with all 36 obstructions of trace one for sufficiently large suitable q. This excludes these mixed charts as a full-cover mechanism; it does not exclude unmixed triple products.

Multipliers H=F8* extend the 18 charts to 126. They occupy all 49 divisors

`b=ℓ(adj(z))+L(z)`,

where ℓ,L range over the seven nonzero F2-linear forms, and

`adj(z)=(z0²+z1²+z1z2+z2², z0z1+z2², z0z2+z1²+z2²)`.

Each divisor has two or three charts. Every odd selected subset at a pole has nonsquare leading residue. Some even pairs have square leading residue, so the 126 classes are **not claimed independent**.

The exact group calculation finds no identity

`sum_i f_i = (g/b)²+g/b+c`, `deg g≤2`, `c∈F2`,

with `#i + c·(m mod2)` odd, for either parity of m. This degree-limited check exhausts local trivializations at a pole: all leading quadrics ℓ(adj(z)) are linearly equivalent to `z0z1+z2²`; their polar radical k satisfies G(k)≠0. Thus b=G+L has at most one singular point and its irreducible surface is normal. Its associated graded coordinate ring is the domain F2[z]/G. A square root of a degree≤4 residue is integral, hence regular on the normal surface, and has filtered degree≤2. Subtracting AS(g/b), any surviving simple pole prevents a global AS boundary; if no pole survives, the remaining degree-zero rational function is constant. Consequently every global relation among the 126 charts has even size and constant zero. The all-trace-one assignment is compatible, so this enlarged mixed family still misses generic targets for sufficiently large q. This is a construction-family result, not a resolution of 1192.

**The completed 252-chart norm audit.** Adding inverse-target charts gives 252 charts over the same 49 quadratic poles. For nine of the original inverse charts the apparent Norm² denominator cancels; for the other nine it does not. The earlier one-pole constant-only ansatz therefore did not suffice. The final calculation keeps the norm residuals explicitly.

Write N=Norm(z), a homogeneous squarefree cubic, and each chart at pole b as `f_j=N_j/(N²b²)`, deg N_j≤10. For every pole, the exact program computes the entire F2 kernel of

`sum_j c_j N_j + g_b²+g_b N b = Q_b b²`,

with deg g_b≤5 and deg Q_b≤6. It obtained 1113 local kernel-basis vectors over 49 poles and verified each polynomial identity. The global system is

`sum_b Q_b + H²+HN+c0 N²=0`, `deg H≤3`,

with the complement condition `sum_j c_j+(m mod2)c0=1`. The two 85-row systems, one for each parity of m, both have **no** solution. Each negative answer has a saved linear functional F on degree≤6 polynomials satisfying

`F(Q_local)=parity(selected charts)`, `F(H²+HN)=0`, `F(N²)=m mod2`.

These equalities are checked on every saved local basis vector and every H monomial. Thus the negative finite-system conclusion has explicit dual certificates.

The degree bounds also capture every global AS relation, for the following reasons. If a group sum is locally AS-trivial at b, its order-two leading coefficient is a square in the divisor field. Since N is a unit there, normality of the b-surface gives a polynomial lift g_b of the square root of the numerator residue. The associated graded domain bounds deg g_b≤5. Subtracting AS(g_b/(Nb)) removes that b-pole; divisibility by b² is a polynomial identity, and the remaining Q_b has degree≤6. After all b-poles are removed, a hypothetical global AS correction has no poles outside N. Each geometric linear factor of squarefree N has pole order at most one in that correction, because its AS value has pole order at most two. Hence the correction is H/N. Degree≤6 of the residual numerator forces deg H≤3: otherwise its square dominates at generic infinity. All these statements descend to F2. If an AS relation is only geometrically trivial, Frobenius changes its square root by zero or one; subtracting a constant in F4 gives an F2 rational correction and one constant c0∈F2, already included above.

Consequently the 252 chart classes have only even, constant-zero relations; the simultaneous trace-one assignment is compatible. By the regular AS-cover and Lang–Weil argument, these mixed charts miss generic targets for sufficiently large suitable q. They are not claimed independent. The family exclusion includes global H=F8* translates, but no arbitrary larger multiplier family.

To spell out the finite-set scope, let A be H times the three original Bose lines. It is the union of the 21 affine Fq-lines `u+Fq v` with u,v∈F8 independent over F2. Since H is a group, all independent numerator/denominator H multipliers reduce to one global target translate. The 252 charts therefore cover the mixed products `A²/A` and `A/A²`. The unmixed sets A³ and A^−3 are outside this exclusion.

### Gaps

- No separated low-energy realization of the cubic's sign quotient was obtained.
- The 126/252 statements concern **mixed signs**. Neither treats the unmixed products `A³` or `A^−3`, so neither proves noncoverage of the entire six-line or H-translated union. In particular, a solution of 1192 has not been disproved.
- The special loci z2=0, L=0, Q=0 and coordinate hyperplanes require actual representations, even if a generic complementary cover is later found. Pure-square quadratic poles are already soluble when their leading coefficient is nonzero; other degeneracies remain to be handled explicitly.

## 3. Does the Frobenius-exponent construction extend to every order?

### Takeaway

The energy survives all orders, but the proposed exponent pattern does not automatically produce an AS-only tower. Already one natural order-four example has a genuinely cubic intermediate inverse equation.

### Cited Findings

- The order-four coefficient identities and specialization below are checked in [torus_symbolic.py](torus_symbolic.py) and [its output](torus_symbolic.json). The parent reran the same implementation successfully.
- The all-order quantifier remains explicit in the [live statement](https://conjectures.io/problems/erdos1192-erdos-1192). The characteristic-two norm and quadratic methods in the cited [Hexagon Melas paper](https://hexagonmath.org/pdf/2611.00246v1) supply no theorem removing the odd-degree stage below.

### Inferences

For r=4 take θ with irreducible polynomial `T⁴+T+1` over F2 and q=2^m, m odd. The polynomial has no F2-root and is not divisible by the only irreducible quadratic, so it is irreducible; it remains irreducible over these Fq.

The proposed exponents `(4,2,1,−1)` give three numerator lines and one inverse line. Since θ⁴=θ+1, the fourth-power line equals the θ-line after a parameter shift. Write the product of the two θ-line factors as `θ²+sθ+p`, and the third numerator factor as `θ²+u`. For target `z=z0+z1θ+z2θ²+z3θ³` and denominator parameter y, coefficient comparison gives

`s=A=z2+yz3`, `p+u=B=z1+yz2`,

`us=C=z0+z3+yz1+1`, `up=D=z3+yz0+1`.

For A≠0, eliminating u and p yields

`C²+ABC+A²D=0`.

This is generically a cubic in y. Specializing `z0=z3=1,z2=0,z1=t` gives exactly

`y³+t y+1=0`.

This specialized cubic is irreducible over F2(t): the rational map `t=y²+1/y` has degree three. Its leading coefficient is one under the specialization, so any positive-y-degree factorization of the generic cubic would retain its factor degrees and specialize to a factorization, a contradiction. Hence the generic inverse map contains a degree-three field extension. It cannot be an AS-only tower, whose finite degrees would be powers of two. A further quadratic is still needed to split the two θ-line parameters.

### Gaps

- This refutes an automatic 2-group argument for this particular generator and exponent chart. It is not a nonexistence theorem for all order-four curve constructions, let alone 1192.
- A complete path still requires an all-order, correlated family of separated covers, or an altogether different uniform finite basis construction. Generic rationality, low energy, bounded families of unrelated covers, and a solution only at order three do not meet the target.
- The norm-residual calculation is finished and should not be repeated as an unexecuted next step. The outstanding mathematical requirements are coverage by any remaining unmixed charts or another correlated separated cover, followed by an actual mechanism for every order r. This round launches no further family or target.

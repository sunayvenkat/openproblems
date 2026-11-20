# Higher-order finite curve bases for Erdős1192

15 November 2026. **No complete listed problem was resolved.** The valid finite-to-integer energy gluing in `erdos1192-finite-reduction.tex` was retained. This round produced an explicit generic cubic inverse chart and an exact obstruction to its most direct complementary quadratic chart. No complete generic covering construction, in order3 or all orders, was obtained. No numerical prime-coverage sweep or further target search was run.

## What finite construction would actually complete the target?

### Takeaway

The missing input is full coverage with uniformly bounded energy, for every order. Energy estimates alone are sufficient once such a family exists; compatibility between scales is not an extra gluing requirement.

### Cited Findings

* The [live1192 target](https://conjectures.io/problems/erdos1192-erdos-1192) remains open and asks for **every `r>=2`** a basis of order `r` whose ordered representation function satisfies `sum_(n<=x) f_r(n)^2=O_r(x)`. Source hash: `deb84e4a73cad6e9d9b6f934a99d436ba2a0ba545694e0d16cca0f266636f5a8`.
* [Ruzsa, A just basis, 1990](https://doi.org/10.1007/BF01302934), settles order2. Its finite construction selects a suitable quadratic-character prime class; it does not establish all orders. The local finite reduction and root/NT audit already record its exact scope.
* `erdos1192-finite-reduction.tex` proves that uniform cyclic bases at all sufficiently large dyadic scales, with `E_r(B_q)=O_r(q)`, suffice. Its finite-field lemma transfers full bases in `F_p^r` with energy `O_r(p^r)` to the required cyclic scales. A positive-density Chebotarev prime class is also sufficient once prime distribution in that class provides bounded multiplicative gaps; one need not use every large prime.

### Inferences

For `gamma_r(t)=(t,t^2,...,t^r)`, `p>r`, Newton identities give `E_r(gamma_r(F_p))<=r!p^r`. A bounded union of invertible linear images has the same required order of energy, by the finite-group Fourier `L^(2r)` triangle inequality already proved in the reduction. The unresolved requirement is `rC_p=F_p^r`.

The energy condition permits more than linear images of the moment curve. If `f:F_p->F_p^r` is a polynomial parametrization of bounded degree `D<p` and every nonzero linear combination of its coordinates is nonconstant, the additive-character Weil bound gives

\[
E_r(f(F_p))\le [1+(D-1)^{2r}]p^r.
\]

Indeed, use the parametrized multiplicity measure, whose Fourier transform is `p` at zero and at most `(D-1)sqrt(p)` elsewhere, and then use pointwise indicator domination before convolution. Thus nondegenerate bounded-degree polynomial curves are admissible energy components even if they are not `B_r` sets in the strongest pointwise sense.

The closest directly read Hexagon framework is [2610.00472v1](https://hexagonmath.org/abs/2610.00472v1), [PDF](https://hexagonmath.org/pdf/2610.00472v1). Its Theorems1.1--1.2 derive an exact trace criterion and count its solutions using a Kloosterman sum, then apply Weil's bound to prove positivity for every parameter in its specified range. This supplies a concrete character-counting method, not an1192 covering theorem: its actual conclusion concerns the characteristic2 Welch function. The nonzero-frequency estimate above is a separate standard consequence of the [primary Weil bound](https://doi.org/10.1073/pnas.34.5.204), the same analytic input used there. No Hexagon theorem read here supplies the missing separated quotient parametrization.

Local Hexagon PDF: `hexagon-welch-trace.pdf`, SHA-256 `b2015039b86e4b57d37db4cff6f62fa90755c98f35ca24d409431a5528f40652`.

### Gaps

No all-order full finite basis was constructed. A third-order chart, a positive proportion of covered targets, a bound with a prime-dependent energy constant, or finitely many tested primes would not complete1192.

## Can fixed scalar weights or exceptional-axis arguments settle coverage?

### Takeaway

There is an all-order obstruction to an **all-large-prime claim for a fixed rational scalar-weight family**, but it is not an obstruction to1192. It permits other prime classes, prime-dependent weights and general linear images. Moreover, an axis of missing targets can be repaired cheaply.

### Cited Findings

The existing local experiment studies fixed scalar dilations of `gamma_3`, including weights from `±1,...,±4`; its finite outputs are recorded in `erdos1192-curves-results.json`. NT independently derived the order3 scalar-axis obstruction in `additive.md`. The argument below extends that particular all-prime obstruction to every fixed order, without numerical coverage tests.

### Inferences: fixed-weight axis obstruction, exact scope

Fix `r>=2` and a finite set of nonzero rational weights `W`. For primes avoiding their denominators, put

\[
C_p=\bigcup_{w\in W}w\gamma_r(\mathbf F_p).
\]

For every weight tuple `(w_1,...,w_r)`, consider representations of `(0,...,0,z)`, `z!=0`:

\[
\sum_iw_it_i^j=0\ (1\le j<r),\qquad
\sum_iw_it_i^r=z.
\]

All `r` parameters must be distinct and nonzero. To see this, group equal nonzero parameters and combine their weights, discarding groups with zero combined weight. If at most `r-1` distinct nonzero groups remain, their first `s` moment equations form an invertible Vandermonde matrix and force every combined weight to vanish. Their `r`th moment would then also vanish.

On the open locus with distinct nonzero parameters and nonzero `r`th moment, the Jacobian of the first `r-1` equations has rank `r-1`. Homogeneity therefore leaves finitely many projective directions. Normalize `t_r=1`. Their coordinates and nonzero `r`th moments are algebraic numbers in a fixed finite extension. Enlarge its Galois closure by adjoining an `r`th root of every such moment and all `r`th roots of unity. After excluding finitely many bad reduction primes, at every prime splitting completely in this fixed number field, every attainable nonzero `z` on the axis is an `r`th power in `F_p`. Such primes have `r|(p-1)`, so a non-`r`th-power `z` exists. Chebotarev supplies infinitely many such primes.

This proves failure on infinitely many primes for that **fixed rational scalar family**. It does not prove failure on a suitable positive-density good prime class, and it says nothing of the required strength about arbitrary invertible linear images. In particular it must not be presented as nonexistence of finite bases or as a solution of1192.

### Inferences: axis holes are inexpensive to repair

Let `b=ceil(p^(1/r))` and, inside the one-dimensional axis, take the digit set

\[
D_p=\{d b^j:0\le d<b,\ 0\le j<r\}\pmod p.
\]

Its `r`-fold sum covers `F_p`, `|D_p|=O_r(p^(1/r))`, and the crude exact bound

\[
E_r(D_p)\le |D_p|^{2r-1}=O_r(p^{2-1/r})=O_r(p^r)
\]

is sufficient. Thus missing only the axis is not a serious obstruction. Similarly, at order3 the surface `y=x^2` is covered by one point `gamma_3(x)` and two points of an axis2-basis of size `O(sqrt(p))`; that patch has `E_3=O(p^(5/2))`. The analogous exceptional surface for the cubic chart below is also handled by one curve point and two axis-basis points.

### Gaps

The unresolved issue is **generic/off-axis** coverage. Adding finitely many generic curves can leave a positive fraction of targets uncovered; the axis argument neither proves nor repairs that issue. No constant-size family with correlated generic inverse obstructions covering all Frobenius classes was established.

## Does the explicit cubic chart admit a complementary quadratic chart?

### Takeaway

A valid generic cubic root-action chart exists using three individually admissible moment curves. Its sign quotient is the natural complementary cover suggested by the `S_3` subgroup argument. The ordinary signed quadratic chart, and the exact triangular cubic-curve class computed below, cannot realize that sign quotient. Broader rationality and separated-parametrization questions remain uncertified.

### Cited Findings and exact verification

The derivations below are recorded in `higher_curve_symbolic.py` and the exact output `higher_curve_symbolic.json`. The script verifies the expansion, the signed-pair pole value, the degree and squarefree checks, and the triangular-class coefficient identities. Root reran this same script successfully; that is a repeat run of the same implementation, not an independent second implementation.

### Inferences: a genuine generic cubic inverse chart

For `lambda!=0`, put

\[
g_\lambda(t)=\left(t,\lambda t^2,\frac{1+3\lambda^2}{4}t^3\right).
\]

When `1+3lambda^2!=0`, this is an invertible linear image of `gamma_3`. Consider

\[
(x,y,z)=\gamma_3(u)-\gamma_3(v)+g_\lambda(t).
\]

Set `A=x-t`, `B=y-lambda t^2`, and `C=z-(1+3lambda^2)t^3/4`. A signed pair obeys

\[
A^4+3B^2-4AC=0.
\]

For `A!=0`, this condition is also sufficient, because

\[
u=\frac{B+A^2}{2A},\qquad v=\frac{B-A^2}{2A}.
\]

The quartic term cancels, giving the exact inverse equation

\[
3(\lambda^2-1)x t^3
+6(x^2-\lambda y)t^2
+4(z-x^3)t+x^4-4xz+3y^2=0.
\]

Choose `lambda=2`, so `g(t)=(t,2t^2,13t^3/4)`, excluding characteristics2,3,13. This is a generic degree3 cover. Treating `z` as an independent variable, its cubic is `P(t)+4z(t-x)` with

\[
P(x)=3(2x^2-y)^2.
\]

Thus over `Q(x,y)` the numerator and denominator are coprime and the rational function has degree3, proving generic irreducibility of the inverse cubic. Off `x(2x^2-y)=0`, a root also avoids the signed-pair pole `t=x`, so it really gives a three-point representation.

Its discriminant is `-9 H(x,y,z)`, where

\[
\begin{aligned}
H={}&451x^{10}-1184x^8y-3592x^7z+3938x^6y^2
+6112x^5yz-5088x^4y^3+4784x^4z^2\\
&-11224x^3y^2z+5643x^2y^4-3200x^2yz^2
+5664xy^3z+256xz^3-2304y^5-256y^2z^2.
\end{aligned}
\]

The primitive discriminant has gcd1 with its `z` derivative, so it is squarefree. Its ordinary total degree is10 and its degree in `z` is3. In particular it is not a square in `Q(x,y,z)`; the generic cubic has Galois group `S_3`.

For every unramified cubic over a finite field, its Frobenius fixes either a root or a point of its sign quotient: a rootless irreducible cubic has even3-cycle Frobenius and square discriminant. Therefore, a valid separated three-curve parametrization of **this same discriminant double-cover** could complement the cubic chart on the generic locus. No such parametrization was obtained.

### Inferences: an exact restricted complementary-chart exclusion

Keep the first two curves `gamma_3` and `-gamma_3`. Normalize the first coordinate of a third triangular cubic curve to obtain

\[
g(t)=(t,bt+ct^2,dt+et^2+ft^3),\qquad cf\ne0.
\]

The quartic and cubic coefficients of its signed-pair inverse equation are

\[
1+3c^2-4f,\qquad (4f-4)x+6bc-4e.
\]

They vanish identically in the targets precisely when

\[
f=1,\qquad c=\pm1,\qquad e=3bc/2.
\]

In this exact class the inverse is generically quadratic, and its discriminant has ordinary total degree at most6. An invertible linear target-coordinate change retains that degree bound. It cannot represent the sign quotient of the `lambda=2` cubic: the latter's squarefree discriminant has degree10, so its square class cannot equal that of a polynomial of degree at most6 in the same rational function field. This excludes only that direct complementary-chart class, not nontriangular linear images, higher-degree curves, rational curves, or nonlinear changes of target variables accompanied by a genuinely separated realization.

### Gaps: geometry and final scope

No birational type of the full discriminant double-cover was certified. The discriminant is weighted homogeneous of degree10 in weights `(x,y,z)=(1,2,3)`; assigning its square root weight5 places the projective equation in weights `(1,2,3,5)`, whose sum is11. This does **not** justify calling it a K3 surface. At `x=1`, its cubic Weierstrass equation in `z` has coefficient degrees at most2,3,5 in `y`, consistent with a rational elliptic-surface route. Rationality alone would still not supply additive separation into three low-energy individual curves.

The only new concrete generic construction retained from this round is the cubic root-action chart above. Its complementary quotient remains unrepresented. The broader Galois-cover idea, including complementary resolvents in order4 and higher orders, remains a framework with a substantial unsolved additive-separation step. Neither the fixed-weight prime obstruction nor the restricted quadratic-chart exclusion completes1192. The full user's goal remains unresolved, and no further target is started in this round.

## Subsequent check: a quartic has a rational complementary cover

**Still no solution of1192.** This check concerns order3 only. Its rational complementary map has not been expressed as three separate admissible summands.

Work over a finite field of characteristic greater than5. The three scalar moment curves with weights `1,2,-3` give, for a target `(x,y,z)` with `x!=0`, the inverse equation

\[
F(d)=-12d^4+8xd^3+12x^2d^2+x^4-36xz+27y^2=0.
\]

This equivalence has no hidden quadratic condition. Put

\[
v=\frac{y-2d^2/3-2dx/3+x^2/3}{2x},\qquad
u=v+d,\qquad w=v+(d-x)/3.
\]

Then `u+2v-3w=x`, `u^2+2v^2-3w^2=y`, and `36x(u^3+2v^3-3w^3-z)=F(d)`. Also

\[
F'(d)=-24d(d-x)(2d+x)
\]

and

\[
\operatorname{disc}_d F=-8957952
(x^4-36xz+27y^2)(x^4-16xz+12y^2)(x^4-4xz+3y^2).
\]

Let `E=x^4-36xz+27y^2`, fix a nonsquare `nu`, and put

\[
R_\nu(t)=-3\frac{(\nu t^2-10x^2/9)^2(\nu t^2-x^2/9)}{\nu t^2}.
\]

**Exact auxiliary covering statement.** For every `E` in the field, either `F` has a field root, or `E=R_nu(t)` for some nonzero field element `t`.

Here is a proof valid for every such field, beyond the finite checks. Write `L=2x/3`. The monic quartic `-F/12` has elementary symmetric coefficients `e1=L`, `e2=-9L^2/4`, `e3=0`, `e4=-E/12`. A rootless `F` is squarefree: every derivative root is already a field element. Its Frobenius therefore has cycle type `(4)` or `(2,2)`. Either type exchanges a two-element set of roots with its complementary pair. If their respective sums are `L/2+h` and `L/2-h`, then `h^q=-h`, where the field has order `q`.

One cannot have `h=0`: the identities `e2=-9L^2/4` and `e3=0` would give `0=-5L^3/4`. Thus `h=sqrt(nu)*t` for a nonzero field element `t`. Solving for the two pair-products gives

\[
B=h^2-5L^2/2,\qquad
p_1=B(2h+L)/(4h),\qquad p_2=B(2h-L)/(4h).
\]

Consequently `E=-12p1*p2=R_nu(t)`, as claimed. Conversely, the displayed pair-products directly verify the polynomial factorization; no assumption about the roots' sizes or distribution is used.

The exact checker `tasks/erdos1192-quartic-complement.py` verifies the reconstruction, factorization, discriminant, and all nine permutations of four objects having no fixed point. At `x=1` it separately checks the two image sets for22 primes from7 through97, covering1050 field targets. These are checks of this auxiliary statement, not checks of the missing additive realization.

**The substantive gap:** `R_nu` parametrizes a complementary cover of the target space. It is a function of the target coordinate `x` and a new parameter, while recovering `z` also uses `y^2/x`. No three one-dimensional sets of summands whose sums realize this chart, with third energy `O(p^3)`, have been constructed. Treating a rational three-variable map as an additive sum of three one-variable maps would be an unsupported step. Even such an order3 construction would leave the all-orders requirement.

### A rejected refinement of the earlier homogeneous cubic family

For the earlier `g_lambda` inverse cubic, set `x=1`. Its finite critical-point polynomial, after dividing by3, is

\[
2(\lambda^2-1)t^3+(5-3\lambda^2-2\lambda y)t^2+(4\lambda y-4)t+1-y^2.
\]

For any fixed `lambda` with `lambda^2!=1`, it is irreducible over `k(y)` even when the constant field `k` is algebraically closed, in characteristic zero or greater than3. A rational root is integral over `k[y]`, hence a polynomial; comparing degrees bounds its degree by1. A constant root is excluded by the `-y^2` term. Write a possible root as `a+b*y`. The cubic coefficient in `y` forces `b=lambda/(lambda^2-1)`; when `lambda=0` there is immediately a contradiction. For nonzero `lambda`, the quadratic coefficient then forces

\[
a=-\frac{3\lambda^2-1}{2\lambda^2(\lambda^2-1)}.
\]

The remaining linear coefficient is `-(lambda^2-1)/lambda^3`, which is nonzero. Symbolic substitution checked these identities. This rules out a rational critical-point section throughout that homogeneous family; it is not an exclusion of general rational curves or a nonexistence theorem for bases.

No independent review, originality claim, all-orders construction, or complete solution accompanies this update.

## Subsequent audit: the exact complement leaves triangular cubic curves

**The goal remains unresolved.** A fresh-context AI reviewer subsequently examined the universal complementary-cover proof, the homogeneous critical-point argument, and the following pole-divisor exclusion. No substantive mathematical defect was reported. The reviewer did not rerun the numerical checker. This is a same-model AI review, not a human expert review, formal verification, or originality audit.

Here is the exclusion with its precise scope. Work over an algebraically closed field `k` of characteristic zero and put `K=k(x,y)`. For fixed nonzero `nu`, the complementary equation above, solved for `z`, defines a degree-six rational function of its parameter. Over the algebraic closure of `K` its poles have orders **4 and2**: the pole at infinity comes from the fourth-power term, and the pole at zero from the nonzero inverse-square term. Multiplying the parameter by `sqrt(nu)` does not change those orders.

Consider three parametrizations

\[
\gamma_i(t)=(L_i(t),Q_i(t),P_i(t)),\qquad
\deg L_i=1,\quad\deg Q_i=2,\quad\deg P_i\le3.
\]

On the generic fiber `sum L_i=x`, `sum Q_i=y`, assume its projective closure `C` is a smooth conic. Write `D_infinity=C intersection {W=0}` for the geometric hyperplane section at infinity, of degree2 including multiplicity. The third sum `f=sum P_i` is regular on the affine fiber and satisfies

\[
(f)_\infty\le3D_\infty.
\]

If `D_infinity` consists of two distinct points, each pole has order at most3. If it is a doubled point, there is only one possible pole, of order at most6. Neither case gives the partition `(4,2)`. In particular, merely asserting an order-three bound without separating the doubled-point case would be too broad.

If `f` is nonconstant, embed `K(z)` into `K(C)` by `z -> f`; the extension has degree at most6. An embedding of the complementary extension `K(t)/K(z)`, of degree6, into it would force equality of degrees and hence an isomorphism of covers. The incompatible pole divisors prohibit that isomorphism. Constant `f` defines no such extension and cannot realize the chart either.

This excludes an **exact realization or function-field factorization of this particular complementary cover, as a `K(z)`-cover**, in the stated triangular cubic class. It does not exclude unrelated charts with larger finite-field images, arbitrary changes of the target coordinate, nontriangular linear images of the moment curve, higher-degree or rational curves, or nonalgebraic sets. In particular, image containment at selected primes is not the same as function-field containment.

### A source comparison that does not repair the energy requirement

The author-recorded finite-group constructions [L208](https://erdosproblems.ai/wiki/theory/additive_bases/L208_two_parabola_maximal_sidon) and [L209](https://erdosproblems.ai/wiki/theory/additive_bases/L209_singer_level_maximal_sidon) give cubic-root-size maximal Sidon sets. Neither is a1192 basis construction. In L208 one component is a full `p`-point parabola in a plane. Its third energy is at least `p^6/p^2=p^4`, by Cauchy--Schwarz on its triple sums. In L209 the Singer component similarly has size about `p` in a subgroup of size about `p^2`, giving the same lower order. Adding their negatives to turn a blocking triple into a three-sum cannot decrease energy. Thus these concrete finite-group covers do not meet the `O(p^3)` requirement; the Sidon condition on pair sums is insufficient.

No new full basis, integer counterexample, or all-orders construction was obtained in this audit.

## Multiplicative curve: the energy bound holds, but bounded translates cannot cover

15 November 2026. This resolves the previously untested proposal in `ROUND_STATE.md`. It is a construction-family exclusion, not a solution of1192. No originality or independent-review claim is made.

Fix r>=2, an odd prime p, and an element theta of degree r over F_p. Let M(T) be its monic minimal polynomial and put m0=M(0), which is nonzero. In the cyclic group K*=F_(p^r)* consider

\[
C=\{\lambda(\theta+\lambda):\lambda\in\mathbb F_p^*\}.
\]

**Representation bound.** Write a represented target uniquely as Z(theta), deg Z<r, and let P=product lambda_i. The polynomial F(T)=P product_i(T+lambda_i) has leading coefficient P and satisfies F(theta)=Z(theta). Hence

\[
F(T)=PM(T)+Z(T),\qquad P^2-m_0P-Z(0)=0.
\]

There are at most two possible P. For each, F/P determines the parameter multiset, giving at most 2r! ordered representations. Thus its r-product energy is at most 2r!(p-1)^r. The parametrization is injective because theta is not in F_p. The original C_a=lambda(theta+a lambda), a!=0, is just a^(-1)C under the substitution mu=a lambda.

**Uniform covering obstruction.** For each fixed r,L, all sufficiently large odd p have the following property: no union of at most L multiplicative translates beta_i C is an r-product basis of K*. The multipliers and theta may depend on p.

Let Gamma be the distinct r-fold products of the multipliers, so s=|Gamma|<=L^r. Let ell be constant-coefficient extraction in the basis 1,theta,...,theta^(r-1). Representing Z by r members of that union requires, for some gamma in Gamma, that

\[
D_\gamma(Z)=m_0^2+4\ell(\gamma^{-1}Z)
\]

be a square or zero in F_p. The linear forms ell(gamma^(-1) Z) are nonzero and pairwise distinct: multiplication by any nonzero field element is bijective, while ell is nonzero.

Choose W so that their values at W are nonzero and pairwise distinct. This avoids at most s(s+1)/2 proper hyperplanes, and is possible when p>s(s+1)/2. On the line Z=tW, the D_gamma are linear polynomials with distinct roots and the common nonzero square constant m0^2. For quadratic character chi extended by chi(0)=0, expand

\[
2^{-s}\sum_{t\in\mathbb F_p}\prod_{\gamma\in\Gamma}(1-\chi(D_\gamma(tW))).
\]

Every nonempty subproduct is squarefree. Weil's character-sum bound therefore shows that the number of t for which all D_gamma(tW) are nonsquares is at least

\[
\frac{p}{2^s}-\frac{s\sqrt p}{2}-s.
\]

The subtraction of s discards possible roots of the linear factors. This lower bound is positive for sufficiently large p depending only on s. Such a t is nonzero, since at t=0 all discriminants are m0^2. Consequently tW is a nonzero uncovered target. The named input is the standard multiplicative Weil bound, stated as Theorem5 in [Bayer--Meszaros--Ronyai--Szabo, Subgraphs of the projective norm graph](https://page.mi.fu-berlin.de/szabo/PDF/SubgraphsPNG.pdf), Appendix5.1.1, printed p.35.

This excludes even boundedly many arbitrary K*-translates of this curve, not merely scalar translates from F_p. It does not exclude unrelated curves or other low-energy constructions.

**Finite controls.** Direct ordered-product enumeration in K=F_p[T]/(T^3-nu), for p=7,13,19,31 and a chosen noncube nu, checked the product identity and the bound12. The observed maxima were9,12,12,12. For C union (-C), the quadratic-character test certified respectively98,338,1444,7688 uncovered targets; all were checked against complete triple-product images. Exact records are in `../../tasks/erdos1192-multiplicative-curve-check.json`. These controls support the algebra; the all-scale exclusion is the argument above, conditional only on the stated standard Weil theorem.

## Reciprocal moment curves: energy succeeds, the tested signed cover fails

Checked 15 November 2026. This is a restricted construction audit, not a solution of1192. No originality claim is made for the auxiliary energy argument.

For every fixed r>=2 and prime p>r, set

    C_r = {(t,t^2,...,t^(r-1),1/t): t in F_p^*} subset F_p^r.

Then E_r(C_r)<=2r!(p-1)^r. Newton's identities recover e_1,...,e_(r-1) from the first r-1 target coordinates. If the last coordinate z!=0, the identity e_(r-1)=z e_r determines e_r and the parameter multiset, giving at most r! ordered tuples. If z=0, necessarily e_(r-1)=0, and at most p-1 choices of nonzero e_r give at most r!(p-1) tuples per target. The total number of exceptional ordered tuples is at most (p-1)^(r-1): fixing r-1 nonzero parameters makes e_(r-1)=0 linear in the last parameter, with nonzero constant term equal to the product of those fixed parameters. Bound each squared fibre by its maximum times its size, separately in the two cases, to obtain the estimate. Unbounded exceptional fibres therefore do not invalidate this energy bound.

For r=3 and p>3 the exact formula is

    E_3(C_3) = (p-1)(7p^2 - 31p + 48 + 4 chi(-3)).

The exceptional targets have z=0,y=x^2. Their fibre sizes are (1+chi(-3))(p-1) at x=0, and p-chi(-3)-3 at each nonzero x. For the latter count, the affine conic u^2+uv+v^2-u-v=0 has p-chi(-3) points; delete the three points with some parameter zero. There are (p-1)(p-2) exceptional ordered tuples overall. Generic fibres have size6,3,1 according as their multiset has three, two, or one distinct parameters. The numbers of generic ordered tuples in the latter two categories are 3(p-1)(p-3) and p-1. Thus generic energy is (p-1)(6p^2-27p+40); adding exceptional squared fibres gives the formula.

Invertible linear images preserve energy. The Fourier L^(2r) triangle inequality shows that a fixed finite union of these curves, with the origin added if desired, retains E_r=O_r(p^r). Coverage is the missing obligation.

The first cubic trial was

    A_p = {0} union {(t,sigma*t^2,tau/t):t!=0, sigma,tau in {+1,-1}}.

It covers all targets at several small primes, including7,11,19,23,31,43,47,59,67,71. However, it does NOT cover every p=3 mod4: (1,0,2) is missed at p=79. Other exact missed targets are (0,1,0) at13, (1,28,0) at73, and (1,72,21) at199. Each witness was independently checked without FFT: inspect every ordered pair u,v in A_p and test target-u-v for membership. The79 case checks97969 pairs of the313-point set. A positive control enumerates all ordered triples at7 and confirms all343 targets occur.

Exploratory complete-image computations used the symmetry (x,y,z)->(s*x,s^2*y,z/s), s!=0, so the x=0 and x=1 planes suffice. The x=1 plane has94,96,220,1038 holes at997,1009,2003,4003, including68,60,196,944 with both other coordinates nonzero. These are finite observations, not an all-scale exclusion or a proof about every prime class.

Exact checker/results: `../../tasks/erdos1192-reciprocal-check.py` and `../../tasks/erdos1192-reciprocal-exact-check.json`. Seven complete energy censuses for r=2..5 pass. The cubic values at7,11,31 agree with the exact formula. Exploratory data: `../../tasks/erdos1192-reciprocal-curves.json`, `../../tasks/erdos1192-sign-reciprocal-normalized.json`, and `../../tasks/erdos1192-sign-reciprocal-large-normalized.json`. Small-field plane images at7 and13 were compared with FFT counts; the missed-target checker is a different exact implementation.

A six-curve variation (a,b) in {+1,-1} x {1,2,-2}, t->(t,a*t^2,b/t), covers the ten tested primes7,11,13,17,19,23,31,43,61,73. It has NOT been proved to cover an infinite prime class and was not checked at the larger primes above. This finite observation is not an accepted construction. Making holes disappear in small fields by enlarging a family is not a general covering proof.

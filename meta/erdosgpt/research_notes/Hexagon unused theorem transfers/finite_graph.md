# Unused finite-combinatorial theorem transfer: uniform Boolean sensitivity

15 November 2026. **No new complete solution of a still-open catalogue target was obtained.** The selected target is the genuinely uniform source20 sensitivity-versus-degree problem, rather than an accepted small-order Math30 problem. The Hexagon derivative recurrence supplies a precise starting framework, but its direct transfer degenerates at the relevant fully sensitive inputs. A separate topology route has a complete obstruction. All finite controls are terminal.

## 1. What is the exact selected target and what does the Hexagon theorem assert?

### Takeaway

The selected mathematical target asks for constants uniform over every finite Boolean function. The current Hexagon theorem bounds the number of relevant variables by a constant times \(2^d\); it does not assert a subquadratic sensitivity exponent.

### Cited Findings

- [Live source20](https://conjectures.io/problems/math30catalog-source20), retrieved 15 November 2026, is unsolved, with no complete attempts, and is titled “Uniform subquadratic sensitivity-versus-exact-real-degree upper bound.” Its pinned target is Math30.MatrixBoolean.Statement20.
- [The pinned source20 bundle](https://github.com/conjectures-io/conjectures-tasks/tree/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-math30catalog-source20-7f864f366a15119cd5ccf849-formalized) identifies a direct proposition, with source-type hash 98848fdf241eb10f5c9ca8576ca2084a32adb5e75a155ebbc1eb0c7bf9b22521. Its metadata does not expand the definition body.
- [Live source21](https://conjectures.io/problems/math30catalog-source21) is the distinct, also-unsolved uniform cubic block-sensitivity-versus-sensitivity problem. The [cited 2026 primary paper](https://eccc.weizmann.ac.il/report/2026/010/download) bounds block/brick counts, not the requested cubic block sensitivity.
- The relevant current source is [Pinho, Hexagon 2610.00694v3](https://hexagonmath.org/pdf/2610.00694v3), not its older v1. Version 3 claims \(R_4=22,R_5\le50,R_6\le109\) and \(r(f)<2.0417086280\,2^{\deg f}\), using derivative controls and Boolean completion. It is explicitly unrefereed and not formalized.
- [Hexagon 2610.00514v1](https://hexagonmath.org/pdf/2610.00514v1) proves the degree-three local-degree potential cap \(5/4\) and improves a relevant-variable constant. [Wellens's primary paper](https://arxiv.org/html/2005.00566v2) proves the uniform constant-factor bound \(\operatorname{bs}(f)\le\sqrt{2/3}\,\deg(f)^2+1\).

### Inferences

The natural mathematical source20 statement is

\[
 \exists C>0\;\exists\varepsilon>0\;
 \forall n\;\forall f:\{0,1\}^n\to\{0,1\},\qquad
 s(f)\le C\max(1,\deg_{\mathbb R} f)^{\,2-\varepsilon}.
\]

One can impose \(0<\varepsilon<1\) without loss by weakening the exponent. The maximum with one merely handles constants. Both constants must be independent of \(n\) and \(f\). A family with unbounded degree and sensitivity at least a fixed positive multiple of degree squared would refute the full assertion.

The different source21 statement is a uniform bound

\[
 \exists C>0\;\forall n,f,\qquad
 \operatorname{bs}(f)\le C\max(1,s(f))^3.
\]

These natural quantifiers are not presented as an extracted expansion of the patched Lean definitions. The live cards expose only the definition names. The task bundle and validator pins were inspected, but the local audit-patch bodies could not be recovered through the available public file paths. This formal-source limitation remains explicit.

The archive and earlier round-state notes were checked before selecting this route. No matrix, permanent, SRG151, C4 monotonicity, old sensitivity menu, or small-order accepted Math30 task was reopened. The balanced-coloring/9-word-code comparison supplies no order-uniform implication and was not pursued numerically.

### Gaps

- A full source20 proof needs an exponent gain, not a smaller constant multiplying either \(2^d\) or \(d^2\).
- Source20's expanded patched Lean body remains unavailable in this record; the exact natural mathematical formulation above is the scope pursued.
- No claim of correctness for every external finite certificate in the Hexagon paper is made. The transfer analysis below is valid even if its stated relevant-variable bound is accepted.

## 2. Does derivative control or integral Boolean completion yield the needed exponent?

### Takeaway

The target reduces exactly to a fully sensitive degree problem. At those inputs every coordinate controls every other coordinate's derivative, so the key new recurrence budget becomes a tautology. Integral Hamming-layer data also need not provide the missing joint Boolean lift.

### Cited Findings

- Sensitive-block compression and standard-form functions are used explicitly in [Wellens, Sections 3.3 and 4.1](https://arxiv.org/html/2005.00566v2).
- [Hexagon 2610.00694v3, Sections 2 and 5](https://hexagonmath.org/pdf/2610.00694v3) defines the derivative-control set \(H\), the outside set \(Y\), and the budget \(N\le2^d c+h+1-2c\lambda\).
- The finite exact controls are [boolean_completion_control.py](boolean_completion_control.py) and [its PASS output](boolean_completion_control.json). Only the prescribed pair \(n=10,d=4\) was tested in the layer relaxation; there was no parameter sweep.

### Inferences

**Exact full-sensitivity reduction.** Let \(f\) have \(b\) pairwise disjoint sensitive blocks at some input. Fix unused coordinates and identify all flips within each block with one new bit, complementing individual original coordinates as needed. The resulting Boolean function \(g\) on \(b\) bits has \(g(0)=0\), after output complementation if needed, and \(g(e_i)=1\) for every \(i\). Substitution and multilinear reduction cannot increase its real degree. Hence \(s(g)=b=\operatorname{bs}(g)\). Conversely any such \(g\) witnesses block sensitivity \(b\). Therefore source20 is equivalent, with the same exponent, to a uniform subquadratic block-sensitivity-versus-degree bound. This is a full-quantifier equivalence, not a reduction to one fixed degree.

**The four-vertex Boolean-square obstruction.** For any distinct \(i,j\), the standard-form square has values \(g(0)=0\), \(g(e_i)=g(e_j)=1\), and \(g(e_i+e_j)\in\{0,1\}\). The \(i\)-derivative at \(j=0\) is one, while at \(j=1\) it is \(g(e_i+e_j)-1\), either zero or minus one. Thus that derivative depends on \(j\). Every other coordinate lies in its control set:

\[
 H=[b]\setminus\{i\},\qquad h=b-1,\qquad Y=\varnothing.
\]

In the sign-cube notation of the Hexagon recurrence, \(\lambda=2^{d-1}p_i\), where \(p_i\) is the influence. Substituting \(h=b-1\) into its key outside-coordinate budget gives

\[
 b\le 2^d c+b-2c\lambda,
\]

which says only \(p_i\le1\). Consequently its new constant for relevant-variable count does not directly supply a pointwise sensitivity exponent. The strongest part of that proof optimizes a count maximizer with exponentially many relevant variables; this is different from the polynomial-size, maximum-sensitivity regime. This observation does not prove that every future derivative argument must fail.

**An exact integral layer control.** The single \(n=10,d=4\) relaxation finds

\[
 p(k)=k-\binom{k}{2}+\frac7{12}\binom{k}{3}-\frac16\binom{k}{4}.
\]

Its values on \(k=0,\ldots,10\) are

\[
 0,1,1,7/12,1/6,0,1/6,7/12,1,1,0.
\]

All values lie in \([0,1]\). Every prospective Hamming-layer count \(\binom{10}{k}p(k)\) is an integer:

\[
 0,10,45,70,35,0,35,70,45,10,0.
\]

The aggregate multilinear coefficient sums at degrees two, three and four are the integers \(-45,70,-35\), respectively. Thus neither univariate boundedness nor these integrality conditions discard this point. The script verifies those facts exactly with rational arithmetic after the numerical LP/MILP returns a proposed point. The source's stated known bound \(B_4\le9\), credited in [the older 00694v1](https://hexagonmath.org/pdf/2610.00694v1), would imply no actual degree-four Boolean lift on ten fully sensitive bits exists; that known exclusion was not independently re-proved by this control. The numerical solver's infeasibility output is not used as a proof.

**Necessary and sufficient Euler completion.** For a simplicial complex \(\Delta\), define

\[
 E_\Delta(x)=\sum_{\varnothing\ne F\in\Delta}(-1)^{|F|+1}x_F.
\]

It is Boolean exactly when every integer \(\chi(\Delta[S])\) is zero or one. Algebraically this is equivalent to \(E_\Delta^2=E_\Delta\) in the real quotient ring \(x_i^2=x_i\). In coefficient form, for every \(S\),

\[
 \sum_{\substack{A,B\in\Delta\setminus\{\varnothing\}\\A\cup B=S}}
 (-1)^{|A|+|B|}
 =(-1)^{|S|+1}\mathbf1_{\{S\in\Delta\}}.
\]

These equations are necessary and sufficient, including all nonfaces, because a multilinear polynomial vanishes on the Boolean cube exactly when every coefficient vanishes.

This is stronger than a parity condition on minimal nonfaces. For the complete one-skeleton on four vertices, every minimal nonface has odd size three, but \(E_\Delta(1,1,1,1)=-2\); the exact union-convolution residual is \(6x_1x_2x_3x_4\). The checker verifies this failure. It also verifies all 64 truth values and idempotence for the six-vertex projective-plane complex, giving an actual degree-three function fully sensitive on six bits. This is a control, not a new asymptotically quadratic family.

### Gaps

- The exact completion equations have not been bounded uniformly to give an exponent below two.
- General low-degree Boolean functions need not have Euler coefficients belonging to a simplicial complex. The Euler class is a restricted construction class, and no converse is asserted.
- The finite layer control verifies necessary statistics and their integrality; it does not independently certify the global \(B_4\le9\) theorem.

## 3. Can a tight projective-space family provide the missing full counterexample?

### Takeaway

The proposed transfer is valid, but the needed family cannot exist. A checked all-dimensional cup-product obstruction excludes every \(\mathbb F_2\)-tight triangulation of \(\mathbb RP^m\) for \(m\ge3\). It closes this method, not the open sensitivity target.

### Cited Findings

- The full conditional transfer and self-contained obstruction are in [topology_transfer.md](topology_transfer.md).
- [The primary tight-triangulation literature](https://arxiv.org/abs/1412.0412) uses homology injectivity for every induced subcomplex, not merely half-space intersections in one embedding.
- [Kühnel–Spreer's projective-space paper](https://arxiv.org/abs/2309.12728) distinguishes a tight polyhedral embedding of a triangulation of \(\mathbb RP^3\) from a tight triangulation itself. The former cannot supply all Boolean restrictions.
- The coordinator and two other researchers independently reviewed the two-graph, three-coloring and Alexander–Whitney argument. Their agreement is mathematical review, not a new formalization or an independent run of the finite control.

### Inferences

If the required tight triangulations existed, induced cohomology would be a homogeneous quotient of \(\mathbb F_2[t]/(t^{m+1})\), hence an initial-segment quotient. Its alternating sum of Betti numbers would be the integer zero or one. The Euler polynomial would therefore be Boolean with exact degree \(m+1\) and sensitivity equal to its vertex count. A quadratic vertex count in unbounded dimension would refute the entire uniform source20 claim, not source21.

However, a connected tight complex with one-dimensional \(H_1(-;\mathbb F_2)\) has complete one-skeleton. Missing triangle cycles represent the same nonzero homology class, so their parity on four vertices is even. Four missing triangles would give induced first Betti number three, impossible. Fixing a vertex consequently produces a triangle-free, induced-\(2K_2\)-free graph on the remaining vertices. That graph is three-colorable. The nonzero one-cocycle, represented by its edges and zero on edges at the fixed vertex, has identically zero Alexander–Whitney cube when vertices are ordered by those three colors. Thus \(\alpha^3=0\), contradicting the projective-space ring for \(m\ge3\).

This is a verified structural exclusion of the proposed all-degree family. A smooth tight Veronese embedding, a tight realization in lower codimension, a merely vertex-minimal triangulation, or global shade-map collapsibility does not evade the all-induced-subcomplex hypothesis.

The finite control command exited zero in approximately 7.25 seconds for the full process. It tested only the exact Euler examples and the prescribed \((n,d)=(10,4)\) layer-relaxation point; no solver or process remains. No further topology family, target or mathematical menu was started after this obstruction.

### Gaps

- Neither source20 nor source21 was solved or refuted.
- The retained results are a full-quantifier reduction, a direct-transfer obstruction, exact finite controls, and an excluded topology construction family.
- The original user's full breakthrough objective remains unachieved.

# Independent audit: the tight-projective-space Boolean route is excluded

15 November 2026. **The proposed topology-to-Boolean implication is correct, but its required projective-space family cannot exist. This does not resolve source20.** The proof below independently checks the missing-triangle, graph-coloring and cup-product steps. No solver or new construction search was launched.

## 1. What precisely would the conditional construction prove?

### Takeaway

Full induced-subcomplex homology injectivity makes the Euler polynomial Boolean for a real-projective-space cohomology ring. The sensitivity and exact degree computations are correct. An unbounded quadratic-size family would refute the full natural uniform bound, but no such family is assumed here.

### Cited Findings

- The checked [live source20 card](https://conjectures.io/problems/math30catalog-source20) remains open and exposes the target name Math30.MatrixBoolean.Statement20, with source type hash 98848fdf241eb10f5c9ca8576ca2084a32adb5e75a155ebbc1eb0c7bf9b22521. The page warns that an audit patch changes its source.
- The pinned [manifest](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-math30catalog-source20-7f864f366a15119cd5ccf849-formalized/manifest.json) and [source metadata](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-math30catalog-source20-7f864f366a15119cd5ccf849-formalized/source-metadata.json) were read through the GitHub connector. They classify a direct open proposition with no answer annotation and the same type hash. The [dependency record](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/versions/fc-v2-math30catalog-source20-7f864f366a15119cd5ccf849-formalized/task-version.json) identifies the Statement20 definition, but stores its identity rather than an expanded body. The patched Lean body was not recovered; no Lean build is claimed.
- The mathematical proposal and original proof are in [topology_transfer.md](topology_transfer.md). The natural target under review is a single pair of constants \(C,\varepsilon>0\), independent of dimension and function, satisfying
  \[
  s(f)\le C\max(1,\deg_{\mathbb R}f)^{\,2-\varepsilon}
  \]
  for every finite Boolean function. This review does not replace that uniform assertion by a separate constant at each degree.
- [Wellens, the primary cited source, Section 4](https://arxiv.org/html/2005.00566v2), distinguishes exact real degree from approximate degree and obtains a constant-factor quadratic bound. Its Lemma 4.3 permits quadratic coefficients \(-1\) and \(-2\) even for full-sensitive standard-form Boolean functions; this matters for the nonconverse in Section 3.

### Inferences

Assume a finite complex \(K\) has
\[
 H^*(K;\mathbb F_2)=\mathbb F_2[t]/(t^{d+1}),\qquad|t|=1,
\]
and every inclusion of a vertex-induced subcomplex \(K[W]\) is injective on homology over \(\mathbb F_2\), in every degree. For nonempty \(W\), \(H_0\)-injectivity makes \(K[W]\) connected. Field duality makes the cohomology restriction surjective, naturally as a graded ring homomorphism.

Its kernel is a homogeneous ideal of the one-generator truncated polynomial ring. The nonempty connected case has nonzero unit, so this kernel is \((t^r)\) for some \(1\le r\le d+1\), including the zero ideal when \(r=d+1\). Thus
\[
 H^*(K[W];\mathbb F_2)\cong\mathbb F_2[t]/(t^r).
\]
The **integer** Euler characteristic is the alternating sum of these field Betti numbers, hence is one for odd \(r\) and zero for even \(r\). No reduction modulo two is used in this conclusion.

Define
\[
 E_K(x)=\sum_{\varnothing\ne F\in K}(-1)^{|F|+1}\prod_{i\in F}x_i.
\]
At the indicator of \(W\), this equals \(\chi(K[W])\). At the empty indicator it is zero, and at each unit vector it is one. Therefore \(E_K\) is Boolean and has sensitivity \(n=|V(K)|\) at zero; ordinary sensitivity and block sensitivity are both exactly \(n\).

If \(K\) triangulates a \(d\)-manifold, its maximal face size is \(d+1\). A top face contributes a nonzero monomial, so the unique real multilinear representation has degree exactly \(d+1\). In particular no cancellation or smaller representing polynomial has been overlooked.

Consequently a family with unbounded \(d\) and \(n\ge c(d+1)^2\), \(c>0\) fixed, would satisfy
\[
 \frac{s(E_K)}{\max(1,\deg E_K)^{2-\varepsilon}}
 \ge c(d+1)^\varepsilon\longrightarrow\infty
\]
for every \(\varepsilon>0\). This really would negate the uniform natural target. It is only a conditional implication.

### Gaps

- The exact patched Lean definition remains opaque in the inspected public records. The mathematical audit uses the stated natural scope, not an asserted reconstruction of that body.
- No existence or quadratic vertex bound for an unbounded family is inferred. Section 2 rules out the proposed projective-space family already in dimension three.

## 2. Is the claimed \(\alpha^3=0\) obstruction valid?

### Takeaway

Yes. The proof actually needs only injectivity on induced \(H_0\) and \(H_1\), together with connectedness and one-dimensional \(H_1\). Every graph and Alexander–Whitney step checks, including outside vertices with no neighbors on the chosen five-cycle.

### Cited Findings

- The claimed obstruction is stated in [topology_transfer.md, Section 2](topology_transfer.md). The following is an independent verification of its complete argument.
- The accepted inputs are: \(K\) finite and connected; every \(K[W]\hookrightarrow K\) injective on \(H_0,H_1\) over \(\mathbb F_2\); and \(\dim H_1(K;\mathbb F_2)=1\). Full tightness implies these inputs, but a tight embedding in one chosen Euclidean space is not silently substituted for them.

### Inferences

**Step 1: the one-skeleton is complete.** Two nonadjacent vertices would induce two components, whose two-dimensional \(H_0\) cannot inject into the one-dimensional \(H_0(K)\).

Choose the nonzero class \(\alpha\in H^1(K;\mathbb F_2)\) and a representing one-cocycle \(a\). On a missing triangular face, the induced subcomplex is exactly a triangle boundary. Its nonzero one-cycle injects into \(H_1(K)\), so \(a\) evaluates to one there. On an actual triangular face it evaluates to zero. Write \(\mu_{ijk}\) for this missing-triangle indicator.

**Step 2: four missing triangles are impossible.** The sum of the four triangular boundaries on any four vertices is zero as a chain, so their four indicators have even sum. If all four triangles were missing, that induced complex would be the complete graph on four vertices with no two-faces. It has first Betti number \(6-4+1=3\), contradicting injectivity into one-dimensional \(H_1(K)\). Thus every four-set has zero or two missing triangles. Higher-dimensional faces cannot repair this particular induced graph, since a tetrahedron requires its triangular faces.

**Step 3: gauge at a distinguished vertex.** Fix \(v\). Add the coboundary of the zero-cochain with values \(a(vi)\) at \(i\ne v\), and zero at \(v\). The resulting cocycle, still called \(a\), satisfies \(a(vi)=0\), while
\[
 a(ij)=\mu_{vij}.
\]
Define \(G\) on the other vertices by \(ij\in E(G)\) exactly when \(a(ij)=1\). For every triple,
\[
 \mu_{ijk}=a(ij)+a(ik)+a(jk)\quad\text{in }\mathbb F_2.
 \tag{1}
\]

A triangle in \(G\) makes all four triangles on \(v,i,j,k\) missing, forbidden by Step 2. An induced \(2K_2\) on four other vertices also makes every triple have exactly one graph edge, so (1) makes all four triangular faces missing. Hence \(G\) is triangle-free and induced-\(2K_2\)-free.

**Step 4: \(G\) is three-colorable.** If it is bipartite, this is immediate. Otherwise choose a shortest odd cycle. It is induced and has length at least five. An induced cycle of length at least six contains an induced \(2K_2\), so the chosen cycle is \(C_5\).

Every outside vertex has at most two cycle neighbors: its neighbors must form an independent subset of \(C_5\). Exactly one neighbor is impossible, because the incident edge and the opposite cycle edge induce \(2K_2\). A two-neighbor set is a nonadjacent pair, hence equals the neighborhood of a unique cycle vertex. Make five classes from these pairs, including each cycle vertex in its own class.

Each class is independent because any two members share a cycle neighbor. Nonconsecutive classes also share a cycle neighbor, so edges between them would form triangles. Only consecutive classes may have edges. A vertex \(z\) with no cycle neighbor is isolated: if \(zw\) were an edge, \(w\) has at most two cycle neighbors; the remaining at least three cycle vertices contain a cycle edge, anticomplete to \(z,w\), producing \(2K_2\). Thus the graph is a subgraph of a \(C_5\) blow-up plus isolated vertices. A proper three-coloring follows.

**Step 5: the cup cube vanishes as a cochain.** Order \(v\) first, then the other vertices by their three proper color classes. The Alexander–Whitney product on any ordered tetrahedral face is
\[
 (a\smile a\smile a)(i_0i_1i_2i_3)
 =a(i_0i_1)a(i_1i_2)a(i_2i_3).
\]
If the face contains \(v\), the first factor is zero. Otherwise a nonzero product would require an edge between every consecutive pair. The color indices are nondecreasing in this order, and an edge forces strict increase. Four vertices would therefore need four colors, impossible. Thus this representative of \(\alpha^3\) is identically zero.

This proves \(\alpha^3=0\). For \(\mathbb RP^d\), its known ring has \(t^3\ne0\) for \(d\ge3\). The required all-induced-subcomplex tight triangulations are therefore impossible in every such dimension, including all proposed \(\mathbb RP^{2k}\) with \(k\ge2\).

### Gaps

- No gap was found in the implication under the explicitly accepted inputs.
- This is a family-exclusion theorem. Its historical priority is not established, and it is not presented as a new resolution of a catalogue problem.

## 3. Does excluding this family prove the Boolean conjecture?

### Takeaway

No. There is no converse from arbitrary low-degree, full-sensitive Boolean functions to Euler polynomials, and still less to tight projective-space complexes. The obstruction retires only this proposed counterexample family.

### Cited Findings

- [Wellens, Lemma 4.3](https://arxiv.org/html/2005.00566v2) explicitly allows quadratic coefficients \(-2\) in the real polynomial of a standard-form Boolean function. Euler face-indicator polynomials instead have each prescribed nonzero coefficient equal to its alternating face sign.
- [The source20 card](https://conjectures.io/problems/math30catalog-source20) asks for a uniform theorem on general Boolean functions, not a theorem restricted to this topological representation.

### Inferences

The two-bit XOR function already disproves the needed representation converse. It has full sensitivity at zero and unique multilinear representation
\[
 f(x,y)=x+y-2xy.
\]
An Euler polynomial on those two vertices has coefficient zero on \(xy\) if the edge is absent and coefficient \(-1\) if it is present; neither gives XOR. Its coefficient \(-2\) cannot be a single face indicator. Thus standard form and full sensitivity do not force the simplicial coefficient pattern.

No argument here turns a general Boolean function into an equivalent tight complex while preserving the degree/sensitivity ratio. The \(\alpha^3\) obstruction therefore supplies no upper bound for arbitrary \(s(f)\).

The remaining low-dimensional projective-plane example is also insufficient. A tight triangulation of \(\mathbb RP^2\) has a complete graph and, by the surface incidence identities and Euler characteristic one, exactly six vertices. Its Euler function has sensitivity six and degree three. Tensor powers of that one example have the fixed exponent \(\log_3 6<2\); they do not refute an assertion allowing some fixed positive \(\varepsilon\).

### Gaps

- Source20's full uniform bound remains unresolved here. No other topological family, arbitrary Boolean representation theorem or further search was introduced after the obstruction.
- The earlier 770 notes are complete separately in [number_theory.md](number_theory.md); their finite controls are not a full number-theory solution either.
- **The original full-solution objective remains unmet.** This audit is terminal and leaves no pending computation.

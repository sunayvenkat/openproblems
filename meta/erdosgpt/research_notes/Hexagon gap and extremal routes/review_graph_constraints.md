# Independent review of the odd-square graph constraints

**Verdict: the reviewed odd-\(k\) block algebra is valid. No full infinite obstruction or solution to Erdős85 follows.** The additional residual spectral interval below uses the actual codegree constraint and was independently confirmed by the coordinator. No new finite search or rerun was performed.

## Which hypotheses were accepted, and do they imply the block identities?

### Takeaway

For odd \(k\ge3\), the required structural facts follow directly from the radius-two count and parity. In particular, adjacent high–low pairs also have exactly one common neighbor, so the identity \(XC=J\) has no missing adjacency exception.

### Cited Findings

- The reviewed objects are [graph_monotonicity.md](graph_monotonicity.md) and [check_graph_monotonicity.py](check_graph_monotonicity.py). The graph target is eventual monotonicity, so a single finite drop is insufficient. — [live Erdős85](https://conjectures.io/problems/erdos85-erdos-85).
- The relevant Hexagon source is Giraudin2611.00091v1, Lemmas3–6, for a simple \(C_4\)-free graph of order \(k^2\) and minimum degree at least \(k\), \(k\) odd. The review below reconstructs the needed implications rather than assuming its stronger finite nonexistence conclusion at \(k=7\). — [primary paper](https://hexagonmath.org/pdf/2611.00091v1).

### Inferences

The accepted inputs are only: \(G\) is a finite simple undirected graph; \(|V(G)|=k^2\); \(k\ge3\) is odd; \(\delta(G)\ge k\); and every pair of distinct vertices has at most one common neighbor. The last property is exactly absence of a non-induced \(C_4\). There is no assumption of triangle-freeness, regularity, strong regularity, or a polarity completion.

For a vertex \(v\), its neighborhood induces a matching: two incident neighborhood edges would give two common neighbors for some pair. Writing \(T(v)=e(G[N(v)])\), the vertices at distance at most two number exactly
\[
1+\sum_{u\in N(v)}d(u)-2T(v)\le k^2.
\]
Endpoints outside the neighborhood cannot repeat, and each matched neighborhood endpoint was counted twice before the subtraction. Since \(2T(v)\le d(v)\), this bounds the maximum degree by \(k+1\). If \(d(v)=k+1\), the lower bound already equals \(k^2\); equality forces all its neighbors to have degree \(k\), its neighborhood matching to be perfect, and its distance-two ball to exhaust the graph.

Let \(H\) be the high vertices of degree \(k+1\), and \(L\) the low vertices of degree \(k\). The high set is independent. For high \(v\) and any other vertex \(w\), there is exactly one common neighbor: outside \(N(v)\) this follows from exhaustion at distance two; inside \(N(v)\) it is the unique matching partner. Thus the high–high and high–low common-neighbor counts are both exactly one.

Put \(h=|H|\), \(\ell=|L|=k^2-h\), write \(X\) for the \(H\times L\) incidence matrix, \(C\) for the adjacency matrix on \(L\), and \(b=X^{\mathsf T}\mathbf1_H\). Then
\[
XX^{\mathsf T}=kI_h+J_h,\qquad XC=J_{h\times\ell},
\]
\[
C\mathbf1=k\mathbf1-b,\quad Cb=h\mathbf1,\quad
\sum b=h(k+1),\quad \sum b^2=h(k+h).
\]
Here \(X\) has full row rank. These are exact integer identities.

### Gaps

- The hypotheses themselves do not provide a graph for any odd \(k\); all statements are conditional necessary conditions.
- The minimum-degree restriction and the codegree condition must both be retained. The identities alone are not a replacement for them.
- This review does not extend the finite SAT conclusion at \(k=7\) to unbounded \(k\).

## Are the parity bounds valid, and what additional codegree constraint survives?

### Takeaway

The nonconstant profile, irreducible quadratic factor, strict Cauchy bound, and full-adjacency cubic all check out. The unused-common-neighbor graph yields an additional exact residual spectral interval and proves that the low adjacency matrix has nullity precisely \(h-1\), but these conditions still do not exclude all admissible parameters.

### Cited Findings

- The original note states the moment identities, the local triangle bound, the quadratic factor, and the strict Cauchy restriction. Those claims were checked independently here. — [reviewed note, Section3](graph_monotonicity.md).
- The supplied all-odd-\(k\), \(h=1\) ordinary-adjacency model is explicitly not claimed to be \(C_4\)-free. It correctly demonstrates that a generic symmetric integer spectrum with the quadratic factor is not itself contradictory. — [same note, constant-profile and quotient discussion](graph_monotonicity.md).

### Inferences

**Parity and boundary checks.** The degree sum is \(k^3+h\), so \(h\) is odd and nonzero; otherwise the odd number \(k^3\) would be even. Consequently \(\ell\) is even. The case \(k=1\) is outside the stated structural claim and has no graph satisfying the minimum-degree hypothesis.

Each high neighbor of a low vertex \(x\) forces a triangle through \(x\), by the perfect matching in that high neighborhood. Distinct high neighbors have distinct low triangle partners, since a shared partner would create a \(C_4\). Thus
\[
b_x\le T(x)\le(k-1)/2.
\]
Together with \(\sum b_x(b_x-1)=h(h-1)\), this gives the stated
\[
h\le1+(k+1)(k-3)/2.
\]

If \(b=c\mathbf1\), then \(c>0\), \(c(k^2-h)=h(k+1)\), and \(h=c(k-c)\). Elimination gives \(k=c(c+1)\), impossible for odd \(k\). Hence \(\mathbf1,b\) are independent. Their invariant plane has matrix
\[
\begin{pmatrix}k&h\\-1&0\end{pmatrix},
\]
so \(q(t)=t^2-kt+h\) divides the integer characteristic polynomial of \(C\). Its roots are real, and its discriminant is \(k^2-4h\equiv5\pmod8\). It is therefore positive and nonsquare:
\[
h<k^2/4.
\]
Strict Cauchy–Schwarz, with strictness justified by nonconstant \(b\), gives
\[
h^2(k+1)^2<(k^2-h)h(k+h),
\qquad
h^2+(3k+1)h<k^3.
\]
For \(k=7\), \(h=1,3,5,7,9\) remain; there is no contradiction.

The three-dimensional invariant space for the full adjacency matrix, generated by the high indicator, low indicator, and low vector \(b\), has matrix
\[
\begin{pmatrix}
0&k+1&k+h\\
0&k&h\\
1&-1&0
\end{pmatrix}.
\]
Its characteristic polynomial is exactly
\[
P(t)=(t-k)(t^2-k)-h.
\]

**Additional consequence using codegree at most one.** On the low vertices define
\[
U=(k-1)I_\ell+J_\ell-X^{\mathsf T}X-C^2.
\]
The diagonal is zero. Every off-diagonal entry is one minus the corresponding full-graph codegree, so \(U\) is an actual simple nonnegative adjacency matrix. Direct substitution gives
\[
CU=UC,\qquad U\mathbf1=(k-1)\mathbf1-b,\qquad Ub=h\mathbf1-b.
\]
In particular \(U=C-I\) on \(\operatorname{span}\{\mathbf1,b\}\).

Write
\[
\lambda_\pm=\frac{k\pm\sqrt{k^2-4h}}2.
\]
The vector \(w=\mathbf1-b/\lambda_+\) is strictly positive, because \(b_x\le(k-1)/2<\lambda_+\). It satisfies
\[
Cw=\lambda_+w,\qquad Uw=(\lambda_+-1)w.
\]
For nonnegative matrices a strictly positive eigenvector identifies the spectral radius, without needing connectedness. Thus
\[
\rho(C)=\lambda_+,\qquad\rho(U)=\lambda_+-1.
\]

The space \(X^{\mathsf T}(\mathbf1_H^\perp)\) has dimension \(h-1\), is orthogonal to \(\mathbf1,b\), and is killed by \(C\). The remaining orthogonal invariant space is
\[
V=\ker X\cap\mathbf1^\perp,\qquad \dim V=k^2-2h-1.
\]
On this space \(U=(k-1)I-C^2\). Therefore every residual \(C\)-eigenvalue \(\theta\) obeys
\[
\boxed{\ \lambda_-\le\theta^2\le k+\lambda_+-2\ }.
\]
In particular, it is nonzero. The exact nullity of \(C\) is consequently \(h-1\).

Equivalently, for a monic integer residual polynomial \(R\),
\[
\chi_C(t)=t^{h-1}(t^2-kt+h)R(t),
\]
\[
\chi_G(t)=(t^2-k)^{h-1}\bigl((t-k)(t^2-k)-h\bigr)R(t).
\]
The first \(h-1\) paired high/low modes of the full adjacency matrix have eigenvalues \(\pm\sqrt{k}\); its remaining three-dimensional part is the cubic above. These formulas retain genuine integrality and use a nonnegative unused-pair graph. They still leave a large residual polynomial of degree \(k^2-2h-1\).

### Gaps

- No incompatibility was proved between this residual interval, integer characteristic coefficients, and all possible codegree-feasible graphs. It is a necessary condition, not a universal nonexistence theorem.
- Reduction modulo two does not fix this gap: additional integer factors can reduce to the same irreducible quadratic \(t^2+t+1\). The original note correctly declines to infer a contradiction from the first occurrence of that factor.
- The positive-vector spectral-radius argument would be invalid for a signed matrix substituted for \(U\). Its nonnegativity is precisely where the full codegree hypothesis enters; generic quotient models need not satisfy it.

## What does the bounded checker certify, and is the full target closed?

### Takeaway

The checker is correct for its explicitly hardcoded finite construction checks. It neither tests the odd-square identities nor proves nonexistence at square order, and the new algebra does not change that scope.

### Cited Findings

- The checker implements binary polynomial multiplication in four hardcoded quotient fields, verifies inverse existence and the field identities, enumerates normalized projective points, deletes the absolute line and nucleus, and asserts the degrees and all pair codegrees. — [checker](check_graph_monotonicity.py).
- The recorded cases are \(q=2,4,8,16\), producing \(q^2-1\) vertices and degree \(q\), with maximum pair codegree one. The coordinator reports that this checker and the additional existing checker both exited zero. No independent rerun or new bounded search was performed in this review. — [recorded output](check_graph_monotonicity.json), [reviewed note](graph_monotonicity.md).

### Inferences

The polynomial multiplication remains in the specified field range, and the tested inverse property removes dependence on an unverified irreducibility table. The point list has exactly one representative for every projective point. The symmetric bitset adjacency construction excludes loops. In a simple graph, testing every distinct pair for codegree at most one is an exact \(C_4\)-freeness check. The verification relies on ordinary Python assertions being enabled, as in the recorded normal command.

The script's final scope statement is accurate. There is no need to turn a four-case verifier into a search or general-purpose field library. No correctness change is requested.

The remaining full-goal requirements are unchanged. For the even polarity route, one needs square-order nonexistence for infinitely many matching even \(q\). For an odd-order route, one needs infinitely many simultaneous preceding witnesses and square-order exclusions. An odd-square obstruction alone would not supply those witnesses. Neither eventual monotonicity nor an unbounded family of drops has been established.

### Gaps

- The review accepts the coordinator's reported executions; it does not label a read-only code review as an independent computational rerun.
- No odd-square graph was constructed, no infinite nonexistence theorem was proved, and no full listed target was resolved.
- There are no processes launched by this review and no pending computations.

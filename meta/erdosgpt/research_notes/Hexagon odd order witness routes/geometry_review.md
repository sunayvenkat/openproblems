# Independent review of the Erdős1082 source-family attempts

## 1. Are the full target, published seed, and exhaustive inversion reduction correctly scoped?

### Takeaway

Yes. The reduction covers every finite non-pole Euclidean inversion of the one specified source configuration, up to similarities and reflection. Its complete negative result is an orbit exclusion, not a solution of Erdős1082(i). No complete listed problem was resolved.

### Cited Findings

- The [live target](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i), independently checked 15 November 2026, asks whether **every** finite planar \(n\)-point set with no three collinear determines at least \(\lfloor n/2\rfloor\) distinct distances. There is no sufficiently-large or asymptotic qualifier. A sixteen-point general-position configuration with at most seven distances would refute the full statement. The page reports no complete attempt.
- [Hexagon2610.00534v1, Section10](https://hexagonmath.org/pdf/2610.00534v1) explicitly prints the triangular-lattice source
  \[
  Q(a,b)=a^2+ab+b^2,\qquad
  X=\{(a,b)\in\mathbb Z^2:Q(a,b)\in\{0,1,3\}\}
    \cup\{(-2,0),(0,2),(2,-2)\}.
  \]
  Its Euclidean embedding is \((a,b)\mapsto(a+b/2,\sqrt3b/2)\). The source attributes earlier sixteen-point examples to Erdős–Fishburn; the seed is not a new construction by this investigation. The paper's claimed unrestricted upper bound is not needed or independently certified by this review.
- The producing records are [finite_graph.md](finite_graph.md) and [inversion_witness.json](inversion_witness.json). This review used the separately written [geometry_review_check.py](geometry_review_check.py), with [terminal results](geometry_review_checks.json).

### Inferences

The source reconstructs exactly as sixteen distinct points, with squared-distance values
\[
\{1,3,4,7,9,12,13\}
\]
and multiplicities \(33,24,18,24,9,6,6\). It has42 collinear triples, so it is not a counterexample.

Write \(J(u)=u/Q(u)\). Since \(0\in X\), any admissible finite inversion center \(c\) is nonzero. Put \(V=\{J(p):p\in X\setminus\{0\}\}\) and \(w=J(c)\). The exact inversion identity gives
\[
Q\bigl(J(p-c)-J(-c)\bigr)
=\frac{1}{Q(c)^2Q(J(p)-w)}.
\]
Consequently the pinned distances from the image of0 use exactly as many values as \(Q(v-w)\), \(v\in V\). If all sixteen images use at most seven distances, fifteen pinned neighbors use at most seven radii. Some radius contains at least three distinct points of \(V\). A Euclidean circle cannot contain three distinct collinear points, so that triple is noncollinear and forces \(w\) to be its unique circumcenter.

There are only \(\binom{15}{3}=455\) triples. Their circumcenter equations have rational coefficients in the triangular coordinates; for a displacement \((a,b)\), the equation has linear part \((2a+b,a+2b)\cdot w\). The coefficient determinant is three times the ordinary signed area determinant, and is nonzero exactly for a noncollinear triple. Thus this reduction includes every real or algebraic successful center, not merely rational centers sampled from a grid.

The independent verifier did **not** solve for new centers. It checked that the saved circle-incidence certificates account for all410 noncollinear triples, exclude exactly45 collinear triples, and give163 distinct centers. Every noncollinear triple is covered; its circle-incidence equations prove that the recorded center is its unique one. The dispositions are135 failures of the pinned seven-distance bound,9 source poles, one zero \(w\), and18 fully checked finite survivors.

All eighteen survivors have49–67 global distances and12–30 collinear triples. The review independently rebuilt their images from the saved centers, checked all stored distances and triples, and confirmed the failure. They are **pinned-star survivors**, not eighteen global seven-distance images.

The zero \(w\) is not a finite inversion center. Similarities preserve the source's collinearities. A non-affine planar Möbius map with no source pole is a post-similarity of an inversion, with reflection if needed, so it supplies no omitted finite member of this orbit. A source pole would send a point to infinity and would not give a finite sixteen-point witness.

### Gaps

The reduction does not cover another seed, an arbitrary distant realization, or a general distance-pattern deformation. Removing a point at infinity would change the cardinality and the witness condition. The unrestricted conjecture remains unresolved.

## 2. Is the exact rank certificate sufficient for the claimed local rigidity?

### Takeaway

Yes. Independent symbolic rebuilding and exact linear arithmetic verify rank35 and a four-dimensional similarity kernel. The explicit gauge inverse-function argument, together with the distance gaps, proves local rigidity in the full nearby seven-distance space.

### Cited Findings

The producing files are [deformation.md](deformation.md) and [deformation_jacobian.py/json](deformation_jacobian.json). The independent verifier and results linked in Question1 do not import their gradient or elimination helpers.

### Inferences

Order the source points lexicographically, and order the seven squared palette values as above. There are39 variables:32 point coordinates followed by seven palette variables. For every pair \(i<j\), the equation is
\[
E_{ij}=Q(p_i-p_j)-D_{c(ij)}=0.
\]
The review constructed these120 expressions from the Gram matrix
\[
G=\begin{pmatrix}1&1/2\\1/2&1\end{pmatrix}
\]
and differentiated them symbolically. The resulting120-by39 integer Jacobian exactly matches the stored matrix.

Its four motion vectors are translations in the two coordinate directions, metric rotation
\[
\delta p_i=Kp_i,\qquad K=\begin{pmatrix}-1&-2\\2&1\end{pmatrix},
\qquad\delta D_k=0,
\]
and scale \(\delta p_i=p_i,\ \delta D_k=2D_k\). The identities \(K^TG+GK=0\) and \(K^2=-3I\) confirm that this rotation is a rescaled genuine Euclidean rotation. All480 Jacobian-nullvector pairings were checked exactly.

The gauge fixes the geometric points \(0=(0,0)\) and \((1,0)\). In the **actual lexicographic array**, these are indices7 and12, not the first two entries. Their coordinate columns are14,15,24,25, all zero-based. The motion vectors restricted to those four coordinates have determinant \(-2\), proving independence and hence rank at most35.

The selected35 equations, restricted to the remaining35 columns, have determinant
\[
\boxed{-396718580736\ne0.}
\]
This was independently recomputed with SymPy exact domain Gaussian elimination, after rebuilding the full symbolic Jacobian; it was not a rerun of the producer's rational row-selection/Bareiss routines. It proves rank at least35. The rank is therefore exactly35 over both \(\mathbb Q\) and \(\mathbb R\), with precisely the four similarity directions in its kernel.

**Gauge and inverse function theorem.** For a sufficiently close labeled configuration, the designated two points remain distinct. A unique nearby orientation-preserving similarity sends them back to \(0,(1,0)\), with the same scale squared applied to all palette variables. On that gauge slice, the35 selected equations have an invertible35-by35 derivative. The inverse function theorem gives a unique nearby zero of those equations. Every zero of all120 equations is among these, so the full gauged system is locally just the source point. Undoing the gauge gives only source similarities. This rules out nonlinear branches too; kernel dimension alone would not have been an adequate proof.

**Why colors cannot silently change.** Different source squared-distance values have minimum gap1, and every class is nonempty. Shrink the point neighborhood until every pair's squared distance changes by less than \(1/3\). The seven intervals \((D_k-1/3,D_k+1/3)\) are disjoint and each contains at least one new pair distance. If there are at most seven values globally, each interval contains exactly one value. Thus every original color class still has one shared value, forcing the120 original colored equations. Choose a fixed representative pair in each class to obtain palette variables continuously close to their source values, as required by the inverse-function argument.

The source minimum separation is positive, so labels and distinctness persist locally. Therefore every sufficiently close sixteen-point set with at most seven distances is a similarity of \(X\), and retains its42 collinear triples. No local repair exists.

### Gaps

The certificate supplies a qualitative neighborhood, not a computed numerical rigidity radius. Local rigidity and the separate inversion-orbit exclusion do not classify all sixteen-point seven-distance realizations or prove the full conjecture.

## 3. What is the accepted scope, and is the arithmetic source countercheck preserved?

### Takeaway

Both geometric conclusions are accepted within their exact family scopes. The previously recorded \(c=5,p=3\) countercheck also remains correct as a criticism of the source's literal finite-interval law, not of the valid complete-residue model or of Erdős11.

### Cited Findings

The final geometric records are [finite_graph.md](finite_graph.md), [deformation.md](deformation.md), and [this review's exact results](geometry_review_checks.json). The arithmetic distinction is documented in arithmetic_witness.md (reference-only archive omitted); its source is [Hexagon2610.00651v1, Theorem4.2](https://hexagonmath.org/pdf/2610.00651v1).

### Inferences

The accepted geometry results are:

- Every finite non-pole inversion/Möbius image in the specified source orbit fails the sixteen-point general-position seven-distance witness condition.
- Every sufficiently small seven-distance deformation of that source is a similarity and also fails it.

These are uniform family exclusions justified by the continuum-to-finite reduction and the gauge inverse-function theorem, respectively. Neither is promoted to a full-target resolution or a novelty claim.

For the arithmetic countercheck, fix \(c=5\) and sample the stated positive integers \(a<c/2\) with \((a,c)=1\). They are \(a=1,2\), with \(b=c-a=4,3\). For \(p=3\), both samples satisfy the source's caseC hypotheses \(p\nmid a,c\), but
\[
\Pr(v_3(b)=1)=1/2\ne1/3,\qquad
\Pr(v_3(b)=2)=0\ne1/9.
\]
In particular \(Y_3=(v_3(b)-1)_+\log3\) is always0, whereas the claimed caseC law gives positive mass at \(\log3\). This refutes that exact fixed-finite-interval wording.

The related residue calculation is valid on a **different** sample space: uniform unit residues modulo \(p^H\), for fixed \(p\nmid c\). It gives probability \(p^{-j}\) for \(1\le j<H\), valuation0 probability \((p-2)/(p-1)\), and terminal probability \(1/[p^{H-1}(p-1)]\) for valuation at least \(H\). CRT combines complete residue spaces; it does not make a short finite interval identical to one. Nor does it establish the needed result about a fixed orbit \(2^\ell\). No broader refutation of every theorem in that source is asserted.

The independent geometry verifier exited0 in about2.16 seconds. It checked existing certificates only, generated no new candidate center, and started no optimizer. Its result is an independent implementation using symbolic differentiation and exact linear arithmetic, not merely the same-code rerun reported in earlier rounds.

### Gaps

No complete proof or counterexample to Erdős1082(i), Erdős11, or another listed problem was obtained. No process, integration attempt, source request, or reconstruction remains pending. No new target or search menu was started after this review; the work is ready for the writer.

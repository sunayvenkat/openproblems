# Independent review of the sixteen-point deformation certificate

15 November 2026. **The local rigidity conclusion is verified. No full solution of Erdős 1082(i) follows.** The exact Jacobian has only the four similarity directions, and the inverse-function and palette-gap arguments correctly exclude every sufficiently small seven-distance deformation of this source beyond similarities. The source's collinearities therefore cannot be repaired by this local route.

## Is the saved exact rank certificate sufficient and correct?

### Takeaway

Yes. An independently authored replay confirms rank exactly 35 and nullity four. It verifies the saved minor rather than selecting another minor or running a new deformation search.

### Cited Findings

- The configuration, target scope, and source provenance are recorded in [deformation.md](deformation.md), citing [Hexagon 2610.00534v1, Section 10](https://hexagonmath.org/pdf/2610.00534v1) and [Erdős 1082(i)](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i). Sixteen points with at most seven distances and no three collinear would be a complete counterexample; the present source has collinear triples.
- The producer's full exact matrix, minor, points, palette, and nullvectors are [deformation_jacobian.json](deformation_jacobian.json).
- The independent replay is [review_deformation_certificate.py](review_deformation_certificate.py) with [deformation_certificate_review.json](deformation_certificate_review.json). It exited zero in approximately 0.453 seconds. It imports no producer code, performs no rank/minor selection, and uses rational Gaussian elimination instead of the producer's fraction-free determinant routine.

### Inferences

The accepted configuration is in triangular coordinates with
\[
Q(a,b)=a^2+ab+b^2.
\]
Its Euclidean embedding is \((a,b)\mapsto(a+b/2,\sqrt3\,b/2)\). There are 32 point-coordinate variables and seven squared-distance variables, for a total of 39. The source palette is
\[
(1,3,4,7,9,12,13).
\]
For each of 120 point pairs, the equation is \(Q(p_i-p_j)-D_{c(ij)}=0\). If \(p_i-p_j=(a,b)\), its point derivatives are \((2a+b,a+2b)\) and their negatives, with palette derivative \(-1\) in the assigned colour. The independent replay reconstructs every row from the saved source points and verifies every source distance and colour.

The four saved nullvectors are exactly the two translations, the metric rotation
\[
\delta(a,b)=(-a-2b,2a+b),\qquad \delta D=0,
\]
and scale \(\delta p=p,\ \delta D=2D\). Rotation is valid since
\[
(2a+b)(-a-2b)+(a+2b)(2a+b)=0.
\]
All 480 Jacobian-nullvector pairings were independently checked.

The anchor points are source indices **7 and 12**, namely \((0,0)\) and \((1,0)\), not array indices zero and one. Their coordinate columns are \(14,15,24,25\). The four similarity nullvectors have determinant \(-2\) on these columns, so they are independent and the Jacobian rank is at most \(39-4=35\).

Deleting these four columns and taking the saved 35 rows gives a square minor. The replay verifies its entries against the full saved Jacobian and independently computes
\[
\det J_{\rm saved}=-396718580736\ne0.
\]
This proves rank at least 35. Consequently the rational and real ranks are exactly 35, and the full infinitesimal kernel is precisely the similarity tangent space.

### Gaps

- The certificate gives no explicit radius of rigidity.
- No global uniqueness or classification of seven-distance configurations follows from this rank calculation alone.

## Does the inverse-function argument exclude nonlinear local flexes?

### Takeaway

Yes. After an actual smooth similarity gauge, the saved minor is the derivative of a square map with an isolated zero. This is stronger than merely counting infinitesimal motions.

### Cited Findings

- The gauge slice, selected equations, and polynomial system are specified in [deformation.md](deformation.md) and the [saved certificate](deformation_jacobian.json).

### Inferences

Identify the triangular plane with the complex plane by \(w=a+b e^{i\pi/3}\). For points sufficiently near the source, the designated anchor difference \(w_{12}-w_7\) remains nonzero. The unique orientation-preserving similarity
\[
w\longmapsto \frac{w-w_7}{w_{12}-w_7}
\]
sends the two anchors to zero and one. It depends smoothly on the point coordinates near the source. Multiply every squared palette value by \(1/|w_{12}-w_7|^2\). The transformed variables still solve every coloured-distance equation, and remain close to the original source.

The gauge fixes four coordinates and leaves 35 variables. The 35 selected equations define a smooth map \(H:\mathbb R^{35}\to\mathbb R^{35}\). Its derivative at the source is the independently verified invertible minor. The inverse function theorem makes \(H\) locally injective; thus its zero is unique in a neighbourhood of the source. Every full 120-equation solution also solves these selected equations, so the gauged full solution is the source itself. Undoing the gauge proves that every sufficiently close full solution is a similarity of the source.

This argument excludes nonlinear or higher-order branches with vanishing first derivative as well: they would still create distinct gauged zeros of the locally injective map. No integration of an extra infinitesimal motion is needed, since there is none.

Equivalently, the selected equations define a smooth four-dimensional local manifold before gauge, and the four-dimensional similarity orbit is locally open in it. The gauge proof explicitly establishes this fact; nullity four by itself would not.

### Gaps

- The conclusion is local in the full labelled configuration-and-palette space.
- Discrete reflected copies and distant configurations do not create a missing local flex; they are not classified by this argument.

## Does fixing the source colouring miss nearby seven-distance configurations?

### Takeaway

No. Seven disjoint palette intervals and the nonempty source colour classes force every sufficiently nearby configuration with at most seven distances to preserve the original equality partition.

### Cited Findings

- The independent replay verifies all seven nonempty multiplicities, \(33,24,18,24,9,6,6\), in [its result](deformation_certificate_review.json).
- The original palette-gap argument and its intended local scope are in [deformation.md](deformation.md).

### Inferences

Different source squared distances have gap at least one. Take disjoint intervals
\[
I_c=(D_c-1/3,D_c+1/3),\qquad 0\le c\le6.
\]
By continuity and finiteness of the 120 pairs, a point-coordinate neighbourhood can be chosen in which every squared pair distance stays in its original interval. Every interval is occupied because its source colour class is nonempty.

A configuration in this neighbourhood with at most seven distances must therefore have exactly one distance in each of the seven intervals. An original class cannot split into two new values: that would produce at least eight distinct values. Different original classes cannot merge because their intervals are disjoint. Every such configuration consequently satisfies the original coloured equations with the unique value in each interval as \(D_c'\). Choosing one fixed representative pair from each class makes \(D_c'\) continuous, ensuring closeness in the complete 39-variable space needed by the gauge argument.

The positive source minimum squared separation one ensures distinct points remain distinct locally. Disjoint small point neighbourhoods also give a unique local labelling. Therefore every sufficiently nearby sixteen-point configuration with at most seven distances is similar to the source.

For example, source indices \(3,7,12\) are \((-1,0),(0,0),(1,0)\), a collinear triple of distinct points. Similarities retain that triple. Thus no sufficiently small deformation of this source produces the required general-position counterexample.

### Gaps

- This does not exclude another sixteen-point seven-distance configuration far from this source, or another number of points.
- The full global Erdős 1082(i) target remains unresolved.
- No new centre grid, Jacobian menu, higher-order numerical integration, Boolean rank, or other candidate family was started during this review. All computations and reviews are terminal.

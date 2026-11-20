# Local seven-distance rigidity of the sixteen-point source

15 November 2026. **No full counterexample or proof of Erdős 1082(i) was obtained.** The prescribed exact Jacobian has rank 35 and nullity four, precisely the similarity directions. With a palette-gap and inverse-function argument, this excludes every sufficiently small seven-distance deformation of this one labelled configuration beyond similarities. It is a local source-family exclusion, not a classification of all sixteen-point seven-distance sets.

## 1. What finite witness was sought, and what is the exact deformation system?

### Takeaway

A sixteen-point seven-distance set with no three collinear would fully refute the live target. The source has the correct distance count but collinear triples; this round tests whether its distance-colouring equations admit a local deformation that removes them.

### Cited Findings

- [Live Erdős 1082(i)](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i), rechecked in this turn's preceding source selection, asks for at least \(\lfloor n/2\rfloor\) distances in every planar \(n\)-point set with no three collinear. Its full finite quantifiers and open status are recorded in [finite_graph.md](finite_graph.md).
- [Hexagon 2610.00534v1, Section 10](https://hexagonmath.org/pdf/2610.00534v1) supplies the exact sixteen-point configuration and seven squared distances below. The published seed itself is not a new construction by this investigation.
- The exact source reconstruction, 120 equations, Jacobian, nullvectors and rank minor are saved in [deformation_jacobian.py](deformation_jacobian.py) and [deformation_jacobian.json](deformation_jacobian.json).

### Inferences

In triangular coordinates, let

\[
 Q(a,b)=a^2+ab+b^2,\qquad
 X=\{(a,b)\in\mathbb Z^2:Q(a,b)\in\{0,1,3\}\}
   \cup\{(-2,0),(0,2),(2,-2)\}.
\]

The Euclidean embedding is \((a,b)\mapsto(a+b/2,\sqrt3b/2)\). Order the sixteen source points lexicographically and the palette as

\[
 (D_0,\ldots,D_6)=(1,3,4,7,9,12,13).
\]

Each pair \(ij\) is assigned its actual source colour \(c(ij)\). The deformation variables are the 32 point coordinates and seven squared-palette values, in the order

\[
 a_0,b_0,\ldots,a_{15},b_{15},D_0,\ldots,D_6.
\]

The full polynomial system consists of all 120 equations

\[
 E_{ij}=Q(p_i-p_j)-D_{c(ij)}=0\qquad(i<j).
\]

The source multiplicities are \(33,24,18,24,9,6,6\), confirming that all seven colours occur and all 120 pair equations are satisfied. For a source difference \((a,b)=p_i-p_j\), its Jacobian row has point-coordinate entries

\[
 (2a+b,a+2b)\text{ at }p_i,\qquad
 (-2a-b,-a-2b)\text{ at }p_j,
\]

and \(-1\) in palette column \(32+c(ij)\), with all other entries zero. Every Jacobian entry is an integer.

### Gaps

- Fixing the source colouring would ordinarily be a restriction. The palette-gap argument in Question 3 is needed to show that it covers every sufficiently close configuration with at most seven distances.
- A nonzero Jacobian kernel would by itself be only an infinitesimal flex, not a finite witness. No such extra kernel exists here.
- The equations do not classify remote solutions with a different geometry or colouring.

## 2. What exact rank certificate was obtained?

### Takeaway

The Jacobian has exact rational and real rank 35. Its four-dimensional kernel is exactly the tangent space to translations, metric rotation, and scale. An explicit nonzero 35-by-35 minor provides an independently checkable rank lower certificate.

### Cited Findings

- The full matrix, selected row/column indices, complete minor and exact determinant are stored in [deformation_jacobian.json](deformation_jacobian.json).
- The producing [standard-library script](deformation_jacobian.py) uses rational row reduction to choose independent rows and a separate fraction-free determinant algorithm to check the selected square minor.

### Inferences

The following four exact vectors are in the kernel:

\[
\begin{array}{c|c|c}
 \text{motion}&(\delta a_i,\delta b_i)&\delta D_k\\\hline
 \text{translation in }a&(1,0)&0\\
 \text{translation in }b&(0,1)&0\\
 \text{metric rotation}&(-a_i-2b_i,\ 2a_i+b_i)&0\\
 \text{scale}&(a_i,b_i)&2D_k.
\end{array}
\]

For rotation, direct substitution gives

\[
 (2a+b)(-a-2b)+(a+2b)(2a+b)=0,
\]

and the scale equation is Euler's identity for the quadratic form. The script checks all 480 Jacobian-vector pairings exactly.

Take the four point-coordinate slots belonging to the source points \(0=(0,0)\) and \((1,0)\). On those slots the four kernel vectors have determinant \(-2\). They are therefore independent, giving rank at most \(39-4=35\).

Fix those four point coordinates as a similarity gauge. The remaining 35 columns and the selected 35 source equations give an integer minor with

\[
 \boxed{\det J_{\mathrm{selected},\mathrm{gauge}}=-396718580736\ne0.}
\]

This gives rank at least 35. Together the upper and lower certificates prove rank exactly 35 and nullity exactly four. The rank is over \(\mathbb Q\), equivalently over \(\mathbb R\), because all entries are rational. The four similarity vectors consequently span the entire infinitesimal kernel.

The script includes controls for a rank-one matrix with dependent rows and a determinant requiring a row swap. Its only computation was this one exact Jacobian/source check, under the approved 75-second cap. The actual command

    C:/Users/sunay/AppData/Local/Python/pythoncore-3.14-64/python.exe research_notes/Hexagon odd order witness routes/deformation_jacobian.py

exited zero in approximately 0.52 seconds for the full process and 0.092 seconds internally. No live process handle or optimizer exists. No second-order integration attempt was needed because there is no extra infinitesimal flex to integrate.

### Gaps

- Nonzero determinants here certify rank, not a numerical radius of rigidity.
- Rational row selection and fraction-free determinant evaluation are separate routines in this implementation. A separately authored review must be distinguished from rerunning this script.
- The certificate does not exclude large deformations leaving the local neighbourhood.

## 3. Why does rank 35 rule out every sufficiently small seven-distance repair?

### Takeaway

After fixing similarity, the source is locally isolated in the entire seven-distance realization space. The original seven colour classes are forced by their positive gaps, so this is not merely an assertion about deformations that voluntarily preserve a chosen colouring.

### Cited Findings

- The exact Jacobian certificate is [deformation_jacobian.json](deformation_jacobian.json); the seven source values and their nonempty multiplicities are printed in the [source manuscript](https://hexagonmath.org/pdf/2610.00534v1).
- The separate global inversion-orbit record remains [inversion_witness.json](inversion_witness.json). Its eighteen surviving centres passed only the **pinned-star** palette filter before their complete checks; their global palettes have 49–67 distances and their images retain 12–30 collinear triples. They must not be described as eighteen global seven-distance images.

### Inferences

**Similarity gauge.** For any sufficiently close ordered configuration, its designated points near source zero and \((1,0)\) remain distinct. There is a unique local orientation-preserving Euclidean similarity taking this ordered pair back to \(0,(1,0)\). This depends smoothly on the coordinates. Apply the same scale squared to every palette value. It preserves the polynomial equations and sends every sufficiently close full solution to a sufficiently close gauged solution.

**Local isolation.** On the gauge slice there are exactly 35 remaining real variables. Keep the 35 equations indexing the nonzero minor. Their derivative is an invertible 35-by-35 matrix at the source. The inverse function theorem implies that their common zero is unique in some neighbourhood of the source. Every solution of all 120 equations solves these selected equations, so the full system has only the source solution in that gauged neighbourhood. Undoing the gauge shows that all sufficiently close solutions are similarities of the source. This argument also rules out nonlinear branches with no nonzero first-order tangent; it uses local injectivity after gauge, rather than interpreting nullity alone as a classification.

**The palette partition cannot change locally.** The smallest gap between different source squared distances is one. Choose the point-coordinate neighbourhood small enough that every pair's squared distance changes by less than \(1/3\). The seven open intervals

\[
 (D_k-1/3,D_k+1/3)\qquad(0\le k\le6)
\]

are disjoint. Each original class contains a pair, so every nearby configuration has at least one distance in each interval. If it has at most seven global distances, it has exactly one in each interval. Every pair in an original class must therefore still share its single corresponding value. The configuration satisfies the original 120 coloured equations with those seven palette variables. Choosing one fixed representative pair in each class makes those variables continuous, so the entire variable vector is close to the source as required by the preceding argument.

Distinctness also persists locally because the source has positive minimum squared separation one. No point-label permutation issue is hidden here: sufficiently small neighbourhoods of the sixteen distinct source points give a unique nearby labelling.

It follows that every sufficiently small configuration of sixteen points with at most seven distances is a similarity of \(X\). Similarities preserve its collinear triples, so none of these nearby configurations refutes 1082(i). This completes the specified local-deformation exclusion. It supplies no explicit positive-sized neighbourhood bound, no global rigidity theorem, and no general distinct-distance theorem.

### Gaps

- A remotely different sixteen-point seven-distance realization is not excluded.
- The full conjecture over all numbers of points remains unresolved.
- No new source, matrix/rank menu, centre grid or optimizer was started after this single exact check. The full user objective remains unachieved.

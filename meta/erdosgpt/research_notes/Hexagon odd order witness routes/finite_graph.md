# A finite inversion-witness attempt for Erdős 1082(i)

15 November 2026. **No complete solution or counterexample to the open catalogue target was obtained.** The single prescribed exact menu is complete and finds no witness. Its conclusion excludes the Euclidean inversion/Möbius orbit of one specified published sixteen-point configuration, not all sixteen-point seven-distance sets and not Erdős 1082(i).

## 1. Is this a live-open target whose full negation is one exact finite witness?

### Takeaway

Yes. A sixteen-point planar configuration with no three collinear and at most seven positive distances would fully refute the live mathematical target. Hexagon supplies an exact sixteen-point seven-distance configuration, but its collinearities must be repaired without increasing the distance palette.

### Cited Findings

- The [live catalogue](https://conjectures.io/problems) and [Hexagon homepage](https://hexagonmath.org/) were rechecked this turn. The saved 330-target and 999-work files were used as indices rather than current-status proofs.
- [Live Erdős 1082(i)](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i), checked 15 November 2026, has no attempts or published pieces and states: every planar set of \(n\) points with no three on a line determines at least \(\lfloor n/2\rfloor\) distances. The displayed original Lean type is \(\mathrm{True}\leftrightarrow\forall A,\ \mathrm{NonTrilinear}(A)\to A.\mathrm{card}/2\le\mathrm{distinctDistances}(A)\). No asymptotic or sufficiently-large qualifier appears.
- [Hexagon 2610.00534v1, Theorem 1 and Section 10](https://hexagonmath.org/pdf/2610.00534v1) proves a maximum size of sixteen for planar seven-distance sets and gives an attaining triangular-lattice configuration. The paper explicitly attributes earlier sixteen-point examples to Erdős–Fishburn; the seed itself is not claimed new by this investigation.
- Earlier source transfers were checked against [the existing finite-witness state](../Hexagon%20finite%20witness%20routes/ROUND_STATE.md) and [the previous combinatorics audit](../Open%20Hexagon%20witness%20attacks/full_co_archive_audit.md). The old convex unit-distance cap construction was not reused.

### Inferences

Use triangular coordinates with Euclidean embedding

\[
 (a,b)\longmapsto\left(a+\frac b2,\frac{\sqrt3}2b\right),\qquad
 Q(a,b)=a^2+ab+b^2.
\]

The exact source input is

\[
 H=\{(a,b)\in\mathbb Z^2:Q(a,b)\in\{0,1,3\}\},\qquad
 X=H\cup\{(-2,0),(0,2),(2,-2)\}.
\]

The sixteen points have squared-distance palette \(\{1,3,4,7,9,12,13\}\). The independent reconstruction in the present script matches the source multiplicities \(33,24,18,24,9,6,6\), totaling 120 pairs. It also finds 42 collinear triples, so the seed does not satisfy the target's general-position hypothesis.

The attempted structural repair was inversion, which can turn a line not through its centre into a circle. A non-pole inversion is injective and preserves finite cardinality. It generally changes distances, so an exact palette test is essential. A positive outcome with sixteen distinct images, no collinear triple and at most seven distances would be a full counterexample, without any limiting argument.

This is a different mechanism from the earlier convex unit-distance transfer: it starts from a globally seven-distance extremizer and attempts to change its incidences. The classification upper bound for seventeen points does not itself imply a sixteen-point general-position example or classify every sixteen-point extremizer.

### Gaps

- The published seed is collinear; its existing seven-distance property alone does not close the target.
- No claim is made that every possible counterexample lies in its inversion orbit.
- No full proof of the conjecture follows from a negative result for this family.

## 2. Why is the finite circumcentre menu exhaustive for every inversion that could work?

### Takeaway

The seven-distance condition reduces the continuum of possible inversion centres to at most 455 exact circumcentres. This is a complete family reduction, not a rational grid or heuristic search.

### Cited Findings

- The finite input above is printed in [the primary Hexagon paper, Section 10](https://hexagonmath.org/pdf/2610.00534v1). The rest of this section is an elementary deduction from that input and the squared-distance inversion identity.
- The exact rational implementation, small identity controls and complete candidate record are [inversion_witness.py](inversion_witness.py) and [inversion_witness.json](inversion_witness.json).

### Inferences

Write \(J(u)=u/Q(u)\) for inversion about zero. An inversion centred at \(c\), followed by an irrelevant translation, is

\[
 I_c(p)=J(p-c),\qquad c\notin X.
\]

The centre cannot be zero because zero is one of the source points. Put

\[
 V=\{v_p=J(p):p\in X\setminus\{0\}\},\qquad w=J(c).
\]

These are fifteen distinct rational points in triangular coordinates. For \(B\) the bilinear form associated with \(Q\), expanding norms gives

\[
 \frac{Q(p-c)}{Q(p)}
 =1-2B(v_p,c)+Q(c)Q(v_p)
 =Q(c)Q(v_p-w).
\]

The usual inversion distance identity consequently yields

\[
 Q(I_c(p)-I_c(0))
 =\frac{Q(p)}{Q(c)Q(p-c)}
 =\frac1{Q(c)^2Q(v_p-w)}.
\]

All denominators are positive for admissible centres. Thus the number of distinct distances from \(I_c(0)\) to the other fifteen images equals the number of distinct values \(Q(v-w)\), \(v\in V\).

If the entire image has at most seven distances, these fifteen values use at most seven radii. Some radius therefore contains at least three distinct \(V\)-points. Three distinct collinear points cannot lie on a Euclidean circle, so that triple is noncollinear and its unique circumcentre is \(w\). Therefore every potentially successful inversion is obtained by:

1. choosing one of the \(\binom{15}{3}=455\) triples of \(V\);
2. discarding a collinear triple and solving its exact circumcentre equations;
3. deduplicating the resulting \(w\)'s;
4. discarding \(w=0\), and recovering \(c=J(w)\);
5. discarding a pole \(c\in X\), then checking the complete image.

The circumcentre equations are linear over \(\mathbb Q\). For a difference vector \((d_a,d_b)\), the equation is

\[
 (2d_a+d_b)w_a+(d_a+2d_b)w_b=Q(v_j)-Q(v_i).
\]

Thus the menu includes all real or algebraic successful centres: the deduction forces them to be rational in these coordinates. There is no untested irrational-centre regime.

The omitted similarity case preserves the seed's collinearities. An inversion with a pole at a source point does not give a finite sixteen-point image. Post-inversion similarities and reflections change neither distance-count nor collinearity. A finite non-affine Euclidean Möbius transformation with no source pole is a post-similarity of such an inversion, with a possible reflection, so it gives no further family here.

### Gaps

- This reduction is for the one exact source set \(X\), retaining all sixteen points. It does not cover a changed seed or arbitrary distance-pattern deformation.
- Omitting an infinite image point would change the cardinality and the witness criterion; that is not treated as a successful sixteen-point construction.
- No assertion about arbitrary projective or affine transformations preserving Euclidean distances is used.

## 3. What did the complete exact menu establish, and what remains unresolved?

### Takeaway

No inversion in this source orbit gives the required witness. Eighteen centres pass the pinned seven-distance filter, but their full images have 49–67 distances and retain 12–30 collinear triples. The open target remains unresolved.

### Cited Findings

- The terminal result [inversion_witness.json](inversion_witness.json) has status `complete_no_witness_in_this_orbit`. The corresponding [standalone standard-library script](inversion_witness.py) is self-contained and uses exact fractions.
- The relevant unrestricted target remains [Erdős 1082(i)](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i); neither the source's collinear extremizer nor this orbit exclusion is a full solution.

### Inferences

The single approved menu had a fixed 75-second cap and exhausted all 455 triples:

| Exact stage | Count |
|---|---:|
| Triples of inverse nonzero source points | 455 |
| Collinear input triples discarded | 45 |
| Distinct circumcentres from the remaining triples | 163 |
| Centres failing the pinned seven-distance bound | 135 |
| Poles at source points | 9 |
| Zero circumcentre / similarity limit | 1 |
| Finite candidates receiving every full image check | 18 |
| Full witnesses | 0 |

For every one of the eighteen surviving centres the script verifies sixteen distinct image points, all 120 squared pair distances, and all 560 triples. It also checks the inversion distance identity for every pair. All eighteen have exactly seven pinned distances from the distinguished image point, but none has a global palette of seven: their global counts range from 49 to 67. Independently of that palette failure, all eighteen retain collinear triples, with counts from 12 to 30.

For a compact certificate audit, each centre is stored exactly, together with a generating triple, its disposition, and the full image/palette/triple lists for every pinned survivor. The source points and their seven squared-distance multiplicities are stored as well. The script's small controls verify the circumcentre of \((0,0),(1,0),(0,1)\) is \((1/3,1/3)\) in the triangular metric, reject a collinear control triple, and verify inversion distance preservation in the stated scaled form on a non-pole rational control.

The actual command was

    C:/Users/sunay/AppData/Local/Python/pythoncore-3.14-64/python.exe research_notes/Hexagon odd order witness routes/inversion_witness.py

It exited zero in approximately 0.54 seconds for the full process and 0.093 seconds internally. There was no live process handle. The centre table was then summarized without launching another candidate menu. No generic centre grid, changed source configuration, new matrix/rank search, or second target was attempted after selection.

The accepted mathematical conclusion is exact: **every finite non-pole inversion of the specified Hexagon sixteen-point configuration, including post-similarities, fails to refute 1082(i).** The exhaustive nature of this orbit exclusion follows from Question 2, rather than from the number of rational centres sampled. This is a method obstruction, and its bibliographic novelty has not been established.

### Gaps

- The full conjecture over all planar general-position sets remains open in this investigation.
- Another sixteen-point seven-distance realization, or a counterexample with a different number of points/distances, is not excluded.
- No independent reimplementation of the terminal checker, Lean formalization, or external certificate suite was run here. No full counterexample or breakthrough is claimed.

# Product scope and independent three-piece certificate audit

15 November 2026. The product results remain construction-class statements in the number of factors, not a complete source20 solution. The independent geometry audit found no completeness or positive-certificate error. It did not repeat the partition menu.

## What does the final product obstruction actually cover?

### Takeaway

The new analytic bound \(n\le14r\) covers all normalized ternary products in which each variable affects at most two factors, even with arbitrary signed real coefficients and cross-cell coefficient changes. Variables affecting at least three factors remain possible. The essential-cover theorem has a different spectrum hypothesis and remains a factor-count result.

### Cited Findings

- The exact definitions, proofs and countercontrols are recorded in [products.md](products.md), including the nonzero-set spectrum, the recursive support deletion, and the two-factor-support proof.
- [Sauermann–Xu](https://arxiv.org/pdf/2310.05775), Definition 1.1, Theorem 1.2 and Lemma 2.4, supplies the essential-cover hypotheses and published bounds used by the recursive argument.

### Inferences

The product proof distinguishes three domains:

- Integer-valued affine factors in a ternary product have nonzero-set spectra contained in \(\{1,-1\}\), giving \(n=O(r^{3/2}\log(r+1))\).
- Real factors with spectrum cardinality at most \(K\) give \(n=O(((K+1)r)^{3/2}\log((K+1)r+1))\).
- Real signed factors with variables of support at most two give \(n\le14r\), without a spectrum-cardinality assumption.

The last proof uses only full-cube restrictions, exact pair/triple values, the masking-aware zero-one peeling argument, and a Boolean-reduced quadratic bound. It does not assume that factor values are individually bounded. The three direct local-cell packing failures are respectively \(-1/4,-3/2,-9\); they are illustrations, whereas the support theorem also excludes coefficient repairs confined to two-factor supports.

The reviewer writing this file authored that new support theorem, so this paragraph is a scope audit rather than a claim of independent authorship or verification of that theorem. The geometry work below is an independent code and certificate audit.

### Gaps

- None of these factor-count statements supplies an inequality in the actual Boolean degree after cancellation.
- A near-quadratic counterfamily with dense factor supports and growing nonzero-set spectra remains unconstructed and unexcluded.
- No complete solution, new unbounded family, numerical menu, or Lean verification is claimed.

## Does the three-piece producer cover all partitions relevant to a witness?

### Takeaway

Yes. The restricted-growth recursion covers each unlabelled nonempty three-partition once; the monochromatic-triple rejection is sound; and its subtree counts use the correct completion recurrence. Completeness of rejected branches was checked by code inspection and exact recorded accounting, not by a second partition enumeration.

### Cited Findings

- Inspected [three_pieces.py](three_pieces.py), including its restricted-growth recursion, pair-mask updates, completion recurrence, exact centroid coordinates, distinctness test and eighth-distance exit.
- Inspected [three_pieces.md](three_pieces.md) and the terminal fields of [three_pieces.json](three_pieces.json).

### Inferences

The producer's allowed colours are the existing colours \(0,\ldots,g-1\), plus the unique next colour \(g\) if \(g<3\). It starts at \(g=0\) and accepts leaves only at \(g=3\). Relabelling each block by first occurrence is the inverse map, proving a bijection with unlabelled nonempty three-partitions.

Independently, the closed formula
\[
S(16,3)=\frac{3^{16}-3\cdot2^{16}+3}{6}=7,141,686
\]
matches the saved total. The recursive completion count
\[
C(m,g)=gC(m-1,g)+\mathbf1_{g<3}C(m-1,g+1),\qquad
C(0,g)=\mathbf1_{g=3},
\]
is correct because an existing colour has \(g\) choices and a new colour has one. A cut branch adds the exact remaining completion count after its prospective assignment. The cut subtrees are disjoint. The feasibility return when fewer than three colours can possibly be reached discards only branches with zero accepted completions.

The banned-point mask of a partial block is exactly the union, over its existing point pairs, of all third vertices completing a source collinearity. Adding a new point updates this union by its pairs with all earlier points in the block. A forbidden assignment therefore witnesses a monochromatic source triple. All three points then undergo the same centroid half-turn, which preserves their collinearity, so such a partition cannot give a general-position output.

Every unpruned leaf uses integer numerators
\[
y_p=2(L/k_g)s_g-Lp,\qquad L=\operatorname{lcm}(k_0,k_1,k_2),
\]
for actual points \(y_p/L\). After rejecting equal numerators, positive-definiteness of \(Q(a,b)=a^2+ab+b^2\) makes every pair distance positive. Counting eight distinct numerator distances correctly rejects a final palette larger than seven, because all distances at that leaf share denominator \(L^2\). No original-palette membership test is present.

The terminal identities are
\[
7,079,928+61,758=7,141,686,\qquad
3,918+57,678+162=61,758.
\]
The saved run has **complete=true**, no timeout cursor, and **fixed_palette_required=false**. Together with the inspected recursion, this establishes that every potential general-position witness in the prescribed simultaneous-centroid-half-turn family was either soundly rejected or fully evaluated.

### Gaps

- The \(7,079,928\) monochromatic partitions and \(57,678\) distance failures were not independently enumerated again.
- The \(X/-X\) positive classification below is among the proper-colour partitions that reached geometry evaluation. The pruned collinear partitions may have other few-distance outputs; those outputs were not classified.
- Arbitrary three-piece rigid motions, different centroids, other seeds, and subsequent compositions are outside this producer.

## Do all 162 saved positive certificates have the stated classification?

### Takeaway

Yes. A fresh standard-library rational replay reconstructed every saved output without importing either producer or prior verifier helpers. The 162 distinct partition records yield exactly two point sets: \(X\) in 42 cases and \(-X\) in 120 cases. Every output has sixteen distinct points, the original seven distances, and 42 collinear triples.

### Cited Findings

- Replayed the positive records in [three_pieces.json](three_pieces.json), without a new partition menu.
- Also inspected [verify_three_pieces.py](verify_three_pieces.py). The fresh replay did not import it.

### Inferences

The replay independently reconstructed the seed as the integer \(Q\)-shells \(0,1,3\), together with \((-2,0),(0,2),(2,-2)\), and regenerated its 42 collinear triples. For each saved certificate it checked:

- canonical restricted-growth labels, three nonempty blocks, uniqueness of the partition record, and absence of monochromatic source triples;
- exact Fraction block centroids and all sixteen reflected coordinates against the saved common-denominator coordinates;
- distinctness and every one of the 120 pair distances, including multiplicities and saved numerator lists;
- every one of the 560 triples against the saved collinearity list;
- total coordinate sum zero, total \(Q\)-sum 36, and exact output-set equality with \(X\) or \(-X\).

The fresh replay exited zero and printed PASS in approximately 0.99 seconds. It obtained classes \(X:42,-X:120\), zero counterexamples, and these unordered block-size counts:

| Block sizes | Certificates |
|---|---:|
| \((1,6,9)\) | 1 |
| \((2,6,8)\) | 9 |
| \((3,4,9)\) | 2 |
| \((3,6,7)\) | 2 |
| \((4,4,8)\) | 33 |
| \((4,5,7)\) | 36 |
| \((4,6,6)\) | 43 |
| \((5,5,6)\) | 36 |

They sum to 162 and match the report. The checked JSON SHA-256 is
**a39b260534601562f4ed17729203e30bcff823a5e5786a0ccaf5a1ef63db5c00**.

The replay used only the saved positives and a fixed sixteen-point source. It did not enumerate any new source partitions, search new coordinates, or rerun rejected branches. The two-point-set classification is literal set equality, not an inference from distance histograms.

### Gaps

- No general-position seven-distance configuration was found.
- The result excludes the prescribed three-piece witness family, not Erdős 1082(i) in full.
- No process, new search, review computation, or candidate remains pending from this audit.

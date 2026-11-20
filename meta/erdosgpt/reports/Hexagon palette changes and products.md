# Palette and product routes remain incomplete

**No complete solution of any listed problem was obtained.** The user's goal remains **ACTIVE / UNACHIEVED**, and this is a progress checkpoint. The geometry route proves that every finite path of one-subset centroid switches from the specified Hexagon seed, retaining sixteen distinct points and at most seven distances at every step, stays in the two collinear states \(\{X,-X\}\). A separate exhaustive three-block test excludes final witnesses in its family but does not establish unrestricted composition closure. The product route proves uniform bounds under spectrum or support restrictions, measured in factor count rather than actual Boolean degree. None resolves either full target, and no originality or publication-priority claim has been established. All research, verification and reviews are terminal.

## One-subset switching has no palette escape

The live Erdős 1082(i) target asserts that every planar \(n\)-point set with no three collinear determines at least \(\lfloor n/2\rfloor\) distances. A sixteen-point general-position seven-distance set would therefore refute the whole statement. Hexagon 2610.00534v1 supplies the exact triangular-lattice seed \(X\), with squared palette \(D=\{1,3,4,7,9,12,13\}\), but it has 42 collinear triples. Earlier examples are attributed to Erdős–Fishburn; the seed is not claimed new here. ([Target](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i), [Hexagon, Section 10](https://hexagonmath.org/pdf/2610.00534v1))

A one-subset switch reflects selected points about their centroid and fixes the complement. Six equilateral source triangles force the six distances \(1,3,4,7,9,12\) to survive every binary partition: some edge of each triangle lies within a rigid block. If any colour-13 edge also stays internal, a seven-distance output must retain \(D\), covered by the prior complete 65,534-subset classification. Otherwise all six colour-13 edges must cross. Their graph is three disjoint two-edge stars, giving exactly **1,024 assignments**, including complements and allowing collinear intermediate states. This is a complete reduction for every potentially changed at-most-seven palette. ([Reduction proof](../research_notes/Hexagon%20palette%20changes%20and%20products/palette_changes.md))

All assignments were tested exactly. There are 974 sixteen-distinct outputs and **38 valid at-most-seven outputs**, all with palette \(D\): 22 literally \(X\), sixteen literally \(-X\). These 38 already occur among the old 779 fixed-palette successes; they must not be added to that total. Every new record was independently replayed, including coordinates, all pair distances, and the survivor collinear triples. ([Terminal data](../research_notes/Hexagon%20palette%20changes%20and%20products/changed_palette.json), [independent audit](../research_notes/Hexagon%20palette%20changes%20and%20products/independent_review.md))

Combining the two exhaustive cases shows that every permitted one-step output is \(X\) or \(-X\). Switching commutes with negation, so induction closes every finite one-subset path that retains sixteen distinct points and at most seven distances at each stage inside **\(\{X,-X\}\)**. Palette preservation is now a proved consequence, not an imposed rule. Both states remain collinear. Paths through collisions, more than seven distances, other operations or other seeds remain outside this theorem.

## Three-block enumeration closes only the witness test

The new family simultaneously half-turns exactly three nonempty blocks about their own centroids. Restricted-growth labels enumerate every unlabelled partition once. A source collinear triple contained in one block stays collinear, making that partition impossible as a final general-position witness. The complete accounting is:

| Stage | Exact count |
|---|---:|
| Canonical three-partitions | 7,141,686 |
| Source-triple pruned | 7,079,928 |
| Proper three-colour partitions evaluated | 61,758 |
| Evaluated outputs with collisions | 3,918 |
| Evaluated distinct outputs with more than seven distances | 57,678 |
| Evaluated distinct outputs with at most seven distances | 162 |

The last 162 outputs are **42 copies of \(X\) and 120 of \(-X\)**, each with 42 collinear triples. Their palettes were counted without requiring \(D\). Independent rational replays checked every positive certificate, all 120 distances and all 560 triples per output. Completeness of rejected branches rests on the inspected canonical recursion, sound pruning and exact accounting; the full partition menu was not independently rerun. ([Producer and scope](../research_notes/Hexagon%20palette%20changes%20and%20products/three_pieces.md), [independent geometry review](../research_notes/Hexagon%20palette%20changes%20and%20products/geometry_review.md))

**The pruned outputs were not palette-classified.** They cannot be final witnesses, but some could be collinear few-distance intermediates. Consequently these data prove neither unrestricted three-block composition closure nor closure of its union with one-subset switches. The proven all-palette one-subset component theorem remains unaffected. This distinction prevents a completed finite witness test from being promoted to a stronger global construction theorem.

## Essential covers bound products by factor count

The other live target, source20, asks whether uniform \(C,\varepsilon>0\) satisfy \(s(f)\le C\max(1,\deg_{\mathbb R}f)^{2-\varepsilon}\) for every finite Boolean function. Hexagon 2610.00694v3 supplies ternary-derivative and forced-completion groundwork, not that sensitivity theorem. Consider commuting higher-rank Pfaffian products
\[
F(x)=\prod_{j=1}^{r}L_j(x),\qquad
L_j(x)=1-\sum_i a_{ji}x_i.
\]
Singleton zeros and full-cube ternarity make \(1-F^2\) Boolean, sensitive on all \(n\) coordinates at zero, with degree at most \(2r\). Raw multilinearity is unnecessary. Near-quadratic \(n\) in \(r\) would give a full counterfamily, but none was constructed. ([Target](https://conjectures.io/problems/math30catalog-source20), [Hexagon framework](https://hexagonmath.org/pdf/2610.00694v3), [product criterion](../research_notes/Hexagon%20palette%20changes%20and%20products/products.md))

Define the spectrum of each factor only where the whole product is nonzero:
\[
V_j=\{L_j(x):x\in\{0,1\}^n,\ F(x)\ne0\},\qquad
K=\max_j|V_j|.
\]
The new recursively derived bound is
\[
\boxed{n=O\!\left(((K+1)r)^{3/2}\log((K+1)r+1)\right).}
\]
The external inputs are ordinary essential-cover theorems: an essential \(m\)-hyperplane cover of a \(d\)-cube has \(d=O(m^{3/2}\log(m+1))\), obtained from the published cover lower bound and per-plane coordinate-support bound. No stronger nondegeneracy hypothesis is inserted. ([Sauermann–Xu, Theorem 1.2 and Lemma 2.4](https://arxiv.org/pdf/2310.05775))

At each stage, zero-factor planes together with the level planes of one factor cover the entire cube. An inclusion-minimal subcover retains that factor's level-one plane. Projecting onto the union \(U\) of retained factor supports preserves coverage, coordinate occurrence and private witnesses, giving \(|U|=O((k+K)^{3/2}\log(k+K+1))\) while charging \(k\) factors. Setting all of \(U\) to zero removes those factors, preserves remaining singleton zeros, and only shrinks spectra. Recursion removes every coordinate with total factor charge at most \(r\), yielding the displayed bound. A single minimal-subcover argument without recursive support removal would not justify this conclusion. ([Full proof](../research_notes/Hexagon%20palette%20changes%20and%20products/products.md), [independent mathematical audit](../research_notes/Hexagon%20palette%20changes%20and%20products/independent_review.md))

For integer-valued factors in a ternary product, every factor at a nonzero input is \(\pm1\), so \(K\le2\) and **\(n=O(r^{3/2}\log(r+1))\)**. Arbitrarily large values hidden behind zero factors do not evade this theorem. However, \(r\) is expression factor count, not the actual degree after Boolean reduction or labeling. This excludes a particular counterfamily strategy; it is not a source20 theorem.

## Sparse factor supports cannot supply quadratic families

A separately checked uniform theorem allows arbitrary signed real coefficients: if each variable affects at most two factors, then **\(n\le14r\)**, without a spectrum bound. Zero-one columns contribute at most \(2r\) variables by coefficient peeling. Every other column has a unique coefficient-one anchor. Three distinct outgoing neighbours at one anchor would force pair values of absolute value one and a triple value of absolute value two, contradicting ternarity. There are therefore at most \(2r\) support pairs, each carrying at most six variables by the normalized Boolean-quadratic and triangle-free-complement bound. This gives the remaining \(12r\). The argument uses the reduced quadratic, not the decomposable-Pfaffian-only five-variable bound. ([Proof](../research_notes/Hexagon%20palette%20changes%20and%20products/products.md), [independent check](../research_notes/Hexagon%20palette%20changes%20and%20products/independent_review.md))

Applied to the small-support subfamily of any larger product, the same theorem limits it to \(14r\) variables. Thus a near-quadratic factor-count family needs **all but \(O(r)\) variables on at least three factors**, and the spectrum bound additionally forces \(K\ge r^{1/3-o(1)}\). This concerns the largest factor spectrum, not every factor. These necessary conditions neither construct nor exclude the remaining dense, growing-spectrum real products. Actual-degree cancellation and noncommuting higher-rank pencils remain outside these conclusions.

## The full objective remains unresolved

All terminal certificates and reviews passed within their stated scopes. Geometry now needs a mechanism outside the proven one-subset component and tested final-witness family; products need a genuinely uniform construction or a theorem about actual Boolean degree. No fresh search, extrapolation, Lean verification or complete-solution claim is supplied by this report.

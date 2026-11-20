# Independent review of three-piece geometry and support peeling

## Does the three-piece computation exclude every one-step general-position witness in its stated family?

### Takeaway

Yes. Inspection supports complete canonical coverage and sound rejection logic for simultaneous half-turns of **exactly three nonempty blocks about their own centroids**. Independent exact replay passes all 162 saved positives: 42 outputs are literally X, 120 are literally −X, and all have 42 collinear triples. No partition enumeration was repeated.

### Cited Findings

- The reviewed producer uses restricted-growth partitions, exact source-collinearity masks, exact integer leaf coordinates, an unrestricted actual-distance count, and sixteen-point distinctness. The terminal record is complete with no timeout cursor. — [Producer](three_pieces.py), [terminal data](three_pieces.json), [author's notes](three_pieces.md)
- A newly written standalone verifier reconstructs centroids with Fraction arithmetic and evaluates the metric by the independent Cartesian-coordinate identity 4Q(a,b)=(2a+b)²+3b². It imports no producer helpers. It checks every saved coordinate, all 120 pair distances, all 560 triple determinants, every saved distance multiplicity, exact X/−X equality, restricted-growth labels, block membership, internal isometry, half-turn involution, centroid and second-moment invariants. — [Independent replay](verify_geometry_review.py), [replay results](geometry_review.json)
- Replay passed with 162 positives, 19,440 pair distances and 90,720 triple determinants. The SHA-256 of the reviewed data is a39b260534601562f4ed17729203e30bcff823a5e5786a0ccaf5a1ef63db5c00. The verifier exited 0 in 0.4224397 seconds internally, 0.893 seconds including process overhead; no process handle remains. — [Review output](geometry_review.json)

### Inferences

**Canonical coverage.** On a prefix with g used block labels, the producer permits exactly the g existing labels and, if g<3, the single next label g. Starting with no used labels forces the first label to zero. This is a bijection between restricted-growth strings ending with three used labels and unlabelled partitions into three nonempty blocks. Block-name permutations do not change this operator. The full count agrees with the independent closed form

S(16,3)=(3¹⁶−3·2¹⁶+3)/6=7,141,686.

For r unassigned vertices and g used labels, unpruned completions obey C(0,g)=1 when g=3 and zero otherwise, and C(r,g)=gC(r−1,g)+C(r−1,g+1) when g<3, with C(r,3)=3C(r−1,3). The producer's cached recurrence implements this exactly. Its early return when fewer than three labels could ever be used has zero such completions, so it does not remove any partition counted by S(16,3).

**Monotone source-collinearity prune.** The precomputed pair table contains every third source vertex forming a collinear triple with that pair. A block's forbidden mask is the union over all pairs already assigned to it. On adding the next vertex, the bit test detects exactly the source triple whose other two vertices are already in that block. Each forbidden branch permanently contains that collinear triple, and a common block half-turn preserves it. Thus the branch cannot produce a general-position output. Restoring the block's old pair mask, forbidden mask, sums and cardinality on backtracking prevents contamination of other branches.

When a forbidden branch is cut, its C(remaining,new_used) full canonical completions are added to the exclusion count. Different cut prefixes are disjoint, since the traversal stops at the first forbidden prefix. The terminal accounting is

| Category | Count |
|---|---:|
| All canonical three-partitions | 7,141,686 |
| Full partitions excluded by a preserved source triple | 7,079,928 |
| Proper three-colour partitions evaluated geometrically | 61,758 |
| Evaluated outputs with collisions | 3,918 |
| Evaluated distinct outputs with more than seven distances | 57,678 |
| Evaluated distinct outputs with at most seven distances | 162 |

The equalities 7,079,928+61,758=7,141,686 and 3,918+57,678+162=61,758 both hold. These accounting values were checked against the saved record; the rejected partitions were not re-enumerated. Coverage rests on the inspected recursion and rejection logic, together with terminal completion and accounting, rather than on an independent second search.

**Geometric checks.** For block g of cardinality k_g and sum s_g, the output point is 2s_g/k_g−p. With L=lcm(k_0,k_1,k_2), the integer formula 2(L/k_g)s_g−Lp therefore has the correct common denominator L. Equal numerators are exactly collisions. Once the eighth distinct positive global pair distance is seen, later pairs cannot reduce the set cardinality, so the early distance rejection is sound. No membership in the original palette is imposed. All 560 determinants are checked at every stored distance survivor, and the independent replay verifies the entire saved triple list.

All 162 positives have original palette {1,3,4,7,9,12,13}. Their actual output sets are X or −X, so none is a counterexample. Combined with the source-triple prune, this proves the one-step general-position exclusion for every partition in the stated three-block half-turn family.

### Gaps

- Negative branches were inspected, not rerun. The independent computation replays only the 162 saved positives.
- This is neither a general three-piece rigid-motion classification nor a solution of Erdős 1082(i).
- No new palette, partition menu, optimization, seed, or follow-up search was launched in this review.

## What composition claim is justified?

### Takeaway

**The 7,079,928 source-collinearity-pruned partitions have unclassified at-most-seven-distance outputs.** Their outputs may remain collinear and still be useful intermediates. Accordingly, the three-piece data do not prove closure under unrestricted three-block half-turn compositions. The earlier all-palette one-subset closure remains valid. A union closure is justified only if every three-block step is additionally required to be a proper colouring of the current triple hypergraph.

### Cited Findings

- The three-piece producer rejects monochromatic source triples before computing that branch's output distances. — [Exact prune](three_pieces.py), [reviewed accounting](geometry_review.json)
- The one-subset analysis deliberately allowed collinear intermediate states. Its six-colour retention argument and 1,024 changed-palette assignments, combined with the earlier complete fixed-palette record, classify every sixteen-distinct at-most-seven one-subset output as X or −X. — [Changed-palette proof and scope](palette_changes.md), [complete new reduction data](changed_palette.json), [prior fixed-palette data](../Hexagon%20global%20witness%20constructions/palette_component.json)

### Inferences

A collinear triple makes a branch impossible as a final general-position witness. It does **not** make the branch impossible as a collinear intermediate in a composition. The first conclusion is exactly what the three-piece prune establishes; it cannot be substituted for a palette classification of those pruned branches. In particular, adding the 162 saved proper-colouring positives to the one-subset record does not classify every permitted three-block transition from X.

The following narrower closure is valid. Permit either:

1. A one-subset centroid half-turn, leaving the complement fixed; or
2. A simultaneous half-turn of exactly three nonempty blocks about their respective centroids, **provided no block contains a collinear triple of the current configuration**.

Require sixteen distinct points and at most seven distances after every step. For a source state X, operator 1 is fully classified by the one-subset records; operator 2 is fully classified by the 61,758 proper three-colour leaves, yielding X or −X whenever its palette and distinctness conditions pass.

For an isometry g, centroids satisfy m_(gU)=g(m_U). Consequently both of these operators commute with g, and properness of the current triple-hypergraph colouring is also isometry-invariant. Applying this to negation and inducting on the number of steps gives the component {X,−X} for the **restricted union just specified**.

No statement labelled merely “at most three pieces” is justified for compositions. A one-subset switch leaves its complement fixed; it is not the same operation as simultaneously half-turning both parts about their own centroids. Arbitrary simultaneous two-block operations, other rotation angles, translations, different centres, and unrestricted three-block steps are not supplied by that label or by the present positive certificates.

### Gaps

- All at-most-seven outputs of the 7,079,928 pruned three-partitions remain unclassified here.
- There is no unrestricted three-block or general multiblock component theorem.
- No new menu is required to state these scope limits, and none was authorized or run.

## Does the recursive essential-cover support-peeling lemma preserve its hypotheses?

### Takeaway

Yes. The logical derivation in products.md is valid under its two explicitly stated essential-cover inputs. The support union, private witnesses, singleton zeros, and nonzero-set spectra are handled correctly, including duplicate hyperplanes and factors whose large values are hidden behind zeros. Primary-source verification of those two external cover theorems belongs to the separately assigned source audit; this section checks the exact mathematical reduction and bounds.

### Cited Findings

- The reviewed statement concerns affine factors L_j(x)=1−Σ_i a_ji x_i, product F=∏_j L_j, singleton zeros F(e_i)=0, and spectra V_j={L_j(x):F(x)≠0}. It assumes |V_j|≤K. Its stated external inputs are the essential-cover lower bound and the bound of 2m coordinates per hyperplane in an essential m-plane cover. — Definitions, theorem and source citations (reference-only archive omitted)
- The distinction from a stronger all-points/all-coordinates nondegeneracy hypothesis, the factor-count interpretation, and the actual-degree gap are already explicit in those notes. — Product scope (reference-only archive omitted)

### Inferences

**Essentiality after projection.** Select a nonconstant factor L_1. The zero planes of the nonconstant factors together with the level planes L_1=v for v∈V_1 cover every cube point: a zero-product point lies in a zero plane; a nonzero-product point has an L_1-value in its spectrum. Every factor has value one at the origin, so no zero plane contains the origin. The only proposed level plane containing it is L_1=1. Thus every subcover retains L_1=1.

Take an inclusion-minimal subcover, identify duplicate geometric hyperplanes, and let J index its retained zero planes. Let I=J∪{1}, k=|I|≥1, and U be the union of the supports of the factors in I. Each retained plane depends only on U. Conversely, every coordinate of U appears in a retained plane: factors indexed by J supply their retained zero planes, and factor 1 supplies the necessarily retained level-one plane. Duplicate-plane labelling cannot create a missing support, because identical proper affine hyperplanes have proportional normals and the same nonzero-coordinate support.

Every U-assignment lifts to a full assignment, so coverage projects to the U-cube. Minimality supplies a private full-cube vertex for each retained plane. All retained evaluations ignore coordinates outside U, so that vertex projects to a private U-cube vertex. The projected cover therefore satisfies exactly the ordinary essential-cover conditions used in the notes: it covers the cube, every coordinate appears in a normal, and every retained plane has a private witness. No stronger nondegeneracy assumption is inferred.

**Dimension bound.** If an essential m-plane cover of a d-cube obeys m≥10^(-2)d^(2/3)/(log d)^(2/3), then for d≥2,

d≤1000m^(3/2)log d.

The second input bounds each plane's support by 2m; because every coordinate appears, d≤2m². Substitution gives d≤C m^(3/2)log(m+1), with the d=1 case absorbed into the universal constant. The retained cover has at most |J|+|V_1|≤k+K planes, hence

|U|≤C(k+K)^(3/2)log(k+K+1).

**Why recursion is valid.** Fix every coordinate of U to zero. Every factor in I becomes identically one, so these k factors can be removed. For a remaining coordinate i, the old singleton e_i already has all U-coordinates zero, and the removed factors equal one there. The remaining product therefore still vanishes at e_i and still equals one at the origin.

If the remaining restricted product is nonzero at a point, its lift with U=0 makes the old product nonzero as well. Thus every remaining factor value at such a point belongs to its old nonzero-set spectrum; spectra can only shrink. This is the correct domain, rather than values at arbitrary masked points. Extra factors that become constant one can be discarded without increasing the number charged.

Each round removes at least one nonconstant factor and at least one coordinate. Charged factor sets are disjoint, so Σk_l≤r. The removed coordinate sets are disjoint. If any coordinates remained after all factors became constant one, the singleton-zero condition would fail, so all n coordinates are eventually removed. Since k_l≥1,

k_l+K≤(K+1)k_l, and Σk_l^(3/2)≤(Σk_l)^(3/2)≤r^(3/2).

Summing the dimension bound therefore proves

n≤C((K+1)r)^(3/2)log((K+1)r+1).

For integer-valued factors in a ternary product, every nonzero-product point has a product of nonzero integers equal to ±1. Each individual factor is then ±1, hence K≤2. The bound n=O(r^(3/2)log(r+1)) follows without sign restrictions on coefficients or bounds on zero-masked factor values.

### Gaps

- This is a factor-count bound. It does not replace r by the actual Boolean degree after reduction or labelling and does not prove the full sensitivity target.
- For arbitrary real factors the nonzero-set spectra can grow; the theorem has not bounded their size without its explicit K assumption.
- No new cube, matrix, parameter, factor, partition or source-family search was performed. The user's full objective remains unachieved.

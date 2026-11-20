# Three-piece centroid half-turns toward Erdős 1082(i)

## Does this simultaneous three-piece family contain a full counterexample?

### Takeaway
No. The single authorized exact menu completed. Every source partition into three nonempty blocks was either excluded by a preserved source collinearity or checked geometrically. Among the proper three-colour partitions, there were 162 distinct-point outputs with at most seven distances; 42 were literally X and 120 were literally -X. Every one retained all 42 collinear triples. This excludes one-step general-position witnesses in this complete three-piece half-turn family, not the full conjecture.

### Cited Findings
- The live target still asks whether every planar n-point set with no three collinear has at least floor(n/2) distances. A sixteen-point general-position set with at most seven distances would refute that full universal statement. The page currently lists no complete proof or counterexample attempt. — [Live Erdős 1082(i)](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i)
- The seed is the sixteen-point triangular-lattice configuration in Section 10 of the published Hexagon paper. In triangular coordinates Q(a,b)=a^2+ab+b^2, it consists of all thirteen points with Q in {0,1,3}, together with T={(-2,0),(0,2),(2,-2)}. The paper retains the older Erdős–Fishburn provenance of sixteen-point examples. — [Hexagon 2610.00534v1](https://hexagonmath.org/pdf/2610.00534v1)
- The menu finished exit 0, complete=true, in 0.5100249 seconds internally under its 120-second cap. It has no running process or timeout cursor. It permits any final palette with at most seven positive values; there is no fixed-source-palette test. — [Producer](three_pieces.py), [terminal data](three_pieces.json)
- A separate verifier reconstructs every saved positive configuration using Fraction centroids, checks all 120 pair distances and all 560 triples, and checks exact set equality with X or -X. It imports no producer helpers and performs no partition menu. It printed PASS and exited 0. Data SHA-256: `a39b260534601562f4ed17729203e30bcff823a5e5786a0ccaf5a1ef63db5c00`. — [Verifier](verify_three_pieces.py), [all positive certificates](three_pieces.json)

### Inferences

The complete terminal accounting is:

| Stage | Count |
|---|---:|
| All canonical nonempty three-partitions S(16,3) | 7,141,686 |
| Excluded by a monochromatic source collinear triple | 7,079,928 |
| Proper three-colour partitions evaluated geometrically | 61,758 |
| Evaluated outputs with a point collision | 3,918 |
| Distinct outputs with more than seven distances | 57,678 |
| Distinct outputs with at most seven distances | 162 |
| Those outputs equal to X | 42 |
| Those outputs equal to -X | 120 |
| General-position counterexamples | 0 |

The first two geometry rejection counts and the survivor count sum to 61,758. Adding the source-collinearity exclusions gives exactly S(16,3), so there is no partial-scan interpretation. Every one of the 162 survivors has the original squared palette {1,3,4,7,9,12,13}; that is an observed terminal classification, not a search assumption.

The positive partitions have these unordered block-size counts: (4,4,8):33; (4,6,6):43; (2,6,8):9; (1,6,9):1; (4,5,7):36; (3,4,9):2; (5,5,6):36; (3,6,7):2. They sum to 162. This is aggregation of the saved positive records, not an additional menu.

### Gaps
- There is no new general-position witness and no full solution of Erdős 1082(i).
- Three arbitrary rigid motions, independent block rotations, different centres, different seeds, and subsequent compositions are outside this finite family. A simultaneous half-turn about each block's own centroid is the exact operation covered here.
- The 7,079,928 source-collinearity-pruned partitions may have collinear outputs with at most seven distances. They were not palette-classified. Therefore the 162 proper-colouring positives do not describe every three-block intermediate state, and do not establish closure under unrestricted compositions of three-block operators or their union with one-subset switches.
- Colliding outputs were rejected under the requested sixteen-distinct-point witness criterion; they were not reinterpreted as smaller point sets for a different search.

## Why does the enumeration cover the requested family exactly?

### Takeaway
Restricted-growth labels enumerate each unlabelled partition once. A monochromatic source triple is a sound necessary rejection because the entire block undergoes one rigid motion. At all remaining leaves the computation uses exact integer coordinates, unrestricted actual pair distances, distinctness, and complete triple checks for palette survivors.

### Cited Findings
- The producer includes a separate tiny empty-hypergraph restricted-growth self-check S(6,3)=90, verifies S(16,3)=7,141,686 by the completion recurrence, reconstructs the exact source and its 42 collinear triples, and checks reflection isometry, involution, centroid preservation, and second-moment preservation on a fixed three-block control. All checks passed before the menu started. — [Producer self-checks](three_pieces.py)
- The search visited 177,325 canonical prefixes and made 169,371 forbidden-prefix cuts. Its exact completion counts show that these cuts account for 7,079,928 full unpruned three-partitions. — [Terminal accounting](three_pieces.json)

### Inferences

**Canonical coverage.** Process the sixteen source points in their saved fixed order. The first colour is zero; after using g colours, the next colour is one of the g existing colours or the single new colour g, up to a maximum of three colours. Retain leaves using exactly three colours. This is the standard restricted-growth bijection with unlabelled nonempty partitions. No permutation of block names, complement symmetry, geometric congruence, or fixed-palette reduction is assumed.

For r remaining points and g already used colours, the number of unpruned canonical completions is

C(0,g)=1 if g=3 and 0 otherwise,

C(r,g)=g*C(r-1,g)+C(r-1,g+1) for g<3,

C(r,3)=3*C(r-1,3).

Whenever a forbidden assignment is cut, its exact number C(remaining,new_used) of full canonical completions is added to the exclusion total. The pruned branches are disjoint. The final identity C(16,0)=proper_leaves+excluded_completions is asserted by the program.

**Sound pair-mask pruning.** For every source pair i,j, precompute exactly the remaining source vertices k for which i,j,k are collinear. Each partial block keeps the union of these forbidden-point masks over its pairs. Adding a vertex is forbidden precisely when it completes a monochromatic source triple. Since a half-turn preserves every collinearity inside its block, such an output cannot be in general position, regardless of the other two blocks or final palette. Thus no possible witness in the requested family is discarded by this prune.

**Exact leaf coordinates.** Let block g have size k_g and coordinate sum s_g. Its point p becomes 2s_g/k_g-p. With L=lcm(k_0,k_1,k_2), save the integer numerator

y_p=2*(L/k_g)*s_g-L*p.

The actual point is y_p/L, and each squared distance is Q(y_p-y_q)/L^2. The code first rejects duplicate numerators. It then inserts actual global pair distances into a set and rejects on the eighth distinct value. It never tests membership in the original palette. When at most seven values remain after all 120 pairs, it evaluates all 560 exact determinants. Hence every stored positive certificate includes the entire witness criterion; none passes merely by having the right distance count.

**Preserved moments.** Every block half-turn preserves that block's coordinate sum and sum of squared norms. Therefore every output has total sum zero and total Q-sum 36, just as the source. The standard quadratic identity gives sum_(i<j) Q(p_i-p_j)=16*36=576. For saved integer numerators the total is 576*L^2. The producer checks this on palette survivors, providing an independent consistency check on scaling and centroid arithmetic.

### Gaps
- The 7,079,928 excluded full partitions and the 57,678 eighth-distance failures were not separately rerun by the certificate verifier. Their coverage and rejection logic are established by the inspected producer and its exact accounting; every saved positive certificate was independently replayed.
- A timeout would have saved complete=false and an active restricted-growth frontier. This run completed well within the cap, so no continuation or further menu is pending.

## What analytic colour constraints explain the construction boundary?

### Takeaway
The old two-colour impossibility remains a valid obstruction to any two-piece rigid repair. Three colours avoid its forced equalities, so the new menu was necessary for this particular three-piece family. The exact source incidences nevertheless provide useful three-colour bounds without assuming a distance palette.

### Cited Findings
- The prior hand proof uses six central lines through O, six noncentral four-point shell lines, the outer triangle's midpoints, and an odd triangle of opposite-colour constraints. It excludes a proper two-colouring of all source collinear triples, and therefore excludes arbitrary two-piece rigid repairs. — [Previous exact proof and scope](../Hexagon%20global%20witness%20constructions/geometry.md)
- The new family has 61,758 proper three-colour partitions, so the source hypergraph is three-colourable. Together with the previous impossibility, its chromatic number is exactly three. — [Complete three-colour count](three_pieces.json)

### Inferences

Write H={p:Q(p) in {1,3}}, so |H|=12, and X={O} union H union T. In any proper colouring of the source triple hypergraph, each of the six noncentral lines a=+/-1, b=+/-1, a+b=+/-1 contains four shell points and at most two points of any one colour. Every shell point belongs to two such lines. For each colour c this gives 2|H_c|<=12, hence |H_c|<=6.

Name the colour of O as zero. The six central lines partition X minus {O} into six groups, of sizes 3,3,3,2,2,2. Each contains at most one further zero-coloured point. Thus the block containing O has size at most seven. Any other block has at most six shell points and three outer points, hence size at most nine. If two vertices of an outer edge have the same colour, its source midpoint must have a different colour. These are necessary three-colour constraints, not a classification of all three-colourings.

In a hypothetical proper two-colouring, the origin's colour has at most seven points and the other colour has at least nine. The shell incidence bound caps the second colour at six shell points plus three outer points, forcing equality, all three outer points in that colour, and exactly two such points per noncentral line. The previously checked midpoint and odd-cycle argument then contradicts that forced pattern. With three colours the remaining population can split between two different colours, so this equality argument no longer forces a contradiction. The enumeration correctly admits proper three-colourings before testing the geometry.

The completed result is narrower: even among all these proper three-colourings, simultaneous centroid half-turns produce no new sixteen-point configuration with at most seven distances. The complete positive output sets are exactly X and -X, both still collinear. This is an exact exclusion of a new changed-palette-permitted global family, not a theorem excluding all three-piece isometries.

### Gaps
- There is no analytic classification here of arbitrary three-piece rigid realizations or all seven-distance sixteen-point sets.
- No other numerical menu, new seed, generic optimizer, external submission, or publication was launched. No full-solution or independent novelty claim is made.

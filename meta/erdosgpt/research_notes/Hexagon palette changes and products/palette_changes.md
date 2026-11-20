# Changed-palette centroid switches of the sixteen-point Hexagon seed

## Is there a complete reduction covering genuinely changed palettes?

### Takeaway

Yes. Six source squared-distance colours must survive inside one of the two switch blocks. A genuinely changed palette with at most seven values therefore requires separation of all six source colour-13 edges. Their graph consists of three disjoint two-edge stars, reducing the new search to exactly 1,024 assignments. This reduction allows collinear intermediate states and does not assume the old palette is preserved.

### Cited Findings

- The live target asks for at least floor(n/2) distinct distances in every planar n-point set with no three collinear. It is still listed without a published solution or attempt. A sixteen-point general-position set having at most seven distances would refute the full statement. — [Conjectures.io target](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i)
- The source seed is Section 10 of the Hexagon paper: Q(a,b)=a²+ab+b², X={integer (a,b):Q(a,b)∈{0,1,3}}∪{(-2,0),(0,2),(2,-2)}. It has sixteen points and squared palette D={1,3,4,7,9,12,13}. Older examples are attributed to Erdős–Fishburn; no new seed is claimed. — [Hexagon 2610.00534v1, Section 10](https://hexagonmath.org/pdf/2610.00534v1)
- Exact assertions check every equilateral witness below against the reconstructed source, and compare the claimed colour-13 star edges with all 120 source pairs. — [Producer and reduction checks](changed_palette.py), [recorded reduction and full outputs](changed_palette.json)

### Inferences

For a subset U of X, let its centroid be m_U and define its switch by reflecting each p∈U to 2m_U−p while leaving X\U fixed. All distances within U and all distances within its complement stay unchanged.

The following three-point sets are equilateral in the triangular Euclidean metric, with the indicated common squared distance:

| Squared distance | Equilateral triangle |
|---|---|
| 1 | (0,0), (1,0), (0,1) |
| 3 | (1,0), (0,-1), (-1,1) |
| 4 | (-1,-1), (1,-1), (-1,1) |
| 7 | (-2,0), (1,-2), (0,1) |
| 9 | (-2,1), (1,-2), (1,1) |
| 12 | (-2,0), (0,2), (2,-2) |

Every binary partition places two vertices of each triangle in the same block. Its corresponding edge therefore survives the switch with its old length. Consequently every switched output has all six squared distances

C={1,3,4,7,9,12}.

If even one source colour-13 edge lies within a block, 13 also survives. An output with at most seven positive distances then has palette exactly D and belongs to the previously completed fixed-D classification. A genuinely changed at-most-seven palette can occur only if every source colour-13 edge crosses the partition.

The colour-13 edges are precisely the following three disjoint stars:

| Centre | Two leaves |
|---|---|
| (-2,0) | (1,1), (2,-1) |
| (0,2) | (-1,-1), (1,-2) |
| (2,-2) | (-2,1), (-1,2) |

In each star, both leaves must have the colour opposite its centre. These nine vertices leave seven independent vertices, namely O and the six unit-shell points. There are 2³ choices for the centre colours and 2⁷ choices for the free colours: exactly 2¹⁰=1,024 assignments. All are nonempty proper subsets because each star has both colours. All assignments were retained; complements were not identified, because complementary centroid switches need not be congruent.

This covers every possible new at-most-seven palette. It does not impose a general-position prune at the first step and does not discard collinear intermediate states.

### Gaps

The reduction is specific to the source's internally forced colours and colour-13 graph. It says nothing about another initial seed or an arbitrary seven-distance realization.

## What happened in the exact 1,024-case menu?

### Takeaway

All 1,024 assignments were checked. Exactly 974 outputs have sixteen distinct points; only 38 of those have at most seven distances. Their palettes are all D, and their exact point sets are X (22 cases) or −X (16 cases). There is no changed-palette seven-distance intermediate and no new isometry or palette class.

### Cited Findings

- The one newly authorized menu completed with `complete=true`, `visited=1024`, exit 0, 0.0641559 seconds internally and 0.550 seconds including process overhead. The 120-second cap was not approached. There is no live process handle. — [Complete terminal data](changed_palette.json)
- Every assignment saves its subset mask, common coordinate denominator k, all sixteen integer coordinate numerators, all exact positive squared-distance numerators with common denominator k², the full palette size, and the number of distinct points. Every valid at-most-seven survivor additionally saves its complete collinear-triple list and exact X/−X class. — [All records](changed_palette.json)
- The prior fixed-D certificate remains unchanged, with SHA-256 f52e6f22e98453a9174ac0189c68914713394912c70c20c3bdd267de9cd2904a. Its complete 65,534-mask menu has 779 survivors, all literally X or −X. The present run references that exact saved record and performs no rerun of its menu. — [Prior fixed-D certificate](../Hexagon%20global%20witness%20constructions/palette_component.json)

### Inferences

For a subset U of size k and coordinate sum s, every new point has denominator k. Its integer numerator is

2s−kp for p∈U, and kp for p∉U.

The code forms all sixteen such numerators and computes all 120 positive squared distances exactly using Q, retaining common squared denominator k². It counts the entire new palette; it does not merely test membership in D. It separately checks distinctness of the sixteen coordinates. Internal distances are asserted to equal k² times their old values, and every assignment is asserted to retain k²C in its positive numerator palette. All 560 collinearity determinants are computed for every sixteen-distinct at-most-seven survivor.

| Quantity | Exact count |
|---|---:|
| Reduced assignments visited | 1,024 |
| Outputs with sixteen distinct points | 974 |
| Outputs with fourteen distinct points | 24 |
| Outputs with thirteen distinct points | 20 |
| Outputs with eleven distinct points | 6 |
| Outputs with seven positive distances, before distinctness | 46 |
| Sixteen-distinct outputs with at most seven distances | 38 |
| Valid survivors equal to X | 22 |
| Valid survivors equal to −X | 16 |
| Genuinely changed-palette valid survivors | 0 |

The difference between 46 seven-distance outputs and 38 valid survivors matters: eight seven-distance outputs have collisions. They do not constitute sixteen-point configurations.

The full positive-palette-size histogram over all 1,024 assignments is:

7:46; 8:36; 9:6; 18:6; 19:15; 20:15; 21:18; 22:21; 23:48; 24:84; 25:99; 26:102; 27:66; 28:78; 29:108; 30:72; 31:66; 32:42; 33:18; 34:18; 35:12; 36:24; 38:12; 39:6; 40:6.

Thus no output has fewer than seven positive distances. All 38 valid seven-distance outputs have palette exactly D and 42 collinear triples. Each is matched by mask and exact coordinates to the prior fixed-D certificate; its literal X or −X coordinate equality is also asserted. No noncongruent state exists from which the optional adaptive second-step menu would be needed, so no second-step menu ran.

### Gaps

No general-position seven-distance sixteen-point witness was found. Collision outputs and outputs with eight or more distances cannot substitute for such a witness. The menu establishes a construction-class result, not the full conjecture.

## How far does the composition exclusion now extend?

### Takeaway

The earlier fixed-palette restriction can now be removed: **every finite centroid-switch path starting from X that keeps sixteen distinct points and at most seven distances at every stage remains in {X,−X}, even when arbitrary palette changes are allowed.** This exact component exclusion is new progress in the investigation, but does not settle Erdős 1082(i).

### Cited Findings

- The previous complete fixed-D menu classifies all its survivors as 652 copies of X and 127 copies of −X. — [Prior terminal data](../Hexagon%20global%20witness%20constructions/palette_component.json), [prior proof and scope](../Hexagon%20global%20witness%20constructions/geometry.md)
- The complete changed-palette reduction above finds no additional sixteen-distinct at-most-seven output. — [New terminal data](changed_palette.json)

### Inferences

For **any** subset U⊂X whose switched output remains sixteen-distinct and has at most seven positive distances, there are two exhaustive possibilities:

1. Some source colour-13 edge is internal to U or its complement. Then the six forced colours and 13 all survive, so the palette is D. The prior complete classification applies.
2. Every source colour-13 edge crosses. Then U occurs among the 1,024 assignments in the new reduction. Its output, if sixteen-distinct and at-most-seven, is one of the 38 recorded copies of X or −X.

The second case adds no new output to the old classification. The complete union therefore still contains exactly the old 779 proper-subset successes, rather than 779+38. In particular, **every permitted one-step output is literally X or −X**, with no assumption of fixed palette.

Centroid switching commutes with every Euclidean isometry g: the centroid of gU is g(m_U), and

Switch_(gU)(gX)=g(Switch_U(X)).

In particular it commutes with negation. Starting from X, every allowed first output is X or −X. From −X, pull the chosen subset back by negation; the same complete classification gives again X or −X. Induction establishes the claimed component for arbitrary finite path length. The empty switch is the identity and the full-set switch is a global reflection, so their omission from the proper-subset menus leaves no missing transition.

Because both X and −X have 42 collinear triples, no such path can produce a target counterexample. Unlike the previous scope, this conclusion does **not** assume that each intermediate palette equals D; the proof shows that no changed at-most-seven palette can arise along a valid path from the seed.

### Gaps

- Paths with more than seven intermediate distances are outside this result.
- Labelled paths with colliding intermediate points are outside this result.
- Other seeds, arbitrary disconnected realizations, non-centroid rigid motions, and general multi-block transformations are outside this result.
- There is no full Erdős 1082(i) proof or refutation, no Lean submission, and no claimed publication novelty for the component-exclusion lemma. The active full goal remains unachieved.

No old inversion/deformation search, fixed-D menu rerun, new seed, generic grid, or unbounded breadth-first search was performed. All launched processes are terminal.

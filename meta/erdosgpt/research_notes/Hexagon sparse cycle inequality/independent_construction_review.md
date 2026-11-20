# Independent review of the three-terminal parallel construction

15 November 2026. **PASS: no mathematical correction to constructions.md is required.** The review covers density, connectivity, both directions of the entire spectrum formula, stabilization, Petersen rejection, and the stated harmonic necessary conditions. These conclusions are restricted construction accounting, not a solution of Erdős 65(ii).

## 1. Are the order, size, and connectivity assertions exact?

### Takeaway

The independent-terminal hypothesis is essential, and is used correctly. Assuming B itself is 3-connected is a valid sufficient condition for every positive-copy parallel assembly to be 3-connected.

### Checks

Let B have v vertices and m edges, and let S consist of three distinct independent terminals. Identifying S across r≥1 otherwise disjoint copies produces exactly

    n=3+r(v−3),  e=rm.

Every copied nonterminal is new. No edge has both endpoints in S, so every copied edge contains a nonterminal unique to its copy and no two copied edges become the same simple edge. The exact a=2 surplus is consequently

    e−2(n−2)=r[m−2(v−3)]−2.

For m=2v−5 this is r−2; in particular two copies have n=2v−3 and e=4v−10=2n−4. Three or more copies have the recorded positive surplus, rather than equality.

For connectivity, delete any set T of at most two vertices of the assembly. Each individual copy loses at most two of its own vertices; if B is 3-connected, that copy's remainder is connected. At least one vertex of the common terminal triple survives, and belongs to every remainder. Hence the union of the remainders is connected. This proves 3-connectivity for the assembly. No assumption that edge trimming preserves this property is made or needed in the all-graphs target.

The independence hypothesis cannot be dropped from either the density calculation or the spectrum realization. If terminal edges were allowed, corresponding edges from different copies would collapse after identification. In the extreme example where B is the triangle on S, two copies still give one triangle, while a formal P_ij+P_ij term from two copies of a terminal edge would falsely include length two. The reviewed note excludes this situation explicitly.

### Limits

The sufficient hypothesis that B is 3-connected is not claimed necessary. Sharing three independent terminals alone does not prove it. The order and edge formulas do not imply any harmonic-spectrum deficit.

## 2. Does the complete C/P/R formula hold in both directions?

### Takeaway

Both inclusions are correct. Cutting a simple cycle at its terminal visits gives at most three nonempty, unambiguously assigned copy segments. Arbitrary paths used for the reverse inclusion meet only at the required terminal endpoints.

### Checks: two copies

Use the reviewed definitions: C is the simple-cycle length set of B; P_ij is the length set of simple i-j paths with all internal vertices outside S; and R_(ik|j) is the length set of simple i-k paths containing the third terminal j. All sets are finite length supports, and all unions below count repeated lengths once.

Consider a simple cycle in the two-copy assembly.

- With zero terminal visits, it lies in one copy. With one terminal visit, it also lies in one copy: changing copies twice would require that same terminal to appear twice before closure, contrary to simplicity. These lengths belong to C.
- With two terminal visits i,j, cutting there yields two simple paths with S-avoiding interiors. Each path's interior lies in one copy. If both use the same copy, their cycle belongs to C; otherwise its length is in P_ij+P_ij.
- With three terminal visits, cutting yields three simple S-avoiding segments. If all use one copy, the length is in C. Otherwise at least two of the three segments use one copy. Every pair of segments is consecutive in this cyclic list of three, including the first and last. The two same-copy segments combine into a SIMPLE path through their common terminal j, counted by R_(ik|j); they cannot intersect elsewhere because the original cycle is simple. The remaining segment uses the other copy and contributes P_ik.

Changing copies is possible only at a terminal. Independence guarantees that a terminal-to-terminal segment contains an internal nonterminal, so its copy assignment is unambiguous. The preceding cases exhaust all simple cycles, since a simple cycle visits each of the three terminals at most once.

For the reverse inclusion, embed a B-cycle into either copy. For P_ij+P_ij, place the two selected paths in different copies. Their internal vertices are disjoint and avoid every terminal, so they share exactly i and j and form a simple cycle. This remains true if the two selected paths are instances of the same path in B. They each have length at least two, so no spurious length-two cycle occurs.

For R_(ik|j)+P_ik, place the R-path in one copy and the P-path in the other. The R-path contains j once because it is simple; the P-path avoids j. Apart from endpoints i,k, the paths have no common vertex: nonterminals belong to distinct copies and the only extra terminal in the R-path is excluded from the P-path. Their union is a simple cycle. This proves every right-side length occurs, and establishes the exact two-copy formula.

### Checks: three or more copies

A cycle with fewer than three terminal visits uses at most two copies. A cycle with three terminal visits has exactly three segments, so it uses at most three copies. If it uses at most two, the preceding formula applies. If it uses three distinct copies, the three segments contribute P_12, P_23, P_31, giving the triple sumset.

Conversely, put any chosen paths from these three P-sets into three distinct copies. Their interiors are pairwise disjoint and avoid S. Each terminal is shared only by its two incident segments. The union is therefore one simple cycle, with length the sum of the three selected path lengths.

Thus the extra term P_12+P_23+P_31 is exact for r≥3. No cycle uses a fourth copy, and the entire distinct-length spectrum stabilizes at r=3. The reviewed note correctly does not substitute the potentially larger three-copy spectrum into the exact two-copy candidate.

### Independent exact test

`independent_construction_check.py` implements its own simple-cycle and simple-path enumerators and assembles the copies directly; it imports no producer code. It self-checks cycle enumeration on C_5, K_4, and a tree. Two deliberately small blocks test the formula:

- For a three-leaf star with the leaves as S, every P-set is {2} and every R-set is empty. One copy is acyclic; two copies have exactly {4}; three copies add exactly length six; four copies still have exactly {4,6}. This tests a genuinely new triple-sum length and stabilization. This block is not 3-connected, so it is used only for the spectrum formula.
- For B=K_(3,3) with one side as S, every P-set is {2} and every R-set is {4}. Two copies give K_(3,6), with exact spectrum {4,6}. The checker tests connectivity after every deletion of at most two vertices in B and in this assembly, confirming the separate sufficient-connectivity application. This is not a critical-density seed.

These checks completed with PASS, and are recorded in `independent_construction_check.json`. The general proof above, rather than these examples, establishes the formula.

## 3. Are the seed rejection and harmonic conditions valid?

### Takeaway

All listed necessary conditions have the correct strictness and use distinct lengths. Petersen is rejected for every independent terminal triple, because its forced length-two paths automatically avoid the third terminal.

### Checks

- An inherited triangle contributes 1/3>1/4, and an inherited 4-cycle contributes exactly 1/4. Either excludes a strict deficit.
- If two independent terminals have distance two, their common neighbor cannot be the third terminal, since S has no internal edge. Thus the length-two path belongs to P_ij and two copies realize a C_4. The claimed terminal-distance lower bound three is therefore necessary.
- If p<q both belong to one P_ij, the three lengths 2p, p+q, 2q are strictly increasing and all occur by the two-copy formula. Their reciprocal sum must be strictly below 1/4 for a deficient candidate. In particular 1/10+1/11+1/12=181/660>1/4, so the displayed p=5,q=6 rejection is exact. This condition is not claimed sufficient and does not add any other duplicated length again.
- A C_5 and any DISTINCT other length l≤20 contribute at least 1/5+1/20=1/4. For v≤20, any further B-cycle has length at most twenty. A 2-connected graph other than a single cycle contains a theta: a chord or a path ear to a cycle supplies three internally disjoint paths between two vertices. Among their three pairwise sums at least one is even, because two path lengths have the same parity. In a simple graph that even cycle has length at least four and cannot be length five. Since a 3-connected graph is not a single cycle, the reviewed exclusion of a v≤20 seed containing C_5 is valid.

For Petersen, the disjoint-two-subset model has ten vertices, degree three, and fifteen edges, so m=2v−5. Distinct nonadjacent vertices overlap in one element; the two-element complement of their union is disjoint from both and is their common neighbor. Hence diameter two. For an independent terminal triple each pair is nonadjacent, and this common neighbor lies outside S. The corresponding P-set contains two and the two-copy assembly contains C_4.

The independent checker verifies all thirty independent terminal triples, their S-avoiding common-neighbor paths, and 3-connectivity of Petersen by testing every vertex deletion set of size at most two. No enumeration of the large two-copy cycle collection is needed for this rejection.

### Corrections and terminal limits

No correction to constructions.md is requested. The independence and B-3-connectivity hypotheses must remain explicit, as they are in the reviewed note. This review does not verify the full external graph-theory papers, search for another seed, prove a path-support lower bound, or produce a deficient graph. All exact checks are terminal; the full target remains unachieved.

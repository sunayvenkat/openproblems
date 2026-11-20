# Structural completion attempt for Erdős 65(ii)

## Can exact vertex elimination prove the remaining infinite class by induction?

### Takeaway
The attempted full mechanism was vertex deletion followed by adding missing edges inside its neighborhood, with the edge budget restored exactly. The natural unconditional harmonic-nonincreasing lemma is false, including for a 3-connected, girth-six graph at the exact target density. A deficiency-specific replacement remains unproved. **No complete proof or counterexample to 65(ii) was obtained.**

### Cited Findings
- The live target still has no complete attempt and compares distinct simple-cycle-length reciprocal sums at the same order and edge count as a complete bipartite graph. Checked live 15 November 2026. [Pinned target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii).
- The primary September theorem proves the comparison for sufficiently large smaller part size a, rather than for every fixed small a at sufficiently large order. [Milojević–Montgomery–Pokrovskiy–Sudakov, Theorem 1.2](https://arxiv.org/html/2609.26401v1).
- Hexagon's Hilton paper supplies the stated classical circumference/weak-pancyclicity inputs and the exact block-weight framework used in the preceding verified reductions. Its dense Theorem 2 is not an available sparse internal estimate. [Hexagon 2611.00028v1, Sections 2 and 4](https://hexagonmath.org/pdf/2611.00028v1).

### Inferences
Write C(G) for the set of distinct simple-cycle lengths, s(G)=sum_(l in C(G))1/l, and S_a=sum_(j=2)^a1/(2j). The target is the assertion that every n>=2a graph with e=a(n-a) has s>=S_a. The >= edge version is equivalent for all graphs by deleting surplus edges.

The preceding round's independently verified argument says that a least-order fixed-a counterexample, if it exists, is 3-connected, has n>=2a+1, and has minimum degree at least a+1. Edge trimming at the same minimal order permits e=a(n-a) exactly; the trimmed bad graph still satisfies the minimal-order reductions. Since its average degree is below 2a, some vertex has degree

    d=a+r,                 1<=r<=a-1.

Delete that vertex v and add r previously missing edges among its neighbors. If H is the result, then

    |H|=n-1,
    e(H)=a(n-a)-(a+r)+r=a((n-1)-a).                       (1)

Thus an appropriate completion with s(H)<S_a would contradict least order. This is a genuine full-induction mechanism if such a completion can be proved to exist for every deficient graph, at every a.

There are enough missing neighborhood edges under the badness hypothesis; their existence is not the missing step. If d<=2a-2, apply the verified small-order cap to G[N[v]], whose order is d+1<=2a-1. It gives

    d+e(G[N(v)]) <= ad/2,

so the number of missing neighbor pairs is at least d(r+1)/2>=r. If d=2a-1, the verified n=2a boundary theorem instead requires

    d+e(G[N(v)]) < a^2,

and there are at least a^2-a+1>=r missing pairs. These are consequences of prior proven inputs, not a new full harmonic theorem.

#### Exact cycle bookkeeping for one added edge

For a missing neighbor pair xy, let G_0=G-v, let D_0=C(G_0), and let P_xy be the set of lengths of simple x–y paths in G_0. Put E_xy={p+2:p in P_xy}. Then

    C(G)=D_0 union (union_(xy subset N(v)) E_xy),
    C(G_0+xy)=D_0 union {l-1:l in E_xy}.                  (2)

The first identity follows by removing v from a cycle through v; the second follows by removing the added edge from a cycle that uses it. A missing xy guarantees path lengths at least two, so the new lengths are at least three.

The exact change in harmonic mass is therefore

    sum_(l in (E_xy-1)\C(G)) 1/l
      - sum_(l in C(G)\[D_0 union (E_xy-1)]) 1/l.        (3)

It has no universal nonpositive sign. Existing cycles can retain every old length while completion introduces many new lengths of the opposite parity. For multiple added edges, replacing each by a two-edge path through v can revisit v; the resulting closed walk need not be a simple cycle. A proof cannot assume a length-preserving injection in that case either.

### Gaps
- The missing statement is the existence of **some** completion staying below S_a for every genuinely deficient minimum counterexample. The computations below refute an unconditional nonincrease assertion, not this deficient-only assertion.
- Establishing the deficient-only assertion would complete the full induction. Neither (1), availability of missing pairs, nor the set identities (2)–(3) establish it.

## Is the unconditional completion lemma actually false at the exact sparse density?

### Takeaway
Yes. There is a small exact obstruction and a stronger girth-six obstruction. The latter covers every vertex and all 294 allowed density-restoring neighborhood completions of one explicit graph. Neither graph refutes the target; both already have harmonic mass above its a=2 benchmark.

### Cited Findings
- The relevant benchmark and the use of distinct rather than repeated cycle lengths are the exact pinned conditions. [Live target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii).

### Inferences
#### Cube control

The cube Q_3 has n=8, e=12=2(n-2), and C(Q_3)={4,6,8}. Therefore s(Q_3)=13/24. Delete any vertex and add any edge between two of its three neighbors. The resulting seven-vertex graph has ten edges, exactly 2(7-2), and spectrum {3,4,5,6,7}. Its harmonic mass is 153/140, larger by 463/840. Coordinate permutations and translations of the cube account for all cases; the checker also exhaustively verifies all 24 vertex/pair choices.

This already disproves unconditional harmonic nonincrease at exact density. The following example removes the concern that this is merely a four-cycle/parity artifact.

#### One explicit projective-plane incidence graph

Over F_3, take the thirteen nonzero vectors in F_3^3 normalized so their first nonzero coordinate is 1. Use one copy as points and another as lines. Join point p to line l exactly when p dot l=0. This directly constructs a simple bipartite graph with 26 vertices, 52 edges and degree four. Any two points have one common line, and dually any two lines have one common point. In particular there is no C_4.

Order the normalized vectors lexicographically, number points 0,...,12 and lines 13,...,25, and delete exactly the matching

    (0,14), (1,13), (2,16), (3,15).

Call the resulting graph G. It has

    n=26, e=48=2(n-2),
    eight vertices of degree 3, eighteen of degree 4.

The exact checker verifies connectedness after each of the 352 deletions of zero, one or two vertices, so G is 3-connected. Its bipartition and codegrees at most one prove that every cycle has an even length in {6,8,...,26}; the saved witnesses include C_6, so its girth is exactly six. Consequently, without needing to enumerate its full spectrum,

    s(G) <= sum_(l=6,8,...,26) 1/l = 605453/720720.        (4)

For each of the 26 possible deleted vertices v, the certificate records cycles of lengths 6,8,10,12 already in G-v. For each missing neighbor pair xy, it records simple x–y paths in G-v of lengths 4,6,8,10. Adding xy closes cycles of lengths 5,7,9,11. There are

    8*3 + 18*6 = 132

such vertex/pair certificates. Each individual single-edge augmentation contains all eight distinct lengths 5,...,12 and hence has mass at least

    sum_(l=5)^12 1/l = 28271/27720.                       (5)

A degree-three deletion needs one added edge to restore (1). A degree-four deletion needs two. Every two-edge completion contains one of the certified single-edge augmentations as a subgraph, so it retains all eight certified lengths. The number of exact-density completions is

    8*binom(3,1) + 18*binom(6,2) = 24+270 = 294.

Every one has 25 vertices and 46 edges, exactly 2(25-2), and satisfies

    s(H)-s(G) >= 28271/27720 - 605453/720720
               = 129593/720720 > 0.                      (6)

The degree-four single-edge auxiliaries themselves are not exact-density graphs; they are used only as subgraphs certifying the two-edge completions. The recorded deleted vertex remains an isolated label in the checker arrays and is excluded from the mathematical order count.

The original G contains lengths 6 and 8, so s(G)>=7/24>1/4. Thus it is explicitly **not** a target counterexample. It shows that girth six, 3-connectivity, and exact density do not suffice to make local completion harmonic-nonincreasing.

#### Certificate and validation scope

`structural_completion_check.py` constructs exactly this one incidence graph and one deleted matching. It does not scan graph families or enumerate matching choices. It checks every saved cycle by distinct vertices and adjacency, the exact degree/edge counts, the projective codegrees, and all two-vertex cuts. It then constructs the 132 path certificates and proves the 294-completion conclusion by containment. Small C_5 and K_4 controls check its exhaustive spectrum routine before all cube cases are tested.

The run exited 0, with internal elapsed time approximately 0.0187 seconds and process wall time approximately 0.425 seconds. A twenty-second internal cap was present and was not reached. `structural_completion_check.json` stores the complete edge list, matching, vectors and cycle/path witnesses. All comparison arithmetic is rational. There was no timeout frontier and no unknown case among the stated completions.

### Gaps
- This is an exact obstruction to a proposed proof step, not a new solution of the listed conjecture. Priority of the particular obstruction has not been audited.
- An actual deficient graph would have stronger restrictions than these two examples. The failed unconditional lemma cannot simply be substituted for the needed deficient-only statement.

## Can deficiency-specific short-cycle structure repair the induction?

### Takeaway
One global short-cycle guard can be proved exactly: in any graph with s(G)<1/4, all five-cycles form a cactus, and short external ears across that cactus are forbidden. This explains one available local repair, but it neither controls arbitrarily long ears nor treats the shortest-cycle-at-least-six regime. It is not a full a=2 proof and therefore not a full all-a solution.

### Cited Findings
- The dense Hexagon theorem does not provide the missing sparse bound; the verified prior notes show its threshold is strictly above exact a=2 density throughout its length range. [Hexagon Theorem 2](https://hexagonmath.org/pdf/2611.00028v1).
- The sufficiently-large-a theorem retains its parameter restriction after connectivity reduction. [September primary paper, Sections 3–5](https://arxiv.org/html/2609.26401v1).

### Inferences
#### Five-cycle cactus lemma

Suppose s(G)<1/4. If C_5 occurs, no other length from 6 through 20 can occur, because 1/5+1/l>=1/4 in that range. Also C_3 and C_4 are individually impossible.

Two distinct C_5 subgraphs cannot share two or more vertices. Their union would be 2-connected and would not itself be a cycle, so it contains a theta graph. A theta has three cycles whose parities cannot all be odd; hence it has an even cycle. The union has at most ten edges, so that even length is at most ten. Together with length five this gives mass at least 1/5+1/10>1/4, a contradiction. In particular five-cycles share no edge and meet pairwise in at most one vertex.

Consider the bipartite incidence graph whose nodes are the five-cycles and their vertices. If it had a cycle, choose one of shortest length, alternating through r>=3 five-cycles C_1,...,C_r and r distinct shared vertices w_1,...,w_r, with C_i containing w_(i-1) and w_i (indices cyclically). The shared vertices in each C_i are distinct. A further incidence with one of the designated vertices would be a chord. Consecutive cycles cannot meet again, by the pair-intersection property. If nonconsecutive cycles met at another vertex, the resulting two-edge incidence shortcut, together with a shorter arc of the selected incidence cycle, would give a shorter incidence cycle. Thus nonconsecutive cycles are disjoint and consecutive cycles meet exactly at their designated vertex. This is the precise necklace used below.

At each five-cycle, the two paths between its two designated shared vertices have lengths either 1 and 4, or 2 and 3. Their positive difference is therefore 3 or 1. Choosing one arc in each C_i gives a simple outer cycle: its successive arcs meet only at the distinct designated vertices, and no arc interior meets any other selected cycle. Starting with all shorter arcs and replacing arcs in the order C_1,...,C_r produces r+1 lengths that increase strictly, by either 1 or 3 at each step. These are therefore **distinct lengths**, not merely different cycles. Each is at most 4r. Their harmonic mass alone is at least

    (r+1)/(4r) > 1/4,

a contradiction. Thus the incidence graph has no cycle. The subgraph formed by all five-cycles is consequently a cactus: its cycle blocks are exactly those five-cycles, attached in a forest pattern. This statement concerns a subgraph of G, not all of G.

#### External-ear constraint

Let K be one connected component of the five-cycle cactus, and take distinct vertices u,v of K. An external ear here means a simple u–v path P whose interior lies outside K and none of whose edges belongs to K. The edge condition matters when p=|E(P)|=1: an existing cactus edge is not an external ear. Let C_1,...,C_r be the unique chain of cycle blocks on the block-cut-tree path from u to v, omitting blocks that this path does not traverse. Then r>=1, and the entry and exit vertices in each C_i are distinct. Choose either of the two arcs between those vertices in each C_i. The chosen arcs concatenate into a simple u–v path in K. Its interior avoids P, so it closes with P to a simple cycle. As in the necklace argument, replacing the shorter arcs one at a time increases length by 1 or 3. There are at least r+1 distinct simple-cycle lengths, each at most p+4r. The excluded existing-edge case ensures no alleged length-two cycle is introduced.

If p<=4, these lengths already have mass at least (r+1)/(4r+p)>=1/4. If p>=5, all these new cycles have length at least six, so none is the already counted length five. Thus

    s(G) >= 1/5 + (r+1)/(p+4r).

In particular deficiency requires

    p > 16r+20.                                          (7)

This is a conservative bound, not a sharp ear classification. It supplies a real constraint on mixing across short-cycle blocks, rather than incorrectly adding the masses of blocks that share the same length.

At a degree-three vertex, two different five-cycles through that vertex would share an incident edge. Therefore at most one of its three incident neighbor pairs lies on a five-cycle. Choosing a different pair avoids a new C_4 under (2). But avoiding one new length does not control the remaining shifted path-length set, nor ensure s(H)<1/4. Equations (3) and (7) leave that essential issue open.

### Gaps and terminal result
- **The full target remains unresolved.** No harmonic completion lemma for genuinely deficient graphs, no exact deficient witness, no order bound, and no all-small-a cycle estimate were obtained.
- The short-cycle cactus and ear statements do not exclude arbitrarily long ears. They also leave graphs with shortest cycle at least six untouched. An a=2-only argument would still not settle the required all-a target.
- The completed result of this branch is an exact, robust counterexample to the unconditional local induction step, plus the explicitly scoped deficiency guards above. No originality claim is established.
- All source requests and computations are terminal. There is no running process, solver, scan, pending candidate or certificate job. Only `structural.md`, the focused checker and its JSON certificate were created in this new folder; prior-round folders were not edited.
- Skipped: graph-family menus, unbounded enumeration and unrelated source routes. Material risk: confusing the local-induction counterexamples with counterexamples to 65(ii), or promoting a deficient-only hypothesis to a proved theorem, would overstate the outcome.

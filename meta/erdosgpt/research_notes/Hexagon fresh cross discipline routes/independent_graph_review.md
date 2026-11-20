# Independent mathematical review of the Erdős 65(ii) reduction

## Do the target normalization and cited inputs have the required scope?

### Takeaway
**PASS, with source-access limits stated below.** I independently read `combinatorics.md`, the live target, the September primary paper, and the relevant Hexagon theorem statements and block calculation. The note correctly distinguishes a valid reduction from a complete solution. I have not silently changed that note.

### Cited Findings
- The live pinned type fixes positive n and the common edge count of G and K_(A,B), via an auxiliary positive real parameter. Its sums range over distinct cycle lengths. The page lists no complete attempts. — [Live target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii)
- The September paper's Theorem 1.2 assumes a sufficiently large smaller part, not merely sufficiently large graph order for every smaller part. Its Lemma 3.1 is a related minimum-counterexample reduction with that parameter restriction. — [Primary paper, Theorem 1.2 and Section 3.1](https://arxiv.org/html/2609.26401v1)
- The Hexagon paper lists the Brandt nonbipartite strict edge threshold and the circumference bound e<=c(b-1)/2 in Section 2. Its own Theorem 2 assumes near-quadratic density and explicit order bounds; the block-weight identity is used separately in Section 4. — [Hexagon 2611.00028v1](https://hexagonmath.org/pdf/2611.00028v1)

### Inferences

**Normalization passes.** Let a be the smaller positive bipartition size. Then n>=2a, e(K_(a,n-a))=a(n-a), and its distinct cycle lengths are exactly 4,6,...,2a. Thus its reciprocal sum is S_a=sum_(j=2)^a 1/(2j). The case a=1 has benchmark zero. Empty parts cannot enter the live positive-edge setup.

**Equality and threshold versions are equivalent, with the stated caveat.** Starting from a graph with at least a(n-a) edges, deleting surplus edges reaches equality and cannot introduce cycle lengths. Therefore an equality theorem for all graphs proves the >= threshold theorem. Conversely the threshold theorem immediately includes equality. An extracted dense 2-connected block can be kept 2-connected in the >= formulation. Trimming that block may destroy 2-connectivity; `combinatorics.md` explicitly warns of this, correctly.

**Classical hypotheses pass.** Brandt requires nonbipartiteness and a strict edge inequality; both are supplied in the small-order-cap argument. The circumference bound is used only when the assumed high edge count guarantees a cycle, so no convention about the circumference of a forest is needed. Hamiltonicity is never smuggled into a sparse graph.

For completeness, the Mantel step can be checked directly. In a triangle-free b-vertex graph, each edge uv has d(u)+d(v)<=b. Summing over edges gives sum_v d(v)^2<=be. Cauchy's inequality gives sum_v d(v)^2>=4e^2/b. For e>0 these imply e<=b^2/4, hence e<=floor(b^2/4). Thus the cap argument's strict excess over floor(b^2/4) really forces nonbipartiteness.

### Gaps
- I did not independently reprove Brandt's theorem or the general Erdős–Gallai circumference bound. Their precise statements were checked in the cited primary papers. Attempts to retrieve the original Erdős–Gallai scan timed out or were inaccessible, and an author manuscript of the weak-pancyclicity paper was inaccessible. This does not create a discovered mathematical defect, but it is a source-verification limit.
- The Hexagon deposit is not independently certified merely by appearing on that repository. This review checks the transfer and the displayed reductions, not the complete nine-page Hilton proof.

## Are the small-block, block-potential, and minimum-counterexample arguments correct?

### Takeaway
**PASS.** Every asserted reduction in `combinatorics.md` has the correct inequality direction, endpoint treatment, and graph-order condition. No mathematical correction to those arguments is required. The proof actually permits a further elementary strengthening to 3-connectivity, recorded below as a deduction, without claiming novelty.

### Cited Findings
- The relevant source ingredients are the strict Brandt threshold, the circumference edge cap, and the exact connected block weights b_i-1, including bridge blocks. — [Hexagon Sections 2 and 4](https://hexagonmath.org/pdf/2611.00028v1)
- A related reduction already appears in the September paper; the present all-a derivation should therefore not be advertised as a new published theorem without a novelty check. — [Primary paper, Lemma 3.1](https://arxiv.org/html/2609.26401v1)

### Inferences

**1. Uniform small-order cap passes for every a>=2.** Suppose b<=2a-1, s(H)<S_a, and e(H)>a(b-1)/2. The cases b<=2 are immediate from simplicity. For b>=3, write b=2r or b=2r+1. The order constraint gives a>=r+1 in both cases. Consequently a(b-1)/2>=floor(b^2/4), so H is nonbipartite. Also

    a(b-1)/2 - ((b-1)^2/4+1)
      = ((b-1)(2a-b+1)-4)/4 >= 0.

Both integer factors are at least 2. Since e(H) is strictly greater than the left density level, Brandt's strict hypothesis holds. The circumference bound yields c>a, hence c>=a+1. Brandt supplies every length 3,...,a+1. The harmonic excess over S_a is

    D_a = H_a/2 - 1 + 1/(a+1).

Here D_2=1/12 and D_(a+1)-D_a=a/[2(a+1)(a+2)]>0. The contradiction is uniform, including a=2 and a=3. Thus e(H)<=a(b-1)/2. This cap applies to arbitrary H, not only to blocks or connected graphs.

**2. Bridge additions and disconnected padding pass.** Joining components by bridges preserves the vertex set, introduces no cycle, and only increases e. The resulting connected graph has sum_i(b_i-1)=n-1, and every edge is in one block, with bridges counted as order-2 blocks. Since n>=2a>=4, no isolated order-1 block needs to be included in the connected block decomposition.

**3. The block-potential signs pass.** With p_i=a(b_i-1)-m_i,

    sum_i p_i = a(n-1)-e(G+) <= a(a-1).

If all blocks are small, the cap gives e(G+)<=a(n-1)/2<a(n-a), because n>=2a. If a large block exists but all large blocks have m_i<a(b_i-a), each large p_i>a(a-1), whereas every small p_i>=a(b_i-1)/2>0. Even one such large block contradicts the displayed potential sum. Thus a large dense bad block exists. Added bridges cannot be that block, and cannot merge old 2-connected blocks; the extracted block belongs to the original graph.

This proof correctly does not add s(B_i) across blocks. Only the inclusions of cycle-length sets are used. Shared lengths are counted once globally, as required.

**4. The boundary n=2a passes.** A bipartite graph at that order with e>=a^2 must be exactly K_(a,a), by the balanced product bound, and cannot violate the benchmark. In the nonbipartite case,

    a^2 - ((2a-1)^2/4+1) = a-5/4 > 0.

Brandt therefore applies. The circumference cap gives c>=2a^2/(2a-1)>a, and the same positive D_a excludes a violation. The strict inequality is valid already at a=2.

**5. Minimum degree and connectivity pass.** For a least-order fixed-a counterexample in the >= formulation, n>=2a+1. A vertex of degree <=a could be deleted while preserving at least a((n-1)-a) edges, n-1>=2a, and the strict harmonic violation. Thus delta>=a+1. Block extraction makes it 2-connected: otherwise the extracted bad block is proper and smaller.

**6. The separator identity and its order conditions pass.** For separator S of size r, with t>=2 nonempty pieces V_i and H_i=G[S union V_i],

    sum_i |H_i| = |G|+(t-1)r,
    sum_i e(H_i) = e(G)+(t-1)e(G[S]).

Subtracting the thresholds gives exactly

    sum_i Delta_i
      = Delta+(t-1)(e(G[S])+a(a-r)).

For r<=a and Delta>=0, the right side is nonnegative. Hence some Delta_i>=0. Each H_i is proper because another piece is nonempty. The least-order contradiction is valid only when that H_i has order >=2a; the note explicitly assumes this for every augmented piece before making the deduction. Removing that order hypothesis in general would be an error.

**7. Further deduction: a least-order counterexample is 3-connected.** The verified facts allow the order hypothesis to be recovered automatically for a two-vertex separator. Let |S|=2 and take any component V_i of G-S. Put H=G[S union V_i], b=|H|. Every vertex outside S retains all its neighbors in H, so delta(G)>=a+1 implies b>=a+2. At least one edge of H is incident with S, since G is connected. Therefore degree summation gives

    2e(H) >= (a+1)(b-2)+1.

If b<2a, the verified small-order cap gives 2e(H)<=a(b-1). But the former lower bound exceeds this upper bound by b-a-1>=1, a contradiction. Thus every augmented component has b>=2a. The verified separator identity at r=2<=a now produces a smaller counterexample. No two-vertex separator exists. Together with 2-connectivity and order >=5, this proves 3-connectivity.

This strengthening is an independently derived consequence of the reviewed argument. Its priority has not been audited, and it does not close the harmonic-spectrum problem.

### Gaps
- No flaw requiring a correction to `combinatorics.md` was found. The stronger 3-connectivity deduction is additional information, not a repair.
- Neither block compression nor separator compression bounds graph order. The 3-connected class remains infinite.

## Do these constraints complete the sparse internal estimate?

### Takeaway
**FAIL as a complete solution, PASS as an honestly scoped reduction.** I tried to push the exact constraints through the source cycle theorems. They do not establish the missing harmonic estimate, and no exact deficient graph was obtained.

### Cited Findings
- The Hexagon short-cycle theorem assumes e>=floor(n^2/4)-n+ell+1 and n>=2ell-1, for ell in {6,7,8,9,10}. — [Theorem 2](https://hexagonmath.org/pdf/2611.00028v1)
- The September paper uses a sufficiently-large-a expansion and cluster argument after its minimum-counterexample reduction; those parameter hypotheses remain present. — [Sections 2–5](https://arxiv.org/html/2609.26401v1)

### Inferences

At a=2 the exact unresolved estimate can now be written in the narrower necessary class:

> Every 3-connected simple graph G with n>=5, delta(G)>=3, and e(G)>=2n-4 has sum of reciprocal distinct simple-cycle lengths at least 1/4.

A full proof of this assertion would close the a=2 part, but would still leave other small a. A violating graph would refute the full target. If such a least-order a=2 graph existed it would contain neither a triangle nor a 4-cycle, since either length alone reaches or exceeds 1/4. That observation supplies no bound on its order or sufficient harmonic mass from longer cycles.

The dense Hexagon theorem does not reach even an exact-threshold a=2 graph at any order: its edge threshold minus (2n-4) is

    floor(n^2/4)-3n+ell+5
      = floor((n-6)^2/4)+ell-4 > 0

for every ell>=6. Its order hypothesis cannot repair this strict edge deficit. A least-order threshold counterexample may be taken at exact edge count: delete surplus edges, and minimality plus the reviewed reductions then apply anew. This does not preserve a previously extracted block's 2-connectivity, so the two statements must not be confused.

For general a, the remaining full estimate is

> For every a>=2 and every 3-connected simple graph of order n>=2a+1 with delta>=a+1 and e>=a(n-a), prove s(G)>=S_a,

or find one exact violation. The September theorem supplies sufficiently large a; no all-small-a completion, uniform order bound N(a), or finite witness was produced here. Minimum degree and 3-connectivity alone do not imply the almost-complete pairs required by the available source proof. Assuming that implication would insert the missing structural theorem.

The C_6 example in `combinatorics.md` correctly refutes only the attempted all-a extension of the September paper's weaker edge threshold. At a=2 it has 6>5 edges relative to that proposed threshold but only 6<8 relative to the actual n=6 target. It is not a conjecture counterexample.

**Author-scope check only for my own algebra note.** The Cayley-subdivision arguments in `algebra.md` are conditional obstructions for the stated source families. They neither imply the universal estimate above nor classify arbitrary covers. This is an author scope check, not an independent validation of that separate note, and no novelty claim is made for it.

### Gaps
- Full goal remains unachieved. This review must not be reported as a complete proof, a finite reduction of the infinite problem, or a counterexample.
- Terminal state: this assigned review is finished. No agent was spawned, no solver or script was launched, no numerical menu ran, no external submission was made, and no task-related process or source request is pending.
- Skipped: original-proof reconstruction of the classical theorems and a novelty-priority audit. Material risk: presenting threshold reduction or 3-connectivity as the missing internal harmonic estimate would overstate the result.

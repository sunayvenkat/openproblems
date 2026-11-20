# Fresh combinatorics route: Erdős 65(ii)

## What is the exact live target, and what has already been proved?

### Takeaway
The live target is the fixed-order, fixed-edge-count comparison with a complete bipartite graph. It remains unattempted on the live card. A September 2026 primary paper proves the comparison for sufficiently large smaller bipartition size, leaving an unbounded-order problem for small sizes. No complete new solution or counterexample was obtained here. [Live target](https://conjectures.io/problems/erdos65-erdos-65-parts-ii); [primary paper](https://arxiv.org/abs/2609.26401).

### Cited Findings
- The pinned target quantifies every positive real k, every positive order n, every n-vertex simple graph G with e(G)=kn, and every complete bipartite graph K_(a,b) with a+b=n and ab=kn. It compares sums over **distinct cycle lengths**, not over individual cycles. The page says nobody has attempted the target. Checked live 15 November 2026. [Target, displayed Lean type](https://conjectures.io/problems/erdos65-erdos-65-parts-ii).
- Milojević, Montgomery, Pokrovskiy and Sudakov prove the comparison for all sufficiently large smaller part sizes. Their stronger edge threshold in that range is e(G)>(a-1)(n-a+1). The parameter threshold is not made into an explicit small integer. [Primary paper, abstract and Theorem 1.2](https://arxiv.org/html/2609.26401v1).
- The selected Hexagon input is Tang's *Hilton's conjecture on cycle multiplicities*. Its Section 4 uses the exact block weights b_i-1, whose sum is n-1 after joining components by bridges. Its stated new theorem concerns dense Hamiltonian graphs; that theorem does not directly cover the sparse fixed-a regime here. [Hexagon 2611.00028v1, Theorems 1–2 and Section 4](https://hexagonmath.org/pdf/2611.00028v1).
- Relevant classical inputs, restated with precise hypotheses in both sources, are Brandt's theorem that a nonbipartite b-vertex graph with more than (b-1)^2/4+1 edges has every cycle length from 3 to its circumference, and the Erdős–Gallai circumference edge bound e<=c(b-1)/2. [Hexagon, Section 2](https://hexagonmath.org/pdf/2611.00028v1); [primary September paper, Theorems 2.5–2.6](https://arxiv.org/html/2609.26401v1).

### Inferences
Write

    C(G) = { l >= 3 : G contains a simple cycle of length l },
    s(G) = sum_(l in C(G)) 1/l,
    S_a = sum_(j=2)^a 1/(2j) = (H_a-1)/2.

Taking a=min(a,b) rewrites the full target as follows:

> For every integer a>=1, every n>=2a and every n-vertex simple graph with e(G)=a(n-a), prove s(G)>=S_a.

The case a=1 is immediate because S_1=0. It is equivalent to replace the edge equality by e(G)>=a(n-a): delete surplus edges to reach equality, and note that deleting edges cannot introduce a cycle length. This equivalence is essential when using bridge additions or extracting a dense block. It avoids treating an incorrectly matched edge count as a witness.

### Gaps
- No argument here supplies the missing all-small-a theorem, an explicit threshold covering all remaining a, or a genuine finite counterexample.
- No originality or exhaustive priority claim is made for the reductions below. In particular, the September paper's Lemma 3.1 already gives a closely related minimum-counterexample connectivity reduction under its sufficiently-large-a hypothesis. The Hexagon paper itself does not state the all-a harmonic block compression below. [September paper, Section 3.1](https://arxiv.org/html/2609.26401v1); [Hexagon Section 4](https://hexagonmath.org/pdf/2611.00028v1).
- The original Brandt DOI and original Erdős–Gallai PDF were requested but were not retrieved by the web tool. Their exact theorem statements were checked in the two primary papers above; this is not an independent rereading of the original proofs.

## Can cycle-preserving articulation sums produce a full counterexample?

### Takeaway
No articulation construction can turn graphs without a dense bad block into a counterexample. The following uniform extraction proof works for every integer a>=2, including the small parameters left by the asymptotic paper. It is a reduction, not a solution of Erdős 65(ii).

### Cited Findings
- Adding bridges between components creates no new simple cycles. Every simple cycle is contained in one block, and the block weights of a connected graph satisfy sum_i(b_i-1)=n-1. The Hexagon proof explicitly uses these facts in its dense-cycle problem. [Hexagon 2611.00028v1, Section 4, equations (10)–(11)](https://hexagonmath.org/pdf/2611.00028v1).
- Brandt's theorem starts at length **3**, provided the graph is nonbipartite and the strict edge threshold is met. Neither Hamiltonicity nor an unproved even-cycle interpolation is substituted into the argument below. [September primary paper, Theorem 2.5](https://arxiv.org/html/2609.26401v1).

### Inferences
#### Uniform small-order cap

Fix a>=2. If H has b<=2a-1 vertices and s(H)<S_a, then

    e(H) <= a(b-1)/2.                                      (1)

For b=1 or b=2 this follows directly from simplicity. For b>=3, suppose instead that e(H)>a(b-1)/2. Since b<=2a-1, integer parity gives

    a(b-1)/2 >= floor(b^2/4).

For example, for b=2r+1 use a>=r+1, and for b=2r use a>=r+1. Mantel's theorem therefore makes H nonbipartite. Also

    a(b-1)/2 - [(b-1)^2/4+1]
      = [(b-1)(2a-b+1)-4]/4 >= 0,

because both factors in the product are at least 2. Brandt's strict edge hypothesis holds. Erdős–Gallai gives a circumference c>a, so c>=a+1. Consequently

    s(H) >= sum_(j=3)^(a+1) 1/j = H_(a+1)-3/2 > S_a,

a contradiction. The final strict inequality holds uniformly: its difference is

    D_a = H_a/2 - 1 + 1/(a+1),
    D_2 = 1/12,
    D_(a+1)-D_a = a/[2(a+1)(a+2)] > 0.

Thus (1) follows from the cited classical inputs with all small parameters accounted for.

#### Uniform block extraction

Suppose G has n>=2a vertices,

    e(G) >= a(n-a),        s(G) < S_a.                     (2)

Join distinct components by bridges, retaining all vertices, to obtain G+. Its cycle spectrum is unchanged and its edge count only increases. Let its blocks have orders b_i and sizes m_i, including bridges as order-2 blocks. Set

    p_i = a(b_i-1)-m_i.

Then

    sum_i p_i = a(n-1)-e(G+) <= a(a-1).                   (3)

Each block inherits s(B_i)<S_a because its cycle lengths form a subset of C(G+). There is **no summation of harmonic cycle masses over blocks**; repeated lengths in different blocks are counted only once globally.

If all b_i<2a, (1) gives

    e(G+) <= a(n-1)/2 < a(n-a),

contradicting (2). If some block is large, but every large block has

    m_i < a(b_i-a),

then each large block has p_i>a(a-1); every small block has p_i>=a(b_i-1)/2>0. This contradicts (3). Hence some block B satisfies

    |B| >= 2a,
    e(B) >= a(|B|-a),
    s(B) < S_a.                                           (4)

Since |B|>=4, B is a genuine 2-connected block, not a bridge. Every added bridge is itself an order-2 block, so B already belongs to the original G. If an exact-edge witness is wanted, delete surplus edges inside B to reach a(|B|-a); the harmonic violation remains. The trimmed witness need not remain 2-connected, which is why the reduction uses the equivalent >= threshold version for 2-connected inputs.

This proves a global extraction statement, without a bound on the number of pieces, their sizes, shared cycle lengths, or disconnected padding. It eliminates cycle-preserving articulation assembly as a way around the unresolved 2-connected case.

### Gaps
- Equation (4) does not bound |B| in terms of a. It therefore does not reduce the remaining target to a finite census.
- The 2-connected graph in (4) can still have unbounded order, high girth, and no useful complete-bipartite structure. The block identity alone does not control its internal cycle spectrum.

## Does a further uniform compression close the small-a regime?

### Takeaway
Further exact reductions impose minimum degree and restrict small separators, but they still leave unbounded-order 2-connected graphs. The attempted finite-kernel route has a precise unresolved step; no scan or solver was launched to disguise that step as a solution.

### Cited Findings
- The September proof uses expansion and almost-complete-pair clusters after its connectivity reduction, with a sufficiently-large-parameter hierarchy. Its cycle interpolation tools contain quantitative lower-size hypotheses. Removing those hypotheses is not justified by the block computation. [Primary paper, Sections 2–5](https://arxiv.org/html/2609.26401v1).
- The Hexagon result's block calculation treats bounded short lengths in a graph whose density is near the quadratic Turán threshold; it is not an all-order sparse-cycle-spectrum theorem. [Hexagon 2611.00028v1, Theorem 2 and Section 4](https://hexagonmath.org/pdf/2611.00028v1).

### Inferences
#### Minimum degree of a smallest fixed-a counterexample

Work with the equivalent >= threshold formulation, and choose a counterexample of least order for a fixed a>=2, if one exists. The boundary n=2a is impossible. A bipartite graph at that order and density is exactly K_(a,a), which has harmonic sum S_a. A nonbipartite graph has at least a^2 edges, and

    a^2 > (2a-1)^2/4+1.

Brandt applies; Erdős–Gallai gives circumference at least a+1. The strict harmonic comparison proved above is again a contradiction.

Thus n>=2a+1. If a vertex v has degree at most a, then

    e(G-v) >= a(n-a)-a = a((n-1)-a),

and deleting v introduces no cycle length. This would give a smaller counterexample. Therefore a smallest fixed-a counterexample must have

    n >= 2a+1,       delta(G) >= a+1,

and must be 2-connected by block extraction.

#### Separators of size at most a

Let S have size r<=a, and suppose G-S splits into nonempty pieces V_1,...,V_t with no cross edges, t>=2. Suppose every H_i=G[S union V_i] has at least 2a vertices. Define

    Delta   = e(G)-a(|G|-a),
    Delta_i = e(H_i)-a(|H_i|-a),
    e_S     = e(G[S]).

Direct edge and vertex accounting yields the exact identity

    sum_i Delta_i
      = Delta + (t-1)[e_S+a(a-r)].                         (5)

If Delta>=0 and r<=a, at least one Delta_i>=0. Because C(H_i) is a subset of C(G), a harmonic violation survives in that smaller induced graph. Thus a smallest counterexample has no such separator whose augmented pieces all meet the 2a order condition. This does not cover small augmented pieces; ignoring that condition would be an incorrect compression.

#### Why the published stronger threshold cannot simply be made all-a

The tempting assertion

    e(G)>(a-1)(n-a+1)  =>  s(G)>=S_a   for every a>=2

is false. At a=2, C_6 has six vertices and six edges, so e=6>5=(a-1)(n-a+1), whereas s(C_6)=1/6<1/4=S_2. This is an exact counterexample to the attempted extension only. It is **not** a counterexample to Erdős 65(ii), whose a=2 edge threshold at n=6 is 8.

#### Full-goal stopping point

To complete the selected target through this bridge, one must still prove

> For every remaining small a, every 2-connected graph of order n>=2a+1, minimum degree at least a+1, and size at least a(n-a) has harmonic cycle mass at least S_a,

or produce a graph violating it. Neither a uniform order bound N(a), a cycle-spectrum theorem proving this assertion, nor an exact finite violating graph has been found. Articulation sums, separators covered by (5), degree pruning, and the published sufficiently-large-a result do not supply that missing statement.

### Gaps
- **Objective unachieved:** no new complete solution of a live-open catalogue target.
- No original-proof claim is made for the classical ingredients or for structurally similar reductions already present in the September paper. The all-a derivations above are explicit checked consequences, not an established novelty claim.
- Terminal state: all source requests have returned; no process, solver, candidate-verification job, or terminal session is running. No new computation script was needed or created. No repeated SRG, Ramsey, C4-monotonicity, centroid-switch, or Sidon menu was run.
- Skipped: unbounded graph enumeration and unrelated source families. Remaining risk: treating a correct reduction as a full solution, or forgetting the order conditions in the separator reduction, would overstate the result.

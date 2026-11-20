# Fresh target audit: balanced colourings and polarity stability

## Which candidate is actually still open?

### Takeaway
Erdős 617 is still presented as an open, full-bounty problem on its live Conjectures.io page. This investigation did not solve it. Three initially plausible alternatives were already approved and were excluded before any mathematical claim was made.

### Cited Findings
- The literal target is: for every integer r >= 3 and every r-colouring of the edges of K_(r^2+1), there is a set of r+1 vertices omitting some colour. The live page says that nobody has attempted the complete proof or refutation; it lists two partial contributions. — [Live target](https://conjectures.io/problems/erdos617-erdos-617)
- Green 40's radius-two target f(2)=1 is approved, with a stated approval date of 16 September 2026. It cannot qualify as a genuinely new solution of a still-open target. — [Live Green 40 page](https://conjectures.io/problems/green40-green-40-f-two-eq-one)
- Erdős 653, the asymptotic number of distinct per-vertex distance counts, is already approved, with a stated approval date of 16 September 2026. — [Live 653 page](https://conjectures.io/problems/erdos653-erdos-653)
- Erdős 944, arbitrary edge-deletion resilience in vertex-critical graphs, is already approved, with a stated approval date of 15 September 2026. — [Live 944 page](https://conjectures.io/problems/erdos944-erdos-944)

### Inferences
- A null status in the local catalogue does not establish that a target is open. Here three null-status candidates were already solved on the live pages. — [653](https://conjectures.io/problems/erdos653-erdos-653); [944](https://conjectures.io/problems/erdos944-erdos-944); [Green 40](https://conjectures.io/problems/green40-green-40-f-two-eq-one)

### Gaps
- No full proof or counterexample for 617 was obtained. No priority claim is made for the restricted observation below.

## Does published Hexagon polarity stability supply the missing bridge?

### Takeaway
No. The proposed connection between balanced colourings and finite-plane completion fails on explicit hypotheses: the Hexagon theorem assumes C4-freeness and a different exact vertex count. The balanced-colouring condition supplies an independence bound, not C4-freeness.

### Cited Findings
- Hexagon 2611.00176v1, Theorem 1.3, assumes a C4-free graph F on q^2+q vertices with m0-b edges, where m0 = q(q+1)^2/2-q, b is a nonnegative integer, q is even, and q >= 10^18(b+1)^16. Its conclusion embeds F into a one-point deletion of an orthogonal polarity graph. The containing projective plane need not be Desarguesian. — [Full paper, pp. 1–3](https://hexagonmath.org/pdf/2611.00176v1)
- The same source's supersaturation theorem assumes q^2+q vertices and at least m0+1 edges; it gives 12 N_C4(G) >= q-1 for even q >= 1600. This is a four-cycle count, not a statement about an independence cap or balanced colourings. — [Theorems 1.1–1.3](https://hexagonmath.org/pdf/2611.00176v1)
- The existing 617 partition contribution supplies partitions, a hole budget, vertex-transfer inequalities, and per-colour surplus t_j >= r-1. Its authors explicitly distinguish the stronger unproved per-colour target choose(r,2)+1. It states that sum_j t_j = r*choose(r,2) is a conservation law and does not give the missing strict aggregate contradiction. — [Contribution sources and limits](https://github.com/conjectures-io/conjectures-contribution/blob/main/contributions/erdos-617/a42828d35af07fc6555806b68d2bbf20eebcf3bdadce894a8d038dd07e09205e/sources.md)
- A separate public contribution already contains affine-plane balanced colourings at square order, a pentagon bound, and a link reformulation. These cannot be claimed as newly supplied groundwork. — [Live contribution listing](https://conjectures.io/problems/erdos617-erdos-617); [Affine-plane contribution](https://github.com/conjectures-io/conjectures-contribution/tree/main/contributions/erdos-617/f3cefb14b528f374f07797e2b23204f122818ee4f8da769ed1e529ecaf6972b4)

### Inferences
- For a hypothetical balanced colouring, each colour graph G_c merely has alpha(G_c) <= r. This is exactly the negation of an (r+1)-set avoiding c. It does not impose a restriction on four-cycles. — [Literal target](https://conjectures.io/problems/erdos617-erdos-617)
- In the affine-plane colouring described below, every unmerged colour graph is q disjoint copies of K_q. For q >= 4 it contains C4s. Thus even the standard square-order model violates the source's central C4-free hypothesis. This is a direct consequence of the construction, not a new published theorem. — [Prior affine-plane framework](https://github.com/conjectures-io/conjectures-contribution/tree/main/contributions/erdos-617/f3cefb14b528f374f07797e2b23204f122818ee4f8da769ed1e529ecaf6972b4)
- Replacing r^2+1 by q^2+q, adding vertices, deleting edges, or assuming a bounded exceptional set would change or add hypotheses. No theorem establishing one of those reductions was found. — [Full target](https://conjectures.io/problems/erdos617-erdos-617); [Exact Hexagon hypotheses](https://hexagonmath.org/pdf/2611.00176v1)

### Gaps
- There is no justified map from an arbitrary balanced colouring to a near-extremal C4-free graph satisfying the precise Hexagon hypotheses. Without this, the polarity-completion theorem is not reusable for this target.
- No uniform classification of arbitrary balanced colourings as affine-plane colourings was proved. Assuming such a classification would assume away the main difficulty.

## What does the exact affine-plane proof attempt establish?

### Takeaway
The standard affine-plane colouring at q^2 vertices, with two directions merged, cannot be extended by one vertex while retaining balancedness for q >= 3. This restricted observation is a complete elementary argument, but it does not settle the target, and its novelty has not been established.

### Cited Findings
- The square-order affine-plane construction is already a public partial contribution to 617. The proof below uses that prior framework and is recorded only to make the boundary of the attempted transfer explicit. — [Existing affine-plane contribution](https://github.com/conjectures-io/conjectures-contribution/tree/main/contributions/erdos-617/f3cefb14b528f374f07797e2b23204f122818ee4f8da769ed1e529ecaf6972b4)

### Inferences

Let q >= 3 be a prime power. The affine plane over F_q has q^2 points and q+1 directions. Give every pair the colour of its direction, then merge two directions into one colour. There are now q colours. Every set of q+1 points determines every direction: for a fixed direction, its q parallel lines partition the plane, so two points lie on one such line by pigeonhole. Therefore the resulting q-colouring is balanced at order q^2. This is the prior construction cited above.

Suppose that a new vertex v could be added to this particular colouring, preserving balancedness. For each unmerged colour c, let N_c be the old vertices joined to v in colour c. The old colour-c graph consists of q disjoint lines, each inducing K_q. If N_c contains no whole colour-c line, choose from each of its q lines a point outside N_c. The q chosen points have no colour-c edge between them, and none has a colour-c edge to v. Together with v they form q+1 vertices avoiding c, a contradiction. Hence N_c must contain a whole line L_c in direction c.

There are q-1 >= 2 unmerged colours. Choose two, c and d. Their lines L_c and L_d have different directions and intersect at an old point x. The edge vx must then have both colours c and d, which is impossible. Consequently this specific square-order colouring has no balanced one-vertex extension.

This argument concerns only colourings whose restriction to the old q^2 vertices is the specified affine-plane colouring. The full 617 target quantifies over every colouring of K_(r^2+1), for every r >= 3. It does not assert that some r^2-vertex restriction has this form. The restricted result is therefore not a full solution. — [Full quantifiers](https://conjectures.io/problems/erdos617-erdos-617)

### Gaps
- The missing universal structural reduction remains entirely unproved. The Hexagon stability theorem does not supply it.
- No finite search, numerical menu, external submission, Lean build, or publication was performed. The affine-plane observation was checked symbolically; it is not presented as new mathematics or as fulfillment of the user's complete-solution requirement.
- Catalogue scanning was stopped after this exact framework exclusion; no replacement source-target connection is being invented.

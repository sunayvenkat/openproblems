# Hexagon graph frameworks and Erdős 151

## Can the weighted 67-vertex route produce a complete finite refutation?

### Takeaway

The proposed weighted core would be a complete counterexample if found and certified. No such core was found here; the specific new 306-vertex Hexagon source was instead excluded in full, including every induced subgraph and every independent-twin blow-up.

### Cited Findings

- [Erdős 151](https://conjectures.io/problems/erdos151-erdos-151) asks whether the minimum vertex set meeting all inclusion-maximal cliques of size at least two is at most n−H(n), where every triangle-free n-vertex graph has an independent set of size H(n). The exact definitions are in the [primary formal statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/151.lean).
- The accepted finite bridge in the parent round uses R(3,13) <= 68, with its primary references collected in [Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf). A 67-vertex core with one weight 2, the other weights 1, and maximum weighted clique-free set at most 12 would expand to a 68-vertex graph with beta <= 12 < H(68). This round treats the stated Ramsey bound as the previously established input; it did not re-prove it.
- The parent already proved the five-colouring, degree, edge-Ramsey and triangle-free clique-hitting-spanner filters. Their exact statements and completed searches are preserved in [the prior round's README](../Open%20Hexagon%20witness%20attacks/counterexamples/README.md). The old root repair scripts and fresh seed-audit script were read before any new code; none was rerun.

### Inferences

Write beta(G)=n−tau(G), equivalently the largest set containing no nontrivial maximal clique of G. If R is a triangle-free spanning subgraph of G with an edge in every nontrivial maximal clique of G, then every independent set in R is clique-free for G. Consequently beta(G) >= alpha(R) >= H(n). Constructing such an R excludes a candidate; failure to construct one proves nothing by itself.

For an independent-twin expansion, every maximal clique uses at most one clone of each original vertex and projects onto a maximal clique of the core. The complete bipartite lift of every edge of a triangle-free clique-hitting spanner remains triangle-free and still hits every maximal clique. Thus this sufficient condition survives all positive integer independent-twin weights, including the one-weight-2 target.

The weighted neighbourhood condition is exact: if vertex v has weight 2 and all others weight 1, a putative weighted maximum <=12 forces every neighbour of v to have unweighted degree <=11. Any degree-12 neighbour has a clique-free neighbourhood of weighted size 13. This is a necessary condition, not a synthesis construction.

### Gaps

- The general 67-vertex weighted route is not disproved. Only the exact SRG306 source family below is excluded.
- No source independence upper bound was imported or used. No universal conclusion follows from a timed-out solver or a finite random search; no induced graph search was launched in this phase.

## What does the new SRG306 framework actually permit?

### Takeaway

The new graph of Hexagon 2610.00194 has sufficiently rigid fibre structure to admit a complete source-family exclusion. An independently checked 7,500-bit certificate colours its cross graph without monochromatic triangles, and a short argument converts that certificate into a clique-hitting spanner for every induced subgraph.

### Cited Findings

- [Anton Kovaľ, Hexagon 2610.00194v1](https://hexagonmath.org/2610.00194v1), Section 5, constructs an srg(306,55,4,11) from the 300 nonsquare points of a quadratic space over F5 and six points of a singular line L. Its [downloadable PDF](https://hexagonmath.org/pdf/2610.00194v1) and [source manifest](https://hexagonmath.org/api/v1/works/2610.00194v1/source) were read and saved locally. The same paper's graphs of orders 400,576,784,1296 are different constructions and are not covered by the exclusion proved here.
- Construction 5.1 uses Q(y)=y0^2+y1*y2+y3*y4 and B(y,z)=2*y0*z0+y1*z2+y2*z1+y3*z4+y4*z3. A nonsquare point y has a unique perpendicular point P(y) on L. The line m_y through y and P(y) contains five nonsquare points; these form 60 disjoint K5 fibres. Each of the six values of P(y) has ten fibres. A main point sees exactly its attached P(y) on L. These source statements were independently reconstructed and checked in [build306.py](build306.py), with the result in [srg306_verified.json](srg306_verified.json).
- The independent reconstruction matches the paper's exact graph6 SHA256: `68139471b37b8747c0387b6564949da70243b689eaff7b0c40394fe0621666f4`. Every pair was checked for the stated degree and common-neighbour parameters. The verified graph is [srg306_55_4_11.g6](srg306_55_4_11.g6).
- Distinct fibres in the same attached class are nonadjacent. Two fibres in different attached classes are joined by a perfect matching: in the coordinates y+aP(y), z+bP(z), orthogonality is a linear equation in a,b with both coefficients nonzero. This was also checked for every such pair of fibres in [the reconstruction certificate](srg306_verified.json).
- Let H be the 300-vertex graph retaining only edges between different attached classes. It has 7,500 edges and 10,000 triangles and is K4-free. The full 306 graph has exactly 10,000 maximal K3s and 61 maximal K6s. These are exact computations, checked by two different clique routines in [srg306_spanner_checks.json](srg306_spanner_checks.json) and [srg306_exclusion_verified.json](srg306_exclusion_verified.json).
- [srg306_cross_NAE.json](srg306_cross_NAE.json) assigns a bit to each of the 7,500 edges of H. Every one of the 10,000 triangles contains both bits. The independent verifier checks both colour subgraphs for triangle-freeness directly, without trusting the local-search outcome or its incremental counts. The generating bounded run found the certificate at its first seed after 2,684 flips; no UNSAT assertion was used. Source and certificate checks are executable with [verify306_exclusion.py](verify306_exclusion.py).

### Inferences

**Theorem: no induced subgraph of this exact SRG306, and no independent-twin blow-up of such a subgraph, can refute Erdős 151.**

Let S be any set of source vertices, and let G be its induced graph. Use the verified edge colouring of H and construct a spanning subgraph R of G as follows:

1. Retain all colour-1 cross edges whose endpoints lie in S.
2. In each retained K5 fibre with at least two vertices, retain one edge.
3. If at least two points of L are retained, retain one edge of that retained L clique.
4. Retain every edge that is itself a maximal clique of G.

First consider triangle-freeness before step 4. The retained cross graph is triangle-free by the certificate. A chosen fibre edge has no common outside main neighbour, because adjacency between fibres is a matching. Within its own fibre only one edge was chosen. No edge from a main point to L was retained before step 4, so no special point creates a triangle. Only one edge inside L was chosen. Step 4 cannot introduce any triangle: an edge belonging to a triangle of G is not a maximal two-vertex clique of G. Thus R is triangle-free.

Next classify the maximal cliques of G. A clique using main points from at least two attached classes has at most one vertex in each fibre and in each attached class, and contains no point of L. It is a clique of H. Since H is K4-free, a nontrivial maximal such clique is an edge or a triangle. Edges are hit at step 4; triangles are hit at step 1 because both colours occur. A clique using a fibre and its attached special point, when present, is contained in that fibre together with that point; its maximal version is hit at step 2 if it contains at least two main points, or at step 4 if it is an edge. The remaining nontrivial maximal clique lies in L and is hit at step 3. There are no other types: same-class distinct fibres have no edges, and a main point sees only its own special point. Hence R hits every nontrivial maximal clique of G. The preceding beta/H argument proves the theorem. Independent-twin expansion preserves the spanner, as proved in the first section.

The independent checker uses its own graph6 decoder and a bitset maximal-clique algorithm. It verifies the structural hypotheses, the full two-colour certificate, cross K4-freeness, and direct spanner constructions for the complete source, a 67-vertex induced example, and a false-twin-expanded example. These examples test the implementation; the theorem for every S follows from the argument, not from sampling.

Two weaker analytic filters were derived before finding the full certificate and remain useful for related sources:

- With main vertices in at most five attached classes, put those class labels into C5 and retain cross edges on C5 pairs. Every triangle uses three distinct class labels and hence has a retained edge; the same fibre/L/maximal-edge augmentation yields a spanner. This excludes every such induced subgraph without the large certificate.
- With all six classes, any partition of the labels into two triples works if neither triple is the class-type of a maximal cross triangle. Retain all cross edges between the two parts and apply the same augmentation. Thus a counterexample escaping this pattern would require maximal cross triangles in at least ten distinct class-triple types, one from each complementary pair. For this source the full certificate is stronger and removes even that remaining case.

The direct special-orbit route also fails by degree alone: if all six L vertices are retained in a graph of maximum degree at most12, each attached class contributes at most7 main vertices. Such a graph has at most48 vertices and cannot be the required 67-core. A naive fibre quotient is also invalid: it changes perfect matchings into adjacency between quotient vertices and does not preserve maximal cliques or weighted beta.

### Gaps

- This is a complete exclusion of one newly published source family, not a complete solution or refutation of 151.
- Other new SRGs, other induced structures, and non-twin contractions are not covered. In particular, [Hexagon 2610.00208v1](https://hexagonmath.org/pdf/2610.00208v1) constructs graphs on160,232,261,280 vertices by different cross-ratio/orbital rules; no corresponding full exclusion or weighted witness was established here.

## What exact next constraint avoids repeating this dead end?

### Takeaway

Do not synthesize or sample weighted 67-cores inside this SRG306: they are all excluded. A genuinely different source must first pass the generic triangle-free clique-hitting-spanner test; a colouring timeout is unknown and must not be promoted to a witness.

### Cited Findings

- The new multi-orbit fusion framework in [2610.00194v1](https://hexagonmath.org/2610.00194v1) and the cross-ratio framework in [2610.00208v1](https://hexagonmath.org/pdf/2610.00208v1) are exact finite constructions, not general independence or clique-transversal theorems. Their numerical parameters alone cannot be substituted for a weighted beta certificate.
- The precise general prefilter and its distinction from edge-Ramsey are recorded in [the prior README](../Open%20Hexagon%20witness%20attacks/counterexamples/README.md). For K4-free graphs the triangle-free clique-hitting-spanner test is equivalent to a red/blue edge colouring with no monochromatic triangle; for graphs with larger maximal cliques the direct test is stronger than the edge-Ramsey necessary condition.

### Inferences

**A safe incidence-two NAE rule.** Every 3-uniform hypergraph in which each vertex lies in at most two hyperedges is 2-colourable without a monochromatic hyperedge. In particular, a graph in which each edge belongs to at most two triangles cannot pass the necessary edge-Ramsey filter.

Here is a proof that does not rely on unsafe degree-two peeling. Form a dual multigraph with one node for each hyperedge. A variable occurring twice becomes an edge joining the corresponding nodes; a variable occurring once becomes a half-edge. Each node has exactly three incidences. Take two copies and join corresponding half-edges, obtaining a cubic multigraph. Its number of vertices is even. Add an arbitrary dummy perfect matching on its vertices, allowing parallel edges, to make a 4-regular multigraph. Every component has an even-length Euler circuit. Colour its successive edges alternately red and blue. Every vertex has two edges of each colour. Deleting the dummy matching leaves each original cubic node with either one or two red edges, so it sees both colours. Restrict the resulting colours to the variables of the first copy. This is the required hypergraph colouring.

For a new source, a precise first synthesis constraint is therefore: its selected triangle incidence system must be non-NAE-colourable; if every selected edge has triangle incidence <=2, reject immediately. At larger incidence one must actually verify a colouring or an exact non-colourability certificate. Even exact non-colourability only clears a necessary filter; the weighted clique-free maximum must still be proved <=12 to finish the finite 151 refutation.

All launched computations completed. There are no pending process handles or unverified numerical candidates in this phase. The active full open-problem goal remains unresolved.

### Gaps

- No alternative source has yet yielded an admissible 67-core with weighted beta <=12.
- No new finite problem was declared solved. The source-family exclusion should prevent repeated unsuccessful work while the full-goal search continues elsewhere.

# Audit of the complete Hexagon combinatorics archive

Audit date: 15 November 2026. Input: `hexagon-all-works.json` (999 unique works) and `live-catalog.json` (330 catalogue records, 288 with null status). I read the title and complete abstract of all **164 works whose primary subject is math.CO**. There are 248 works including cross-listed math.CO; the other 84 overlap the geometry, algebra, matrix and theoretical computer science audit assigned separately. This is an abstract-level audit of all 164, followed by selected proof reading, not a claim to have verified 164 proofs.

**Outcome:** no complete new implication for a currently open catalogue problem was established in this audit. The exact gaps below are substantive mathematical gaps. The catalogue remains the authority for its precise target; a related conjecture, finite parameter case, or asymptotic with an insufficient constant is not a solution.

## Priority targets and exact transfer checks

### 624: panchromatic Boolean downsets

Current target: [Conjectures.io 624](https://conjectures.io/problems/erdos624-erdos-624). A colouring of all subsets of an n-element ground set with n colours must display every colour on the subsets of every H(n)-set. The target is H(n) − log₂ n → infinity.

Closest Hexagon inputs: [2610.00694v3](https://hexagonmath.org/pdf/2610.00694v3), derivative controls and Boolean completion, and [2610.00514v1](https://hexagonmath.org/abs/2610.00514v1), a local-degree cap. I read the first paper's statement and its potential/derivative mechanism. These bound the number of relevant coordinates of a Boolean function **assuming a bound on its real Fourier degree**. The panchromatic condition gives no such global degree bound for a colour indicator. On a restriction to H coordinates the degree is at most H, but the relevant-coordinate count is itself at most H, making a bound of order 2^H vacuous. This does not supply the missing factor tending to infinity in the subset count.

Useful exact reformulation: form a hypergraph whose vertices are subsets A of size at most h and whose edges are the 2^h subsets of each h-set Y. Its polychromatic number must be less than n whenever n is a fixed positive fraction of 2^h and h is sufficiently large. The desired statement is equivalent to p(h)/2^h → 0, where p(h) is the largest permissible ground-set size. The relevant-variable theorem does not prove this uniform polychromatic bound. Finite SAT instances do not settle this asymptotic target.

### 13, general: ordered divisor-sum-free density

Current exact target: [Conjectures.io 13 general](https://conjectures.io/problems/erdos13-erdos-13-variants-general). It quantifies every natural r, and the summands b₁,…,bᵣ may repeat. There is no distinctness condition. The required upper bound is N/(r+1)+O_r(1).

Closest substantial finite-uniform input: [2610.00607v1](https://hexagonmath.org/abs/2610.00607v1), the complete four-uniform Erdős matching conjecture. A divisor-sum-free set is an independent set in an ordered arithmetic relation with repetitions. It is not a four-uniform hypergraph of bounded matching number. Even r=3 would require a new reduction; the all-r target would still remain. No injection or density comparison from the arithmetic relation to the matching theorem was found. Replacing repeated summands by distinct summands would weaken the hypothesis incorrectly.

### 535: equal pairwise gcds

Current exact targets: [535](https://conjectures.io/problems/erdos535-erdos-535) and its [first open case](https://conjectures.io/problems/erdos535-erdos-535-variants-first-open-case). The required bound is exp(O_r(log N / log log N)), including r=3.

There is a genuine set-system reduction: encode a positive integer a by S(a) = {(p,j): 1 ≤ j ≤ v_p(a)}. Then S(a) ∩ S(b) = S(gcd(a,b)); r distinct integers with all pairwise gcds equal are exactly an r-petal sunflower among these sets. Their ranks are unbounded as N grows. The four-uniform matching theorem only controls disjoint sets of fixed rank; it does not give an exponential-in-rank sunflower bound for all links of this weighted, unbounded-rank family. Recursive matching arguments recover the familiar factorial-type sunflower loss, not the required constant in the exponent. None of the 164 primary-CO abstracts announces the missing weighted sunflower theorem.

### 23 and 128: sharp dense triangle-free conclusions

Current exact targets: [23](https://conjectures.io/problems/erdos23-erdos-23) requires at most n² deletions on 5n vertices, and [128](https://conjectures.io/problems/erdos128-erdos-128) requires a sparse half with constant 1/50.

Important correction: 128's prose says size at least n/2, but the actual pinned type uses 2|V′|+1 ≥ n, i.e. the **floor half**. Thus C₅, which refutes the literal ceiling-half prose, is not a refutation of the submitted target.

Closest Hexagon inputs: [2610.00677v1](https://hexagonmath.org/abs/2610.00677v1), local independent sets and colourings, and [2610.00305v1](https://hexagonmath.org/pdf/2610.00305v1), first two adjacency eigenvalues. I read the latter's theorem statements and the local clique-weight reduction. In the triangle-free case its local clique parameter is constantly 2, so its new local inequality reduces to λ₁²+λ₂² ≤ m; the paper explicitly identifies triangle-free graphs as a previously known case. This supplies no new sharp dense-cut inequality. The local independent-set guarantee is on the scale n log D/D; for D proportional to n it gives only order log n, far below a half-set. Neither result establishes the constants 1/25 or 1/50.

### 483: exponential Schur numbers

Current target: [483](https://conjectures.io/problems/erdos483-erdos-483), one absolute c with f(k)<c^k for every number k of colours. [2611.00026v1](https://hexagonmath.org/abs/2611.00026v1) improves the **two-colour diagonal clique Ramsey bound** to 3.7698^{k+o(k)}. Its parameter k is clique size, not the number of colours. The usual Schur reduction needs a multicolour triangle Ramsey number. Substitution of the diagonal constant into that different parameter is invalid; no colour-reduction recurrence giving an absolute exponential Schur bound was found. The Rabung/van der Waerden certificates in 2610.00359 are lower bounds and finite constructions, not the necessary all-colour upper bound.

## Other close interfaces checked

| Catalogue target | Hexagon framework | Exact remaining gap |
|---|---|---|
| 60, four-cycle supersaturation (currently in review) | [2611.00176](https://hexagonmath.org/abs/2611.00176v1) | Proves the right order on q²+q vertices for powers of two. It does not treat all orders or replace the special m₀ threshold by ex(n,C₄) at general n. Padding does not preserve being one edge above the new extremal threshold. |
| 85, eventual monotonicity of the minimum-degree extremal parameter | [2611.00091](https://hexagonmath.org/abs/2611.00091v2) | A result at order 49 does not prove or refute an eventual assertion. |
| 19, EFL | [2610.00713](https://hexagonmath.org/abs/2610.00713v1), claw-free perfect graphs | General linear-hypergraph intersection graphs need be neither claw-free nor perfect. |
| 59, number of forbidden-cycle graphs | [2610.00193](https://hexagonmath.org/abs/2610.00193v1), cut-percolating/reflection bigraphs | A special class of norming bigraphs does not cover every cyclic forbidden graph. |
| 617, balanced edge colours | [2610.00329](https://hexagonmath.org/pdf/2610.00329v1), nonnested monochromatic matchings | At k=r its vertex threshold is also r²+1, but its conclusion concerns ordered r-edge matchings, not seeing every colour on each (r+1)-set. I read the construction mechanism; the shared numerical threshold supplies no implication. |
| 723, plane of order 12 | [2611.00389](https://hexagonmath.org/abs/2611.00389v1) | Conditional restrictions on subplanes, maximal arcs and automorphisms do not show that every hypothetical plane must contain one of the excluded structures. |
| 835, Johnson colouring | [2611.00358](https://hexagonmath.org/abs/2611.00358v2), generalized Johnson independence | J(13,5,3) is a different adjacency relation and parameter. Its exact value does not construct or exclude all large sets S(k−1,k,2k). See the earlier targeted 835 notes. |
| Tutte 3-flow / 5-flow | [2611.00365](https://hexagonmath.org/abs/2611.00365v1), flow reconfiguration | Reconfiguration of existing nowhere-zero flows does not establish existence on every graph in either catalogue class. |
| Berge–Fulkerson | [2610.00370](https://hexagonmath.org/abs/2610.00370v1), factorization of snarks | Unique factorization in specified snark classes supplies neither a six-perfect-matching cover on every atom nor a reduction of every bridgeless cubic graph to those classes. |
| Hajós cycle decomposition | [2610.00286](https://hexagonmath.org/abs/2610.00286v1), Gallai paths; [2610.00459](https://hexagonmath.org/abs/2610.00459v1), spanning-tree packing | A path partition with hypotheses on even-degree vertices and a tree-packing saturation count do not give the exact all-Eulerian cycle bound. |
| Lovász Hamilton paths | [2610.00460](https://hexagonmath.org/abs/2610.00460v2), tournaments; [2610.00318](https://hexagonmath.org/abs/2610.00318v1), vertex-deleted Cayley graph | Tournament Hamilton-cycle enumeration is not an undirected vertex-transitive spanning-path theorem. A vertex-deleted Cayley graph is not itself automatically vertex-transitive. |

Finite strongly regular constructions/nonexistence certificates, Tutte-polynomial counterexamples, array/permutation enumerations, domination counterexamples, sandpile-group formulas, cluster positivity, and lattice/Ehrhart counterexamples were checked against the live catalogue: their exact conjectures are absent. The finite matrix/permanent and geometry implications are assigned to the separate audit. Problem 607 has a direct complete published transfer, but it is already settled and absent from this open-target search; it is not an acceptable fallback.

## Coverage index

Every primary-CO work below was read at title-and-abstract level. Selective proof reading was reserved for the interfaces discussed above.

- [hexagon:2611.00293v1](https://hexagonmath.org/abs/2611.00293v1) — An Upper Bound Exponent of 0.9999873 for Square-Difference-Free Sets
- [hexagon:2611.00430v1](https://hexagonmath.org/abs/2611.00430v1) — The Sharp Exponential Constant for 6-Regular Circulant Matrices
- [hexagon:2611.00429v1](https://hexagonmath.org/abs/2611.00429v1) — A Conjecture on the Permanent of Positive Semidefinite Matrices
- [hexagon:2611.00424v1](https://hexagonmath.org/abs/2611.00424v1) — An order-eleven counterexample to triangular realization of sign matrix permanents
- [hexagon:2611.00389v1](https://hexagonmath.org/abs/2611.00389v1) — Subplanes of order 3 and maximal arcs in projective planes of order 12
- [hexagon:2611.00383v1](https://hexagonmath.org/abs/2611.00383v1) — A thrackle on n vertices has fewer than 4n/3 edges
- [hexagon:2611.00379v1](https://hexagonmath.org/abs/2611.00379v1) — The Steiner ratio is at least 0.8564
- [hexagon:2611.00365v1](https://hexagonmath.org/abs/2611.00365v1) — The Cranston–Li–Su–Wang–Xu (2026) conjecture is true
- [hexagon:2611.00359v1](https://hexagonmath.org/abs/2611.00359v1) — Optimal Packing of Eleven Unit Squares: The Formalized Voronoi-Cell Proof
- [hexagon:2611.00358v2](https://hexagonmath.org/abs/2611.00358v2) — The independence number of the generalized Johnson graph $J(13,5,3)$
- [hexagon:2611.00355v1](https://hexagonmath.org/abs/2611.00355v1) — The Maximum of $\operatorname{per}(I-A)$ in Odd Order
- [hexagon:2611.00354v1](https://hexagonmath.org/abs/2611.00354v1) — A counterexample to the Foregger-Sinkhorn tie-point conjecture
- [hexagon:2611.00353v1](https://hexagonmath.org/abs/2611.00353v1) — The Maximum Permanent of a Stochastic Matrix of Bounded Rank
- [hexagon:2611.00352v1](https://hexagonmath.org/abs/2611.00352v1) — The Marcus-Minc Transform Inequality
- [hexagon:2611.00333v1](https://hexagonmath.org/abs/2611.00333v1) — The exact diameter of the symmetric group 𝑆𝑛 with LRX generators
- [hexagon:2611.00312v1](https://hexagonmath.org/abs/2611.00312v1) — Periodic counterexamples to three conjectures on Kolakoski transforms
- [hexagon:2611.00298v1](https://hexagonmath.org/abs/2611.00298v1) — The Wang Transform Inequality
- [hexagon:2611.00297v1](https://hexagonmath.org/abs/2611.00297v1) — A linear gap for the maximal cp-rank
- [hexagon:2611.00296v1](https://hexagonmath.org/abs/2611.00296v1) — The Maximum Diagonal Product of a Stochastic Matrix of Bounded Rank
- [hexagon:2611.00289v1](https://hexagonmath.org/abs/2611.00289v1) — Positivity for Weighted Linear Laurent Phenomenon Algebras
- [hexagon:2611.00284v1](https://hexagonmath.org/abs/2611.00284v1) — Positive bases and polytopes for Laurent phenomenon algebras
- [hexagon:2611.00260v1](https://hexagonmath.org/abs/2611.00260v1) — The Cereceda (2007) conjecture holds for bipartite 2-degenerate graphs
- [hexagon:2611.00254v1](https://hexagonmath.org/abs/2611.00254v1) — Critical edges in labelled complete graphs
- [hexagon:2611.00253v1](https://hexagonmath.org/abs/2611.00253v1) — Shared triangular sides in pseudoline arrangements
- [hexagon:2611.00248v1](https://hexagonmath.org/abs/2611.00248v1) — R(12,12) ≥ 1661 by extending the Mathon–Shearer coloring
- [hexagon:2611.00241v1](https://hexagonmath.org/abs/2611.00241v1) — Autocorrelation Phase Lattices on Cyclic Groups: Unit Supports, 2pq Orbit Profiles, and Binary Reconstruction
- [hexagon:2611.00240v1](https://hexagonmath.org/abs/2611.00240v1) — A Parity Theorem for Reverse-Complement-Invariant Minimum Decycling Sets in q-ary de Bruijn Graphs
- [hexagon:2611.00236v1](https://hexagonmath.org/abs/2611.00236v1) — Sharp thresholds for five-colour cube assemblies
- [hexagon:2611.00232v1](https://hexagonmath.org/abs/2611.00232v1) — A proof of a conjecture of Cazenave on graph eigenvalues
- [hexagon:2611.00230v1](https://hexagonmath.org/abs/2611.00230v1) — Nonexistence of DSRGs with ten parameter sets: the rank of A − θI versus a submatrix prescribed at a vertex
- [hexagon:2611.00227v1](https://hexagonmath.org/abs/2611.00227v1) — An analytic lower bound for the cubic-lattice dimer constant
- [hexagon:2611.00221v1](https://hexagonmath.org/abs/2611.00221v1) — On Fourier and Hadamard matrices of prime order
- [hexagon:2611.00219v1](https://hexagonmath.org/abs/2611.00219v1) — Monomial Immanants of Totally Nonnegative Matrices
- [hexagon:2611.00201v1](https://hexagonmath.org/abs/2611.00201v1) — The Kopotun Subpermanent Transform Inequality
- [hexagon:2611.00199v1](https://hexagonmath.org/abs/2611.00199v1) — An affine criterion for a classical four-point family
- [hexagon:2611.00198v1](https://hexagonmath.org/abs/2611.00198v1) — Complex and real counterexamples to an inequality arising from Drury's conjecture
- [hexagon:2611.00197v1](https://hexagonmath.org/abs/2611.00197v1) — A Dittert-like inequality for homogeneous stable polynomials
- [hexagon:2611.00188v1](https://hexagonmath.org/abs/2611.00188v1) — A bigon-free dichotomy for pseudoline arrangements, after a note of Grothendieck
- [hexagon:2611.00186v1](https://hexagonmath.org/abs/2611.00186v1) — Counterexamples to Source–Sink Recursions for Denominator Vectors
- [hexagon:2611.00181v1](https://hexagonmath.org/abs/2611.00181v1) — Height-bounded mutation to acyclic quivers on four vertices
- [hexagon:2611.00180v1](https://hexagonmath.org/abs/2611.00180v1) — Complexity of Mutation-Acyclicity and Matrix Mutation Equivalence
- [hexagon:2611.00176v1](https://hexagonmath.org/abs/2611.00176v1) — Four-cycle supersaturation and polarity stability at $q^2+q$ vertices
- [hexagon:2611.00169v1](https://hexagonmath.org/abs/2611.00169v1) — Foregger's Conjecture on Minimum Permanents of Nearly Decomposable Doubly Stochastic Matrices
- [hexagon:2611.00167v2](https://hexagonmath.org/abs/2611.00167v2) — On a counting conjecture for binary rich words
- [hexagon:2611.00166v1](https://hexagonmath.org/abs/2611.00166v1) — The constant Steiner kernel is not optimal at large girth
- [hexagon:2611.00163v1](https://hexagonmath.org/abs/2611.00163v1) — Decidability of Mutation-Acyclicity
- [hexagon:2611.00158v1](https://hexagonmath.org/abs/2611.00158v1) — Undecidability of Quiver Mutation Equivalence
- [hexagon:2611.00151v2](https://hexagonmath.org/abs/2611.00151v2) — Contracting a pendant edge can increase the mean subtree order
- [hexagon:2611.00140v2](https://hexagonmath.org/abs/2611.00140v2) — Vertex splitting, global rigidity and nondegenerate equilibrium stresses
- [hexagon:2611.00079v1](https://hexagonmath.org/abs/2611.00079v1) — Regular complex Hadamard matrices of order 7,8
- [hexagon:2611.00124v1](https://hexagonmath.org/abs/2611.00124v1) — Finite Field Grothendieck Inequality, Finite Field Johnson-Lindenstrauss Flattening and Finite Field Bourgain-Tzafriri Restricted Invertibility Problems
- [hexagon:2611.00118v1](https://hexagonmath.org/abs/2611.00118v1) — A new proof of van der Waerden's inequality, and beyond
- [hexagon:2611.00102v1](https://hexagonmath.org/abs/2611.00102v1) — Hadamard difference sets in groups with a cyclic odd quotient
- [hexagon:2611.00095v1](https://hexagonmath.org/abs/2611.00095v1) — A composite modulus and Frobenius digits in the Heilbronn triangle construction
- [hexagon:2611.00091v2](https://hexagonmath.org/abs/2611.00091v2) — Every $C_4$-free graph on $49$ vertices has a vertex of degree at most $6$: an independent verification
- [hexagon:2611.00070v2](https://hexagonmath.org/abs/2611.00070v2) — Three-colour cuboids from four-colour cubes
- [hexagon:2611.00066v1](https://hexagonmath.org/abs/2611.00066v1) — Off-Diagonal Commonality of a Shorter Even Cycle and a Longer Odd Cycle
- [hexagon:2611.00061v1](https://hexagonmath.org/abs/2611.00061v1) — Kernel Dimension of the Z/2 Connection Laplacian on a Finite Simple Graph (A Formalisation in Lean 4 / Mathlib v4.11.0)
- [hexagon:2611.00056v1](https://hexagonmath.org/abs/2611.00056v1) — Log-concavity in the Newton basis and support of rank-two scattering coefficients
- [hexagon:2611.00039v1](https://hexagonmath.org/abs/2611.00039v1) — Exact diameter of the symmetric group with LX generators
- [hexagon:2611.00029v1](https://hexagonmath.org/abs/2611.00029v1) — The inverse problem for the number of connected induced subgraphs
- [hexagon:2611.00028v1](https://hexagonmath.org/abs/2611.00028v1) — Hilton’s conjecture on cycle multiplicities
- [hexagon:2611.00026v1](https://hexagonmath.org/abs/2611.00026v1) — Iterating the Gupta–Ndiaye–Norin–Wei method: a computer-verified bound $R(k)\le 3.7698^{k+o(k)}$
- [hexagon:2611.00016v1](https://hexagonmath.org/abs/2611.00016v1) — The ten minimum universal sets of MacMahon cubes
- [hexagon:2611.00015v1](https://hexagonmath.org/abs/2611.00015v1) — Positive polytopes and the full Fock–Goncharov conjecture
- [hexagon:2611.00005v1](https://hexagonmath.org/abs/2611.00005v1) — Coincidences of $q$-analogues of Markoff numbers outside the known families: an answer to a question of Labbé, Lapointe and Steiner
- [hexagon:2610.00729v1](https://hexagonmath.org/abs/2610.00729v1) — The Macdonald $(q,t)$-permanent I: Algebra and positivity
- [hexagon:2610.00725v1](https://hexagonmath.org/abs/2610.00725v1) — On majorization inequalities for normalized Jack and Macdonald polynomials
- [hexagon:2610.00724v1](https://hexagonmath.org/abs/2610.00724v1) — The $q$-Foulkes problem III: On Foulkes' conjecture with a graded inner factor
- [hexagon:2610.00723v1](https://hexagonmath.org/abs/2610.00723v1) — The $q$-Foulkes problem II: Schur positivity with high probability
- [hexagon:2610.00722v1](https://hexagonmath.org/abs/2610.00722v1) — The $q$-Foulkes problem I: A fusion inequality for Macdonald plethysms
- [hexagon:2610.00713v1](https://hexagonmath.org/abs/2610.00713v1) — Claw-free perfect graphs are chromatic-choosable.
- [hexagon:2610.00694v3](https://hexagonmath.org/abs/2610.00694v3) — Derivative controls and Boolean completion in the relevant-variable recurrence
- [hexagon:2610.00693v1](https://hexagonmath.org/abs/2610.00693v1) — An exact computer-assisted certificate for R(5,6)≤84
- [hexagon:2610.00677v1](https://hexagonmath.org/abs/2610.00677v1) — Local independent sets and colourings of triangle-free graphs
- [hexagon:2610.00670v1](https://hexagonmath.org/abs/2610.00670v1) — Nonunimodal Laurent coefficients of cluster monomials
- [hexagon:2610.00669v1](https://hexagonmath.org/abs/2610.00669v1) — The covering number C(13,7,4) is 30: A classification-assisted exact proof
- [hexagon:2610.00668v1](https://hexagonmath.org/abs/2610.00668v1) — Counterexamples to log-concavity of cluster monomials and theta structure constants
- [hexagon:2610.00663v1](https://hexagonmath.org/abs/2610.00663v1) — Maximal Independent Sets in Long Graph Subdivisions
- [hexagon:2610.00645v1](https://hexagonmath.org/abs/2610.00645v1) — Algebraicity of rank-two scattering wall functions
- [hexagon:2610.00640v1](https://hexagonmath.org/abs/2610.00640v1) — Laurent and g-vector counterexamples for quivers with homotopies
- [hexagon:2610.00639v1](https://hexagonmath.org/abs/2610.00639v1) — Asymptotic growth of rank-two scattering coefficients in the Badlands
- [hexagon:2610.00624v1](https://hexagonmath.org/abs/2610.00624v1) — A Spectral Blakley–Roy Inequality for Nonnegative Matrices
- [hexagon:2610.00616v1](https://hexagonmath.org/abs/2610.00616v1) — Binary Reconstruction from the Fourth Deck: Torsion Phases, Local Gluing, and Sign Extinction
- [hexagon:2610.00615v1](https://hexagonmath.org/abs/2610.00615v1) — Factorial denominators of rank-two scattering coefficients
- [hexagon:2610.00607v1](https://hexagonmath.org/abs/2610.00607v1) — A computer-assisted proof of the four-uniform Erdős matching conjecture
- [hexagon:2610.00579v1](https://hexagonmath.org/abs/2610.00579v1) — Analytic q-inequalities and a proof of Bergeron's conjecture
- [hexagon:2610.00565v1](https://hexagonmath.org/abs/2610.00565v1) — The maximum Laplacian ratio of a tree: a complete answer to a question of Brualdi and Goldwasser, kernel-checked in Lean
- [hexagon:2610.00547v1](https://hexagonmath.org/abs/2610.00547v1) — Functional van Lint-Seidel Relative and Gerzon Universal Bounds
- [hexagon:2610.00562v1](https://hexagonmath.org/abs/2610.00562v1) — Edge multiset dimension of subdivided complete graphs
- [hexagon:2610.00541v1](https://hexagonmath.org/abs/2610.00541v1) — Maximal Sublattices of Convex Geometries with Unbounded Complement Minima
- [hexagon:2610.00534v1](https://hexagonmath.org/abs/2610.00534v1) — The maximum cardinality of a planar seven-distance set
- [hexagon:2610.00533v1](https://hexagonmath.org/abs/2610.00533v1) — Complete planar arcs over nonsquare binary fields
- [hexagon:2610.00514v1](https://hexagonmath.org/abs/2610.00514v1) — A degree-three local-weight cap and an improved relevant-variable bound
- [hexagon:2610.00501v1](https://hexagonmath.org/abs/2610.00501v1) — A counterexample to a conjecture of Graffiti.pc on the forest number
- [hexagon:2610.00500v1](https://hexagonmath.org/abs/2610.00500v1) — Counterexamples to five conjectures of Graffiti.pc on domination
- [hexagon:2610.00498v1](https://hexagonmath.org/abs/2610.00498v1) — Upper $k$-star-forming sets and $k$-independence in bipartite graphs
- [hexagon:2610.00494v2](https://hexagonmath.org/abs/2610.00494v2) — Unbounded strong-product ratios for the Grundy domination number
- [hexagon:2610.00474v1](https://hexagonmath.org/abs/2610.00474v1) — Even-intersecting families of lattice paths and the Catalan numbers
- [hexagon:2610.00473v2](https://hexagonmath.org/abs/2610.00473v2) — The minimum number of distinct abelian squares in a binary circular word
- [hexagon:2610.00462v1](https://hexagonmath.org/abs/2610.00462v1) — Asymptotically optimal degree for the double Hall property
- [hexagon:2610.00460v2](https://hexagonmath.org/abs/2610.00460v2) — Two conjectures of Wormald on Hamilton cycles in tournaments
- [hexagon:2610.00459v1](https://hexagonmath.org/abs/2610.00459v1) — All $\tau_k$-maximal graphs have the same size
- [hexagon:2610.00457v1](https://hexagonmath.org/abs/2610.00457v1) — Projective-plane determinant bounds for sparse binary matrices
- [hexagon:2610.00456v1](https://hexagonmath.org/abs/2610.00456v1) — Reflexive Descent to Minimal Seeds in the Kreuzer--Skarke List
- [hexagon:2610.00455v1](https://hexagonmath.org/abs/2610.00455v1) — The book Ramsey number $R(B_{57},B_{58})=231$
- [hexagon:2610.00448v1](https://hexagonmath.org/abs/2610.00448v1) — A polynomial algorithm for general d-position in trees
- [hexagon:2610.00443v1](https://hexagonmath.org/abs/2610.00443v1) — Distinct partial products in prime dihedral groups
- [hexagon:2610.00434v1](https://hexagonmath.org/abs/2610.00434v1) — Counterexamples to the Two-Bases Conjecture for the Tutte Polynomial
- [hexagon:2610.00433v1](https://hexagonmath.org/abs/2610.00433v1) — Highly connected counterexamples to the permutation Tutte inequality
- [hexagon:2610.00431v1](https://hexagonmath.org/abs/2610.00431v1) — Counterexamples to Three Conjectures of Ok on Tutte-Polynomial Deletion Ratios
- [hexagon:2610.00430v1](https://hexagonmath.org/abs/2610.00430v1) — Highly Connected Counterexamples to the Multiplicative Merino–Welsh Inequality
- [hexagon:2610.00427v1](https://hexagonmath.org/abs/2610.00427v1) — Total mutual visibility in Fibonacci and Lucas cubes
- [hexagon:2610.00421v1](https://hexagonmath.org/abs/2610.00421v1) — Disjoint union activation of difference distance magic labelings
- [hexagon:2610.00391v1](https://hexagonmath.org/abs/2610.00391v1) — An intrinsic interval-deletion characterization of digraph support families
- [hexagon:2610.00374v1](https://hexagonmath.org/abs/2610.00374v1) — Antimatroid characterization of RAF interior operators
- [hexagon:2610.00373v1](https://hexagonmath.org/abs/2610.00373v1) — Equivalence of the RAF abundance conjecture and Frankl's union-closed sets conjecture
- [hexagon:2610.00370v1](https://hexagonmath.org/abs/2610.00370v1) — Graph Puzzles IV.1-preview: Factorisations of hypohamiltonian and permutation snarks
- [hexagon:2610.00366v1](https://hexagonmath.org/abs/2610.00366v1) — Finite Multiset Codes and Affine Lattice Restrictions
- [hexagon:2610.00364v1](https://hexagonmath.org/abs/2610.00364v1) — Partitioning $\{1,\dots,n\}$ into parts of size at most three whose sums are powers of three
- [hexagon:2610.00359v1](https://hexagonmath.org/abs/2610.00359v1) — Succinct Rabung certificates and recurrence-closed lower bounds for van der Waerden numbers
- [hexagon:2610.00358v1](https://hexagonmath.org/abs/2610.00358v1) — Prescribed Eigenvalues in Power Bands of Finite Prime-Cover Graphs
- [hexagon:2610.00349v1](https://hexagonmath.org/abs/2610.00349v1) — Prime-Star Localization and Second-Order Spectra of Finite Divisibility Cover Graphs
- [hexagon:2610.00324v1](https://hexagonmath.org/abs/2610.00324v1) — Three-Element Lucky Sets of Stirling Permutations
- [hexagon:2610.00325v1](https://hexagonmath.org/abs/2610.00325v1) — A Nonunimodal Acyclic Polynomial with All Roots in the Left Half-Plane
- [hexagon:2610.00326v1](https://hexagonmath.org/abs/2610.00326v1) — A Bipartite Graph with a Nonunimodal Acyclic Polynomial
- [hexagon:2610.00329v1](https://hexagonmath.org/abs/2610.00329v1) — Counterexamples to the multicolor nonnested matching conjecture
- [hexagon:2610.00297v1](https://hexagonmath.org/abs/2610.00297v1) — Bounds for Erdős Problem #188: $7\le k\le 60$
- [hexagon:2610.00305v1](https://hexagonmath.org/abs/2610.00305v1) — Three conjectures on the first two graph eigenvalues
- [hexagon:2610.00306v2](https://hexagonmath.org/abs/2610.00306v2) — A Product Formula for Partition-Restricted Boundary Hypermatrix Counts
- [hexagon:2610.00316v2](https://hexagonmath.org/abs/2610.00316v2) — Tools for proving that graphs are not graceful
- [hexagon:2610.00317v1](https://hexagonmath.org/abs/2610.00317v1) — No lattice tiling of $\mathbb{Z}^{35}$ or $\mathbb{Z}^{805}$ by Lee balls of radius three
- [hexagon:2610.00318v1](https://hexagonmath.org/abs/2610.00318v1) — A graph with three card types and five vertex orbits
- [hexagon:2610.00319v2](https://hexagonmath.org/abs/2610.00319v2) — Every odd antihole is strongly chromatic-choosable
- [hexagon:2610.00320v2](https://hexagonmath.org/abs/2610.00320v2) — The $\mathfrak{sl}(2)$ weight system at $c=-3/32$ extends to a graph 4-invariant
- [hexagon:2610.00262v2](https://hexagonmath.org/abs/2610.00262v2) — A Formally Verified Certificate Proof of the Maximum Number of Stable Matchings for Six Men and Six Women
- [hexagon:2610.00279v1](https://hexagonmath.org/abs/2610.00279v1) — Pattern-avoiding binary arrays and a Stirling-type table: explicit formulas, exact recurrence orders, and non-D-finiteness
- [hexagon:2610.00286v1](https://hexagonmath.org/abs/2610.00286v1) — Gallai's conjecture with two exceptional even vertices
- [hexagon:2610.00270v1](https://hexagonmath.org/abs/2610.00270v1) — Linear Trace-Deficit Decay for Permanents of Positive Semidefinite Contractions
- [hexagon:2610.00266v1](https://hexagonmath.org/abs/2610.00266v1) — The Coloured Sand Theorem: the p-part of the sandpile group of the Hamming graph, for every prime p dividing q and every dimension d
- [hexagon:2610.00258v1](https://hexagonmath.org/abs/2610.00258v1) — An Intrinsic Formula for the Ray–West Correction Term
- [hexagon:2610.00241v1](https://hexagonmath.org/abs/2610.00241v1) — A six-spin obstruction to antiferromagnetic biclique maximization
- [hexagon:2610.00240v1](https://hexagonmath.org/abs/2610.00240v1) — A cubic variance bound for matching deficiency
- [hexagon:2610.00238v1](https://hexagonmath.org/abs/2610.00238v1) — A nonlinear connectivity code larger than every linear code
- [hexagon:2610.00225v1](https://hexagonmath.org/abs/2610.00225v1) — The Bannai–Munemasa–Venkov lattice method for strongly regular graphs: a uniform discriminant-form condition and new nonexistence results
- [hexagon:2610.00235v2](https://hexagonmath.org/abs/2610.00235v2) — An Arbor Polytope with Nonreal Ehrhart Roots
- [hexagon:2610.00208v1](https://hexagonmath.org/abs/2610.00208v1) — Strongly regular graphs on 160, 232, 261 and 280 vertices from fusions of orbitals of PΓL(2,8) and 2^4:(S3×S3)
- [hexagon:2610.00206v1](https://hexagonmath.org/abs/2610.00206v1) — A 23-Point Counterexample to a Modified Half-Frequency Conjecture for Union–Intersection Systems
- [hexagon:2610.00205v2](https://hexagonmath.org/abs/2610.00205v2) — The Dancing Sand Theorem: the 2-part of the sandpile group of the hypercube, for every n
- [hexagon:2610.00194v2](https://hexagonmath.org/abs/2610.00194v2) — Strongly regular graphs on 306, 400, 576, 784 and 1296 vertices from multi-orbit coset fusion and Bush-type Hadamard matrices
- [hexagon:2610.00193v1](https://hexagonmath.org/abs/2610.00193v1) — A characterization of cut-percolating bigraphs
- [hexagon:2610.00170v1](https://hexagonmath.org/abs/2610.00170v1) — The number of multiplicity sets of n-point plane line collections grows as exp(Theta(sqrt(n)))
- [hexagon:2610.00171v1](https://hexagonmath.org/abs/2610.00171v1) — Measurable Independence Density Equals the Finite Independence-Ratio Infimum in the Euclidean Plane
- [hexagon:2610.00151v1](https://hexagonmath.org/abs/2610.00151v1) — Square-difference-free sets of exponent 0.7580758
- [hexagon:2610.00026v1](https://hexagonmath.org/abs/2610.00026v1) — The Anti-Arithmetic Product of Symmetric Functions
- [hexagon:2610.00016v2](https://hexagonmath.org/abs/2610.00016v2) — An Exponent of 1.043 for the Unit Distance Problem
- [hexagon:2610.00015v1](https://hexagonmath.org/abs/2610.00015v1) — Tilings of an equilateral triangle by at most five lattice trapezoids with 60° base angles: a complete structural classification
- [hexagon:2609.00142v1](https://hexagonmath.org/abs/2609.00142v1) — Collapsibility of Alexander duals for shade maps
- [hexagon:2609.00140v1](https://hexagonmath.org/abs/2609.00140v1) — Coefficientwise positivity for alternating sums of $q$-factorials
- [hexagon:2609.00138v1](https://hexagonmath.org/abs/2609.00138v1) — Signed seeds and G-gradings on cluster algebras
- [hexagon:2609.00137v1](https://hexagonmath.org/abs/2609.00137v1) — On a non-basis of the coinvariant algebra
- [hexagon:2609.00135v1](https://hexagonmath.org/abs/2609.00135v1) — A counterexample to the Burman--Kulishov conjecture on Lie elements
- [hexagon:2609.00118v1](https://hexagonmath.org/abs/2609.00118v1) — A counterexample to ordering-independence for chromatic operators
- [hexagon:2609.00116v1](https://hexagonmath.org/abs/2609.00116v1) — A Counterexample to a Conjecture on Fused Specht Polynomials

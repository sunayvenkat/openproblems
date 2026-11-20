# Fresh Hexagon transfers to open catalogue targets

Research date: 14–15 November 2026. This is a negative/route audit, not a claimed solution. None of the results below satisfies the active goal of a genuinely new complete resolution of a still-open listed target.

## Scope and live status

The saved `live-catalog.json` is useful for locators, but misses the 21 additions of 13 November. The [live change log](https://conjectures.io/problems/changes) lists them: 151, 159, 295, 311, 322, 345, 388, 389, 393, 422, 423, 430, 461, 462, 467, 472, 478, 483, 545, Hilbert13 and rank-one abelian Stark. The live main page reports 330 targets. Solved and `solved_documentation_pending` entries must be excluded; an old `in_review` snapshot is not current evidence of openness. In particular, 12iii is now marked solved.

Two individual current pages were revalidated exactly in this round:

- [Erdős322](https://conjectures.io/problems/erdos322-erdos-322) is open, with no attempts. The target quantifies **every** integer k≥3, not just one exponent.
- [Hilbert13](https://conjectures.io/problems/hilbertcatalog-hilbert13-conjecture) is open, with no attempts. It explicitly asks that the generic complex septimic have resolvent degree three. This is the algebraic problem, not the continuous superposition statement settled by Kolmogorov–Arnold. The pinned source is `FormalConjectures/HistoricalOpen/Hilbert13.lean`; guessed top-level Hilbert13 filenames were wrong. The primary [Farb–Wolfson paper](https://www.math.uchicago.edu/~farb/papers/RD.pdf), §1.2, gives this exact distinction.

For the remaining new numbered problems, the official upstream files were read in full, and their `research open` statements are recorded below. Individual pinned pages were not all revalidated, so do not substitute this table for a final live check before selecting one.

## New numbered statements and actual obstacles

Each number links to its official raw Lean source.

| Target | Exact mathematical content relevant to selection | Decisive limitation of the attempted transfer |
|---|---|---|
| [159](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/159.lean) | There are c,C>0 such that R(C4,K_n)≤C n^(2−c) for every n≥1. | A fixed power saving is required. The triangle-free independence/coloring scale n²/log n does not supply it. |
| [295](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/295.lean) | If k(N) is the least number of distinct unit fractions with all denominators ≥N summing to one, then k(N)−(e−1)N→∞. | Short representations of arbitrary rationals do not bound the *near-minimal-cardinality*, *minimum-denominator* problem. Very large final denominators can absorb many prime obstructions. Root/another agent is developing the real denominator-height bridge. |
| [311](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/311.lean) | For the minimum nonzero δ(N)=|1−Σ_(n∈A)1/n| over A⊂[1,N], prove −log δ(N)/N tends to a constant c strictly between zero and one. | The lcm bound gives δ≥1/lcm[1,N] and hence an upper rate bound, not existence or identification of a limiting rate. Ordinary Egyptian fraction existence is insufficient. |
| [322](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/322.lean) | For every k≥3, some c>0 and infinitely many n have more than n^c ordered representations as k positive kth powers. | Mahler's cubic case is already known. Equal-sum identities for one exponent do not prove the all-k statement, and varying sums are not many representations of one fixed integer. |
| [345](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/345.lean) | The completeness thresholds T_k for positive kth powers satisfy T_k>T_(k+1) for infinitely many k. | Completeness and individual upper/lower estimates do not force infinitely many reversals. |
| [388](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/388.lean) | Only finitely many pairs of disjoint positive consecutive-product blocks, each of length >3, have equal product. If the blocks start at m_i+1 and have lengths k_i, disjointness is m1+k1≤m2. | Fixed-degree Diophantine finiteness does not control unbounded block lengths. Equal-length blocks are ruled out simply by monotonicity; this does not address unequal lengths. |
| [389](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/389.lean) | For every positive n, some k≥1 has Π_(i<k)(n+i) dividing Π_(i<k)(n+k+i). | Hexagon's eventual binomial divisibility has a fixed parameter and an independently large free parameter; it does not give the required diagonal relation. Known n=4 needs k=207, so tiny numerical failures are irrelevant. |
| [393](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/393.lean) | The least span of a set of distinct positive integers with product n! tends to infinity. | Already a fixed two-factor pattern includes Brocard-type factorial equations. Density-zero exceptional sets and fixed-polynomial finiteness do not establish uniform eventual exclusion. |
| [422](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/422.lean) | Every globally defined Hofstadter Q-sequence misses infinitely many positive integers. Other open variants ask surjectivity and global well-definedness. | Nonstationarity is already proved in the file and does not imply either main statement. The global existence of Q itself is unknown. |
| [423](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/423.lean) | For the greedy increasing consecutive-block-sum sequence starting 1,2, prove a_n=n+o(n). | The facts a_n−n is nondecreasing and tends to infinity, and the range has infinite complement, are already solved. A sublinear upper error is still required. |
| [430](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/430.lean) | For all sufficiently large n, a composite m∈(1,n) has every prime factor >n−m. The decreasing sequence in the question simply enumerates all such m. | Equivalent to the first part of385. A nearest prime square would need a prime in an interval of essentially constant width near √n. Standard semiprime short-interval results do not simultaneously give gap < least prime factor. |
| [461](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/461.lean) | Uniformly in n,t≥0, the t-smooth components of n+1,…,n+t take at least ct distinct values for some absolute c>0; smooth means prime factors strictly <t. | The known t/log t estimate is insufficient. If two components equal u, the original integers have gcd exactly u, but that observation alone does not bound total repetitions by a fixed multiple. |
| [462](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/462.lean) | Some C,c>0 give Σ_(x≤n≤x+C√x(log x)²) minFac(n)/n≥c for every sufficiently large integer x. | Needs a uniform short-interval least-prime-factor mass bound. A zero-free strip of exponent7/8 gives no square-root interval conclusion. |
| [467](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/467.lean) | For every sufficiently large x, choose one residue for each prime p≤x, partition these primes into two nonempty parts, and cover every integer0≤n<x by a chosen class from each part. | Ordinary one-cover primorial-gap constructions cannot be duplicated using the same primes. Splitting a random sieve into halves leaves about x/√log x uncovered on either side, too many for individual large-prime assignments. |
| [472](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/472.lean) | Some finite strictly increasing prime prefix admits an infinite greedy extension: the next prime is the least prime >q_t of form q_t+q_i−1 with i≤t. | Positive increments and the greedy minimum are essential. An arbitrary infinite prime sequence or repeated prime does not qualify. No unconditional finite-prefix survival argument found. |
| [478](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/478.lean) | As primes p→∞, the number of distinct k! mod p, 1≤k<p, divided by p tends to1−1/e. | Exact factorial residues and small-prime certificates do not establish the Poisson-type asymptotic. |
| [483](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/483.lean) | A constant C>0 gives, for every positive k, a Schur forcing interval of length <C^k. Equal summands are permitted. | The standard factorial upper bound in k is insufficient. A constant-base exponential bound is a genuine open improvement. |
| [545](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/545.lean) | For every sufficiently large edge count m, among all graphs without isolates and with m edges, the almost-complete graph maximizes diagonal Ramsey number. | The statement deliberately has an eventual quantifier excluding known small counterexamples. A finite small witness is not a refutation. |

151 was not independently audited by this agent in the fresh phase. Rank-one Stark was not selected; no exact Hexagon closure was identified here.

## Hexagon frameworks inspected and what they actually prove

### Square differences

[Eric Naslund,2611.00293v1](https://hexagonmath.org/2611.00293v1), *An Upper Bound Exponent of0.9999873 for Square-Difference-Free Sets*, claims s(N)≤C N^0.9999873. Its 603-page proof combines finite-field cohomology, GL2 representation theory, exact small-prime distributions and correlation estimates. The companion Lean result is weaker and conditional on five named analytic inputs; this is not an end-to-end verification. No listed open target in this audit was shown to reduce to the claimed square-difference bound. In particular, the GCD-sunflower upper bound needs N^(c/loglog N), which is vastly smaller than a fixed power saving, and the progression-ratio target needs a relative asymptotic, not merely a fixed power saving.

### Four-uniform matching

[Oleksiy Babanskyy,2610.00607v1](https://hexagonmath.org/2610.00607v1), *A computer-assisted proof of the four-uniform Erdős matching conjecture*, claims the full conjecture for uniformity **four**, all matching parameters and admissible orders. The machinery is a finite-board reduction, exact configuration counts, 51 endpoint records, two fixed inequalities, shadow estimates and deletion. This is a potentially useful finite-certificate design, but it does not prove the unrestricted-uniformity matching conjecture and does not directly settle any newly identified exact listed statement.

### Equal sixth powers and the Hypothesis K target

[Alon Amit,2610.00191v1](https://hexagonmath.org/2610.00191v1), *Brudno’s Families of Equal Sums of Sixth Powers and Bremner’s K3 Surface*, supplies geometric descriptions of existing families x⁶+y⁶+z⁶=u⁶+v⁶+w⁶. The relevant objects include elliptic curves480f1/480f4, a quartic rational curve, and rational curves/sections of a K3 surface. The paper enumerates bounded-degree curves and explains classical transformations. This does not assert, let alone prove, polynomially many representations of a common integer. Its curve parameters normally change the represented value. Padding a sixth-power identity to six summands changes neither this obstruction nor the lack of a construction for every exponent k. An elliptic family with many rational points of varying denominators cannot simply be cleared to one common integer with polynomial cost.

### Triangle-free graph coloring

[Bowen–Máthé–Pikhurko,2610.00677v1](https://hexagonmath.org/2610.00677v1), *Local independent sets and colourings of triangle-free graphs*, obtains independent-set probability at the log D/D scale and coloring at D/log D, with local/Borel refinements. This does not supply the fixed power saving asked for in159. It is also not a resolution of the sparse-half or max-cut triangle-free conjectures128/23.

### Permanent correlation: restricted matrix class

[Suvrit Sra,2610.00727v1](https://hexagonmath.org/2610.00727v1), *A Koteljanskii inequality for permanents*, gives

per(A_(S∪T)) per(A_(S∩T)) ≥ per(A_S) per(A_T)

for an inverse M-matrix A that is diagonally similar by a positive diagonal matrix to a symmetric matrix. Complex Gaussian moments and a Ginibre correlation inequality provide the framework. The hypotheses are essential, with a counterexample without symmetrizability. It is invalid to apply this to every complex Hermitian positive semidefinite matrix in the Marcus block-permanent target.

[Yair Lavi,2611.00429v1](https://hexagonmath.org/2611.00429v1), *A Conjecture on the Permanent of Positive Semidefinite Matrices*, proves its proposed quadratic character inequality only for n≤5 and proves the n=4 permanent-on-top case. It explicitly presents an unrestricted conjecture and implications to Lieb/Chollet, not an all-order solution. The known permanent-on-top counterexample is cited, so its implication must not be read backwards. [2611.00352v1](https://hexagonmath.org/2611.00352v1) is a full Marcus–Minc transform inequality for doubly stochastic matrices, a different statement from both Marcus block permanents and Marcus–de Oliveira normal-matrix determinants.

### Sensitivity and relevant variables

[Ricardo Pinho,2610.00514v1](https://hexagonmath.org/2610.00514v1), *A degree-three local-weight cap and an improved relevant-variable bound*, improves a local degree-three potential to5/4 and a relevant-variable constant to4.3576549226. This is a constant improvement, not the uniform cubic ordinary-sensitivity bound for block sensitivity or the uniform subquadratic exact-degree bound asked for by the two listed Math30 targets.

### Prime covering / Jacobsthal exact computation

[Alben Weeks,2610.00660v1](https://hexagonmath.org/2610.00660v1), *Computing Jacobsthal’s Function on Primorials*, gives exact values for indices65 through71 and constructive larger-index bounds through residue-covering search. It provides a useful exact-search framework, but not the all-large-x double cover467, all-block Grimm375, or optimal constant-one gap bound in1101. None of those universal targets is closed by a finite index table.

### Mordell uniformity check requested by the885 agent

[2610.00665v1](https://hexagonmath.org/2610.00665v1), *A Linear In Rank Bound For Integral Arithmetic Progressions On Elliptic Curves*, uses rank-dependent uniform Mordell–Lang estimates. It is not an absolute bound on rational points of all genus-five curves. The genus-five sources [2611.00231v1](https://hexagonmath.org/2611.00231v1) and [2611.00073v2](https://hexagonmath.org/2611.00073v2) determine particular modular-curve families; they do not provide uniformity for arbitrary four-column square-sum curves. No unconditional full Bombieri–Lang or absolute genus-five point theorem was found. Thus the885 reduction remains conditional and cannot be counted as completion.

### Group / dynamics / mechanics inventory

The [Group Theory inventory](https://hexagonmath.org/search?per_page=100&subject=math.GR) contains exact Cayley diameters, restricted subgroup-intersection theorems, Artin-group twisted conjugacy, module-length results and finite categorical lifting calculations. No full Herzog–Schönheim coset-partition theorem was found. The [Dynamical Systems inventory](https://hexagonmath.org/search?per_page=100&subject=math.DS) includes all-mass planar five-body finiteness, generic six-body finiteness, four-body counts and fixed-class billiards/flow results. None was identified as an exact still-open listed target; in particular, generic masses cannot replace every mass vector. Re-exposing an already solved catalogue target would not meet the current goal.

## Additional mathematical explorations: not solutions

These observations are independently reasoned filters, not theorems claimed by Hexagon.

1. **430**: Writing m=n−d, the desired property is m composite and minFac(m)>d. A balanced semiprime m≈n would allow d of order√n, but proving such an m in every required interval with the least factor larger than the actual gap is the issue. Replacing it by a nearest prime square makes the prime interval near√n too short, so it is not a viable elementary proof.

2. **461**: For distinct a,b in an interval of t consecutive integers, if their strict-t-smooth components are both u, their t-rough cofactors are coprime: any common prime would be≥t and divide0<|a−b|<t. Consequently gcd(a,b)=u. This supplies a useful exact characterization of each repetition class, but does not give a linear number of classes. The crude bound on class size by spacing u leads to harmonic losses rather than a fixed constant.

3. **951**: A natural construction using algebraic integers whose nonchosen conjugates have modulus≤1 gives product separation by an integer norm. For degree-one prime ideals the chosen positive generator is≥its prime norm, so this does not automatically beat ordinary prime counting. In a fixed real quadratic field, selecting a unit-normalized generator for each split prime ideal loses a constant density factor because its chosen embedding lies in[p,εp]. Counting both prime ideals does not itself produce a density coefficient>1. No counterexample resulted.

4. **774**: A linear-rank lower bound for every subset would yield finite partition into linearly independent sets by matroid partition, hence cannot furnish a counterexample to finite union of dissociated sets. A useful construction must exploit the distinction between ±1 relations and general rational dependence. Generic high-chromatic hypergraphs cannot simply be encoded as independent additive relations without destroying proportional dissociation.

5. **65ii**: The exact target compares graphs of the same order and edge count with complete bipartite graphs of those same parameters. Sparse high-girth graphs or disconnected repetitions do not immediately beat the reciprocal cycle-length sum. No certified finite counterexample was found.

## API / retrieval details

[Hexagon API root](https://hexagonmath.org/api/v1) was read successfully. It advertises:

- `/api/v1/openapi.json`
- `/api/v1/works`
- `/api/v1/works/{identifier}/source`
- `/api/query` (arXiv-compatible)
- `/api/v1/subjects`, `/api/v1/msc`, `/api/v1/tags`
- `/mcp`

The web tool rejected works/OpenAPI/query URLs in this environment despite reading the root. Earlier PowerShell network retrieval failed DNS. A hidden in-app browser attempt also reported the in-app browser unavailable. Thus no complete API dump was obtained by this agent; search/inventory records and primary pages supplied the sources above. Do not infer an exhaustive absence result from the search failures.

## Handoff

No fresh complete proof or finite counterexample emerged. The best currently concrete full-goal bridge identified by the team remains295: a real Hexagon Egyptian-fraction theorem is relevant, but the near-optimal-denominator-height obstruction still needs a new argument. The new322/Hilbert13 additions are genuine broad open statements; there is no weaker solved-variant escape in their exact quantifiers. The current note is intended to prevent invalid transfers and repeated dead-end searches while the active goal remains open.

## Full-archive audit:181 non-NT/CO primary records and a new finite attack

The parent subsequently retrieved all999 unique Hexagon records through the public API and saved them as `hexagon-all-works.json`. This supersedes the earlier retrieval limitation. The current330-target snapshot is in this same directory as `live-catalog.json`;288 entries have null status. This agent screened the181 primary-subject titles in math.MG(30), math.DG(13), math.GT(13), math.AG(45), math.GR(12), math.RA(28), math.CV(13), and cs.CC(27), then read abstracts and primary papers for relevant matches. Cross-listed geometry/linear-algebra candidates were also checked. This is a scoped archive audit, not a claim that every mathematical proof in those181 records was verified.

### Direct square-peg framework: useful core, failed general proof

[Faris Elmikdad,2610.00442v1](https://hexagonmath.org/2610.00442v1),9pages, was absent from the earlier title searches. Its final theorem asserts nonempty intersection of the chord Möbius band with its quarter-turn, for every Jordan curve. Reading the complete PDF reveals a real regularity gap: at zero-length chords it assigns a unique tangent direction, then uses a Jordan homeomorphism to claim an embedding into the blown-up chord space. Arbitrary Jordan curves have no such unique limiting direction.

The valid reformulation can be stated without tangents. Write the plane as C. For any Jordan curve γ, its unordered-pair space Sym²γ is a Möbius band. The map

q({z,w})=((z+w)/2,(z−w)²)

is a continuous embedding in C². With R(m,u)=(m,−u), nonboundary R-orbits in q(M)∩Rq(M) are exactly inscribed squares. The boundary γ×{0} is fixed byR. For a regular C1 curve, the blow-up boundary is given by the squared tangent direction, and the two lifted boundaries are disjoint. For a general curve, the full secant-direction fibre can intersect its antipodal image. Two perpendicular rays at a corner already demonstrate the failure of a unique boundary lift.

Moreover q(M) itself is topologically locally flat: Schoenflies gives an ambient plane homeomorphism h, and Sym²h is an ambient homeomorphism of Sym²C≅C² carrying the circle model and its diagonal plane to this model. This does **not** prove local flatness of the branched image (m,u)↦(m,u²), even when its restriction toM is injective. The missing requirement is equivariant local flatness at the seam of M∪RM; a general ambient straightening does not descend through the quarter-turn quotient. A normal-Euler argument based on quartic winding additionally needs an actual normal framing and an applicable locally-flat or wild-embedding theorem. Those steps were not established.

The primary2026 [finite-p-variation theorem](https://arxiv.org/html/2609.04918v1) covers1≤p<2 through uniform convergence of Liouville primitives, not arbitrary Jordan curves. Its Asano–Ike criterion is a concrete alternative boundary-control hypothesis. No nondegeneration bound in terms of inradius/area or general full-Jordan action-control theorem was proved here. The paper's unqualified final intersection assertion therefore cannot count as a full solution.

### New C4 rank47 class: concrete exact attack and its obstruction

The archive yielded [2611.00375v1](https://hexagonmath.org/2611.00375v1), including a new characteristic-two rank47 decomposition C4. The exact [complex4×4 rank≤47 catalogue target](https://conjectures.io/problems/math30catalog-source16) was individually revalidated as open. Testing a characteristic-zero lift of C4 was a genuinely concrete new finite route, rather than an inference from a similar title.

All five47-term decompositions in Table6 were automatically parsed, source-hashed and expanded correctly over F2. We then allowed all2256 factor entries to vary, formed all4096 equations for a lift modulo4, and solved the exact first differential system. Every class has Jacobian rank2117 and kernel dimension139, but all five affine systems are inconsistent. Full right/left-nullspace bases and explicit inconsistency certificates were saved. The team separately verified that the entire139-dimensional kernel is gauge, and analyzed ramified integral lifts in separate notes.

The complete source provenance, mathematical formulation, certificate checks and exact limitations are in [`matrix47/README.md`](matrix47/README.md), with executable `lift_mod4.py` and five `{class}_mod4.json` files. This rejects the proposed lift route for these classes; it does not settle complex rank47 in general. No complete open target was resolved.

For the next phase, a primary rational rank48 decomposition was located at [Lille's rank48 page](https://fmm.univ-lille.fr/4x4x4.html), and its small LRP data file was saved with hashes. It remains unconverted/unverified because its convention differs from PLinOpt. No long rank48 search was started.

### Other full-archive matches and boundaries

- The newly inspected degree-two junta theorem [2610.00301v2](https://hexagonmath.org/2610.00301v2) gives exactly max{4,q+1} relevant coordinates and a selector theorem. It supplies no all-degree sensitivity exponent improvement for Math30source20/21.
- The3×3 and4×4 finite-field rank papers [2610.00548v1](https://hexagonmath.org/2610.00548v1) and [2611.00372v1](https://hexagonmath.org/2611.00372v1) concern exact F2 rank. These are not a complex border-rank≥18 theorem; exact rank, border rank, and the base field cannot be interchanged.
- The Borsuk paper [2610.00163v1](https://hexagonmath.org/2610.00163v1) improves a high-dimensional exponential upper-bound base, not the dimension-four exact partition assertion.
- The full AG inventory contains Hodge/Tate/cluster/Hessian/vanishing results but no full septimic resolvent-degree, inverse-Galois or absolute genus-five rational-point bound. Jacobian/Hessian equivalences are different conjectures.
- The group inventory's [Unbalanced Group Theorem paper2610.00575v1](https://hexagonmath.org/2610.00575v1) repairs one classification argument. It is not a coset-partition/Herzog–Schönheim theorem. The explicit p-group word-map counterexamples likewise supply no partition with distinct subgroup indices.
- The exact and approximate CS algorithms do not automatically imply the polynomial-output-time Ramsey construction in78. In particular, the Esperanza/Siriaisa abstracts prove approximation or restricted-class statements and label their stronger claims conjectural; they are not polynomial algorithms for exact maximum independent set on all graphs.

The full archive improved candidate selection substantially. Its most concrete new outcome in this agent's scope was a fully checked obstruction to lifting the newly published C4 class, with an explicit next source for characteristic-zero search. That is methodological progress and a bounded mathematical result, not completion of the active breakthrough goal.

## Follow-up: finite Marcus–Chollet counterexample search

The rational rank48 multiplication seed mentioned above was subsequently parsed and verified by the parent; the parent owns the complex rank47 perturbation search. This agent pursued an independent finite permanent route. A PSD H violating per(|H|²)<=(per H)² would give an exact listed Marcus block counterexample by interleaving H direct-sum conj(H) into blocks diag(H_ij,conj(H_ij)). Lavi's primary progress page singles out complex order7/rank3 as an exception to its claimed low-rank Chollet proofs, providing a precise finite target.

The checked bounded runs found no violation:4523 general size-two block starts,350 size-three block starts, and8313 order-seven rank-three Chollet starts. The last had minimum numerical ratio about192/13, well above1; an exact Eisenstein-integer calculation identifies that observed positive-gap configuration. These searches establish no global bound. The exact reduction, primary links, validation and limitations are in [`counterexamples/marcus_chollet_attack.md`](counterexamples/marcus_chollet_attack.md). No new complete listed result was obtained.

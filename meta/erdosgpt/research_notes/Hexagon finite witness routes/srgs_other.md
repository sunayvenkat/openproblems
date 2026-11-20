# The other Hexagon SRGs and Erdős 151

Research round and follow-ups: 15 November 2026 UTC. **No counterexample to Erdős 151 was obtained.** The 306-vertex family's hereditary exclusion does not transfer to the other parameter sets. The original seven-double timeout has now been superseded by the exact second-moment obstruction below. Symmetry-restricted follow-ups and a Paley-input constraint search remain bounded evidence. A proposed general triangle-edge deletion reduction was refuted by an exact icosahedron certificate.

## What are the four graph constructions, and does the 306 argument generalize?

### Takeaway

The other graphs are Bush/Hadamard graphs on square grids. Their row and column fibres are independent sets, and the cross-fibre graphs are dense sign blocks rather than perfect matchings. The structural hypotheses of the 306 exclusion are absent. No universal exclusion of all induced subgraphs and all twin expansions is proved for these four families.

### Cited Findings

[Hexagon 2610.00194v2](https://hexagonmath.org/pdf/2610.00194v2), Theorem 4.3 and Sections 4.3–4.8, constructs graphs on \([n]\times[n]\) with parameters

\[
\left(n^2,\frac{(n-1)(n-2)}2,
\left(\frac n2-1\right)\left(\frac n2-2\right)+2,
\left(\frac n2-1\right)\left(\frac n2-2\right)\right).
\]

Two orthogonal clique spreads are deleted from a symmetric Bush-type Hadamard graph. Rank-one blocks arise either from Kharaghani's Hadamard/Latin-square construction or, in Construction 4.8, from a symmetric Hadamard matrix \(H\):

\[
(a,b)\sim(c,d)
\iff a\ne c,\ b\ne d,\ H_{ab}H_{bc}H_{cd}H_{da}=1.
\]

The explicit symmetric inputs and parameters are:

| n | Vertices | Parameters (v,d,λ,μ) | Symmetric Hadamard input |
|---:|---:|---|---|
| 20 | 400 | (400,171,74,72) | Paley II(9) |
| 24 | 576 | (576,253,112,110) | Paley II(5) ⊗ H₂ |
| 28 | 784 | (784,351,158,156) | Paley II(13) |
| 36 | 1296 | (1296,595,274,272) | Symplectic, two Latin-square inputs, or Paley II(17) |

The same paper constructs additional Kharaghani variants with these parameters and their complements. These are parameter analogues of Latin-square graphs, not established Latin-square graphs. The paper explicitly distinguishes those notions.

The exact 151 target and the completed 306 exclusion are recorded in [graph.md](../Hexagon%20series%20and%20covering%20transfers/graph.md). Writing \(\beta(G)=|V(G)|-\tau(G)\), a counterexample requires \(\beta(G)<H(|V(G)|)\), where \(\beta\) is the maximum weight of a set containing no nontrivial maximal clique.

### Inferences

For a fixed pair of distinct block rows \(a,c\), put \(x_b=H_{ab}H_{cb}\). The cross-row adjacency condition is

\[
x_b=x_d,\qquad b\ne d.
\]

Orthogonality makes the two sign classes of \(x\) have size \(n/2\). Thus this cross graph consists of two complete bipartite sign blocks with equal-column edges deleted. It is not a perfect matching. The row and column fibres themselves are independent because their edges were deleted.

In contrast, the completed 306 proof used clique fibres, perfect matchings between suitable fibres, a triangle-free colouring of the remaining cross graph, and a classification of all induced maximal cliques. None of those facts follows from the square-grid construction. For the symplectic 1296 graph, the diagonal \(\{(a,a)\}\) is itself a 36-clique, so the full cross-row graph even contains \(K_6\) and cannot have a red/blue edge colouring without a monochromatic triangle. This does not by itself disprove the existence of a triangle-free clique-hitting spanner: a large clique can be hit by one edge. It only blocks a direct transplant of the old cross-graph certificate.

### Gaps

No matching-fibre structure or alternative hereditary spanner was found. Failure to generalize the old proof is not evidence of a counterexample. All subsequent claims below are confined to their stated orders and weight profiles.

## What can be excluded rigorously without a search?

### Takeaway

All four entire source graphs are excluded by their large neighbourhoods. More usefully, every 67-vertex induced core with one doubled vertex is excluded, for every graph with the displayed SRG parameters. This is an exact spectral argument, independent of the chosen Hadamard input.

### Cited Findings

The source's nonprincipal eigenvalues are

\[
r=1+n/2,\qquad s=1-n/2.
\]

The previously established finite refutation route uses \(R(3,13)\le68\), hence \(H(68)\ge13\); its primary references are collected in [Small Ramsey Numbers](https://www.cs.rit.edu/~spr/ElJC/sur.pdf). The classical lower bound \(R(3,15)\ge73\), also illustrated in Example 4 of [*A generalization of generalized Paley graphs*, EJC 17 (2010), N25](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/EJC/Volume_17/PDF/v17i1n25.pdf), supplies a triangle-free 72-vertex graph with independence number at most fourteen. Restricting it gives \(H(68)\le14\).

### Inferences

For every graph \(G\), the open neighbourhood of any vertex is clique-free in the required sense: a clique contained in that neighbourhood can be enlarged by the vertex. Thus \(\beta(G)\ge\Delta(G)\). With independent-twin weights \(w_v\), the same argument gives

\[
\beta_w(G)\ge\max_{v:w_v>0}\sum_{u\sim v}w_u.
\tag{1}
\]

For the full source graphs, a balanced blow-up of \(C_5\) gives \(H(n^2)\le2\lceil n^2/5\rceil\). The source degrees 171,253,351,595 exceed the corresponding upper bounds 160,232,314,520. Hence none of the four complete source graphs refutes 151. Their complements have still larger degrees and are excluded as well. This assertion does not concern their arbitrary induced subsets.

For the stronger weighted filter, let \(A\) be a source adjacency matrix, \(V=n^2\), \(d=(n-1)(n-2)/2\), and let \(w\) be any nonnegative vector. Put \(W=\sum_vw_v\) and \(Q=\sum_vw_v^2\). Since

\[
A-sI-\frac{d-s}{V}J\succeq0,
\]

we have

\[
w^{\mathsf T}Aw\ge sQ+\frac{d-s}{V}W^2
=\left(1-\frac n2\right)Q+\frac{n-2}{2n}W^2.
\]

The left side divided by \(W\) is a weighted average of the neighbourhood weights of selected vertices. Therefore (1) gives the exact lower bound

\[
\boxed{\beta_w(G)\ge
\left\lceil\frac{n-2}{2n}W+left(1-\frac n2\right)\frac QW\right\rceil.}
\tag{2}
\]

This applies to every induced support: extend its weights by zero to the whole source.

For a 67-vertex core with one weight two and all others one, \(W=68\) and \(Q=70\). The resulting lower bounds are:

| n | Lower bound before rounding | Certified β lower bound |
|---:|---:|---:|
| 20 | 3627/170 | 22 |
| 24 | 1012/51 | 20 |
| 28 | 4329/238 | 19 |
| 36 | 263/18 | 15 |

Since \(H(68)\le14\), these are genuine exclusions of that whole one-double family for 151, not merely failures to meet the particular \(\beta\le12\) search threshold.

For a general weight-68 profile to satisfy the sufficient counterexample target \(\beta_w\le12\), equation (2) requires

\[
Q\ge\frac{68\bigl(68(n-2)/(2n)-12\bigr)}{n/2-1}.
\tag{3}
\]

Integer weights satisfy \(Q\equiv W\pmod2\), so \(Q\) is even. If all positive weights are one or two and exactly \(t\) vertices are doubled, then \(Q=68+2t\). Thus:

| n | Minimum even Q allowed by (3) | Necessary number of doubles | Maximum support size |
|---:|---:|---:|---:|
| 20 | 142 | 37, impossible at W=68 | No 1/2-weight profile can reach β≤12 |
| 24 | 120 | 26 | 42 |
| 28 | 104 | 18 | 50 |
| 36 | 82 | 7 | 61 |

These last restrictions address \(\beta\le12\), not every possible refutation using a stronger future lower bound for \(H(68)\).

### Gaps

Equation (2) does not exclude every weight profile, every induced order, or all twin blow-ups. In particular, the seven-double profile at \(n=36\) passes this necessary spectral test. Passing that test does not establish a small clique-free maximum.

## What was the one bounded seven-double attempt, and what did it establish?

### Takeaway

The exact source was reconstructed and matched to the published graph hash. The fixed-profile selection solver reached its 45-second limit without any primal candidate. The result is **UNKNOWN**. The profile was not proved infeasible, and no candidate was available for the weighted clique-avoidance verification.

### Cited Findings

The symplectic input is the paper's \(H=S-I\) on the 36 vectors \(x\in\mathbf F_2^6\) satisfying

\[
f_0(x)=x_0x_1+x_2x_3+x_4x_5=0.
\]

For distinct vectors, \(S_{xy}=(-1)^{B(x,y)}\), where \(B\) is the associated symplectic form. The reconstruction follows Construction 4.8 and the source's Appendix B. The complete executed model is [select_srg1296_profile.py](select_srg1296_profile.py), with its output in [srg1296_seven_double_attempt.json](srg1296_seven_double_attempt.json).

### Inferences

Before optimization, the script checked the sign/symmetry conditions and \(HH^{\mathsf T}=36I\) exactly, checked every source degree equals 595, and encoded the reconstructed graph in graph6 with a trailing newline. Its SHA-256 matched the published source file:

`ea647de0a9ac4ea7d0b27b5b55fc9ecd4e90eccd3d51ff1d4c1a2ccc39f884c2`.

The parent independently imported the constructor without running its main procedure, rebuilt the 1296-vertex graph, and reproduced this graph6 hash. It also checked the expected common-neighbour counts, 274 for adjacent pairs and 272 for nonadjacent pairs, at five sampled pairs. These limited independent checks passed. They were not a complete pair-by-pair SRG verification, a rerun of the optimization, or an infeasibility certificate.

The selection model used binary variables \(x_v,y_v\), with \(y_v\le x_v\), weight \(w_v=x_v+y_v\), and totals

\[
\sum_vx_v=61,\qquad\sum_vy_v=7.
\]

It imposed weighted degree at most twelve at every selected vertex, and total weight at most twelve in every row and column, since those fibres are independent and therefore clique-free. The degree constraints were encoded as

\[
56x_v+\sum_{u\sim v}(x_u+y_u)\le68;
\]

when \(x_v=0\), the bound follows from total weight 68. The attempt fixed the off-diagonal vertex \((0,1)\) selected. The source for treating this as symmetry breaking is [Section 4.6, Proposition 4.13(3), and Table 4 of the primary paper](https://hexagonmath.org/pdf/2610.00194v2): the symplectic group acts two-transitively on the 36 quadratic forms, its action induces graph automorphisms, and the listed graph orbits are the 36 diagonal vertices and the 1260 ordered off-diagonal pairs. Every 61-set meets the latter orbit. This group action was not independently reconstructed in the new checker; conservatively, the recorded numerical outcome may be regarded simply as a bounded fixed-start attempt. Its timeout supplies no global exclusion under either interpretation.

The actual command was:

```powershell
& 'C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe' 'research_notes/Hexagon finite witness routes/select_srg1296_profile.py'
```

The execution session was `99954`; it has completed and is closed. The result was HiGHS status 13, time limit reached, primal status none. Total elapsed time including reconstruction was 47.3842624 seconds.

Had a candidate been returned, the script would have enumerated its nontrivial maximal cliques and independently checked a weighted clique-free witness. It explicitly refuses to call a solver-only upper bound a certified counterexample. That second stage did not run because the selection stage returned no candidate.

### Gaps

At the time of that bounded attempt, the seven-double profile remained undecided. The exact second-moment argument below now excludes its required degree cap, independently of that solver. This does not solve 151.

## Exact second-moment exclusion of seven and eight doubles

Follow-up on 15 November 2026. This argument concerns the sufficient counterexample test \(W=68\), \(\beta_w\le12\), with every positive weight one or two. It excludes at most eight doubled vertices. It does not exclude every possible refutation of 151: in particular, the presently used bounds only place \(H(68)\) between thirteen and fourteen.

Let \(A\) be the adjacency matrix of any strongly regular graph with parameters \((1296,595,274,272)\). Then

\[
A^2=2A+323I+272J.
\]

Let \(w\in\{0,1,2\}^{1296}\), \(\sum w_v=68\), and let \(t\) count its entries equal to two. Its support has size \(M=68-t\), and \(\sum w_v^2=68+2t\). Put \(b=Aw\) and \(T=w^{\mathsf T}Aw\). If every selected vertex has weighted degree at most twelve, then

\[
T\le12\cdot68=816,\qquad
\sum_v b_v=595\cdot68=40460,
\]

\[
\sum_v b_v^2=2T+323(68+2t)+272\cdot68^2.
\]

Every \(b_v\) is an integer, so \((b_v-32)(b_v-33)\ge0\). At each selected vertex, \(0\le b_v\le12\), hence this product is at least \(420\). Summing gives

\[
420(68-t)
\le\sum_v(b_v-32)(b_v-33)
=2T+18368+646t
\le20000+646t.
\]

Consequently \(8560\le1066t\), so \(t\ge9\). For seven doubles the lower bound exceeds the upper bound by \(1098\); for eight doubles the excess is \(32\). Thus both profiles are impossible for the degree-cap test, and neither can produce \(\beta_w\le12\), because an open neighbourhood is clique-free.

The graph was reconstructed again, its published graph6 hash reproduced, and all \(840456\) unordered vertex pairs including the diagonal checked by exact integer bit counts. These checks verify all degrees and common-neighbour parameters, strengthening the earlier five-pair sample. The elementary integer inequalities were also checked directly throughout the possible range \(0\le b_v\le68\). Results are in `srg1296_second_moment_check.json`.

Nine doubles pass this necessary inequality. Passing it is not a feasibility result and says nothing yet about the maximum weight of a clique-free set. A separate bounded nine-double selection attempt is recorded in `srg1296_nine_double_attempt.json`; its solver status must be read from that file, without interpreting a timeout as infeasibility.

## Symmetry-restricted follow-up searches

The follow-up `select_srg_symmetry_profiles.py` constructs orthogonal transvections on the 36 singular vectors of the quadratic form and checks the resulting graph automorphisms directly. It verifies every row of each orbit quotient against the full graph, so its restricted degree constraints are exact. Transpose invariance, where used, is an explicit restriction on the candidate rather than a justified symmetry breaking for all candidates.

Seven completed models are recorded in `srg_symmetry_profiles.json`. The solver reported infeasibility for five models: the fixed sevenfold-plus-transpose weight70/t14 and threefold-plus-transpose weight68/t9 profiles; their versions allowing all one-or-two weights at those totals; and the sevenfold-plus-transpose weight36 version with degree cap8. These are floating-point integer-solver reports, not independent exact infeasibility certificates. The less restrictive order-three model without transpose (456 orbits) and order-two model with transpose (406 orbits) each reached 45 seconds without a primal candidate. Neither is excluded.

The total36/cap8 test uses the known equality \(R(3,9)=36\), and totals68 or70/cap12 use \(R(3,13)\le68\). The current [Small Ramsey Numbers survey](https://www.cs.rit.edu/~spr/ElJC/sur.pdf), Table Ia on printed page6, was checked for these inputs. No candidate reached the maximal-clique analysis stage. The shared analyzer's changed count/bound arguments were checked independently on unweighted and weighted five-cycles with exact optima two and three.

## A triangle-edge deletion reduction is false

A proposed route to the full151 statement was: repeatedly delete an edge in a triangle without increasing \(\beta\), eventually reaching a triangle-free graph on the same vertex set. Small-graph tests did not refute the needed existential deletion lemma through seven vertices. However, the icosahedron gives an exact obstruction.

For the 12-vertex icosahedron \(I\), one has \(\beta(I)=6\), while \(\beta(I-e)=7\) for every one of its thirty edges. The complete input edge list and explicit witnesses for all thirty deletions are in `tasks/erdos151-deletion-bridge.json`, generated and exhaustively checked by `tasks/erdos151-deletion-bridge.py` from the workspace root.

The upper bound before deletion also has a short counting proof. The graph has twenty maximal cliques, all triangles; each vertex belongs to five, and each vertex link is an odd five-cycle. Let \(T\) hit all triangles, write \(t=|T|\), and let \(f_j\) count triangles with exactly \(j\) vertices in \(T\). Every vertex outside \(T\) sees a vertex cover of its odd link, hence some adjacent link vertices both belong to \(T\). Thus \(f_2\ge12-t\). Incidence counting gives

\[
5t=20+f_2+2f_3\ge32-t,
\]

so \(t\ge6\), and \(\beta(I)\le6\). The checked six-vertex witness proves equality. Deleting an edge removes exactly two triangles and leaves every remaining edge in a triangle, so all maximal cliques are the remaining eighteen triangles. The saved seven-vertex witnesses are clique-free in each deleted graph. Exhaustive checking also gives the matching upper bound seven.

Connectedness and \(\beta<n/2\) do not repair the lemma. Attach a five-cycle to \(I\) by one bridge. The resulting connected 17-vertex graph has \(\beta=6+2=8<17/2\), while deletion of any triangle edge raises it to \(7+2=9\). Both component maximal-clique families remain maximal, giving the upper bounds; choosing the two cycle vertices away from the bridge gives the matching witnesses. This extension is checked in the same certificate. Neither graph violates151: these are counterexamples to a proposed proof reduction only.

## Paley input and checked rejection constraints

The Paley-II(17) Hadamard input was also constructed directly from the symmetric conference matrix of order18. Its Hadamard identity, all840456 source degree/common-neighbour checks, the order-four scaling automorphism and the orbit quotient were checked. The resulting labeled graph has graph6 hash `4c1c0d613a531524714ae5725fa2f9720fd4aebda8c2ba64ba613a964bec4b3f`. A different hash from the symplectic source is not a proof of nonisomorphism; no isomorphism classification is claimed.

This input, restricted to order-four scaling and transpose invariance, has178 vertex orbits. The initial weight68 and weight36 models returned necessary-condition candidates, but exact clique-free witnesses of weights36 and24 respectively rejected them. See `paley36_profiles.json`. A first independent-set/assignment-exclusion run is in `paley36_cut_search.json`; it found no full candidate.

The stronger weight36/cap8 run in `paley36_conditional_cut_search.json` retained77 independent-set constraints and37 conditional clique-free constraints. All114 saved certificates were checked again by reconstructing the graph using quadratic-residue membership rather than the initial exponent test. There were115 solver calls including the terminal time-limit call, with90.013 seconds cumulative search time and no candidate. This is not a complete exclusion of the restricted family, let alone of151.

The conditional constraints have an exact justification. Let \(S\) be a clique-free witness in a current induced core. For every nontrivial maximal clique of \(G[S]\), choose a present vertex outside \(S\) adjacent to all its vertices; such a blocker exists by clique-freeness. If all vertices of \(S\) and the chosen blockers remain present, \(S\) remains clique-free, even after adding further vertices to the core. Let \(J\) be the set of vertex orbits containing these required vertices, \(c_j=|S\cap O_j|\), and \(M=2|S|-b>0\), where \(b\) is the desired clique-free upper bound. For one-or-two weights \(w_j=x_j+y_j\), the valid constraint is

\[
\sum_jc_j(x_j+y_j)+M\sum_{j\in J}x_j\le b+M|J|.
\]

When all required orbits are present this enforces \(w(S)\le b\). If at least one is absent, the relaxed bound is at least \(b+M=2|S|\), so it excludes nothing on that basis. The construction was exhaustively checked on108 weighted triangle/diamond controls; every saved blocker certificate was also verified directly. These constraints make the finite search stronger without asserting the conjecture or assuming that one failed assignment rules out nearby cores.

## Ramsey-seed extensions: an exact private-neighbour obstruction

Checked15November2026. No complete151 solution or candidate was found. The [tracker](https://erdosproblems.ai/problems/151) was read again and records Open, with no settling claim. The following is a restricted-family exclusion, not an unrestricted graph theorem resolving the target. No originality or expert-review claim is made.

### The41-vertex target and the precise Ramsey input

A graph G on41 vertices with beta(G)<=9 would refute151. The necessary input is **R(3,10)<=41**, not merely the older42 bound: [Angeltveit, Theorem1.1, arXiv2401.00392v2](https://arxiv.org/html/2401.00392v2) proves this upper bound. We read the statement and proof structure, not independently repeated its extensive computer census. Thus every triangle-free41-vertex graph has an independent10-set.

The [Exoo39 adjacency matrix](https://cs.indstate.edu/ge/SmallRamsey/r3.10.39) was read from the author's site and transcribed to `tasks/erdos151-exoo39-matrix.txt`. Its0-colour graph is triangle-free, has167 edges, and has independence number9. Exact maximal-independent-set enumeration gives5217 maximal independent sets, of which4511 have size9. The saved transcription's SHA256 is `0efc627f51a2f230972e7abb8b23ab23d47ec81e0bf4cb8c7a5c47532707a6fb`; this is a local-file hash, not a claimed byte-for-byte remote-download hash. Direct download failed DNS; the web source supplied all39 rows.

An initial edge audit found160 edges whose deletion creates an independent10-set, with an explicit witness saved for each, and seven noncritical edges. These are only seed diagnostics, in `tasks/erdos151-exoo39-edge-audit.json`; they do not classify arbitrary supergraphs.

### Necessary private sets

Let H be an induced triangle-free subgraph of G with alpha(H)=a, and suppose beta(G)<=a. For each v outside H define

    D_v={u in V(H): vu is a maximal clique of size2 in G}.

Every maximum independent a-set I of H must meet D_v. Indeed I union{v} has size a+1, so it must contain a nontrivial maximal clique of G. Since I is independent and v is its only new vertex, such a clique can only be an edge vu with u in I. The set D_v is independent in H: an H-edge between two of its vertices would form a triangle with v, contradicting maximality of their incident edges. If v,w outside H are adjacent, then D_v and D_w are disjoint, since a shared u would likewise form a triangle. In particular, a triangle in G-H requires three pairwise disjoint independent sets, each hitting every maximum independent set of H.

A second elementary observation handles the alternative. If both H and G-H are triangle-free, colour edges within these two parts red and edges between them blue. Both colour graphs are triangle-free. Add every maximal edge of G to the red graph; this cannot create a red triangle, since a maximal edge belongs to no G-triangle. Every maximal G-clique of size>=3 contains a red edge, because a triangle cannot lie wholly in the bipartite blue graph; all maximal2-cliques were explicitly added. Thus the red spanning graph F is triangle-free and meets every nontrivial maximal G-clique in an edge. Every independent set of F is clique-free in G, so alpha(F)<=beta(G).

Combining these observations with R(3,10)<=41: if a triangle-free37-vertex seed H has alpha9 and **no three disjoint independent transversals of its maximum independent sets**, no arbitrary four-vertex extension G of H can have beta(G)<=9. A new triangle would contradict the private-set condition, while a triangle-free new graph would give the forbidden triangle-free41-vertex F with alpha<=9. This argument does not assume the new vertices are independent, a clique, or symmetric.

### Completed exact finite checks

The script `tasks/erdos151-private-neighbours.py` checks every one of the741 vertex pairs deleted from Exoo39. In every resulting37-vertex seed the maximum independent sets are nonempty and have size9. A complete recursive enumeration finds all inclusion-minimal independent sets hitting those maximum sets, then checks every possible disjoint triple. **None of the741 seeds has a disjoint triple.** Checking minimal sets suffices, since any independent transversal contains a minimal one, and shrinking preserves disjointness. This excludes all four-vertex extensions of all these seeds, not every41-vertex graph. Exact records are in `tasks/erdos151-private-neighbours.json`.

The recursion was independently calibrated against literal subset enumeration on all208 unlabeled nonempty graphs of order<=6. A second verifier, `tasks/verify-erdos151-private-neighbours.py`, checks completeness differently: it enumerates maximal independent sets of each seed with Bron--Kerbosch, then all subsets of those maximal sets that can contain a transversal. Every valid subset must contain one recorded minimal profile. It also checks each profile's independence, hitting property and minimality, and checks absence of disjoint triples directly. It passed all741 cases, inspecting2505902 maximal independent sets and1942528 relevant subsets. Results are in `tasks/erdos151-private-verification.json`. This verification uses no floating-point infeasibility report.

For a different seed family, `tasks/erdos151-circulant-extension.py` enumerates all undirected triangle-free circulant38 connection sets of degree<=9 up to multiplication by a unit modulo38. There are258 representatives. Degree<=9 covers every possible circulant38 with independence9, since any triangle-free graph of degree>=10 already has an independent10-set in a neighbourhood. The unique retained representative with independence9 has connection set

    {+/-1,+/-3,+/-5,+/-12,19} modulo38,

171 edges, and4294 maximal independent sets. This is a reproduction of a small known Ramsey graph, not a new Ramsey record. Deleting vertex0 leaves435 maximum independent9-sets and precisely four minimal private profiles, listed in `tasks/erdos151-circulant-extension.json`. Every profile contains5,12,26,33, so even two profiles cannot be disjoint. The independent verifier also checks profile completeness for this seed:3438 maximal independent sets and512 subsets of its sole maximal independent transversal. By vertex transitivity one deletion represents all38 choices. This seed likewise cannot yield the required41-vertex counterexample by arbitrary four-vertex extension.

The earlier three small MILP/exploratory JSON records (`erdos151-exoo37-private-condition.json`, `erdos151-exoo37-private-calibration.json`, `erdos151-exoo37-private-exact.json`) are superseded by the exhaustive exact741-case records for proof purposes. Their infeasibility statuses were not treated as exact certificates.

### Other source update and remaining boundary

[Morris--Sahasrabudhe--Verstraete, arXiv2607.16118v1](https://arxiv.org/html/2607.16118), Theorem1.1, establishes f_(s,s+1)(n)=Theta(sqrt(n log n)) for fixed s. Section6.1 gives construction constants growing with s, with an improved O(s^(3/2)sqrt(log s)) dependence discussed there. This does not provide the constant comparison with H(n) needed for151. No transfer to a new counterexample or a full proof was found.

The full151 target still needs an unrestricted proof or one actual finite graph with certified beta(G)<H(|G|). No graph meeting that inequality is saved. The next search must change the old seed or its induced structure; the fully excluded extension families should not simply be rerun.

## Complete circulant exclusions at four finite orders

Checked15November2026. **No full solution or counterexample was found.** The [tracker](https://erdosproblems.ai/problems/151) was freshly read and still records Open and no settling claim. It also lists an unverified partial claim for all graphs through39 vertices; the23-,28-,36-vertex checks below must not be presented as a new general small-order theorem. The direct catalog target refresh failed access; the saved catalog contains the same151 target.

Put beta(G)=n-tau(G), as above. Every open neighbourhood N(v) contains no nontrivial maximal clique of G, since any clique contained in it extends by v. Hence beta(G)>=Delta(G). For a circulant of order n, a counterexample with beta below t must therefore have degree at most t-1.

The new searches enumerate every undirected connection set of the required degree, identifying only multiplication by a unit modulo n. No claim that multiplier equivalence exhausts graph isomorphism is needed: it is sufficient to retain one representative of each such orbit.

| Order n | Witness size t | Degree cap | Raw connection sets | Multiplier classes |
|---|---|---|---|---|
|23|7|6|232|22|
|28|8|7|756|162|
|36|9|8|4048|818|
|41|10|9|6196|314|

**Every one of the1316 representatives has an explicit clique-free t-set.** The odd-order41 graphs actually have even degree, so degree at most9 means degree at most8. The search uses actual inclusion-maximal cliques, with constraints forbidding only full nontrivial maximal cliques. It does not replace beta by the independence number.

The36-vertex script and records are `tasks/erdos151-circulant36.py` and `.json`. The other orders use `tasks/erdos151-circulant-jumps.py` and `.json`, reusing only the search and literal witness predicate. A randomized greedy ordering finds candidates; if it fails, a finite exhaustive subset search is available. Every saved witness is checked literally, so the conclusion does not depend on a probabilistic success estimate or a solver infeasibility status.

Two separate verifiers expand each recorded orbit under all units and explicitly enumerate all11232 raw connection sets again. They check disjoint orbit coverage without the searcher's canonical-minimum routine. For each witness they inspect every subset and ensure that a clique on at least two vertices has a common outside neighbour, so it is not maximal in G. In total8640512 witness subsets were inspected. All checks passed. Files: `tasks/verify-erdos151-circulant36.py`, `tasks/verify-erdos151-circulant-jumps.py`, and their saved verification JSON outputs.

To complete the exclusions, independent triangle-free examples give H(23)<=7, H(28)<=8, H(36)<=9 and H(41)<=10:

* Order23: circulant steps +/-1,+/-3,+/-8, independence7.
* Order28: steps +/-1,+/-3,+/-8,14, independence8.
* Order36: retain vertices0..35 of the previously checked circulant38 with steps +/-1,+/-3,+/-5,+/-12,19, independence9.
* Order41: start with that circulant38, add vertices x,w,z, put N_old(x)=N_old(0), N_old(z)=N_old(1), and add the path x-w-z. Independence10.

The41-vertex construction is elementary: the original vertices0,1 are adjacent. Every maximum independent set avoiding N(0) must contain0, and the analogous assertion holds for1. Consequently N(0) union N(1) hits every independent9-set. Choosing both x,z therefore permits at most eight old vertices, while choosing w permits at most nine; choosing at most one of x,z permits at most nine. The graph is triangle-free and has independence10. This is a bound example, not a new Ramsey record.

The verifier implements a separate pivoted Bron--Kerbosch routine, without the searcher's graph library, for all these upper bounds. It also rechecks the38-vertex seed. Its maximal-independent-set totals are respectively161,392,2630,6228, and4294 for the38-vertex control, with independence numbers7,8,9,10,9. Calibration uses the empty9-vertex graph, K6 and C5. The earlier NetworkX calculations agree with those totals; their small records are in `tasks/erdos151-circulant36-H-upper.json` and `tasks/erdos151-circulant-jumps-H-upper.json`.

Thus **every undirected circulant graph at each of the four stated orders satisfies151**, including all higher degrees by beta>=Delta and the displayed H(n) upper bounds. This excludes finite families only. Noncirculant graphs and every other order remain outside the result. No expert review, formal build, originality assertion or external submission is claimed.

The edge-Ramsey filter and proper-five-colouring filter discussed during this turn were found again in the older `Open Hexagon witness attacks/counterexamples/README.md`; they were not new results and were not recounted as such. Likewise the extensive168 archive already contains the relevant phase and arithmetic obstructions and was not restarted.

# Round state: Hexagon global witness constructions

## Active full goal

Genuinely NEW COMPLETE solution of a live-open conjectures.io problem using published Hexagon groundwork. Known solved targets, partials, finite gadgets and construction-class exclusions do not count. **ACTIVE / UNACHIEVED.** Previous/current turns are PROGRESS from authoritative proofs, exact certificates and changed construction boundaries. Do not mark complete or blocked.

Report: [Hexagon global witness constructions.md](../../reports/Hexagon%20global%20witness%20constructions.md).

## Geometry: exact completed boundaries

- Live Erdős 1082(i) is universal over all finite planar n-point sets with no three collinear and asserts at least floor(n/2) distances. A sixteen-point general-position seven-distance set would fully refute it.
- Source is Hexagon 2610.00534v1 Section 10 sixteen-point triangular-lattice X, squared palette D={1,3,4,7,9,12,13}, 42 collinear triples; earlier Erdős–Fishburn attribution retained. No full target result.
- First menu subset_switch.py/json: every one of 65,534 nonempty proper subsets fails the necessary two-colouring condition on source collinear triples. Hand proof uses six central groups, six four-point shell lines and an odd triangle of opposite-colour constraints. Consequently ANY two-piece rigid repair of X fails general position, with arbitrary rigid motions/centres and palette.
- Complement symmetry assumption was corrected BEFORE execution. U-switch and complement-switch use different centroids and need not be congruent. Both actual menus visit ALL 65,534 masks; no half-menu/complement reduction.
- Final additional menu palette_component.py/json allows collinear intermediate states and uses NO hypergraph prune. Requires sixteen distinct points and all cross squared distances in the SAME fixed D. Complete visited=65,534; failures=64,755; survivors=779; no noncongruent classes.
- Exact saved-coordinate aggregation: 652 survivors literally X, 127 literally -X; all have 42 collinear triples. Negative masks comprise all three outer points plus arbitrary antipodal shell pairs and optionally origin, excluding full set; 2^7-1=127.
- Cross-distance criterion is exact: for subset size k and coordinate sum s, Q(2s-k(p+q)) must belong to k²D. Zero absent from D prevents cross collisions. Within-block distances remain fixed. Survivor checks cover all 120 pairs, all 560 triples and complete coordinate-set isometry, not distance histograms.
- General centroid-switch formula has correction: d'_iq=2 average(d_q)-d_iq+2(r_i²-average(r²)). Clean D'=HDH requires centroid-concyclic selected points; otherwise rank-two correction terms are present. Ordinary Godsil–McKay colour conditions are trivial only in the stated centroid-concyclic planar setting, not a universal switching exclusion.
- Isometry equivariance, especially negation, and the complete source menu prove every FINITE composition keeping distinctness and original D at EACH step stays in {X,-X}. Empty switch identity and full switch global reflection cover omitted endpoint masks. No second-step menu needed.
- Outside scope: changed seven-value palettes, temporarily >7 distances, collisions, general multiblock motions, different seeds/disconnected realizations. Geometry remains globally unresolved.

## Pfaffian constructions and exact domains

- Full source20 natural target: uniform C,epsilon>0 for every finite Boolean f, s(f)<=C max(1,degree_R f)^(2-epsilon). Advertised live-open; patched Lean body remains unrecovered. No Lean build/body-level verification claimed. Hexagon 2610.00694v3 provides completion groundwork, not the full exponent theorem.
- Decomposable paired pencil: invertible real skew J order 2r, updates u_i v_i^T-v_i u_i^T, normalization v_i^T J^-1 u_i=1, full-cube ternarity. Then F multilinear degree<=r, F(0)=1, F(e_i)=0, and 1-F² Boolean of degree<=2r with sensitivity n.
- Exact block equivalence: Omega standard matching form, R=Omega+U^T J^-1 U. Zero diagonal pair blocks encode normalization, Pf(R on whole pairs S)=F(1_S), rank(R-Omega)<=2r. Conversely real skew rank factorization of R-Omega rank 2r reconstructs a decomposable pencil. Paired-principal ternarity is weaker than all-scalar principal unimodularity; do not substitute the stronger condition as necessary.
- Three pairwise wedge-zero updates force restriction 1-x-y-z and fail ternarity. Coordinate edges in a COMMON ambient basis therefore have degree<=2 at each coordinate and n<=2r. Applies under global basis changes, not to all individually decomposable updates.
- Genuine coupled C5 example: F=1-sum x_i+sum cycle-edge x_i x_j is ternary everywhere. Real algebraic Fourier formulas give explicit order-four J/updates and decomposable factorizations. Completion sensitivity five, actual degree four. This is a positive finite control, not an asymptotic counterfamily.
- Sharp half-order-two theorem: n<=5 ONLY FOR DECOMPOSABLE normalized ternary updates. Pair/triple inequalities plus Mantel reduce n<=6; equality support two disjoint triangles has raw homogenized rank seven, impossible as a pullback of the six-dimensional order-four Pfaffian form. Decomposability ensures raw multilinearity and is ESSENTIAL.
- HIGHER-RANK SCOPE CORRECTION: arbitrary order-four linear skew pencils CAN have n=6. Set s=x1+x2+x3, t=x4+x5+x6, Q=tau²-(3/2)tau(s+t)+(1/2)(s²+t²). Exact Q=p²+q²-w² with p=(s+t-3tau)/2, q=(s-t)/2, w=sqrt(5)tau/2 gives an order-four Pfaffian template (a,f)=(p+w,p-w), (b,e)=(q,-q), c=d=0. Base Pf=1; each update Pf=1/2 and rank four.
- On the Boolean cube this F is 1-NAE3(first triple)-NAE3(second triple), hence ternary with singleton zeros. Raw squared-variable terms disappear under Boolean reduction. Reduced quadratic coefficient rank can exceed raw rank, so the decomposable rank-seven contradiction does NOT apply. Final scope QA checked and pfaffian.md updated; do not attribute this late control to an independent review paragraph that only covers the decomposable theorem.
- General higher-rank linear skew pencils still have raw degree<=r; Boolean reduction cannot increase it. Singleton zeros/full-cube ternarity give the same square-completion criterion. Near-quadratic unbounded higher-rank families remain unconstructed and unexcluded.
- Graph-independence route: full induced ternarity iff no induced cycle length divisible by three, by primary Kalai–Meshulam theorem and cycle evaluations. Primary chromatic boundedness gives absolute finite K, no numerical value used. Restricting ANY normalized label h(0)=1,h(1)=0 to maximum independent set gives OR, so ACTUAL degree>=alpha(G)>=n/K. This is not just an outer-degree bound and does not classify nongraph pencils.
- Non-graph all-handle-pairs C5 packing fails already on two overlapping cells: pair values -alpha²,-alpha*beta,-beta² lie strictly between -1 and zero. Within-handle basis changes do not fix scalar diagonal blocks. Arbitrary intercell mixing is outside the proof.

## Fresh-target bridge and terminal records

- Erdős 617 live-open: every r>=3 edge-colouring of K_(r²+1) in r colours should contain r+1 vertices omitting a colour. Balancedness only yields alpha(G_c)<=r. Hexagon 2611.00176v1 requires C4-freeness, near-extremal edges, q²+q vertices and even sufficiently large q. No justified universal reduction.
- Standard merged-direction affine-plane q² colouring cannot extend by one vertex: each unmerged colour-neighbour set must contain a whole parallel line; two distinct required lines intersect and force conflicting edge colours. This restricted observation relies on prior public groundwork and is not full 617 or a priority claim.
- Green40, Erdős653 and Erdős944 were already approved on live pages and excluded before success claims. No replacement target sweep after the focused round.
- subset_switch.py/json: exit 0, 0.0312228 s internal (0.476 s process), all masks hypergraph-pruned.
- verify_switch.py: independent algebra/incidence controls, no producer import/search; PASS exit 0, about 0.492 s process. Verifies reflection isometry/involution, corrected cross-distance identity, and hand-proof incidences.
- palette_component.py/json: complete exit 0, 0.5420348 s internal (1.036 s process). All 779 positive coordinate/isometry certificates independently replayed with all distances/triples; rejected-mask completeness checked by loop inspection, NOT an independent rerun of the full menu. Certificate SHA256 f52e6f22e98453a9174ac0189c68914713394912c70c20c3bdd267de9cd2904a.
- One fixed r=3/six-edge Pfaffian cube control fails forward-coordinate family; no broader parameter search. Exact algebraic C5/block/rank proofs reviewed separately. No optimizer, new asymptotic family, broad cube/rank menu or source sweep remains.
- geometry.md, pfaffian.md, fresh_target.md, independent_review.md are final; all researchers, computations, validation and scope QA TERMINAL. No candidate, live handle or pending review.

## Precise next boundary

A full solution still needs changed-palette global geometry or another seed/realization, or a genuinely near-quadratic coupled decomposable/higher-rank Pfaffian family with full-cube ternarity (or an unrestricted theorem resolving the target). Neither finite C5 nor six-variable rank-four-update controls imply a uniform family. Direct sums give linear variable count only.

Do not rerun the two 65,534-mask menus, old inversion/local-deformation seed routes, coordinate-edge controls or C5 packing unchanged. Do not generalize n<=5 beyond decomposable updates, confuse paired with all principal conditions, infer actual Boolean degree from outer polynomial degree, assume changed palettes were covered, or count approved targets/partials as fulfillment. Goal remains active and unachieved.

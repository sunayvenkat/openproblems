# Active research goal: not achieved

The user requires a genuinely new, complete resolution of a problem still open on conjectures.io, using actual Hexagon groundwork. Settled problems, partial bounds, local exclusions and formalization defects do not count. Do not mark the active goal complete on the basis of this folder. No Lean requirement was imposed.

## Authoritative catalogue and archive

- `hexagon-all-works.json`: all999 distinct Hexagon works, obtained by paginated public API; accompanying titles file.
- `live-catalog.json`: fresh330-entry snapshot, not the older307-entry file in another research folder. Counts288 null/open,33 solved,3 solved_documentation_pending,2 in_review,1 formalization_defect,2 research,1 proof_claimed.
- `extract_catalog.cjs` extracts the fresh Next.js page and asserts cardinality and known statuses. `catalog-page.html` preserves its source. Revalidate a selected live target before claiming closure.
- Full primary-subject and cross-list audits are in `full_nt_archive_audit.md`, `full_co_archive_audit.md`, and `fresh_crossmatches.md`.

## Main matrix attempt and exact limits

Live target: https://conjectures.io/problems/math30catalog-source16, exact complex4x4 multiplication with≤47 products, still open when read this round.

Hexagon framework: https://hexagonmath.org/2611.00375v1, five known rank47 F2 schemes. Data and all work in `matrix47/`.

For each of AT47,KM47,C3,C4,C5, all2256 variables are allowed to change, including initial zeros. Exact Jacobian rank2117, kernel139. The mod4 correction equations are inconsistent; full left-null and kernel certificates are stored and checked. A second independently built exact verifier shows the smooth term-rescaling/GL4^3 gauge image is exactly the entire139-dimensional kernel. All47 rank-one tensor columns are independent.

`ramified_lift_obstruction.md` proves that the gauge condition upgrades the mod4 exclusion to all integral mixed-characteristic DVR lifts, including ramified lifts and residue extensions. `ramified_nonlift_analysis.md` includes a projective/weight-integrality strengthening. None classifies all characteristic2 schemes or excludes every complex scheme. **This is not a global rank≥48 proof.**

The exact rational48-product Lille seed was converted and verified in all4096 tensor coordinates (all three factor-coordinate orders transposed; output denominator8 cleared). Four1000-step deleted-term ALS starts and sixteen4000-step perturbed starts found no rank47 decomposition. Small perturbations converge to residual norm1; larger ones often develop large cancelling coefficients. These are numerical failures, not lower bounds.

Analytic gradient/Hessian checks at one stalled residual1 point passed, but ARPACK failed to converge after2001 iterations and again after a bounded81 iterations. No Hessian sign conclusion was obtained. Results and code record this inconclusiveness; no related job remains running.

`matrix47/smirnov/` exactly reconstructs all46 terms of Smirnov1412.1687, including the exceptional entry gamma46_(2,3)=x+x^2. All4096 constant coefficients and all negative-power cancellations are checked. Objective exactly37x²+53x⁴+37x⁶+3x⁸+4x¹⁰+2x¹². An alpha-flattening diagonal11-minor has determinant x²¹. Hence error rank≥11 for every nonzero complex x; adding one/two products cannot work, and retaining≥42 of these46 terms cannot produce an exact≤47-term scheme. A tiny diagonal3-minor diag(-x³,-x,x³), determinant x⁷, has an independent stdlib verifier. Parent reran both verifiers successfully. Border rank is not exact rank.

## Other bounded routes: no complete results

-366: Pell squarefree-base search b≤500,index≤60,x≤10^30; every candidate rejected, including exact residual factorizations. Does not control all bases/supports.
-307: exact square-discriminant support reduction,3,843,126 particular supports near initial prime prefixes, no witness. Not all supports of those sizes.
-295: Hexagon short Egyptian representations give an upper bound only. Bounded excess forces large prime factors into a bounded number of huge outliers; no contradiction with available height bounds. Notes state the gap.
-885: rational square grids reduce to genus5 curves; Faltings gives individual finiteness, not the needed uniform bound.
-317: large-prime congruence screen through10^5 repeats an existing stronger2*10^5 report. Direct dilation of a fixed witness cannot supply infinitely many endpoints. No asymptotic result.
-49: exact strict-totient LIS agrees withπ(N) for every2≤N≤10^7. Nondecreasing-totient counterexamples do not apply. A prime p with no prime in(p(p-1),p²) would give a counterexample; none is known here.
-951: eventual quantifier requires infinitely many violations in one fixed infinite system. Finite density bumps are insufficient.
-Marcus block permanent:4523 blocksize2 and350 blocksize3 numerical starts found no violation. Exact reduction: a Chollet counterexample H gives Marcus via interleaved H⊕conj(H), whose2x2 block permanents are|H_ij|². Focused rank3/order7 Chollet8313 starts likewise found none, minimum observed192/13. This is not a theorem that every such matrix satisfies it. `counterexamples/marcus_chollet_attack.md` records exact scope and primary sources.
-151/65ii: completed record is `counterexamples/README.md`. The65ii structured-core search checked140483 core invariants and135894 core/part comparisons, representing1921071 comparisons across orders, with no counterexample; arbitrary tree/isolate tails are handled analytically. Its target fixes both order and edge count, so comparisons changing order are invalid.151's three fresh seeds were audited; the Google60-vertex triangle-free graph is five-colourable and excluded. The Exoo81/98-vertex seeds lie outside that class. A complete exact filter proof excludes graphs admitting an edge2-colouring with no monochromatic triangle; adding maximal2-clique edges afterward cannot create a triangle. A151 counterexample must therefore be edge-Ramsey(3,3), haveχ≥6 andΔ<H(n), among other existing filters. One untested finite route is a67-vertex core with one weight-two vertex and weighted clique-free maximum≤12; its68-vertex false-twin expansion would contradictH(68)≥13 fromR(3,13)≤68. No such core was found or synthesis launched. All research processes and tool cells finished; no jobs remain running.

## Continuation discipline

Do not redo the solved108 exposition from the preceding ordinary turn; the user rejected it. Do not recycle speculative square-peg blowup/local-flatness arguments, unverified QRH consequences, fixed-exponent results for all-exponent targets, or isolated numerical minima as full resolutions. A new attempt should identify an exact quantifier-compatible bridge and a genuinely different construction, not merely extend the completed random searches. The current goal remains active and unresolved.

## 15 November checkpoint: series, covering and graph transfers

**No complete listed problem was resolved; the active goal is unchanged.** The authoritative concise report is [`reports/Hexagon series and covering transfers.md`](../../reports/Hexagon%20series%20and%20covering%20transfers.md). Fresh detailed notes are in `research_notes/Hexagon series and covering transfers/`.

- `series.md`: completed exact transfer/novelty audit for269,263,264. The complete two-prime argument was already due to Fan; three-prime carries obstruct fixed finite kernel separation. No universal irrationality conclusion.
- `covering.md`: completed exact624 packing equivalence, local rank lemma over every field, and explicit fractional-relaxation barrier. Literature novelty of the lemma is not established. Next exact action: an integral cross-colour inequality excluding the symmetric fractional assignment uniformly for n≥ε2^h, handling mixed ranks.
- `graph.md`, `verify306_exclusion.py`, `srg306_cross_NAE.json`, `srg306_exclusion_verified.json`: complete exclusion of every induced/twin-expanded member of the exact Hexagon SRG306 source. Independent graph reconstruction matches the paper hash; all7,500 cross edges,10,000 triangles, fibre structure and maximal-clique checks passed. Root independently reran the verifier successfully. Do not sample67-cores inside this source again. This is a source-family theorem, not a full151 solution.
- `binomial.md` and `cyclotomic396.md`: completed396 forward/backward transfer audit, verified classical CRT/cyclotomic smooth blocks, uniform treatment of every prescribed finite prime set, and an infinite carry-free counterexample family to the proposed smoothness implication. Balog–Wooley1998 already supplies smooth strings. The missing requirement is simultaneous higher carries for all newly arising prime factors; no396 witness for every k was constructed.

The final number-theory append was reread before this report. All jobs finished; no process, tool cell or unverified candidate remains pending. These completed paths must not be re-labelled as the full user objective.

## 15 November checkpoint: integral covering and global matrix deformation

**The full goal remains active and unresolved.** The concise checkpoint is [reports/Hexagon integral covering attack.md](../../reports/Hexagon%20integral%20covering%20attack.md); detailed notes are in `research_notes/Hexagon integral covering attack/`.

- `integrality.md` proves only `p(h)≤(2/3+o(1))2^h`, an additive constant gap, with literature novelty unestablished. `extension.md` and the kernel countermodels block the proposed one-colour and removal amplifications. The required cross-colour density increment remains unproved.
- `amplification.md` corrects the earlier M-versus-diagonal confusion and gives exact small counterexamples to the naive recursions. `additional.md` proves the random-kernel list barrier even at growing dyadic scales and records the qualified density-increment criterion. The parent independently reran `verify_capacity.py` and `verify_countermodel.py`; both passed. These are mechanism barriers, not a full 624 result.
- `live_delta.md` finds no mathematical catalogue or Hexagon metadata changes. `density.md` and `literature.md` record the exact merging and published-theorem parameter gaps; no modern coding/disperser theorem inspected closes 624.
- `matrix47_global/README.md` records a genuinely different full-deformation attempt: all 46 border terms plus the extra 47th could change. All source-coordinate, gradient and first-sweep checks passed. The 18 L-BFGS, 8 ridge and 6 aligned stages all finished; best residuals were about 0.130909, 0.0948092 and 0.0988258, with large cancelling terms. No exact scheme or rank lower bound resulted.

All computations are terminal, including the final aligned matrix run. No tool cell, background process or exact candidate remains pending. Do not mark the goal complete or repeat these bounded searches as if they were unfinished.

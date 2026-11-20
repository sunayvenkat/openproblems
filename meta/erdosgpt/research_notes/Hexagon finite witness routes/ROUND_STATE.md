# Round state: Hexagon finite witness routes

15 November 2026. **No new complete solution of a still-open listed target. Goal unresolved. All computations terminal; no candidate awaiting certification.**

## Terminal computations

- **151, symmetry and Paley follow-ups:** seven symplectic quotient models completed: five scoped infeasibility reports without exact certificates, two45s timeouts with no primal. A Paley-II(17) labeled source was constructed and fully parameter-checked; its initial necessary-condition candidates were rejected by exact clique-free witnesses. A stronger weight36 conditional-constraint search ended at90.013s after115 calls, with77 verified independent-set and37 verified conditional clique-free constraints, no full candidate, and terminal time-limit status. Its restricted family remains unresolved. See srg_symmetry_profiles.json, paley36_profiles.json, paley36_cut_search.json, and paley36_conditional_cut_search.json.
- **151, SRG1296:** follow-up exact second-moment proof now excludes at most eight doubles for the weight68, selected-degree-at-most12 test: it forces 8560<=1066t, hence t>=9. The old seven-double solver timeout is superseded for this necessary condition. The published graph6 hash was reproduced again and all840456 unordered pairs including the diagonal checked exactly, verifying the full SRG parameters. The nine-double profile (59 selected vertices) timed out at90s with **no primal, UNKNOWN**. No maximal-clique stage ran and no151 counterexample was obtained. See srgs_other.md, srg1296_second_moment_check.json, and srg1296_nine_double_attempt.json.
- **677:** exact scans terminal with no collision. Raw starts1..50000,lengths1..64. All-start endpoint scans: k5,gaps5..11729; k6,gaps6..5251; k7,gaps7..2707; k8,gaps8..1424. Bounded exclusions only. See lcm.md and both result JSONs.

## Completed mathematical routes

- **151 deletion bridge:** false. The icosahedron has beta6, while deletion of each of its30 edges gives beta7. A triangle/link counting proof gives the original upper bound, and explicit deletion witnesses are saved. Attaching C5 by a bridge yields a connected17-vertex version with beta8<17/2 and beta9 after each triangle-edge deletion. Thus connectedness and beta<n/2 do not repair the reduction. These are not counterexamples to151. Certificate/checker: tasks/erdos151-deletion-bridge.json and .py from workspace root.
- **151 other SRGs:** full400/576/784/1296 sources excluded by neighbourhood bounds. Spectral argument excludes all67-core/one-double68 expansions. No hereditary exclusion of arbitrary supports/profiles. Old306 proof does not transplant.
- **243:** exact Koizumi dynamics and reduction rules checked. Fixed-seed linear-numerator engineering fails by prime divisor of seed-square-minus-one. Unreduced numerator exp(o(n)) still allows unbounded jumps. Cook's bounded-increase termination hypothesis is absent; moving CRT plus exact denominator coupling unresolved. Hexagon00428 has a different weighted series. See243_dynamics.md.
- **1056/1072:** fixed-prime prime-free factorial theorem lacks varying-prime ordinary-factorial uniformity. Fixed interval-length common-root construction leaves finitely many primes by nonzero resultants. No growing-pattern or full prime-coverage theorem. See factorials.md.
- **835:** corrected old composite-divisibility explanation. Complement closure and unique extension equivalence with large sets of S(k-2,k-1,2k-1) proved for evenk. No required large set, universal exclusion or topological chromatic bridge. First surviving casek16. See johnson.md.
- **Wang:** sign-reversing signed row/column self-equivalence, including transpose, impossible for real Hadamard order>2. Excludes one mechanism, not nonvanishing proof. No zero witness. See wang_hadamard.md.

## Withdrawn finite-search rankings

- **287:** practical small-witness ranking withdrawn. Author README reports rebuilt max-denominator exclusion through858988211239796718174213 and length bound implying >about3.7e23 terms beyond it. **Author's Lean kernel not independently rerun.** No SAT/scan launched. See287.md.
- **373 maximal_solution:** historical all-factor n<=e^80 frontier attributed to primary publication/coauthor account, not our computation. No identity or numerical scan. Factorial-seeded largest-factor(n-2)! route excluded for n=m!. See373.md.
- **686/699/647:** prior work/frontiers reread; no new numerical searches. 699 requires p>=i; all-prime carry gap remains. 647 prime-chain interface is already subsumed by published work; no universal tail bound. See686-699-647.md and shortlist.md.

## Continuation boundary

No validated complete candidate exists. Do not present UNKNOWN as infeasible, bounded exclusions as complete resolutions, author frontiers as independent computations, or mechanism exclusions as breakthroughs. Do not repeat earlier624/matrix paths or already-excluded finite ranges. Continue only with a different construction or an exact theorem closing an unbounded regime.

Report: C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/reports/Hexagon finite witness routes.md.

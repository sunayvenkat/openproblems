# Round state: Hexagon odd order witness routes

## Active objective and outcome

The goal remains a genuinely NEW COMPLETE solution of a live-open conjectures.io problem using published Hexagon groundwork. Known solved statements, partials, local rigidity, source-family exclusions and finite diagnostics do not count. **ACTIVE / UNACHIEVED.** Do not mark complete or blocked. This and the previous round are progress turns because exact proofs and independently checked exclusions changed the remaining mechanisms.

Report: [Hexagon odd order witness routes.md](../../reports/Hexagon%20odd%20order%20witness%20routes.md).

## Completed geometry route: Erdős 1082(i)

- Live-open [full target](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i): every finite planar n-point set with no three collinear has at least floor(n/2) distances. No asymptotic qualifier. Sixteen distinct general-position points with at most seven distances would fully refute it.
- Actual Hexagon 2610.00534v1 Section 10 seed: triangular metric Q(a,b)=a²+ab+b²; X={integer points with Q in {0,1,3}} union {(-2,0),(0,2),(2,-2)}. Sixteen points, squared palette {1,3,4,7,9,12,13}, multiplicities 33,24,18,24,9,6,6. Has 42 collinear triples. Source attributes older examples to Erdős–Fishburn. No new seed or independent certification of the paper’s global upper bound is claimed.
- **Exhaustive inversion reduction:** use V=J(X minus {0}), w=J(c), J(u)=u/Q(u). Fifteen pinned distances with at most seven radii force three V-points on one circle. They are noncollinear, forcing w to an exact circumcentre. Thus all real/algebraic possible centres are covered by the 455 triples, not a rational grid.
- Exact menu terminal: 455 triples; 45 collinear, 410 noncollinear; 163 distinct circumcentres. Dispositions: 135 pinned-palette failures, nine source poles, one w=0, eighteen fully checked finite survivors. Each survivor has exactly seven pinned-star distances, but 49–67 GLOBAL distances and 12–30 collinear triples. No witness.
- Conclusion: every finite non-pole inversion/Möbius image of this particular seed, including post-similarities/reflection, fails. Source poles do not produce a finite sixteen-point set. No changed seed or arbitrary remote configuration is covered.
- **Local deformation system:** 120 equations Q(pi-pj)-D_colour=0, with 32 point coordinates plus seven squared-palette variables. Exact 120x39 Jacobian rank 35, nullity four. Kernel consists precisely of two translations, metric rotation (-a-2b,2a+b), and scale (delta p=p, delta D=2D).
- Actual anchors are geometric (0,0) and (1,0), at lexicographic ZERO-BASED indices 7 and 12. Gauge fixes coordinate columns 14,15,24,25. Do not confuse them with the first two array points. Similarity nullvectors on the anchor coordinates have determinant -2. Saved 35x35 gauge minor determinant is -396718580736.
- Gauge inverse function theorem proves unique nearby solution after similarity, including nonlinear branches with vanishing first-order tangent. Palette gaps >=1 and seven occupied disjoint +/-1/3 intervals force every sufficiently close <=7-distance configuration to preserve the original equality partition. Hence ALL sufficiently close seven-distance realizations are similarities and retain collinearity.
- Scope: qualitative LOCAL similarity rigidity only; no explicit rigidity radius, global classification, general-position witness, or full 1082 theorem.

## Completed odd-order Boolean route

- Source20 natural target remains uniform C,epsilon>0 over all finite Boolean f: s(f)<=C max(1,degree_R f)^(2-epsilon). Advertised target live-open; patched Lean body remains unrecovered. No Lean proof/build needed or claimed. Hexagon 2610.00694v3 supplies forced-branch identities, not an exponent theorem.
- Literal fixed-root parity derivative: A supported on one parity implies complementary Fourier coefficients, degree(zA+B)>=1+ceil(n/2). Holds for nonzero real A, without unit-Pfaffian classification. Adding roots while retaining parity support does not help.
- Character-only unit-Pfaffian classification is FALSE. Switching/transitive-tournament reordering includes restricted-permutation inversion parity, generally a quadratic phase on subset bits. A small exact countercontrol verifies this; the Fourier bound remains valid.
- Genuinely mixed one-root Möbius/Pfaffian generating polynomial, not raw table: full-cube ternarity forces Kij=1 for j-i>=2 and K_(i,i+1)=1+t_i with t_i in {-1,0,1}. Exact expansion is weighted path matchings times unmatched (1-xj) factors. At input S, only a perfect matching of the selected path survives.
- Thus F² is the indicator of matching vertex sets; top coefficient of 1-F² is (-1)^(n+1) times the positive number of active-path matchings. Degree exactly n. ALL normalized Boolean labels y(0)=1,y(1)=0 also have degree n by induced odd-input zero values and parity noncancellation. This is only this coefficient class.
- Wider fixed-order affine-skew pencil remains OPEN/UNCONSTRUCTED: F=Pf(J-sum xi(ui vi^T-vi ui^T))/Pf(J), J invertible skew order 2r. Decomposable updates imply multilinearity/degree<=r. Conditions vi^T J^-1 ui=1 and F(1_S) in {0,+1,-1} for EVERY S would give full sensitivity n, degree<=2r. n>=r^(2-o(1)) would refute full source20. No such near-quadratic full-cube ternary family has been constructed, and no theorem excludes all such families.
- Raw low-rank bordered tables have a large-set zero cutoff, causing a layer-root degree obstruction. Positive rank-one skew border has rank(I-A)>=n-1. These restrictions do not classify arbitrary signed borders or the wider pencil.

## Arithmetic source-transfer audit

- Live-open Erdős 11 includes ell=0: every odd n>1 is squarefree k+2^ell. A counterexample needs square divisors of every positive remainder n-2^ell, 0<=ell<=floor(log2 n).
- Hexagon 2610.00651v1 Theorem 4.2 is false under its literal fixed-finite-interval statement. c=5 gives a=1,2 and b=4,3; p=3 satisfies the stated case conditions, yet valuation-one probability is 1/2 instead of 1/3, valuation-two probability zero instead of 1/9.
- Complete-unit-residue/p-adic laws are a different valid model. CRT over integer residues is not independence of exponent events along a fixed powers-of-two orbit.
- No Erdős 11 refutation. A self-consistent CRT witness would need exponent classes covering through the logarithm of the ACTUAL resulting n, including ell=0. No such certificate/proof or credible bounded witness menu was produced. Other theorems in that paper were not broadly audited.

## Terminal verification and exact next boundary

- All six notes final: finite_graph.md, deformation.md, odd_boolean.md, arithmetic_witness.md, deformation_review.md, geometry_review.md. Every researcher, review, computation and process is terminal. No candidate, source request, integration task or optimizer handle remains.
- inversion_witness.py/json: single prescribed 75 s cap menu, complete exit 0, about 0.093 s internal (0.54 s process). Complete orbit reduction/certificates, not a generic grid.
- deformation_jacobian.py/json: single exact Jacobian/source check, exit 0, about 0.092 s internal (0.52 s process); rational row selection and separate fraction-free determinant routine.
- review_deformation_certificate.py / deformation_certificate_review.json: independently authored standard-library Fraction replay, no producer imports or new rank/minor selection; PASS exit 0, about 0.453 s. Rebuilt all 120 Jacobian rows, checked 480 null pairings, independent motions and saved 35-minor.
- geometry_review_check.py / geometry_review_checks.json: independent SymPy symbolic Gram-form differentiation and exact domain elimination, no producer helpers; PASS exit 0, about 2.16 s. Checked all 410 noncollinear/45 collinear triple incidence certificates, 163 centres, eighteen full images; independently rebuilt 120 equations/Jacobian and checked minor/null-action determinant.
- check_odd_identity.py / odd_identity.json: exit 0, PASS; one symbolic n=4 identity, one 16-input control at t=(-1,0,1), and unit-border character countercontrol. Four active-path matchings, degree/sensitivity four, top coefficient -4. No new rank, matrix, parameter grid or Boolean label menu.
- No source/target sweep or additional menu after the single focused followup. Do not repeat these inversions, this seed’s infinitesimal repairs, or old parity/rank controls unchanged.
- A future geometric route needs a genuinely different seed, distance colouring or disconnected realization; local source rigidity does not exclude them. Boolean work needs a genuinely mixed full-cube completion beyond the classified path model. Arithmetic work needs actual self-consistent exponent coverage. None is a candidate or promised solution.

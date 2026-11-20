# Round state: Hexagon palette changes and products

## Active objective and status

Genuinely NEW COMPLETE solution of a live-open conjectures.io problem using Hexagon groundwork. Known solved statements, partials, finite gadgets and restricted exclusions do not count. **ACTIVE / UNACHIEVED.** This and the preceding turn are PROGRESS because exact uniform proofs/certificates changed the remaining mechanisms. Do not mark complete or blocked. No originality/novelty-priority audit has established a new published result.

Report: [Hexagon palette changes and products.md](../../reports/Hexagon%20palette%20changes%20and%20products.md).

## Geometry: proved one-subset all-palette component

- Live target [Erdős 1082(i)](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i): every planar n-point general-position set has >=floor(n/2) distances. Sixteen points/no three collinear/<=7 distances would fully refute it.
- Seed X is Hexagon 2610.00534v1 Section 10 triangular-lattice example, old Erdős–Fishburn attribution. Squared D={1,3,4,7,9,12,13}, sixteen distinct points, 42 collinear triples.
- Prior complete fixed-D menu: all 65,534 nonempty proper subsets, 779 successes=652 X+127 -X. Prior JSON unchanged, SHA256 f52e6f22e98453a9174ac0189c68914713394912c70c20c3bdd267de9cd2904a. No rerun this round.
- New reduction: six equilateral witnesses force C={1,3,4,7,9,12} under every binary partition. If any colour-13 source edge is internal, <=7 output palette must be D. Otherwise all six colour-13 edges cross. Their graph is three disjoint two-edge stars, so exactly 2^3*2^7=1,024 assignments cover ALL potential changed <=7 palettes. No collinearity prune; complements retained.
- changed_palette.py/json complete, visited=1,024, 974 sixteen-distinct outputs, 38 valid <=7 positives=22 X+16 -X, all D and 42 collinear triples. Other distinctness counts: 24 with fourteen points, 20 with thirteen, six with eleven. Of 46 seven-positive-distance outputs, eight have collisions and are invalid.
- CRITICAL overlap: all 38 positives match old fixed-D records. Total successful proper one-subset switches remains 779, NOT 817.
- Consequently EVERY one-subset switch of X retaining sixteen distinct points and <=7 distances yields literally X or -X, WITHOUT a fixed-palette assumption. Negation equivariance plus empty/full identity/reflection proves every finite permitted one-subset path stays in {X,-X}. No changed palette can arise along such a path.
- Outside this component theorem: >7 intermediate distances, collisions, other seeds, non-centroid motions, unrestricted multiblock operations.

## Three-piece witness test: complete, composition scope limited

- Exact family: partition X into exactly three nonempty unlabelled blocks and simultaneously half-turn every block about ITS OWN centroid. No fixed-palette test.
- Canonical restricted-growth total S(16,3)=7,141,686. Source-triple-pruned full partitions=7,079,928. Proper three-colour leaves geometrically evaluated=61,758.
- Evaluated leaves: 3,918 collision failures; 57,678 distinct outputs with >7 distances; 162 distinct <=7 positives. Exact positives=42 X+120 -X, every one original D and 42 collinear triples. No one-step general-position witness.
- Rejection accounting is exact: 7,079,928+61,758=7,141,686 and 3,918+57,678+162=61,758. Rejected branches were inspected/accounted, NOT independently re-enumerated.
- CRITICAL: pruned partitions may have collinear few-distance outputs; their palettes were NOT computed. The 162 proper-colouring positives do NOT classify all three-block intermediates.
- Therefore NO unrestricted three-block composition theorem, and NO unrestricted union closure with one-subset switches. A narrower union closure is valid only if EVERY three-block step additionally has no collinear triple inside a current block. Do not drop this extra condition or label the result generically “at most three pieces.”
- Arbitrary block rotations/translations, simultaneous two-block centroid half-turns, other centres and seeds are not classified here.

## Product theorem and precise remaining gap

- Live source20 natural target: uniform C,epsilon>0 for every finite Boolean f, s(f)<=C max(1,degree_R f)^(2-epsilon). Hexagon 2610.00694v3 supplies exact completion groundwork, not this exponent theorem. Earlier patched-Lean-body caveat unchanged; no Lean build claimed.
- Products F=prod_(j=1)^r L_j, L_j=1-sum_i a_ji*x_i, F(e_i)=0 and ternary everywhere give 1-F² Boolean, sensitivity n at zero, degree<=2r. Updates can affect many factors; decomposable-update common-factor bounds do not apply.
- V_j={L_j(x):F(x)!=0}, K=max_j |V_j|. Recursive essential-cover theorem: n=O(((K+1)r)^(3/2) log((K+1)r+1)). Needs only singleton zeros/base normalization and stated spectra, not additional nondegeneracy.
- Primary inputs checked: Sauermann–Xu 2310.05775 Definition 1.1/Theorem 1.2 essential cover lower bound, Lemma 2.4 per-plane support<=2m. Projected minimal covers retain all coordinate/private-witness hypotheses.
- Recursive proof: zero-factor planes plus one chosen factor's spectrum levels cover cube; level one is mandatory. Retained factor-support union U has dimension bound in k+K. Set U=0 and remove k charged factors. Remaining singleton zeros persist and spectra shrink. Iteration has disjoint U and total charge<=r. Stopping after one minimal subcover would leave a gap.
- Integer-valued ternary products: all factors at a nonzero-product input are +/-1, hence K<=2 and n=O(r^(3/2) log(r+1)). Arbitrary signs, overlap and unbounded zero-masked values permitted.
- New real signed support theorem independently checked: if each variable affects <=2 factors, n<=14r. Zero-one columns<=2r; nonunit columns oriented from unique coefficient-one anchor; each anchor has <=2 outgoing neighbours; <=2r support pairs, each <=6 variables by Boolean-reduced quadratic/Mantel bound. Thus <=12r nonunit variables.
- Applying restriction to any larger product shows at most 14r of its variables have support<=2. Near-quadratic factor-count families need all but O(r) variables affecting >=3 factors, AND K>=r^(1/3-o(1)). The spectrum condition concerns the maximum, not every factor.
- Essential distinction: r is factor count/raw expression degree bound, NOT actual Boolean degree after reduction or arbitrary labels. Neither theorem proves source20 even for every integer-product-representable Boolean function. A large expression may reduce to small degree.
- Finite signed compensation control: two real factors yield n=5 via F=1-NAE3(first triple)-XOR2(last pair), degree-four square completion/sensitivity five. Individual nonzero-set values can include +/-2 and +/-1/2. Repeated copies give only linear size.
- Direct two-slot gadget packings fail at exact pair values -1/4,-3/2,-9; 14r theorem excludes all repairs staying in two-factor support, not dense couplings.
- Unrestricted real/rational growing-spectrum products, actual-degree cancellation, and noncommuting higher-rank pencils remain unconstructed/unexcluded. No uniform family or full target proof.

## Exact terminal artifacts and validation

- All six notes final: palette_changes.md, three_pieces.md, products.md, independent_review.md, geometry_review.md, product_review.md. All researchers, reviews, computations and handles terminal. No candidate, source request or pending task.
- changed_palette.py/json: complete exit 0, 0.0641559 s internal /0.550 s process, 120 s cap. verify_changed_palette.py independently replays ALL 1,024 cases, all pair distances, 38 positive triple lists, forced triangles/stars; no producer imports/new menu. SHA256 33a8d2e52b22c291470ca91bfec96c341f105b36a361a9e11c55340c4995f1be.
- three_pieces.py/json: complete exit 0, 0.5100249 s internal, 120 s cap; 177,325 prefixes, 169,371 forbidden-prefix cuts with exact completion counts; no timeout frontier.
- verify_three_pieces.py: standalone Fraction replay of all 162 saved positives, no producer imports or new partitions; PASS exit 0.
- Additional independent replays recorded in product_review.md (about 0.99 s) and verify_geometry_review.py/geometry_review.json (0.4224397 s internal /0.893 s process). Latter checks 19,440 pairs and 90,720 triples using independent metric formula, all 162 coordinate/canonical/moment certificates; no partition menu rerun. SHA256 a39b260534601562f4ed17729203e30bcff823a5e5786a0ccaf5a1ef63db5c00.
- Product bounds are exact analytic proofs with independent logical/source review, not new finite coefficient/rank menus. The 14r theorem's author scope audit is distinguished from the independent mathematical check in independent_review.md.

## Next-state boundary

Do not rerun completed subset/partition menus, old seed inversions/local deformations, or two-slot packings unchanged. Do not extrapolate the three-block positive classification to pruned states or claim unrestricted union closure. Do not replace factor count with actual Boolean degree or impose small spectra on arbitrary real factors.

Further full-goal work needs a genuinely different geometric mechanism/seed or a uniform dense, growing-spectrum product construction (or a theorem controlling the actual-degree gap/unrestricted target). No such next route is a validated candidate or promised solution. Goal remains active and unachieved.

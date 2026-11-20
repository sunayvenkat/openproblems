# Independent audit of palette changes and product obstructions

15 November 2026. The stated recursive spectrum theorem, its integer-factor corollary, the final two-factor-support lemma, and the one-subset changed-palette component argument pass this audit. These are restricted construction results. Neither full conjecture is solved. No new target, subset menu, rank menu, or numerical search was run in this review.

## Does the recursive essential-cover bridge prove its claimed factor-count bound?

### Takeaway
Yes. The minimal-subcover, projection, private-witness, restriction, and factor-budget steps are all valid under the stated normalization and nonzero-set spectrum bound. Integer-valued factors in a ternary product have spectrum size at most two on the product's nonzero set. The conclusion bounds n by factor count r; it is not an actual Boolean-degree theorem or an unrestricted real-product theorem.

### Cited Findings
- Sauermann and Xu's Definition 1.1 requires: whole-cube coverage, occurrence of every coordinate in a retained hyperplane equation, and a cube vertex private to each plane. Their Theorem 1.2 gives m>=10^(-2)*d^(2/3)/(log d)^(2/3) for dimension d>=2. Their Lemma 2.4 says each plane of an essential m-plane cover uses at most 2m coordinates. These exact statements were checked in the primary PDF. — [Essential covers of the hypercube require many hyperplanes, pp. 1–3](https://arxiv.org/pdf/2310.05775)
- The reviewed theorem concerns L_j=1-sum_i a_ji*x_i, F=product_j L_j, F(e_i)=0, and V_j={L_j(x):F(x)!=0}, with |V_j|<=K. Every factor has value one at the origin. — products.md (reference-only archive omitted)

### Inferences

**Inverting the source bound.** The theorem gives d<=1000*m^(3/2)*log d. Coordinate occurrence together with the per-plane support bound gives d<=2m^2. Hence d=O(m^(3/2)*log(m+1)); d=1 is absorbed into the constant. The affine bit/sign cube change preserves nonzero coordinate coefficients, coverage, and private witnesses.

**The right whole-cube cover.** At a current recursive stage choose any nonconstant factor L_1. The zero-factor planes L_j=0, together with all level planes L_1=v for v in V_1, cover the current cube: a point with F=0 lies in a zero plane, and a point with F!=0 has its L_1 value in V_1. All planes are proper; constant-one factors are omitted. The origin lies in exactly one member, namely L_1=1, so every subcover must keep this member. Other zero planes cannot duplicate it because they miss the origin.

**Minimalization and projection.** In an inclusion-minimal subcover let J index retained zero-factor planes, put I=J union {1}, k=|I|, and U=union_(j in I) supp(L_j). Every retained level plane has the support of L_1. Thus all retained planes depend only on U. Conversely every coordinate of U occurs in some retained plane: the relevant zero plane, or the mandatory level plane L_1=1. These statements also hold after duplicate planes are identified and assigned one available label, since equal affine hyperplanes have identical coordinate supports.

Project to the U coordinates. Coverage survives because every U assignment lifts to a full assignment. A private full-cube witness remains private after projection because every retained plane ignores the other coordinates. Coordinate occurrence holds by the support-union definition. Thus all three essential-cover conditions hold on this smaller cube; mere minimality on the original cube is not incorrectly used to assert occurrence of discarded coordinates. The number of retained planes is at most |J|+|V_1|<=k+K, so

|U|<=C*(k+K)^(3/2)*log(k+K+1).

**Restriction and spectra.** Set all coordinates in U to zero, after charging their size by the preceding cover. Every factor indexed by I becomes identically one, because its entire current support lies in U. Remove them. Some other factors may also become one and may be removed for free. The remaining product is still one at zero and zero at every remaining singleton: these are the original restricted evaluations, and all removed factors equal one. Any nonzero input of the new product lifts to a nonzero input of the old product by placing zeros on U. Hence each remaining factor's new nonzero-set spectrum is a subset of its previous one. The same K remains valid.

**Termination and budget.** Each stage removes at least one charged factor, because L_1 is charged. Charged factors cannot be used again, so sum k_l<=r. The removed coordinate sets are disjoint. If coordinates remained with no nonconstant factors, the singleton-zero condition would fail; therefore every coordinate is eventually removed. Since k_l>=1 and K>=1,

k_l+K<=(K+1)k_l,

sum_l k_l^(3/2)<=(sum_l k_l)^(3/2)<=r^(3/2).

Summing the stage bounds proves exactly

n=O(((K+1)r)^(3/2)*log((K+1)r+1)).

The covering argument itself needs no ternary alphabet beyond the assumed small spectra. For integer-valued factors with ternary product, every factor at a nonzero product input is a nonzero integer and their product is +/-1. Each must therefore equal +/-1, giving K<=2 and n=O(r^(3/2)*log(r+1)). Arbitrarily large values hidden behind a zero factor are irrelevant to V_j and do not invalidate this argument.

**Final two-factor-support lemma.** The additional n<=14r statement also checks without computation. Restrict first to variables whose coefficient columns contain only zeros and ones. The nonnegative delta=1 peeling proof gives at most 2r such variables. Every other variable with column support at most two has exactly two nonzero entries, uniquely of the form (1,t), t not in {0,1}; orient its support pair from its coefficient-one row.

If one anchor had three distinct outgoing neighbours, choose one variable for each. Write s_i=1-t_i!=0. Selecting a pair gives F=-s_i*s_j, which must have absolute value one. The three pair equations force |s_1|=|s_2|=|s_3|=1. Selecting the triple gives F=-2*s_1*s_2*s_3, of absolute value two, a contradiction. Thus each anchor has at most two distinct outgoing neighbours, and there are at most 2r distinct unordered nonunit support pairs.

Restrict all variables to a single support pair, setting the others to zero. Its Boolean-reduced product is a normalized ternary polynomial of degree at most two, with constant one and all singleton coefficients -1. Pair values force pair coefficients in {0,1,2}; triple values force the support graph's independence number to be at most two. Mantel's bound on its complement and the full-input coefficient sum give choose(q,2)-floor(q^2/4)<=q, hence q<=6. This is the general quadratic bound, not the decomposable-Pfaffian-only q<=5 bound. Therefore nonunit variables number at most 12r, and the total is at most 14r.

The same argument can be applied to the column-support-at-most-two subfamily of an arbitrary larger product by fixing all other variables to zero. Thus at most 14r variables of any such product can have that small column support. The restriction is per variable, not a bound on how many variables a factor may involve.

### Gaps
- Neither theorem compares factor count with the actual real degree after cube reduction or Boolean labelling. A small actual degree can coexist with a larger expression or raw factor count. No sensitivity-versus-actual-degree conclusion was inferred.
- The spectrum theorem does not bound K for arbitrary real factors. The 14r theorem does not cover variables supported on three or more factors.
- No unrestricted real-product classification, noncommuting Pfaffian classification, asymptotic counterfamily, or full source20 proof follows.
- This is a mathematical audit; no Lean formalization or independent novelty claim was checked.

## Does the changed-palette reduction cover all new one-subset transitions?

### Takeaway
Yes. The six equilateral triangles force six old colours under every binary subset partition. Any genuinely new at-most-seven palette must lose colour 13, so all old colour-13 edges must cross the partition. That graph is three disjoint two-edge stars, giving exactly 1,024 assignments. All saved cases replay correctly; there is no changed-palette sixteen-distinct survivor.

### Cited Findings
- The argument and exact triangle/star coordinates are in [palette_changes.md](palette_changes.md). The producer has no source-collinearity prune and retains collinear intermediate outputs. — [changed_palette.py](changed_palette.py)
- The saved menu is terminal and complete with 1,024 visited cases. A new verifier replayed every stored reflection using exact Fraction centroids, all 120 pair distances per case, all 38 survivor triple lists, all triangle witnesses, and the precise six colour-13 edges. It generated no subset masks or new menu. It printed PASS and exited 0. — [Verifier](verify_changed_palette.py), [data](changed_palette.json)

### Inferences

Every two-colouring of a three-vertex equilateral triangle has a same-colour pair. A subset switch applies an isometry on the selected block and the identity on its complement, so that pair's distance survives. The six verified triangles therefore force C={1,3,4,7,9,12}, even if an output has other collisions.

If an old colour-13 edge is internal to either block, 13 survives too. An output with at most seven distances then has exactly the old palette D=C union {13}, already covered by the previous complete fixed-D classification. Otherwise every colour-13 edge crosses the binary partition. Independent checking confirms the six edges form exactly three disjoint K_(1,2) stars. Each star's centre colour determines the opposite leaf colours, giving 2^3 choices, and the other seven vertices give 2^7 choices. Hence the space has size exactly 1,024. Each recorded mask satisfies these conditions and all 1,024 masks are unique, proving complete coverage without a second mask enumeration. Both complementary masks are retained.

The replay found exactly the recorded distinctness counts: 974 sixteen-distinct, 24 fourteen-distinct, 20 thirteen-distinct, and six eleven-distinct outputs. Exactly 38 sixteen-distinct outputs have at most seven positive distances. All have palette D and 42 collinear triples; 22 are literally X and 16 literally -X. The full positive-palette histograms agree with the saved record. Certificate SHA-256 is `33a8d2e52b22c291470ca91bfec96c341f105b36a361a9e11c55340c4995f1be`.

The prior fixed-D file's SHA-256 was also checked against the reference recorded by the new producer: `f52e6f22e98453a9174ac0189c68914713394912c70c20c3bdd267de9cd2904a`. The old full classification plus the new reduction therefore proves that every one-subset switch from X retaining sixteen distinct points and at most seven distances returns X or -X, without assuming a fixed palette. The new 38 successes are already among the old 779 successes; they are not additional outputs.

Centroid switches commute with negation, and empty/full switches are respectively identity/global reflection. Induction consequently proves closure in {X,-X} under every finite sequence of one-subset switches satisfying the same distinctness and at-most-seven conditions at each stage. The absence of a new palette is proved by the classification; it is not an imposed transition rule.

### Gaps
- Paths with collisions or more than seven intermediate distances, other seeds, and operations other than one-subset centroid switches are outside this component theorem.
- No full Erdős 1082(i) proof or refutation follows. The output component retains 42 collinear triples.

## What precisely survives from the three-piece audit?

### Takeaway
The three-piece computation completely excludes one-step general-position witnesses in its specified family. It does not classify all three-piece seven-distance intermediates or their unrestricted compositions, because source-collinear blocks were pruned before palette evaluation.

### Cited Findings
- The producer first rejects every partition with a monochromatic source collinear triple. This is sound for a general-position target because each block undergoes one rigid half-turn. The 162 saved positives arise only among 61,758 proper three-colour partitions. — [three_pieces.py](three_pieces.py), [terminal data](three_pieces.json)
- The notes now explicitly state this distinction in their opening and limitations. — [Corrected three_pieces.md](three_pieces.md)

### Inferences

Every one of the 7,079,928 pruned partitions has a collinear triple in its immediate output, so none can be a one-step general-position witness. Nevertheless some pruned outputs could have at most seven distances and be useful as collinear intermediate states. Their palettes were not computed. Thus the classification of the 162 proper-colouring positives as X or -X cannot be extended to all three-block transitions.

There is therefore no justified closure statement for unrestricted compositions of three-block operators or for their union with one-subset switches. A three-block composition statement would require a proper-colouring restriction at each such step or additional classification of the pruned states. The proved unrestricted one-subset component theorem is unaffected, because neither its prior fixed-D menu nor its new 1,024-case reduction uses this source-collinearity prune.

### Gaps
- No further menu, pruned-state rerun, adaptive second step, or target search was performed or proposed by this review.
- The full mathematical objective remains unachieved; all reviewed computations and checks are terminal.

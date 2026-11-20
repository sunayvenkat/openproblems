# Live deltas and the covering-link fallback

## Did the external mathematical state change?

### Takeaway

No new target, changed statement/status, new Hexagon work, or changed work-version metadata was found. This audit ran on 15 November 2026 between 03:31 and 03:44 UTC. The resulting mathematical investigation therefore used the requested covering-link fallback, rather than repeating the archive audit.

### Cited Findings

- The live [conjectures.io catalogue](https://conjectures.io/problems) still has 330 distinct target keys. Compared field by field with the saved 330-target snapshot, it has no additions or removals and no changed status, summary, title, field, attempt count or mode. The 290 raw differences are bounty values only. Status counts remain 288 null/open,33 solved,3 solved_documentation_pending,2 in_review,1 formalization_defect,2 research,1 proof_claimed. Evidence: [fresh page](catalog-live-20261115.html), parsed cards (reference-only archive omitted), [exact delta manifest](live-delta-20261115.json).
- [conjectures.io/changes](https://conjectures.io/changes) returns HTTP 404. Its response was preserved as [changes-live-20261115.html](changes-live-20261115.html). No inference that a mathematical problem was withdrawn follows from this unavailable route; the complete catalogue itself was compared.
- The public [Hexagon works API](https://hexagonmath.org/api/v1/works?limit=100) still reports 999 works. All ten cursor pages were read without re-auditing their mathematics. There are no new or missing identifiers, no changed versions, titles, abstracts, authors, subjects or other content-bearing metadata. The 101 raw differences are publication timestamps with equivalent zero-padded millisecond formatting; exact date-time equality was checked. Evidence: [current flattened metadata](hexagon-all-live-20261115.json), ten `hexagon-page-??-20261115.json` source files, and [the delta manifest](live-delta-20261115.json).
- [compare_live_delta.py](compare_live_delta.py) compares the current data with `research_notes/Open Hexagon witness attacks/live-catalog.json` and `hexagon-all-works.json`, asserts identifier uniqueness and pagination completion, classifies all raw differences, checks timestamp equality, and preserves source SHA256 hashes. It does not overwrite either older snapshot.

### Inferences

There is no new mathematical delta here that justifies selecting a fresh full-theorem bridge. This conclusion concerns the compared catalogue and API metadata, not a byte-by-byte re-audit of all 999 paper PDFs. Previously excluded rank47-lift, SRG306, Marcus, settled108 and QRH routes were not rerun.

### Gaps

The `/changes` endpoint is unavailable. The catalogue comparison supplies current target metadata, but cannot reveal unpublished changes or a paper alteration made without changing its public version/content-bearing metadata.

## Does Hexagon's finite link compatibility provide a uniform 624 bound?

### Takeaway

The paper's local-consistency mechanism is exact, but its numerical improvement relies on classified minimum links at one fixed parameter. A uniform deletion identity can be stated for 624; it supplies no growing loss by itself. The proposed stronger one-colour middle-rank almost-cover lemma is false, even for light antichains.

### Cited Findings

[Hexagon2610.00669v1](https://hexagonmath.org/pdf/2610.00669v1), read in full, proves C(13,7,4)=30 relative to the published classification of minimum (12,6,3) covers. A hypothetical29-block cover has at least five points of degree15. A root leaves14 outside blocks; four further minimum-point links specify complete outside pencils. Their pairwise overlap equalities force union size15, contradicting that budget. The exhaustive domains depend on the68 classified minimum links. Neither the paper nor its explicit formal hypotheses assert a growing-parameter stability/classification theorem. The PDF is preserved as `2610.00669v1.pdf`; the primary public proof package is [c13-covering-number](https://github.com/jjtripodo-lgtm/c13-covering-number).

The exact 624 packing formulation and the prior fractional barrier are in [covering.md](../Hexagon%20series%20and%20covering%20transfers/covering.md). In particular, no bounded real polynomial degree or uniform rank assumption is available for the colour families.

### Inferences

**Uniform link/deletion interface.** Let F be a nonempty-set antichain on a v-element set, hitting every h-subset. For x define D_x={A in F:x not in A} and L_x={A minus x:A in F,x in A}. Then D_x hits every h-set avoiding x, and D_x union L_x hits every (h−1)-set avoiding x. The union need not be an antichain; taking its inclusion-minimal members preserves the covering property. For two distinct points, deleting one and linking the other commute, as do the two links. Complete pencils P_x={A in F:x in A} obey the exact equality

`{A in P_x:y in A}={A in P_y:x in A}`.

Their literal unions obey the full inclusion–exclusion identity, not an independently selectable budget. These are valid compatibility constraints for every parameter, but are identities of actual set families and do not themselves imply an extra lower bound.

For slice mass define `mu_(v,h)(F)=sum_(A in F) C(h,|A|)/C(v,|A|)`, with terms of rank above h equal to zero. Averaging over x gives the exact identity

`(1/v) sum_x mu_(v−1,h−1)(D_x union L_x)=mu_(v,h)(F)`.

There are no duplicate sets in D_x union L_x because F is an antichain. To verify the identity, a rank-r member contributes `(v/h)(h−r)` times its original weight through all deletions and `(v/h)r` times through all links, totaling v times its original weight. Minimalizing the trace can only decrease the mass. A useful amplification would therefore need a proved cumulative loss from minimalization or from conflicts between *different colours*. No positive loss follows merely from the exact identity.

**Counterexample to the proposed middle-rank almost-cover lemma.** For every sufficiently large h there exists an antichain F_h of subsets of a 2h-element set such that:

`every h-set contains a member of F_h;`

`mu_(2h,h)(F_h)≤4;`

`the subfamily with ||A|−h/2|≤sqrt(h log h)`

`covers at least 1−12/h² of all h-sets, still with mass≤4.`

One can additionally require the density at every nonzero rank to be at most `h² q_h`, where `q_h=(2^(h+1)−1)/(2^(2h)−1)=O(2^(−h))`. Thus light rank densities do not repair the proposed one-colour statement.

Here is a self-contained existence proof. Choose uniformly an (h+1)-dimensional binary subspace C of F2^(2h). For every coordinate h-set Y, dimension counting gives

`dim(C intersect F2^Y)≥(h+1)+h−2h=1`.

Let F(C) consist of the inclusion-minimal nonzero codeword supports. It is an antichain, and any nonzero codeword supported in Y contains one of these minimal supports. Hence it hits every h-set, for every C.

Symmetry gives `P(z in C)=q_h` for each fixed nonzero vector z. For a random h-set Y the expected number of nonzero codewords supported in Y is

`(2^h−1)q_h=2−3/(2^h+1)<2`.

Since F(C) is a subfamily, its expected mass is also below2. Set `b_h=sqrt(h log h)`. The elementary binomial Chernoff bound

`P(|Bin(h,1/2)−h/2|>b_h)≤2 exp(−2b_h²/h)=2/h²`

shows that the expected slice mass of all codewords outside the band is at most `2^h q_h*2/h²<4/h²` for h≥2. Markov's inequality makes the probability that total mass exceeds4 less than1/2, and the probability that tail mass exceeds12/h² less than1/3. Their union has probability below1, so one C satisfies both bounds. Every h-set missed by its middle-rank minimal supports must contain a tail minimal support, so its missed fraction is at most the tail mass,12/h².

For completeness, the Chernoff estimate used here follows directly from `E exp(s(X−h/2))=(cosh(s/2))^h≤exp(hs²/8)` and optimization at s=4b_h/h, applying the same estimate to −X. No unverified code-density assertion enters the argument.

For each rank r≥1, expected codeword density is q_h. Markov at threshold h² q_h and a union bound over2h ranks give failure probability at most2/h. Combining this with the preceding probabilities still leaves a positive probability for h>12, establishing the additional light-density condition. Minimal supports and their middle-rank subfamily inherit these upper bounds.

**The same barrier on the original large ground set.** The construction is not restricted to a 2h-set. For any N≥h choose a uniform codimension-(h−1) binary subspace of F2^N. Its dimension is N−h+1, so every coordinate h-subspace still has a nonzero intersection. A fixed nonzero vector belongs with probability

`q_(N,h)=(2^(N−h+1)−1)/(2^N−1)≤2^(1−h)`.

For a random h-set, the expected nonzero witness count remains `(2^h−1)q_(N,h)<2`, and the same binomial calculation bounds the expected tail mass by4/h². Every inclusion-minimal support has size at most h: a larger support contains an h-set, which itself contains a nonzero codeword support, contradicting minimality. Thus only h ranks can contain minimal supports. The additional rank-lightness condition has failure probability at most1/h, independently of N. The total-mass, tail and lightness requirements therefore hold simultaneously for all sufficiently large h, even when N is about a fixed positive constant times2^h. This is a direct counterexample to the proposed one-colour local lemma in precisely the large-ground regime, while leaving the simultaneous disjoint-colour requirement untouched.

This is an exact counterexample to a **proposed auxiliary lemma**, not to 624: it gives one covering antichain, not n disjoint covering colours. Its full collection of point links is automatically compatible, so a one-colour link-only argument cannot exclude it. The substantive next step must use disjointness across colours. Nonzero cosets of C do not automatically meet every h-coordinate cube; treating them as a colouring construction would be an invalid extension of the dimension argument.

### Gaps

No uniform cross-colour incompatibility inequality was derived from Hexagon's fixed finite classification. No complete listed problem was resolved. The one-colour almost-cover claim is now rigorously unavailable as a missing bridge; the binary packing target remains `p(h)=o(2^h)`.

## What exact work remains after this audit?

### Takeaway

The live state provides no fresh theorem to import. The completed mathematical output is a precise uniform interface and a counterexample removing a plausible but false local lemma. The active full-goal search must couple different colours.

### Cited Findings

The original exact 624 quantifiers are in [its primary statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean). The full-mathematics bottleneck and source limitations are preserved above and in the other agent's [covering note](../Hexagon%20series%20and%20covering%20transfers/covering.md).

### Inferences

A viable version of the rejected lemma would need an explicit simultaneous-disjointness hypothesis for many families, and must be checked against the binary-code example one colour at a time. Exact trace/deletion creates list-valued colour restrictions, rather than an ordinary colouring after division by two; no unproved list-rounding or product rule is used here. The amplification agent owns the corrected capacity certificates separately.

All metadata fetches and the comparison program completed. No search or tool session is left running in this subtask. No mathematical result was inferred from the bounty changes or the unavailable `/changes` route.

### Gaps

There is no new full proof, counterexample, or finite witness satisfying the user's completion criterion in this audit. The goal remains active.

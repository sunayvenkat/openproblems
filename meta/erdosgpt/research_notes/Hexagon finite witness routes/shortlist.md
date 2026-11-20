# Finite-witness shortlist: final screening and corrections

15 November 2026. **No genuinely new complete solution was obtained.** These were the three provisional candidates communicated to the coordinator. After checking the exact frontiers and prior work, none is promoted as a practical fresh finite search. No solver or background job was launched in this screening round.

## Candidate287: one gap-two Egyptian identity would refute the target, but the feasible range is already excluded

### Takeaway

The original small-witness ranking was too optimistic and is withdrawn. Any further attempt needs a compressed symbolic construction far beyond the known finite frontier.

### Cited Findings

- [Live287](https://conjectures.io/problems/erdos287-erdos-287) asks that every finite increasing list `1<a_1<...<a_k`, `k>=2`, with reciprocal sum one have some consecutive gap at least three. One exact counterexample with all gaps at most two suffices. [Pinned primary statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/287.lean)
- The [author's proof repository](https://raw.githubusercontent.com/Zed-Rez/erdos-287-lean/main/README.md) reports a rebuilt exclusion for largest denominator at most `858988211239796718174213` and a lower bound `6389M<=14778(k+1)`. This round did not independently rebuild that repository.
- The concrete Hexagon starting point is [2610.00407v1](https://hexagonmath.org/pdf/2610.00407v1), which constructs short distinct-unit-fraction representations without a denominator-gap guarantee.

### Inferences

The exact prospective route was rational/divisor reconstruction followed by forced-omission constraints at each prime. The frontier, however, puts any explicit witness beyond approximately `3.7*10^23` terms. Adding a gap-two placement condition to the Hexagon reconstruction is the central unresolved construction step. No practical finite SAT approach was launched. Full derivations and scope corrections are in [287.md](287.md).

### Gaps

- No symbolic family satisfying the reciprocal identity, all local prime cancellations and all gaps was found.
- The source's reported Lean frontier is primary author evidence, not a theorem independently checked in this round.

## Candidate373 maximal_solution: a factorial identity would suffice, but the all-factor frontier is e^80

### Takeaway

The maximality variant is finitely refutable, but a bounded small scan is redundant. The exact factorial-cone route did not yield a new symbolic family.

### Cited Findings

- [Live373 maximal_solution](https://conjectures.io/problems/erdos373-erdos-373-variants-maximal-solution) says every identity `n!=product_i a_i!` with `2<=a_i<=n-2` has `n<=16`. One identity with `n>16` refutes this variant; it would not refute the separate finiteness conjecture. [Pinned formal source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/373.lean)
- Nair–Shorey's unconditional all-factor-count exclusion to `n<=e^80` is stated in their [institutional publication record](https://dspace.library.iitb.ac.in/xmlui/handle/123456789/19342) and by the coauthors in [HRJ41(2018), §3A p146](https://hrj.episciences.org/5117/pdf). The full result assumes explicit abc.
- [Hexagon2611.00310v1](https://hexagonmath.org/pdf/2611.00310v1) supplies exact factorial valuation coordinates, but its fixed-prime distribution theorem does not provide all-prime factorial divisibility.

### Inferences

The exact prospective construction is a residual consecutive block `R=n!/(n-d)!` that is a product of factorials. With `q=P(R)`, the necessary condition `q!|R` is much stronger than smoothness. A factorial-seeded gap-two family `n=m!` is ruled out by the short 2-adic/Wilson argument in [373.md](373.md). No computational scan was started and no broader symbolic construction was obtained.

### Gaps

- No identity beyond the primary frontier was constructed.
- The valuation-cone language is a framework only; no new general existence theorem was proved.

## Candidate699: exact carry separation is finite in form but was already audited locally

### Takeaway

This is retained as a record of the third provisional suggestion, not as a genuinely untried replacement. The previous local audit already identifies strong frontiers and the all-prime gap.

### Cited Findings

- [Live699](https://conjectures.io/problems/erdos699-erdos-699) requires, for every natural `n,i,j` with `1<=i<j<=n/2`, a prime `p>=i` dividing both `binom(n,i)` and `binom(n,j)`. The non-strict threshold `p>=i` is essential. [Primary statement](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/699.lean)
- The actual Hexagon starting point [2610.00239v1](https://hexagonmath.org/abs/2610.00239v1) proves an eventual binomial divisibility statement with a free witness index. Its conclusion does not control every pair of prescribed binomial positions.
- The author-maintained [primary research guide](https://erdosproblems.ai/wiki/research/erdos_699), already recorded in the local audit, leaves only small smaller-index cases and records strong restrictions at `i=3`. Those claims were not independently reverified here. Exact local scope is preserved in [686-699-647.md](686-699-647.md).

### Inferences

A finite counterexample would require the large-prime Kummer-carry supports of two prescribed binomial coefficients to be disjoint. The original proposal to construct such supports using smoothness and CRT had not established simultaneous control of every newly occurring prime. Reading the previous local notes showed this was an already identified gap. It is therefore not a fresh construction ingredient and was not pursued by another bounded search.

### Gaps

- No exact counterexample or full proof was found.
- No additional target was promoted after the coordinator requested consolidation. This round ends with transparent construction barriers and primary frontier corrections, not a full solution claim.

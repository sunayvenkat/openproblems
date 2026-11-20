# Covering bounds expose unresolved global packing

**The full goal was not achieved:** this round produced no new complete solution of a still-open listed problem. For Erdős 624, a verified argument gives a constant improvement, while the required normalized capacity must tend to zero. Exact countermodels invalidate several proposed amplification steps. A separate, completed search allowing all 47 matrix-multiplication terms to change produced no exact decomposition. The research goal remains active and unresolved.

## The two-thirds bound supplies only a constant

Let p(h) be the largest ground size n admitting n colours on its subsets, with every h-cube containing every colour. The target is p(h)/2^h→0. Hexagon’s finite link-compatibility framework motivated an integral collision count: most light colour families inside a random (h+1)-set are pairwise intersecting, but have empty total intersection, requiring at least three witnesses. This proves **p(h)≤(2/3+o(1))2^h**, equivalent to an additive gap of only log₂(3/2)−o(1). Its literature novelty is unestablished. No valid iteration makes this gap diverge. ([Target](https://conjectures.io/problems/erdos624-erdos-624); [Hexagon framework](https://hexagonmath.org/abs/2610.00669v1); [proof](../research_notes/Hexagon%20integral%20covering%20attack/integrality.md))

## Exact countermodels prevent the proposed amplification

Verified colourings give **p(4)≥10>p(2)²=9**. Correct generalized counterexamples are M(8,4)≥10>M(4,2)² and M(5,3)≥7>2M(4,2), with M(4,2)=3. Earlier examples mistakenly substituting p(2) for M(3,2) were withdrawn; the corrected values are M(3,2)=4 and M(4,3)=8. Both finite verification scripts passed independent reruns. ([Certificates and corrections](../research_notes/Hexagon%20integral%20covering%20attack/amplification.md))

Binary kernels also give individual antichain covers of bounded mass on the actual exponentially large ground set, defeating a proposed one-colour density lemma. More strongly, for every α<1/2 and large r, N=⌊α4ʳ⌋ admits N+r complete colour covers with occupancy at most 2ʳ per subset. This exactly satisfies the list relaxation arising from deleting r coordinates, at normalized density tending to α. **Disjointness and compatibility across all restrictions remain essential.** A density increment preserving them was not proved. ([Kernel countermodels](../research_notes/Hexagon%20integral%20covering%20attack/integrality.md); [growing-scale list proof](../research_notes/Hexagon%20integral%20covering%20attack/additional.md))

## Later theorems miss the required parameters

Pudlák–Rödl’s first nontrivial cube-image loss requires N≥2^(4h²2ʰ), whereas the diagonal problem has N≤2ʰ. Recent cooling-code bounds impose absent weight or error-distance hypotheses. No theorem assembly closes 624. The live comparison found **no mathematical catalogue or Hexagon metadata changes**: 330 targets and 999 works remain, with only bounty and equivalent timestamp-format differences. ([Primary theorem audit](../research_notes/Hexagon%20integral%20covering%20attack/literature.md); [live comparison](../research_notes/Hexagon%20integral%20covering%20attack/live_delta.md))

## Global rank-47 deformation produced no certificate

The separate matrix attempt globally deformed Smirnov’s 46 border terms plus a new term; **all 47 terms could change**. Source reconstruction across 4,096 coordinates, gradient checks, and ridge-objective checks passed. Eighteen L-BFGS stages reached best residual 0.130909; eight ridge stages reached 0.0948092 with largest term norm 25,704; six error-aligned stages reached 0.0988258 with largest term norm 100,677. Growing cancellation supplied no exact candidate. These bounded numerical failures prove no rank lower bound. ([Source](https://arxiv.org/abs/1412.1687); [scope and results](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon integral covering attack/matrix47_global/README.md>))

## Conclusion

The remaining covering step must constrain many disjoint colour families simultaneously. Neither individual-cover estimates, list restrictions, nor the tested numerical matrix paths meet the user’s completion criterion. All computations have ended; no candidate awaits certification.


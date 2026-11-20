# Covering arguments exclude one construction family

**The objective remains unachieved: this round produced no new complete solution of a still-open Conjectures.io problem.** It obtained an exact prime-palette obstruction for Erdős 9, audited scalable divisibility models, and completed the previously missing unmixed-product argument for one 21-line finite-field construction. Adversarial review found no blocking gap in that extension, using the earlier regular mixed-cover theorem as an accepted input. This retires that particular covering family; it does not resolve Erdős 1192 or exclude other curves. All computations are terminal, and no complete candidate awaits verification.

## Divisibility and extraction retain their exact quantifiers

Erdős 13 asks, for every fixed \(r\), for a constant \(C_r\) such that a set avoiding divisibility of sums of exactly \(r\) larger elements has size at most \(N/(r+1)+C_r\). Repeated summands are allowed. Bedert's sharp two-summand theorem is relevant groundwork, but does not establish arbitrary order. Erdős 789 instead requires a square-root-sized homogeneous subset inside every finite integer set; a count of subset sums of an already structured set is not that extraction theorem. ([13 target](https://conjectures.io/problems/erdos13-erdos-13-variants-general); [Bedert](https://arxiv.org/html/2301.07065); [789 target](https://conjectures.io/problems/erdos789-erdos-789-variants-sq))

Hexagon's sum–difference exponent compares cardinalities without supplying the long arithmetic progressions and sharp residue packing needed for 13. Its zero-sum theorem counts subset sums of sets avoiding **every** nonempty zero-sum subset, rather than only one prescribed length. A length tag modulo \(r\) also admits lengths \(2r,3r,\ldots\); enlarging the tag to fix this loses the required quantitative estimate. Small inclusion-maximal homogeneous sets give further countermodels to a naive maximality proof for 789. None of these observations bounds the largest admissible extraction. ([Hexagon sum–difference theorem](https://hexagonmath.org/pdf/2610.00135v1); [zero-sum theorem](https://hexagonmath.org/pdf/2610.00599v1); [exact countermodels](../research_notes/Hexagon%20covering%20and%20polynomial%20routes/divisibility.md))

Three specified scalable rational-cell menus returned feasible densities \(1/4,1/4,1/5\), without an improvement over the corresponding conjectured scales. Their returned profiles passed exact feasibility checks. **The reported solver optima are not independently certified exact upper bounds**, and the finite menus impose no universal restriction on other meshes, moduli or constructions. Neither target was resolved. ([Models and terminal results](../research_notes/Hexagon%20covering%20and%20polynomial%20routes/divisibility.md))

## Capacity excludes every order-dividing-128 palette

A finite coherent residue cover of all exponent pairs would settle Erdős 9 positively: CRT gives an odd progression, with only \(O((\log x)^2)\) exceptions coming from the covering primes themselves. That would supply positive lower density, stronger than the listed upper-density requirement. Erdős's historical expectation against such a finite-divisor construction is **conjectural**, not an impossibility theorem. ([Exact target](https://conjectures.io/problems/erdos9-erdos-9); [Erdős 1980, p.96](https://www.renyi.hu/~p_erdos/1980-03.pdf))

The completed weighted-capacity argument places one-third of its probability on diagonal exponent pairs and two-thirds on independent uniform pairs. For the complete palette of primes whose multiplicative order of two divides 128, the sum of maximum possible covered probabilities is exactly **\(23/32<1\)**. Therefore no assignment of one residue per prime in that palette, or any subset of it, covers every pair. Describing the same primes at a larger common period cannot avoid the obstruction. This is a palette theorem, not a proof about every possible finite prime set. ([Proof and exact certificate](../research_notes/Hexagon%20covering%20and%20polynomial%20routes/two_powers.md))

All odd primes at most 61 pass this necessary capacity test and remain undecided by it. Hexagon's Jacobsthal machinery repairs holes in finite integer intervals; an exponent cell has infinitely many lifts, so its repair theorem does not supply periodic pair-cover completion. No old SAT periods were rerun. ([Hexagon framework](https://hexagonmath.org/pdf/2610.00660v1))

## The entire 21-line candidate is now excluded

Let \(q=2^m\), \(3\nmid m\), and \(\theta^3+\theta+1=0\). Let \(A\) be the \(\mathbb F_8^*\)-translates of the three Bose lines through \(\theta,\theta^2,\theta^2+\theta\), and set \(S=A\cup A^{-1}\). The previous completed calculation covered only the mixed products. The new argument also treats both unmixed products and proves
\[
S^3\ne\mathbb F_{q^3}^{*}
\]
for all sufficiently large suitable \(m\), without an explicit threshold. ([Full family argument](../research_notes/Hexagon%20covering%20and%20polynomial%20routes/unmixed_products.md))

The extension combines 42 cubic \(S_3\) covers, 14 sextic \(S_6\) covers and the earlier mixed Artin–Schreier cover. Independent sign ramification and a separate subgroup argument produce a common Frobenius obstruction to every chart. The adversarial review checks the projective cover, normality, characteristic-two inertia, purity and joint-group steps and finds no blocking gap. **Its acceptance depends on the previously established regular mixed cover and compatible element; that older geometric input was not independently re-proved in this review.** ([Adversarial review](../research_notes/Hexagon%20covering%20and%20polynomial%20routes/review_unmixed.md))

This closes the remaining products for this particular line family. It does not exclude the different \(C_a\) quadratic graphs, other correlated curves or arbitrary finite bases. Erdős 1192 still requires a construction for every order. Hexagon's actual norm/trace results motivate the method but state no such covering theorem. ([1192 target](https://conjectures.io/problems/erdos1192-erdos-1192); [Hexagon norm framework](https://hexagonmath.org/pdf/2611.00246v1); [trace framework](https://hexagonmath.org/pdf/2610.00472v2))

## Finite verification and the continuation boundary

The coordinator reran the capacity, unmixed-symbolic and branch checkers successfully, using the same implementations. A separately implemented standard-library checker verified all seven Rabin factors and their product, all 126 Kronecker factor subsets, the smooth point, Jacobian and single-double-root fibre. It passed and was rerun successfully. It does **not** independently recompute resultants, the earlier 252-chart system, monodromy, purity or Lang–Weil; those mathematical arguments have their separately stated review scope. ([Independent finite record](../research_notes/Hexagon%20covering%20and%20polynomial%20routes/verify_unmixed_certificate.json))

No calculation remains pending, and the earlier mixed norm computation was not restarted. Continuation requires a genuinely different covering construction or a theorem closing an unrestricted quantifier. Another bounded scan, a feasible profile, or this construction-family exclusion would not meet the user's requirement of a new complete solution.

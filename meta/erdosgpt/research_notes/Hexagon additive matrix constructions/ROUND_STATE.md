# Round state: Hexagon additive matrix constructions

15 November 2026. **No new complete solution of a still-open listed target. Goal unresolved. All agents and computations finished; no solver, primal candidate or complete proof awaits review.**

## Main continuation interface: Erdős 1192

The existing erdos1192-finite-reduction.tex was independently audited and found valid. For each fixed r, need ONE constant K_r and full r-bases B_j in Z/(2^j) for EVERY sufficiently large j, with E_r(B_j) <= K_r 2^j. Cyclic coverage and uniform energy suffice; gluing, carries and block transitions introduce no extra gap. Ruzsa already solves r=2. Every r>=3 remains missing.

An audited alternative uses full bases C_p in F_p^r with E_r(C_p) = O_r(p^r) at comparable growing prime scales. A suitable prime class with bounded multiplicative gaps suffices. Moment curves and bounded unions of invertible linear images meet energy bounds; coverage is missing. See additive.md and finite_higher_curves.md.

## Exact cubic chart, not a cover

Use gamma(t)=(t,t^2,t^3), g(t)=(t,2t^2,13t^3/4). The signed mixed sum has inverse:

9xt^3 + 6(x^2-2y)t^2 + 4(z-x^3)t + x^4-4xz+3y^2 = 0.

A valid root off the exceptional locus recovers the other two parameters. Generic inverse group S_3. The tested triangular quadratic complementary chart cannot realize the same discriminant square class (degree <=6 versus squarefree degree10). This excludes ONLY that class. No full generic cover, general rationality result or K3 claim.

Fixed rational scalar weights have infinitely many bad primes, but this does not exclude other prime classes, prime-dependent weights, arbitrary linear images or low-energy axis repair. Axis holes alone can be repaired within the energy budget. Generic coverage is the real gap.

## Other completed routes

- Coding: exact low-weight enumerator/energy identity. BCH columns fail coverage; fixed-seed QM affine fibres and the inspected cyclic fibre/stitching families have excessive energy. These are source-family exclusions only. A binary additive basis does NOT automatically give a cyclic basis; carry/group transfer is missing. Hexagon dual Melas pattern moments are not syndrome-fibre moments.
- Marcus: canonical POT compound-Gram embedding computed exactly; Marcus gap POSITIVE. Known POT eigenvalue violation does not transfer. Specific coherent-polynomial factorization and affine coefficient-line ansatz fail. No counterexample or full proof.
- Sidon 44: bounded/o(q) deletion repair of full-scale perfect difference sets cannot insert a fixed external point while retaining source density. Does not exclude other extensions or constructions.
- 357: direct Hexagon entropy/sum–difference transfer gives no sublinear bound; fixed doubling is absent. No complete result.
- 749/66: finite near-full sumsets and individual-block representation bounds do not provide integer lower-density/cross-scale control or a pointwise logarithmic asymptotic. No full result.

## Terminal verification

Coordinator reran all four same implementations successfully:

- verify_marcus_seed.py: exact positive embedding gap.
- verify_coding_energy.py: 1,024 finite cases plus affine/group-transfer examples.
- verify_sidon_repair.py: 2,288 finite accounting cases.
- higher_curve_symbolic.py: inverse-chart and restricted-complement identities.

These are successful reruns, not independently implemented checkers and not an all-scale existence proof. No broad random or prime-coverage sweep was run.

## Next-state boundary

Need a new exact finite covering construction with one scale-independent K_r for each r, not another bounded scan or another energy-only family.

**The previously untested multiplicative direction is now checked and excluded as a bounded-translate cover.** Work directly in the cyclic group \(\mathbb F_{p^r}^{*}\). With \(\theta\) of degree \(r\) and \(a\in\mathbb F_p^{*}\), consider
\[
C_a=\{\lambda(\theta+a\lambda):\lambda\in\mathbb F_p^{*}\}.
\]
The elementary r-fold product-multiplicity bound of at most \(2r!\) is valid. Put \(P=\prod_i\lambda_i\), and write a fixed represented target as \(Z(\theta)\), where \(\deg Z<r\). If \(M\) is the monic minimal polynomial of \(\theta\), then
\[
F(T)=P\prod_i(T+a\lambda_i)=Z(T)+PM(T),
\qquad
a^rP^2=M(0)P+Z(0).
\]
There are at most two values of \(P\), after which the parameter multiset is determined. Exact cubic-field controls passed for p=7,13,19,31. However, C_a=a^(-1)C_1, and any fixed finite union of arbitrary multiplicative translates of C_1 fails coverage for all sufficiently large odd p, uniformly in theta and the multipliers. Each possible product multiplier imposes a quadratic-discriminant square condition. Restricting these distinct affine conditions to a suitable line and applying the standard Weil bound supplies a target satisfying none. See the complete argument in `finite_higher_curves.md` and exact controls in `../../tasks/erdos1192-multiplicative-curve-check.json`. This is a restricted-family exclusion; no full1192 result or independent expert review is claimed. The next construction must go beyond bounded translates of this particular curve.

Report: C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/reports/Hexagon additive matrix constructions.md.

**Reciprocal curves, checked15November.** The all-r curves C_r(t)=(t,t^2,...,t^(r-1),1/t), t!=0, satisfy E_r(C_r)<=2r!(p-1)^r for p>r, including their exceptional inverse-sum-zero fibres. For r=3, E_3=(p-1)(7p^2-31p+48+4chi(-3)). Four independent sign choices in the last two cubic coordinates, plus the origin, covered several small fields but miss(1,0,2) at p=79; a different exact checker inspected every ordered pair. Larger normalized checks also find holes away from coordinate axes. See the new reciprocal section of `finite_higher_curves.md`, `../../tasks/erdos1192-reciprocal-check.py`, and its JSON result. A six-curve variation covers only the ten checked small fields and remains unproved; do not call it a construction. No full1192 result is in hand.

# Uniform finite covers remain the obstruction

**This round did not produce a genuinely new complete solution of a still-open Conjectures.io problem.** Its main focus was Erdős 1192: an independently audited finite-to-infinite reduction is valid, and an explicit cubic inverse chart now supplies a concrete construction interface. The missing ingredient is still a full finite covering family with a scale-independent energy constant for every order. Coding constructions, a permanent-counterexample embedding, and Sidon repair methods did not supply that ingredient or resolve another listed target. All work is terminal; no complete candidate awaits verification.

## One uniform finite constant would complete each order

Erdős 1192 asks, for every integer \(r\ge2\), for an asymptotic basis \(A\subseteq\mathbb N\) whose ordered representation function satisfies \(\sum_{n\le x} f_r(n)^2=O_r(x)\). Repeated summands are allowed. Ruzsa already settled \(r=2\); the missing all-order assertion cannot be replaced by another two-basis. ([Exact target](https://conjectures.io/problems/erdos1192-erdos-1192); [Ruzsa](https://doi.org/10.1007/BF01302934))

The existing local reduction was audited and found valid. For each fixed \(r\), it is enough, and is equivalent, to construct sets \(B_j\subseteq\mathbb Z/2^j\mathbb Z\) for every sufficiently large \(j\), with
\[
rB_j=\mathbb Z/2^j\mathbb Z,\qquad E_r(B_j)\le K_r2^j,
\]
using **one finite \(K_r\) independent of \(j\)**. Here \(E_r\) is the sum of squared ordered representation counts. Translated digit blocks and the Fourier norm triangle inequality handle carries and transitions between scales. They introduce no additional unresolved assembly requirement. A valid prime-field alternative would supply full \(r\)-bases in \(\mathbb F_p^r\) with energy \(O_r(p^r)\) at all sufficiently large comparable scales. ([Audited reduction](../../../erdos-1192-thin-additive-bases/notes/erdos1192-finite-reduction.tex); [audit](../research_notes/Hexagon%20additive%20matrix%20constructions/additive.md))

Moment curves already meet the energy requirement: Newton identities give \(E_r(\{(t,\ldots,t^r)\})\le r!p^r\) when \(p>r\), and a bounded union of invertible linear images retains that order of energy. **This investigation has not constructed the required full covering families for all \(r\ge3\).** Hexagon's Welch-function paper supplies a genuine trace and Kloosterman-counting framework, but its theorem concerns the specified characteristic-two function, not these all-order bases. ([Hexagon theorem](https://hexagonmath.org/pdf/2610.00472v2); [construction audit](../research_notes/Hexagon%20additive%20matrix%20constructions/finite_higher_curves.md))

## The cubic chart supplies an exact interface

Write \(\gamma(t)=(t,t^2,t^3)\) and \(g(t)=(t,2t^2,13t^3/4)\). Away from the stated exceptional locus, representing \((x,y,z)\) as \(\gamma(u)-\gamma(v)+g(t)\) reduces exactly to
\[
9xt^3+6(x^2-2y)t^2+4(z-x^3)t+x^4-4xz+3y^2=0.
\]
A root avoiding \(t=x\) recovers \(u,v\) by explicit rational formulas. The inverse cubic is generically irreducible with nonsquare discriminant and generic group \(S_3\). This is an explicit, inspectable chart, **not a proof that every target is represented**. ([Derivation and symbolic checks](../research_notes/Hexagon%20additive%20matrix%20constructions/finite_higher_curves.md))

A complementary chart realizing the same discriminant double-cover would address its rootless cubic cases. The tested triangular quadratic class cannot do so: its discriminant has degree at most six, while the cubic's squarefree discriminant has degree ten. This excludes only that direct class. No general rationality, K3 classification, arbitrary-linear-image obstruction, or full covering theorem is claimed.

The fixed rational scalar-weight obstruction is similarly limited: it produces infinitely many bad primes for that fixed source family. It leaves suitable other prime classes, prime-dependent weights and arbitrary linear images available. Missing only an axis is also inexpensive to repair with a small digit basis within the energy budget. The actual unresolved issue is generic coverage, not the existence of isolated exceptional holes. ([Exact scope and repair calculation](../research_notes/Hexagon%20additive%20matrix%20constructions/finite_higher_curves.md))

## Efficient coding covers fail the energy or transfer requirement

The binary parity-check calculation gives an exact criterion relating additive energy to low-weight codeword counts. The inspected BCH columns have efficient energy but miss syndromes at the required radius. Fixed-seed QM concatenation covers efficiently but contains growing affine fibres with excessive energy; the inspected cyclic fibre and stitching constructions have analogous subgroup obstructions. These are exclusions of particular families, not all covering codes or cyclic bases. ([Primary coding construction](https://arxiv.org/html/2609.16078v2); [cyclic constructions](https://arxiv.org/pdf/1506.04962); [exact audit](../research_notes/Hexagon%20additive%20matrix%20constructions/coding_bases.md))

Even a successful binary-group basis would require a separate cyclic transfer: ordinary binary labels do not preserve addition or coverage, and growing-coordinate carry corrections need not have bounded cost. Hexagon's dual Melas theorem controls moments of consecutive pattern counts, not all syndrome fibres. Its statement cannot replace either missing condition. ([Hexagon theorem](https://hexagonmath.org/pdf/2611.00246v1))

## The matrix and Sidon transfers stop short

The canonical embedding of a known permanent-on-top seed realizes the desired compound Gram matrix inside a Marcus block construction, but exact arithmetic gives a **strictly positive Marcus gap**, not a counterexample. Its offending coherent polynomial also fails the required complete factorization. Hexagon's Drury-derived violations and restricted permanent inequalities therefore do not resolve arbitrary complex PSD block matrices. ([Seed](https://arxiv.org/pdf/2101.03428); [Hexagon violations](https://hexagonmath.org/pdf/2611.00198v1); [exact embedding](../research_notes/Hexagon%20additive%20matrix%20constructions/marcus.md))

For Erdős 44, the bounded-deletion repair of a full-scale perfect difference set fails, but this does not exclude other near-optimal Sidon extensions. For 357, direct substitution into Hexagon's sum–difference inequality gives no sublinear estimate, and its fixed-doubling hypothesis is unavailable. Neither target was resolved. ([Hexagon inequality](https://hexagonmath.org/pdf/2610.00135v1); [repair and quantifier audit](../research_notes/Hexagon%20additive%20matrix%20constructions/sidon.md))

## Verification leaves no complete candidate pending

The coordinator successfully reran the Marcus, coding-energy, Sidon-repair and higher-curve symbolic checkers, including 1,024 coding cases and 2,288 Sidon cases. These were reruns of the **same implementations**, not independently written checkers. They verify the recorded identities and finite accounting, not the missing asymptotic construction.

The continuation point is precise: construct uniformly bounded-energy full finite bases for every \(r\ge3\), rather than repeat bounded prime scans. Cyclic multiplicative groups \(\mathbb F_{p^r}^{*}\) and low-character-sum product-cover curves are an **untested future suggestion only**. No theorem or construction from that direction has been established. The full goal remains unresolved.

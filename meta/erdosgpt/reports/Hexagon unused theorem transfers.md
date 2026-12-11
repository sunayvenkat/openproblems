# Unused frameworks retain unresolved uniformity gaps

**No complete solution of a currently open Conjectures.io problem was obtained.** This round examined unused Hexagon frameworks for affine avoidance, multiplicative orders and Boolean sensitivity. It established exact source-transfer restrictions, reviewed a conditional topological construction, and proved that the proposed tight-projective-space family cannot exist. Those results change which approaches remain viable; they do not fulfill the requirement of a genuinely new complete solution. The eligible targets remain unresolved by this investigation, all jobs are terminal, and no breakthrough or priority claim is made.

## Affine avoidance needs more than re-anchoring sparse configurations

Erdős 120 asks whether every infinite real set \(A\) has a measurable positive-measure set containing no copy \(b+sA\), for **every** translation and every nonzero real scale. Hexagon's finite-tree theorem gives near-full-measure compact avoidance for specified controlled configurations. Its hypotheses require \(B_j=m_j/\log(e/\varepsilon_j)\to\infty\) and logarithmic offset span \(L_j=o(m_j\log\log B_j)\), with the stated adjacent-gap control. It is not a theorem for arbitrary infinite sets. ([Exact target](https://conjectures.io/problems/erdos120-erdos-120); [Hexagon theorem](https://hexagonmath.org/pdf/2610.00176v1))

The source's dyadic and reflected dilation argument genuinely handles all nonzero scales; small scales are not the missing step. The obstruction is its finite-configuration input. For
\[
A_*=\{0\}\cup\{2^{-2^n}:n\ge0\},
\]
mere subselection, common scaling and re-anchoring cannot satisfy the source criterion: configurations above their anchor have exponentially large logarithmic span, while reflected configurations below an anchor have such small adjacent gaps that \(B_j\) tends to zero. This is an exclusion of a direct theorem application, **not** a proof that \(A_*\) is universal or a counterexample to 120. ([Re-anchoring proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/other_frameworks.md>))

The proposed prefix-only repair also fails within its precise model. A hole set of density \(\beta\), together with points robustly caught by one changed prefix coordinate, covers at most \(2\beta\). Hence coverage outside an exceptional set of measure \(\eta\) requires \(\beta\ge(1-\eta)/2\), sharply. A guarded binary-scale construction realizes every prescribed later-observed-window array simultaneously using one scale parameter. This makes the adverse prefix model relevant to the sparse sequence, including a carefully qualified late-tail extension. It does not control intervening digits or arbitrary measurable hole sets, and a late tail is not the full original set. The general low-density hitting lemma remains unproved. ([Exact model and limitations](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/other_frameworks.md>))

## Multiplicative orders expose a growing-level gap

The selected Erdős 770 variant asks for infinitely many \(n\) with \(h(n)=3\), exactly
\[
\gcd(2^n-1,3^n-1)=1.
\]
For primes \(p>3\), put \(m_p=\operatorname{lcm}(\operatorname{ord}_p2,\operatorname{ord}_p3)\). The condition is equivalent to avoiding **every** divisor obstruction \(m_p\mid n\). A rank-two pigeonhole argument gives \(p<6^{\lfloor\sqrt{m_p}\rfloor}\), but does not eliminate the growing collection of possible primes. ([Live variant](https://conjectures.io/problems/erdos770-erdos-770-variants-three); [exact reduction](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/number_theory.md>))

The powers-of-three proposal requires the absence of any prime for which both orders are pure three-powers: one such prime would spoil every later level. Nine successful gcd levels and a bounded prime test do not establish that all-level assertion. A blanket cyclotomic argument is unavailable—\(4,5\in\mathbb F_{19}\) both have order nine, although the literal \(2,3\) have order eighteen there. The distinction between unspecified consecutive roots of unity and the required specialization matters.

Hexagon 2610.00361 certifies specified finite power-class groups and computes densities for fixed Kummer residue windows. Here the power degree varies with \(p\); freezing it instead restricts primes to a thin population \(p=d3^s+1\). Its theorem controls neither change uniformly. Passing from separate fixed-degree laws to an infinite tower would exchange the essential quantifiers. No infinite exponent family was proved. ([Actual Hexagon scope](https://hexagonmath.org/pdf/2610.00361v1); [tower and norm audit](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/number_theory.md>))

## Boolean derivative bounds do not yield the uniform exponent

The advertised source20 target is
\[
\exists C,\varepsilon>0\ \forall n,f,\qquad
s(f)\le C\max(1,\deg_{\mathbb R}f)^{2-\varepsilon}.
\]
The live card and pinned metadata were checked, but the **patched formal definition body was not recovered**. This is the mathematical formulation audited, not a claimed expansion or build of that opaque Lean definition. It differs from source21's cubic block-sensitivity-versus-sensitivity question. ([Live source20](https://conjectures.io/problems/math30catalog-source20); [source and provenance audit](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/finite_graph.md>))

Sensitive-block compression gives a full-quantifier reduction to Boolean functions fully sensitive at zero, and equivalently to a subquadratic block-sensitivity-versus-degree bound. Hexagon **2610.00694v3**, stronger than its older version, improves an exponential relevant-variable bound to \(2.0417086280\,2^d\). At a fully sensitive input, however, every coordinate controls every other derivative, the outside set \(Y\) is empty, and its key budget reduces to influence at most one. The degree-three potential theorem in 2610.00514 also improves a relevant-variable constant, not the required exponent. ([Current v3 theorem](https://hexagonmath.org/pdf/2610.00694v3); [degree-three theorem](https://hexagonmath.org/pdf/2610.00514v1))

The exact Euler completion equations are stronger than parity or integral Hamming-layer statistics. A bounded integral layer proposal need not lift to one Boolean function satisfying all restrictions. No uniform completion theorem was proved.

## The topological bridge is valid, but its family is impossible

Assume a triangulation \(K\) of \(\mathbb RP^d\) is tight over \(\mathbb F_2\): **every induced-subcomplex inclusion** injects on homology. Surjective cohomology restrictions then give initial-segment quotients of \(\mathbb F_2[t]/(t^{d+1})\), so every induced integer Euler characteristic is zero or one. Its Euler face polynomial is Boolean, has exact real degree \(d+1\), and sensitivity and block sensitivity both equal to its vertex count \(n\). An unbounded family with \(n\ge c(d+1)^2\) would negate the entire uniform source20 assertion. ([Conditional proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/topology_transfer.md>); [cohomology and cup conventions](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf))

Two independent audits accepted the obstruction to that family. In any finite connected complex with one-dimensional mod-two \(H_1\) and induced \(H_0,H_1\) injectivity, missing triangles have zero-or-two parity on four vertices. Rooting at one vertex gives a triangle-free, induced-\(2K_2\)-free graph, which is three-colorable. Ordering its colors makes the Alexander–Whitney cube of the nonzero degree-one class identically zero. Thus \(\alpha^3=0\), contradicting projective-space cohomology in **every dimension at least three**. ([Independent review](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/topology_review.md>); [second audit](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon unused theorem transfers/topology_audit.md>))

A tight Euclidean embedding does not supply all-induced-subcomplex tightness, and Hexagon's shade-map collapsibility theorem asserts neither replacement. Nor is there a converse for arbitrary Boolean functions: XOR has polynomial \(x+y-2xy\), whose quadratic coefficient cannot be an Euler face indicator. The simplicial obstruction has not been extended to weighted or cellular completions. Excluding the topological family therefore proves no general sensitivity bound. ([Tight-triangulation definition](https://arxiv.org/abs/1412.0412); [Hexagon scope](https://hexagonmath.org/pdf/2609.00142v1))

## Exact controls remain diagnostics

The terminal controls checked 131,584 finite hole sets and 120 guarded window prescriptions; the Boolean controls checked the projective-plane example on 64 inputs, the complete-graph Euler failure and one integral \(n=10,d=4\) layer relaxation. They illustrate the proofs and missing lifts, not full conjectures or external certificate rebuilds. All source audits, mathematical reviews and calculations ended after the single focused additional round. Continuation requires a genuinely new mechanism closing an unrestricted quantifier; no such complete candidate has been validated.

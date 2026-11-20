# Cross-discipline reductions leave two targets unresolved

**No genuinely new complete solution was obtained. The full goal remains ACTIVE / UNACHIEVED.** This round investigated two targets whose live cards were checked as open, with no accepted work: Erdős 65(ii), on reciprocal distinct-cycle lengths, and Erdős 873, on consecutive least-common-multiple windows. The strongest results are reviewed reductions and exact equivalences, not proofs of either assertion. The arithmetic route identifies its entire remaining gap with a published divisor conjecture; the graph route leaves an infinite class of sparse graphs. No originality or priority claim has been established, and live-card observations are not an exhaustive theorem about later resolutions. All researchers, checks and reviews are terminal. ([65(ii)](https://conjectures.io/problems/erdos65-erdos-65-parts-ii), [873](https://conjectures.io/problems/erdos873-erdos-873))

## Cycle compression leaves the small-parameter inequality open

Let \(\mathcal C(G)\) be the set of distinct simple-cycle lengths and \(s(G)=\sum_{\ell\in\mathcal C(G)}1/\ell\). For every integer \(a\ge1\), the exact 65(ii) target is
\[
n\ge2a,\quad e(G)=a(n-a)
\quad\Longrightarrow\quad
s(G)\ge S_a:=\sum_{j=2}^{a}\frac1{2j}.
\]
Each length counts once, irrespective of cycle multiplicity. For **all graphs**, equality is equivalent to the edge-threshold version \(e(G)\ge a(n-a)\): trim surplus edges without introducing lengths. Trimming an extracted 2-connected block can destroy its connectivity, so the connected reduction must retain the threshold formulation. ([Exact normalization](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/combinatorics.md))

The September primary paper proves the comparison for sufficiently large **smaller part \(a\)**, not every fixed small \(a\) at large order. Hexagon 2611.00028v1 supplies relevant block weights and restates classical Brandt and Erdős–Gallai inputs. These yield an all-\(a\) small-order cap: if \(|H|=b<2a\) and \(s(H)<S_a\), then \(e(H)\le a(b-1)/2\). Otherwise the cited density and circumference theorems force every length \(3,\ldots,a+1\), whose reciprocal sum exceeds \(S_a\). ([September Theorem 1.2](https://arxiv.org/html/2609.26401v1), [Hexagon, Sections 2 and 4](https://hexagonmath.org/pdf/2611.00028v1), [independent review](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/independent_graph_review.md))

Join components by bridges, which create no cycles. For blocks of orders \(b_i\), sizes \(m_i\), the weights satisfy \(\sum(b_i-1)=n-1\). The potentials \(a(b_i-1)-m_i\), together with the cap, force a bad block with at least \(2a\) vertices and \(e(B)\ge a(|B|-a)\). No harmonic masses are added across blocks. Further review proves that a smallest fixed-\(a\) counterexample would be **3-connected**, with \(\delta\ge a+1\) and \(n\ge2a+1\). General separator compression requires every augmented piece to have at least \(2a\) vertices; for a two-vertex cut, minimum degree and the small-order cap force that condition automatically. None of these arguments bounds order. ([Full reductions and strengthening](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/independent_graph_review.md))

The dense Hexagon theorem cannot fill even the exact \(a=2\) gap. Its edge threshold minus \(2n-4\) is
\[
\left\lfloor\frac{(n-6)^2}{4}\right\rfloor+\ell-4>0
\qquad(\ell\in\{6,7,8,9,10\}).
\]
Algebraic cover witnesses also failed within their stated families. Four subdivision insertions in a 4-regular graph give the exact \(a=2\) edge count. The checked Heisenberg example has 125 vertices, 250 edges, an edge partition into 25 ten-cycles, and a separate generator-edge partition into 25 five-cycles. After four insertions it has 129 vertices and 254 edges, retaining lengths five and ten, hence mass at least \(3/10>1/4\). More generally, the nonabelian Cayley argument assumes that two order-five elements generate the group, their product has order \(2\le r\le10\), and the group order exceeds \(\max(20,4r)\); each required length then has an untouched cycle. This does not classify arbitrary covers. The graph review checked classical theorem statements in the cited primary papers, without independently rebuilding their original proofs or the full Hexagon proof. ([Algebraic arguments](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/algebra.md), [independent exact check](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/independent_cover_review.md))

## Consecutive LCM windows have an exact packing formulation

For positive strictly increasing \(A=(a_i)\), let \(F(A,X,k)\) count starts with whole-window LCM below \(X\). Erdős 873 asks whether, for every \(A\) and every \(\varepsilon>0\), some \(k\) gives
\[
F(A,X,k)<X^\varepsilon\quad\text{for every real }X>0.
\]
There is no multiplicative constant or eventual-threshold qualification. Although formally permitted, \(k=0\) cannot witness it: the empty LCM is one, giving infinitely many starts when \(X>1\). ([Pinned statement and source](https://conjectures.io/problems/erdos873-erdos-873))

Define \(P_k(N)\) as the maximum number of disjoint closed numerical spans, each carrying \(k\) distinct positive integers whose **whole LCM** is at most \(N\). All witnesses lie in \([1,N]\), so this maximum is finite. Concatenating witness blocks, and conversely grouping good starts modulo \(k\), proves
\[
P_k(N)\le\sup_A F(A,N+1,k)\le kP_k(N).
\]
For \(N\ge2\), put
\[
\beta_k=\limsup_{N\to\infty}
\frac{\log\max(1,P_k(N))}{\log N}.
\]
Then \(\beta_k\) is nonincreasing, and **full 873 is equivalent to \(\lim_k\beta_k=0\)**. ([Audited packing proof](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/independent_arithmetic_review.md))

The nontrivial converse constructs one sequence. If the limiting exponent is positive, choose fixed \(0<\varepsilon<c\) below it. At stage \(j\), arbitrarily large \(N\) supply \(P_j(N)>N^c\) spans. If the existing prefix ends at \(B\), discard at most \(B\) spans starting at or below \(B\), then append the remaining witness blocks unchanged. Every fixed \(k\) obtains violating consecutive windows from later \(j\ge k\) stages in this same increasing sequence. No translation of LCM witnesses is used.

Conversely vanishing exponents give a uniform eventual estimate with exponent below \(\varepsilon\). For real \(X\), take \(N=\lceil X\rceil-1\), preserving the strict LCM threshold exactly. Enlarging \(k\) beyond a finite exceptional threshold \(X_0\) kills every window for \(X<X_0\), since its last entry is at least \(k\); increasing window length cannot increase \(F\). This absorbs finite thresholds and constants, preserving the original all-\(X\) quantifiers. ([Diagonalization and absorption](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/arithmetic.md))

## The missing packing bound equals a divisor conjecture

Let \(U_\rho\) assert a uniform finite cap, depending only on \(\rho>0\), for divisors of every integer \(L\ge2\) in every closed interval
\[
[u,u+uL^{-\rho}],\qquad u\ge1.
\]
The reviewed equivalence is
\[
\boxed{\text{873}\ \Longleftrightarrow\ \lim_k\beta_k=0
\ \Longleftrightarrow\ (\forall\rho>0)\,U_\rho
\ \Longleftrightarrow\ \text{Letendre Conjecture 1}.}
\]
This identifies the full missing theorem; it proves none of these assertions. ([Independent proof](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/independent_arithmetic_review.md), [Letendre, Conjecture 1](https://arxiv.org/html/2503.12146v1))

If \(U_\rho\) fails, every fixed \(k\) occurs in arbitrarily large divisor clusters with span at most their first divisor times \(L^{-\rho}\). Their positive integer dilates \(1,\ldots,T\), \(T=\lfloor L^\rho/2\rfloor\), have strictly disjoint spans and LCM at most \(TL\). Thus \(P_k(TL)\ge T\), forcing \(\beta_k\ge\rho/(1+\rho)\). If \(U_\rho\) holds, choose \(k>C_\rho\). Every witness span has logarithmic length exceeding \(\log(1+N^{-\rho})\), so disjointness gives
\[
P_k(N)\le\frac{\log N}{\log(1+N^{-\rho})}
\le2N^\rho\log N.
\]
This yields the converse without losing numerical scales or the whole-LCM condition.

Letendre’s conjecture caps divisors of \(M\) in the exact closed interval \([\sqrt M,\sqrt M+M^{1/2-\eta}]\), uniformly for every \(\eta>0\). To normalize a relative cluster, take its first divisor \(u\mid L\), set \(q=L/u\), and \(M=L^2\). Every \(qd\) divides \(M\), the first is exactly \(\sqrt M=L\), and the width is at most \(M^{1/2-\rho/2}\). Conversely a square-root cluster has relative width at most its first divisor times \(L^{-\eta}\). This preserves the full uniform quantifiers and endpoints. **The source labels the cap a conjecture**; its proved shorter-interval result is insufficient. ([Primary source, Proposition 1 and Conjectures 1–2](https://arxiv.org/html/2503.12146v1))

## Prime adjacency supplies no missing all-orders estimate

Hexagon 2610.00349v1 and 2610.00358v1 control prime-cover graph adjacency. The needed divisor-incidence operator is instead
\[
Z_N=\prod_{p\le N}(I-S_p)^{-1},\qquad
T_{N,k}(a_1,\ldots,a_k)
=\left\lfloor\frac N{\operatorname{lcm}(a_1,\ldots,a_k)}\right\rfloor,
\]
where \(S_p\) is the truncated oriented prime shift. Unique factorization proves the first identity; counting common multiples proves the second. Zero-extending columns indexed above \(N\) keeps every original sequence window in the domain. No estimate transferring adjacency spectra to this all-orders product and ordered tensor was obtained. ([Prime-star theorem](https://hexagonmath.org/pdf/2610.00349v1), [rank-band theorem](https://hexagonmath.org/pdf/2610.00358v1), [incidence derivation](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/arithmetic.md))

The finite checker passed 43,776 increasing distinct tuples, not all ordered tuples with repetitions. Its review replay used the same implementation, not a second independent verifier. Bounded-path lifting fails already for \(a=2^t,b=2^t+1,N=ab\): the pair has LCM \(N\), both numbers lie within distance one of \(\sqrt N\), but prime-graph distance is at least \(t+1\). Six-term examples retain the same unbounded-distance obstruction. These are good individual windows, not counterexamples to 873's global estimate. The central-binomial product construction is already on printed page 122 of Erdős–Szemerédi’s 1980 paper and was withdrawn as a novelty candidate. ([Verification limits](../research_notes/Hexagon%20fresh%20cross%20discipline%20routes/independent_arithmetic_review.md), [1980 primary paper](https://www.renyi.hu/~p_erdos/1980-15.pdf))

## The remaining work is a full theorem

There is no active candidate, process or submission. Completing 65(ii) still requires the missing small-\(a\) harmonic inequality or an exact deficient graph; completing 873 requires proving or disproving the equivalent uniform divisor cap. Reviewed reductions, finite controls and conjectural inputs cannot substitute for either. This round is progress only.

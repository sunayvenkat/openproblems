# Erdős 85: minimum degree, polarity deletions, and square orders

15 November 2026. **No complete solution was obtained.** The two Hexagon papers do not yet yield an infinite drop family or eventual monotonicity. This note records the exact parity mismatch, a verified standard witness family, and additional necessary conditions derived from the odd-square structure. No SAT search, SRG search, or numerical graph optimization was run.

## 1. What is the actual open statement, and what do the primary Hexagon results establish?

### Takeaway

The target is eventual monotonicity, so the known drop at 48 does not settle it. The general odd-square structural lemmas are useful, but their nonexistence conclusion is proved only at k=7; the polarity stability theorem applies at a different order and edge scale.

### Cited Findings

- The [live catalogue page](https://conjectures.io/problems/erdos85-erdos-85) remains open and asks whether f(n)≤f(n+1) for all sufficiently large n. Its [formal source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/85.lean) defines f(n) as the least minimum-degree threshold forcing a non-induced C4 subgraph.
- [David Niedbala Giraudin, 2611.00091v1](https://hexagonmath.org/pdf/2611.00091v1), Theorem 1 and Corollary 2, establishes f(48)=f(50)=8 and f(49)=7. Lemmas 3–6 give structural constraints for every odd k on a C4-free graph of order k² and minimum degree k. The exclusion at 49 additionally uses the finite SAT calculation. The paper expressly leaves eventual monotonicity open. The v1 full paper was accessible and its structural proof was examined; the requested v2 PDF/record/API were inaccessible during this check, so a full-v2 review is not claimed.
- [Zhenyu Sun, 2611.00176v1](https://hexagonmath.org/pdf/2611.00176v1), Theorem 1.3, embeds C4-free graphs of order q²+q with m0−b edges in a one-point-deleted orthogonal polarity graph when q is even and q≥10^18(b+1)^16, where m0=q(q+1)²/2−q. Its Appendix B extension requires q>(s+t+2)². These numerical hypotheses are part of the theorem.
- [Boza, June 2026 primary manuscript, §3](https://arxiv.org/html/2409.12770v2), lists R(C4,K1,5)=8, R(C4,K1,6)=9, R(C4,K1,19)=24, R(C4,K1,20)=25, and R(C4,K1,12)=17. Its abbreviated entry at 56 supplies only an upper bound 65, with lower bound 64 inherited from R(C4,K1,55)=64. Those finite values/bounds are used as published inputs, not independently computed here.

### Inferences

Put
\[
g(n)=\max\{\delta(G):|V(G)|=n,\ G\text{ is }C_4\text{-free}\}.
\]
For the orders relevant here, f(n)=g(n)+1. A full disproof requires unboundedly many n with g(n+1)<g(n); a fixed drop cannot be padded into such a result without controlling the extremal minimum degree at the padded orders.

It is useful to write R(m)=R(C4,K1,m), avoiding the different use of f in the Ramsey literature. Directly from complementation,
\[
R(m)\ge N+1\quad\Longleftrightarrow\quad g(N)\ge N-m.
\]
Consequently a plateau R(m)=R(m+1)=N+1 gives a drop g(N+1)<g(N). Conversely, if d=g(N)>g(N+1), then R(N−d)=R(N−d+1)=N+1. Thus infinitely many Ramsey plateaux would settle the target negatively, but the single plateau R(41)=R(42)=49 does not do so.

The stability theorem cannot be applied after simply padding a q²-vertex, degree-q graph to q²+q vertices. Such a regular graph has q³/2 edges, leaving deficit q²−q/2 from m0. This is far outside q≥10^18(b+1)^16. At the projective-plane order q²+q+1, a q²-vertex graph has omission parameter s=q+1; even the explicit condition q>(s+t+2)² fails for every t≥0. The paper's incidence completion therefore does not supply the missing square-order classification.

### Gaps

- Neither eventual monotonicity nor infinitely many drops follows from the inspected results.
- No inference here treats a stability theorem with fixed or very small deficit as uniform for a deficit proportional to q or q².
- The older Ramsey constructions underlying the finite values above were not reimplemented. They are enough to refute an assertion of nonexistence at *every* even square, but not to decide an infinite subsequence.

## 2. Does the even-order polarity construction give infinitely many drops at q²−1?

### Takeaway

It gives the preceding witnesses exactly: g(q²−1)=q for every power of two q. A drop occurs there precisely when no C4-free q-regular graph exists on q² vertices. That latter assertion is false at q=4, while the cited table leaves q=8 undecided; no infinite nonexistence subsequence was established.

### Cited Findings

- The orthogonal polarity graph identities used here are stated in [2611.00176v1, §2.3](https://hexagonmath.org/pdf/2611.00176v1): absolute vertices have degree q, nonabsolute vertices have degree q+1, and two vertices have at most one common neighbor. In even order the absolute points lie on a line with a nonabsolute nucleus.
- [check_graph_monotonicity.py](check_graph_monotonicity.py) and its [executed JSON](check_graph_monotonicity.json) verify this particular deletion at q=2,4,8,16. The check is a finite construction verification, not a search or a nonexistence certificate.

### Inferences

**The general construction.** In PG(2,q), q a power of two, use the dot-product polarity. Absolute points form
\[
L:\ x_0+x_1+x_2=0,
\]
because v·v=(x0+x1+x2)² in characteristic two. Its nucleus is c=[1:1:1], which is not absolute. Delete L and c. There remain q²−1 points. Every retained point originally has degree q+1 and has exactly one absolute neighbor: its polar line meets L in one point. It is not adjacent to c. Thus every retained degree is q. The graph remains C4-free.

The elementary radius-two count gives, for every C4-free graph of minimum degree d,
\[
d(d-1)\le n-1. \tag{1}
\]
Indeed, inside a vertex neighborhood the edges form a matching, and outside it two neighbors cannot meet again. Inequality (1) excludes minimum degree q+1 at n=q²−1 or q². Therefore the construction proves
\[
g(q^2-1)=q.
\]

Restore one absolute point while keeping the nucleus deleted. It has q−1 retained neighbors and every previous vertex still has degree at least q. This gives g(q²)≥q−1. Thus
\[
g(q^2)\in\{q-1,q\}. \tag{2}
\]

**Regularity at the even square.** If G has q² vertices and minimum degree q, the radius-two bound first gives Δ≤q+1. A vertex of degree q+1 has an odd neighborhood, so that neighborhood matching covers at most q vertices. The same count would give
\[
|V(G)|\ge1+(q+1)q-q=q^2+1,
\]
a contradiction. Hence G must be q-regular. With adjacency matrix A and uncovered-pair graph U, its exact condition is
\[
A^2=(q-1)I+J-U,\qquad U\mathbf1=(q-1)\mathbf1,\qquad AU=UA. \tag{3}
\]
Here U must be an actual simple graph and every off-diagonal entry of A² must be zero or one. Equation (3) is a useful reformulation, not a proved impossibility theorem.

The finite Ramsey value R(12)=17 gives a direct obstruction to an overbroad claim: it implies a C4-free graph of order 16 and minimum degree at least four, which by the regularity argument is regular. Thus q=4 gives no drop through (2). The cited table's bound R(56)∈{64,65} leaves the q=8 question undecided: the value 64 would give a drop, and 65 would give a regular 64-vertex witness. An initial message overread the abbreviated table as equality at 65; that claim was explicitly retracted before finalizing this note. The q=2 drop is finite and irrelevant to eventual monotonicity.

**Bounded check actually executed.** The checker uses small polynomial quotient fields and directly verifies inverses, associativity, commutativity, and distributivity. It enumerates normalized projective points, deletes the absolute line and nucleus, and checks every retained degree and every pair codegree. The outputs are:

| q | Retained order | Degree | Edges | Maximum pair codegree |
|---:|---:|---:|---:|---:|
| 2 | 3 | 2 | 3 | 1 |
| 4 | 15 | 4 | 30 | 1 |
| 8 | 63 | 8 | 252 | 1 |
| 16 | 255 | 16 | 2040 | 1 |

The command was `C:\Users\sunay\AppData\Local\Python\pythoncore-3.14-64\python.exe` followed by `research_notes/Hexagon gap and extremal routes/check_graph_monotonicity.py`. It exited zero, with 0.031 seconds internally. There is no active session handle.

### Gaps

- To get a full disproof from this route, one must exclude q-regular C4-free graphs on q² vertices for infinitely many powers of two q. No such theorem or certificate was obtained.
- Verifying the known graph at q²−1 supplies neither that nonexistence theorem nor a full solution.
- No claim is made that a hypothetical regular square-order graph has a polarity completion; the available completion theorem's hypotheses do not apply.

## 3. Can the odd-square structural lemmas provide a universal arithmetic obstruction?

### Takeaway

They imply a nonconstant low-vertex degree profile and a forced irrational quadratic spectral factor, together with a strict O(k^1.5) bound on the number of high vertices. These restrictions do not yet rule out all odd k, and an infinite odd-order route additionally lacks an infinite preceding-witness family.

### Cited Findings

- [2611.00091v1, Lemma 4](https://hexagonmath.org/pdf/2611.00091v1), applies to any odd k≥3 and a C4-free graph G on k² vertices with δ≥k: degrees are k or k+1; the nonempty high-degree set is independent; every high neighborhood is a perfect matching of low vertices and exhausts the graph within distance two. Lemma 5 expresses the remaining graph using k+1 partner-paired groups of size k−2, with at most one neighbor per permitted group slot. The converse retains the C4-free and common-neighbor conditions; the degree-slot conditions alone are insufficient.

### Inferences

Let H be the high set, h=|H|, and L its complement, l=k²−h. The number h is odd by the degree sum. Let X be the H×L incidence matrix, C the adjacency matrix induced by L, and b=Xᵀ1, so b_x counts high neighbors of x. All these are integer matrices/vectors.

Every two distinct high vertices have exactly one common low neighbor, and every high/low pair has exactly one common neighbor. Therefore
\[
XX^\mathsf T=kI_h+J_h,\qquad XC=J_{h\times l}. \tag{4}
\]
In particular,
\[
C\mathbf1=k\mathbf1-b,\quad Cb=h\mathbf1,\quad
\sum b=h(k+1),\quad \sum b^2=h(k+h). \tag{5}
\]
These identities were derived and audited jointly with the coordinator; no priority claim is made for them.

**A sharper local restriction.** Every high neighbor of a low vertex x forces a triangle through x, because high neighborhoods are perfectly matched. Different high neighbors cannot use the same triangle partner: that would make a C4. Hence
\[
b_x\le T(x)\le\frac{k-1}{2}. \tag{6}
\]
Using the pair-incidence identity \(\sum b_x(b_x-1)=h(h-1)\) gives
\[
h\le 1+\frac{(k+1)(k-3)}2.
\]

**The constant-profile case is impossible.** If b=c1, then c>0 and (5) gives
\[
c(k^2-h)=(k+1)h,\qquad h=c(k-c).
\]
Substitution and cancellation yield k=c(c+1), an even number, contradicting odd k. Thus 1 and b are independent.

Their C-invariant plane has matrix
\[
\begin{pmatrix}k&h\\-1&0\end{pmatrix},
\]
so
\[
t^2-kt+h\quad\text{divides }\chi_C(t). \tag{7}
\]
Since C is real symmetric, its roots are real. Their discriminant is k²−4h≡5 mod 8, so it is positive and nonsquare, and h<k²/4. Strict Cauchy–Schwarz in (5), using the nonconstant profile, improves this to
\[
\boxed{\quad h^2+(3k+1)h<k^3.\quad} \tag{8}
\]
For k=7 it leaves h∈{1,3,5,7,9}. It is not a contradiction.

There is also a forced three-dimensional invariant subspace for the full adjacency matrix, spanned by the high indicator, low indicator, and low vector b. Its polynomial is
\[
(t-k)(t^2-k)-h.
\]
This does not remove the codegree obligation either.

**Why the quadratic factor is not itself an obstruction.** When h=1, the low graph has an equitable partition of sizes k+1 and (k+1)(k−2), with quotient
\[
\begin{pmatrix}1&k-2\\1&k-1\end{pmatrix}
\]
and polynomial t²−kt+1. This quotient really occurs in ordinary simple integer adjacency matrices for every odd k≥3: put a perfect matching on a set S of size k+1; take any (k−1)-regular graph on R of size (k+1)(k−2), for example the circulant with steps ±1,…,±(k−1)/2; partition R into k+1 equal groups and attach each group to its assigned S vertex. Then Cb=1 and C1=k1−b hold exactly. These graphs generally contain C4s. The example therefore validates the spectral algebra while isolating the remaining essential codegree≤1 condition.

Likewise, the fact that χ_C reduces to a square modulo two does not by itself contradict (7): other rational factors can reduce to the same irreducible quadratic t²+t+1. No proof excluding those additional factors was found.

**The parity mismatch in a full counterexample route.** The odd-square nonexistence statement alone would not suffice. One would also need infinitely many matching k²−1 witnesses. At k=3 and k=5, the known Ramsey values exclude those preceding witnesses as well: R(5)=8 excludes minimum degree three on eight vertices, and R(19)=24 excludes minimum degree five on 24 vertices. Thus their nonexistence at nine and 25 supplies no drop. Hexagon's k=7 construction on 48 supplies both sides for one k only. The automatic infinite polarity witness family in Question 2 has even k, precisely outside these odd-square structural hypotheses.

### Gaps

- No arithmetic or spectral argument here excludes every odd k, or even an infinite subset with matching preceding witnesses.
- The finite h=1 outer-group feasibility problem retains the complete common-neighbor constraints of Lemma 5. Replacing them by its quotient matrix would lose the difficult condition.
- A full negative resolution needs infinitely many simultaneous witness/nonexistence pairs; a positive resolution needs eventual monotonicity at every sufficiently large order. Neither was proved. The current bounded work ends with **Erdős 85 unresolved**.

# Least divisible blocks in Erdős and Straus (1977)

## Does rational approximation settle the fixed-length density question?

### Takeaway

Yes. For each fixed \(k\ge2\), each \(0<\delta<1/(k+1)\), and all \(X\ge2\), the number of integers \(n\le X\) with \(f(n,k)\le n^{1+\delta}\) is \(O_{k,\delta}(X^{(k+1)\delta})\). The estimate counts every admissible pair, including overlapping blocks.

### Cited findings

- The original defines \(A(n,k)=(n+1)\cdots(n+k)\) and \(f(n,k)=\min\{m>n:A(n,k)\mid A(m,k)\}\). On printed page 64 the authors ask whether \(f(n,k)>n^{1+\delta}\) for infinitely many, perhaps almost all, \(n\) for some \(\delta>0\) when \(k>1\). I checked the symbols on the page image. [Original paper, pp. 63–64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)
- Choi, Lam and Tarnu classify polynomials for which \(P(a)\mid P(b)\), \(a<b\), forces \(b/a\to\infty\) as \(a\to\infty\). For each fixed \(k\ge3\), their result applies to \(A(\cdot,k)\). Chan gives a quantitative pointwise logarithmic gain for \(k=3\). [Choi–Lam–Tarnu](https://www.sfu.ca/~schoia/paper/gap2.pdf) · [Chan, Theorem 2](https://arxiv.org/html/2408.01306#S1)

### Inferences

Fix \(N\le n<2N\) and a solution \(m>n\), and define \(r=A(m,k)/A(n,k)\ge2\), \(u=2n+k+1\), \(v=2m+k+1\), \(c=v/u\), and \(\alpha=r^{1/k}\). With
\[
P(z)=\prod_{i=1}^k(z+2i-k-1),
\qquad P(v)=rP(u),
\]
let \(H\) be the set of positive offsets \(2i-k-1\). Pairing the opposite offsets gives
\[
\frac{P(cu)}{P(u)}
=c^k\prod_{h\in H}\frac{1-h^2/(c^2u^2)}{1-h^2/u^2}.
\]
For \(u>k-1\) and \(c>1\), each factor exceeds 1 and decreases strictly as \(u\) grows. Consequently \(c<\alpha\), and a fixed pair \((c,r)\) determines at most one \(u\). For \(N\ge k\), the same product gives
\[
0<\alpha-c\le C_k\alpha/N^2.
\]
Indeed each denominator is bounded away from zero and the finite product of its reciprocals is \(1+O_k(N^{-2})\), uniformly in \(c\). The reduced denominator of \(c\) is at most \(u<4N+k+1\), so two distinct fractions differ by at least \((4N+k+1)^{-2}\). Hence there are \(O_k(1+r^{1/k})\) pairs for fixed \(r\) in this dyadic interval. When \(m\le n^{1+\delta}\), \(r\ll_{k,\delta}N^{k\delta}\). Summing over \(r\), then over dyadic intervals in \(n\), proves the claim. The bounded initial range \(N<k\) is harmless. This proof gives no conclusion at the exact endpoint \(\delta=1/(k+1)\).

### Gaps

The proof permits the positive exponent to depend on the fixed length. It does not supply a single positive exponent independent of unbounded \(k\). I located no earlier reference establishing this fixed-\(k\) density estimate. That search does not establish priority.

## What stronger estimates hold at lengths two, three and four?

### Takeaway

For \(k=2,3,4\), the density-one conclusion holds for every \(0<\delta<1/k\). For \(k=2,4\) the fixed-window pair count with multiplier \(r\le R\) is \(O(R\log(2R))\). For \(k=3\), an existing reduction to primitive cubic Thue equations gives an \(O_\varepsilon(R^{1+\varepsilon})\) bound over all heights.

### Cited findings

- The original paper uses a Pell equation for \(k=2\) and two quadratic factors at distance two for \(k=4\). Its p. 63 Pell display uses indices \(2n+1\) although its own definition starts the block at \(n+1\). The centered variable for that definition is \(2n+3\). [Erdős–Straus, pp. 63–64](https://www.renyi.hu/~p_erdos/1977-18.pdf)
- Chan's equations (3)–(4) reduce the cubic case to a primitive binary cubic equation whose right-hand side divides \(r(r^2-1)\). For every primitive degree-\(d\) binary form of nonzero discriminant, Stewart gives the coefficient-uniform upper bound \(2800d^{1+\omega(h)}\) for the number of coprime pairs representing a nonzero integer \(h\). [Chan, §2](https://arxiv.org/html/2408.01306#S2) · [Stewart, p. 3 below Theorem 1](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/cms-conf-proc-1995_0.pdf#page=3)

### Inferences

For \(k=2\) take \(U=2n+3\), \(V=2m+3\). For \(k=4\) take \(U=n^2+5n+5\), \(V=m^2+5m+5\), using \(A(n,4)=U^2-1\). In each case \(V^2-rU^2=1-r\). If \(r=t^2\), the positive factors \(tU-V,tU+V\) of \(r-1\) determine \(U,V\), so there are at most \(\tau(r-1)\) possibilities.

For a nonsquare \(r=t^2s\) with \(s\) squarefree, \(z=V+tU\sqrt{s}\) is an algebraic integer in the real quadratic field \(\mathbb Q(\sqrt{s})\) and has norm \(1-r\). There are at most \(\tau(r-1)\) integral ideals of norm \(r-1\). At a split prime of exponent \(e\) in \(r-1\) there are \(e+1\) possibilities for the ideal exponents, and at an inert or ramified prime there is at most one. Generators of the same ideal with the displayed norm differ by a positive unit of norm one at the chosen embedding. If such a unit \(\eta>1\), its integral trace \(\eta+\eta^{-1}>2\) implies \(\eta\ge(3+\sqrt5)/2\). As \(V<\sqrt r U\), the elements \(z\) lie between \(\sqrt r U\) and \(2\sqrt r U\). The allowed \(U\)'s have bounded ratio when \(N\le n<2N\), for each of the two lengths. Consequently each ideal accounts for \(O(1)\) pairs per dyadic interval, uniformly in \(r\) and \(N\). The usual divisor sum \(\sum_{j\le R}\tau(j)\ll R\log(2R)\) gives the claimed pair count.

For \(k=3\), put \(n+2=du\), \(m+2=dv\), \(\gcd(u,v)=1\). Then \(d^2(ru^3-v^3)=ru-v\), and \(1<v/u<r^{1/3}<r\). It follows that \(h=ru^3-v^3>0\) divides \(ru-v\). Reduction modulo \(h\) gives \(r(r^2-1)u^3\equiv0\pmod h\), and \(\gcd(h,u)=1\). Thus \(h\mid r(r^2-1)\). Each primitive solution of \(ru^3-v^3=h\) determines at most one positive \(d\). Stewart's bound applies to this binary form since its content is 1 and its discriminant \(-27r^2\) is nonzero, including when \(r\) is a cube. With \(M=r(r^2-1)\), the total is at most
\[
8400\sum_{h\mid M}3^{\omega(h)}=8400\prod_{p^e\parallel M}(1+3e)\ll_\varepsilon r^\varepsilon.
\]
Here \(1+3e\le(e+1)^2\) for every \(e\ge1\) and the ordinary divisor bound applies. Summing over \(r\le R\) completes the proof.

### Gaps

These counts do not settle either endpoint \(f(n,k)>n^{1+1/k}\) for almost all \(n\), or an optimal density-one exponent. The pointwise logarithmic result of Chan has a stronger exceptional-set quantifier and a weaker size conclusion.

## Which quadratic bounds can be attained?

### Takeaway

For \(k=3\) the bound printed in 1977 is never attained. Greathouse had already recorded a strictly smaller bound in 2024. For \(k=4,5\), explicit progressions with quadratic witnesses of leading coefficient \(1/2\) disprove the proposed almost-all attainment.

### Cited findings

- The original page gives \(f(n,3)\le n^2+4n+1\), \(f(n,4)\le n^2+5n+2\), and \(f(n,5)\le n^2+6n+4\). The authors suggest these bounds are attained infinitely often, and possibly for almost all \(n\). The original page image confirms all three non-strict inequalities. [Erdős–Straus, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)
- The OEIS triangular and tetrahedral least indices have natural index \(t=n+1\), so \(f(n,2)=\mathrm{A069752}(n+1)-1\) and \(f(n,3)=\mathrm{A069753}(n+1)-1\). Charles R. Greathouse IV recorded \(a(t)\le t^2+t-2\) and a separate half-leading bound for odd \(t\) on 13 August 2024. The first is exactly \(f(n,3)\le n^2+3n-1\) after translation. [OEIS A069752](https://oeis.org/A069752) · [OEIS A069753](https://oeis.org/A069753)
- Zheng and collaborators treat the separate question on p. 66 that fixes \(n\) and varies \(k\). Kripner and collaborators subsequently claim eventual existence of witnesses in this regime. The adjacent-block restriction \(m=n+k\) is numbered problem 389. [Zheng et al., Appendix C.5](https://arxiv.org/html/2608.16977) · [Kripner et al.](https://hexagonmath.org/2610.00239v1) · [Erdős Problems 389](https://www.erdosproblems.com/389)

### Inferences

For \(k=3\), set \(m=n^2+3n-1\). Then \(m+1=n(n+3)\) and \(m+3=(n+1)(n+2)\), so \((m+1)(m+3)=nA(n,3)\). This gives the Greathouse bound for every \(n\ge1\). Since \(m<n^2+4n+1\), equality in the printed bound never occurs.

For \(k=4\), write \(U=(n+1)(n+4)/2\), so that \(U+1=(n+2)(n+3)/2\). At \(m=U-2\),
\[
\frac{A(m,4)}{A(n,4)}=\frac{(U-1)(U+2)}4.
\]
The right side is an integer exactly for \(U\equiv1,2\pmod4\), equivalently \(n\equiv0,1,2,3\pmod8\). On this set of density \(1/2\), every sufficiently large \(n\) has a witness \(m\sim n^2/2\).

For \(k=5\), write \(V=(n+2)(n+3)/2\). Then \(V-1=(n+1)(n+4)/2\) and \(V-3=n(n+5)/2\). At \(m=V-4\),
\[
\frac{A(m,5)}{A(n,5)}=\frac{n(V-2)(V+1)}8.
\]
Every positive multiple of eight therefore admits an \(m\sim n^2/2\). Both \(k=4\) and \(k=5\) progressions have positive natural density.

### Gaps

These identities leave open whether the printed bounds for \(k=4,5\) are attained infinitely often. They do not settle the adjacent-block problem 389. I found no earlier record of the \(k=4,5\) counteridentities in this search, and absolute priority is unverified.

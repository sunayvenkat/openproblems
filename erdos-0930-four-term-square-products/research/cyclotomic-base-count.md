# Counting integer bases that admit an odd Chebyshev square

## How many bases \(t\le X\) can satisfy \(y^2=5+4T_r(t)\) for some positive odd \(r\)?

### Takeaway

Let \(B(X)\) count integers \(2\le t\le X\) for which there are an odd positive integer \(r\) and an integer \(y\) satisfying \(y^2=5+4T_r(t)\). Each base is counted once, including those with \(r=1\). There are absolute constants \(c>0\) and \(X_0\) such that, for \(X\ge X_0\),
\[
 B(X)\ \le\
 X\exp\!\left[-\exp\!\left(c\sqrt{\frac{\log\log X}{\log\log\log X}}\right)\right].                 \tag{1}
\]
The count concerns integer bases. In the four-term problem the possible fundamental bases form the much sparser sequence \(t=V_j\).

### Cited findings

For an odd integral base giving a square, the cyclotomic reciprocity criterion applies at every \(d\) divisible by 8 with \((r,d)=(d,M_d)=1\), where \(M_d=\Phi_d(-2)\). It asserts that
\[
 \left(\frac{2^{2b}+2^{b+1}t+1}{M_d}\right)\in\{0,1\},
 \qquad br\equiv1\pmod d,\quad b>0 .
\]
The symbol is the Jacobi symbol. [Cyclotomic reciprocity proof](cyclotomic-square-sieve.md)

For every odd prime \(p\) and integer \(v\ge2\) with \(4T_p(v)+5\) a square, one has \(\log\log(4v)\le C p^2\log(2p)\) with an absolute effective constant \(C\). The proof uses a three-root \(S\)-unit equation. The only prime estimates needed below are \(\sum_{p\le s}\log p\le 2s\) and \(\pi(s)-1\ge s/(3\log s)\) for all sufficiently large \(s\). [Prime-index height bound](mixed-diophantine.md) · [Győry, Theorem A](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) · [Rosser and Schoenfeld, Theorems 1 and 4](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6)

### Inferences

**A uniform nonsquare bound.** If \(n>2\), write \(\deg\Phi_n=2m\). For every integer \(x>2^{10m+1}\) the integer \(\Phi_n(x)\) is nonsquare. To prove this, let \(F(Z)=Z^{2m}\Phi_n(1/Z)\) and take the analytic square root \(F(Z)^{1/2}=\sum_{i\ge0}a_iZ^i\) with \(a_0=1\) in the open unit disk. There are no zeros there. On \(|Z|=1/2\) all \(2m\) linear factors \(1-\zeta Z\) of \(F\) have absolute value at most \(3/2\). Cauchy's inequality gives
\[
 |a_i|\le 2^{m+i}.
\]
Also \(4^i a_i\in\mathbb Z\). Indeed the coefficient of \(Z^i\) in the binomial expansion uses only \(\binom{1/2}{k}\) with \(0\le k\le i\), and \(4^k\binom{1/2}{k}\) is an integer, as follows from the Catalan formula for \(k\ge1\).

Put \(W(X)=\sum_{i=0}^{m}a_iX^{m-i}\), so \(4^m W\in\mathbb Z[X]\). For \(x\ge4\), the positive square root satisfies
\[
 |\sqrt{\Phi_n(x)}-W(x)|\le
 \frac{2^{2m+1}}{x(1-2/x)}\le \frac{2^{2m+2}}x .
\]
At \(x>2^{10m+1}\) this is strictly smaller than \(4^{-m}\). If \(\Phi_n(x)\) were a square, the integer square root would thus equal \(W(x)\) exactly. The polynomial
\[
 G(X)=4^{2m}(\Phi_n(X)-W(X)^2)\in\mathbb Z[X]
\]
is nonzero because \(\Phi_n\) has simple roots. Each coefficient of \(\Phi_n\) has absolute value at most \(2^{2m}\), by the product over the roots of unity. Each coefficient of \(W^2\) has absolute value at most \((m+1)2^{4m}\). Thus the coefficients of \(G\) have absolute value at most \((m+2)2^{8m}\le2^{10m}\). A nonconstant integral polynomial with this coefficient bound has absolute root bound \(1+2^{10m}\), by dividing by its leading coefficient and summing a geometric progression. A nonzero constant has no root. This rules out \(G(x)=0\).

**Choosing the tests.** It suffices to count \(\sqrt X\le t\le X\), with the smaller bases contributing \(O(\sqrt X)\). A qualifying base is odd because \(T_r(t)\equiv t\bmod2\) for odd \(r\), and 5 modulo 8 is a quadratic nonresidue. Write
\[
 L=\log\log X,\qquad s=\left\lfloor c_0\sqrt{L/\log L}\right\rfloor
\]
for a sufficiently small absolute \(c_0>0\). Every prime \(p\mid r\) exceeds \(s\). Indeed \(v=T_{r/p}(t)\ge t\) gives \(4T_p(v)+5=y^2\). The height bound would otherwise imply \(L-\log2\le C s^2\log(2s)<L/2\). This argument includes \(r=1\) by vacuity.

Let \(P\) be the product of the odd primes at most \(s\). Choose \(A\) with \(16P\le2^{A-1}<32P\), and put
\[
 a=\lfloor L/(16s)\rfloor,\qquad N=2^A P^a,\qquad
 \mathcal D=\left\{2^A\prod_{3\le p\le s,\ p\ {\rm prime}}p^{e_p}
                   : 0\le e_p\le a\right\}.
\]
Every \(d\in\mathcal D\) divides \(N\) and is coprime to \(r\). Since \(\log P\le2s\), one has \(\log N\le\log64+2s+L/8<L/4\) eventually. The number of tests is
\[
 K=(a+1)^{\pi(s)-1}\ge\exp(c_1s)
\]
for some absolute \(c_1>0\). Here \(\log(a+1)\ge(\log L)/3\) eventually, while \(\pi(s)-1\ge s/(3\log s)\). Allowing the exponents \(e_p\) to exceed one gives this last bound.

For each \(d\in\mathcal D\), set \(D=\operatorname{rad}(d)\). The identity \(\Phi_d(X)=\Phi_D(X^{d/D})\) follows from the orders of the roots, and \(d/D\) is even. If \(D>2\), write \(2m=\varphi(D)\). Since \(D\le 2P\), one has \(m\le P\) and \(d/D\ge2^{A-1}\ge16P>10m+1\). Applying the uniform bound with \(x=2^{d/D}\) proves \(M_d\) is nonsquare. If \(D=2\), then \(M_d=2^{d/2}+1\), strictly between \((2^{d/4})^2\) and \((2^{d/4}+1)^2\).

If an odd prime \(\ell\) divides \(d\) and \(M_d\), write \(d=\ell^\nu d'\) with \((\ell,d')=1\). Modulo \(\ell\) one has \(\Phi_d(X)=\Phi_{d'}(X)^{\varphi(\ell^\nu)}\), so \(-2\) has order \(d'\) modulo \(\ell\). But \(d'\ge 2^A>s\ge\ell\). Since \(M_d\) is odd, this proves \((d,M_d)=1\). Consequently every prime \(\ell\mid M_d\) has \(\operatorname{ord}_\ell(-2)=d\), proving both \(\ell\ge d+1\) and the pairwise coprimality of the tests.

**Combining the counts.** Fix a possible reduced class of \(r\) modulo \(N\), which fixes a choice of \(b\) for each \(d\). In that criterion the numerator is an invertible affine function of \(t\bmod M_d\). Since \(M_d\) is odd and nonsquare, the Jacobi character takes the value \(-1\) on exactly half the units. At least one third of all residue classes are therefore forbidden. In fact \(M_d\mid 2^d-1\) and every prime factor exceeds \(d\), so
\[
 1-\frac{\varphi(M_d)}{M_d}
 \le \sum_{\ell\mid M_d}\frac1\ell
 \le \frac{\log M_d}{(d+1)\log(d+1)}
 <\frac13
\]
for every \(d\ge8\). This count includes every class where the numerator has Jacobi symbol zero.

Let \(H=\prod_{d\in\mathcal D}M_d\). Each factor divides \(2^N-1\) and the factors are pairwise coprime. Thus \(H\le 2^N-1<X\) eventually, because \(N<(\log X)^{1/4}\). The Chinese remainder theorem leaves at most \(H(2/3)^K\) classes modulo \(H\) for the chosen \(r\bmod N\). Counting those classes up to \(X\), then summing over the at most \(N\) choices for \(r\bmod N\), gives
\[
 B(X)\le O(\sqrt X)+2XN(2/3)^K.
\]
Since \(\log N=O(L)\) while \(K\ge\exp(c_1s)\), decreasing the absolute constant absorbs \(N\), the factor 2 and the small-base term. This gives (1).

### Gaps

The estimate gives no upper bound for the largest qualifying base. The case \(r=1\) already supplies infinitely many bases \(t=(y^2-5)/4\) for odd \(y\ge5\). Even after requiring \(r\ge3\), the estimate permits infinitely many balancing bases and leaves the uniqueness question for two four-term blocks open.

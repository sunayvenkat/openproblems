# Restricted split primes bound cube sums

Let \(F_d:x^3+y^3=d\), where \(d>0\) is cube-free. **On any affine line or plane in its rational group, at most \(O((1+s)^2)\) positive points have denominators whose split primes belong to \(s\) prescribed primes.** Every inert prime and the prime three are allowed, with arbitrary exponents. The constant is absolute, even when the ambient Mordell–Weil rank is larger. The bound is \(O((1+s)^2\log(2+s))\) in dimension three and \(O_r((1+s)^{(r+1)/2})\) in each dimension \(r\ge4\). The proof combines an effective unit-equation bound with elliptic formal groups, a determinant estimate and integration of the denominator weight at each prime. ([Original question](https://www.erdosproblems.com/829), [companion on shared primes](<Shared primes in cube sums.md>))

## A bound for one affine lattice

Write \(F_d\) with origin \(O=[1:-1:0]\). Let \(W(X)\) be the reduced positive denominator of the affine point \(X=(a/W,b/W)\). A prime is split if it is \(1\bmod3\). Fix a finite set \(S\) of split primes, \(|S|=s\), and an integer \(M\ge1\). Write \(W_0(X)\) for the part of \(W(X)\) supported on split primes outside \(S\). For any \(T+\Lambda\subset F_d(\mathbb Q)\) with \(\Lambda\) of rank \(r\ge1\), put \(t=\log(2d)\) and \(L=1+\log M/t\). Then
\[
 \#\{X\in T+\Lambda:x,y>0,\ W_0(X)\mid M\}
 \ \ll_r\ \Psi_r(s)+f_r(L).                                          \tag{1}
\]
Here \(\Psi_1(s)=\Psi_2(s)=(1+s)^2,\ \Psi_3(s)=(1+s)^2\log(2+s)\), and \(\Psi_r(s)=(1+s)^{(r+1)/2}\) for \(r\ge4\). The finite-multiplier terms are \(f_1(L)=L^{1/3},\ f_2(L)=\sqrt L\log(2L)\), and \(f_r(L)=L^{r/4}\) for \(r\ge3\).
This counts distinct ordered rational points as the unrestricted part of the denominator varies. For an individual \(n=dm^3\), take \(M\) to be the split part of \(m\) outside any chosen \(S\). All positive representations whose normalized points belong to this translate are counted by (1). Taking \(S\) to be the split prime divisors of \(m\) permits \(M=1\).

Use the degree-three isogeny \(\phi(x,y)=(-xy,x^3)\) to \(E'_d:Y^2-dY=X^3\), and let \(H(X)=\widehat h(\phi X)\). For signed affine points \(\log W\le H-(\log d)/3+O(1)\), with equality up to \(O(1)\) when \(x,y>0\). The constants are absolute and the nonzero Mordell–Weil vectors have \(H\gg t\). Indeed on the fixed Fermat curve over \(\mathbb Q(\sqrt[3]d)\) the function \(x/\sqrt[3]d\) has a degree-three pole divisor equivalent to \(3O\). Consequently \(3H(X)=h(a^3/(dW^3))+O(1)\). This fraction is reduced since \(d\) is cube-free and \([a:b:W]\) is primitive. Positivity makes its denominator the larger coordinate. The height gap for the finitely many small twists follows from discreteness of their height lattices. The positive-rank twists have trivial rational torsion. ([Jędrzejak, height estimates](https://archive.austms.org.au/Publ/Bulletin/V72P2/pdf/722-5007-Jedrzejak.pdf), [Everest–Ingram–Stevens, p. 2](https://arxiv.org/pdf/math/0703553#page=2))

Let \(W_+\) be the full split part of \(W\). In \(dW^3=(a+b)(a^2-ab+b^2)\) an inert prime of \(W\) cannot divide the quadratic factor, and 3 divides that factor to exponent exactly one if \(3\mid W\). Hence \((W/W_+)^3\mid 3(a+b)\). Since \(a+b\le(4d)^{1/3}W\),
\[
                    \log W_+(X)\ \ge\ \tfrac23 H(X)-O(t).            \tag{2}
\]

## The actual prime support bounds the height

For a positive point put \(h_* =t+\sum_{q\mid W,\ q\ {\rm split}}\log q\). An effective bound uniform in \(d,X\) is
\[
                            H(X)\le\exp(C h_*).                       \tag{3}
\]
In \(\mathbb Q(\omega)\), \(\omega=\zeta_3\), let \(\alpha=x+\omega y,\ \beta=x+\omega^2 y,\ z=\alpha/\beta\). Its norm one forces \(z\) to be supported only on conjugate pairs above split divisors of \(dW\). In fact at primes outside \(dW\) the three integral factors \(x+y,\alpha,\beta\) have unit product. By unique factorization choose \(z=z_0u^3\) with \(h(z_0)=O(h_*)\), reducing exponents at split primes to \(0,1,2\) and using generators \(\pi/\bar\pi\). Set \(A=-\omega,\ B=-\omega^2,\ c^3=d/(Bz_0)\). The identity \(d=\beta^3z(Az+B)\) shows that \(V=c/(\beta u)\) satisfies \(V^3=1+(A/B)z\). Outside the places over the split divisors of \(dW\), the three factors \(V-1,V-\omega,V-\omega^2\) are integral and their product is a unit. Subtracting two of them gives an \(S\)-unit equation with coefficients of bounded height.

The field \(\mathbb Q(\omega,c)\) has degree at most six and logarithmic discriminant \(O(h_*)\), by clearing the denominator of \(c^3\) in this cubic equation. With the archimedean places included, the number \(v\) of selected places satisfies \(v\log(2+v)=O(h_*)\) by the primorial bound. The largest prime norm has logarithm \(O(h_*)\). The \(S\)-regulator satisfies \(\log^+ R_S=O(h_*)\) by the bounded-degree class-number–regulator bound and \(R_S\le h_L R_L\prod_{\mathfrak p\in S_f}\log N\mathfrak p\). The explicit Győry–Yu bound for the logarithmic heights has a combinatorial coefficient \((16[L:\mathbb Q]v)^{O(v)}\), so \(h(V)\le\exp(C h_*)\). Recover \(z\) from \(V\), then \(a/b\) from \(z\) by a fixed linear fractional map. Here \(\gcd(a,b)=1\) by cube-freeness, and \(a^3+b^3=dW^3\), giving (3). ([Győry–Yu, Theorem 1](https://www.impan.pl/shop/en/publication/transaction/download/product/83173), [Győry, Theorem A](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3))

## A finite multiplier pays for the remaining split primes

Put \(U=\log M\). Fix a sufficiently small absolute \(\delta>0\). Points with \(\log W_0(X)\ge\delta H(X)\) contribute \(O_r(f_r(L))\). For \(r=1\), write the translate as \(T+\mathbb ZG\) and \(g=H(G)\gg t\). In a block of \(b\) consecutive indices the sum of \(\log W_0\) of these points is at most
\[
              U+\sum_{0<|i|<b}\log W(iG)\ll U+gb^3 .
\]
At each occurring level \(q^e\mid M\) subtract one marked index from all other indices at that level. The differences are distinct at this level and remain there because the level condition is a subgroup. This follows from the abscissa denominator \(W(X)^2\) on \(E'_d\). Take \(b=\lceil(1+U/g)^{1/3}\rceil\). Completing the square gives \(H(T+jG)\ge g(j+a)^2\) for fixed \(a\). The central interval \(|j+a|\le b\) costs \(O(b)\), and the shell \(2^i b<|j+a|\le2^{i+1}b\) costs \(O(b/2^i)\) by the block bound. ([Prior block estimate, equations (1)–(3)](../notes/Heights%20above%20the%20local%20order%20cutoffs.md))

For \(r\ge2\) normalize the height norm by \(\sqrt t\). Give each split level \(q^e\mid M,\ q\notin S\) weight \((\log q)/t\), with total at most \(L\). In the shell \(R\le\sqrt{H/t}<2R\), every point under consideration occupies weight \(\gg R^2\), hence \(R\ll\sqrt L\). Each point occupies \(O(1+R^2)\). The common weight of two distinct points at distance at most \(\rho\) is \(O(1+\rho^2)\) by their difference. For \(N\) points in such a cell, Cauchy–Schwarz applied to the occupancies at each level gives
\[
              N^2R^4\ll L\left(NR^2+N^2(1+\rho^2)\right)
              \qquad(R\ge1).
\]
At \(R\ge C L^{1/4}\) take \(\rho=c R^2/\sqrt L\). Absorbing the last term gives \(N\ll L/R^2\). Cover the shell by \(O_r((1+R/\rho)^r)\) cells to obtain \(O_r(L^{1+r/2}R^{-r-2})\) points. A second estimate uses balls of radius \(b=L^{1/(r+2)}\). At each level subtract one marked point as before. All differences lie in \(\Lambda\) within radius \(2b\), where minimum spacing \(\gg1\) gives \(O_r(b^r)\) vectors, each of weight \(O_r(b^2)\). Each ball therefore has total marked weight \(O_r(L+b^{r+2})=O_r(L)\). For \(R\ge b\), covering the shell gives \(O_r(L^{2/(r+2)}R^{r-2})\) marks. The inner ball contains \(O_r(b^r)\). For \(r=2\) each of the \(O(\log(2L))\) shells costs \(O(\sqrt L)\). For \(r\ge3\) the increasing and decreasing estimates meet at \(R=L^{(r+4)/(4(r+2))}\). Summing their geometric tails gives \(O_r(L^{r/4})\).

## Two prime labels suffice through every dimension

Discard the ball \(H(X)\le C_r[t+s\{\log(2s+2)+\log(2+U)\}]\) once. Packing bounds its count by the right side of (1). Indeed
\[
 \frac{s\{\log(2s+2)+\log(2+U)\}}{t}
 \ll_r (1+s)^{1+1/r}+(\log(2+L))^{r+1},
\]
by Young's inequality and \(\log(2+U)/t\ll1+\log(2+L)\). By (2) every remaining point outside the preceding finite-multiplier case satisfies \(\sum_{p\in S}\lambda_p(X)\ge c>0\), where \(\lambda_p(X)=v_pW(X)\log p/H(X)\). When \(s=0\) this finishes the proof. Otherwise fix a prime \(p\in S\) and a level \(u\ge u_0=c/(2s)\), and consider the points with \(\lambda_p(X)\ge u\). Each such point also has a largest actual \(p_*\in S\) dividing \(W(X)\). Keep these labels when passing to a sublattice. Among marks with this same \(p_*\), the height \(Y'\) of any one and the height \(Y\) of any other satisfy
\[
                              Y'\le\exp(C[U+sY]).                      \tag{4}
\]
Indeed (3) applies, all actual split primes outside \(S\) divide \(M\), and \(\log p_*\le \log W(X)\ll Y\), with \(t\ll Y\).

Work inside a \(k\)-dimensional affine sublattice \(T'+\Lambda'\), \(1\le k\le r\), and hold \(p\) fixed. Let \(\Lambda'_p\subset\Lambda'\) be the subgroup whose \(\phi\)-image is in the first formal subgroup at \(p\). Its covolume \(V_p\) is taken with the unnormalized height norm. The least denominator depth \(b_p\) on its nonzero vectors satisfies
\[
 c_k t\le V_p^{2/k},\qquad b_p\log p\ll_k V_p^{2/k},
\]
by Minkowski's theorem on a shortest lattice vector and the signed height bound. All marks carrying this label lie in one coset of \(\Lambda'_p\). Those of height at most \(C_k V_p^{2/k}/u\) lie in \(O_k(1+u^{-1/2})\) affine hyperplanes from this lattice. In fact a primitive dual vector of length \(O_k(V_p^{-1/k})\) projects that ball to an interval of length \(O_k(u^{-1/2})\), and takes values in a translate of the integers.

If \(k+1\) of the other marks with this \(p,u\) are affinely independent, let \(Y_1,Y_2\) be their least and greatest heights. Their common depth \(e\) has \(e\log p\ge uY_1\). Since split primes are at least seven, the formal logarithm preserves valuations on the first formal subgroup, even at bad reduction. The subgroup of \(\Lambda'_p\) at depth \(e>b_p\) has index \(p^{e-b_p}\), as one vector of depth exactly \(b_p\) generates the cyclic logarithmic quotient. The \(k\) differences from one mark lie in that subgroup. Their determinant gives \(V_p p^{e-b_p}\le(2\sqrt{Y_2})^k\), whence
\[
                             Y_2\ge c_k\exp(c'_kuY_1).                 \tag{5}
\]
Here the preceding cutoff makes \((e-b_p)\log p\ge uY_1/2\). ([Silverman, formal groups and reduction](https://doi.org/10.1007/978-0-387-09494-6))

For both labels fixed, the large marks lie in at most two proper affine lattice hyperplanes. To check this on any finite subset, order by height. Up to the first point making the affine span full, the earlier points fit in one hyperplane. That pivot already has height \(\ge c_k\exp(c'_kY_{\min}/s)\) by (5). If the tail starting there also spanned full dimension, another application of (5) would contradict (4). Explicitly the resulting lower bound on its largest log height is \(\log c_k+c''_k\exp(c'_kY_{\min}/s)/s\), exceeding \(C(U+sY_{\min})\) after the one-time cutoff above with \(C_r\) sufficiently large for all \(k\le r\). This proves the assertion for arbitrary finite selections.

Let \(A_k\) bound the surviving count on such a translate at \(p,u\), and \(B_k\) the count with \(p_*\) fixed as well. A uniform upper bound \(D_0\) for all \(\lambda_p\) follows from the signed height bound. With \(A_0=B_0=1\) and \(u_0\le u\le D_0\), the two hyperplane arguments give
\[
 B_k\ll_r (1+u^{-1/2}) B_{k-1}\ll_r u^{-k/2},\qquad
 A_k\ll_r u^{-1/2}A_{k-1}+sB_{k-1}
     \ll_r u^{-k/2}+s u^{-(k-1)/2}.
\]
The second recurrence allows at most \(s\) choices of \(p_*\) for the large marks, while the earlier hyperplane slices keep \(p,u\) fixed. Every remaining point satisfies \(\sum_{p\in S}(\lambda_p-u_0)_+\ge c/2\). Its contribution to the sum over \(p\) of the integral of the counting function in \(u\) is therefore at least \(c/2\). The total count is
\[
             \ll_r s\int_{c/(2s)}^{D_0}
                       \bigl(u^{-r/2}+s\,u^{-(r-1)/2}\bigr)\,du
             \ll_r \Psi_r(s).
\]
This proves (1), including the dimension-three logarithm from integrating \(u^{-1}\). Every bound applies to arbitrary finite subsets and hence to the entire set.

## Scope for the original problem

The same quadratic support bound holds for a line and a plane, and every prime size and exponent is uniform in (1). The exponent and the constant in higher dimensions depend on the dimension of the occupied affine rational subgroup. A proof for unrestricted Erdős 829 still needs to control fibers occupying rational groups of unbounded rank. ([Shared-prime tests for the unrestricted fiber](<Shared primes in cube sums.md>))

There is a conditional answer uniform over every \(n=dm^3\). Assume Pasten's weak logarithmic-error Conjecture 2.3 for \(X^3+Y^3=Z^3\), its origin divisor and degree bound three. His Theorem 3.3 bounds the rank of this fixed curve over every degree-at-most-three field by \(B_3\). Since \(F_d\) becomes this curve over \(\mathbb Q(\sqrt[3]d)\), all rational ranks \(r_d\) are at most \(B_3\). In (1) take the whole rational group, \(S=\{q\mid m:q\equiv1\bmod3\}\) and \(M=1\). The rank-zero and zero-coordinate cases contribute uniformly bounded terms by Northcott. For the original ordered nonnegative count this gives
\[
              R(dm^3)\ll_{B_3}
                     \left(1+\omega_{1\bmod3}(m)\right)^{B_3+2}.
\]
The estimate permits arbitrarily many inert prime factors of \(m\), with arbitrary exponents. When \(m\) has no split prime factor it gives a single constant for all cube-free \(d\). Since \(\omega_{1\bmod3}(m)\le\log(2n)/\log2\), it also implies the asked-for polylogarithmic bound on every integer. ([Pasten, Conjecture 2.3 and Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3))

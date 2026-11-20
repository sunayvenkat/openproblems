# Counting square products of two four-term blocks

Let \(B(n)=n(n+1)(n+2)(n+3)\), and let \(A(X)\) count the pairs of positive starts \(n+4\le m\le X\) for which \(B(n)B(m)\) is a square. Then
\[
                   A(X)\ll (\log(2X))^{7/8}.                         \tag{1}
\]
Both Pell indices can vary independently. There is also an interval estimate for the indices themselves. Write
\[
 \beta=3+\sqrt8,\qquad \beta^j=U_j+V_j\sqrt8,\qquad
 T_r(\cos z)=\cos(rz).
\]
In **any interval of \(J\) consecutive positive indices** all but \(O(J^{7/10})\) values of \(j\) fail the square test
\[
                         5+4T_r(V_j)=y^2                             \tag{2}
\]
simultaneously for every odd \(1\le r\le J^{1/10}\). The constants are absolute. The estimate in (1) allows infinitely many further pairs.

## Reduction from blocks to indices

Put \(H(n)=n^2+3n+1\). Then \(B(n)=H(n)^2-1\) and \(4H(n)+5=(2n+3)^2\). Two blocks with square product have a common squarefree part \(d>1\). In the Pell equation with coefficient \(d\), let \(t\) be the first coordinate of the fundamental positive solution. Every marked first coordinate is \(T_i(t)=H(n)\).

By Luca and Walsh, each squarefree \(d\) has at most three marks, at most one even mark, and, above an absolute constant \(d_0\), at most one odd mark. The classes \(d\le d_0\) therefore supply only finitely many pairs. For \(d>d_0\) any pair has one mark of each parity. If the even index is \(2h\), its square test gives \(8T_h(t)^2+1=U_j^2\), hence \(T_h(t)=V_j\). The uniform finiteness result for \(h>1\) discards only finitely many more pairs. On the remaining branch \(t=V_j\), the even block is determined by \(j\) and its odd partner must satisfy (2). Each such \(j\) supplies at most one pair. If both starts are at most \(X\), then
\[
                              jr\ll Z,\qquad Z=\log(2X).              \tag{3}
\]
Indeed \(T_r(t)\ge t^r\) for \(t\ge1\), and \(\log V_j\gg j\) for \(j\ge2\), whereas \(H(n)\le(X+2)^2\). The case \(V_1=1\) gives no positive even block. The argument uses both starts in (3) and allows either chronological order. [Luca and Walsh, theorem and first paragraph of §2](https://hrcak.srce.hr/file/27924#page=3) · [Finiteness for \(h>1\)](evenindex.md)

## Split primes with a large divisor of the period

Fix \(\alpha=27/40\) and \(\gamma=\alpha-1/2=7/40\). For every sufficiently large \(L\), there are \(\gg L/\log L\) primes \(\ell\le L\), congruent to 1 modulo 8, for which \(H_\ell=\operatorname{ord}_{\mathbb F_\ell^\times}(3+\sqrt8)\) has a prime divisor \(P>L^\alpha\). The two choices of square root of 8 give reciprocal elements and the same order. Here is the progression-specific proof.

Sum \(\log(\ell-1)\) over all primes \(\ell\le L\) in this class. The prime number theorem in progressions gives \((1+o(1))L/4\). Expand each logarithm as a sum of \(\log p\) over prime powers \(p^a\mid\ell-1\). The prime 2 contributes \(o(L)\). Its powers up to \((\log L)^2\) have total weight \(O(\pi(L)\log\log L)\), and summing \(L/2^a+1\) over its remaining powers up to \(L\) costs \(O(L/(\log L)^2+\log L)\).

Let \(z=\sqrt L/(8(\log L)^B)\), where \(B\) is large enough for Bombieri–Vinogradov with an error \(O(L/(\log L)^3)\) in the prime-counting form. For odd prime powers \(d\le z\), the congruences on \(\ell\) give the reduced class 1 modulo \(8d\). With \(\Lambda\) denoting the von Mangoldt function, the total contribution is
\[
 \frac{\operatorname{Li}(L)}4
       \sum_{\substack{d\le z\\ d\ {\rm odd}}}
           \frac{\Lambda(d)}{\varphi(d)}+o(L)
       =(\tfrac12+o(1))L/4 .
\]
Indeed \(\Lambda(d)\le\log L\), and the prime Mertens estimate gives the displayed sum as \(\log z+O(1)\). Higher powers \(p^a>z\) with \(a\ge2\) contribute \(o(L)\). The term \(L/p^a\) in the trivial count uses the convergent tail of \(\sum_p\sum_{a\ge2}(\log p)/p^a\). The \(+1\) terms with their weights total \(O(\sqrt L(\log L)^2)\). For primes \(z<p\le\sqrt L\), Brun–Titchmarsh gives \(\pi(L;8p,1)\ll L/(p\log L)\), and Mertens gives \(O(\log\log L)\) for the sum of \((\log p)/p\) over this window. [Bombieri, *On the large sieve*](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-large-sieve/4AE92826645F6F3393D30AF0D2767346) · [Montgomery and Vaughan, Theorem 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf#page=3)

For \(\sqrt L<p\le L^\alpha\) we need the constant in the mean Brun–Titchmarsh bound. Konyagin, Pomerance and Shparlinski give a nondecreasing \(C(u)\) for which
\[
 \pi(L;k,1)\le (C(u)+\varepsilon)\frac L{\varphi(k)\log L}
\]
for \(k\le L^u\) with at most \(O_{A,\varepsilon,u}(L^u/(\log L)^A)\) exceptions, for each fixed \(u\in[1/2,\alpha]\) and every fixed \(A,\varepsilon>0\). Their explicit choice satisfies \(\int_{1/2}^{0.6759} C(u)\,du<0.49999\). For clarity, the relevant weighted estimate with the factor 8 is
\[
 \limsup_{L\to\infty}\frac1L
     \sum_{\sqrt L<p\le L^\alpha}\pi(L;8p,1)\log p
       \le \frac14\int_{1/2}^{\alpha}C(u)\,du<\frac18.             \tag{4}
\]
[Konyagin, Pomerance and Shparlinski, equations (10), (13) and the proof of Lemma 6](https://math.dartmouth.edu/~carlp/PDF/pseudopowers10.pdf#page=7)

To check (4) without assuming uniform exceptional sets in \(u\), define
\[
 W_L(u)=\frac{\log L}{L}\sum_{L^u/(8e)<p\le L^u/8}
                      \pi(L;8p,1)\log p .
\]
At each fixed \(u\), the exceptional moduli cost \(o(1)\) here by the trivial bound \(\pi(L;8p,1)\le L/(8p)+1\) and any \(A>3\). On all others, use \(\varphi(8p)=4(p-1)\) and the prime number theorem in the window, which gives \(\sum (\log p)/(p-1)\to1\). Letting \(\varepsilon\) tend to zero gives \(\limsup W_L(u)\le C(u)/4\). Ordinary Brun–Titchmarsh bounds \(W_L(u)\) uniformly on this fixed \(u\)-interval. Integrate and apply the upper form of Fatou's lemma. Each interior prime is counted for \(u\)-length \(1/\log L\). The constant-factor windows at the endpoints contribute \(O(1/\log L)\) to the sum divided by \(L\), again by Brun–Titchmarsh and the prime number theorem. This proves (4).

There is therefore \(\gg L\) remaining weight from \(P>L^\alpha\). Since each integer \(\ell-1\) contributes at most \(\log L\), this gives \(\gg L/\log L\) primes. If \(P\nmid H_\ell\), then \(H_\ell\le L^{1-\alpha}\). Such \(\ell\) divide the nonzero integer
\[
 \prod_{1\le u\le L^{1-\alpha}}
             \left|N_{\mathbb Q(\sqrt2)/\mathbb Q}(\beta^u-1)\right|.
\]
Its logarithm is \(O(L^{2(1-\alpha)})=o(L)\), by the norm formula \(2-2U_u\). Every prime under consideration exceeds \(L^\alpha\), so this loses \(o(L/\log L)\) primes. Also \(P^2>L\). This completes the prime count.

There is a version using only ordinary Brun–Titchmarsh and Bombieri–Vinogradov. Take \(\sigma=99/200\), \(\alpha_0=121/200\) and split the weight at \(L^\sigma\). The coefficient of \(L/4\) from small powers and primes up to \(L^{\alpha_0}\) is at most \(\sigma+2\log((1-\sigma)/(1-\alpha_0))+o(1)<1\). The logarithm follows by partial summation of \(2L\log p/[4(p-1)\log(L/(8p))]\), and \(\log(101/79)<1/4\). Thus the prime selection holds with \(\alpha_0\) without (4).

## Fixing the cofactor

Group the primes counted above by \(k=(\ell-1)/P\), so \(1\le k\le L^{1-\alpha}\). Let \(K_k\) be the number in each group. Since \(\sum K_k\gg L/\log L\) and \(\sum_{k\le L^{1-\alpha}}L/k\ll L\log L\), there exists a single \(k\) with
\[
                 K=K_k\gg \frac{L/k}{(\log L)^2}.                  \tag{5}
\]
Within this group \(\ell=kP+1\), so the primes \(P\) are distinct and at most \(L/k\). Since \(P\mid H_\ell\mid kP\) and \(P\nmid k\), the unit \((3+\sqrt8)^k\bmod\ell\) has order exactly \(P\). Thus on each progression \(j=a+kv\) the variable \(v\) runs through a coset of a subgroup of prime order. The same \(k\) works for every \(\ell\) selected and every exponent \(r\).

## The local square test

Fix a selected prime \(\ell\), write \(P_\ell=(\ell-1)/k\), choose \(s^2=8\bmod\ell\), and put
\[
 F(w)=5+4T_r\!\left(\frac{w-w^{-1}}{2s}\right).
\]
Then \(F((3+s)^j)\) is the reduction of the left side of (2). Write \(\chi\) for the quadratic character, extended by \(\chi(0)=0\). Uniformly for odd \(r<\ell\), every multiplicative character \(\psi\) on a subgroup \(G\) of \(\mathbb F_\ell^\times\), and every \(c\ne0\), one has
\[
           \left|\sum_{v\in G}\psi(v)\chi(F(cv))\right|
                      \ll r\sqrt\ell .                              \tag{6}
\]

Indeed the \(r\) roots of \(5+4T_r(x)\) are simple. At a root the right side of \((1-x^2)T'_r(x)^2=r^2(1-T_r(x)^2)\) is \(-9r^2/16\ne0\). The degree-two map \(w\mapsto(w-w^{-1})/(2s)\) has only two finite branch values, satisfying \(x^2=-1/8\). For \(r\ge3\) a root avoids them. For \(r=1\) the root \(-5/4\) avoids them since \(\ell>3\). Thus \(F(cw)=w^{-r}G_c(w)\), where \(G_c\) has degree \(2r\), nonzero constant term and at least one simple root.

First take \(G=\mathbb F_\ell^\times\). Let \(\vartheta\) generate its character group and let \(M=\ell-1\). The summand is \(\vartheta(w^bG_c(w)^{M/2})\), up to a constant of absolute value one, with \(b\) reduced modulo \(M\). The polynomial has at most \(2r+1\) distinct roots and, at the simple nonzero root, multiplicity \(M/2\). Weil's multiplicative character bound gives (6), including the possible omission of \(w=0\). For general \(G\), extend \(\psi\) to the full cyclic group and write the indicator of \(G\) as the average of the characters trivial on \(G\). Each term satisfies the same estimate. This proof makes the constant independent of the coefficients of \(T_r\), the order of the twist and the index of \(G\). [Weil's bound in the distinct-root form, Theorem 3.7](https://people.cs.uchicago.edu/~laci/papers/span1.pdf) · [Banks and Shparlinski, analogous subgroup bound in Lemma 3.2](https://arxiv.org/pdf/1602.06473#page=7)

There are at most \(2r\) zeros in any coset. Therefore the proportion of negative characters in any coset of the subgroup of order \(P_\ell\) is at least
\[
               \tfrac12-O\!\left(\frac{r\sqrt\ell+r}{P_\ell}\right)
                    \ \ge\ \tfrac14
          \quad\text{if }1\le r\le c_0L^\gamma,                    \tag{7}
\]
for an absolute \(c_0>0\). Only negative characters exclude an integer square.

## Combining the prime periods

Let \(N_r(I)\) count solutions \(j\) to (2) in an interval \(I\) of \(J\) consecutive integers. Fix one class \(j=a+kv\). There are at most \(J/k+1\) consecutive values of \(v\). For each selected \(\ell=kP+1\), form the indicator that \(\chi(F((3+s)^{a+kv}))=-1\), as a function of \(v\bmod P\). Subtract its exact mean on this period. The centered function \(f_P(v)\) has absolute value at most 1, and at every integer solution of (2) it is at most \(-1/4\) by (7).

Put \(Q=L/k\). The normalized Fourier coefficients of \(f_P\) have squared absolute values summing to at most 1, by Parseval. The constant coefficient vanishes. Every remaining frequency has reduced denominator \(P\). The primes \(P\) are distinct and at most \(Q\), so all these frequencies have circular spacing at least \(Q^{-2}\). The dual additive large sieve shows that the sum of \(|\sum_P f_P(v)|^2\) over the interval of \(v\)'s is \(O((J/k+1+Q^2)K)\). Each square contributes at least \(K^2/16\). Summing over the \(k\) classes and applying (5) yields
\[
 \begin{split}
 N_r(I)&\ll (J+k+L^2/k)/K\\
       &\ll \bigl(J/L^\alpha+L\bigr)(\log L)^2,
       \quad 1\le r\le c_0 L^\gamma,\quad r\ {\rm odd}.            \tag{8}
 \end{split}
\]
Here \(k\le L^{1-\alpha}\), and \(k^2/L\le L\). In particular the constants do not depend on the starting point of the interval. [Montgomery and Vaughan, Theorem 1 and its dual form](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

## Exponents and independent checks

For the interval assertion take \(L=J^{40/67}\) in (8). Then \(J/L^\alpha=L\), and \(L^\gamma=J^{7/67}\) covers all \(r\le J^{1/10}\) for sufficiently large \(J\). Summing gives \(O(J^{467/670}(\log(2J))^2)=O(J^{7/10})\), uniformly in the left endpoint.

For (1), set \(L=Z^{20/27}\) and \(R=c_0L^\gamma\). Above \(R\), (3) and uniqueness per \(j\) give \(O(Z/R)\) pairs. Up to \(R\), use (8) on \(1\le j\le CZ/r\) and sum over the odd \(r\). Including the finite exceptions gives
\[
 A(X)\ll 1+Z/R+
       \frac{Z\log(2R)(\log L)^2}{L^\alpha}
        +RL(\log L)^2
       \ll Z^{47/54}(\log(2Z))^2\ll Z^{7/8}.
\]
The argument with only the ordinary Brun–Titchmarsh bound takes \(\alpha_0=121/200\) and \(L=Z^{1/(2\alpha_0)}\). It gives \(O(Z^{221/242}(\log(2Z))^2)\) and hence \(O(Z^{11/12})\).

For a finite arithmetic check, the split primes \(1039,1087\) both have cofactor \(k=6\) since \(1039=6\cdot173+1\) and \(1087=6\cdot181+1\). Their full periods are \(519=3\cdot173\) and \(543=3\cdot181\). The three columns in each triple give the nonsquare counts at \(j=0,1,2\bmod3\) over the full periods. These are also the counts in each corresponding class modulo 6 over one period of \(v\), since 2 is a unit modulo both primes \(P\). The example uses the other split residue class, 7 modulo 8. The local calculation only uses splitting.

| \(r\) | modulo 1039 | modulo 1087 |
|---:|---:|---:|
| 1 | 77, 87, 87 | 91, 83, 83 |
| 3 | 82, 78, 79 | 98, 92, 93 |
| 5 | 76, 77, 90 | 88, 84, 88 |
| 11 | 84, 86, 89 | 95, 88, 87 |
| 37 | 92, 87, 86 | 96, 79, 89 |

The entries follow by iterating \((U,V)\mapsto(3U+8V,U+3V)\) modulo each prime from \((1,0)\), then evaluating the Chebyshev recurrence. Summing the product of the two centered functions over their common period \(93\,939\) gives zero in every row. The three different fiber counts at \(r=3\) illustrate the need for conditional centering. At \(j=496,r=11\) the test is zero modulo 1087, so this prime allows that index. At \(j=5,r=1\) the test gives \(69^2\) over the integers, as required by the pair \((33,1680)\).

## Literature and remaining scope

Luca and Walsh treat the number of four-term blocks for one squarefree part. Bauer and Bennett record the pair \((33,1680)\) and discuss finiteness when the squarefree part varies. Luca and Shparlinski use primes with large order factors and a square sieve for \(f(g^j)\) with a fixed integer \(g\) and fixed polynomial \(f\). Banks and Shparlinski refine this method with twisted character sums and Fourier completion. Here fixing the cofactor \(k\) yields distinct prime periods after restriction to \(j=a+kv\). The local estimate is uniform in the changing Chebyshev degree, and the height constraint \(jr\ll\log X\) covers the larger degrees by uniqueness per \(j\). The sources checked do not state (1) or the simultaneous interval assertion for these four-term blocks. The exponent bound leaves the total number of pairs unresolved. [Luca and Walsh](https://hrcak.srce.hr/file/27924) · [Bauer and Bennett, §§4–5](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4) · [Luca and Shparlinski, Theorem 1.3](https://doi.org/10.1017/S001309150700123X) · [Banks and Shparlinski, §§3–4](https://arxiv.org/abs/1602.06473)

If only the earlier start is bounded, the height constraint (3) is unavailable. Under the Hardy–Littlewood lower bound for the simultaneous primes \(4n+3,8n+7\), the possible earlier-block indices nevertheless have density zero even with the later start unrestricted. [Conditional proof for earlier starts](earlier-starts-sophie-primes.md)

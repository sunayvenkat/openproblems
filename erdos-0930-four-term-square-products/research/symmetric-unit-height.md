# A height bound for every odd Pell index divisible by 37

**Theorem.** Let \(v\ge2\) be an integer and \(T_{37}\) the first-kind Chebyshev polynomial. If \(4T_{37}(v)+5\) is an integer square, then
\[
                          \log\log(4v)<63865.
\]
Suppose two positive four-term blocks with square joint product have odd Pell index \(r\), even index \(2h\), and balancing index \(j\), where \(37\mid r\). Then
\[
                         \log(j+1)<63900,\qquad j+1<2^{92200}.
\]
Both the cofactor \(r/37\) and the half-index \(h\) may vary. All bounds are unconditional. The construction uses a symmetric expression in the square roots of three conjugates. Its value at one real place approaches 1 as \(v\) increases, and its prime divisors are controlled independently of \(v\).

## A real place with a small difference

Put \(W=4v,\ \theta=2^{1/37},\ \zeta=e^{2\pi i/37},\ M=\mathbb Q(\theta,\zeta)\) and
\[
 \gamma_k=2(\theta\zeta^k+\theta^{-1}\zeta^{-k}),\qquad z_k^2=W+\gamma_k.
\]
Use the subscripts \(0,+,-\) for \(k=0,18,-18\). Choose \(z_0>0\), \(z_+=a+ib\) with \(a>0\), and \(z_-=\overline{z_+}\). All the \(\gamma_k\) are algebraic integers of absolute logarithmic height at most \(\log5\), since \(2\theta^{-1}=\theta^{36}\) and their complex absolute values are below five. Consider
\[
             \xi=\frac{(z_0+z_+)(z_0+z_-)}{(z_++z_-)^2}.
\]
There is no ambiguity in the real value of this expression under the specified choices. In fact \(\Re\gamma_+=-\gamma_0\cos(\pi/37)<-3\), \(|\Im\gamma_+|<1\), and \(4<\gamma_0<5\). Therefore \(a^2\ge W-5\), \(b^2=|\Im\gamma_+|^2/(4a^2)<1/12\), and \(a^2<W-2<z_0^2\) for \(W\ge8\). The difference satisfies
\[
 0<\xi-1=\frac{(z_0-a)(z_0+3a)+b^2}{4a^2}
          <\frac{31}{4(W-5)}<\frac{24}{W}.
 \tag{1}
\]
Here \((z_0-a)(z_0+3a)\le3(z_0^2-a^2)<30\). The basic height inequalities give \(\mathrm h(z_k)\le\frac12\log(10W)\) and \(\mathrm h(\xi)\le4\log(20W)\). [Height conventions and inequalities](https://arxiv.org/pdf/2310.09704#page=9)

## The field and the primes of the unit

Let \(K=\mathbb Q(\theta)\) and \(K_0=\mathbb Q(\theta,\zeta+\zeta^{-1})\). The degrees 37 and 18 are coprime, so \([K_0:\mathbb Q]=666\). Put \(B=z_+z_-\) and \(C=z_0(z_++z_-)\). The sums and products of \(\gamma_+,\gamma_-\) belong to \(K_0\). Both steps in \(K_0\subseteq K_0(B)\subseteq F=K_0(B,C)\) have degree at most two, since
\[
 B^2=(W+\gamma_+)(W+\gamma_-),\qquad C^2=(W+\gamma_0)(2W+\gamma_++\gamma_-+2B).
\]
Expanding its numerator and denominator gives \(\xi=(W+\gamma_0+C+B)/(2W+\gamma_++\gamma_-+2B)\). Thus \(\xi\in F\). Its degree \(d=[F:\mathbb Q]\) is 666, 1332 or 2664. The field has a real place from our construction. Since \(K\) has only one real embedding, \(r_1(F)\le d/37\), and \(F\) has only the two real roots of unity.

For clarity, the earlier descent gives the following exact input. The degree-37 polynomial identity says that the norm of \(W+\gamma_0\) is \(2^{36}(4T_{37}(v)+5)\), a square. Outside \(2,3,37\) the factors are distinct modulo primes and have even valuation. At 3 only the prime belonging to the simple root \(-1\) can divide this element. At 37 there is a unique prime of degree one, since \((X+2)^{37}-2\) is Eisenstein at 37. These valuations are again even. At 2, \(v\) is odd by reduction of the square modulo 8. Dividing \(W+\gamma_0\) by the square \(\theta^{36}\) gives \(1+2v\theta+\theta^2\), a square locally by comparison to \((1+\theta)^2\) and Hensel's lemma. Hence \(K(z_0)/K\) is unramified at all finite places. Conjugation and unramified base change show that \(E=M(z_0,z_+,z_-)\) is unramified at all finite places over \(M\), even if some quadratic extensions are trivial. [Complete local descent](class37-local.md) · [General odd-prime argument](prime-indices.md)

The root discriminant of \(M\) is below 100. The discriminant of \(X^{37}-2\) bounds the dyadic root-discriminant contribution of \(K\) by \(2^{36/37}\) and its 37-adic contribution by 37. Adjoining \(\zeta\) is unramified away from 37 and tame over \(K\) at 37. Because 37 is totally ramified in \(K/\mathbb Q\), the tame relative different contributes at most \(37^{1/37}\) to the root discriminant. This also bounds \(\operatorname{rd}(F)\), by \(F\subset E\) and the discriminant tower formula. [Discriminant tower formula](https://arxiv.org/pdf/2310.09704#page=9)

The potentially nonunit primes of \(z_i+z_k\) divide \(\gamma_i-\gamma_k\), since its product with \(z_i-z_k\) is that difference and both factors are integral. The differences factor as
\[
          2\theta(\zeta^i-\zeta^k)(1-\theta^{-2}\zeta^{-i-k}).
\]
There is one prime above 2 in \(M\), of norm \(2^{36}\). The cyclotomic field is inert there because 2 has order 36 modulo 37, and \(K\) is totally ramified. At 37 the two totally ramified, coprime-degree local fields have compositum of local degree \(37\cdot36\), giving one prime of norm 37. At 3 there are two primes in the cyclotomic field, each of residue degree 18. At each, \(X^{37}-2\) has all 37 roots, since \(-1\) is a simple root and the residue field contains the 37th roots of unity. For a fixed unordered pair \(i,k\), only the root \(\theta\equiv-\zeta^{-(i+k)/2}\) makes the last displayed factor vanish. The exponent is read modulo 37. There are therefore at most six primes above 3 to consider, all of norm \(3^{18}\).

The compositum \(M(B,C)\) contains \(F\) and has degree at most four over \(M\). Restrict the primes of \(M(B,C)\) lying over the eight places just listed to \(F\), and include all the infinite places of \(F\) to form \(S\). The expression \(\xi\) is an \(S\)-unit because all three sums in its definition are units outside the indicated primes in \(E\). There are at most 32 finite places in \(S\), each of norm at most \(2^{144}\). Thus
\[
 s=|S|\le(d+d/37)/2+32,\qquad \rho=s-1.
 \tag{2}
\]

## Logarithmic estimate

Write \(R_S\) for the \(S\)-regulator, \(R_F\) for the ordinary regulator, and \(H_F\) for the class number. Louboutin's Theorem 1(1) bounds the residue of the Dedekind zeta function by \((e\log|D_F|/(2(d-1)))^{d-1}\). The class number formula has the factor \(2\sqrt{|D_F|}/(2^{r_1}(2\pi)^{r_2})\), with denominator at least \(2^d\). Győry's Lemmas 1 and 2 bound \(R_S\) by \(H_F R_F\prod_{w\in S_{\rm fin}}\log Nw\) and provide fundamental \(S\)-units with height product \(\Theta\) satisfying
\[
 R_S < 2\cdot5^d\left(\frac{ed\log100}{2(d-1)}\right)^{d-1}100^{32},
 \qquad
 \Theta\le\frac{(\rho!)^2}{2^{\rho-1}d^\rho}\,R_S .
\]
[Louboutin, Theorem 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X00028418#page=2) · [Győry, Lemmas 1 and 2](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=9)

Apply Győry's corrected Proposition 5 at the real place to the group of \(S\)-units, with \(\alpha=1\), \(H=1\), and the element \(\xi\ne1\) of (1). The result is
\[
 -\log|1-\xi|<
 c\,\Theta\,\frac{2}{\log2}\log^*(2\mathrm h(\xi)),\qquad
 c=2s\log(d\rho)(\log d)^2(16ed)^{3\rho+5},
 \qquad\log^*x=\log\max(e,x).
\]
Here \(\rho\ge d/2-1\), so all the ordinary logarithms in \(c\) exceed one. The factorial expression in the preceding display increases in \(\rho\) throughout this range, since the ratio at consecutive ranks is \((\rho+1)^2/(2d)>1\). Using (2) gives the following strict bounds. [Győry, Proposition 5](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11) · [Corrigendum](https://publi.math.unideb.hu/paper/2418)

| \(d\) | Upper bound for \(s\) | Upper bound for \(\log(2c\Theta/\log2)\) |
|---:|---:|---:|
| 666 | 374 | 15,010 |
| 1,332 | 716 | 30,680 |
| 2,664 | 1,400 | 63,850 |

The integer and rational comparisons for this table, the residue degrees and the cutoff are provided separately. For example, they use \(2.718<e<2.718282\), \(\log100<4.606,\ \log d<8\) and \(\log(d\rho)<16\). [Exact arithmetic check](symmetric-unit-height.py)

With \(X=\log W\) we now have
\[
       X-\log24 < e^{63850}\log^*(8(X+\log20)).
\]
For \(X\ge10\) the ratio \((X-\log24)/\log(8(X+\log20))\) increases by differentiation. At \(X=e^{63865}\) the numerator exceeds \(X/2\) and the denominator is below 64,000. Because \(e^{15}>128000\), the inequality fails there, proving the first bound.

For the second bound, write \(t\ge2\) for the fundamental coordinate of the common squarefree part, \(v=T_{r/37}(t)\ge t\) and \(V_j=T_h(t)\). Then \(\beta^j=U_j+\sqrt8V_j<7(2t)^h\), with \(\beta=3+\sqrt8\). Since \(\log\beta>1\), \(j+1<hX+3<(h+3)X\). The known estimate \(h<2.7\cdot10^{13}\), also valid for \(h=1\), gives \(\log(h+3)<35\). This yields \(\log(j+1)<63900\) and the stated binary bound. [Uniform estimate for the half-index](common-pell-exponents.md)

The bound restricts every cofactor of 37 in an odd index. The earlier exact-ratio result classifies the case \(r=37h\), and a different unit comparison excludes 37 from every even half-index. The general odd-index case would require, for example, contradicting the remaining possibility of a nontrivial unramified quadratic extension of \(K\). [Exact-ratio classification](pell37-lifting.md) · [Even-index exclusion](balancing-degree37.md) · [Original three-root height argument](mixed-diophantine.md)

For the square-product problem, this bound limits how many primes dividing 60,661 distinct cyclotomic values can divide the integer \(j-1\) or \(j+1\) selected by the signed congruence. At least 54,892 survive to odd valuation in each block product. The literature search located the known pair in Bauer and Bennett, the fixed-squarefree-part bounds in Luca and Walsh, and Tengely's classification for bounded gaps. Those results have different hypotheses. The search found no earlier statement of this prime-count bound. [Cyclotomic argument and exact counts](odd37-squarefree-support.md) · [Bauer and Bennett, §4](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4) · [Luca and Walsh](https://hrcak.srce.hr/file/27924) · [Tengely](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf)

# Even Pell indices for products of four consecutive integers

## Uniform and effective finiteness of the nonfundamental half-indices

### Takeaway

There are only finitely many triples of integers \(t,h,b\) with \(t,h\ge2\), \(b>0\), and
\[
 b^2=8T_h(t)^2+1,                                             \tag{1}
\]
where \(T_h\) denotes the Chebyshev polynomial of the first kind. This follows by combining the one-solution exponent bound of Hilgart and Ziegler with an effective bound for integral points on each fixed hyperelliptic curve. The finite set is effectively computable. Its members have not been enumerated here. [Hilgart and Ziegler, (4)–(8), pp. 4–5](https://arxiv.org/pdf/2406.06191#page=4) · [Journal article](https://doi.org/10.1016/j.jnt.2026.06.006)

### Cited findings

Matveev's Corollary 2.3 gives an explicit bound for a nonzero linear form in logarithms of algebraic numbers in degree \(D\). It uses the weighted maximum \(B=\max(1,\max_i |b_i|A_i/A_3)\) and requires no linear independence. Here \(A_i\ge\max(Dh(\gamma_i),|\log\gamma_i|,0.16)\) in terms of absolute logarithmic height. Bugeaud's more recent Theorem 1.1, inequality (1.4), independently records this version for algebraic numbers. His 2018 Osaka Theorem 2.2 specializes to rational inputs. [Matveev, pp. 1218–1219](https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=314&what=fullteng#page=3) · [Bugeaud, Theorem 1.1](https://arxiv.org/pdf/2209.00275#page=2) · [Bugeaud, Osaka, Theorem 2.2](https://ir.library.osaka-u.ac.jp/repo/ouka/all/68354/ojm55_02_315.pdf#page=5)

For every fixed squarefree \(F\in\mathbb Z[x]\) of degree at least three, the equation \(y^2=F(x)\) has an effective bound for its integral solutions. [Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha, Theorem 2.1](https://arxiv.org/pdf/2310.09704#page=4)

### Inferences

**Proof.** For \(t\ge4\), take the two coefficients in Hilgart and Ziegler to be \(a=t^2-1>8\) and \(b_0=8\). Their first Pell equation has fundamental solution \((t,1)\) and its \(h\)-th power has first coordinate \(T_h(t)\). Their equation (8), derived for every individual solution before any second solution is assumed, already bounds \(h\) effectively in terms of the fixed \(b_0\). The direct specialization below records their weighted logarithm calculation and covers \(t=2,3\) as well. [Hilgart and Ziegler, §3](https://arxiv.org/pdf/2406.06191#page=4)

Let \(\alpha=t+\sqrt{t^2-1}\) and \(\beta=3+\sqrt8\). The positive solutions of \(b^2-8V^2=1\) have \(b+V\sqrt8=\beta^j\), \(j\ge1\). Substituting \(V=T_h(t)=(\alpha^h+\alpha^{-h})/2\) gives
\[
 \beta^j=\sqrt8(\alpha^h+\alpha^{-h})+\beta^{-j}.
\]
Consequently
\[
 0<\Lambda=j\log\beta-\log\sqrt8-h\log\alpha
 <\frac98\,\alpha^{-2h}.                                    \tag{2}
\]
Indeed division by \(\sqrt8\alpha^h\) gives \(1+\alpha^{-2h}+\beta^{-j}/(\sqrt8\alpha^h)\), whose final term is less than \(\alpha^{-2h}/8\). Apply \(\log(1+x)<x\).

The real field \(\mathbb Q(\beta,\sqrt8,\alpha)\) has degree \(D\le4\). For \((\gamma_1,\gamma_2,\gamma_3)=(\beta,\sqrt8,\alpha)\), take \(A_1=4\), \(A_2=5\), and \(A_3=2\log\alpha\). The conjugate of each quadratic unit \(\alpha,\beta\) is its reciprocal, so \(h(\alpha)=\tfrac12\log\alpha\) and \(h(\beta)=\tfrac12\log\beta\). Also \(h(\sqrt8)=\log\sqrt8\). These choices meet all the hypotheses of Corollary 2.3, including when \(\mathbb Q(\alpha)=\mathbb Q(\sqrt2)\). From (2),
\[
 j\log\beta=h\log\alpha+\log\sqrt8+\Lambda.
\]
Since \(\log\alpha\ge\log(2+\sqrt3)>1\), the weighted \(B\) for coefficients \(j,-1,-h\) is \(O(h)\) with an absolute constant. Matveev now gives
\[
 \log|\Lambda|>-C\log\alpha\log(2h)
\]
with absolute effective \(C\). Combine this with (2) and divide by \(\log\alpha\) to obtain \(h\ll\log(2h)\). Thus \(h\le H\) for some effectively computable absolute \(H\).

For each \(2\le h\le H\), the polynomial \(8T_h(x)^2+1\) has degree \(2h\) and simple roots. At any putative multiple root one would have \(T_h(x)=\pm i/\sqrt8\) and \(T'_h(x)=0\), while the only possible finite critical values of \(T_h\) are \(1,-1\). Applying the effective hyperelliptic bound to each of these finitely many polynomials completes the proof.

### Gaps

Equation (1) at \(h=1\) has infinitely many solutions. The absolute cutoffs arising from the proof were not evaluated. No assertion about the emptiness of the exceptional set follows.

## Consequences for pairs of four-term blocks

### Takeaway

For each fixed \(C>0\), there are only finitely many positive pairs \(n<m\le n^C\) with \(n(n+1)(n+2)(n+3)m(m+1)(m+2)(m+3)\) a square. Even when the second start is unrestricted, the number of pairs with \(n\le X\) is \(O(\log(2X))\).

### Cited findings

For each squarefree \(d>1\), Luca and Walsh prove that at most one even Pell index is represented by a four-term block and at most two odd indices are represented. Above an effective absolute bound on \(d\), at most one odd index is represented. [Luca and Walsh, 2007, p. 283](https://web.math.pmf.unizg.hr/glasnik/42.2/42%282%29-03.pdf#page=3)

### Inferences

Set \(P(n)=n(n+1)(n+2)(n+3)\) and \(H(n)=n^2+3n+1\), so \(P(n)=H(n)^2-1\). For a squarefree common kernel \(d\), let \(t+v\sqrt d\) be the fundamental positive integral solution of \(t^2-dv^2=1\). A block gives \(H(n)=T_r(t)\) for some \(r\ge1\). For even \(r=2h\) the identity \(T_{2h}=2T_h^2-1\) gives
\[
 (2n+3)^2=8T_h(t)^2+1.
\]
All even marks with \(h\ge2\) therefore belong to an effectively finite collection. The value of \(t\) determines \(d\) as the squarefree part of \(t^2-1\). Luca–Walsh gives at most two partners for each exceptional even mark. The [complete odd-index calculation](odd-pairs.md) sharpens this to one, and rules out all pairs with two odd indices. Luca–Walsh's published bound alone already gives finiteness of the pairs with two odd indices, since only finitely many kernels could contribute and each has finitely many indices.

The pair of indices \(\{1,2\}\) contributes only finitely many pairs. If \(H(u)=t\), \(H(v)=2t^2-1\), then
\[
 2(2v+3)^2=(2u+3)^4-10(2u+3)^2+27.
\]
This fixed separable quartic has finitely many integral points. Thus, outside a single finite exceptional set of pairs, the **earlier** mark has exponent 2 and the later one has an odd exponent \(r\ge3\).

If \(m\le n^C\), then \(\log H(m)\ll_C\log H(n)\). Since \(\frac12\alpha^r\le T_r(t)\le\alpha^r\), comparison with \(H(n)=T_2(t)\) bounds \(r\) in terms of \(C\). For each fixed \(r\ge3\), the equation \((2m+3)^2=4T_r(t)+5\) is a separable hyperelliptic equation of degree \(r\), by the same critical-value test. It admits finitely many positive integral \(t,m\). This proves the first assertion, including pairs whose blocks overlap. In particular, for any sequence of distinct pairs escaping every finite set, the ratio \(\log m/\log n\) tends to infinity.

For the second assertion write
\[
 \beta^j=X_j+V_j\sqrt8,\quad \beta=3+\sqrt8.
\]
Every nonexceptional earlier \(n\) has \(2n+3=X_j\), \(t=V_j\). For all sufficiently large \(d\), Luca–Walsh allows it at most one odd partner. The finitely many remaining \(d\) contribute \(O(1)\) pairs. Since \(X_j=(\beta^j+\beta^{-j})/2\), the indices satisfy \(j\le \log X/\log\beta+O(1)\).

One can remove several congruence classes. For odd \(r\), \(T_r(t)\) is divisible by \(t\) in \(\mathbb Z[t]\), and \(T_r(t)\equiv t\pmod2\). The oddness of \(H(m)\) forces \(t\) odd, and the recurrence for \(V_j\) gives \(V_j\equiv j\pmod2\). Every odd prime divisor \(p\ne5\) of \(t\) must make 5 a quadratic residue, since \((2m+3)^2=4T_r(t)+5\equiv5\pmod p\). The recurrence gives \(7\mid V_3,\ 13\mid V_7,\ 23\mid V_{11},\ 47\mid V_{23}\). In every case 5 is a quadratic nonresidue at the indicated prime. If \(a\mid j\), then \(V_a\mid V_j\), by expansion of the powers of \(X_a+V_a\sqrt8\). Consequently \(\gcd(j,2\cdot3\cdot7\cdot11\cdot23)=1\). In particular,
\[
 \#\{(n,m):1\le n\le X,\ n<m,\ P(n)P(m)\text{ is square}\}
 \le \frac{40}{161\log(3+\sqrt8)}\log X+O(1).
\]
This coefficient is an upper bound and decreases if further local obstructions are used.

A quantitative separation follows from the explicit hyperelliptic estimate. For a remaining pair take \(f=4T_r+5\), \(r\ge3\) odd. Since \(f\) has simple roots, the polynomial \(f^*\) in Bérczes et al. is exactly \(f\). Over \(\mathbb Q\) with \(S=\{\infty\}\) and \(b=1\), their (2.8) gives
\[
 \log t \le (16r^3)^{80r^4}H(f)^{50r^4}.
\]
The Chebyshev recurrence gives coefficient \(\ell^1\)-norm at most \(3^r\), hence \(H(f)\le4\cdot3^r+5\) and \(\log\log t\ll r^5\). On this family \(t=V_j\asymp n\), \(\log m\gg r\log t\) and \(\log n\asymp j\). Thus, for all sufficiently large earlier starts in any pair,
\[
\log m\gg(\log n)(\log\log n)^{1/5}.
\]
When the **later** start satisfies \(m\le X\), this implies \(j(\log j)^{1/5}\ll\log X\) and at most \(O(\log X/(\log\log X)^{1/5})\) pairs as \(X\to\infty\). A bounded \(j\) contributes only finitely many pairs. [Bérczes et al., Theorem 2.1(i), equation (2.8)](https://arxiv.org/pdf/2310.09704#page=4)

The finite-in-every-power-range statement also proves individual-curve finiteness. On a fixed plane algebraic curve with both coordinates nonconstant, write an equation as \(\sum_{i=0}^s a_i(n)m^i=0\) with \(a_s\ne0\). Each quotient \(a_i(n)/a_s(n)\) grows at most as a fixed power of \(n\) for sufficiently large positive \(n\). The polynomial root bound gives \(m\ll(1+n)^D\), even for complex coefficients. Fixed-coordinate fibers are finite by Luca–Walsh. The surface equation allows at most two values of the square root for each pair.

### Gaps

Infinitely many possible earlier starts remain. This argument would permit a Zariski-dense family in which the second start escapes every fixed power of the first and the associated odd exponent tends to infinity.

## Comparison with recurrence-intersection theorems

### Takeaway

Hilgart and Ziegler give precisely the uniform one-solution exponent bound used here. Combining that bound with hyperelliptic integral-point estimates yields the finite exception set for four-term blocks and, with Luca–Walsh, the growth and counting consequences above. [Hilgart and Ziegler, inequalities (5)–(8)](https://arxiv.org/pdf/2406.06191#page=4)

### Cited findings

- Bennett and Pintér's Corollary 1.3 gives at most one positive solution of \(|x^2-ay^2|=|y^2-bz^2|=1\) if the fundamental units satisfy their explicit relative-size hypothesis. The specialization \(a=8\) relates the same fixed Pell coefficients \(V_j\) to \(X\)-coordinates from variable Pell fields. Their sharpness example uses the companion sequence scaled by 2. Their conclusion permits the unique intersection to have a nonfundamental index. [Bennett and Pintér, *Intersections of recurrence sequences*, 2015, pp. 2348–2349](https://personal.math.ubc.ca/~bennett/BePi-PAMS-2015.pdf#page=3)
- Faye and Luca compare this result with their own theorem on the \(Y\)-coordinate of a varying Pell equation occurring in a fixed binary recurrence. Their Theorem 1.1 bounds multiplicity per field. [Faye and Luca, 2020, pp. 184–186](https://nyjm.albany.edu/j/2020/26-9v.pdf#page=2)
- Nemes and Pethő study polynomial values in prescribed recurrence sequences, and shifted-power work studies values \(u_k=x^r+c\). Here the variable expression \(T_h(t)\) has a polynomial shape depending on the index \(h\). [Nemes and Pethő](https://arato.inf.unideb.hu/petho.attila/cikkek/17_Nemes_Petho_1984.pdf) · [Bennett, Dahmen, Mignotte and Siksek](https://arxiv.org/abs/1408.1710)

### Inferences

Luca–Walsh's “at most one even index” counts even marks separately in each squarefree kernel. The theorem in this note bounds the possible \(t,h\), with \(h\ge2\), across **all** kernels. Full nonvanishing suffices for the cited logarithmic bound, so the possible coincidence of the two real quadratic fields introduces no extra family.

### Gaps

The literature search did not locate a separate explicit statement of the four-term-block growth and counting consequences. Hilgart and Ziegler already supply the underlying exponent estimate. The number or identity of further positive disjoint pairs remains unresolved.

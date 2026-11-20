# The unbounded mixed Pell indices for two four-term square products

## How large must each prime divisor of the odd index be?

### Takeaway

There is an effective absolute constant \(C\) with the following property. If \(p\ge3\) is prime, \(v\ge2\) is integral and \(4T_p(v)+5\) is a square, then
\[
             \log\log(4v) \le C p^2\log(2p).
\tag{1}
\]
Here \(T_p\) denotes the first-kind Chebyshev polynomial. The estimate applies to every prime, including those for which the pure prime-degree field has even class number or \(p^2\mid2^{p-1}-1\). Its proof combines the explicitly solvable splitting field with a three-root \(S\)-unit equation. [Győry–Yu's explicit theorem, restated by Győry as Theorem A](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3)

### Cited findings

- For a number field \(L\) of degree \(d\), the valuation of its discriminant at a ramified rational prime \(\ell\) is at most \(d(1+v_\ell(\operatorname{lcm}(1,\ldots,d)))\). At a place of odd residue characteristic, adjoining a square root of an element of even valuation is unramified. The same paper records \(h_LR_L\le |D_L|^{1/2}(\log^*|D_L|)^{d-1}\) for the ordinary class number and regulator. [Bérczes et al., Lemmas 3.1, 3.5 and 3.7](https://arxiv.org/pdf/2310.09704#page=7)
- For the \(S\)-unit equation \(a+b=1\), the logarithmic heights satisfy \(h(a),h(b)<(16ds)^{2(s+3)}P_S(1+\log^* R_S/\log^*P_S)R_S\). Here \(s=|S|\), \(P_S\) is the largest finite prime-ideal norm in \(S\), and \(R_S\le h_LR_L\prod_{\mathfrak p\in S_f}\log N\mathfrak p\). The stars mean \(\log^*x=\max(1,\log x)\). [Győry, Theorem A and Lemma 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf)

### Inferences

Write \(h=2^{1/p}\), let \(\zeta\) be a primitive \(p\)-th root of unity and let \(M=\mathbb Q(h,\zeta)\). Its degree is at most \(p(p-1)\), and its only possible ramified rational primes are 2 and \(p\), by the discriminants of \(X^p-2\) and \(\Phi_p(X)\). Set
\[
 g_i=2h\zeta^i+h^{p-1}\zeta^{-i},\qquad 0\le i<p.
\]
These are algebraic integers of height at most \(\log 5\) since every archimedean conjugate has absolute value at most \(2(h+h^{-1})<5\). With \(W=4v\), the monic polynomial with roots \(-g_i\) is \(2^{p-1}(4T_p(W/4)+5)\). Indeed \(D_p(a+a^{-1})=a^p+a^{-p}\) for \(D_p(X)=2T_p(X/2)\), and \((h\zeta^i)^p=2\). Thus if \(y^2=4T_p(v)+5\), then
\[
                 \prod_{i=0}^{p-1}(W+g_i)=2^{p-1}y^2
\]
is a rational square. For \(\ell\nmid6p\) the differences
\(g_i-g_j=2h(\zeta^i-\zeta^j)(1-h^{-2}\zeta^{-i-j})\) are units above \(\ell\) whenever \(i\ne j\). The last factor could vanish in the residue field only if \(4\equiv1\bmod\ell\), and the middle factor is a cyclotomic unit outside \(p\). Consequently at most one factor \(W+g_i\) has positive valuation at any given place above \(\ell\), and its valuation must then be even.

Choose just three distinct indices \(i=0,1,2\), put \(z_i^2=W+g_i\) and let \(L=M(z_0,z_1,z_2)\). All three elements may be chosen with either sign. The field \(L\) has degree \(d\le8p(p-1)\) and is unramified outside \(2,3,p\), by the cited quadratic ramification criterion and stability of unramified extensions under compositum. In particular
\[
   \log |D_L| \le d\big(\log(6p)+3\log d\big)\ll p^2\log(2p).
\tag{2}
\]
This also holds for \(p=3\), where the repeated prime in the upper bound does no harm.

Let \(S\) comprise all archimedean places and the places above \(2,3,p\). The factors \(z_i-z_j\) and \(z_i+z_j\) are \(S\)-units, since their product is \(g_i-g_j\) and both are algebraic integers. Hence
\[
        x=\frac{z_0-z_1}{z_0-z_2},\qquad
        1-x=\frac{z_1-z_2}{z_0-z_2}
\]
solve the \(S\)-unit equation. We have \(s\le4d\), \(P_S\le p^d\), and
\[
 R_S\le |D_L|^{1/2}(\log^*|D_L|)^{d-1}(d\log p)^{3d}.
\]
Inserting these estimates into Győry–Yu's theorem and using \(d\le8p(p-1)\) gives \(\log\max(2,h(x))\ll p^2\log(2p)\), with effective absolute constants.

Finally set \(b=z_0-z_2\), \(c_1=g_0-g_1\), \(c_2=g_0-g_2\). Then \(2z_0=xb+c_1/(xb)=b+c_2/b\). This gives
\[
             (x-1)b^2=c_2-c_1/x.
\]
Here \(x\ne0,1\) and \(b\ne0\). Each \(c_i\) has bounded absolute logarithmic height. The elementary inequalities for sums, products and reciprocals yield \(h(b)\le h(x)+O(1)\), followed by \(h(z_0)\le2h(x)+O(1)\) and \(h(W)\le4h(x)+O(1)\). Because \(W=4v\) is a positive rational integer, \(h(W)=\log(4v)\). This proves (1). [Height inequalities and local discriminant estimates](https://arxiv.org/pdf/2310.09704#page=9)

### Gaps

Even when the class groups vary, (1) forces all small prime factors of prospective high exponents to disappear. It does not exclude an exponent which is itself a large prime. The single prime-to-class-number trace argument gives \(\log v\ll p^2\log(2p)\) under **two** additional hypotheses, namely an odd class number and \(p^2\nmid2^{p-1}-1\). In that setting every mixed trace limit is a nonrational algebraic integer of degree at most \(p(p-1)/2\), all its conjugates have absolute value at most \(5p^2\), and applying the nonzero integral norm to its difference from the nearest integer gives distance at least \((10p^2+1)^{1-p(p-1)/2}\). [Separate prime-degree descent](prime-indices.md)

## What does this imply for the two independent indices?

### Takeaway

In the remaining family the smaller start \(n\) has Pell index \(2\), and the larger start \(m\) has odd index \(r\ge3\). Write \(t=V_j\), where \((3+\sqrt8)^j=X_j+\sqrt8V_j\) and \(X_j=2n+3\). For each prime \(p\mid r\), uniformly in \(j,r\),
\[
        \log (j r/p) \ \le C p^2\log(2p).
\tag{3}
\]
In particular \(P^-(r)\gg\sqrt{\log(2jr)/\log\log(3jr)}\), where \(P^-(r)\) is the least prime factor. [Earlier family reduction](evenindex.md) · [Luca–Walsh's Pell formulation](https://hrcak.srce.hr/file/27924)

### Cited findings

- Luca and Walsh convert four consecutive factors to a marked trace \(4T_s(t)+5=(2n+3)^2\). The preceding even-index reduction leaves only the displayed family outside a finite exceptional set. [Luca–Walsh](https://hrcak.srce.hr/file/27924) · [Uniform even-index and counting argument](evenindex.md)
- The earlier bound from direct general superelliptic estimates gives \(\log\log t\ll r^5\). Equation (1) exploits the smaller splitting field of the specific Chebyshev polynomial and applies separately at every prime divisor of \(r\). [General estimate, Theorem 2.1(i)](https://arxiv.org/pdf/2310.09704#page=4)

### Inferences

Apply (1) to \(v=T_{r/p}(t)\). The composition identity supplies the square, and \(\log(4v)\ge (r/p)\log t\), since \(T_b(t)\ge t^b\) for \(t\ge1\) by convexity in \(t=(u+u^{-1})/2\). In the nondegenerate fixed Pell sequence \(\log V_j\asymp j\) for \(j\ge2\). This gives (3). Since \(\log p\le p^2\log(2p)\), (3) also bounds \(\log(2jr)\ll p^2\log(2p)\). Inverting this increasing function gives the claimed lower bound on the least prime factor.

It follows that sufficiently large pairs satisfy
\[
 \log m\gg(\log n)\sqrt{\frac{\log\log n}{\log\log\log n}} .
\]
Indeed \(\log n\asymp j\), \(\log m\asymp rj\), and \(r\ge P^-(r)\). There are at most
\[
 O\!\left(\frac{\log X\,\sqrt{\log\log\log X}}{\sqrt{\log\log X}}\right)
\]
pairs with later start \(m\le X\). To see this, split at \(j=\sqrt{\log X}\). For larger \(j\), (3) gives \(r\gg\sqrt{\log\log X/\log\log\log X}\), and \(rj\ll\log X\) gives the stated upper bound on the number of possible \(j\). For smaller \(j\), even counting one pair per integer \(j\) suffices. Each \(j\) has at most one odd partner by the odd-index result. [Odd-index uniqueness](odd-pairs.md)

### Gaps

Both (3) and the improved counting estimate still permit \(j\) and \(r\) to tend to infinity. They supply no new block pair.

## Can the quadratic-unit factorization force a uniform Fermat exponent?

### Takeaway

Write \(D_\pm=\operatorname{sf}(t\pm1)\) for the positive squarefree parts. Every integer solution \(y^2=4T_r(t)+5\) with \(t\ge2\) and odd \(r\ge1\) satisfies the effective upper bound
\[
 r\ll \sqrt{D_+}\log(2D_+)\min\{\log(2D_+),\log\log(4t)\}.
 \tag{4}
\]
When \(3\mid y\), the same bound holds with \(D_-\). Without any divisibility assumption, one has \(r\ll D_-(\log(2D_-))^3\). Together with (1), this implies effective finiteness over all \(t\) and odd \(r\ge3\) whenever either one of \(D_+, D_-\) stays bounded. [Bugeaud, Theorem 1.1, (1.4)](https://arxiv.org/pdf/2209.00275#page=2)

### Cited findings

- Effective \(S\)-unit and generalized superelliptic bounds over a number field carry the degree, class number, regulator, discriminant or equivalent quantities of that field. [Győry, Theorem A](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf) · [Bérczes et al., Theorems 2.1–2.2](https://arxiv.org/pdf/2310.09704#page=4)
- The extra Pell equation is \(X_j^2-8t^2=1\). With \(j=2k+1\), the addition law also gives \((t+1)/2=X_kV_{k+1}\) and \((t-1)/2=X_{k+1}V_k\). [Earlier Pell normalization](evenindex.md)
- The weighted logarithm bound uses \(B''=\max(3,\max_i |b_i|h^*(\alpha_i)/h^*(\alpha_n))\), where \(h^*=\max(1,h)\) and \(b_n\ne0\). Its constant for three logarithms depends only on the field degree. [Bugeaud, Theorem 1.1, (1.4)](https://arxiv.org/pdf/2209.00275#page=2)

### Inferences

Writing \(K=\mathbb Q(\sqrt{t^2-1})\), the equation becomes
\[
 y^2=\frac{(2u^r+1)(u^r+2)}{u^r},\qquad
 N_{K/\mathbb Q}(2u^r+1)=y^2 .
\]
Any common ideal divisor of the two numerator factors divides \(2(u^r+2)-(2u^r+1)=3\). The unit \(u\) thus forces even valuations of each numerator factor outside \(3\). In \(E=K(z)\), \(z^2=2u^r+1\), the nontrivial conjugation of \(K\) sends the square class to itself, since \((2u^r+1)(2u^{-r}+1)=y^2\). The extension is at most biquadratic over \(\mathbb Q\), as conjugation can be lifted by \(z\mapsto y/z\) when \(z\notin K\). Moreover \(z-1,z+1\) are units outside 2 and satisfy \(z^2-1=2u^r\). For an arbitrary odd integer \(y\), the roots of
\[
                 Z^4-(y^2-3)Z^2+y^2
\]
already have this special biquadratic form and \(N(Z\pm1)=4\) when this quartic is irreducible. Thus existence of the two small-norm factors alone puts no upper bound on \(y\).

**A regulator bound in the opposite direction.** Write \(w=u^{-r}\) and \(z=\sqrt u>1\). For odd \(r\), both \((z^r+z^{-r})/(z+z^{-1})\) and \((z^r-z^{-r})/(z-z^{-1})\) are integers \(A,B>0\). The geometric-series quotients are symmetric integral Laurent polynomials in \(z^2\), and \(z^2+z^{-2}=2t\). Therefore
\[
 y^2-1=4(t+1)A^2,\qquad y^2-9=4(t-1)B^2 .
\]
Take \(y>0\). Then \(\delta_+=y+\sqrt{y^2-1}\) is a totally positive norm-one algebraic integer in \(\mathbb Q(\sqrt{D_+})\). If \(D_+=1\), its conjugate equation would give two positive integral squares differing by 1, which is impossible. If \(3\mid y\), write \(t-1=D_-b_0^2\). Divisibility \(9\mid D_-(b_0B)^2\) forces \(3\mid b_0B\) since \(D_-\) is squarefree. Then \(\delta_-=(y+\sqrt{y^2-9})/3\) is likewise a positive norm-one unit in \(\mathbb Q(\sqrt{D_-})\); \(D_-=1\) is again impossible. For mixed pairs \(j\equiv1\bmod4\) one has \(V_j\equiv1\bmod3\), and hence \(3\mid y\).

For the chosen sign let \(\epsilon>1\) generate the totally positive units of the respective real quadratic field, put \(R=\log\epsilon\), and write \(\delta_\pm=\epsilon^s\) with \(s\ge1\). Use \(c_+=\sqrt8,\ c_-=\sqrt8/3\). The ratio \(\epsilon^s/(c_\pm z^r)\) equals
\[
 \tfrac12\{\sqrt{1+(5/2)w+w^2}+1\pm w\}.
\]
It lies strictly between 1 and \(1+2w\), because \(0<w<1\) and the square root strictly exceeds \(1+w\). Thus the nonzero real form \(\Lambda=s\log\epsilon-\log c_\pm-r\log z\) has \(0<\Lambda<2u^{-r}\). All its bases lie in \(\mathbb Q(\sqrt2,\sqrt{t+1},\sqrt{t-1})\) of degree at most eight. Here \(z=(\sqrt{t+1}+\sqrt{t-1})/\sqrt2\), \(h^*(z)\asymp\log u\), \(h^*(\epsilon)\asymp R\), and \(h^*(c_\pm)\asymp1\), uniformly.

Choose the last logarithm first as \(z\), then as \(\epsilon\). From \(sR=r\log z+O(1)\) the two weighted maxima are \(O(r+1)\) and \(O(3+r\log u/R)\), respectively. The weighted logarithm theorem and the upper bound on \(\Lambda\) give both
\[
 r\ll R\log(2r),\qquad
 r/R\ll \log(3+(r/R)\log u).
\]
For \(a\ge2\), \(x\ll\log(3+ax)\) implies \(x\ll\log(2a)\), by separating \(\log(3+ax)\le\log(3+a)+\log(1+x)\) and absorbing \(\log(1+x)\) for large \(x\). The same argument with \(x=r/R\) in the first inequality gives \(r\ll R\log(2+R)\). These bounds combine as
\[
 r\ll R\min\{\log(2+R),\log\log(4t)\}.
\]
Finally \(R\) is at most twice the ordinary quadratic regulator, and the field discriminant is at most \(4D_\pm\), so Lemma 3.1 of Bérczes et al. gives \(R\ll\sqrt{D_\pm}\log(2D_\pm)\). This proves (4). For bounded \(D_\pm\), \(r\) is bounded. If \(r\ge3\), any prime \(p\mid r\) applied to (1) with \(v=T_{r/p}(t)\) then bounds \(t\) effectively as well. [Bérczes et al., Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7)

For the unconditional \(D_-\) estimate, put \(\delta=y+\sqrt{y^2-9}\), a norm-nine algebraic integer. If \(D_-=1\), factor \(9\) as the two positive integral factors \(y\pm\sqrt{y^2-9}\). This gives \(y=3\) or \(5\), both incompatible with \(t\ge2,\ r\ge3\). If \(D_->1\), choose the same quadratic norm-one generator \(\epsilon\), with \(R=\log\epsilon\). Take the integer \(k\ge0\) closest to \(\log(\delta/3)/R\). Then \(\eta=\delta\epsilon^{-k}\) and its conjugate are positive algebraic integers of absolute value at most \(3e^{R/2}\). Thus \(h^*(\eta/\sqrt8)\ll R\). Again
\[
 0<k\log\epsilon+\log(\eta/\sqrt8)-r\log z<2u^{-r}.
\]
If \(k=0\), then \(r\log z\ll R+1\) immediately. Otherwise \(3e^{R/2}\le\delta\ll z^r\), giving \(R\ll r\log u\) and \(kR\ll r\log u\). With last logarithm \(z\), the weighted maximum is \(O(2r)\) and the product of logarithmic heights is \(O(R^2\log u)\). The same theorem yields \(r\ll R^2\log(2r)\), hence \(r\ll R^2\log(2+R)\ll D_-(\log(2D_-))^3\). In the full mixed family, fixed \(D_\pm\) already gives a separate qualitative finiteness proof by the quartic equation \(X_j^2=8(D_\pm a^2\mp1)^2+1\). Its two factors over \(\mathbb C\) have two simple roots each and no shared root. The regulator argument gives exponent bounds even when \(t\) is unrestricted.

### Gaps

The squarefree parts \(D_\pm\) vary with \(t=V_j\). Neither (4) nor the small-norm factorization bounds \(r\) by an absolute constant over the full mixed family. The uniqueness of the mixed pair \((33,1680)\) remains unresolved.

## A polynomial bound from the trace and its consequence for composite indices

Let \(p\ge19\) be prime, \(v\ge2\) integral, and \(4T_p(v)+5=y^2\). Set
\(K_p=\mathbb Q(2^{1/p})\) and \(\gamma=2(2^{1/p}+2^{-1/p})\). Then
\[
  4v+\gamma\ \text{a square in } K_p
       \quad\Longrightarrow\quad v<10^{120}p^{16}.                 \tag{5}
\]
In particular (5) applies whenever the ordinary class number of \(K_p\) is odd and \(p^2\nmid 2^{p-1}-1\). The previous descent proves these two conditions imply the square condition. The new bound follows from using the integral trace to supply the center for simultaneous rational approximation. [Field descent and integral-trace estimate (1)](prime-indices.md) · [Bennett, Theorem 3.2, pp. 13–14](https://personal.math.ubc.ca/~bennett/paper10.pdf#page=13)

**Trace and three shifts.** Suppose \(v\ge10^{120}p^{16}\). The trace estimate gives an integer \(m\) and an odd integer of absolute value \(c\), \(1\le c\le p\), with
\[
  |m^2-4c^2v|\le5cp+\frac{34p^2}{4v}<6cp.
\]
Indeed the first-order signed sum of the \(p\) conjugates of \(\gamma\) is at most \(5p\) in absolute value. Put \(N=m^2\), \(a_\pm=4c^2(v\pm1)-N\) and \(M=\max(|a_-|,|a_+|)\). Then \(3c^2v<N<5c^2v\), \(M\le10cp\), and \(M^9<N\). The shifts \(0,a_-,a_+\) are distinct. A zero shift would make one of \(v\pm1\) a rational square and hence an integer square. But
\[
 y^2-1=4(v+1)A^2,\qquad y^2-9=4(v-1)B^2
\]
for positive integers \(A,B\), by the odd-index identities above. In the first case two positive squares would differ by 1. In the second the positive factors of 9 would give \(y\le5\). Both contradict \(v\ge2,\ p\ge19\).

With \(Q=|m|y\) and \(y>0\), approximate the radicals belonging to \(a_+,a_-,0\) by the fractions with respective numerators \(4c(v+1)A,4c(v-1)B,Q\) and denominator \(Q\). For the two nonconstant radicals these fractions equal
\(\sqrt{1+a_\pm/N}\sqrt{1-e_\pm/y^2}\), where \(e_+=1,e_-=9\). Each error is less than \(18/y^2=18N/Q^2\). In Bennett's notation let \(\Delta\) be the absolute product of the three pairwise differences, and \(\Upsilon\) the factor in his theorem. His displayed formula gives \(\Upsilon\le4M^3\), since the span is at most \(2M\) and the denominator is at least twice the larger consecutive gap. Also \(\Delta=8c^2|a_+a_-|\le8c^2 M^2\). Therefore
\[
 \frac{1.7N}{33\Upsilon\Delta^2}>\frac{v}{10^{12}p^{16}}.
\]
Put \(V=\log v\), \(L=\log(10^{12}p^{16})\). The theorem gives
\[
 (2-\lambda)\log Q
 <\log(2340N^2\Upsilon),\qquad
 2-\lambda=\frac{\log(1.7N/(33\Upsilon\Delta^2))}
                  {\log(1.7N^2/\Delta^2)}
 >\frac{V-L}{2.32V}.
\]
For the constants, \(N<5p^2v\) gives \(\log N<1.15V\), hence the denominator is below \(2.32V\). The upper bound on the first line is at most \(\log(9360N^{7/3})<2.85V\). Since \(T_p(v)\ge v^p\) (by convexity of the \(p\)-th power on the two positive conjugate units), \(\log Q>(p/2)V\). It follows that \(p(V-L)<14V\). This contradicts \(V\ge120\log10+16\log p\): equivalently it suffices that \(108p>1680+224\log_{10}p\), which holds at 19 and whose left side grows faster thereafter. This proves (5).

**An absolute exclusion for the least prime of a composite index.** Suppose \(t\ge2\), \(r>1\) is odd and composite, and \(4T_r(t)+5\) is a square. Let \(p\) be the least prime divisor of \(r\). Then \(4T_{r/p}(t)+\gamma\) is a **nonsquare** in \(K_p\). In particular every such \(p\) must satisfy
\[
              p^2\mid 2^{p-1}-1 \quad\text{or}\quad 2\mid h(K_p).
\]
The previous individual exclusions give \(p\ge19\), and parity forces \(t\) odd. Take any prime \(q\mid r/p\), so \(q\ge p\), and put \(s=T_{r/(pq)}(t)\), a positive odd integer at least 3. If the field element were a square, (5) applied at \(v=T_q(s)\) would give
\[
            3^q\le s^q\le T_q(s)<10^{120}p^{16},\qquad
            4T_{pq}(s)+5=y^2 .
\]
The function \(3^n/n^{16}\) increases for integer \(n\ge19\), and \(3^{337}>10^{120}337^{16}\). Consequently \(19\le p\le q\le336\). For each such prime pair, use the exact integer bound \(s\le\lfloor(10^{120}p^{16}-1)^{1/q}\rfloor\). The 1,740 nonempty ranges contain 13,967,876 odd bases with multiplicity. Congruences at 9, 25 and primes from 7 through 251 exclude every one. The greatest base bound is 24,696,454. The certificate checks the floor inequalities with exact integer powers. This finite calculation assumes no class-number data for any of these candidate primes. [Reproducible exact certificate](composite-indices.py)

**Every prime factor at a large base.** If \(t\ge10^{1000}\) and \(r\) is an odd composite marked index, the same nonsquare and class-number alternative hold for **every** \(p\mid r\). Here the other factor \(r/p\) can be smaller than \(p\). To see this, first bound \(r<t^{2/3}\). For the plus-sign unit in the preceding section, write \(u=t+\sqrt{t^2-1}\), \(z=\sqrt u\), \(\epsilon^s=y+\sqrt{y^2-1}\), and \(R=\log\epsilon\). The positive quadratic unit \(\epsilon\) has integer trace at least 3, so \(R>0.9\). The positive difference \(\epsilon^s/(\sqrt8 z^r)-1\) is less than \(2u^{-r}\) by the displayed expression in the regulator proof. All three factors are in a totally real field of degree at most 8. Use the real multiplicative form of Matveev's theorem with heights bounded respectively by \(8R,10,8\log u\) and coefficient maximum \(4r\log u\). The last bound follows by taking logarithms in the preceding ratio. The product of the numerical coefficients is bounded by
\[
 1.4\cdot30^6\cdot3^{4.5}\cdot8^2(1+\log8)\cdot640<10^{17}.
\]
Using the quadratic regulator bound \(R\le 2\sqrt{4(t+1)}\log(4(t+1))\), this gives
\[
 r <10^{20}\sqrt t\,\log(8t)\bigl(1+\log(4r\log(2t))\bigr).
\]
For fixed \(t\), the quotient of \(r\) by the last parenthesis increases with \(r\ge1\). Writing \(x=\log t>2000\), at \(r=t^{2/3}\) the required inequality would imply \(e^{x/6}<4\cdot10^{20}x^2\). The reverse inequality holds at 2000 and the ratio increases thereafter. This proves \(r<t^{2/3}\). Now \(r/p\ge19\). If the corresponding field element were a square, then \(t^{19}\le T_{r/p}(t)<10^{120}p^{16}<10^{120}t^{32/3}\), incompatible with \(t\ge10^{1000}\). [Real multiplicative Matveev estimate, Theorem 3](https://doi.org/10.1007/s40590-021-00312-8) · [Quadratic regulator estimate, Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7)

For a second pair with fundamental even half-index \(h=1\), the verified \(j>10^8\) gives \(t=V_j\ge5^{j-1}>10^{1000}\). Thus its odd index is either prime, or **every** prime dividing it satisfies the class-number alternative above. In the prime case \(r=p\) satisfying both descent conditions, (5) gives \(p>(V_j/10^{120})^{1/16}\). The number of pairs with larger start \(m\le X\) and with at least one prime divisor of the odd index satisfying both descent conditions is consequently \(O(\log\log X)\) as \(X\to\infty\). Indeed the imprimitive even cases and the pair with indices \(1,2\) contribute only \(O(1)\), while the remaining indices satisfy \(j\ll \log(2p)\), \(jp\ll\log X\), and each \(j\) gives at most one pair. A large prime odd index is still possible. [Even-index reduction](evenindex.md) · [All-partner certificate](mixed-search.md)

**Application to an even half-index.** Suppose \(V_j=T_h(t)\) with \(h>1,\ t\ge2\) and \((3+\sqrt8)^j=U_j+\sqrt8 V_j\). The independent even-index calculation gives \(t>10^{12}\), \(h<2\cdot10^{14}\), and every prime dividing \(h\) is at least 19. For \(p\mid h\), take \(v=T_{2h/p}(t)\), so \(4T_p(v)+5=8V_j^2+1=U_j^2\). If \(4v+\gamma\) is a square in \(K_p\), (5) gives \(t^{2h/p}\le v<10^{120}(2\cdot10^{14})^{16}<10^{350}\). If \(h/p>1\), the left side exceeds \(10^{456}\). Therefore \(h=p\), and \(t<10^{175}\). In particular a composite nonfundamental half-index imposes the class-number or Wieferich alternative on **all** its prime divisors, with no further height condition. The same normal-closure argument applies when \(p\nmid U_j\). [Independent original-base certificate and absolute exponent bound](imprimitive-even.md)

**A common prime of the index and the block coordinate.** For any \(p\ge5\) dividing a marked index \(r\), put \(v=T_{r/p}(t)\) and \(y^2=4T_p(v)+5\). If \(p\mid y\), then \(p^2\mid2^{p-1}-1\). Indeed \(T_p(X)\equiv X^p\bmod p\), as follows by substituting \(X=(Z+Z^{-1})/2\) in characteristic \(p\). Thus \(v\equiv-5/4\bmod p\). Since \(T'_p=pU_{p-1}\), changing \(v\) by a multiple of \(p\) preserves \(T_p(v)\bmod p^2\). Evaluating at \(-5/4=(-2-1/2)/2\) gives
\[
 y^2\equiv-\frac{(2^p-2)(2^{p+1}-1)}{2^p}\pmod{p^2}.
\]
The second factor in the numerator is \(3\bmod p\), proving the claim. Moreover \(v^2-1\equiv9/16\bmod p\). The identity \(v^2-1=(t^2-1)U_{r/p-1}(t)^2\) shows that \(t^2-1\) is a nonzero square modulo \(p\).

**The normal closure carries a larger obstruction.** In the nonsquare cases above, suppose \(p\nmid y\) and write \(v=T_{r/p}(t)\). The normal closure \(F_p=\mathbb Q(2^{1/p},\zeta_p)\) must have ordinary class group of 2-rank at least \(p-1\). In particular \(2^{p-1}\mid h(F_p)\). This applies to every non-Wieferich \(p\) in those cases by the preceding congruence.

To prove this, the local argument of the prime-index descent makes \(K_p(\sqrt{4v+\gamma})/K_p\) quadratic and everywhere unramified, with its real place split. At primes above \(p\), even in the Wieferich case, the norm \(2^{p-1}y^2\) is a unit, which suffices. In particular \(h(K_p)\) is even. The cyclic extension \(F_p/K_p\) has order \(p-1\), since the degree-\(p\) pure field is linearly disjoint from the cyclotomic field of degree \(p-1\). Its unique quadratic intermediate field is \(K_p(\sqrt{(-1)^{(p-1)/2}p})\). At least one prime above \(p\) in \(K_p\) has odd ramification index since the sum of the products of ramification indices and residue degrees is \(p\). This quadratic intermediate field ramifies there. Hence \(4v+\gamma\) remains a nonsquare in \(F_p\). Each conjugate \(b_i=4v+2(2^{1/p}\zeta_p^i+2^{-1/p}\zeta_p^{-i})\) gives an unramified quadratic extension over \(F_p\), by base change, and their compositum is unramified. Their product is a rational square.

The span of the square classes of the \(b_i\) is therefore a nonzero quotient of \(\mathbb F_2^p/\langle(1,\ldots,1)\rangle\) compatible with the Galois action \(i\mapsto ai+b\) for all \(a\in\mathbb F_p^\times,b\in\mathbb F_p\). This quotient representation is irreducible. Over an algebraic closure of \(\mathbb F_2\), translation by 1 has the \(p-1\) distinct nontrivial \(p\)-th roots of unity as eigenvalues, and dilations permute those eigenlines transitively. Thus the span has dimension \(p-1\). Kummer theory gives an elementary abelian unramified extension over the totally imaginary \(F_p\) of degree \(2^{p-1}\). The Hilbert class field correspondence proves the claim. [Local unramifiedness proof](prime-indices.md) · [Milne, *Class Field Theory*, Hilbert class fields](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

**The primes in the common squarefree part split.** On the mixed branch \(h=1\), the explicit global-square bound proves nonsquareness for *every* \(p\mid r\) of a second pair. Suppose \(p\nmid y\). In the preceding class-group conclusion one can quotient the ordinary class group of \(F_p\) by the classes of **all prime ideals above \(2(t^2-1)\)** and still retain 2-rank at least \(p-1\). In particular this quotient kills the classes of the primes above \(2,3,5,7,11,17\) and every prime in the common squarefree part. [Global-square cutoff](fourier-denominators.md) · [Universal divisor](mixed-search.md)

Indeed, put \(\theta=2^{1/p}\) and \(f(X)=1+2vX+X^2\) with \(v=T_{r/p}(t)\). It has \(N_{K_p/\mathbb Q}f(\theta)=y^2\), and multiplying by the square \(\theta^{p-1}\) gives \(4v+\gamma\). For any odd \(\ell\mid t^2-1\), \(v\equiv\epsilon\bmod\ell\), with \(\epsilon=1\) or \(-1\), as \(r/p\) is odd. At primes over \(\ell\), \(f(\theta)\equiv(1+\epsilon\theta)^2\). Since \(N(1+\theta)=3\) and \(N(1-\theta)=-1\), this is a unit square except possibly at the single prime over 3 dividing \(1+\theta\). Hensel lifting gives a local square at every such unit. The exceptional completion is \(\mathbb Q_3\), since \(X^p-2\) has the simple root \(-1\bmod3\) and \(p\ge19\). The product of all its local norms is \(y^2\). Every other factor is already a square, so \(f(\theta)\) is a square in this completion as well. The dyadic square was proved in the original descent. Local splitting passes to every conjugate over \(F_p\), hence to their compositum. Artin reciprocity now gives the asserted quotient. [Original local calculations](prime-indices.md) · [Artin reciprocity](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

In fact every prime over \(2p(v^2-1)\) splits. For \(\ell\mid v^2-1\) the same argument begins directly with \(v\equiv\pm1\bmod\ell\). At each prime above \(p\), one has \(\theta\equiv2\) in its residue field and \(T_p(v)\equiv v\bmod p\). Consequently \(f(\theta)\equiv5+4v\equiv y^2\bmod\mathfrak p\), a unit square when \(p\nmid y\). Hensel's lemma applies also at a Wieferich prime. The identity \(v^2-1=(t^2-1)U_{r/p-1}(t)^2\) exhibits the additional primes when \(r/p>1\).

**Further tests when \(p\mid y\).** Put \(e=v_p(r)\), \(s=r/p^e\), and \(w=v_p(2^{p-1}-1)\). If \(e\ge w\) and \(p\mid y\), then
\[
           w\ \hbox{is even},\qquad
           \left(\frac{-3(2^{p-1}-1)/p^w}{p}\right)=1.
\]
Indeed \(u=T_s(t)\equiv-5/4\bmod p\). The integer derivative \(T'_p=pU_{p-1}\) shows that \(T_p\) sends arguments congruent modulo \(p^a\) into values congruent modulo \(p^{a+1}\) for \(a\ge1\), by polynomial expansion. This also holds over \(\mathbb Z_p\). Iteration gives
\[
 y^2\equiv 4T_{p^e}(-5/4)+5
 =-\frac{(2^{p^e}-2)(2^{p^e+1}-1)}{2^{p^e}}\pmod {p^{e+1}}.
\]
Writing \(2^{p^e-1}=(2^{p-1})^{1+p+\cdots+p^{e-1}}\) shows that the right side has valuation \(w\) and that its quotient by \(p^w\) is \(-3(2^{p-1}-1)/p^w\bmod p\). Thus an odd valuation or a nonsquare leading unit excludes the case. In particular \(3511^2\mid r\) forces \(3511\nmid y\), since \(w=2\) and \((2^{3510}-1)/3511^2\equiv51\bmod3511\), with \(-153\) a nonsquare. [Integer modular checks](fourier-check.py)

If the odd index itself is a power of \(p\) on the branch \(h=1\), the exceptional alternative \(p\mid y\) requires \((6/p)=1\). Here \(v\equiv t=V_j\equiv-5/4\bmod p\) and \(U_j^2=8V_j^2+1\equiv27/2\bmod p\). The unit \(27/2\) has the same square class as 6. This excludes \(p=1093,3511\) from that alternative, by direct modular powers. [Modular checks](fourier-check.py)

**A cubic residue condition from the even block.** On this same prime-power branch, put \(\beta=3+2\sqrt2\) and \(\lambda=2+\sqrt3\). Since \((6/p)=1\), the two quadratic fields have the same splitting type at \(p\). Both units reduce to the same cyclic group \(G\) of order \(p-(2/p)\), namely \(\mathbb F_p^\times\) in the split case and the norm-one subgroup of \(\mathbb F_{p^2}^\times\) otherwise. Choose square roots in \(\mathbb F_{p^2}\). The preceding values of \(V_j,U_j\) give
\[
 \beta^{2j}=(U_j+2\sqrt2 V_j)^2=26\pm15\sqrt3=\lambda^{\pm3}\pmod p.
\]
The choice of signs does not change either multiplicative order. Thus \(\operatorname{ord}_G(\lambda^3)\) divides \(\operatorname{ord}_G(\beta^2)\), and their valuations agree at \(2,3,7,11,23\), since none of these primes divides \(j\). In particular \(\beta\) is a cube in \(G\), since \(3\nmid2j\). These conditions involve just two fixed algebraic units and the candidate prime. [Exclusions on the even-block index](evenindex.md)

The cube condition excludes a set of rational primes of natural density \(1/6\) already satisfying \((6/p)=1\). This density concerns all rational primes; no distribution statement about Wieferich primes is needed or implied. Let \(C=\mathbb Q(\zeta_{24})\), and \(L=C(\sqrt[3]\beta)\). The unit \(1+\sqrt2\) generates the unit group of \(\mathbb Z[\sqrt2]\) modulo sign, as follows from the elementary Pell equation; its square \(\beta\) is therefore not a cube in \(\mathbb Q(\sqrt2)\). It stays a noncube in the degree-four extension \(C/\mathbb Q(\sqrt2)\), by taking norms. The field \(L\) is normal over \(\mathbb Q\) since the conjugates of \(\beta\) are \(\beta,\beta^{-1}\) and \(C\) contains the cube roots of unity. For primes \(p\equiv1\bmod24\), two of the three Frobenius lifts to \(L\) give a noncube in \(\mathbb F_p\). For \(p\equiv5\bmod24\), Frobenius in \(C\) has order two and sends both \(\beta\) and \(\zeta_3\) to their inverses. Its lifts commute with \(\operatorname{Gal}(L/C)\) (apply the two maps to \(\sqrt[3]\beta\)). The squares of the three lifts therefore run through all three elements of \(\operatorname{Gal}(L/C)\). Two give a noncube in \(\mathbb F_{p^2}\), hence a noncube in \(G\). By Chebotarev these two disjoint congruence classes each contribute \(2/24\) to the excluded density. [Chebotarev density theorem, Milne](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

The exceptional ramified case also imposes equal quadratic residue characters on all global units at the \(p\)-adic places of the normal closure, and a rank bound on an ordinary class group after an explicit quadratic base change. [Global reciprocity and prime-ideal ranks](ramified-reciprocity.md)

**Comparison with prior work.** Walsh gives a uniform determination of the positive integral points on \(Y^2=T_{2n+1}(X)/X\) in Corollary 2.2. Here the equation is \(y^2=4T_r(t)+5\). The product identity, the field \(K_p\) and the three shifts in (5) arise from the constant 5 in this equation. Luca and Walsh formulate the four-consecutive-integer mark and conjecture that only indices 1 and 2 occur. Bennett's approximation theorem supplies the published inequality in (5). The literature checked did not establish the composite-index class-number alternative or a complete classification of the two-block problem. [Walsh, Corollary 2.2](https://publi.math.unideb.hu/load_doc.php?p=991&t=pap) · [Luca and Walsh](https://hrcak.srce.hr/file/27924) · [Bennett, Theorem 3.2](https://personal.math.ubc.ca/~bennett/paper10.pdf#page=13)




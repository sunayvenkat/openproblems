# Denominators on one rational line

## Which part of Estimate B is still open?

### Takeaway

Write \(n=d m^3\) with \(d>0\) cube-free. Estimate B asks for an absolute logarithmic power bound on the number of distinct \(q\mid m\) admitting positive coprime solutions of \(a^3+b^3=dq^3\). The project’s conditional closure note expressly leaves a uniform estimate on such divisors open.

### Cited findings

- Everest, Ingram and Stevens prove that the reduced elliptic denominator \(W_j\) of \([j]G\) on \(F_d:x^3+y^3=d\) has a primitive prime divisor for every \(j>1\), for fixed rational \(G\) of infinite order. Their Theorem 1.1 concerns the multiples of that particular \(G\). The sets of indices at each prime level are subgroups of the integers. Equivalently one can use the isogeny to \(Y^2-dY=X^3\), where \(X=-xy\) has reduced denominator \(W_j^2\). [Everest, Ingram and Stevens, Theorem 1.1](https://arxiv.org/abs/math/0703553)
- Silverman’s bound on the common denominator of independent rational points on \(E^2\) assumes Vojta’s conjecture for a blowup. Unconditional analogues over function fields have different hypotheses. [Silverman, Theorem 3](https://arxiv.org/abs/math/0407415) · [GCD results on semiabelian varieties, Remark 1.2](https://link.springer.com/article/10.1007/s40993-023-00494-2)
- The project already proves a sharp subsequential constant on a positive-rank line when the multiplier equals one positive endpoint denominator. Its lower construction selects the prime cutoff from the denominators of continued-fraction approximants, which may have large gaps. Its general Estimate B analysis leaves the diffuse set of occupied divisors and the growth of all-order denominator moments open. [Prior single-term result](../../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20positive%20point%20carrying%20a%20multiplier.md) · [Residual estimates](../Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md)

### Inferences

Let \(q_i\) be the primitive prime first appearing at an index \(i>1\). Its indices of divisibility are precisely \(i\mathbb Z\). Consequently \(W_i\mid W_J\) exactly when \(i\mid J\), and different positive indices have different denominators. This counts every unsigned point on the line \(\mathbb ZG\) with denominator dividing \(W_J\). The sign in the elliptic group interchanges the two coordinates.

### Gaps

A primitive prime along one line can divide denominators on other lines. Its index on its own line gives no bound for the number of other rational directions using this prime. The arbitrary-multiplier, arbitrary-rank bound remains open.

## What fraction of divisors give positive points at every primorial index?

### Takeaway

Let \(Q=\prod_{3\le p\le u}p\), \(h=\omega(Q)\), and \(I=(1/3,2/3)\). For each fixed cube-free \(d>0\) and nontorsion \(G\in F_d(\mathbb Q)\), the exact number of unsigned positive representations arising from the line \(\mathbb ZG\) at the integer \(dW_Q^3\) is
\[
  2^h\bigl(1/3+O_{d,G}(u^{-1/400})\bigr).
\]
The same error bound holds with \(1/3\) replaced by the length of any interval of the normalized real circle, counting divisor indices landing in that interval. The endpoint \([Q]G\) itself may have either sign. The assertion controls each prescribed odd primorial. Related results on divisor equidistribution use sets of integers of natural density one. [Kerner and Tenenbaum, introduction](https://doi.org/10.1017/S0305004104007662)

### Cited findings

Let \(\alpha\in\mathbb R/\mathbb Z\) represent \(G\) in the real elliptic group. There is a constant \(C_\alpha\) for which
\[
   \log \|n\alpha\|^{-1}\le C_\alpha(\log(2n))^6\quad(n\ge1).
\]
Indeed Mahé's explicit application of David bounds the archimedean height of \([n]G\) by this expression for fixed curve and point. Near the real identity, the Weierstrass coordinate has a double pole, so \(\tfrac12\log^+|x([n]G)|=\log\|n\alpha\|^{-1}+O_d(1)\) there. On the complementary compact arc both functions are bounded. [Mahé, Lemma 8.1.1 in the published text](https://infoscience.epfl.ch/bitstreams/e22b05d1-f9ab-40f4-b4bf-dbd00e6e1d2d/download#page=30) · [David, Théorème 2.1](https://numdam.org/item/MSMF_1995_2_62__1_0/)

The exponential sum used below is Vaughan's bound for \(\sum_{n\le t}\Lambda(n)e(n\theta)\), with \(e(v)=\exp(2\pi i v)\). If \((a,q)=1\) and \(|\theta-a/q|\le q^{-2}\) the bound is \(O((t/\sqrt q+t^{4/5}+\sqrt{tq})(\log(2t))^4)\). [Kumchev, equation (5.44)](https://tigerweb.towson.edu/akumchev/distributionofprimesnotes.pdf#page=92)

### Inferences

More generally assume \(\log\|n\alpha\|^{-1}\le C(\log(2n))^A\) for \(A\ge1\). We prove that the discrepancy for the uniformly chosen divisor \(S\mid Q\) of the angle \(S\alpha\) is \(O_{C,A}(u^{-1/(64A)})\). Constants in the following argument may depend on \(C,A\).

**1. Counting rational approximations on edges.** Write \(\omega(v)\) for the number of distinct prime divisors of \(v\). For every real \(\beta\) and \(0<\Delta<1/2\), taking \(R_s\) to be the integer nearest to \(s\beta\),
\[
 \mathbb E_{S\mid Q}\left[{\bf1}_{\|S\beta\|\le\Delta}
         \,\omega\!\left(\frac{S}{\gcd(S,R_S)}\right)\right]
       \ll \log(2u)+u\Delta. \tag{1}
\]
To prove this, count each prime \(p\mid s\), \(p\nmid R_s\), as the edge from \(v=s/p\) to \(s\). For a fixed \(v\) and \(p\in(T,2T]\), the resulting reduced fractions \(R_{pv}/p\) are distinct, separated by at least \(1/(4T^2)\), and lie within \(\Delta/T\) of \(v\beta\). Hence at most \(1+8\Delta T\) can occur. Summing the dyadic blocks and averaging over \(v\) proves (1). The equality of the edge count with the indicated \(\omega\) uses squarefreeness of \(Q\).

**2. Excluding the major arcs.** Put \(\eta=1/(2A)\), \(\sigma=\eta/4\), \(L=\lfloor u^\sigma\rfloor\), and \(\Delta=2u^{\sigma-1}\). Except on a set of probability \(O(e^{-c h})\), \(S\ge e^{c'u}\) for absolute positive \(c,c'\): the primes in \([u/2,u]\) form a positive fraction of the \(h\) primes by the prime number theorem, and independent fair choices include a positive fraction of them with the stated probability.

Fix \(1\le |k|\le u\), \(1\le \ell\le L\), and apply (1) to \(\beta=k\ell\alpha\). If \(s\ge e^{c'u}\) and \(\|s\beta\|\le\Delta\), put \(q'=s/\gcd(s,R_s)\). Then
\[
    \|\,|k|\ell q'\alpha\|\le\Delta q'/s.
\]
If \(\log q'\le u^\eta\), the assumed Diophantine bound gives a lower bound \(\exp(-O(u^{A\eta}))=\exp(-O(\sqrt u))\) for the left side. The right side is at most \(\exp(-c'u+u^\eta)\), a contradiction for large \(u\). Thus \(\omega(q')\ge u^\eta/\log u\): every prime factor is at most \(u\) and \(q'\) is square-free. By (1) and a union bound over \(\ell\), uniformly in \(k\),
\[
 \mathbb P\bigl(\exists\,1\le\ell\le L:\|\ell kS\alpha\|\le\Delta\bigr)
  \ll e^{-ch}+u^{2\sigma-\eta}\log u. \tag{2}
\]
All applications share the same exceptional event \(S<e^{c'u}\).

**3. Removing the dependence between a divisor and its missing primes.** Write \(\mathcal P=\{p:3\le p\le u\}\) with \(p\) prime. For a uniformly chosen \(v\mid Q\) and fixed \(\theta\), the random sum
\[
   \sum_{p\in\mathcal P}\left({\bf1}_{p\nmid v}-\tfrac12\right)e(p\theta)
\]
has independent centered terms bounded by one. Hoeffding's inequality on its real and imaginary parts, applied to a grid of mesh at most \(u^{-2}\), shows that simultaneously for all grid points its absolute value is \(O(\sqrt{h\log u})\) outside a set of probability \(O(u^{-3})\). A sufficiently large absolute constant in the deviation makes the union bound valid. Its derivative has absolute value \(O(hu)\), so interpolation extends this estimate to the whole circle. Take \(\theta=kv\alpha\). In the sum over edges \(s=pv\), each child \(s\) has \(\omega(s)\) parents. Also \(\mathbb E|\omega(S)-h/2|\le \sqrt h/2\). It follows that
\[
 \mathbb E e(kS\alpha)=
  \frac1h\,\mathbb E_{v\mid Q}\sum_{p\in\mathcal P}e(pk v\alpha)
       +O\bigl(\sqrt{\log u/h}\bigr). \tag{3}
\]

**4. Cancellation over primes.** Outside (2), Dirichlet approximation with cutoff \(\lfloor u^{1-\sigma}\rfloor\) gives \((a,q)=1\), \(L<q\le u^{1-\sigma}\), and \(|kv\alpha-a/q|\le q^{-2}\). For \(t\in[u^{1-\sigma/2},u]\), Vaughan's estimate is \(O(t u^{-\sigma/4}(\log u)^4)\). Removing higher prime powers and partial summation on this range bound the normalized, unweighted sum in (3) by \(O(u^{-\sigma/4}(\log u)^4)\), including the smaller primes by the prime number theorem. On the event (2) the trivial normalized bound is one. Equations (2) and (3) now give the same \(O(u^{-\sigma/4}(\log u)^4)\) uniformly for \(1\le |k|\le u\). The Erdős–Turán inequality with cutoff \(\lfloor u\rfloor\) gives discrepancy
\[
   \ll u^{-1}+u^{-\sigma/4}(\log u)^5\ll u^{-\sigma/8}
     =u^{-1/(64A)} .
\]
Using \(A=6\) gives \(1/384\) as an admissible exponent, in particular \(1/400\). Applying this estimate on \(I\) and using \(W_j\mid W_Q\) exactly for \(j\mid Q\) proves the assertion on representations.

**Several lines.** If \(G_1,\ldots,G_r\) are a fixed finite collection on the same twist, independent modulo torsion, their joint angles for uniform \(S\mid Q\) approach Haar measure on \((\mathbb R/\mathbb Z)^r\). For every fixed nonzero integer vector \(\mathbf b\), the combination \(\sum b_iG_i\) is nontorsion, so (3) and the fourth step make its first Fourier coefficient tend to zero. The multidimensional Weyl criterion gives joint equidistribution. A fraction \(3^{-r}+o(1)\) of the divisor indices give positive points on all \(r\) lines simultaneously.

**Uniformity as the twist and point vary.** With \(\widehat h(G)\) taken on the rationally isomorphic short Weierstrass model \(y^2=x^3-432d^2\), the \(O(u^{-1/400})\) discrepancy is uniform over all cube-free \(d\) and nontorsion \(G\) satisfying \(\log(2d)+\widehat h(G)\le u^{1/7}\). For this, Mahé's proof explicitly bounds the negative logarithm of the real elliptic logarithm of \([n]G\) by \(O((1+\log(2n)+\widehat h(G)+h(E))^6)\) with an absolute constant. His integral short model of a minimal equation has \(j=0\), hence the form \(y^2=x^3+b\) with \(b<0\) integral. Its real period is a constant times \(|b|^{-1/6}\), bounded above absolutely, so normalizing the elliptic logarithm by that period preserves the stated upper bound on \(\log\|n\alpha\|^{-1}\). For \(n=1\), use \(\|2\alpha\|\le2\|\alpha\|\). Mahé uses \(h(E)=\max\{h(j),h(\Delta_{\min})\}/12\), which here is \(O(\log(2d))\) since the displayed integral model has discriminant \(-432^3d^4\). In step 2 above, substitute \(n=|k|\ell q'\), \(\log q'\le u^{1/12}\). The negative logarithm is then \(O(u^{6/7})=o(u)\), enough for the contradiction uniformly. The other steps have absolute constants. More generally the same proof works with \(1/7\) replaced by any fixed \(\gamma<1/6\). [Mahé, real linear form in the proof of Lemma 6.1.1 of the preprint](https://arxiv.org/pdf/1002.4202#page=19)

**Why a condition on the angle enters the density theorem.** There are irrational \(\alpha\) for which primorial divisor angles fail to equidistribute. Choose reduced fractions \(a_j/p_j\) with increasing prime denominators and nested closed intervals of radii \(e^{-p_j^2}\) around them, omitting the first \(j\) rationals of a fixed enumeration at stage \(j\). Prime-denominator fractions of arbitrarily large denominator are dense, so this construction is possible. For the irrational in the intersection, take \(u=p_j\). Half the divisors \(s\) of the odd primorial are multiples of \(p_j\), and every corresponding \(\|s\alpha\|\le Qe^{-p_j^2}\to0\). This also illustrates the difference between the quantitative density theorem and the universal positive-proportion result below.

### Gaps

This is a pointwise density theorem on a prescribed family of multipliers. The logarithmic exponent in Estimate B must hold for every multiplier and all twist ranks. The density theorem supplies no upper bound over unrelated rational directions.

## What is the extremal count at every sufficiently large budget on a fixed line?

### Takeaway

Fix a cube-free \(d\) and any rational point \(G\) of infinite order on \(F_d\). For \(X\ge 1\), let \(M_G(X)\) be the largest count of unsigned positive points on \(\mathbb ZG\) with denominator dividing \(W_J\), maximizing over **positive** \([J]G\), \(J\ge1\), satisfying \(dW_J^3\le X\). Then

\[
 \log M_G(X)\sim \frac{\log 2}{2}\frac{\log\log X}{\log\log\log X}
 \qquad (X\to\infty).
\]

The earlier constant was known as a limsup. The argument below gives witnesses at every sufficiently large primorial scale, which yields the lower bound under every sufficiently large budget. Its circle argument applies to every irrational rotation.

### Cited findings

- In the normalized real circle coordinate of the Fermat cubic, with the real point at infinity as identity, the positive locus is \(I=(1/3,2/3)\). The coordinate of \(G\) is irrational because \(G\) has infinite order. If \([J]G\) is positive, then \(H_J=\log(2d W_J^3)=c_G J^2+O_d(1)\) for \(c_G>0\). This follows from the fixed canonical height comparison on the positive arc. [Prior proof and normalization](../../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20positive%20point%20carrying%20a%20multiplier.md)
- Wigert’s maximal-order bound gives \(\log\tau(J)\le(\log2+o(1))\log J/\log\log J\). [Elsholtz, Marc Technau and Niclas Technau, introduction](https://www.cambridge.org/core/journals/mathematika/article/abs/maximal-order-of-iterated-multiplicative-functions/5AE8E8A974901F61D648B864A15BD533)

### Inferences

**A circle lemma.** Let \(\alpha\in\mathbb R/\mathbb Z\) be irrational, \(h\ge1\), and let \(P\) be the product of the first \(h+1\) odd primes. Write \(u\) for the largest. For all sufficiently large \(h\) there is a positive integer \(J\) with \(J\alpha\in I\), at least \(2^{h-1}\) divisors \(i\mid J\) satisfying \(i\alpha\in I\), and

\[
 \log J=\log P_h+O(\log h),
\]

where \(P_h\) is the product of the first \(h\) primes, including 2. The implied constant is absolute. How large \(h\) must be can depend on \(\alpha\).

Let \(B\) be the unique power of two with \(3u\le B<6u\). First suppose \(\|B\alpha\|\ge 1/(3P)\), with \(\|\cdot\|\) the distance to the nearest integer. Some \(Q=P/p\) obeys \(\|BQ\alpha\|\ge 1/(3u)\). Indeed, if all failed, all the integers \(p\operatorname{round}(B(P/p)\alpha)\) would be within \(1/3\) of \(BP\alpha\). Their common value would be divisible by \(P\), contrary to the assumed lower bound.

Call \(t\mid Q\) good when \(\|t\alpha\|\ge\delta=1/(3u)\). A good \(t\) has at most one bad child \(pt\), over primes \(p\mid Q/t\). If distinct \(pt,qt\) were both bad, choose nearest integers \(a,b\) to \(pt\alpha,qt\alpha\). Then \( |qa-pb|<(q+p)\delta<1\), hence \(a=pz,b=qz\) for one integer \(z\). This gives \(\|t\alpha\|<\delta\). For large \(h\) the divisor \(1\) is good. If \(s_j\) is the number of good divisors with \(j\) prime factors, counting parent-child edges gives

\[
 (j+1)s_{j+1}\ge(h-j-1)s_j,\qquad s_j\ge {h-1\choose j}\quad(0\le j\le h-1).
\]

There are at least \(2^{h-1}\) good divisors. For a good \(t\), if \(t\alpha\notin I\), repeatedly double the oriented distance from zero until its absolute value first exceeds \(1/3\). Before reduction its final absolute value is less than \(2/3\), so the result lies in \(I\). Irrationality rules out the endpoints. The factor is a power of two at most \(2u\), which divides \(B\). The resulting indices divide \(BQ\) and are distinct by their odd parts. The same argument at \(BQ\alpha\) supplies a power of two \(b\le2u\) making \(J=bBQ\) positive. All the indices already found divide \(J\).

Now suppose \(\|B\alpha\|<1/(3P)\). Write \(\operatorname{round}(B\alpha)/B=a/2^s\) in lowest terms using a real lift of \(\alpha\). For large \(h\), \(s\ge1\) by irrationality and \(a\) is odd. Choose any \(Q=P/p\). For every odd \(t\mid Q\), the point \(2^{s-1}t\alpha\) lies within \(1/6\) of \(1/2\) modulo 1, since \(2^s\le B\) and \(t\le P\). Thus \(J=2^{s-1}Q\) and all \(2^h\) indicated divisor indices are positive. In both branches, \(Q\mid J\), \(J\le 12u^2Q\), and \(Q/P_h\) is polynomially bounded above and below in \(h\), by the prime number theorem. This proves the lemma.

**From the circle to every budget.** Put \(Y=\sqrt{\log X/(2c_G)}\) for large \(X\), and choose the largest \(h\) with \(12u^2P\le Y\), where \(u,P\) correspond to \(h\). The ratio of successive bounds is polynomial in \(h\). The prime number theorem gives \(h\sim\log Y/\log\log Y\). The above \(J\le Y\) qualifies for the \(X\) budget, and its good divisor indices give distinct occupied denominators. This proves the lower asymptotic. The divisibility criterion in the preceding section gives at most \(\tau(J)\), while \(H_J\asymp_G J^2\) for a positive endpoint. Wigert’s bound yields the matching upper asymptotic.

### Gaps

For a twist of rank exceeding one, \(M_G\) only counts that line. It also restricts the multiplier to one term of its denominator sequence. Clearing unrelated denominators can produce much larger single integers.

### A positive proportion of divisor indices for one prescribed sequence

There is a stronger unconditional assertion for single-term multipliers whose endpoints may have either sign. Write \(Q=\prod_{3\le p\le u}p\), let \(h\) be the number of its prime factors, and set \(J=8Q\). There is an absolute \(c>0\) such that for every irrational \(\alpha\) satisfying \(\|\alpha\|\ge1/(3u)\), for all sufficiently large \(u\),
\[
 \#\{j\mid J:j\alpha\in I\bmod1\}\ge c\,\tau(J).
\]
Thus a fixed explicit sequence of indices works on every nontorsion line. The only angle-dependent requirement for a fixed line is the initial inequality. This strengthens the primorial-scale construction above by giving a fixed positive fraction of all index divisors.

First, whenever \(u\|\theta\|\ge1/3\), at least \(c_0 h\) of the odd primes \(p\le u\) satisfy \(\|p\theta\|\ge1/12\), with \(c_0>0\) absolute. To prove this, uniformly on these angles we have
\[
 \operatorname{Re}\sum_{n\le u}\Lambda(n)e^{2\pi i n\theta}\le(\tfrac12+o(1))u .
\]
Indeed use Dirichlet approximation to write \(\theta=a/q+\beta\) with coprime \(a,q\), \(q\le u/(\log u)^{20}\), and \(|\beta|\ll(\log u)^{20}/(qu)\), \(|\beta|\le q^{-2}\) with the usual integer floor in the Dirichlet cutoff. For \(q>(\log u)^{20}\) the Vinogradov–Vaughan bound is \(O((u/\sqrt q+u^{4/5}+\sqrt{uq})(\log u)^4)=o(u)\). For smaller \(q\), Siegel–Walfisz and partial summation give the main term \(u\,\mu(q)\varphi(q)^{-1}\int_0^1 e^{2\pi i u\beta x}\,dx\) with error \(o(u)\) uniform throughout those arcs. If \(q\ge3\), its real part is at most \(u/2\). For \(q=2\) it is \(-u\sin v/v\), \(v=2\pi u\beta\), bounded by \(u/\pi\) since \(\sin v/v\ge0\) for \(|v|\le\pi\). For \(q=1\), \(|v|\ge 2\pi/3\) by the hypothesis and its real part is at most \(3u/(2\pi)<u/2\). The prime powers of exponent at least two and the prime 2 contribute \(o(u)\). If \(\|p\theta\|<1/12\) its cosine is at least \(\sqrt3/2\). The cosine on the other primes is at least \(-1\). The prime number theorem now implies that the latter primes have log weight \(\gg u\), hence cardinality \(\gg u/\log u\). [Kumchev, *The distribution of prime numbers*, the linear major and minor arc estimates](https://tigerweb.towson.edu/akumchev/distributionofprimesnotes.pdf)

As \(\theta\) varies, the sets \(C(\theta)=\{p\mid Q:\|p\theta\|\ge1/12\}\) assume \(O(hu)\) different values. Membership changes only at the \(2p\) boundary angles for each prime, counting boundary values separately if necessary. Take a uniformly random divisor \(d_0\mid Q\), so its unused prime factors form an independent half-sample. For any fixed \(C\) of size at least \(c_0 h\), the probability that fewer than \(c_0h/4\) members of \(C\) are unused is \(\exp(-\Omega(h))\), by the binomial tail bound. A union bound gives the desired conclusion simultaneously for every one of the \(O(hu)\) sets for all but \(o(2^h)\) divisors. This removes the dependence between \(d_0\) and \(C(d_0\alpha)\).

The good-child lemma gives at least \(2^{h-1}\) divisors with \(\|d_0\alpha\|\ge1/(3u)\). For all but \(o(2^h)\) of these, at least \(c_0h/4\) unused primes give a child \(s=pd_0\) with \(\|s\alpha\|\ge1/12\). Each child has at most \(h\) parents, hence \(\gg2^h\) distinct odd divisors \(s\mid Q\) have this lower bound. For each, some power of two at most 8 sends \(s\alpha\) into \(I\), by the same first-crossing argument. The resulting divisors of \(J\) are distinct by their odd parts. Since \(\tau(J)=4\cdot 2^h\), this proves the result.

For each fixed irrational \(\alpha\), one can also require a positive endpoint at essentially the same index scale and retain a fixed fraction. For sufficiently large \(u\), \(\|8\alpha\|\ge1/(3Q)\). The nearest-integer argument with \(B=8\) gives a prime \(p\mid Q\) for which \(Q'=Q/p\) satisfies \(\|8Q'\alpha\|\ge1/(3u)\). The uniform prime estimate gives some odd prime \(r\le u\) with \(\|8rQ'\alpha\|\ge1/12\). Choose a power of two \(b\le8\) so that \(J'=8brQ'\) is positive. The preceding divisor-proportion proof applies to \(Q'\) after removing one prime, since this changes every count of available primes by at most one. Thus there are \(\gg2^{h-1}\) positive divisor indices of \(8Q'\), all of which divide \(J'\), while \(\tau(J')\le14\cdot 2^{h-1}\). In particular this gives a positive top of size at most \(64uQ\) at every sufficiently large cutoff.

## How efficiently can every pattern occur if the twist can vary?

### Takeaway

Let \(P_h\) be the product of the first \(h\) primes. Among all square-free \(d\), nontorsion \(G\in F_d(\mathbb Q)\), and multipliers \(m\), let \(N_h\) be the smallest \(dm^3\) for which \(h\) prescribed prime-divisibility tests on the denominators of positive points in \(\mathbb ZG\) realize all \(2^h\) subsets. Then

\[
 \log\log(2N_h)=2\log P_h+O(\log(2h)).
\]

The upper construction uses \(m=W_J\) with a positive endpoint and supplies every divisor of a square-free index \(J\) as a positive index. This refines the cost of the existing fixed-line shattering construction when the twist is allowed to vary. It gives a family of actual fully realized patterns.

### Cited findings

- The previous shattering construction on a fixed line gave \(2\log P_h+O_G(h)\) for the double logarithm and supplies the prime-index lower argument. The uniform lower positive bound on the normalized height of a nontorsion point follows from the project's all-sign numerator-height estimate. [Divisibility patterns and their cost](../../research_notes/Occupied%20denominators%20in%20Estimate%20B/Divisibility%20patterns%20and%20their%20cost.md) · [Numerator-height estimate](../The%20size%20of%20primes%20new%20on%20a%20rational%20line.md)
- On \(D(k)=k^3+(k+1)^3\), \(G_k=(k,k+1)\) has positive canonical height \(\log k+O(1)\) in the normalization \(3\widehat h\), and normalized real circle coordinate \(1/2+O(1/k)\), with absolute constants. [Consecutive-cube specialization](../consecutive-cubes-positive-maximum.md)

### Inferences

Take \(J\) equal to the product of the first \(h\) odd primes and let \(k\in[CJ,2CJ]\) for a sufficiently large absolute \(C\). A positive proportion of these \(k\) give square-free \(D(k)\). Indeed \(D(k)=(2k+1)(k^2+k+1)\), and any common prime of these factors divides 3. Restrict to \(k\equiv0\pmod3\), where \(3\nmid D(k)\), and \(2\nmid D(k)\) always. For \(p>3\) the polynomial has at most three roots modulo \(p^2\), all lifted from simple roots modulo \(p\). The proportion passing all conditions through any fixed \(z\) tends to a positive Euler product bounded below independently of \(z\). A prime \(p>z\) with \(p^2\mid D(k)\) is \(O(J)\), since each coprime factor has size \(O(J^2)\). The discarded count is \(O(J/z+\pi(C'J))\). Choosing \(z\) large gives the assertion. Distinct \(k\) give distinct square-free \(d=D(k)\).

For each such \(k\), every odd \(j\le J\) satisfies \(j\alpha_k\in I\), by the absolute bound on \(\alpha_k-1/2\). At multiplier \(m=W_J\), all \(j\mid J\) therefore supply positive points with denominators dividing \(m\). For each prime index \(p\mid J\), take one primitive rational prime divisor \(\ell_p\mid W_p\). The test \(\ell_p\mid W_j\) responds precisely to \(p\mid j\). The indices \(j\mid J\) realize all \(2^h\) tests, and their denominators are distinct. Quadraticity and the specialization height bound give \(\log(2dm^3)\ll J^2\log J\). As \(J=P_{h+1}/2\), this proves the upper bound.

For the lower bound, a physical prime test on one line has passing indices \(r_i\mathbb Z\). Missing just test \(i\) forces \(r_i\nmid\operatorname{lcm}_{j\ne i}r_j\). Thus each \(r_i\) has a different prime at which its valuation is strictly maximal. Every index passing all tests is divisible by their lcm, at least \(P_h\). If its positive multiple is \(jG\), positivity and the absolute height lower bound give \(\log(2dm^3)\gg j^2\gg P_h^2\), uniformly. This proves the lower estimate.

### Gaps

The resulting \(2^h\) is much smaller than each fixed positive power of \(\log N_h\) as \(h\to\infty\). The construction tests the local-obstruction approach to Estimate B and supplies no counterexample to Erdős 829.

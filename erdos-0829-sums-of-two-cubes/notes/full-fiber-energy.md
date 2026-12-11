# Sharp energy and doubling laws for full rank-one fibers

For a cube-free \(d>0\) and a rank-one curve \(F_d:U^3+V^3=dW^3\), fix a generator \(P\) of \(F_d(\mathbb Q)\). This group has no torsion at positive rank. Let \(S\subset\mathbb Z\) consist of indices \(j\) for which \(jP\) gives an ordered positive representation of \(n=dm^3\), or any subset of those indices. Let \(M=|S|\ge1\), \(E(S)=\#\{(a,b,c,e)\in S^4:a+b=c+e\}\), \(K=|S+S|/M\), \(m_+=\prod_{p\equiv1\pmod3}p^{v_p(m)}\), and \(L_+=1+\log(2m_+)/\log(2d)\). Then
\[
M^9\ll L_+\,E(S)^2,\qquad M^3+M^2K^3\ll L_+. \tag{1}
\]
The constants are absolute. On the fixed curve \(F_7\), complete fibers attain both bounds across the ranges described below. In particular a full fiber can have \(M\asymp(\log n)^{1/5}\), \(K\asymp M\), and \(E(S)\asymp M^2\).

## The common denominator and its second moment

The [rank-one denominator argument](arithmetic.md) gives the height scale \(H=\widehat h(\phi P)\gg\log(2d)\). If \(W_g\) is the reduced Fermat denominator of \(gP\), then \(\log W_g\le g^2H+O(\log(2d))\) for all \(g\ge1\). For \(gP\) on the positive arc the reverse inequality holds with the same error order. All constants are absolute.

For \(gP=(U:V:q)\) in primitive coordinates, let \(q_+\) denote the split-prime part of \(q=W_g\) and \(q_0=q/q_+\). If \(p\mid q\), then \(U,V\) are \(p\)-units. At \(p\equiv2\bmod3\), \(U^2-UV+V^2\) is a unit, so \(v_p(U+V)=v_p(d)+3v_p(q)\). At \(3\mid q\), \(U+V\) vanishes modulo three, and \((U+V)^2-3UV\) has valuation one. Thus \(v_3(U+V)=v_3(d)+3v_3(q)-1\). Even for \(p\mid d\) these formulas give \(q_0^3\mid3(U+V)\). The identity \(4dq^3=(U+V)((U+V)^2+3(U-V)^2)\) gives \(0<U+V\le(4d)^{1/3}q\), hence
\[
\log q_+\ge \tfrac23\log q-\tfrac19\log d-O(1).
\]

For each split prime-power level \(p^e\) appearing in this sequence of denominators, its occurrence indices are the multiples of its first index, by strong divisibility. Put \(w_g^+=\sum\log p\) over the split levels with first index \(g\), where the sum counts levels separately. Every proper divisor of \(g\) divides \(g/\ell\) for some prime \(\ell\mid g\). On the positive arc,
\[
w_g^+\ \ge\ \log (W_g)_+-\sum_{\ell\mid g,\ \ell\ {\rm prime}}\log W_{g/\ell}
\ \ge\ \left(\tfrac23-\sum_{\ell\mid g,\ \ell\ {\rm prime}}\ell^{-2}\right)g^2H
-O\big((1+\omega(g))\log(2d)\big).
\]
The total reciprocal-square sum over primes is at most \(1/4+\sum_{h\ge3,\ h\ {\rm odd}}h^{-2}=\pi^2/8-3/4<1/2\). Since \(\omega(g)\le\log_2g\) and \(H\gg\log(2d)\), every represented \(g\) beyond an absolute threshold has \(w_g^+\gg g^2H\). For distinct represented \(|j|\) these sets of levels are disjoint and each is supported in \(m_+\). Summing and allowing at most two signs per \(|j|\) gives \(\sum_{j\in S}j^2\ll L_+\). The bounded indices cost an absolute constant.

At least half the indices then have \(|j|\le T=C\sqrt{L_+/M}\) for a suitable absolute \(C\). They have at most \(4T+1\) distinct sums, so Cauchy–Schwarz gives \(E(S)\gg M^4/(1+T)\). All represented indices are nonzero, hence \(L_+\gg M\). This proves the first inequality of (1).

The sum of squares of \(M\) distinct nonzero integers is \(\gg M^3\). Apply the same observation to the \(MK\) distinct sums, allowing a possible zero. For \(M\ge2\), this gives
\[
(MK)^3\ll\sum_{z\in S+S}z^2
\le\sum_{a,b\in S}(a+b)^2
\le4M\sum_{a\in S}a^2\ll ML_+ .
\]
The singleton case follows directly. This gives the second inequality of (1).

## Realizing exact fibers on one curve

Use \(d=7\), origin \(O=(-1:1:0)\), and generator \(P=(2:-1:1)\). Inversion interchanges \(U,V\), and \(2P=(5:4:3)\). Every rational point of \(F_7\) is a multiple of \(P\). Its Fermat denominator depends only on \(|j|\). [Silverman, *Taxicabs and Sums of Two Cubes*](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf)

Given a nonempty finite index set \(A\subset\mathbb N\), set \(m_A=\operatorname{lcm}_{a\in A}W_a\). Then the complete positive fiber for \(7m_A^3\) consists of the \(jP\) with positive coordinates for which \(|j|\) divides some \(a\in A\). To prove the forward implication, take \(|j|>1\). The published primitive-divisor theorem supplies a prime \(p\mid W_{|j|}\) that divides no earlier \(W_i\). The set of indices \(i\) with \(p\mid W_{|i|}\), including zero, is a subgroup of \(\mathbb Z\), by the formal reduction kernel on the isogenous Weierstrass curve. It is therefore \(|j|\mathbb Z\). If \(W_{|j|}\mid m_A\), some \(W_a\) contains \(p\), forcing \(|j|\mid a\). The converse uses \(W_b\mid W_a\) when \(b\mid a\). The indices \(\pm1\) have mixed signs on this curve. In particular, when \(A\) consists of primes with positive points, the full fiber is exactly \(\pm A\). [Everest, Ingram and Stevens, published Theorem 1.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CC8969923369008EE487155720A6C2C7/S1461157000000024a.pdf/primitive-divisors-on-twists-of-fermats-cubic.pdf)

The real elliptic group is a circle, and the positive points form a set of positive arc length with finite boundary. The generator corresponds to an irrational rotation. Vinogradov's theorem on irrational rotations at prime arguments gives \(\asymp X/\log X\) primes \(p\in[X,2X]\) with \(pP\) positive. For \(k\) such primes, the denominators satisfy
\[
\log(7m_A^3)\asymp kX^2. \tag{2}
\]
The lower bound is the preceding split-prime second-moment estimate applied to those \(k\) represented indices. For the upper bound use \(\log W_p\ll p^2\) on this fixed curve and sum. In particular \(1+\log (m_A)_+\asymp\log(7m_A^3)\) here. This also holds in the interval and separated-prime constructions below by the same second-moment lower bounds. [Vinogradov, *Distribution of the fractional parts of a polynomial when the argument runs over primes*](https://www.mathnet.ru/eng/im3453)

## Sharpness for every energy exponent

Write \(A_0\) for the eligible primes in \([X,2X]\) and \(B=|A_0|\asymp X/\log X\). Theorem 1.1 of Green and Tao, specialized to one linear form \(F(t)=t\) with exponent four, gives
\[
\int_0^1\left|\sum_{p\le2X}e^{2\pi i p\theta}\right|^4d\theta
\ll X^3/(\log X)^4 .
\]
By orthogonality this is the additive energy of the primes up to \(2X\), hence an upper bound for \(E(A_0)\). [Green and Tao, *Restriction theory of the Selberg sieve*, Theorem 1.1](https://jtnb.centre-mersenne.org/item/JTNB_2006__18_1_147_0/)

Choose a uniformly random \(k\)-subset \(A\) of \(A_0\). A specified set of \(s\) distinct indices is included with probability at most \((k/B)^s\). Four-distinct additive quadruples therefore contribute \(O(k^4/X)\) to the expected energy. There are \(O(B^2)\) additive quadruples with exactly three distinct entries, since they arise from \(2a=b+c\) up to permutation. Their expected contribution is \(O(k^3/B)\). The one- and two-distinct terms contribute \(O(k+k^2)\). For some choice of the subset,
\[
E(A)\asymp k^2+k^4/X. \tag{3}
\]
The lower bound follows for every choice from the diagonal quadruples and Cauchy–Schwarz on its \(O(X)\) possible sums. On taking \(X\) to be a sufficiently large integer, the positive sums \([2X,4X]\), negative sums \([-4X,-2X]\), and differences \([-X,X]\) are disjoint. Thus \(E(\pm A)=2E(A)+4E(A)=6E(A)\).

For \(2\le\gamma<3\), set \(k=\lfloor X^{1/(4-\gamma)}\rfloor\). This is at most \(B\) for all sufficiently large \(X\) depending on \(\gamma\). The full fiber \(S=\pm A\) satisfies
\[
E(S)\asymp M^\gamma,\qquad \log n\asymp M^{\,9-2\gamma}.
\]
At \(\gamma=2\), Cauchy–Schwarz also gives \(K\asymp M\). At \(\gamma=3\), instead take \(A=\{1,\ldots,J\}\). The exact fiber is the set of positive indices in \([-J,J]\). Ordinary irrational-rotation equidistribution gives \(M\asymp J\). Its sumset has size \(O(J)\), whence \(E(S)\asymp J^3\), and \(\log n\asymp J^3\) follows by the second moment and height upper bound. This attains both endpoints of the first inequality in (1).

There is also an exact Sidon variant. Take an ordinary Sidon set \(B_X\subset[1,X]\) of size \(\gg\sqrt X\). For example, for a prime \(q\asymp\sqrt X\) with \(2q^2<X\) the integers \(2qj+(j^2\bmod q)\), \(0\le j<q\), have distinct unordered pair sums. Equality of two sums gives equality of their \(j\)-sums as integers, then equality of the sums of the squares modulo \(q\), determining the unordered pair of residues. Translating by one puts this set in \([1,X]\). Averaging the intersection of \(A_0\) with translates of \(B_X\) over its \(O(X)\) possible translation parameters gives a Sidon subset \(A\subset A_0\) with \(k\asymp\sqrt X/\log X\), after taking a subset of the intersection if needed. For the whole \(S=\pm A\),
\[
|S+S|=2k^2+1,\qquad E(S)=12k^2-6k.
\]
Indeed \(|A+A|=k(k+1)/2\), \(|A-A|=k(k-1)+1\), and \(E(A)=2k^2-k\). Equation (2) gives \(M\gg(\log n)^{1/5}/(\log\log n)^{4/5}\). [Erdős and Turán, original Sidon construction](https://doi.org/10.1112/jlms/s1-16.4.212)

For a finite instance, exact addition on \(F_7\) gives \(7P=(191114642:4309182809:2252725111)\) and \(11P=(130447457054816341116601:402771696684747198205318:212909948416834044152039)\). Their denominators are coprime, since any common prime would have an index dividing \(\gcd(7,11)=1\), and \(W_1=1\). Taking \(m=W_7W_{11}=479627587180316746380980957151329\) gives a complete positive fiber with indices \(\{-11,-7,7,11\}\), nine pair sums, and energy \(36\).

A finite example with every pair primitive uses \(n=15\,170\,835\,645\). Testing \(n-x^3\) against the list of positive cubes for \(1\le x\le2475=\lfloor n^{1/3}\rfloor\) gives exactly the three unordered pairs in the [CRT independence certificate](crt-lifts.md). Their points are independent, so the complete six-point set has 19 pair sums and energy 90, by counting sums of signed basis vectors.

## Sharpness for the doubling constant, including fibers of maximal energy

For every sufficiently large \(J\) and every \(1\le k\le J\), one can produce a full positive fiber satisfying
\[
M\asymp J,\qquad K\asymp k,\qquad E(S)\asymp M^3,\qquad
\log n\asymp J^3+J^2k^3 . \tag{4}
\]
The constants in these comparisons are independent of \(J,k\).

Take all indices \(1,\ldots,J\) and adjoin \(t\asymp k\) positive prime indices from \([10kJ,20kJ]\) with pairwise gaps exceeding \(3J\). Such a selection exists uniformly. For \(X=10kJ\), prime equidistribution gives \(\gg X/\log X\) eligible indices, uniformly for \(X\) sufficiently large. Brun–Titchmarsh at modulus one bounds the primes in every interval of length \(6J+2\) by \(O(J/\log J)\). A greedy choice therefore permits \(\gg k\log J/\log(kJ)\gg k\) separated primes. Use a subset of comparable size and at most \(k\) points, with at least one when \(k\) is bounded. [Montgomery and Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)

The divisor characterization makes the full fiber the union of a set \(S_0\subset[-J,J]\), with \(|S_0|\asymp J\), and the signs of these \(t\) extra primes. The translates \(p+S_0\) by different selected positive primes are disjoint, so \(|S+S|\gg tJ\). On the upper side, the two-core sums occupy \(O(J)\) positions, core-with-extra sums give \(O(Jt)\), and extra-with-extra sums give \(O(t^2)\). Thus \(K\asymp k\). The core contributes \(\gg J^3\) energy by Cauchy–Schwarz, and the whole fiber has the trivial upper bound \(M^3\). The denominator second moment gives \(\log n\gg J^3+k(kJ)^2\), by using the positive core and the extra primes. Summing the height upper bound over \(1,\ldots,J\) and the extra indices gives the opposite inequality. This proves (4).

In particular, full rank-one fibers attaining \(M\asymp(\log n)^{1/3}\) can have \(K\asymp M^{1/3}\). Full fibers with a linear-size doubling constant can have either minimal-order or maximal-order energy at \(M\asymp(\log n)^{1/5}\). In the construction with \(k\) distinct prime indices the \(W_p\) are pairwise coprime because \(W_1=1\), and each exceeds one by the primitive-divisor theorem. Hence all its representations are imprimitive for \(k\ge2\). The fixed-curve height bound gives \(\log W_p=O(X^2)=O(\log m/k)\). These examples leave open a structural implication restricted to prescribed exact denominators or to fibers larger than every fixed power of \(\log n\).

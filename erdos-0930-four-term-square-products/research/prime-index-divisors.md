# Four divisors at a prime-power Pell index

Write \(H(n)=n^2+3n+1\), let \(T_s\) be the Chebyshev polynomial of the first kind, and suppose
\[
             H(o)=T_s(v),\qquad v\ge2,\quad o\ge1,\quad s=p^a,
             \qquad p\ge5\ \text{prime},\ a\ge1.
\]
This includes the independent-prime branch of the four-block question, where \(v=V_j\) and \((3+\sqrt8)^j=U_j+V_j\sqrt8\). For a general odd index \(r\) divisible by \(p^a\), one may first take \(v=T_{r/p^a}(t)\) by composition. The additional condition \(v=V_j\) in the last section applies at the original base.

The earlier divisor test gives the residue condition modulo \(8p\). The extra factor of 3 yields modulus \(24p\), and comparison of the four individual divisors with the balancing equation gives the limit restriction (5). [Earlier divisor test](prime-power-divisors.md) · [Counting all integer bases at prime-power indices](prime-power-anchor-count.md)

## A finite list of candidate exponent primes

Set \(A_i=\gcd(o+i,v-1)\) for \(i=0,3\) and \(A_i=\gcd(o+i,v+1)\) for \(i=1,2\). Then
\[
 A_0A_3=v-1,\qquad A_1A_2=v+1,\qquad o+i=A_i b_i^2,\qquad
                      A_i\equiv o+i\pmod {24p}.                 \tag{1}
\]
Thus, for a given \(v\), list the positive divisors \(A_0\mid v-1\) and \(A_1\mid v+1\), filling in the other two entries by division. For at least one resulting tuple \(24p\) divides
\[
     G=\gcd(A_1-A_0-1,\ A_2-A_0-2,\ A_3-A_0-3).                \tag{2}
\]
Even one factorization suffices to give a short list. An admissible \(p\) divides \(|(v+1)/d-d-1|\) for some \(d\mid v+1\). It also divides \(|(v-1)/e-e-3|\) for some \(e\mid v-1\). A zero in either list implies \(v=H(k)\) for an integer \(k\ge1\), or \(v=1\) in the inner case. If \(v=H(k)\) then \(H(k)\) and \(H(o)=T_s(H(k))\) belong to the same Pell sequence and their indices have the same parity. They are disjoint starts: \(T_s(H(k))\ge T_3(H(k))>H(k+3)\) for \(k\ge1\). The classification of pairs of the same index parity rules this out. Consequently the number of candidates for \(p\) is \(O(\min(\tau(v-1),\tau(v+1))\log(2v))=v^{o(1)}\). Here \(\tau\) counts positive divisors. This counts exponent primes before searching over \(a\). [Same-parity classification](odd-pairs.md) · [Even indices, Luca and Walsh, proof of Theorem 1.1](https://hrcak.srce.hr/file/27924#page=3)

**Proof of (1).** In the Laurent polynomial ring put \(2v=z+z^{-1}\). The integer polynomials
\[
 C_- = z^{-(s-1)/2}\frac{z^s-1}{z-1},\qquad
 C_+ = z^{-(s-1)/2}\frac{z^s+1}{z+1}
\]
are invariant under \(z\mapsto z^{-1}\), hence are integral polynomials in \(2v\). At integral \(v\) their values are odd, since all nonconstant paired terms \(z^k+z^{-k}=2T_k(v)\) are even. The half-angle identities give
\[
 o(o+3)=(v-1)C_-^2,\qquad (o+1)(o+2)=(v+1)C_+^2.
\]
For an odd prime \(\ell\ne p\) dividing either \(C\), reduce the Laurent expressions at a root of \(z^2-2vz+1\) over \(\mathbb F_{\ell^2}\). At \(z=\pm1\) the two sums have absolute values \(1,s\), both nonzero. Otherwise \(z^{2s}=1\), \(z^2\ne1\), and its order is divisible by \(p\). Frobenius sends \(z\) to \(z\) or \(z^{-1}\), so \(\ell\equiv\pm1\bmod p\). In particular \(3\) divides neither \(C\). At \(\ell=p\), the identities \((z\pm1)^s=z^s\pm1\) in characteristic \(p\) give \(p\mid C_-\) only at \(v\equiv1\bmod p\), and \(p\mid C_+\) only at \(v\equiv-1\bmod p\).

The inner factors are coprime. The outer factors can share only 3, whose combined valuation comes entirely from \(v-1\). At any unshared prime the gcd in the definition of \(A_i\) takes the entire valuation of \(v\pm1\) on the appropriate side. At 3 each outer factor contributes its individual valuation. This proves the two product identities and the individual square assertions. Each \(b_i\) is coprime to 6, so \(b_i^2\equiv1\bmod24\). If \(p\nmid b_i\), every prime of \(b_i\) is \(\pm1\bmod p\), so \(b_i^2\equiv1\bmod p\). If \(p\mid b_i\), then \(p\mid A_i\) by the valuation just checked. This proves the congruence also at \(p\).

For example, \(V_{11}=46611179\). Among primes at least 41 the tuple test leaves exactly \(53,9161\). Modulo \(23\), each exponent fixes \(V_{11}\) under the Chebyshev map and \(4V_{11}+5\) is a quadratic nonresidue, so all their positive powers fail. For \(V_{13}=1583407981\) the two survivors are \(157,431\), excluded at \(59,31\) respectively by the same fixed-residue check. These examples illustrate the test inside an already excluded numerical range. [Reproducible divisor and residue checks](prime-index-divisors.py)

## What happens when the exponent prime is large?

Suppose first that \(A_i-i=A_k-k=b\) for distinct positions. Equality within either matched pair would give \(v=H(b)\), already excluded, so the two positions belong to different pairs and \(\gcd(A_i,A_k)\le |i-k|\le2\). For any single position \(i\), the difference \(v-H(A_i-i)\) equals \(A_i\) times the difference between its partner and its expected shift. That difference is a multiple of \(24p\) by (1). Thus \(v-H(b)\ne0\) is a multiple of \(24p\,\operatorname{lcm}(A_i,A_k)\). Since \(b\ge-2\), \(|H(b)|\le4A_i A_k+2\), whence \(A_iA_k\ll v/p\). The two-term squarefree estimate at the odd block gives, with effective absolute constants,
\[
            p\,s^2\ll v\log^4(2v).                              \tag{3}
\]
Indeed the squarefree part of \((o+i)(o+k)\) is at most \(A_i A_k\), and the first logarithmic-form estimate for \(s\) requires only the equation \(H(o)=T_s(v)\). [Two-term estimate, first logarithmic form](term-square-classes.md)

In the remaining case the four shifts \(A_i-i\) are distinct multiples of \(24p\) apart. Sort the four positive integers themselves as \(X<Y<Z<W\). The gaps are at least \(24p-3\). The products \(v-1,v+1\) must then be \(XW,YZ\) in some order: the other pairings have product differences greater than two. Hence
\[
            v+1\ge (24p-2)(48p-5).                              \tag{4}
\]
Together (3) and (4) yield \(p\le (1/(24\sqrt2)+o(1))\sqrt v\) for possible marks as \(v\) grows. Bound (3) applies to every aligned pair irrespective of the sizes of its entries.

## Factorizations at balancing numbers

Suppose now \(v=V_j\). The following consequence includes an unrestricted prime \(p\) and an unrestricted positive exponent \(a\). For each fixed \(\delta>0\), along any sequence of marks with \(j\to\infty\) and \(p\ge\delta\sqrt v\),
\[
      \operatorname{dist}\left(\frac{v}{(24p)^2},
                               \{2,3,4,\ldots\}\right)\longrightarrow0.       \tag{5}
\]
In particular the only positive accumulation points of \(p/\sqrt v\) permitted by this argument are \(1/(24\sqrt N)\) with \(N\) an integer at least 2.

To see why only these constants occur, define the positive common gcd \(g\) of \(A_1-A_0-1,\ A_2-A_0-2,\ A_0-A_1-A_2+A_3\). It equals the gcd in (2). Write these three differences respectively as \(gx,gy,gz\), with \(\gcd(x,y,z)=1\). By (1), \(24p\mid g\). The determinant \(A_0A_3-A_1A_2=-2\) gives
\[
 zA_0=gxy+2x+y,\qquad
 zA_3=g(x+z)(y+z)+2x+y+3z.
\]
Here \(z=0\) would force \((1+gx)(2+gy)=2\). The congruences modulo \(g\ge120\) then force \(x=y=0\) and all four entries consecutive, already excluded. For any fixed primitive triple with \(xy(x+z)(y+z)\ne0\), put
\[
 Q(L)=(Lxy+2x+y)\bigl(L(x+z)(y+z)+2x+y+3z\bigr)+z^2.
\]
The balancing equation becomes the integral quartic
\[
                    (z^2U_j)^2=8Q(g)^2+z^4.                    \tag{6}
\]
Its four roots are distinct. The critical value of the real quadratic \(Q\) is real, whereas a root would satisfy \(Q=\pm iz^2/\sqrt8\). The effective integral-point theorem for a squarefree quartic now bounds \(j\) for each such triple. Indeed the polynomial coefficients are \(O(M^8)\) for \(M=\max(2,|x|,|y|,|z|)\), and Theorem 2.2 gives \(j\ll M^{102400}\) with an effective absolute constant, since \(\log U_j\asymp j\). If \(xy=0\), the first identity for \(zA_0\) bounds \(A_0\) by \(3M\), and its shift coincides with one of the two inner shifts. If \((x+z)(y+z)=0\), the second identity bounds \(A_3\) by \(6M\) and gives a coincident inner shift. Both factors of that cross-pair are then \(O(M)\), and the two-term bound for \(j+s\) gives \(j+s\ll M\log^2(2M)\). Thus every fixed primitive triple permits only finitely many balancing indices, with an effective upper bound even in the degenerate cases. [Bérczes, Evertse and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4) · [Two-term estimate for the balancing index](term-square-classes.md)

For \(p\ge\delta\sqrt v\) and large \(j\), (3) precludes coincident shifts since \(s\ge p\). In the sorted tuple, \(Y,Z\) are \(O_\delta(p)\) because \(YZ\le v+1\) and \(Y\ge 24p-2\). If \(X\ge\epsilon p\) on an infinite subsequence, then \(W\le(v+1)/X=O_{\delta,\epsilon}(p)\). Since \(g\ge24p\), only finitely many primitive triples could then occur, contradicting (6). Thus \(X/p\to0\). If the positions of \(X,Y,Z\) are \(i,k,l\), their shift differences give \(Y=X+(k-i)+24p\,u\), \(Z=X+(l-i)+24p\,w\) with bounded positive integers \(u<w\). Their product equals \(v\pm1\), proving (5). The effective bound following (6) even gives \(W/p\gg_\delta j^{1/102400}\), whence the distance in (5) is \(O_\delta(j^{-1/102400})\).

In fact the approximation approaches its integer from above. The outer two sorted entries \(X,W\) are paired, so \(X,Y\) belong to different factor pairs. The estimate for the two odd-block terms at their positions gives \(p\le s\ll\sqrt{XY}\log^2(2v)\). Since \(Y\ll_\delta p\), this gives \(X/p\gg_\delta j^{-4}\). In particular \(X\to\infty\). Expanding \(YZ\) in the preceding paragraph now gives, for all sufficiently large such \(j\), an integer \(N=uw\ge2\) with
\[
      j^{-4}\ll_\delta \frac{v}{(24p)^2}-N
                    \ll_\delta j^{-1/102400}.
\]

Both indices can still grow with \(p=o(\sqrt{V_j})\). The factorization test also permits some individual primes, as the two examples show before the final residue check. Neither mechanism establishes global uniqueness.

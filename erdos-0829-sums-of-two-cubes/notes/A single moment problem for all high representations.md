# A single moment problem for all high representations

A common multiplier can select unusual points. There is a way to detect even the worst multiplier by averaging, because every multiple preserves all its representations. The result below gives one explicit sequence of positive sums with no multiplier parameter. Bounding the growth of this sequence would control every large-height fiber, with no assumption on primitive divisors or ranks.

For cube-free \(d>0\), let \(\mathcal P_d\) be the unordered positive rational points on \(F_d:x^3+y^3=d\) with reduced denominator \(q(P)>(2d)^8\). The exponent eight is a fixed choice for the estimates below. Let \(V_d(m)=\#\{P\in\mathcal P_d:q(P)\mid m\}\) and \(V(m)=\sup_d V_d(m)\). For an ordinary integer \(m\) the supremum is finite, since a contributing core has \((2d)^8<m\). For \(k\ge1\) form the ordered sum
\[
 \mathcal T_k=\sum_{d\ {\rm cube\text{-}free}}
 \ \sum_{\substack{P_1,\ldots,P_k\in\mathcal P_d\\ P_i\ \mathrm{distinct}}}
       \frac{1}{\operatorname{lcm}(q(P_1),\ldots,q(P_k))}.              \tag{1}
\]
Every one of these sums is finite unconditionally. The following two assertions are equivalent.

1. There exist absolute \(C,A\) such that \(V(m)\le C(1+\log m)^A\) for every integer \(m\ge1\).
2. There exist absolute \(C',B\) such that \(\mathcal T_k^{1/k}\le C'(1+k)^B\) for all integers \(k\ge1\).

In the forward direction one can take \(B=2A\). In the reverse direction the exponent \(\max(1,B)\) suffices. Under ordinary rational Vojta on the fixed fourfold used in this project, either assertion is equivalent to the full Erdős bound. Indeed all positive points omitted from \(\mathcal P_d\) number \(O(1)\) on each twist under that conjecture. A core with any retained point dividing \(m\) satisfies \(\log(2d)<(\log m)/8\). Swapping coordinates and the axial pairs cost only absolute factors. [Small-height fourfold theorem](high-rank.md#what-does-ordinary-vojta-imply-on-this-family)

There is also an **unconditional equivalence for the full problem**. In (1) include points of every denominator and give each core weight \(d^{-2}\). The proof in the last section retains the same exponents in both directions.

## A bound simultaneous in all twists

For \(y\ge1\) write \(N_d(y)=\#\{P\in\mathcal P_d:\log q(P)\le y\}\). Unconditionally, with absolute constants,
\[
 N_d(y)\le \exp\bigl(Cy/\log(2+y)\bigr),\qquad
                       \sum_d N_d(y)\le C_0 e^{y/4}.                  \tag{2}
\]
Put \(t=\log(2d)\). If \(N_d(y)>0\) then \(t<y/8\). Positivity gives \(H(P)\le y+t/3+C\), distinct points on a positive-rank twist are separated by \(\gg\sqrt t\) in the canonical-height norm, and descent gives \(r\le2\omega(d)+2\ll t/\log(2+t)\). The last inequality follows also for small \(d\) after increasing the constant, since the product of \(j\) distinct primes is at least \(j!\). Ball packing gives \(\log\max(1,N_d(y))\ll t\log(2+y/t)/\log(2+t)\). For \(t\ge\sqrt y\), use \(t\log(2+y/t)\ll y\) and \(\log(2+t)\gg\log(2+y)\). For smaller \(t\), the upper bound \(O(\sqrt y\log(2+y))\) suffices. Rank-zero groups have absolutely bounded torsion. There are at most \(e^{y/8}\) contributing cores. This proves the second inequality of (2) for large \(y\), and a larger absolute constant covers the rest. [Height, spacing, and descent bounds](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

Choose a random profinite integer \(M\), meaning that the valuations at distinct primes are independent with \(\Pr(v_p(M)\ge a)=p^{-a}\). Then \(\Pr(q\mid M)=1/q\). Write \(Q(M)\) for the largest denominator of any retained point on any twist dividing \(M\), using 1 for an empty collection. By summing (2) in intervals \(j<\log q\le j+1\),
\[
                 \Pr(\log Q(M)>y)\ll e^{-3y/4}.                       \tag{3}
\]
In particular only finitely many retained points across **all twists together** divide \(M\) almost surely. For their total number \(Z(M)=\sum_d V_d(M)\), Minkowski's inequality gives \(\|Z\|_2\le\sum_{d,P}q(P)^{-1/2}<\infty\), again by (2). This uses the fixed cutoff in the definition of \(\mathcal P_d\).

There are absolute \(c,C_1>0\) such that for every \(z\ge2\)
\[
       \Pr(V(M)>z)\le C_1\exp\{-c\log(2+z)\log\log(8+z)\}.            \tag{4}
\]
Take \(y=c'\log(2+z)\log\log(8+z)\) with a sufficiently small absolute \(c'>0\). On \(\log Q\le y\), the first inequality of (2) bounds the count on *every* twist by \(z\) for large \(z\). Apply (3) and enlarge the constant for bounded \(z\). Both (3) and (4) also hold for a uniformly chosen ordinary \(m\le X\), simultaneously for every \(X\ge1\), since the upper bound for the probability of any one divisibility event is still \(1/q\). The profinite law for \(V\) gives its ordinary limiting frequencies as well. Truncation at \(Q\le e^y\) can be implemented by counting just the finitely many retained points of denominator at most \(e^y\), a periodic function of \(m\), and (3) bounds the discrepancy. In particular, under the fourfold conjecture, for every \(\delta>0\) there is \(K_\delta\) such that a proportion at least \(1-\delta\) of the multipliers in every initial interval satisfies \(R(dm^3)\le K_\delta\) for **every cube-free \(d\) simultaneously**.

## Recovering a worst multiplier from the moments

Every ordered tuple in one fiber at \(m\) contributes at least \(1/m\) to (1). Hence for \(h=V_d(m)\ge2k\),
\[
                       (h/2)^k\le(h)_k\le m\mathcal T_k,               \tag{5}
\]
where \((h)_k=h(h-1)\cdots(h-k+1)\). Take \(k=\lceil\log(2m)\rceil\), and bound \(h<2k\) directly. This proves the reverse direction with explicit exponent. Formula (4) gives all fixed moments of \(V\) even without a pointwise hypothesis. Moreover Tonelli's theorem gives exactly \(\mathcal T_k=\mathbb E\sum_d(V_d(M))_k\le\mathbb E[Z(M)V(M)^k]\), with the falling factorial zero for \(V_d<k\). Cauchy–Schwarz and \(\|Z\|_2<\infty\) now prove the unconditional finiteness claimed above.

## Why a pointwise bound also implies polynomial moment growth

For \(y\ge2\) put \(S_y=\prod_{p\le e^y}p^{v_p(M)}\), an ordinary positive integer almost surely. Independence gives
\[
        \mathbb E S_y^{1/(2y)}=
        \prod_{p\le e^y}\frac{1-p^{-1}}{1-p^{-1+1/(2y)}}\ll1.
\]
Indeed the log of the product is \(O(\sum_{p\le e^y}(p^{1/(2y)}-1)/p)\), which is \(O(y^{-1}\sum_{p\le e^y}\log p/p)=O(1)\) by the elementary Chebyshev estimate. Markov gives \(\Pr(\log S_y>2y^2)\ll e^{-y}\). On \(\log Q(M)\le y\), every realized denominator divides \(S_y\), so \(V(M)=V(S_y)\).

Assume assertion 1. Outside a set of probability \(O(e^{-3y/4})\) it follows that \(V(M)\ll(1+y)^{2A}\). Integrating this tail gives \(\|V\|_{2k}\ll(1+k)^{2A}\), by the gamma integral (or direct summation over integer \(y\)). Therefore \(\mathcal T_k\le\|Z\|_2\|V\|_{2k}^{k}\), proving assertion 2. The unconditional estimate (4) establishes finite moments at every fixed order. Polynomial growth as the order tends to infinity is the unresolved step. The scale \(k\) comparable to \(\log m\) in (5) is why mere finiteness cannot settle a worst-case multiplier.

## Including small points without Vojta

Let \(\mathcal P_d^{\rm all}\) consist of all unordered positive points on \(F_d\). Define
\[
 \mathcal S_k=\sum_{d\ {\rm cube\text{-}free}}\frac1{d^2}
     \sum_{\substack{P_1,\dots,P_k\in\mathcal P_d^{\rm all}\\P_i\ {\rm distinct}}}
              \frac1{\operatorname{lcm}(q(P_1),\ldots,q(P_k))}.        \tag{6}
\]
The full Erdős bound for every \(n\) is equivalent to polynomial growth of \(\mathcal S_k^{1/k}\) in \(k\). No conjecture is required for this equivalence or for convergence at each fixed \(k\).

Independently of \(M\), choose a cube-free random core \(D\) with \(\Pr(D=d)=c_*d^{-2}\), where the normalizing constant is positive. Put \(U= \#\{P\in\mathcal P_D^{\rm all}:q(P)\mid M\}\). By Tonelli, \(c_*\mathcal S_k=\mathbb E (U)_k\). For \(y\ge2\), except on an event of probability \(O(e^{-y/8})\), one has \(\log(2D)\le y/8\) and the global maximum \(Q(M)\) for the retained high points satisfies \(\log Q(M)\le y\). The first bound follows from the tail of \(\sum_d d^{-2}\), and the second is (3). On this event even the points omitted by the original cutoff have \(q\le(2D)^8\le e^y\). Thus every point counted by \(U\) has \(q\le e^y\). The ball-packing proof of (2), now with the given bound \(\log(2D)\le y/8\), counts all such positive points by \(\exp(Cy/\log(2+y))\). This gives the tail (4) for \(U\) with changed constants, so all the sums in (6) converge.

Suppose the Erdős bound holds with exponent \(A\). On the same event \(U=U_D(S_y)\); outside a further exceptional set of probability \(O(e^{-y})\) one has \(\log S_y\le2y^2\). The asserted pointwise bound at \(D S_y^3\) gives \(U\ll(1+y)^{2A}\). Integration yields \(\mathcal S_k^{1/k}\ll(1+k)^{2A}\).

Conversely take any \(n=dm^3\) with \(h\) unordered positive representations. If \(h\ge2k\), all their ordered tuples of \(k\) distinct points have least common denominator at most \(m\), giving \((h/2)^k\le d^2m\,\mathcal S_k\). Choose \(k=\lceil\log(2d^2m)\rceil\ll\log(2n)\); in the other case \(h<2k\) already. Hence \(\mathcal S_k^{1/k}\ll(1+k)^B\) would give the Erdős bound with exponent \(\max(1,B)\), including the axial solutions. For each individual denominator tuple, the factor in (6) uses only its least common multiple. An estimate on the growth of these explicit sums remains open.

## How often the worst count occurs on one twist

Let \(U_d(m)\) count all unordered positive points whose denominators divide \(m\). Everything in the next two inequalities also holds when \(U_d\) counts **distinct canonical heights**. Define the cost of seeing at least \(k\) by
\[
        B_d(k)=\min\{\log m:U_d(m)\ge k,\ m\text{ a positive integer}\},
\]
with the minimum of the empty set equal to infinity. For a Haar-random profinite multiplier \(M\) and \(r=\operatorname{rank} F_d(\mathbb Q)\),
\[
 e^{-B_d(k)}\ \le\ \Pr(U_d(M)\ge k)\
       \le C(r+2)\exp\!\left(-\frac{B_d(k)}{2(r+2)}\right)
       \qquad\bigl(B_d(k)\ge C_0(r+2)^4\bigr).                        \tag{7}
\]
The lower bound holds for all \(k\). The upper bound holds uniformly also for an ordinary multiplier sampled uniformly from \(1,\ldots,X\). Both constants are absolute. In particular at fixed rank the logarithmic probability cost is comparable to the cost of the smallest integer attaining the count, even for an isolated extremal multiplier.

To prove this, the height spacing and the ball packing used in (2) give at most \(C_1^{r+1}(1+y)^{r/2}\) positive points on one twist with \(\log q\le y\), now including every small point. Indeed the radius over the minimum spacing is \(O(\sqrt{1+y/\log(2d)})\). The prime factors of these denominators therefore come from a pool \(S_d(y)\) with
\[
             |S_d(y)|\le C_2^{r+1}(1+y)^{1+r/2}.
\]
Let \(\mathcal L_d\) be the set of least common multiples of finite collections of these points' denominators, allowing collections from all heights. If the event in (7) holds then some \(\ell\in\mathcal L_d\) with \(\log\ell\ge B_d(k)\) divides \(M\), by choosing \(k\) witnesses. Conversely a single minimizing multiplier divides \(M\) with probability \(e^{-B_d(k)}\). This argument works for distinct heights by taking one witness at each height.

For a fixed integer \(j\ge0\), every prime of \(\ell\in\mathcal L_d\) with \(j\le\log\ell<j+1\) lies in \(S_d(j+1)\). Put \(\delta=1/(r+2)\). Summing a geometric series over arbitrary prime exponents bounds the sum of \(1/\ell\) in this interval by
\[
 e^{-\delta j}\prod_{p\in S_d(j+1)}(1-p^{-1+\delta})^{-1}
       \le \exp\bigl(-\delta j+C(r+2)\sqrt{j+2}\bigr).
\]
Indeed for \(0<\delta\le1/2\) the logarithm of the product is at most \(C\sum_{i=2}^{|S_d(j+1)|+1}i^{-1+\delta}\le C(|S_d(j+1)|+1)^\delta/\delta\). The exponent of \(1+y\) in the pool size becomes exactly \(1/2\). Above \(C_0(r+2)^4\) the negative term absorbs twice the positive term after choosing \(C_0\) sufficiently large. Summing the resulting geometric tail from \(\lfloor B_d(k)\rfloor\) proves (7). The same union bound works for uniform ordinary multipliers since \(\lfloor X/\ell\rfloor/X\le1/\ell\).

For point counts, the already established fixed-twist bounds and the construction clearing a box of multiples now give explicit distributions. On every rank-one twist, \(B_d(k)\asymp_d k^3\) and
\[
             \exp(-C_d k^3)\le\Pr(U_d(M)\ge k)\le \exp(-c_d k^3)
\]
for all large \(k\). On every rank-two twist, \(c_d k^2/\log^2(2k)\le B_d(k)\le C_d k^2\), so
\[
       \exp(-C_d k^2)\le\Pr(U_d(M)\ge k)
                   \le\exp(-c_d k^2/\log^2(2k)).
\]
For the cost upper bounds take a box of side a suitable constant times \(k^{1/r}\) in a basis. Real equidistribution gives at least \(k\) positive unordered points there for every sufficiently large \(k\), and clearing all denominators costs \(O_d(k^{1+2/r})\) in logarithm. For the cost lower bounds invert the rank-one and rank-two pointwise bounds. At rank one the same conclusions hold for distinct heights since \(H(jG)=j^2H(G)\) and we count sign pairs once. [Fixed-rank upper bounds and box construction](geometry.md) · [Sharp rank-one law](../reports/Counting%20sums%20of%20two%20cubes.md#sharp-energy-laws-and-exact-fibers-at-rank-one)

## A moment test preserving the exact logarithmic exponent in all ranks

There is also a simpler variant of (6) when preserving the exponent is the priority. Allow repetitions in its ordered point tuples and square their least common denominator in the weight. For \(k\ge1\) put
\[
 \mathcal M_k=\sum_{d\ {\rm cube\text{-}free}}\frac1{d^2}
       \sum_{P_1,\ldots,P_k\in\mathcal P_d^{\rm all}}
       \frac1{\operatorname{lcm}(q(P_1),\ldots,q(P_k))^2}.
\]
For **every** \(A\ge0\), with precisely the same exponent on both sides,
\[
 R(n)\ll(1+\log n)^A\ \text{for all }n
       \quad\Longleftrightarrow\quad
             \mathcal M_k^{1/k}\ll(1+k)^A\ \text{for all }k.           \tag{8}
\]
Take the gcd \(G\) of two independent Haar-random profinite integers. Its prime valuations are independent and \(\Pr(\ell\mid G)=\ell^{-2}\). It is a finite positive integer almost surely and \(\Pr(G=m)=m^{-2}/\zeta(2)\), by the Euler product. For the independently sampled core \(D\) with law proportional to \(d^{-2}\), Tonelli gives \(c_*\mathcal M_k=\mathbb E[U_D(G)^k]\). The random variable \(\log(2DG^3)\) has an exponential tail, for instance by its moment at \(1/6\), since both defining series converge. A pointwise bound with exponent \(A\) therefore gives \(\mathcal M_k^{1/k}\ll_A(1+k)^A\). Conversely every one of the \(h^k\) ordered tuples at \(h=U_d(m)\) contributes at least \(1/(d^2m^2)\). Taking \(k=\lceil\log(2d^2m^2)\rceil\) gives \(h\le e\,\mathcal M_k^{1/k}\), including when \(h<k\). Swaps and the axial solutions again cost absolute factors. Finiteness at each fixed \(k\) follows already from the critical moments (6), by expanding the ordinary power in falling factorials and using \(\ell^{-2}\le\ell^{-1}\).

Thus an estimate such as \(\mathcal M_k^{1/k}\ll k^{1/2}\) would transfer with exponent \(1/2\), and the same argument with \(\mathbb E[\#\{\text{distinct heights at }DG^3\}^k]\) preserves any exponent for heights alone. The square weight gives this exact transfer. Establishing polynomial moment growth in unrestricted rank still requires arithmetic control of the tuples.

# Higher-rank primitive denominator primes

Write \(n=dm^3\) with \(d>0\) cube-free. On \(F_d:x^3+y^3=d\), write \(q(P)\) for the reduced common denominator and \(H(P)\) for the canonical height of \((-xy,x^3)\) on \(Y^2-dY=X^3\). A prime witnesses \(P\) in a subgroup if it divides \(q(P)\) and no nonzero point of smaller height in the subgroup has that prime in its denominator. Interchanging the summands negates the point. A positive point represents \(n\) precisely when \(q(P)\mid m\). [Height and denominator formulas](geometry.md) · [Stange's question, slide 48](https://math.colorado.edu/~kstange/talks/ICMSTalk-corrected.pdf#page=119)

On every fixed twist of rank \(r>0\), almost every positive point with \(Y\le H(P)\le2Y\) has a prime \(p>Y^{r/2}\) absent from **all rational-point denominators** at heights at most \(Y^{r/(r+2)}\). This is unconditional. Exact minimum-height witnesses hold in the specialization ranges of Theorem 1. [Full-group estimate and proof](#how-often-can-much-shorter-points-account-for-the-whole-denominator)

## A primitive prime in a growing range of section heights

Fix a nonconstant cube-free \(D\in\mathbb Z[t]\) with positive leading coefficient and positive rational section rank \(r\). Fix a basis of the sections of \(F_D\). For positive integer \(T\), write \(D(T)=d_T h_T^3>0\) with \(d_T\) cube-free. Divide both specialized coordinates by \(h_T\), and denote by \(P_v(T)\) the resulting point on \(F_{d_T}\) for the coefficient vector \(v\in\mathbb Z^r\). Write \(\Gamma_T\) for the resulting subgroup. Use Euclidean coefficient length.

**Theorem 1.** There are \(B_0,C,\epsilon>0\) depending only on the fixed family and basis. For all sufficiently large integers \(T\) and
\[
             B_0\le \|v\|\le(\log\log T)^\epsilon ,
\]
there is a prime \(p\nmid 3D(T)\) occurring to **odd** order in \(q(P_v(T))\). The only points of \(\Gamma_T\) of height at most \(H(P_v(T))\) with denominator divisible by \(p\) are \(P_v(T)\) and its negative.

On \(X\le T\le 2X\), apart from \(X^{o(1)}\) exceptional integers, the same assertion about a witnessing prime holds simultaneously for
\[
             B_0\le \|v\|\le(\log X)^\epsilon .
\]
The second assertion concerns ordinary prime divisibility. At **every** sufficiently large \(T\) in this larger range, each such unsigned vector has a prime-power level dividing its denominator and absent from all other points of at most its height, up to sign.

Consequently at one \(n=d_Tm^3\) the indicated section vectors supply at most \(C+\omega(m)\) unordered positive pairs in either ordinary-prime range. The all-\(T\) prime-power bound in the larger range is \(C+\Omega(m)\). In particular these bounds control the number of heights. The witnesses distinguish unsigned points even on a tied height level.

In Ramanujan's sextic the section rank is two and
\[
 H(P_{(a,b)}(T))=2(a^2-ab+b^2)\log T+O(a^2+b^2).
\]
Thus the height ceiling divided by \(\log D(T)\) grows without bound. On any sufficiently large fiber of rational rank two with \(d_T\ge T^\delta\), for fixed \(\delta>0\), the known saturation theorem gives \(\Gamma_T=F_{d_T}(\mathbb Q)\). The witnesses on those fibers are minima in the full group. The section assertion itself has no restriction on rank jumps. The frequency of fibers of exact rank two is a separate question. [Ramanujan's family and its degree form](polynomial-denominators.md#explicit-constant-on-the-1729-surface) · [Specialization and saturation](specialized-section-saturation.md#saturation-of-the-section-group)

### Simple zeros belonging to an index

Let \(C_D\) be the smooth curve \(z^3=D(t)\), \(E\) the Fermat cubic with right-hand side one, and \(J\) its three infinity flexes. A section \(b\) induces a map \(f_b:C_D\to E\). Put \(\psi_b=\pi f_b\) for the isogeny \(\pi:E\to E/J\), and \(Q(b)=\deg f_b\). Write \(v=jb\) up to sign, with \(j\ge1\) and \(b\) primitive. The comparison arguments need two facts about this family.

1. Outside a fixed finite Galois-stable union of fibers, two independent integer combinations cannot both specialize to torsion. This follows from Viada's theorem for a curve in a power of a CM elliptic curve. The section maps admit no nonzero constant CM relation, by rationality, complex conjugation and independence. Include the branch fibers and infinity in the finite set.
2. The points where \(\psi_b\) has exact order \(j\) have total multiplicity \(3Q(b)j^2\prod_{\ell\mid j}(1-\ell^{-2})\). The multiplicity is the ramification index of \(\psi_b\), since the isogeny and multiplication are étale. Outside the fixed fibers, a mark projects to a pole of section \(w\) exactly when \(w\in\mathbb Z v\). For another multiple of \(b\) this is the exact-order criterion. In an independent direction it follows from fact 1. [Detailed proof of both facts](polynomial-denominators.md#common-factors-of-denominators-in-independent-directions) · [Viada, Theorem 2](https://www.numdam.org/item/ASNSP_2003_5_2_1_47_0/)

Retain only the unramified marks outside the fixed fibers. Riemann–Hurwitz bounds the total lost multiplicity at ramified points by \(2(2g(C_D)-2)\), since \(e\le2(e-1)\) for \(e\ge2\). The other excluded points also cost \(O_D(1)\), uniformly in \(b,j\), because each local degree is at most \(2g(C_D)-1\). The retained points occur in complete unramified triples over the parameter line. Their projections define a primitive square-free polynomial \(A_v\in\mathbb Z[t]\), with positive leading coefficient, of degree
\[
         Q(v)\prod_{\ell\mid j}(1-\ell^{-2})+O_D(1).
\]
The set is invariant under deck transformations and Galois. Since the product is at least \(1/\zeta(2)\) and \(Q\) is positive definite, this degree is at least three for \(\|v\|\ge B_0\). Every root is **simple** in the reduced denominator polynomial \(W_v^0\). Thus \(A_v\) is coprime both to \(W_v^0/A_v\) and to \(W_w^0\) for every \(w\notin\mathbb Z v\), and also to \(D\). Here all \(W_w^0\) have primitive integral normalization.

### Controlling collisions after evaluation at an integer

Uniform specialization of the height form gives
\[
             H(P_w(T))=Q(w)\log T+O_D(\|w\|^2).
\]
In particular for large \(T\) every point of \(\Gamma_T\) of height at most \(H(P_v(T))\) has \(\|w\|\le K_D\|v\|\), including points of either coordinate sign. The quadratic lower bound also gives injectivity.

For \(B\ge B_0\) form an integer \(M_B\ge1\) covering the following primes for all \(B_0\le\|v\|\le B\) and all nonzero \(\|w\|\le K_D B\).

- Include 3, the denominator contents of the integral projective triples for the sections, and the primes of the nonzero resultants of \(A_v\) with \(D\), \(W_v^0/A_v\), and each \(W_w^0\) with \(w\notin\mathbb Z v\).
- For cancellation at evaluation, use a triple \((U,V,L)\) without a common polynomial factor for each section. When \(L\) is nonconstant choose \(0\le k\le\deg L\) with \(\operatorname{Res}(L,U+kV)\ne0\), since each root of \(L\) rules out at most one integer. Include that resultant. For constant \(L\), its content suffices.

One can take \(\log(2M_B)\le K B^c\), for constants depending only on the fixed family. Indeed there are \(O_D(B^{2r})\) pairs. The degrees and logarithms of the coefficient sums of the section triples are \(B^{O_D(1)}\) by binary multiplication in the fixed group law. The same holds for integral factors by the Mahler measure bound and for logarithms of nonzero resultants by the Sylvester determinant. [Coefficient bounds and uniform specialization, equations (8) and (9)](polynomial-denominators.md#integer-specializations-of-the-sections)

For \(p\nmid M_B\), if \(p\mid A_v(T)\), then \(p\nmid D(T)\), and
\[
 v_p(q(P_v(T)))=v_p(A_v(T)),\qquad
 p\nmid q(P_w(T))\quad
 (0<\|w\|\le K_D B,\ w\notin\mathbb Z v).
\]
The resultants rule out both cancellation and the other denominator factors. The division by \(h_T\) is a \(p\)-adic unit. A multiple \(w\in\mathbb Z v\) with positive height at most that of \(v\) is \(\pm v\). It remains to show that the polynomial value supplies a prime outside \(M_B\).

### Why an odd prime must survive

If all odd valuations of \(A_v(T)\ne0\) are at primes of \(M_B\), write
\[
                     A_v(T)=b\,y^2,\qquad |b|\mid\operatorname{rad}(M_B)
\]
with \(b\) signed square-free and \(y\in\mathbb Z\). This is an integral point on a hyperelliptic equation. For a square-free polynomial \(A\) of degree \(N\ge3\), Bérczes–Evertse–Győry, Theorem 2.2, specialized to \(\mathbb Q\) with only the infinite place, gives
\[
 \log(1+\log T)\ll N^4\bigl(\log(4N)+\log\max(2,|b|,\|A\|_\infty)\bigr)
 \qquad (A(T)=b y^2,\ T\ge2).
\]
The preceding coefficient and resultant bounds make the right side at most \(K' B^{c'}\). This is impossible for \(B=(\log\log T)^\epsilon\) and \(\epsilon c'<1\), once \(T\) is large. Zeros are excluded in the same range by the elementary root bound, or by specialization injectivity. This proves the first assertion. [Bérczes, Evertse and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4)

For the second assertion, a nonzero value supported entirely on the primes of \(M_B\) has at most
\[
        2(1+K B^c\log(2X))^{K B^c}
\]
possibilities on \([X,2X]\), after enlarging \(K,c\). This just counts possible exponent vectors, using the bound on the log size of \(A_v(T)\). Each integer value has at most \(\deg A_v\) preimages. Sum over \(O_D(B^r)\) indices and take \(B=(\log X)^\epsilon\) with \(\epsilon c<1\). The logarithm of the exceptional count is \(o(\log X)\). This proves the simultaneous ordinary-prime assertion.

For the prime-power assertion take the polynomial lcm of the denominators of all nonzero \(\|w\|\le K_D B\) with \(w\notin\mathbb Z v\). Adjoining \(W_v^0\) increases its degree by at least \(\deg A_v\). Before division by \(h_T\), the uniform specialization estimate (9) therefore gives a log increase in the integer lcm of at least
\[
                         (\deg A_v)\log T-O_D(B^{c''}).
\]
For sufficiently small \(\epsilon\) this is positive throughout the larger range. At some \(p\) the original denominator of \(v\) thus has strictly greater positive valuation than every competitor's. Dividing both affine coordinates by \(h_T\) increases that valuation by exactly \(v_p(h_T)\), since some numerator coordinate is a unit there. A competitor's denominator increases by at most that amount. The strict inequality survives. To count at \(n=d_Tm^3\), the possible witnesses are among the primes of \(m\), or among its \(\Omega(m)=\sum_{p\mid m}v_p(m)\) positive prime-power levels. Two unsigned vectors cannot use the same witness, by comparison with the one of greater or equal height.

## What can be counted on an arbitrary twist

**Theorem 2.** At every \(n=dm^3\), at most \(O((\log(2n))^2)\) distinct positive represented heights have the following property. Some represented \(P\) at that height and some \(p^e\mid q(P)\), \(e\ge1\), satisfy
\[
 P\notin \big\langle Q:\ Q\text{ is positive and represents }n,\ 
      H(Q)<H(P),\ p^e\mid q(Q)\big\rangle_{\mathbb Z}.
\]
This includes a first occurrence of a prime and also a repeated prime at which the earlier points generate too small a subgroup. The competitors here are restricted to the one integer being counted.

For the proof, order the represented points by height, up to sign. At one level \(p^e\mid m\) adjoin the points belonging to the level to the group they generate. A height of the indicated kind contributes at least one strict increase, also when several points tie. Write \(r\) for the ambient rank, \(\lambda\) for its shortest nonzero length in the norm \(\sqrt H\), and \(R\) for a radius containing all represented points. Positive rank gives a torsion-free group, \(\lambda^2\gg\log(2d)\), \(R^2\ll\log(2n)\), and \(r\le2\omega(d)+2\). [Height, rank and subgroup estimates](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

If \(s\) strict increases give final rank \(k\), exactly \(k\) raise the rank. At each rank increase the covolume in the span is multiplied by the distance of the new vector from the old span, at most \(R\). At every other strict increase the covolume decreases by an integer factor of at least two. The final covolume is at most \(R^k 2^{-(s-k)}\). It is at least \((\lambda/\sqrt{k})^k\), since a ball of radius \(\lambda/2\) injects up to its boundary into the flat quotient and contains a cube of that side. Thus
\[
                     s\le k+k\log_2(R\sqrt{k}/\lambda).
\]
The empty group contributes zero. Put \(L=\log(2n)\). The elementary primorial bound gives \(r\ll L/\log(2+L)\) and \(\log(2+R\sqrt r/\lambda)\ll\log(2+L)\). Each level contributes \(O(L)\), and there are \(\Omega(m)\le L/\log2\) levels. Rank-zero twists contribute absolutely boundedly many points. This proves the theorem.

In particular a superpolynomial sequence of height counts would have to come from points that, at **every** denominator level they occupy, are integral linear combinations of strictly shorter positive points representing the **same integer** at that level. The combinations may vary with the level. For \(q=1\) the condition has no levels. Theorem 2 gives no bound for these remaining heights. Theorem 1 controls them for the specified section groups and windows. A uniform bound for all rational points of all twists remains open.

There is also a necessary size condition for a prime witnessing a point in a **full** fixed rank-\(r\) group. For all sufficiently large \(H(P)\), any such prime satisfies
\[
                              p\gg_{d} H(P)^{r/2}.
\]
Indeed fix a basis of the group and take the coefficient box of side \(\lfloor c_d\sqrt{H(P)}\rfloor\). Choose \(c_d>0\) so every nonzero difference in the box has height strictly less than \(H(P)\). All box points must have distinct images modulo the denominator subgroup at \(p\), or such a difference would disqualify \(p\). The fixed primes dividing \(3d\) each have a fixed minimum and drop out at large height. At every remaining prime the quotient embeds by reduction into \(E'_d(\mathbb F_p)\), of size at most \((1+\sqrt p)^2\) by Hasse. Comparing the two cardinalities proves the inequality. For \(P=[j]G\) it forces \(p\gg_{d,G}j^r\) at **each** sufficiently high positive multiple where a full-group witness exists. The usual cyclic primitive prime theorem supplies a prime relative to earlier multiples of \(G\). [Everest–Ingram–Stevens, Theorem 1.1](https://arxiv.org/abs/math/0703553) · [Hasse's theorem, Chapter V](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

## How often can much shorter points account for the whole denominator?

**Theorem 3.** Fix any positive-rank twist \(d\), of any rank \(r\). In the shell \(Y\le H(P)\le2Y\), all but a proportion
\[
                           O_d((\log Y)^{-2/(r+2)})
\]
of the positive points have an **ordinary** prime \(p\equiv1\bmod3\), \(p\nmid3d\), such that
\[
 p>Y^{r/2},\qquad p\mid q(P),\qquad
 p\nmid q(W)\quad\text{for every }0<H(W)\le Y^{r/(r+2)}.            \tag{6}
\]
The competitors range over the whole rational group. This assertion is unconditional.

There is a stronger cutoff for prime powers. Let \(1\le Z\le Y\). Among the positive points in the shell, at most
\[
                        O_d\bigl(Y^{r/2-1} Z\bigr)                    \tag{7}
\]
have **every** prime-power level of \(q(P)\) already occurring at some nonzero rational point of height at most \(Z\). The earlier points may have either coordinate sign. Under rational \(abc\), the same bound holds for points for which every split prime outside \(d\) occurring to odd order in \(q(P)\) already divides a denominator at height at most \(Z\).

The shell contains \(\gg_d Y^{r/2}\) positive points for large \(Y\), by real equidistribution in a coefficient box inside the shell. Thus the exceptional proportion in (7) is \(O_d(Z/Y)\). Asking for first appearance **at** \(H(P)\) is stronger than either cutoff.

**Avoiding a prescribed set of ordinary primes.** For any set \(S\) of \(s\ge1\) primes, the number of positive points in the shell for which *all split prime divisors* of \(q(P)\) belong to \(S\) is
\[
       \ll_d Y^{r/2}\min\left\{1,\,
                      \left(\frac{s}{Y^{r/2}}\right)^{2/(r+2)}\right\}.
                                                                    \tag{8}
\]
To see this, partition a coefficient box containing the shell into \(O_d((\sqrt Y/L)^r)\) boxes of side \(L\), for \(1\le L\le\sqrt Y\). In one box, for every \(p\in S\) occurring there, choose a positive point whose denominator has maximal \(p\)-adic valuation. The logarithm of that prime power is \(O_d(Y)\). At each of its levels \(p^e\), charge every other occurrence to its difference from this one anchor. Those differences are nonzero, distinct at the given level, and have height \(O_d(L^2)\). The sum of charges at a single difference \(W\), over all primes and levels, is at most \(\log q(W)\). Thus all occurrences from \(S\) together have logarithmic weight \(O_d(sY+L^{r+2})\) in the box. This choice of one deepest anchor **per prime** is what makes arbitrarily large valuations harmless.

For a positive point the split part of \(q(P)\) has log weight \(\gg_d Y\) in the shell, by \(q_-^3\mid3(a+c)\) in primitive numerators and the positive height formula. Each point counted in (8) therefore costs \(\gg_d Y\) in these charges. If \(s\le Y^{r/2}\), choose \(L=(sY)^{1/(r+2)}\) and sum over boxes to get (8). For larger \(s\), lattice packing gives its first branch. Bounded \(Y\) is absorbed in the constant. [Split-prime weight and the translated-box estimate](large-common-prime.md#finding-one-positive-point-with-a-large-prime)

Take \(Z=Y^{r/(r+2)}\). The log product of distinct primes already present at heights up to \(Z\) is at most \(\sum_{0<H(W)\le Z}\log q(W)\ll_d Z^{1+r/2}\). The product of \(s\) distinct primes is at least \(s!\), so the number present is \(O_d(Z^{1+r/2}/\log(2Z))=O_d(Y^{r/2}/\log Y)\). Add the primes dividing \(3d\) and all primes at most \(Y^{r/2}\) to this set. Chebyshev's bound gives the same order for its new cardinality. Formula (8) now proves (6).

**Proof of (7).** Give each prime-power level \(p^e\) weight \(\log p\). Let \(\mathcal L\) consist of the levels present at a nonzero point of height at most \(Z\). Its total weight is at most \(\sum_{0<H(Q)\le Z}\log q(Q)\ll_d Z^{1+r/2}\), by height comparison and lattice packing. In a fixed Mordell–Weil basis, cover the shell by \(O_d((Y/Z)^{r/2})\) boxes of side comparable to \(\sqrt Z\). The difference of two points in a box has height \(O_d(Z)\).

In one box count the weight of occurrences of all levels in \(\mathcal L\) at the positive points. For each occurring level select an anchor in that box. Charge its first occurrence to the level and charge every further occurrence to the difference from the anchor. At this level the differences are distinct, nonzero, and belong to its denominator subgroup. Across all levels a difference \(W\) can receive at most \(\log q(W)\) in charges. Thus the box receives at most
\[
             \sum_{\alpha\in\mathcal L}\operatorname{weight}(\alpha)
                     +\sum_{0<H(W)\ll_d Z}\log q(W)
                    \ll_d Z^{1+r/2}.
\]
Every exceptional positive point contributes its full \(\log q(P)\gg_d Y\) for large \(Y\). Summing over boxes proves (7), with bounded \(Y\) absorbed in the constant. For its \(abc\) version take only the first levels of split primes outside \(d\) seen at height at most \(Z\). The same charging argument applies. Formula (5) of the companion note gives \(\gg_d Y\) total weight at the odd-order primes of every sufficiently high positive point. [Square-free part estimate](Products%20of%20denominators%20at%20one%20integer.md#counting-products-modulo-squares)

## Two arithmetic checks in the full rational group

The failure at small height is exact. At \(d=43489=157\cdot277\),
\[
            103^3+240^3=31^3+246^3=43489\cdot7^3.
\]
Both primitive pairs give denominator 7. The point with numerators \((103,240)\) has \(5.5280<H<5.5284\), and the other has \(5.5085<H<5.5090\), using rational duplication. Therefore the taller point has no witnessing prime, even if every level of its denominator is used simultaneously. This gives a necessary small-height exception, without refuting the proposed absolute cutoff.

For a larger exhaustive check, Figure 2 of Everest–Ingram–Stevens supplies full rational bases on eight rank-two twists. The linked verifier includes all signed competitors for every unordered positive point with \(H\le1536\log2\). All **1,772 positive points with \(q>1\)** had a witnessing prime occurring to odd order. One additional positive point was integral. [Published bases, Figure 2](https://arxiv.org/pdf/math/0703553#page=32) · [Reproducible integer verifier](../code/check_829_rank_two_prime_minima.py)

| Cube-free \(d\) | Nonzero points up to sign in the ball | Positive up to sign | With an odd witness |
|---:|---:|---:|---:|
| 19 | 1241 | 415 | 415 |
| 37 | 932 | 313 | 313 |
| 65 | 696 | 230 | 229 |
| 124 | 582 | 190 | 190 |
| 182 | 680 | 228 | 228 |
| 209 | 405 | 138 | 138 |
| 218 | 365 | 121 | 121 |
| 254 | 415 | 138 | 138 |

The computation certifies integer intervals for the three basis heights \(H(A),H(B),H(A+B)\) using the rational duplication formula. A lower bound for the smallest eigenvalue of the height matrix gives a complete coefficient box. For each positive point it strips from its denominator all prime factors appearing at any other point whose height interval could be smaller or equal. If the remainder is nonsquare, it contains an odd-order prime absent from every such competitor. Neither factoring the large denominators nor floating-point ordering enters the test. [Duplication formula and explicit tail](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md#independent-numerical-check-of-the-height-identity)

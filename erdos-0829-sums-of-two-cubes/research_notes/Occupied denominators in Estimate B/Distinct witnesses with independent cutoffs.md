# Distinct witnesses with independent twist and multiplier cutoffs

Let \(\mathcal P_d\) consist of the positive rational points on \(a^3+b^3=dq^3\) written as primitive triples \(1\le a\le b,\ q\ge1\), where \(d\) is positive and cube-free. For \(P\in\mathcal P_d\) write \(q(P)=q\). Let \(D_d(m)\) count the distinct values \(q(P)\mid m\). All sums over \(d\) below are restricted to cube-free integers.

For \(k\ge2,\ s>0\), sum over ordered \(k\)-tuples on one twist containing at least two different points:
\[
 T_{k,s}(X)=\sum_{d\le X}\ \sum_{\substack{(P_1,\ldots,P_k)\in\mathcal P_d^k\\
                         \text{at least two different points}}}
                  [q(P_1),\ldots,q(P_k)]^{-s}.
\]
Brackets denote the least common multiple. Different points with the **same** denominator count in this sum. For fixed \(s>0\) and \(2\le k=o(\log\log X)\),
\[
 T_{k,s}(X)\le X^{\kappa(s)+o(1)},\qquad
 \kappa(s)=\max\{4/9,\ 2/3-s/6,\ 1-s\}.                         \tag{1}
\]
For each \(\epsilon>0\) there exists \(b=b(s,\epsilon)>0\) giving \(T_{k,s}(X)\ll_{s,\epsilon}X^{\kappa(s)+\epsilon}\) for all \(2\le k\le b\log\log X\). In particular the bound at weight \(1/\mathrm{lcm}\) is \(X^{1/2+o(1)}\) in the first range. The same estimate holds for the smaller sum over tuples of distinct-denominator values with repetitions allowed and at least two values present.

## Counting twists at each possible least common multiple scale

If a tuple has lcm \(\ell\le Z\), clearing any two different points by \(\ell\) gives two different unordered positive representations of \(d\ell^3\le XZ^3\). Different twists give different integers. Heath-Brown's bound for nontrivial equal sums therefore bounds the number of possible twists by \(O_\eta((XZ^3)^{4/9+\eta})\). This step also catches collisions at one fixed denominator. [Heath-Brown, Theorem 1 and its corollary](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)

A second bound uses a single primitive point. At fixed \(q\) its coordinates lie in the box of side \(B=X^{1/3}q\). Since \(b\) is invertible modulo \(q^3\), \(a/b\) lies in one of at most \(3^{\omega(q)}\) roots of \(-1\) modulo \(q^3\). At two there is only one and at three there are at most three, by the unit groups at prime powers. For a common residue, two different primitive fractions in \((0,1]\) differ by at least \(q^3/B^2\), by taking the determinant. Thus the number of points at \(q\) on twists \(d\le X\) is at most
\[
              3^{\omega(q)}(1+X^{2/3}/q).                           \tag{2}
\]
Summing up to \(Z\) bounds the possible twists by \((X^{2/3}+Z)(XZ)^{o(1)}\). The third bound is \(X\).

To charge the ordered choices of points, put \(N_d(Z)=|\{P:q(P)\le Z\}|\). The positive height has squared norm \(\log q+(\log d)/3+O(1)\); the least nonzero squared norm is \(\gg\log(2d)\) on the free lattice and the rank is at most \(2\omega(d)+2\). For bounded twists the height gap follows from discreteness, absorbing finitely many constants. Bounded torsion contributes an absolute factor. Disjoint half-minimum balls give
\[
 \log\max(1,N_d(Z))\ll (1+\omega(d))\log\!\left(2+
                            \frac{\log(2Z)}{\log(2d)}\right).
\]
Uniformly for \(d,Z\le W\), this is \(O(\log(3W)/\log\log(9W))\). Indeed with \(L=\log(3W)\), split \(t=\log(2d)\) at \(\sqrt L\). Below this cutoff the bound is \(O(\sqrt L\log(2L))\); above it use \(1+\omega(d)\ll t/\log L\) and \(t\log(2+L/t)\ll L\). [Height and rank bounds for cube-free twists](../../notes/Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

For a dyadic interval \(Z/2<\ell\le Z\) with \(Z=X^a\le X^A\), multiply the minimum of the three twist bounds by \(N_d(Z)^k\) maximized over \(d\le X\), and by \((2/Z)^s\). For fixed \(A\) the point-count factor is \(X^{o(1)}\). Before weighting, the piecewise exponent of \(X\) is
\[
       E(a)=\min\{4/9+4a/3,\ \max(2/3,a),\ 1\}.
\]
Its breakpoints are \(1/6,2/3,1\). Evaluating \(E(a)-sa\) there and at zero gives (1). For \(Z>X^A\) take \(A>2+2/s\); the dyadic tail is bounded by \(X\sum Z^{-s+o(1)}\), since \(\log\log Z\ge\log\log X\). The sum is negligible. For \(k\le b\log\log X\), the same packing bound costs \(X^{O_A(b)}\) on the initial range and \(Z^{O(b)}\) on the tail. Fix \(A\), then take \(b\) and the exponent \(\eta\) in the surface estimate sufficiently small. This proves the positive-multiple assertion.

## The reciprocal-denominator diagonal

For fixed \(s>1/3\), counting each occupied \(q\) once gives
\[
 \sum_{d\le X}\ \sum_{q\ \mathrm{occupied}}q^{-s}
       \sim C_s X^{2/3},\qquad
 C_s=V\prod_p\left(1-p^{-2}+
     \gamma_p\frac{p^{2-s}-1}{p^3-p^{2-s}}\right),                \tag{3}
\]
where \(V=\Gamma(4/3)^2/(2\Gamma(5/3))\) is the area of
\(\{0<x\le y,\ x^3+y^3\le1\}\), \(\gamma_3=2\), and \(\gamma_p=(1-1/p)\gcd(3,p-1)\) for \(p\ne3\).

First retain every primitive point. For fixed \(q\), the cube part of \(a^3+b^3\) equals \(q^3\) precisely when \(3e\le v_p(a^3+b^3)<3e+3\) for all \(p\), \(e=v_p(q)\). The corresponding locally primitive densities are
\[
 c_{p,0}=1-p^{-2}-\gamma_p p^{-3},\qquad
 c_{p,e}=\gamma_p(1-p^{-3})p^{-3e}\quad(e\ge1).
\]
For \(p\ne3\) count simple roots of \(-1\) and a unit second coordinate. For \(p=3\), a primitive solution divisible by three has \(v_3(a^3+b^3)=1+v_3(a+b)\), so the primitive density with valuation at least \(j\ge2\) is \(2\cdot3^{-j}\).

For fixed \(q\), finite Chinese remaindering and dilation give \(VX^{2/3}q^2\prod_pc_{p,e}+o_q(X^{2/3})\) points. To justify the infinite sieve take a cutoff \(R\) beyond \(3q\). In the box of side \(B\), the number nonprimitive at some \(p>R\) is \(O(B^2/R)\) by counting coordinate multiples. Among globally primitive pairs remove \(p^3\mid a^3+b^3\) for \(p>R\). Only \(p\ll B\) occur, and the same determinant spacing modulo \(p^3\) costs \(O(1+B^2/p^3)\) per prime. The total is \(O(B+B^2/R^2)\). Taking \(X\to\infty\), then \(R\to\infty\), gives the asserted local product.

To sum over \(q\), use (2) for \(Q<q\le X\). After weighting, its constant term sums to \(X^{\max(0,1-s)+o(1)}\), and its other term sums to at most \(X^{2/3}\sum_{q>Q}3^{\omega(q)}q^{-1-s}\). For \(q>X\), dyadic packing gives \(O(X^{1-s+o(1)})\). The first and third bounds are \(o(X^{2/3})\) in the stated range of \(s\); the middle coefficient tends to zero with \(Q\). Summing the fixed-\(q\) constants gives the Euler product of \(\sum_{e\ge0}p^{(2-s)e}c_{p,e}\), which simplifies to (3). The product converges absolutely and is positive. At \(s=2\) it reduces to \(V/\zeta(2)\), as expected from primitive lattice-point density. Finally the overcount at a denominator with several points is at most its ordered count of different point pairs. By (1) it costs at most \(X^{\kappa(s)+o(1)}=o(X^{2/3})\). This proves (3) for distinct occupied denominators.

## Natural multiplier averages with no relation between the cutoffs

For some absolute \(b>0\), uniformly for \(1\le k\le b\log\log X\),
\[
 \frac1Y\sum_{1\le m\le Y}\sum_{d\le X}D_d(m)^k
                 =(C_1+o(1))X^{2/3},\qquad X,Y\longrightarrow\infty. \tag{4}
\]
Each tuple with lcm \(\ell\) contributes \(\lfloor Y/\ell\rfloor/Y\le1/\ell\). At \(s=1\), choose \(\epsilon=1/12\) in (1); the entire contribution from tuples with at least two different denominator values is \(O(X^{7/12})\), uniformly even for \(Y=1\). This also bounds half the contribution of \(D_d(m)^k\) from \(D_d(m)\ge2\) when \(k\ge2\), since \(D^k\le2(D^k-D)\) for \(D\ge2\). The all-equal tuples are bounded above by (3). For a lower bound keep \(q\le Q\) fixed. The finitely many factors \(\lfloor Y/q\rfloor/Y\) converge to \(1/q\); the fixed-\(q\) count just proved supplies the corresponding partial constant, with the same negligible multiple-point correction. Now send \(Q\to\infty\). This proof allows \(Y\) to grow arbitrarily slowly or quickly compared with \(X\).

As an integer check, taking all coprime \(1\le a\le b\le150\) whose twist is \(d\le10000\) gives 378 witnesses on 355 twists. For this finite collection with \(m\le120\), direct counts of \(\sum D_d(m)^2,\sum D_d(m)^3\) give \(21633,23197\). Summing the lcm floors over ordered denominator tuples gives the same two integers. The sample contains three denominators \(2,3,35\) on \(d=19\) and two witnesses sharing \(q=1\) on \(d=1729\). Counting unit cubic roots directly modulo \(p^3,p^6\) also gives the local factors above for \(p=2,3,5,7,13\).

The mixed bound allows exceptional individual twists at every scale. It does not control the growth in all moment orders needed for the pointwise Estimate B. [All-order criterion](Denominator%20moments.md#an-exact-moment-test-for-estimate-b)

## A collision-only all-order criterion for Estimate A

The same calculation isolates pointwise multiplicity at a **single** denominator. Write \(P_d(q)\) for the number of primitive unordered positive pairs there. Fix any \(w>1/2\). For \(k\ge2\) put
\[
          J_k(w)=\sum_{d,q} d^{-w}q^{-1}\big(P_d(q)^k-P_d(q)\big).
\]
Every one of these positive sums converges. For every fixed \(A\ge0\) one has, with the same exponent,
\[
 P_d(q)\ll(\log(2dq^3))^A\text{ for all }d,q
       \quad\Longleftrightarrow\quad J_k(w)^{1/k}\ll_w (1+k)^A
                         \text{ for all }k\ge2 .                         \tag{5}
\]
In particular one may take \(w=3/5\), where the subtracted first moment by itself is infinite. Indeed (3) at \(s=1\) gives divergence of the sum of \(d^{-w}/q\) over occupied denominators for \(w\le2/3\), by summing dyadic blocks. The subtraction in \(J_k\) is made separately at each \(d,q\).

For convergence, all the tuples contributing to \(J_k\) are among those in (1) and have lcm exactly \(q\). Dyadic summation over \(d\) proves convergence for each \(k\). Put mass \(d^{-w}q^{-1}P_d(q)(P_d(q)-1)\) at \((d,q)\). The variable \(Z=\log(2dq^3)\) has a finite exponential moment for this finite measure. In fact take \(\eta>0\) small enough that \(1-3\eta>0\) and \(w-\eta>\kappa(1-3\eta)\), possible by continuity and \(\kappa(1)=1/2\). Multiplying the mass by \(e^{\eta Z}\) amounts to changing the two weights to \(w-\eta,1-3\eta\); (1) with \(k=2\) again applies. Under the pointwise hypothesis, use \(P^k-P\le 2P(P-1)P^{k-2}\) for \(P\ge2\). Integrating \(Z^{A(k-2)}\) against the mass gives \(J_k(w)^{1/k}\ll (1+k)^A\) by the exponential moment. Conversely, take \(k=\max(2,\lceil\log(2d^w q)\rceil)\). A single fiber with \(P\ge2\) contributes at least \(d^{-w}q^{-1}P^k/2\). Taking the \(k\)th root gives \(P\ll J_k(w)^{1/k}\). Fibers of size at most one already satisfy the pointwise bound. This proves (5).

For a proposed coupling of the Eisenstein graph, descent rows and binary or spherical labels, (5) permits the loss of every singleton fiber. It requires a bound uniform in the moment order on multiple fibers. Neither the finite-order convergence nor the rectangular asymptotic gives this order dependence.

## Estimate B with first-power weight on a growing part of the lcm

Fix \(w>1/2\). For a sufficiently small \(c_w>0\), put
\[
  a=a(k)=\min\{k,\max(2,\lfloor c_w\log(2k)\rfloor)\},\qquad k\ge2 .
\]
Take ordered tuples of \(k\) occupied **denominator values** on a single twist, with repetitions allowed and at least two different values. Let \(\ell\) be the lcm of the tuple. Let \(L_a\) be the largest numerical lcm of any \(a\) positions containing at least two different values. Then
\[
 K_k(w)=\sum_d d^{-w}\sum_{\rm mixed\ tuples}\frac{L_a}{\ell^2},
 \qquad
 D_d(m)\ll(\log(2dm^3))^B\ \Longleftrightarrow\
                 K_k(w)^{1/k}\ll_w(1+k)^B .                         \tag{6}
\]
This holds for every \(B\ge0\), with precisely the same exponent. The weight is \(1/\ell\) on any tuple for which \(a\) entries already supply the lcm. In particular this holds if \(\omega(\ell)\le a\): select a witness attaining each maximum valuation, adding a different value if the selected ones are all identical. Only the remaining factor \(\ell/L_a\) is charged twice.

To prove the forward direction, choose \(\eta>0\) and \(\epsilon>0\) so small that \(w'=w-\eta>\kappa(1-3\eta)+\epsilon\) and \(0<3\eta<1\). For each mixed ordered \(a\)-tuple let \(L_0\) be its lcm. The uniform positive-multiple version of (1), with \(s'=1-3\eta\), gives
\[
         \sum_d d^{-w'}\sum_{\rm mixed\ } L_0^{-s'}
                    \le \exp\!\big(C\exp(Ca)\big).                  \tag{7}
\]
Indeed take \(X_0=\exp(\exp(C_0a))\) large enough for (1) to apply at order \(a\) whenever \(X\ge X_0\). The initial segment costs at most \(O(X_0^{\kappa(s')+\epsilon})\) even on omitting \(d^{-w'}\); the dyadic tail converges geometrically. Counting denominator values only decreases the point-tuple bound. Constants here can depend on \(w\).

Bound the maximum defining \(L_a\) by summing over the \(\binom{k}{a}\) possible index sets. For one set of positions, give the first selected tuple mass \(d^{-w}/L_0\). Independently draw an integer \(G\) with probability \(G^{-2}/\zeta(2)\). Each completion of the tuple divides the multiplier \(L_0G\) with probability \((L_0/\ell)^2\), since \(\ell/L_0\mid G\) is the exact condition. Thus the contribution for these positions is the integral of \(D_d(L_0G)^{k-a}\) against this measure, with zeroth power equal to one. For \(Z=\log(2d(L_0G)^3)\), (7) and \(\mathbb E G^{3\eta}<\infty\) give \(\int e^{\eta Z}\le \exp(C\exp(Ca))\). Under Estimate B the integrand is at most \(C_B^{k-a}Z^{B(k-a)}\). Bounding that power by its maximum after multiplication by \(e^{-\eta Z}\), then using \(\binom{k}{a}\le 2^k\), proves \(K_k(w)^{1/k}\ll_w(1+k)^B\) once \(c_w\) makes \(\exp(Ca)=O(k)\).

Conversely if \(D=D_d(m)\ge2\), its \(D^k-D\) mixed tuples each contribute at least \(d^{-w}m^{-2}\). Take \(k=\max(2,\lceil\log(2d^w m^2)\rceil)\) and take \(k\)th roots. This proves (6). Establishing the polynomial order bound without assuming Estimate B remains open.

# Multiplication tables and a single denominator test

Given any rational plane lattice of covolume \(\Delta\), a positive indivisible point \(P\) of height \(Y\gg\Delta\) has a single denominator prime power that distinguishes it up to sign from all other nonzero points through height \(Y\) in a strip about \(\mathbb RP\) of half-width \(c\sqrt\Delta(\log(Y/\Delta))^{1/20000}\). Distances use the canonical-height norm. The threshold and constants are absolute. A translated rational line admits the larger logarithmic exponent below. The arithmetic input is the small-prime-factor argument behind Erdős's multiplication-table problem, applied to the values of a varying primitive linear form. [Shape-independent proof](#a-single-test-in-every-plane-with-no-shape-restriction) · [Erdős's argument in the historical account of Brent, Pomerance, Purdum and Webster](https://math.dartmouth.edu/~carlp/erdos_mult_table_v10.pdf)

Write \(F_d:x^3+y^3=d\) for the cube-free twist, \(q\) for the reduced Fermat denominator and \(H=3\widehat h_{F_d}\). Fix \(B\ge1\). Take independent rational points \(T,G\) with \(H(T)\le B H(G)\). For \(P=T+jG\) put \(J=|j|\) and assume that \(P\) is positive. There are constants \(c_B>0,\ J_B\), independent of \(d,T,G\) and the ambient rank, such that for **every** \(J\ge J_B\) there is a level \(p^e\mid q(P)\) with
\[
       \operatorname{ord}_{p,e}(\phi G)>c_B J(\log J)^{1/200}.         \tag{1}
\]
The order is taken modulo the level-\(e\) formal subgroup on \(E'_d\). We can take \(p\equiv1\bmod3\). At this one level the only nonzero points \(aT+bG\) which pass, have \(H(aT+bG)\le H(P)\), and satisfy
\[
                            |a|\le c'_B(\log J)^{1/200}
\]
are \(P\) and \(-P\). The competitors include points of either coordinate sign. At the same level **every parallel translate of \(\mathbb ZG\)** in the entire rational group contains at most one point of height at most \(H(P)\) that passes, once \(J\) is sufficiently large. Under rational \(abc\) the level in (1) can be an ordinary good split prime of exponent exactly one in \(q(P)\). The unconditional statement allows an ordinary prime to have occurred earlier at a smaller exponent. [Height comparisons, split denominator weight and the exponent-one consequence of \(abc\)](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

## The estimate for a primitive linear form

More generally take a basis \(U,V\) of any rank-two subgroup \(M\), put \(g_*=\max(H(U),H(V))\), and write \(P=aU+bV\) with \(\gcd(a,b)=1\) and \(J=\max(|a|,|b|)\). For a level of \(q(P)\) the image of \(M\) is cyclic because the primitive vector \(P\) dies there. If its order is \(i\), its kernel inside \(M\) is exactly
\[
            \{xU+yV:\ i\mid ay-bx\}.
\]
Indeed the determinant gives an isomorphism \(M/\mathbb ZP\simeq\mathbb Z\). Give each level \(p^e\mid q(P)\), including every \(1\le e\le v_p(q(P))\), weight \(\log p\); write \(w_i\) for the total at order \(i\). For all large \(J\) and \(J^{1/2}\le D\le J^{3/2}\) we have
\[
         \sum_{i\le D}w_i
          \ll g_*\left(J+\frac{D^2+JD}{(\log J)^{1/100}}\right),        \tag{2}
\]
with an absolute implied constant. Positivity is unnecessary in (2). No conjectural gcd estimate is used.

For every \(i\), a square box of side \(\lfloor\sqrt i\rfloor+1\) contains more than \(i\) integer pairs. Two have the same determinant modulo \(i\). Their nonzero difference \(v=(x,y)\) has \(|x|,|y|\le\sqrt i\), and all levels of order \(i\) divide \(q(xU+yV)\). The signed height inequality gives \(w_i\ll g_*i\). Thus orders up to \(2\sqrt J\) cost \(O(g_*J)\). The same observation permits charging **many** different \(i\)'s to just one short vector when their levels all annihilate it. One vector can pay at most its own log denominator in total because levels at distinct orders are disjoint. [Height inequalities and denominator subgroups](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

Consider a range \(K<i\le2K\) with \(\sqrt J\le K\le J^{3/2}\). For each order present choose one such vector, so that \(\|v\|_\infty\le R=\lceil\sqrt{2K}\rceil\), and write
\[
                       ay-bx=i l,\qquad 0<|l|\ll J/\sqrt K .           \tag{3}
\]
If the determinant were zero then \(v\) would be a nonzero integer multiple of the primitive vector \((a,b)\), impossible since \(R<J\) for large \(J\).

Let \(L=\log\log J,\ z=J^{1/(1000L)}\), and put \(\omega_z(n)=\sum_{p\le z}1_{p\mid n}\) for \(n\ne0\). The following three bounds are proved below.

* In each of the intervals \(1\le i\le2K\) and \(1\le |l|\ll J/\sqrt K\), the integers with \(\omega_z\le3L/4\) occupy \(O((\log J)^{-1/100})\) of a full interval of the indicated size.
* In the square \(|x|,|y|\le R\), the vectors with nonzero \(n=ay-bx\) and \(\sum_{p\le z}(1_{p\mid n}+1_{p^2\mid n})\ge3L/2\) occupy \(O((\log J)^{-1/100})\) of the square, uniformly in primitive \((a,b)\).

Low-\(\omega_z\) orders themselves cost \(O(g_*K^2/(\log J)^{1/100})\). For the low-\(\omega_z\) cofactors one needs to count orders **per cofactor**, since one value of \(l\) can arise at several orders. Interchange coordinates if necessary so \(|a|=J\). Modulo \(J\), (3) implies \(-bx\equiv il\), with \(\gcd(b,J)=1\). Put \(h=\gcd(l,J)\). Among residues of \(x\) with \(|x|\le R\), at most \(O(1+R/h)\) multiples of \(h\) occur. Each specifies one residue class for \(i\bmod J/h\), with \(O(1+Kh/J)\) representatives in the order interval. Since \(h\le|l|\ll J/\sqrt K\), there are
\[
                   O\bigl(\sqrt K(1+K/J)\bigr)
\]
possible orders for each \(l\). Consequently all the low-\(\omega_z\) cofactors together account for \(O((J+K)/(\log J)^{1/100})\) orders, each costing \(O(g_*K)\).

For every remaining order, both factors in (3) have more than \(3L/4\) small prime factors. Even when they share a prime,
\[
             \omega_z(i)+\omega_z(l)
                     \le\sum_{p\le z}(1_{p\mid il}+1_{p^2\mid il}).
\]
Its chosen vector is therefore among the \(O(K/(\log J)^{1/100})\) exceptional vectors in the square. Charge each such vector only once, at cost \(O(g_*K)\). This proves a bound \(O(g_*(K^2+JK)/(\log J)^{1/100})\) for the range. The geometric sums of \(K^2\) and \(K\) over dyadic ranges give (2) with no extra logarithm.

## Small-prime estimates uniform in both coefficients

An integer interval here has length \(N\gg J^{1/4}\); the side of the square has the same lower bound. For uniform sampling in an interval the probability that \(m\) divides the sampled integer is \(1/m+O(1/N)\). For a primitive linear form on the square the corresponding probability is \(1/m+O(m/N)\) when \(m\le N\). Indeed a complete \(m\)-by-\(m\) square has exactly \(m\) solutions modulo \(m\); complete squares tile all but an \(O(m/N)\) fraction. All constants are independent of the coefficients and the position of the box.

Put \(\mu=\sum_{p\le z}1/p=L-\log(1000L)+O(1)\) by Mertens' estimate. In binomial moments of order at most \(s_0=2\lceil5L\rceil\) the moduli are at most \(z^{2s_0}\), and there are at most \((1+z)^{s_0}\) terms at each order, including for the square-divisibility count. Thus replacing each congruence probability by \(1/m\) in all the moments used below costs \(O(J^{-1/8})\) in total for large \(J\), using \(N\gg J^{1/4}\). The computations with \(1/m\) are precisely the moments for independent prime events of probabilities \(1/p\), or \(1/p^2\) for the square-divisibility count. In the square one may count the vectors with zero form in these upper estimates by defining all their divisibility indicators to be one.

For the low tail, the even Taylor truncation of \((1-1/4)^{\omega_z}\) gives an upper bound
\(\sum_{s=0}^{s_0}(-1/4)^s\binom{\omega_z}{s}\). Its expectation is at most
\[
        \prod_{p\le z}(1-1/(4p))+
        \sum_{s>s_0}(\mu/4)^s/s!+O(J^{-1/8}).
\]
The product is at most \(e^{-\mu/4}\), and the factorial tail is \(O(e^{-2L})\). Markov's inequality multiplies this bound by \((4/3)^{3L/4}\). Since \(1/4-(3/4)\log(4/3)>1/100\), the result is \(O(e^{-L/100})\).

For the high tail, if the sum of the two types of indicators reaches \(3L/2\), then \(\omega_z\ge7L/5\) or \(\sum_{p\le z}1_{p^2\mid n}\ge L/10\). For the first possibility use \(s=\lfloor L/5\rfloor\) and the nonnegative moment \(\binom{\omega_z}{s}\). Its main term is at most \(\mu^s/s!\). On the indicated event it is at least \((6L/5)^s/s!\), so the probability is \(O(e^{-L/100})\). For the second possibility use \(s=\lfloor L/20\rfloor\) and the same argument with \(\sum_p1/p^2=O(1)\) in place of \(\mu\). The resulting bound is \(O(e^{-L/100})\) as well. These estimates prove the two bullet points and complete (2).

## From orders to prime powers

Apply (2) in the basis \(T,G\) with \((a,b)=(1,j)\). Now \(g_*\le B H(G)\) and \(H(P)\asymp j^2H(G)\) for sufficiently large \(J\) in terms of \(B\). The positive split denominator weight is \(\gg H(P)\) since \(H(G)\gg\log(2d)\). Put \(D=c_B J(\log J)^{1/200}\) in (2). A sufficiently small fixed \(c_B\) makes the \(D^2\) term less than half that weight, and the \(JD\) and \(J\) terms are \(o_B(H(P))\). This proves (1). For any fixed \(C\) the weight of **all** levels of order \(\le CJ\) is \(O_{B,C}(H(P)/(\log J)^{1/100})\). Under rational \(abc\), the good split exponent-one primes by themselves carry \(\gg H(P)\) above the corresponding absolute relative-height cutoff. The same subtraction proves the ordinary-prime assertion.

At a level in (1), a competitor \(aT+bG\) passes exactly when \(i\mid b-aj\). Its height bound gives \(|b|\le\sqrt{H(P)/H(G)}+|a|\sqrt B\). For \(|a|\le c'_B(\log J)^{1/200}\), take \(c'_B\) small enough that \(|b-aj|<i\). Equality to zero gives the multiple \(aP\) and hence just the target sign pair among nonzero competitors. On an arbitrary parallel translate two passing indices differ by a multiple of \(i\). Their distance in the height norm would be at least \(i\sqrt{H(G)}>2\sqrt{H(P)}\), proving the assertion there as well.

There is an unconditional consequence for **multiplicative independence**. For all large \(X\) the positive denominators with
\[
                    X\le |j|\le X(\log X)^{1/400}
\]
on this translate are multiplicatively independent, uniformly for \(H(T)\le BH(G)\) once \(X\) is large in terms of \(B\). Indeed the diameter of the index set is \(D\le2X(\log X)^{1/400}\). By (2) the levels at any selected \(j\) with order at most \(D\) have total weight \(o_B(H(T+jG))\), uniformly on the entire window. One can enlarge \(D\) to \(\max(D,\sqrt{|j|})\) to meet the stated range of (2). All its higher-order levels occur at that index alone in the window. Assign each ordinary prime to the point with strictly largest valuation, discarding ties. A private level at \(p\) guarantees that \(p\) is assigned to its owner. Hence each point has more than half of its log denominator on its assigned primes. In the square matrix whose \(u,v\) entry is the log weight of \(q_v\) on primes assigned to \(u\), every column has diagonal entry greater than the sum of the other entries. Strict diagonal dominance gives nonsingularity. Any multiplicative relation would give a real linear relation of those columns, which proves the assertion even if some private levels have exponent greater than one. Bérczes, Bhakta, Hajdu, Ostafe and Shparlinski bound the number of dependent tuples on general elliptic progressions. [Multiplicative dependence on elliptic curves, Theorem 2.1](https://link.springer.com/article/10.1007/s00605-026-02210-5)

At one multiplier \(m\), each such window therefore contains at most \(\omega(m)\) positive represented points on the translate. If \(Z\) bounds their indices in absolute value, the number through \(Z\) is
\[
              O_B\left(1+\omega(m)\frac{\log(3+Z)}
                                              {\log\log(9+Z)}\right).
\]
Indeed successive window beginnings can be taken at \(X,\ X(\log X)^{1/400},\ldots\). Their logarithms advance by \((\log\log X)/400\). Splitting the range of these logarithms into dyadic intervals gives \(O(\log(3+Z)/\log\log(9+Z))\) windows. Uniformly one can use \(Z\ll_B1+\sqrt{\log m/H(G)}\) by positivity and the height comparison.

For any fixed independent \(T,G\), one may take \(B=\max(1,H(T)/H(G))\). In particular every sufficiently high positive point has a private level on the **whole** translated line against every other point there up to its height. The level also excludes the specified growing strip in its plane. In higher rank there may be many other transverse directions, and in rank two the strip can still omit earlier competitors with larger \(|a|\). The test alone does not bound their number. [Sharp translated-line count, exact maximum and a finite example](Heights%20above%20the%20local%20order%20cutoffs.md)

There is also an intrinsic conclusion for every positive primitive point of a plane with a Gauss-reduced basis \(U,V\) of bounded length ratio. Write \(\Delta\) for the covolume, \(h=H(P)/\Delta\). Then \(g_*\asymp\Delta\) and \(J\asymp\sqrt h\), with constants depending only on the length ratio. For all sufficiently large \(h\), (2) gives a single split level of index \(\gg\sqrt h(\log h)^{1/200}\) in the entire plane, without specifying a translate in advance.

## A single test in every plane, with no shape restriction

Let \(P\) be positive and indivisible in any rank-two rational lattice \(M\) containing it. Give the plane the canonical-height norm. Put \(\Delta=\operatorname{covol}(M)\), \(N=\sqrt{H(P)/\Delta}\), and use \(w_i\) as before for the total weight of the levels of \(q(P)\) at which \(M\) has image order \(i\). For sufficiently large \(N\), uniformly in the twist, the plane, its shape and the ambient rank,
\[
 \sum_{i\le D}w_i\ll
    \Delta\left(N+\frac{D^2+N\sqrt D}{(\log N)^{1/10000}}\right),
       \qquad \sqrt N\le D\le N^{3/2}.                                \tag{4}
\]
In particular one split prime power has image order \(\gg N(\log N)^{1/20000}\). In a basis \(P,Q\) of \(M\), the surviving points \(aP+bQ\) through \(H(P)\) have \(|b|\le N^2\) and \(i\mid b\). At most three values of \(a\) work at each \(b\), by spacing along \(P\). Thus one test leaves \(O(1+N/(\log N)^{1/20000})\) signed candidates in the plane. Their perpendicular distances from \(\mathbb RP\) are \(|b|\Delta/\sqrt{H(P)}\). In the strip of the opening statement, taking \(c\) small forces \(b=0\), leaving just the target sign pair among nonzero points through its height. Rational \(abc\) again permits an ordinary good prime. The local kernel is determined by the determinant condition regardless of the chosen basis. Write \([P,v]\) for this integer determinant, so that \(|[P,v]|\Delta\) is the Euclidean area.

The proof keeps the short vectors in their actual height ball. Write \(L=\log\log N,\ \tau=(\log N)^{-1/10000}\), and \(S_0=(\log N)^{1/1000}\). The index-\(i\) kernel \(M_i\) has covolume \(\Delta i\). At every index Minkowski gives \(w_i\ll\Delta i\) from a shortest vector in that kernel. This pays \(O(\Delta N)\) for \(i\le2\sqrt N\).

Fix \(\sqrt N\le K\le N^{3/2}\) and use \(K<i\le2K\). If the minimum squared length of \(M_i\) is \(\le\tau\Delta K\), these indices together cost \(O(\tau\Delta K^2)\). Every remaining \(M_i\) has a reduced basis of lengths \(O(\sqrt{\Delta K/\tau})\), by its covolume and lower bound on the shortest length. Fix one shortest direction \(U\) of the ambient \(M\). At least one of those two basis vectors \(v\) is off \(\mathbb R U\). Choose one, with \(\|v\|\le R\sqrt\Delta\), \(R=C\sqrt{K/\tau}\). Then
\[
                 [P,v]=i l,\qquad 0<|l|\le NR/K .
\]
Indeed \(R<N\) for large \(N\), and \(P\) is primitive, so this short vector cannot be on \(\mathbb RP\).

Write \(v=s v_0\) with \(v_0\) primitive in \(M\). At most \(O(R^2/S_0)\) possible vectors \(v\) have \(s>S_0\). For fixed \(s\), either no vector off \(\mathbb R U\) lies in the ball of radius \(R\sqrt\Delta/s\), or that radius reaches the second successive minimum of \(M\). In the latter case tiling by a reduced fundamental parallelogram bounds the count by \(O(R^2/s^2)\). Charging each \(v\) once at cost \(O(\Delta R^2)\) bounds this case by \(O(\Delta R^4/S_0)\).

Next consider \(s\le S_0\). Use the small-prime cutoff \(z=N^{1/(1000L)}\) from the interval estimates above. The orders with \(\omega_z(i)\le3L/4\) cost \(O(\Delta K^2/(\log N)^{1/100})\). For an exceptional cofactor \(l\) with \(\omega_z(l)\le3L/4\), count the possible primitive \(v_0\). It belongs to the lattice \(M_{|l|/\gcd(l,s)}\). It also belongs to the centered convex region
\[
          \|v_0\|\le R\sqrt\Delta/s,\qquad |[P,v_0]|\le2K|l|/s .
\]
This region has area \(O(\Delta R K |l|/(Ns^2))\), by taking the disk diameter times the strip width. In a centrally symmetric convex planar region of area \(V\), a lattice of covolume \(d_0\) has \(O(1+V/d_0)\) primitive vectors. One elementary proof orders the primitive vectors around the origin. When they span the plane, adjacent rays each form a triangle of area at least \(d_0/2\), and these triangles have disjoint interiors inside the region. In the collinear case there are at most two primitive vectors. Here global primitivity implies primitivity in the indicated sublattice. Summing that area bound over \(s\le S_0\) gives
\[
          O\left(S_0+\frac{R K}{N}\log(2S_0)\right)
\]
possible orders per \(l\), since \(i\) is determined by \(s,v_0,l\). There are \(O(NR/(K(\log N)^{1/100}))\) exceptional cofactors by the interval estimate; the upper limit \(NR/K\) is \(\gg N^{1/4}\). Their weight, using \(w_i\ll\Delta K\), is at most
\[
         O\left(\frac{\Delta(NR S_0+KR^2\log(2S_0))}
                             {(\log N)^{1/100}}\right).
\]

It remains to count the exceptional values of the linear form on a possibly very thin rectangle. Complete \(U\) to a reduced basis \(U,V\), let \(\rho=\|V\|/\|U\|\ge1\), and write \(P=aU+bV,\ v=xU+yV\). All retained vectors satisfy
\[
    |x|\le X=C R\sqrt\rho,\qquad 1\le |y|\le Y_0=C R/\sqrt\rho .
\]
Here \(0<|b|\ll N/\sqrt\rho\), since \(b=0\) would give \(P=\pm U\) and bounded \(N\). If \(Y_0<1\) the rectangle has no retained vectors. Otherwise it has \(O(R^2)\) vectors, and \(X\gg N^{1/4}\) even when very few \(y\)'s are available.

For \(p\mid b\), divisibility of \(ay-bx\) by \(p\) implies \(p\mid y\). The combined first- and second-power indicators at these primes are at most \(2\omega(\gcd(y,b))\). Except on an \(O((\log N)^{-1/100})\) fraction of the nonzero \(y\)'s this is less than \(L/20\). To see this, the \(k\)-th binomial moment of \(\omega(\gcd(y,b))\) on \(1\le y\le Y_0\) is at most \((\sum_{p\mid b}1/p)^k/k!\), by counting multiples from one. Splitting the primes of \(|b|\ll N\) at \((\log N)^2\) bounds the reciprocal sum by \(O(1+\log L)\). Take \(k=\lfloor L/80\rfloor\) to bound the event \(\omega(\gcd(y,b))\ge L/40\). The same count holds for negative \(y\).

For every remaining \(y\), the primes \(p\nmid b\) have one residue class for \(x\) at each modulus composed of their prime powers. Thus the interval binomial moments apply in the long \(x\) direction. If the sum of first- and second-power indicators of \(ay-bx\) reaches \(3L/2\), the primes \(p\nmid b\) alone contribute at least \(29L/20\). Either their distinct-prime count reaches \(27L/20\), or their square-divisibility count reaches \(L/10\). In the first binomial-moment bound the denominator is now at least \((23L/20)^{\lfloor L/5\rfloor}/\lfloor L/5\rfloor!\). Since \(\log(23/20)/5>1/100\), both exceptional fractions are still \(O((\log N)^{-1/100})\). Consequently there are only \(O(R^2/(\log N)^{1/100})\) eligible exceptional vectors in total. Every order for which both \(i\) and \(l\) have more than \(3L/4\) small prime factors charges one of these. Counting each vector once costs \(O(\Delta R^4/(\log N)^{1/100})\).

Substituting \(R=C\sqrt{K/\tau}\) and the choices of \(\tau,S_0\) bounds the entire range by \(O(\Delta(K^2+N\sqrt K)/(\log N)^{1/10000})\). Both terms sum geometrically through \(D\), proving (4). Finally \(\Delta\gg\log(2d)\) by the absolute height gap and the reduced basis. A positive \(P\) therefore has split denominator weight \(\gg H(P)=\Delta N^2\) for large \(N\). Taking \(D=cN(\log N)^{1/20000}\) with \(c>0\) sufficiently small in (4) proves the claimed single-test lower bound.

## An ordinary prime on the whole rank-two group

On \(F_{19}\) take the published full basis \(T=(36,-17)/13,\ G=(3,-2)\). The positive point \(P=T+11G\) has denominator \(26770830469629104254140546433706563425249863961\), divisible exactly once by \(3169\). At this good split prime \(\phi G\) has order \(1057=7\cdot151\). In the canonical-height norm \(H(P)/\operatorname{covol}(T,G)<82\), by rational doubling intervals. A signed point \(aT+bG\) at height at most \(H(P)\) has \(|b-11a|<82\) by the area inequality. Divisibility by \(3169\) requires \(1057\mid b-11a\), so the entire group contains just \(\pm P\) among nonzero competitors passing this prime. This instance has full-group distinction with an ordinary prime, which is stronger than the generally proved strip result. [Published basis, Figure 2](https://arxiv.org/pdf/math/0703553#page=32) · [Finite-field order, integer valuation and height certificate](../code/check_829_translated_heights.py)

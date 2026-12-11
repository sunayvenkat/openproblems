# Real periods and distinct heights at one integer

Let \(n=dm^3\), with \(d>0\) cube-free. A positive rational point \(P=(a/q,b/q)\) on \(F_d:u^3+v^3=d\) gives a representation at \(n\) precisely when its reduced denominator \(q=q(P)\) divides \(m\). Use \(H(P)=\widehat h(\phi P)\) for \(\phi(u,v)=(-uv,u^3)\) on \(y^2-dy=x^3\), and write \(B(P,Q)=(H(P+Q)-H(P)-H(Q))/2\). Put \(\mathcal A=\log\overline{\mathbb Q}_{>0}\), the logarithms of positive real algebraic numbers. It is a vector space over \(\mathbb Q\).

Three consequences of the real period of \(F_1\) concern the higher-rank obstacle.

* Fix a real \(h_0\), a positive integer \(k\), a degree bound \(b\) and \(A\ge0\). At any one \(n\), at most \(O_{k,b,A}(\log(2n))\) unordered positive representations have \(e^{k(H(P)-h_0)}\) algebraic of degree at most \(b\) and absolute logarithmic Weil height at most \(A\log(2n)\). This counts **all their distinct heights together**. It includes every shift \(h_0+k^{-1}\log(u/v)\) with \(u,v\mid m\), for example. At one exact height the bound improves the earlier quadratic logarithm to a single logarithm, even across all primitive sums up to \(n\).
* On a twist of any positive rational rank, fix independent points \(G_1,\ldots,G_s\). Prescribe the classes of \(H(P+G_i)-H(P)\) modulo \(\mathcal A\). The set of rational points with those classes is empty or a translate of a group of rank at most two for \(s=1\), at most one for \(s=2\), and zero for \(s\ge3\). With \(L=1+\log m/\log(2d)\), those points contribute respectively \(O(\sqrt L\log(2L))\), \(O(L^{1/3})\), or at most one representation at \(n\). These bounds have absolute constants. There is **no degree or height restriction** on the algebraic factors in this assertion.
* Infinitely many individual integers have \(\gg(\log n)^{11/13}\) positive, globally indivisible heights whose pairwise differences lie outside \(\mathcal A\). This strengthens the earlier \(7/9\) exponent for ordinary distinct heights. Every chosen height can exceed both reduction-order cutoffs by any prescribed fixed factor.

The first two upper bounds still require a restriction on the heights or their differences. The count of unrestricted classes at an arbitrary multiplier remains open.

## The two periods act differently

Work on \(E:Y^2-Y=X^3\). Scaling the isogeny image by the positive real cube root of \(d\) identifies it with a subgroup of \(E(\mathbb R)\). Its real elliptic logarithm is taken modulo the positive primitive period \(\omega\). Write \(X=\wp(z)\), \(Y=(1+\wp'(z))/2\), so \(Y(z_P)=a^3/(dq^3)\) is rational. Let \(\eta\) be the quasi-period for \(\omega\), and set
\[
              D(z)=\sigma(z)\exp(-\eta z^2/(2\omega)).
\]
For a second primitive period \(\omega'\), the sigma transformation law and Legendre's relation give
\[
 D(z+\omega)=-D(z),\qquad D(z+\omega')=C'\exp(\kappa z)D(z),
 \qquad \kappa=\pm2\pi i/\omega .
\]
On every disk \(|z|\le R\), \(\log^+|D(z)|\ll (1+R)^2\). This follows by translating a compact fundamental parallelogram and summing the linear terms of the transformation law. The same bound holds for the entire function \(D^4Y\), since \(Y\) is elliptic and its poles on the period lattice have order three. [Weierstrass transformation formulas, §23.2](https://dlmf.nist.gov/23.2)

With a single constant \(c_*>0\) for this fixed curve, the exact height decomposition reads
\[
      e^{-H(P)}=\frac{c_*|D(z_P)|}{q(P)d^{1/3}e^{c(P)}},
      \qquad c(P)\in\{0,\tfrac14\log 3\}.                       \tag{1}
\]
It applies to signed rational points other than the origin as well. The finite-place calculation uses coprimality of \(a,b\) and \(a^3+b^3=dq^3>0\), and the remaining archimedean conjugates act by origin-preserving automorphisms. In positive rank the rational torsion is trivial. Throughout, \(\log q(P)\le H(P)+O(1)\) for signed points, \(H(P)=\log q(P)+(\log d)/3+O(1)\) for positive points, and \(H(P)\gg\log(2d)\) for nonzero points. [Exact local formula](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md#the-integer-that-lies-on-a-transcendental-graph) · [Uniform height bounds](geometry.md)

## Interpolation with a real period

Here are the two elementary estimates used below. Suppose \(x_1,\dots,x_v\) are algebraic coordinates in one field of degree at most \(b\) at each sampling point, with \(h(x_i)\le H_*\) there. The fields are allowed to vary between points. For \(D_0\) sampling points and \(M=\binom{\ell+v}{v}\ge 2b D_0\), there is a nonzero \(Q\in\mathbb Z[X_1,\ldots,X_v]\) of degree at most \(\ell\) vanishing at all the points and satisfying
\[
       \log\max(1,\|Q\|_\infty)\ll_{v,b}\ell(1+H_*)+\log(2M).    \tag{2}
\]
For a direct proof, at one point take the \(v\) leading coefficients of the primitive minimal polynomials of its coordinates and multiply them to form \(a\). Then \(\log a\ll_{v,b} H_*\), and every \(ax_i\) is an algebraic integer with all conjugates bounded by \(\exp(O_{v,b}(1+H_*))\). The field has a rational basis of algebraic integers among the monomials in the \(ax_i\) having each exponent less than \(b\). These monomials span because each coordinate satisfies its minimal polynomial. Multiply an evaluation row by \(a^\ell\), multiply by each basis member in turn and take the field trace. This produces at most \(b\) integer equations with entries of log size \(O_{v,b}(\ell(1+H_*))\). Nondegeneracy of the trace pairing makes the equations equivalent to vanishing. Pigeonholing integer coefficient vectors in a box gives (2) since there are at most \(M/2\) equations. At a further point of the same degree and height bounds a nonzero value satisfies
\[
     \log|Q(x_1,\ldots,x_v)|\ge
       -O_{v,b}\big(\ell(1+H_*)+\log(2M)+\log\max(1,\|Q\|_\infty)\big).
                                                                    \tag{3}
\]
This follows by taking the norm of \(a^\ell Q(x)\) and bounding its other conjugates.

For the analytic estimate let \(J\) be a fixed real compact interval of length less than a real period. Let \(U\) be entire and periodic with that period. If \(\log\sup_{|z|\le R}|U(z)|\le C\ell(1+R)^2+V\) and \(U\) has \(D_0\) distinct zeros on \(J\), then, uniformly on \(J\), for \(D_0/\ell\) sufficiently large,
\[
                   \log |U(x)|\le V-cD_0^2/\ell .                   \tag{4}
\]
In a disk of radius \(R/2\) centered at \(x\), the real translates of those zeros give \(\gg R D_0\) zeros once \(R\) is large. Jensen's formula in the disk of radius \(R\) subtracts at least \(\log 2\) for each of them. Take \(R\) equal to a sufficiently small constant times \(D_0/\ell\). The constants in (4) depend on \(C,J\) and the period.

## Counting algebraic shifts of one height

It suffices to work with all coprime \(0<a\le b'\) with \(N=a^3+b'^3\le X\), even across different cores, and \(h(e^{k(H(P)-h_0)})\le A\log(2X)\) of the prescribed algebraic degree. The positive oriented arc has a compact real lift away from the period lattice. Fix one of the two corrections \(c=c(P)\). On this arc, choose the sign of \(D\) so that \(F=c_*|D|\) is represented by an entire function. Alongside \(Y\) use the function
\[
      W(z)=e^{3k(h_0-c)}F(z)^{3k}.
\]
Writing \(\alpha=e^{k(H(P)-h_0)}\), equation (1) gives \(W(z_P)=N^k/\alpha^3\). Both \(Y(z_P)\) and \(W(z_P)\) belong to a field of degree at most \(b\) and have logarithmic heights \(O_{k,A}(\log(2X))\). If the set is nonempty then \(h_0\le O_{k,b,A}(\log(2X))\) by (1) on the compact arc and the bound for any conjugate of \(\alpha^{-1}\).

Take \(\ell=\lceil K\sqrt{\log(2X)}\rceil\) and \(D_0=\lfloor\binom{\ell+2}{2}/(2b)\rfloor\). Fewer than \(D_0\) points already give the claimed bound. Otherwise interpolate any \(D_0\) of them by (2), obtaining \(Q(Y,W)\). Clear the poles with \(U=D^{4\ell}Q(Y,W)\). It is entire and has real period \(2\omega\), and its growth has the form in (4) with \(V\ll_{k,b,A}\ell\log(2X)+\log(2M)\). Indeed each monomial after clearing is a product of powers of \(D,D^4Y\), a constant, and \(F\), with total exponent \(O_k(\ell)\). The abscissas \(z_P\) are distinct because the slope determines the coprime pair. On the compact arc \(|D|\) is bounded below. Since \(D_0^2/\ell\gg_b \ell^3\), (3) and (4) force the polynomial to vanish at **every** sampled point when \(K\) is sufficiently large.

Write \(r=a/b'\). Substituting \(Y=r^3/(1+r^3)\) and \(W=e^{3k(h_0-c)}(F^3)^k\) into \(Q\), then clearing \((1+r^3)^\ell\), gives a nonzero polynomial in \(r,F^3\) of degree \(O_k(\ell)\). The substitution is injective on the polynomial ring in two formal variables because \(r^3/(1+r^3)\) is nonconstant and the second indeterminate is raised to a positive power. The previously proved real intersection bound for this particular graph gives \(O_k(\ell^2)\) points. Applying it for both values of \(c\) proves the first assertion. In particular one exact height \(h\) has \(O(1+h)\) primitive positive numerator pairs globally, since (1) on this arc gives \(N\ll e^{3h}\). [Real intersection bound by two applications of Rolle's theorem](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md#why-the-exponent-is-two)

The degree and the allowed Weil height can even grow. If \(h(\alpha)\le B_0\) and \(\deg\alpha\le b\), the bound, with an absolute constant, is
\[
       O\!\left(b^4(k+1)^3\big((k+1)\log(2X)+B_0\big)\right).       \tag{4a}
\]
To track the constants, let \(H_*=C((k+1)\log(2X)+B_0)\) dominate the coordinate heights and 1. In this application \(Y\) is rational. Use \(1,aW,\ldots,(aW)^{[\mathbb Q(W):\mathbb Q]-1}\) as the trace basis in (2), where \(a\) clears \(Y,W\) as above. Then \(\log a\ll bH_*\) and the logarithms of the absolute values of their cleared conjugates are at most \(O(bH_*)\). For \(\ell\ge b\) all integer rows have log size \(O(b\ell H_*)\), giving the same bound for the log coefficient size of \(Q\). The lower bound (3) is now \(-O(b^2\ell H_*)\). The entire function has log growth at most \(C(k+1)\ell(1+R)^2+O(b\ell H_*)\), including the scale since \(k h_0\le k H(P)+bB_0\). Thus the saving in (4) is at least \(c\ell^3/((k+1)b^2)\). Take \(\ell=\lceil C' b^2\sqrt{(k+1)H_*}\rceil\) for a large absolute \(C'\), and use the absolute intersection estimate at degree \(O((k+1)\ell)\). This proves (4a).

For a fixed twist the degree and height conditions can be removed entirely when counting one class modulo \(\mathcal A\). Choose an integral Mordell–Weil basis \(e_i\). The numbers \(e^{H(e_i)}\) and \(e^{2B(e_i,e_j)}\) for \(i<j\) generate every \(e^{H(P)}\) multiplicatively. The integer exponent vectors giving algebraic products form a fixed subgroup of \(\mathbb Z^{r(r+1)/2}\). In a basis of this subgroup the products are fixed algebraic numbers. For \(H(P),H(Q)\le Y_0\), the original exponent vector of \(e^{H(P)-H(Q)}\) is \(O_d(1+Y_0)\) in norm by positive definiteness. If it belongs to the subgroup, its coordinates in the subgroup basis are also \(O_d(1+Y_0)\), by a fixed linear inverse on the span. Consequently all algebraic ratios belong to one number field depending on \(d\) and have Weil height \(O_d(1+Y_0)\). Choose \(Q\) in the occupied class and apply (4a) with \(X\ll e^{3Y_0}\). The whole class contains \(O_d(1+Y_0)\) positive points through height \(Y_0\), or \(O_d(\log(2n))\) at a single \(n=dm^3\), for every class and every multiplier. The field and constants can vary with the twist.

## The rank of a kernel of height pairings

Suppose \(G_1,\ldots,G_s\) and \(V_1,\ldots,V_j\) are each rationally independent on one twist and
\[
                     2B(G_i,V_a)\in\mathcal A
                       \quad(1\le i\le s,\ 1\le a\le j).             \tag{5}
\]
The two lists may overlap. We prove that \(s+j\le3\) when both are nonempty.

Choose real logarithms \(u_i\) of the images of \(G_i\). Consider
\[
               f_i(z)=\left(e^{H(G_i)}D(z+u_i)/D(z)\right)^4 .
\]
These meromorphic functions and \(Y(z)\) have common real period \(\omega\). They are algebraically independent over \(\mathbb C\). Under translation by \(\omega'\) the monomial \(f_1^{a_1}\cdots f_s^{a_s}\) acquires the factor \(\exp(4\kappa\sum_i a_i u_i)\). Two such factors can coincide only if an integral multiple of a nonzero integral combination of the \(G_i\) is zero, contrary to independence. Successive translates of a polynomial relation now give an invertible Vandermonde matrix for its monomials in the \(f_i\). Each coefficient polynomial in \(Y\) must vanish identically, and \(Y\) is nonconstant.

For every point for which the terms are finite, (1) gives the exact real value
\[
    f_i(z_P)= e^{-8B(P,G_i)}
       \left(\frac{q(P+G_i)}{q(P)}\right)^4
                        e^{4(c(P+G_i)-c(P))}.                         \tag{6}
\]
The last factor belongs to \(\{1,3,1/3\}\). Sample \(P=\sum_a t_a V_a\), \(0\le t_a<S\), on a fixed closed real interval \(J\) of positive length avoiding the origin and the \(-u_i\) modulo \(\omega\). There are \(\gg S^j\) distinct sample points for all large \(S\). Rotation by \(V_1\) is irrational and its frequencies on an interval converge uniformly in the initial rotation, as follows by approximating the interval from below by a continuous function and then a trigonometric polynomial. Independence and the finite isogeny kernel give distinct real points. By (5) all sampled coordinates \(Y,f_1,\ldots,f_s\) are in one fixed number field. Their logarithmic heights are \(O(S^2)\). The exponential factors in (6) have height \(O(S)\) by bilinearity. Both denominators have logs \(O(S^2)\) by the signed height bound. On \(J\), \(Y=a^3/(dq^3)\) is bounded in absolute value and has rational denominator dividing \(dq^3\), giving the same logarithmic height bound.

Assume \(j-1>j/(s+1)\). At an arbitrarily large integer \(N\), take \(\ell\asymp N^{j/(s+1)}\) with sufficiently large constant that (2) applies to the whole sample at \(N\). It gives a nonzero \(Q(Y,f_1,\ldots,f_s)\) with log coefficient size \(O(\ell N^2)\). Its entire numerator \(U=D^{4\ell}Q\) has real period \(\omega\) and log growth at most \(C\ell(1+R)^2+O(\ell N^2)\). The entire factors used here are \(D^4,D^4Y,D^4f_i=e^{4H(G_i)}D(z+u_i)^4\).

If \(Q\) vanishes on the sample at \(S\ge N\), (4) gives \(\log|U(x)|\le O(\ell N^2)-c S^{2j}/\ell\) throughout \(J\). A nonzero value on the sample at \(2S\) would be at least \(\exp(-O(\ell S^2))\) by (3) and \(\min_J|D|>0\). For every \(S\ge N\), \(S^{j-1}/\ell\) is arbitrarily large once \(N\) is large. The two bounds are incompatible. Induction at \(N,2N,4N,\ldots\) gives infinitely many zeros in the compact interval, contradicting the algebraic independence just proved. This excludes \(j\ge3,s\ge1\) and \(j=s=2\). Exchanging the lists also excludes \(s\ge3,j\ge1\), proving the assertion.

For prescribed difference classes the difference of two points in the fiber satisfies (5) against each \(G_i\). This gives the stated fiber ranks. The bounds at one multiplier follow from the rank-one and rank-two denominator estimates on an affine translate. In the rank-two argument the covering balls live in the affine plane and all their differences live in its parallel rank-two lattice, with the same absolute minimum spacing. Both estimates therefore apply to the entire fiber in arbitrary ambient rank. [Denominator packing proof](geometry.md#proof-of-the-upper-bounds) · [Rank-one translate bound](Heights%20above%20the%20local%20order%20cutoffs.md#the-bound-for-an-arbitrary-translate)

Another application counts many lines at once. For one \(G\ne0\), all \(P\) with \(B(P,G)\in\mathbb Q H(G)+\mathcal A\) lie in a subgroup of rank at most three, since its image modulo \(\mathcal A\) has dimension at most one. This includes every point on every translate of \(\mathbb Z G\) on which two different indices give equal heights, by expanding \(H(P+iG)-H(P+jG)\). The rank-three denominator bound thus gives \(O(L^{3/4})\) positive points on the union of all these translates. It also holds for any one translate of this subgroup.

On any rational plane, at most two unsigned rational directions can contain a nonzero point with \(e^{H(P)}\) algebraic. Indeed the classes of the three coefficients of the binary height form, modulo \(\mathcal A\), cannot all be zero by (5) with both lists equal to a basis. A rational linear functional on their span therefore gives a nonzero binary quadratic, with at most two projective roots. For a numerical input take \(n=175959000=19\cdot210^3\). On \(F_{19}\) put \(T=(36,-17)/13,\ G=(3,-2)\). The three directions \(2G,T+G,T+2G\) give respectively
\[
              552^3+198^3=525^3+315^3=70^3+560^3=175959000 .
\]
These are all the positive unordered representations, by enumerating the cubes through \(560^3\). At least one of the three points has transcendental \(e^{H(P)}\). Which one remains undetermined. Integer-doubling intervals certify that \(T,G\) are independent and the three heights are different. [Arithmetic certificate](../code/check_829_translated_heights.py) · [Published basis, Figure 2](https://arxiv.org/pdf/math/0703553#page=32)

## Many heights even modulo logarithms of algebraic numbers

Fix a rank-\(r\) lattice \(\Lambda\) on one twist, with \(r\ge5\). Rescale its canonical norm by its minimum nonzero length, and write \(B_R\) for the ball of radius \(R\ge2\) in that norm. We claim that
\[
  \#\{(u,v)\in(\Lambda\cap B_R)^2:B(u,v)\in\mathcal A\}
                            \ll_r R^r.                                \tag{7}
\]
Pairs involving zero cost \(O_r(R^r)\). For each unsigned primitive direction \(u\), its kernel \(K_u=\{v:B(u,v)\in\mathcal A\}\) is saturated and has rank at most two. For a plane kernel write \(\Delta_u\) for its covolume in the rescaled norm. Every such covolume is at least \(\sqrt3/2\) by reduction of a planar basis.

We first bound the sum of the reciprocal covolumes:
\[
     S(A)=\sum_{\substack{u\ {\rm primitive},\ \|u\|\le A\\
                         \operatorname{rank}K_u=2}}1/\Delta_u
                      \ll_r A^{r-2}\qquad(A\ge1).                    \tag{8}
\]
Each direction in this sum with \(\Delta_u\le b\) has a primitive \(v\in K_u\) of length at most \(C\sqrt b\), by a reduced basis and saturation. Now reverse the roles: \(u\in K_v\). A kernel of rank at most one allows at most one primitive unsigned \(u\). A plane kernel allows \(O(1+A^2/\Delta_v)\). Indeed, if the ball contains two independent vectors, a reduced basis has both lengths \(O(A)\) and counting its coefficients gives \(O(A^2/\Delta_v)\) total vectors. Otherwise all its primitive vectors in the ball have the same unsigned direction. Packing in the ambient lattice bounds the number of candidate \(v\)'s by \(O_r(b^{r/2})\), for \(b\ge\sqrt3/2\). Consequently
\[
  \#\{u:\|u\|\le A,\ \operatorname{rank}K_u=2,\ \Delta_u\le b\}
                \ll_r b^{r/2}+A^2 S(C\sqrt b),                       \tag{9}
\]
where the count uses primitive unsigned \(u\), and \(S(x)=0\) for \(x<1\).

Here the small partner \(v\), common to all multiples of \(u\), lets us apply the same estimate at a smaller radius. Choose \(\delta>0\) small in terms of \(r\). Terms of (8) with \(\Delta_u>\delta A^2\) cost \(O_r(\delta^{-1} A^{r-2})\) by ordinary packing. Split the rest into dyadic intervals \(b/2<\Delta_u\le b\), with \(b\le2\delta A^2\). In (9) take \(C\sqrt{2\delta}\le1/2\) and assume the bound \(S(x)\le K x^{r-2}\) through \(A/2\). Summing (9) divided by \(b/2\) gives
\[
 S(A)\le C_r\big(\delta^{-1}+\delta^{(r-2)/2}
                         +K\delta^{(r-4)/2}\big)A^{r-2}.
\]
Both dyadic sums are increasing geometric series since \(r>4\). Choose \(\delta\) so the coefficient of \(K\) is below \(1/2\), and then \(K\) large enough for the other terms and the bounded initial range. Induction on dyadic radii proves (8). The normalization gives uniform constants even for arbitrarily different successive minima.

For a direction \(u\) whose partners in \(B_R\) span a plane, there are \(O(R/\|u\|)\) first entries and \(O(R^2/\Delta_u)\) partners for each. By (8) their total is
\[
       \ll R^3\sum_{\substack{\|u\|\le R\\\operatorname{rank}K_u=2}}
                        \frac1{\|u\|\Delta_u}
          \ll_r R^3\sum_{\substack{a\ll R\\a\ {\rm dyadic}}}a^{r-3}
          \ll_r R^r .
\]
Interchange the entries to handle a plane at the other end. The remaining projective incidences form a matching, allowing self-pairs. Cauchy–Schwarz bounds the contribution of all their multiples by \(O(\sum_{\|u\|\le R}(R/\|u\|)^2)=O_r(R^r)\) over primitive directions. This proves (7).

For any \(T\subset\Lambda\cap B_R\) there are at least \(c_r |T|^2/R^r\) distinct classes of heights modulo \(\mathcal A\). A pair \(P,Q\) with \(H(P)-H(Q)\in\mathcal A\) maps injectively to \((P-Q,P+Q)\) counted in (7) at \(2R\). Cauchy–Schwarz on the class sizes gives the bound. In particular a subset of size \(\gg R^r\) already occupies \(\gg R^r\) classes.

This forces a lower bound on any ordinary prime that could witness a typical height. On a fixed twist of rank \(r\ge5\), take the positive shell \(Y\le H<2Y\). Assign each prime any one real number, for example the global minimum \(h_{d,p}\) of its signed denominator subgroup when that minimum exists. For primes \(p\le x\), at most \(O_d(Y^{r/4}\sqrt{\pi(x)})\) points in the shell can agree with an assigned number modulo \(\mathcal A\), by the preceding inequality. For \(x=o(Y^{r/2}\log Y)\) this is \(o_d(Y^{r/2})\) by Chebyshev's prime-counting bound. The positive shell has \(\gg_d Y^{r/2}\) points by real equidistribution and lattice counting. Even an algebraic logarithm of arbitrarily large degree and height therefore fails to match a smaller prime's minimum for a density-one set. This is a necessary size condition on a witness, independent of whether any such prime exists.

This gives a sharp upper and lower exponent for an actual set of primitive-divisor witnesses. Fix a twist of rank \(r\ge5\). Assign each good split level \(p^{2^j}\) to its first **positive** point in height order, breaking ties by the ordered primitive numerators. Call \(w(P)\) the sum of \(2^j\log p\) for levels assigned to \(P\). For a sufficiently small fixed \(\tau_d>0\), the maximum number of distinct classes \(H(P)\bmod\mathcal A\) at a single \(dm^3\), subject to \(w(P)\ge\tau_d H(P)\) and \(\log m\le T\), is
\[
                              \asymp_d T^{r/(r+2)}
                         \qquad (T\longrightarrow\infty).
\]
For the upper bound all these points together have total height at most \(2\log m/\tau_d\), since the geometric sum of assigned weights at a prime is at most twice its weight in \(m\). The lattice ball bound gives total height \(\gg_d M^{1+2/r}\) for \(M\) different points. For the lower bound the positive-minimum theorem supplies \(\gg_d Y^{r/2}\) such owners through height \(Y\). The preceding class count gives \(\gg_d Y^{r/2}\) different classes among them. Their lcm has log \(O_d(Y^{1+r/2})\), so take \(Y=c_d T^{2/(r+2)}\). Under rational \(abc\) the same statement holds for good split ordinary primes assigned to their first positive point. In the separate full signed ordering, the existing density-one theorem for a level with at most \(\lceil\sqrt{\log(2+H(P))}\rceil\) earlier-or-tied signed points also has density one among the different positive height classes in a fixed shell: exceptional points are \(o_d(Y^{r/2})\), and the total number of classes is \(\gg_d Y^{r/2}\). This last statement counts classes having at least one qualifying representative. [Positive minima and earlier signed occurrences](Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md#a-positive-proportion-attain-a-genuine-minimum)

Use the rank-eleven twist \(d=13293998056584952174157235\). In a saturated rank-eleven summand, the box with all basis coefficients in \([R,2R)\) contains \(\gg_d R^{11}\) globally indivisible points on a fixed positive oriented arc. The proof combines primitivity of the coefficient vector with equidistribution of an irrational real rotation. Their heights are \(\asymp_d R^2\), and the box lies in a normalized ball of radius \(O_d(R)\). Select \(\lfloor\delta_0 R^{11}\rfloor\) different classes modulo \(\mathcal A\) before clearing any denominators, where \(\delta_0>0\) is sufficiently small. For their lcm \(m\), \(n=dm^3\) tends to infinity and \(\log n\ll_d \delta_0 R^{13}\) for large \(R\). This gives the exponent \(11/13\). The pair cutoff is \(O_d(1+(\log n)^{2/13})\), at most \(O_d(1+\delta_0^{2/13}R^2)\). Thus for any prescribed fixed factor we may choose \(\delta_0\) so that every selected height exceeds the cutoff by that factor. The triple cutoff is bounded on this twist. Covering one representative apiece of the selected **exact** heights takes \(\gg_{d,\delta_0}(\log n)^{10/13}\) affine rational lines, since each line contains \(O_d(R)\) points through height \(O_d(R^2)\). Selecting only \(\asymp R^{10}\) classes instead gives exponent \(5/6\) and even a growing factor \(\gg_d(\log n)^{1/78}\) above the pair cutoff. [Positive primitive box and local-order bounds](Heights%20above%20the%20local%20order%20cutoffs.md#how-much-weight-can-have-small-local-image) · [Elkies and Rogers, rank-eleven construction](https://arxiv.org/abs/math/0403116)

### Prescribing many primes that have already occurred

For any fixed \(s,k\ge1\), the same rank-eleven construction gives infinitely many \(n\) with \(\gg_{s,k}(\log n)^{11/13}\) globally indivisible positive heights in different classes modulo \(\mathcal A\), **all agreeing at the same \(s\) good split denominator primes with \(k\) strictly earlier positive heights represented at that very integer**. Agreement includes the exact exponent \(e\) and the oriented root \(a/b\bmod p^{3e}\). The earlier heights can also be chosen in different classes modulo \(\mathcal A\).

To obtain the primes, take two members \(T,G\) of a basis of the saturated summand. Every \(T+jG\) is globally indivisible. Start at a positive point of this translate and fix its denominator valuations at the primes dividing \(3d\). Any finite list of such local conditions can be kept on an arithmetic progression of \(j\): at an affine seed both exact valuations and prescribed finite-precision ratios with unit denominator are locally constant. An open subgroup of the local elliptic group contained in a given identity neighborhood has finite index by compactness. Multiplication by that index puts every point into it. The resulting progression contains positive points of arbitrarily large height by irrational real rotation. Their split denominator weight is \(\gg H(P)\), so one of their good split primes lies outside the finite list with frozen valuations. Add it, freeze the new seed's exact depth and root there, and repeat \(s\) times. The primes can even be chosen above any prescribed fixed threshold by freezing the smaller ones at the start. [Split weight and local congruence construction](Primes%20first%20occurring%20on%20several%20rational%20lines.md)

For the final positive seed \(P_0\), also freeze all prime divisors of \(q(P_0)\) at their exact depths. The same local argument fixes the data throughout a coset \(P_0+M\Lambda\) in the rank-eleven summand. This coset still has \(\gg_M R^{11}\) primitive positive points in the box. No prime dividing \(M\) divides every seed coefficient. For the remaining primes the usual finite residue sieve and the tail \(\sum_{\ell>K}\ell^{-11}\) give positive density, with the positive real arc imposed in each retained residue class. Restrict to an arc with \(0<a<b\) for the high and earlier points so their numerator ordering agrees; the seed may use either ordering when specifying its local ratios. Bound (7) supplies \(\gg_M R^{11}\) different height classes in the coset. Take \(k\) such points in a fixed box for the earlier heights, then take the high points in boxes with \(R\) tending to infinity. Include the \(k\) earlier denominators in the lcm. Their fixed cost leaves \(\log n\ll_{s,k}R^{13}\), and proves the assertion. This example fixes arbitrarily many old primes while allowing further prime divisors of the new denominators.

For the uniform primitive-divisor proposal, the single-logarithm bound would give \(O(\omega(m)\log(2n))\) above the postulated cutoff if every such point attains a prime minimum. More generally, one could allow the exponential of its height difference from that minimum to have bounded degree and logarithmic Weil height \(O(\log(2n))\). Neither form of the prime-minimum assertion has been established in unrestricted rank. The lower construction shows that any covering by the latter algebraic shifts sometimes needs at least \(\gg(\log n)^{11/13}\) centers, even if the centers are arbitrary real numbers.

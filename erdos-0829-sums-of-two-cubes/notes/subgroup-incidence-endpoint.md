# What the denominator subgroups must do at the rank-two endpoint

Write \(n=dm^3\) with \(d>0\) cube-free, \(t=\log(2d)\), \(L=1+\log(m)/t\). Let \(\Lambda=\phi F_d(\mathbb Q)\) on \(Y^2-dY=X^3\), with \(N(v)=\widehat h(v)/t=\|v\|^2\). Its minimum nonzero length has an absolute positive lower bound in positive rank. A positive represented point has common reduced denominator \(q\mid m\). For every level \(p^e\mid m\) give the formal subgroup \(H_{p,e}\subset\Lambda\) weight \(\mu_{p,e}=(\log p)/t\). Write \(F_m(v)=\sum_{H\ni v}\mu_H\). The total weight is at most \(L\). The height comparison gives, for all \(v\ne0\),

\[
 F_m(v)\le N(v)-\frac{\log d}{3t}+O(1/t).
\]

For a represented \(v\) there is equality up to the same bounded error and \(F_m(v)=\log(q)/t\). The absolute constants allow \(F_m(v)\ll N(v)\) for every \(v\ne0\). The final section below gives the optimal exponent in every fixed dimension for a system in which all denominators are ideals of one number field. The first two sections concern the actual rational elliptic curves. [Height and denominator calculation](geometry.md)

## A large prime-power contribution gives the optimal counting exponent

Put \(b=(\log d)/3\) and take \(0<\delta\le1\). In rational rank \(r>0\), the number of ordered positive representations satisfying

\[
 b+\max_{p\mid q}v_p(q)\log p\ \ge\ \delta(b+\log q)
\]

is at most \((C/\sqrt\delta)^r L^{r/(r+2)}\), with \(C\) absolute and the empty maximum equal to zero. The result also applies with \(\delta/s\) if the \(s\) largest prime-power contributions together with \(b\) account for fraction \(\delta\). There is no condition on the number of different prime powers across the counted points.

Points with \(N(v)\le C_1/\delta\) number at most \((C/\sqrt\delta)^r\) by packing. For every remaining point, \(b/t\le1/3\) and the positive height comparison give a prime with \(v_p(q)(\log p)/t\gg\delta N(v)\). Assign the point to the pair \((p,e)\) with \(e\) the largest power of two at most \(v_p(q)\). Its weight \(w=e(\log p)/t\) controls \(N(v)\ll w/\delta\). Every nonzero vector in \(H_{p,e}\) has squared norm \(\gg w\), since it belongs to the first \(e\) levels at \(p\). Packing in this subgroup gives at most \((C/\sqrt\delta)^r\) assigned points. The sum of \(w\) over all the available pairs is at most \(2\log(m)/t\). The total squared norm of the assigned points is therefore at most \(C^{r+1}\delta^{-1-r/2}L\).

For \(M\) distinct nonzero vectors in the normalized ambient lattice, the \(j\)-th smallest length is at least \(c j^{1/r}\) by the centered ball packing bound. Their total squared norm is consequently at least \(c' M^{1+2/r}\) with absolute \(c'>0\). Combining these estimates proves the assertion. In particular, if a rank-two fiber has \(K\sqrt L\) points, at least half must have \((b+\max_p v_p(q)\log p)/(b+\log q)\ll1/K\), whenever \(K\) exceeds an absolute constant.

## A sufficient estimate for the full rank-two endpoint

Write \(A=\operatorname{covol}(\Lambda)\gg1\) in rank two, \(D_H=A[\Lambda:H]\), and fix one shortest nonzero vector \(s_H\) in each local kernel. The following statistic uses **all** formal levels at **all** rational primes, independently of the chosen multiplier. For \(1\le U\le Y\), let \(B_\eta(Y,U)\) count lattice vectors with \(Y\le N(v)<2Y\) for which

\[
 \sum_{\substack{H\ni v,\ D_H\le U\\v\text{ primitive in }H,\ v\ne\pm s_H}}\mu_H\ge\eta Y.
 \tag{1}
\]

Here primitive in \(H\) means that \(v\notin kH\) for every integer \(k\ge2\). There is an absolute \(\eta>0\) such that either of the following estimates would imply \(R(dm^3)\ll\sqrt L\), uniformly when its implied constant is uniform in the twist:

\[
 B_\eta(Y,U)\ll\frac{U/A}{(1+\log(Y/U))^{2+\varepsilon}},\qquad
 B_\eta(Y,U)\ll (U/A)(U/Y)^\sigma,
 \tag{2}
\]

for any fixed \(\varepsilon>0\) or \(\sigma>0\), respectively. The unconditional bound supplied by the individual height estimates is \(B_\eta(Y,U)\ll_\eta U/A\). Thus (2) asks how often small-index kernels jointly supply order \(Y\) weight to one direction. It permits the total weight of all kernels of index up to \(I\) to reach its full \(O(AI^2)\) upper bound.

To prove the reduction, write \(v=h u\) with \(u\) primitive in \(\Lambda\) and \(h\ge1\). All the weight at \(v\) coming from kernels in which \(v\) is imprimitive is at most

\[
 \sum_{p\mid h}F_m(v/p)\le N(v)\sum_{j\ge2}j^{-2}+O(\omega(h)/t).
\]

Since \(\sum_{j\ge2}j^{-2}<0.65\) and \(N(v)\gg h^2\), every represented \(v\) above an absolute squared norm receives at least \(cN(v)\) from kernels in which it is primitive. This uses the coefficient one in the height estimate. If a primitive \(v\in H\) is parallel to \(s_H\), it equals \(\pm s_H\). The number of represented points receiving at least \(cN(v)/3\) from their shortest-vector incidences is \(O(\sqrt L)\), since

\[
 \sum_H\frac{\mu_H}{\|s_H\|^2}\ll\sqrt L.
\]

Indeed kernels whose shortest length is at most \(T\) have total weight \(O(T^4)\), by summing the individual height bound over the \(O(T^2)\) nonzero vectors of length at most \(T\). Splitting the dyadic sum at \(L^{1/4}\) proves the display for the selected levels of \(m\).

For an individual \(H\), the number of its primitive vectors \(v\ne\pm s_H\) with \(N(v)<2Y\) is \(O(Y/D_H)\). If any such vector occurs, it and \(s_H\) are independent, so both successive minima are \(O(\sqrt Y)\); the fundamental parallelogram of a reduced basis has diameter \(O(\sqrt Y)\), and area comparison proves the bound. Also \(\sum_{D_H\le U}\mu_H\ll U^2/A\) for the full family. For completeness, a reduced basis of lengths \(a\le b\) has \(A\asymp ab\). For \(V=U/A\ge b/a\), take a box of more than \(V\) lattice vectors with side counts \(O(1+\sqrt{AV}/a)\) and \(O(1+\sqrt{AV}/b)\). For \(1\le V<b/a\), use the first \(\lfloor V\rfloor+1\) multiples starting at zero of a shortest vector. In both cases the box has \(O(V)\) nonzero differences of squared norm \(O(AV)\). Every quotient of order at most \(V\) identifies two box vectors, and summing their possible differences' full denominator weights proves the claim. If \(V<1\) there are no such kernels. Partial summation yields \(\sum_{D_H\le U}\mu_H/D_H\ll U/A\). Multiplying by \(Y\), dividing by \(\eta Y\), and using the individual vector count proves the stated unconditional bound for (1).

Now take \(X=\sqrt L\) and discard the \(O(X)\) vectors of squared norm at most \(X\), together with the shortest-vector exceptions. In shell \(Y_j=2^jX\) use cutoff \(U_j=(j+1)X\), \(j\ge0\). Choose \(\eta>0\) small relative to \(c\). A remaining represented point either counts toward \(B_\eta(Y_j,U_j)\), or gets weight at least \(\eta Y_j\) from its primitive nonshortest incidences at \(D_H>U_j\). For such a kernel its contribution to the latter count in each shell is \(O_\eta(\mu_H/D_H)\). At most \(D_H/X\) shells have \(U_j<D_H\). Summing the latter contribution over the levels of \(m\) therefore gives \(O(L/X)\). The first estimate of (2) sums to \(O(X/A)\), by convergence of \(\sum_{j\ge2}j^{-1-\varepsilon}\); the second estimate implies the first with another constant. This proves the square-root conclusion under (2).

## All growing formal levels at good split primes already satisfy the endpoint

This section can use the smaller \(L_+=1+\log(m_+)/t\), where \(m_+\) is supported on primes \(p\equiv1\bmod 3\). At a good split prime \(p\) write \(I_e=[\Lambda:H_{p,e}]\) and \(N_p=\#E_d(\mathbb F_p)\). Here \(p\ge7\) and \(p\nmid N_p\). The point \((0,0)\) has order three, while the Hasse interval for \(N_p\) contains no multiple of \(p\) other than \(p\). Set \(h_p\ge1\) equal to the smallest formal depth of a nonzero element of \(N_p\Lambda\), using the formal logarithm. The group \(N_p\Lambda\) has positive rank and lies in the formal group, so this minimum exists. Since \(p\nmid N_p\), multiplication by \(N_p\) annihilates the finite reduction group and preserves all orders in the \(p\)-primary part. The ordinary reduction image has order \(I_1\). The formal logarithm on \(E_1(\mathbb Q_p)\) identifies \(E_e\) with \(p^e\mathbb Z_p\), so the local index is exactly

\[
 I_e=I_1 p^{\max(0,e-h_p)}.
\]

For \(e\le h_p\) the nested kernels of index \(I_1\) all equal the ordinary reduction kernel \(H_{p,1}\). At every later level the index increases by a factor \(p\). [Silverman, Theorem IV.6.4 and Proposition VII.2.2](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For the collection of *all* these growing levels in \(m_+\),

\[
 \sum_{\rm growing}\frac{\mu_{p,e}}{I_e}
 \le \frac1t\sum_{p\mid m_+}\frac{\log p}{p-1}
 \ll (1+\log(2L_+))^2 .
\]

For \(m_+>1\), split the sum at \(D=\max(2,\log m_+)\). Above \(D\) it is at most \(2\log(m_+)/D\) before dividing by \(t\). Below \(D\) compare with \(\sum_{2\le k\le D}(\log k)/(k-1)\ll(1+\log D)^2\). The displayed bound uses \(t\ge\log 2\) and \(\log m_+\le t L_+\).

Represented points outside an absolute ball have \(N(v)\ll L_+\), by the split part of the positive denominator estimate. Planar lattice summation bounds the total normalized growing incidence on them by

\[
 \sum_{\substack{v\ne0\\N(v)\ll L_+}}
 \frac{1}{N(v)}\sum_{\substack{H\ni v\\\rm growing}}\mu_H
 \ll \sum_{\rm growing}\frac{\mu_H}{\|s_H\|^2}
       +\frac{\log(2L_+)}{A}\sum_{\rm growing}\frac{\mu_H}{I_H}
 \ll \sqrt{L_+}.
\]

The first term follows from the shortest-vector calculation above with total chosen mass at most \(L_+\), and the polylogarithmic second term is \(O(\sqrt{L_+})\) since \(A\gg1\). Thus only the ordinary kernels \(H_{p,1}\) can still cost the logarithm at split good primes. The weight to assign one such kernel is \(\min\{v_p(m),h_p\}(\log p)/t\). In particular the previously derived CM bound remains true after replacing the total exceptional-prime budget \(L_b\) by just the sum of these ordinary-kernel weights at the exceptional primes. Criteria involving the invariant factors or the relative positions of generators can be imposed solely on the ordinary images, even for unrestricted multiplier exponents. [Planar reciprocal sum, split denominator bound, and treatment of bad split primes](cm-denominator-nets.md)

Let \(\omega_b\) be the number of distinct split primes of good noncyclic reduction dividing \(m\). This gives the unconditional arithmetic bound

\[
 R(dm^3)\ll \sqrt{L_+}+\omega_b\log(2L_+).
\]

Indeed the aggregate weight \(w_p=\min\{v_p(m),h_p\}(\log p)/t\) is bounded by \(C\|s_{H_{p,1}}\|^2\), by testing this one shortest vector in its kernel. Planar Minkowski gives \(\|s_{H_{p,1}}\|^2\ll A I_1\). Each of the \(\omega_b\) remaining ordinary kernels therefore contributes \(O(1)\) to \(\sum w_p/(A I_1)\). The reciprocal-squared-length estimate quoted above disposes of their shortest-vector terms together in \(O(\sqrt{L_+})\). The same argument bounds the combined weight of all primes with an identical ordinary kernel by testing its shortest vector once, so the number of distinct ordinary kernels can replace \(\omega_b\) in the bound. All other split primes have the sharper CM estimate. Hence the square-root endpoint holds if \(\omega_b\ll\sqrt{L_+}/\log(2L_+)\), independently of the prime sizes, multiplicities, and quotient orders. In particular it holds if all these exceptional primes are at most \(C\sqrt{L_+}\) for a fixed \(C\). Here the elementary Chebyshev bound \(\pi(z)\ll z/\log(2z)\) follows by observing that every prime in \((k,2k]\) divides \(\binom{2k}{k}\) and summing dyadically.

## When the reductions of two generators have bounded intersection

Fix a reduced Mordell–Weil basis \(P,Q\) in rank two. In any selected collection of the levels of \(m\), suppose

\[
 \big|\langle P\bmod H\rangle\cap\langle Q\bmod H\rangle\big|\le B.
 \tag{3}
\]

For each fixed \(\eta>0\), at most \(O_{B,\eta}(\sqrt L)\) represented points receive at least \(\eta N(v)\) from this collection. There is no restriction on the number, sizes or prime factors of its quotient orders. In particular the full rank-two square-root bound holds for multipliers satisfying (3) at every level, or at the exceptional split levels after applying the existing CM estimate to the other levels. The conclusion also applies when the levels are partitioned among a bounded number of bases with uniformly bounded angle distortion and each part satisfies (3) in its assigned basis. [The CM estimate and its exceptional levels](cm-denominator-nets.md)

Write \(a=\|P\|\), \(b=\|Q\|\), so \(A\asymp ab\) and \(N(xP+yQ)\asymp a^2x^2+b^2y^2\) with absolute constants. For \(H\), let \(i\mathbb Z,j\mathbb Z\) be its two coordinate projections and \(Z_{i,j}=i\mathbb Z\times j\mathbb Z\). If \(s\) is the intersection order in (3), then \([Z_{i,j}:H]=s\). In fact, if the orders of \(P,Q\bmod H\) are \(u,w\), then \(i=u/s,\ j=w/s\) and \([\Lambda:H]=uw/s\). Thus \(sZ_{i,j}\subset H\subset Z_{i,j}\).

For fixed \(i,j,s\), every such \(H\) contains \(siP\) and \(sjQ\). The all-vector height upper bound controls their total weight by \(O(s^2\min(a^2i^2,b^2j^2))\). After enlarging each \(H\) to its coordinate rectangle, the aggregate weight \(w_{i,j}\) therefore satisfies

\[
 w_{i,j}\ll B^3 Aij,\qquad \sum_{i,j}w_{i,j}\le L.
 \tag{4}
\]

Points on the two axes contribute \(O(\sqrt L)\) since \(N(v)\ll L\) and the minimum is bounded below. Consider vectors off both axes in shell \(Y\le N(v)<2Y\). A rectangle \(Z_{i,j}\) has \(O(Y/(Aij))\) of these, by counting the nonzero multiples separately in \(|x|\ll\sqrt Y/a,\ |y|\ll\sqrt Y/b\). The bound applies even when one side contains no such multiple.

For \(T\ge1\), the number getting weight \(\ge\eta Y/2\) from rectangles with \(Aij>Y/T\) is \(O_\eta(LT/Y)\), by this count. At a vector with \(i\mid x,\ j\mid y\), put \(u=|x|/i,\ w=|y|/j\). If \(Aij\le Y/T\), then \(Aij/Y\ll(uw)^{-1}\) as well. By (4),

\[
 \frac1Y\sum_{\substack{i\mid x,\,j\mid y\\Aij\le Y/T}}w_{i,j}
 \ll B^3 T^{-1/2}D_{1/2}(|x|)D_{1/2}(|y|),
 \qquad D_\gamma(n)=\sum_{k\mid n}k^{-\gamma}.
\]

For every fixed positive integer \(h\), \(\sum_{n\le z}D_{1/2}(n)^h\ll_h z\). Indeed, expand the power and count common multiples by \(z/\operatorname{lcm}(k_1,\ldots,k_h)\); the resulting Euler factor at \(p\) is \(1+O_h(p^{-3/2})\). Applying this twice in the coefficient rectangle gives a bound \(O_{B,\eta,h}((Y/A)T^{-h/2})\) for the count heavy in the remaining rectangles. Set \(X=\sqrt{AL}\). Below squared norm \(X\) the off-axis count is \(O(X/A)\) by the same coordinate rectangle. Above it take \(Y=XV,\ T=\sqrt V,\ V=2^j\). The two estimates are \(O((X/A)V^{-1/2})\) and \(O_{B,\eta,h}((X/A)V^{1-h/4})\). With \(h=5\) both sum to \(O_{B,\eta}(\sqrt{L/A})\). This proves (3)'s consequence uniformly in the shape of the reduced basis.

A weighted form allows unbounded intersection orders \(s_H\). For every fixed \(\tau>0\), the number of off-axis points receiving at least fraction \(\eta\) of their squared norm from a family \(\mathcal H\) is

\[
 \ll_{\tau,\eta} A^{-1/2}
       \left(\sum_{H\in\mathcal H}\mu_H\,s_H^{3+\tau}\right)^{1/2}.
\]

For details, first use \(0<\gamma<1\) instead of \(1/2\). On the small rectangles, \(Aij/Y\ll T^{-(1-\gamma)}(uw)^{-\gamma}\). The moments of \(D_\gamma\) stay bounded by the same Euler product. For a family of mass \(M>0\), intersection orders at most \(B\), and incidence threshold \(\theta Y\), put \(T_0=(C_\gamma B^3/\theta)^{1/(1-\gamma)}\), \(X=(AMT_0/\theta)^{1/2}\), \(T=T_0\sqrt V\). The two dyadic counts above, in units of \(X/A\), are \(O(V^{-1/2})\) and \(O_\gamma(V^{1-h(1-\gamma)/2})\); choose \(h>2/(1-\gamma)\). The off-axis count is consequently

\[
 \ll_\gamma \sqrt{M/A}\,B^{3/(2(1-\gamma))}
       \theta^{-(2-\gamma)/(2(1-\gamma))}.
\]

Partition the levels by \(2^j\le s_H<2^{j+1}\), with masses \(M_j\), and assign thresholds \(\theta_j=c\eta/(j+1)^2\) that sum to \(\eta\). Choose \(\gamma>0\) such that \(3/(1-\gamma)<3+\tau\). The sum over \(j\) converges by Cauchy–Schwarz applied to \((M_j2^{j(3+\tau)})^{1/2}\) and an exponentially decaying factor times a fixed power of \(j+1\). This proves the weighted form. It gives the rank-two endpoint whenever this weighted moment at the exceptional levels is \(O(L)\), uniformly even if their maximum intersection order grows.

There is a smaller count for levels whose quotient has invariant factors \(a_H\mid b_H\) with \(b_H/a_H\le B\). A represented vector getting at least \(\eta N(v)\) from these levels belongs to a set of size \(O_\eta(B^2L^{1/3})\). To see this, write \(v=k u\) with \(u\) primitive, and fix a shortest primitive \(u_0\in\Lambda\) of length \(\lambda\). For \(H\ni v\) one has \(a_H\mid k\) and \(b_H\Lambda\subseteq H\), by Smith form. Consequently \(j k u_0\in H\) for \(j=b_H/a_H\). Summing \(F_m(j k u_0)\ll j^2 k^2\lambda^2\) over \(1\le j\le B\) shows \(\|u\|\ll_\eta B^{3/2}\lambda\). For each primitive direction \(u\), the earlier primitive-in-the-kernel estimate bounds the sum of \(k^2\|u\|^2\) over the represented positive multiples by \(O(L)\), apart from boundedly short points. Indeed the kernel weight with \(k u\) primitive in \(H\) is supported on levels where the order of \(u\bmod H\) equals exactly \(k\), disjoint for different \(k\). The number of these multiples is \(O((L/\|u\|^2)^{1/3})\). In dimension two, packing and dyadic summation up to \(T\lambda\) give \(\sum\|u\|^{-2/3}\ll \lambda^{-2/3}T^{4/3}\). Taking \(T\asymp_\eta B^{3/2}\) and using \(\lambda\gg1\) proves the claimed estimate.

## Sharp counting for arbitrary weighted ideals in every fixed degree

Let \(K\) be a fixed number field of degree \(r\ge2\), and give its ring of integers the Euclidean norm of its real Minkowski embedding. Let \(\mu_I\ge0\) be weights on nonzero integral ideals, \(L=1+\sum_I\mu_I<\infty\), and set \(F(x)=\sum_{I\ni x}\mu_I\). Suppose \(F(x)\le C\|x\|^2\) for every nonzero \(x\in\mathcal O_K\). For any fixed \(c>0\),

\[
 \#\{x\ne0:F(x)\ge c\|x\|^2\}\ll_{K,C,c} L^{r/(r+2)}.
 \tag{5}
\]

The exponent is sharp even using weights that satisfy the pointwise height constraint at every nonzero lattice vector. Integral ideal lattices include arbitrary intersections, sums, and repeated prime powers in the same ring. The constants depend on the field. General Mordell–Weil reduction kernels need not preserve multiplication by a common quadratic order. In particular a finite-field enlargement by complex multiplication on the elliptic curve does not supply this hypothesis on its rational Mordell–Weil lattice.

Write \(\mathrm NI=[\mathcal O_K:I]\) and \(\beta=2/r\). The covolume of \(I\) is \(\mathrm NI\) times the fixed ambient covolume. Minkowski's theorem gives a nonzero \(x\in I\) with \(\|x\|\ll_K(\mathrm NI)^{1/r}\), so \(\mu_I\ll_{K,C}(\mathrm NI)^\beta\). Conversely every nonzero \(x\in I\) has \(\mathrm NI\le|N_{K/\mathbb Q}x|\ll_K\|x\|^r\). Packing gives, for \(Y\ge1\),

\[
 \#\{0\ne x\in I:\|x\|^r\le2Y\}\ll_K Y/\mathrm NI.
 \tag{6}
\]

If the ball contains any nonzero point, \(Y/\mathrm NI\gg_K1\), so the constant term in ball packing is absorbed. [Minkowski embedding and ideal covolumes, MIT 18.785, Lecture 14](https://ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec14.pdf)

For every \(\gamma>0\) and every fixed positive integer \(h\), the divisor sum \(D_\gamma(x)=\sum_{J\mid(x)}(\mathrm NJ)^{-\gamma}\) satisfies

\[
 \sum_{0<\|x\|^r\le2Y} D_\gamma(x)^h\ll_{K,\gamma,h}Y.
 \tag{7}
\]

Expand the power and apply (6) to the intersection of \(J_1,\ldots,J_h\). The resulting positive series divided by \(Y\) factors into Euler factors. At a prime ideal of norm \(s\), the factor is

\[
 \sum_{e_1,\ldots,e_h\ge0}s^{-\max_i e_i-\gamma\sum_i e_i}
 =1+O_{\gamma,h}(s^{-1-\gamma}).
\]

For example, group nonzero tuples by maximum \(e\ge1\) and bound their number by \((e+1)^h\). The product converges, since at most \(r\) prime ideals lie over any rational prime and each has norm at least that prime.

Fix a shell \(Y\le\|x\|^r<2Y\). For a parameter \(T\ge1\), the contribution of ideals \(\mathrm NI>Y/T\), summed over the shell and divided by \(Y^\beta\), is at most \(O_K(LT/Y^\beta)\) by (6). For a smaller incident ideal write \(J=(x)/I\). Since \(\mathrm NI/Y\le 1/T\) and \(\mathrm NI/Y=|N_{K/\mathbb Q}x|/(Y\,\mathrm NJ)\ll_K(\mathrm NJ)^{-1}\), its weight divided by \(Y^\beta\) is at most

\[
 C'_{K,C} T^{-\beta/2}(\mathrm NJ)^{-\beta/2}.
\]

Distinct incident ideals give distinct complementary ideals \(J\). Thus the number of points receiving at least \(cY^\beta/2\) from the small ideals is \(O_{K,C,c,h}(Y T^{-h\beta/2})\) by (7). The large ideals account for at most \(O_{K,c}(L T/Y^\beta)\) others.

Set \(X=L^{1/(1+\beta)}\). The ball \(\|x\|^r\le X\) contributes \(O_K(X)\). On \(Y=XV\), \(V=2^j\ge1\), take \(T=V^{\beta/2}\) and any integer \(h>4/\beta^2=r^2\). The two estimates become \(O(XV^{1-h\beta^2/4})\) and \(O(XV^{-\beta/2})\). Both dyadic sums converge. This proves (5).

To attain its exponent, define \(J_\beta(I)=(\mathrm NI)^\beta\prod_{\mathfrak p\mid I}(1-(\mathrm N\mathfrak p)^{-\beta})\). Telescoping at prime powers gives \(\sum_{I\mid(x)}J_\beta(I)=|N_{K/\mathbb Q}x|^\beta\). Dilate a small fixed ball about the Minkowski image of \(1\) by \(U^{1/r}\). Throughout the dilated ball \(\|x\|^r\asymp_K |N_{K/\mathbb Q}x|\asymp_K U\), and it contains \(\asymp_K U\) integers of \(K\) for large \(U\). Take the union of the ideal divisors of all these \((x)\), with weights \(J_\beta(I)\). On all nonzero vectors \(F(x)\le |N_{K/\mathbb Q}x|^\beta\ll_K\|x\|^2\), with equality in the first inequality on the selected ball. The total weight is at most the sum of \(|N_{K/\mathbb Q}x|^\beta\) over the ball, which is \(O_K(U^{1+\beta})\). Hence it has \(\gg_K L^{r/(r+2)}\) qualifying points for a fixed \(c=c_K>0\).

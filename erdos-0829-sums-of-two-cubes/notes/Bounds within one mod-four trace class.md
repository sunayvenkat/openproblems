# Bounds within one mod-four trace class

For a positive integer \(N\) and a positive square-free integer \(c\), let \(M_c(N)\) count unordered coprime positive \(a,b\) with \(a^3+b^3=N\) and \(a+b=cu^2\) for some positive integer \(u\). These are exactly the classes of primitive Frey curves having identical good Hecke traces modulo four. Write \(D\) for the square-free part of \(N\), so \(N=DM^2\). [Trace classification and two-pair estimate](Hecke%20traces%20of%20primitive%20cube%20pairs.md)

**Pointwise bounds.** Put \(r_+=\operatorname{rank}(Y^2=X^3+108Nc^3)(\mathbb Q)\), and let \(r_-\) be the rank of \(Y^2=X^3-432N^2\). There are absolute constants \(C,C_0\) such that

$$
 M_c(N)\le C_0 C^{\min(r_+,r_-)}. \tag{1}
$$

If \(r_+\le1\), then \(M_c(N)\le1\) for all sufficiently large \(N\), with an absolute threshold. In particular, an auxiliary rank \(r_+\le A\log\log(3N)\) gives a fixed logarithmic power even when \(r_-\) grows faster.

Let \(\kappa=0.3124172827\ldots\) be the parameter value in the primitive projection estimate. Uniformly in \(c\),

$$
 \limsup_{N\to\infty}\ \max_c
 \frac{\log\max(1,M_c(N))\log\log N}{\log N}
 <\frac{\kappa}{2}=0.1562086414\ldots . \tag{2}
$$

The strict inequality follows by compactness. The directly certified multiplicative bound below uses any constant above \(\kappa/2\). On sequences with \(\log D=o(\log N)\), the stronger coefficient \(0.1101948998\) holds even for the combined count over all \(c\).

**Growing moments.** With \(c_{\rm prim}=\Gamma(4/3)^2/(2\zeta(2)\Gamma(5/3))\), for each fixed \(b<4/(3\kappa)=4.267796\ldots\) there is \(\delta_b>0\) such that, uniformly in integers \(1\le k\le b\log\log X\),

$$
 \sum_{N\le X}\ \sum_{c\text{ square-free}} M_c(N)^k
 =c_{\rm prim}X^{2/3}+O_b(X^{2/3-\delta_b}). \tag{3}
$$

The sum over \(c\) keeps a tuple in one trace class. The corresponding unrestricted primitive moment has a smaller established range.

## A common denominator on the auxiliary elliptic quotient

Write \(s=a+b=cu^2,\ t=a-b,\ Q=a^2-ab+b^2=N/s\). The identity \(s^2+3t^2=4Q\) yields the point

$$
 P=(-3cs,-9c^2ut)\ \text{on } E_k:Y^2=X^3+k,\qquad k=108Nc^3.
$$

The sign of \(t\) interchanges \(P\) and \(-P\). Write \(k=k_0m^6\) with \(k_0\) sixth-power-free. On \(E_{k_0}\) first divide the coordinates by \(m^2,m^3\), then take the standard degree-three isogeny to \(E_{-27k_0}\) with \(X\)-coordinate \((X^3+4k_0)/X^2\). Its image \(P'\) has

$$
 X(P')=\frac{3(16Q-s^2)}{u^2m^2}. \tag{4}
$$

At \(p\ge5\) dividing \(m\), we have \(p\mid N\). Exactly one of \(s,Q\) is divisible by \(p\) since \(\gcd(s,Q)\mid3\). Thus the numerator in (4) is a unit. At \(2\mid N\), put \(e=v_2(N)=v_2(s)\), with \(Q\) odd. For \(e\ge3\), \(v_2(16Q-s^2)=4\). If \(e=2\) then \(2\nmid m\), and if \(e=1\) then \(v_2(m)=1\). At \(3\mid N\) one has \(v_3(s)\ge1,\ v_3(Q)=1\), hence the numerator in (4) has valuation two. If \(2\nmid N\) or \(3\nmid N\), respectively, that prime does not divide \(m\).

Consequently the square-root denominator of \(X(P')\) is divisible by \(m_1=m/(2^{\min(2,v_2(m))}3^{\min(1,v_3(m))})\ge m/12\). The same holds after reducing \(-27k_0\) to its sixth-power-free coefficient \(k_1\) by a scaling of factor \(1\) or \(3\). The points with denominator divisible by \(m_1\), together with the origin, form a subgroup \(G\), by the formal group filtration at each prime. This applies to the indicated integral short model, also at two and three. [Formal denominator filtration](secants.md#distinct-primitive-representations-modulo-doubling) · [Explicit degree-three isogeny](denominator-squareclasses.md)

Use the canonical height for the divisor \((O)\). Uniformly on the Mordell curves one has

$$
 \widehat h_{E_B}(R)=\tfrac16 h(X(R)^3/B)+O(1).
$$

Indeed after adjoining a sixth root of \(B\), this is the height comparison on the single curve \(Y^2=X^3+1\). For \(P\) the rational argument is \(-s^3/(4N)=-s^2/(4Q)\). Its modulus is at most one, \(\gcd(s^2,4Q)\le12\), and \(N<s^3\le4N\). Functoriality under the isogeny gives

$$
 \widehat h(P')=\tfrac13\log N+O(1) . \tag{5}
$$

Here and below all height errors are absolute. [Fixed-model height comparison](heights-and-units.md)

For every affine point \(R\in E_B(\mathbb Q)\) with \(X(R)Y(R)\ne0\) and sixth-power-free integral \(B\), write \(X(R)^3/B=U/V\) in lowest terms with \(V>0\), and let \(w\) be the square-root denominator of \(X(R)\). Then

$$
 |B|w^6\mid VU^2(U+V)^3. \tag{6}
$$

For \(p\mid w\), \(v_p(V)=v_p(B)+6v_p(w)\). For \(p\mid B\) outside \(w\), put \(e=v_p(B)\le5\). If \(p\mid V\), both \(U/V\) and \(1+U/V=Y(R)^2/B\) have valuation \(-v_p(V)\); consequently \(v_p(V)\equiv e\bmod6\). If \(p\mid U\), the second ratio is a unit, so \(e=2\) or \(4\), and \(v_p(U)\equiv-e\bmod3\) forces \(2v_p(U)\ge e\). If \(p\mid U+V\), the first ratio is a unit, so \(e=3\) and \(3v_p(U+V)\ge e\). If none is divisible by \(p\), \(e\) would be divisible by six. This proves (6).

Here \(B=k_1<0\), \(|k_1|\ge k_0/27\). The point \(X=0\) is impossible over the reals. A point with \(Y=0\) would force \(k_0\) to be a rational cube and hence \(4N\) to be a cube. The Fermat twist of cube-free part \(2\) has just the affine rational pair \((1,1)\), so the only resulting primitive \(N\) is \(2\). The rank-zero calculation is recorded in the Frey note. Thus for \(N>2\) every nonidentity \(R\in G\) obeys

$$
 \widehat h(R)\ge \tfrac1{36}\log(Nc^3)-O(1), \tag{7}
$$

by (6), \(w\ge m_1\), \(k_0m^6=108Nc^3\), and \(|VU^2(U+V)^3|\le8\exp(6h(U/V))\). [The cube-free part \(2\)](Frey%20curves%20on%20one%20cubic%20twist.md#the-local-obstruction-to-an-isogeny)

The real kernel of the isogeny consists of \(O,(0,\pm\sqrt{k_0})\). In the real group circle these are the three points at thirds of the period. The locus \(X<0\) is exactly the middle open third: its endpoints are the two finite kernel points, and it contains the real two-torsion point. No two points in this open third have the same isogeny image. Thus distinct sums \(s\) yield distinct \(P'\) up to sign. For large \(N\), (7) makes \(G\) torsion-free; in its height lattice the mutual distances of the images are \(\gg\sqrt{\log N}\), while (5) puts them in a ball of radius \(O(\sqrt{\log N})\). Disjoint balls of half their separation prove (1) with \(r_+\). The same packing for the original Fermat exact-denominator subgroup gives the \(r_-\) bound. Finitely many smaller \(N\) can be absorbed in \(C_0\). If \(r_+\le1\), two different unsigned lattice multiples have squared norms separated by at least the shortest nonzero squared norm, which tends to infinity by (7). The absolute-width height interval (5) therefore contains at most one. [Original rank and height interval](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

An exact-arithmetic audit checked the curve equation, (4), the divisibility \(m_1^2\mid\operatorname{den}(X(P'))\), and \(\gcd(s^2,4Q)\le12\) on all 3,044 coprime \(1\le a\le b\le100\). A further 300 local checks used depths \(1\) through \(30\) on the neutral branch at \(2,3,7,13,19,31\) and on norm branches at the last four primes.

## Odd exponents reduce the number of local labels

The checked projection bound combines a real sphere of dimension \(r_-\) with a three-letter word at every split prime of \(N\). In its notation use the specific parameters \(a,b,\beta,\tau,\gamma,A,B,\Lambda_s,\Lambda_q\) of the proof, so \(2A+B=\kappa\), \(A=0.06069549\ldots\) and \(\Lambda_q<0.293372\). At a split prime of odd valuation, \(p\mid s\) is fixed by the square class. A forced neutral letter has cosine kernel identically one. For a forced nonneutral letter only the two signs occur; their ternary cosine is \(1/4+(3/4)zz'\) for \(z,z'\in\{-1,1\}\). [The joint height inequality (3) and the projection proof](ternary%20projections%20for%20primitive%20cube%20pairs.md#prime-weights-and-the-real-height)

For equal-weight blocks of \(n\) such signs, let \(V(z,z')=n^{-1}\sum z_i z_i'\). On the binary group let \(A_2\) be normalized nearest-neighbor adjacency, and \(f\) a positive top eigenvector on the Hamming ball of radius \(\lfloor\beta_2 n\rfloor\), extended by zero. Its eigenvalue is at least \(2\sqrt{\beta_2(1-\beta_2)}-o(1)\): on normalized shells the consecutive entries are \(\sqrt{(j+1)(n-j)}/n\), and a constant test vector on the last \(\lfloor\sqrt n\rfloor\) shells gives this quotient. The kernel \(|\widehat f(z-z')|^2\) and its product with \(V-\lambda\) are positive semidefinite when \(\lambda\) is this ball eigenvalue. Their Fourier coefficients are respectively proportional to \(f*\widetilde f\) and \((A_2f-\lambda f)*\widetilde f\), both nonnegative. The diagonal-to-mean ratio is at most the ball size by Cauchy–Schwarz.

Take \(\beta_2=17/20000\). The resulting lower cosine level \(1/4+(3/4)2\sqrt{\beta_2(1-\beta_2)}>0.29371\) exceeds \(\Lambda_q\). Its asymptotic dimension cost is \(H(\beta_2)<0.00687\), where \(H(x)=-x\log x-(1-x)\log(1-x)\). Group the prime weights separately for even exponents, forced neutral odd exponents and forced nonneutral odd exponents, using exactly the truncation and geometric bins of the projection proof. There are still \(O_\epsilon(\log(2+\omega(N)))\) bins. Bounded bins can use the diagonal kernel; their logarithmic total cost is \(o(\omega(N))\). The product-kernel argument now costs \(A\) per real dimension, \(B\) per even split prime and at most \(H(\beta_2)\) per odd split prime, up to \(\epsilon\) in each coefficient and a uniform constant. Cubic descent gives \(r_-\le2\omega(N)+2\). If \(h_o,h_e\) count all primes of positive odd and even exponent respectively, it follows that

$$
 \log\max(1,M_c(N))
 \le (0.1283+\epsilon)h_o+(\kappa+\epsilon)h_e+O_\epsilon(1). \tag{8}
$$

In particular, for every \(\eta>\kappa/2\) there is an absolute-in-\(N,c\) bound \(M_c(N)\ll_\eta F_\eta(N)\), where \(F_\eta\) is multiplicative with \(F_\eta(p^e)=\exp(\eta\min(e,2))\). This gives the non-strict bound in (2) by separating primes below \(\log N/(\log\log N)^3\). More precisely, along any sequence on which \(\log D/\log N\to\Delta\), (8) gives an upper coefficient of \(0.1283\Delta+(\kappa/2)(1-\Delta)\). The odd primes divide \(D\), whereas the square of the product of even primes divides \(N/D\).

For the endpoint \(\Delta=0\), refine the existing sextic determinant estimate's count of conic charts. In its notation, the assignments of \(s_0,\gamma\) have \(O(1)^{1+\omega(D)}\) possibilities by distributing each prime above \(3D\) and choosing one of the six units. Choose just one conic parametrization for each soluble assignment. Its primitive scaling \(g\) divides a nonzero integer of size \((2D)^{O(1)}\) by the homogeneous resultant argument in that proof. The number of choices of \(g\), and hence of the right-hand-side factor \(\lambda\), is therefore \(\exp(O(\log(3D)/\log\log(4D)))\) by the elementary divisor bound. The coefficient sizes still produce an \(O(\log(2D))\) loss in the logarithmic determinant separation. When \(\log D=o(\log N)\), this is \(o(\log M)\); the chart count is \(\exp(o(\log N/\log\log N))\). The six-letter weighted bound of that proof now gives the upper coefficient \(0.220389800/2\) for the whole primitive fiber, since \(\log M\sim(\log N)/2\). For bounded \(\omega(M)\) the per-chart count is bounded. If equality with \(\kappa/2\) were approached in (2), (8) would force \(\Delta=0\), contradicting this smaller coefficient. [Sextic charts, resultant and six-letter estimate](primitive%20square%20classes%20and%20sextic%20determinants.md)

## Averaging powers of the class sizes

For primitive \(a,b>0\) with \(N=a^3+b^3\le X\), use the majorant \(F_\eta\) above. Its prime-power logarithmic increments are \(\eta,\eta,0,\ldots\). The fractional divisor selection in the primitive-vector argument gives a divisor \(q\mid N,\ q\le X^{2/3}\), with \(\log F_\eta(q)\ge(2/3)\log F_\eta(N)-\eta\). Indeed use cost \(\log p\) for successive copies of \(p\), take them in decreasing value per cost up to budget \((2/3)\log N\) and drop the last fractional copy. At a fixed \(q\) the primitive vector lies in one of at most \(3^{\omega(q)}\) lattices \(a\equiv z b\bmod q\) with \(z^3=-1\bmod q\). The nonzero determinants of distinct rays have modulus at least \(q\). Hence each lattice supplies \(O(1+X^{2/3}/q)=O(X^{2/3}/q)\) primitive vectors in the first-quadrant box. [Primitive-vector counting argument](moments.md#counting-primitive-vectors-extends-the-moment-range-by-a-factor-of-four-thirds)

For \(3t\eta/2\le(1-\epsilon)\log\log X\), summing the majorant gives

$$
 \sum_{\substack{a,b>0,\ (a,b)=1\\a^3+b^3\le X}}
 F_\eta(a^3+b^3)^t
 \ll X^{2/3}Z\prod_{p\le X}
 \left(1+3Z/p+\frac{3Z^2}{p(p-1)}\right)
 =X^{2/3+o(1)},\qquad Z=e^{3t\eta/2}.
$$

Here \(Z\le(\log X)^{1-\epsilon}\); the product's logarithm is \(O(Z\log(2Z)+Z\log\log X)\), by splitting at \(p=2Z\). Since \(\sum_c M_c^{t+1}\) counts each primitive pair with weight \(M_c^t\), this gives the same raw moment bound after a harmless constant to power \(t\).

Choose \(b<b'<4/(3\kappa)\), then take \(\eta>\kappa/2\) sufficiently close and \(T=\lfloor b'\log\log X\rfloor\). On classes of size at least two, the total second moment is \(O(X^{1/3}\log^7(2X))\) by the two-pair result. Interpolating that moment with the raw \(T\)-th moment gives \(O_b(X^{2/3-\delta_b})\) for all \(2\le k\le b\log\log X\). Finally, summing \(M_c\) is the count of positive coprime lattice points in the ordered half of the cubic region. The area integral and Möbius inversion give \(c_{\rm prim}X^{2/3}+O(X^{1/3}\log(2X))\). This proves (3). [Sharp two-pair counting exponent](Hecke%20traces%20of%20primitive%20cube%20pairs.md#counting-all-coincidences-modulo-four)

The unrestricted primitive bound would also have to control the number of occupied square classes at each \(N\). Even for one class, neither (1) nor (2) gives an absolute logarithmic exponent when both relevant ranks grow freely.

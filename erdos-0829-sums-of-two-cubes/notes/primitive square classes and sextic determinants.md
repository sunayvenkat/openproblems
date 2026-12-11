# A sextic bound for primitive representations at one fixed integer

Write \(N=D M^2\) with \(D>0\) square-free. Let \(R_*(N)\) count ordered positive coprime pairs \((x,y)\) with \(x^3+y^3=N\). For any selection \(J\) of the primes dividing \(M\), put \(k=|J|\) and \(S=\prod_{p\in J}p^{v_p(M)}\). There is an absolute constant \(C\) such that
\[
 R_*(DM^2)\ \ll\ (2D)^C\,6^k\log(2M)
     \left[1+\left(\frac{M^{1/5}}{S}\right)^{5/36}\right].             \tag{1}
\]
In particular this is a uniform polylogarithmic bound for all fixed inputs with \(D\le(\log(2N))^A\), \(k\le B\log\log(3N)\), and \(S\ge M^{1/5}/(\log(2N))^E\), for fixed \(A,B,E\). The square root \(M\) of the square part can have arbitrarily many other prime factors.

There is also a bound when the prime powers of \(M\) are all small. Along any sequence with \(M\to\infty\), \(\log(2D)=o(\log M)\), and \(\omega(M)\to\infty\),
\[
 \log\max(1,R_*(DM^2))\le C\log(2D)+(c_6+o(1))\,\omega(M),\qquad
 c_6=0.220389799450367\ldots.                                      \tag{2}
\]
For bounded \(\omega(M)\) the last term can instead be bounded by \(O(1+\omega(M))\). In particular when \(D\) is fixed, or more generally when \(\log(2D)=o(\log M/\log\log M)\), the limsup of \(\log\max(1,R_*(N))\log\log N/\log N\) is at most \(c_6/2=0.110194899725184\ldots\). These estimates concern the primitive fiber of the original \(N\) itself. A large, varying square-free \(D\) remains outside the improvement.

Stewart explicitly conjectured an absolute upper bound for the number of coprime representations \(F(x,y)=h\) for each fixed binary form of nonzero discriminant and degree at least three, once \(h\) exceeds a threshold depending on \(F\). His published selected-divisor theorem depends on the prime support of a sufficiently large divisor; it gives a different conclusion from the conjecture. This includes \(x^3+y^3\). [Stewart, §6, p. 816](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf#page=24)

## How does the square part change the degree of the equation?

Put \(s=x+y\), \(\alpha=x+\omega y\in\mathbb Z[\omega]\), \(\omega^2+\omega+1=0\). Then \(N=s\alpha\bar\alpha\). Away from \(3\), the three factors have no common prime in pairs because \((x,y)=1\) and the determinants of their linear forms are units. The ring is Euclidean. Taking square-free parts gives
\[
 s=s_0u^2,\qquad \alpha=\gamma(A+B\omega)^2,\qquad (A,B)=1 .
\]
Here \(s_0\mid3D\) is square-free, and up to one of six units every prime of \(\gamma\) lies above \(3D\) and occurs once. Outside \(3\), a rational prime can occur in at most one of \(s_0,\gamma,\bar\gamma\) at a specified Eisenstein place, and an inert prime cannot divide \(\alpha\). In particular \(\mathrm{Norm}(\gamma)\le 3D\). If a rational prime divided \(A,B\), it would divide both original coordinates. Thus all choices of \(s_0,\gamma\), and the magnitudes of their integer coefficients, are bounded by \((2D)^{O(1)}\). Moreover \(s_0\mathrm{Norm}(\gamma)=Dc_*^2\) for some positive integer \(c_*\ll(2D)^{O(1)}\), and \(M=c_*u(A^2-AB+B^2)\). Choose \(u>0\).

Let \(L_\gamma(A,B)\) be the sum of the two coefficients of \(\gamma(A+B\omega)^2\). The equation \(L_\gamma(A,B)=s_0u^2\) is a smooth projective conic over \(\mathbb Q\) with integer coefficients of size \((2D)^{O(1)}\). Indeed its binary left side is \(c(A+B\omega)^2+\bar c(A+B\bar\omega)^2\) with both coefficients nonzero. For each chart with a rational point, Cassels’s ternary quadratic bound supplies a primitive integral base point of height \((2D)^{O(1)}\). Projection from this point gives a parametrization
\[
       (A:B:u)=(G_1(a,b):G_2(a,b):G_3(a,b))
\]
by integral binary quadratics of height \((2D)^{O(1)}\), with no common projective zero even over \(\overline{\mathbb Q}\). For explicit control choose as the plane of directions any coordinate plane missing the base point \(v\); if \(w\) runs over this plane, the parametrization is \(Q(w)v-2B_Q(v,w)w\), where \(Q\) is the ternary form and \(B_Q\) its polar bilinear form. A common zero would give a line through \(v\) lying on the smooth conic. The tangent direction supplies \(v\) itself. [Cassels, *Bounds for the least solutions of homogeneous quadratic equations*](https://doi.org/10.1017/S0305004100030188) · [Cohen, Theorem 14.3.1 for the classical \(D=1\) parametrizations](https://maths.dur.ac.uk/users/herbert.gangl/ch.pdf#page=489)

For coprime integral \((a,b)\), let \(g\) be the gcd of the three values \(G_i(a,b)\). Then \(g\) divides a fixed nonzero integer of size \((2D)^{O(1)}\). To verify this choose two integral linear combinations of the \(G_i\) with bounded combination coefficients and with no common projective root. One nonzero \(G_i\) has at most two roots and one can avoid their vanishing hyperplanes when choosing the second combination, for instance on the coefficient vector \((1,j,j^2)\) with \(0\le j\le4\). The homogeneous resultant gives integral Bézout identities in the two affine patches producing powers of \(a,b\) times a nonzero integer of this size. These identities also give \(\max_i|G_i(a,b)|\gg(2D)^{-C}\max(|a|,|b|)^2\), by applying the bounded-degree identities on the unit circle. Since \((A,B,u)\) is primitive, the common scaling is \(\pm1/g\). Also \(|A|,|B|,u\ll(2D)^C M^{1/3}\) by \(|\alpha|\le x+y\le(4N)^{1/3}\). Consequently each original representation is obtained from a parameter with
\[
 |a|,|b|\le (2D)^C M^{1/6},\qquad
 F(a,b)=\lambda M,\quad
 F=G_3(G_1^2-G_1G_2+G_2^2),\quad \lambda=\pm g^3/c_* .          \tag{3}
\]
There are at most \((2D)^C\) choices of \(F,\lambda\). A projective parameter in a fixed chart recovers at most a constant number of ordered pairs, since the primitive triple is determined up to sign before squaring. Numerators, denominators and the integer coefficients of \(F\) are all bounded by \((2D)^C\).

Each \(F\) is square-free over \(\overline{\mathbb Q}\). The map \((A:B:u)\mapsto(A:B)\) from the conic is a double cover branched at the two distinct zeros of \(L_\gamma\). These give two simple zeros of \(G_3\). Neither \(A+B\omega=0\) nor \(A+B\bar\omega=0\) is a zero of \(L_\gamma\), so the two norm directions have two distinct unramified preimages each. This gives the other four simple zeros of the sextic. It follows that \(F(a,b)=\lambda M\) has nonsingular, geometrically irreducible projective closure \(F(a,b)=\lambda M w^6\) in characteristic zero. Smoothness follows from the six simple points at infinity and Euler’s identity on the affine chart; reducible positive-degree components would intersect in the projective plane.

## What do a few large prime powers on the same input imply?

After a bounded unimodular substitution one may assume the coefficients of \(a^6\) and \(b^6\) in \(F\) are both nonzero. For example the consecutive primitive vectors \((1,j),(1,j+1)\) form a unimodular basis, and one of the pairs \(0\le j\le12\) avoids the at most six roots in either position. Denote the coefficient of \(a^6\) by \(a_6\). Let \(T\) be the product of the absolute nonzero resultants of \(F(t,1),F'(t,1)\) and \(F(1,t),\partial_tF(1,t)\), where derivatives are taken in the displayed variable. Then \(T\le(2D)^C\). Write \(\lambda=v/w\) in lowest terms, \(w>0\).

For \(p^e\parallel M\) choose the affine projective chart in which the parameter denominator is a unit. Put \(\delta_p=v_p(T)\), \(m_p=v_p(w)\). If \(e>2\delta_p+m_p\), the evaluated univariate sextic has valuation at least \(e-m_p\); its derivative has valuation at most \(\delta_p\), by the resultant identity. Hensel’s lemma gives a projective zero \(\xi_p\in\mathbb P^1(\mathbb Q_p)\) of \(F\) at projective distance at most \(p^{-(e-m_p-\delta_p)}\). There are at most six choices regardless of the chart. Choose a unit-denominator chart once for each zero, including when several are integral in both charts. Switching between two unit charts preserves this congruence. For \(e\le2\delta_p+m_p\), discard this coordinate. Thus the total weighted loss in the prime powers, relative to \(S\), is \(O(\log(2D))\). For each fixed selection of branches put \(g_p=a-\xi_p b\) in its unit chart, reversing \(a,b\) when that chart is reversed.

Consider all polynomials of degree at most \(b_0\ge6\) on the curve (3). The standard basis consists of the monomials with first-variable exponent below six. Its size is \(r=6b_0-9\). If \(r\) distinct points are evaluated on this basis, the determinant \(\Delta\) is an ordinary integer. At \(p\) on a selected branch another basis consists of the pure powers \(t^j\) for \(0\le j\le b_0\) and \(g_p^it^j\) for \(i\ge1,\ 0\le j\le4,\ i+j\le b_0\), with \(t\) the unit denominator variable at \(p\). The total \(g_p\)-exponent is
\[
 E=\sum_{j=0}^4{b_0-j+1\choose2}=\tfrac52 b_0^2+O(b_0).
\]
Let \(c_1\) be the derivative at the indicated local zero in its univariate chart. The new evaluation determinant differs from the standard one by the factor \(\pm(c_1/a_6)^{L}\), with \(L=(b_0-5)(b_0-4)/2\). Indeed, in homogeneous degree \(j\ge6\), adjoin the \(j-5\) relations \(F\) times the degree \(j-6\) monomials to either basis for that quotient. For the standard basis the resulting triangular top terms have coefficient \(a_6\). In coordinates \(g_p,t\), order by decreasing exponent of \(t\); the leading term of \(F\) is \(c_1g_pt^5\). Its multiples occupy precisely the omitted monomials in the second basis. The ambient and relation-space coordinate substitutions have unit determinant. The same argument in the degree filtration applies to \(F-\lambda M\), and multiplication over \(j\) gives the stated factor. At a lifted root \(v_p(c_1)\le\delta_p\) because its derivative has the same valuation as at the original approximation. It follows, also allowing the discarded coordinates, that every nonzero such determinant satisfies
\[
 \log|\Delta|\ge E\log S-O(b_0^2\log(2D)).                         \tag{4}
\]

For clarity we give the archimedean estimate with its coefficient dependence. Normalize the coordinates by \(M^{1/6}\); they have absolute values at most \(K=(2D)^{C_1}\) and the curve has equation \(F(z,t)=\lambda\). On the real locus in this box Euler’s identity makes at least one of \(|F_z|,|F_t|\) at least \(K^{-C_2}\). All derivatives of this fixed-degree polynomial on the box enlarged by \(1\) are \(O(K^{C_2})\). Cover the real box by \(K^{O(1)}\) small boxes of side \(K^{-C_3}\). After a further fixed-power subdivision if necessary, the points in each small box assigned the same large partial derivative lie on a single analytic graph over the other coordinate, extending to a complex disk of radius \(K^{-C_4}\) about that coordinate. For example at one such point solve \(F=\lambda\) in a disk of dependent radius \(\rho=cK^{-3C_2}\) by the contraction \(t\mapsto t-(F(z,t)-\lambda)/F_t(z_0,t_0)\); first keep the independent radius smaller than \(c\rho K^{-2C_2}\), then choose the box smaller again. The derivative of the contraction has magnitude below \(1/2\) and the initial displacement is below \(\rho/2\). The analytic coordinates stay \(O(K)\).

On an independent-coordinate subinterval of length \(\ell\ll K^{-C_4}\), divided differences give
\[
 |\Delta|\le r!\,(2D)^{C b_0^2}
     M^{b_0(b_0+1)/2+O(1)}\,\ell^{\,r(r-1)/2}.                    \tag{5}
\]
Indeed the normalized monomials on the disk are \(O((2K)^{b_0})\) and Cauchy bounds their derivative of order \(i\) divided by \(i!\) by \((2K)^{b_0}(K^{C_4}/c)^i\) on a smaller disk. Dividing rows successively by parameter differences gives bounded divided differences and extracts the Vandermonde product. The total standard monomial degree is \(6b_0(b_0+1)/2+O(1)\).

Take \(b_0=\max(6,\lceil\log(2M)\rceil)\) and
\[
        \ell=c(2D)^{-C_5}\min\{1,(S/M^{1/5})^{5/36}\}.
\]
For a sufficiently large absolute \(C_5\) and sufficiently small absolute \(c\), (5) contradicts (4). To check the endpoint, the leading logarithms from (4) are \((5/2)b_0^2\log S\), compared with \((1/2)b_0^2\log M+18b_0^2\log\ell\) in (5). Terms \(O(b_0\log M+b_0|\log\min(1,S/M^{1/5})|+\log r!)\) are \(O(b_0^2)\). All factors from \(K\) are absorbed by the fixed negative power of \(2D\) in \(\ell\). All \(r\)-row minors therefore vanish in this subinterval and branch selection. A nonzero polynomial of degree at most \(b_0\) in the standard basis vanishes at every such point and is not a multiple of the curve equation. Bézout bounds the number by \(6b_0\); the same order holds if fewer than \(r\) points were available. Sum over at most \(6^k\) branches, \((2D)^{O(1)}\) charts and boxes, and \(O((2D)^{O(1)}/\ell)\) subintervals to obtain (1). The same basis argument in degree \(j\) gives threshold \(M^{1/(j-1)}\) and subdivision exponent \((j-1)/j^2\) for a fixed square-free degree-\(j\) binary form on a compact normalized real slice. [Bombieri and Pila’s archimedean determinant argument](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · [Stewart’s selected-divisor theorem](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf)

At a good prime the local exponent \(eE\) is sharp. Take \(F(a,b)=\prod_{j=1}^6(a-jb)\), the branch \(a=b\), and \(p>6b_0+1\). At \(F=p^e\) the normalized local variable satisfies \((a-b)/p^e\equiv(-120b^5)^{-1}\bmod p\). Choose \(r\) values of \(b\) that are the consecutive powers \(1,\gamma,\ldots,\gamma^{r-1}\) of a primitive root and lift \(a\) uniquely on each by Hensel. After removing the forced powers of \(p\), the columns are nonzero constants times \(b^j\) and \(b^{j-5i}\), with the indices of the local basis above. These exponents are all distinct in an interval of length \(6b_0<p-1\), so the remaining determinant is a nonzero Vandermonde. In a direct calculation at \(p=127,\ \gamma=3\), the respective normalized determinants modulo \(127\) for \(b_0=6,7,8,10\) in local basis order (pure powers first, then increasing \(j,i\)) were \(47,112,37,96\), each for \(e=1,2,3\). The corresponding determinant valuations were \(55e,80e,110e,185e\). These are local congruence points. An ordinary integer example is \(56^3+65^3=671^2\), with \(671=11\cdot61\), consistent with the residue cutoff below.

## What remains when every selected divisor is too small?

Use all primes of \(M\) and the projective labels above. Within a fixed chart choose a single primitive representative per distinct projective parameter. Two distinct parameters have nonzero determinant of absolute value \(\le(2D)^C M^{1/3}\). All agreeing lifted prime powers divide this determinant after combined losses of size at most \((2D)^C\). Give each retained \(p\) weight \(v_p(M)\log p\) and each discarded one zero. Their total \(W\) differs from \(\log M\) by \(O(\log(2D))\). Label the at most six roots by distinct elements of \(\mathbb Z/6\mathbb Z\). The minimum weighted Hamming distance is at least \((2/3)W-O(\log(2D))\). Under \(\log(2D)=o(\log M)\) this is positive and the code is injective for large \(M\).

Here are the numerical details of the weighted first linear programming bound. On \(h=\omega(M)\) coordinates, translation by any of the five nonzero symbols in coordinate \(i\) has adjacency weight \(w_i\). A character indexed by a word of weighted distance \(d_w\) has eigenvalue \(5W-6d_w\), which is at most \((1+o(1))W\) on nonzero code differences. On the ordinary Hamming ball of radius \(\lfloor\beta h\rfloor\), a radial trial vector supported on its last \(\lfloor\sqrt h\rfloor\) shells gives top adjacency eigenvalue at least
\[
 W\{4\beta+2\sqrt{5\beta(1-\beta)}-o(1)\}.
\]
Indeed the unweighted normalized shell matrix has diagonal \(4j\) and off-diagonal \(\sqrt{5(j+1)(h-j)}\), and by symmetry a radial vector’s weighted quotient is \(W/h\) times its unweighted quotient. The Fourier positivity argument bounds the code size by the ball size times a bounded factor whenever the ball eigenvalue exceeds the off-diagonal bound by a fixed multiple of \(W\). Specifically, for a nonnegative ball Perron vector \(f\), the Fourier transform of \((Af-\sigma f)*\widetilde f\) is \((a-\sigma)|\widehat f|^2\), where \(a=5W-6d_w\). Its coefficients are nonnegative and its constant coefficient equals \((\lambda_{\rm ball}-\sigma)\sum f^2\). Summing on all ordered code differences and using Cauchy–Schwarz gives the bound \(|B|(5W-\sigma)/(\lambda_{\rm ball}-\sigma)\). [Weighted Fourier proof](weighted-ternary-code.md) · [Chailloux and Debris-Alazard on the first LP bound](https://arxiv.org/html/2405.07666v2#S4.SS1)

The threshold \(4\beta+2\sqrt{5\beta(1-\beta)}=1\) is attained at \(\beta_0=(7-2\sqrt{10})/18\). First fix \(\beta>\beta_0\) sufficiently close to it, take the asymptotic bound, and then let \(\beta\downarrow\beta_0\). The entropy of the six-letter ball is \(H(\beta)+\beta\log5\), where \(H(\beta)=-\beta\log\beta-(1-\beta)\log(1-\beta)\). Thus \(c_6=H(\beta_0)+\beta_0\log5\), proving (2). For bounded \(h\), injectivity and the trivial \(6^h\) bound suffice.

For \(D=1\), \(3\nmid M\), there is a further direct exclusion. Here \(s_0=1\) and \(\alpha\) is a unit times an Eisenstein square; the unit can be absorbed into the square up to a real sign. With \(\epsilon\in\{1,-1\}\), write \(u^2=\epsilon((A+B)^2-3B^2)\). Modulo \(3\) gives \(\epsilon=1\). The conic parametrization gives, up to a rational scalar,
\[
 A+B=m^2+3n^2,\qquad B=2mn,\qquad u=m^2-3n^2 .
\]
For coprime \(m,n\) the common denominator divides a power of \(6\), by the gcd of these three integral values. The square-root \(M=u(A^2-AB+B^2)\) hence has, away from 6, the sextic root directions of
\[
 (m^2-3n^2)\big((m^2-3mn+3n^2)^2+3m^2n^2\big).
\]
At an odd \(p>3\) the quadratic factor has a projective root exactly when \((3/p)=1\). The quartic has four roots exactly for \(p\equiv1\bmod12\) and zero otherwise: over \(\mathbb Q(\sqrt{-3})\) it is the product of \(m^2+(-3\pm\sqrt{-3})mn+3n^2\); their discriminants are \(12\omega\) and \(12\omega^2\), with square unit factors. A root modulo \(p>3\) therefore forces \(\sqrt{-3}\) by the quartic’s displayed sum of squares, then \(\sqrt3\); conversely these two square roots split both quadratics. This proves \(R_*(M^2)=0\) if \(3\nmid M\) and an odd prime \(p\equiv5,7\bmod12\) divides \(M\). The case \(3\mid M\) has different charts and does admit those primes.


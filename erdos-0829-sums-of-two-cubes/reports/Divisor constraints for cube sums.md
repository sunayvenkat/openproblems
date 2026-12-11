# Many cube representations force simultaneous division

Erdős problem 829 asks whether the number of ordered representations \(a^3+b^3=n\) is \(O((\log n)^C)\) for an absolute \(C\). **The weak logarithmic-error conjecture for one elliptic curve gives an affirmative answer. The unrestricted unconditional question remains open.** The first theorem below puts a necessary condition on a large representation count for *every* integer \(n\). At each fixed depth \(j\), sufficiently many representations force the same signed sum to be a nontorsion \(2^j\)-multiple on two elliptic curves. The second theorem determines the order of the exponent needed to distinguish the coordinate sums by power classes. The third associates a nontorsion Jacobian point to every representation with unequal coordinates. For a prime \(p\) of order \(\log n/\log\log n\) chosen above an explicit threshold, each pair contributes \(p-1\) independent directions to the rank. An explicit fifth-power-free family shows that the full Jacobian rank can exceed every fixed power of \(\log n\) even when the representation count satisfies Erdős’s bound. ([Erdős problem 829](https://www.erdosproblems.com/829))

We use nonnegative integer coordinates for the ordered count. If \(M_*\) counts pairs with \(a>b>0\), restoring order gives \(2M_*\). The diagonal contributes at most one more representation and zero coordinates contribute at most two.

## One choice of signs works on both curves

**Theorem 1.** Fix \(j\ge1\). Let \(M\) count distinct unordered positive pairs \(a_i^3+b_i^3=n\), written \(a_i\ge b_i\). Put \(H=\log(2n)\), \(\ell=1+\log\log(3n)\), \(s_i=a_i+b_i\), \(\delta_i=a_i-b_i\), and \(L=\mathbb Q(\sqrt p:p\mid n)\). Define
\[
 \begin{aligned}
 P_i&=(-3s_i,9\delta_i\sqrt{s_i})\in E^+(L),& E^+&:\ y^2=x^3+108n,\\
 T_i&=(12n/s_i,36n\delta_i/s_i)\in E^-(\mathbb Q),& E^-&:\ y^2=x^3-432n^2.
 \end{aligned}
\]
There is a constant \(C_j\) such that **\(M\ge C_j(H/\ell)^j\)** gives coefficients \(c_i\in\{0,\pm1\}\), at least \(M/10\) nonzero, for which \(\sum c_iP_i\) and \(\sum c_iT_i\) are nontorsion multiples of \(2^j\) in the displayed groups. Moreover, every rational sum \(\sum c_i\chi_i(g)T_i\) is a \(2^j\)-multiple, and the proportion of \(g\)'s for which it is nontorsion is at least \(1-O(\sqrt{\ell/H})\). Here \(g\in G=\operatorname{Gal}(L/\mathbb Q)\) and \(\chi_i(g)=g(\sqrt{s_i})/\sqrt{s_i}\). The theorem allows arbitrary common divisors and repeated characters.

**Descent.** The factorization \(n=s_i(a_i^2-a_ib_i+b_i^2)\) gives \(s_i\mid n\). The identity \(4n=s_i^3+3s_i\delta_i^2\) gives the marked points and recovers the unordered pair from \(s_i\). We can omit cubes and twice cubes, which have respectively zero and one positive representation. Otherwise \(z=\sqrt[3]{4n}\) has degree three. Over \(L(z,\omega)\), where \(\omega\) is a primitive cube root of unity, match the roots of the two-torsion cubics as \(r_k^+=-3z\omega^k\), \(r_k^-=3z^2\omega^{2k}\). The ratio \((x(T_i)-r_k^-)/(x(P_i)-r_k^+)=(z\omega^k/\sqrt{s_i})^2\) identifies all three complete two-descent coordinates. If \(2Q=S\) in this splitting field with \(S\) defined over \(L\), then \(\operatorname{Tr}_{L(z,\omega)/L(\omega)}Q-S\) is a half of \(S\) over \(L(\omega)\). This half descends to \(L\) by uniqueness, since neither two-torsion cubic has a root over the extension \(L(\omega)/\mathbb Q\) of power-of-two degree. A half of a rational point over \(L\) likewise descends to \(\mathbb Q\). Thus for every integer vector \(c\),
\[
            \sum c_iP_i\in2E^+(L)\quad\Longleftrightarrow\quad
            \sum c_iT_i\in2E^-(\mathbb Q).                                   \tag{1}
\]
Both groups have odd torsion, so divisibility can be tested in their free quotients. ([Silverman, Proposition X.1.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=328), [Darmon–Merel, main theorem](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2), [earlier descent proof](<Divisibility among cube representations.md>))

Each mark is nontorsion. Rational torsion on \(y^2=x^3+B\) has exponent dividing six. At good primes \(p\equiv2\bmod3\) the reduction has \(p+1\) points, and Dirichlet’s theorem permits residues excluding each prime \(\ge5\), order four and order nine. For \(E^-\), the three-division polynomial \(3x(x^3-1728n^2)\) excludes rational three-torsion since \(B<0\) and \(n\) is not a cube. For \(P_i\) the rational twist gives \((-3s_i^2,9s_i^2\delta_i)\) on \(y^2=x^3+B\), \(B=108ns_i^3>0\). Its negative abscissa and nonzero ordinate exclude orders two and three, as the root \(x^3=-4B\) would require \(y^2=-3B\). Order six would force \(B\) to be both a rational cube and square. On the resulting model \(y^2=x^3+1\), adding \((-1,0)\) to \((0,\pm1)\) gives abscissa two for the order-six points.

**How many congruences matter.** Let \(\Lambda\) be the saturation of the span of the \(P_i\) in the free group, \(D=\dim_{\mathbb F_2}(\Lambda/2\Lambda)^G\), and \(r=\operatorname{rank}E^-(\mathbb Q)\). Then
\[
                  D\ll H,\qquad r\ll1+\omega(n).
\]
Indeed saturation embeds \(\Lambda/2\Lambda\) in the ambient Kummer group. Since \(E^+[2](L)=0\), inflation–restriction descends invariant classes to \(\mathbb Q\). Good reduction and the absence of ramification in \(L/\mathbb Q\) outside \(6n\) keep them unramified there. Restrict to \(K=\mathbb Q(z,\omega)\). Its order-three subgroup has zero invariants and vanishing positive cohomology on two-torsion, giving an injective restriction on \(H^1\). Over \(K\) the classes are pairs of squareclasses of even valuation outside \(6n\). The unit ranks are \(O(1+\omega(n))\), and the class number has logarithm \(O(H)\) by Minkowski, since the discriminant of the degree-six order \(\mathbb Z[z,\omega]\) is polynomially bounded in \(n\). For \(r\), use the three-isogeny to \(y^2=x^3+(108n)^2\) and its dual. Both kernels split over \(\mathbb Q(\omega)\), a quadratic extension of degree prime to three. Their two Kummer quotients restrict injectively into cube classes of valuation divisible by three outside \(6n\). This field has class number one, giving dimension \(O(1+\omega(n))\) for each quotient. The isogenies compose to multiplication by three. ([Bhargava–Elkies–Shnidman, §2](https://arxiv.org/abs/1610.05759), [class-number and unit estimates](https://www.jmilne.org/math/CourseNotes/ANT.pdf))

Introduce auxiliary signs \(\eta_i(t)\), characters of \(B=(\mathbb F_2)^b\), and write \(u=\omega(n)+b\). For every \(t\in B\) and \(g\in G\), take the reductions modulo \(2^j\) of
\[
       \sum_i c_i\eta_i(t)P_i,\qquad \sum_i c_i\chi_i(g)\eta_i(t)T_i .      \tag{2}
\]
Set \(B_0(u)=0,\ B_v(u)=\sum_{a<v}(v-a)\binom ua\), with out-of-range binomials zero. Let \(k\) be the dimension of the span of the marked classes modulo two on either curve. Equation (1) gives the same \(k\) on both and \(k\le r\). The base-two logarithm of the joint image size is at most
\[
       K_j=(D+r)B_{j-1}(u)+k\sum_{a<j}\binom ua .                         \tag{3}
\]

To prove (3), the two-adic dual of \(\Lambda\) is generated over \(\mathbb Z_2[G]\) by \(D\) rows, by duality of invariants and coinvariants and Nakayama’s lemma. Write \(z_{il}\in\{0,1\}\) for the bits of the combined character \((\chi_i,\eta_i)\). All translated row evaluations expand products of \(1-2z_{il}\). A monomial \(z_{i,S}=\prod_{l\in S}z_{il}\) of degree \(a=|S|<j\) needs the row evaluations of \(\sum c_i z_{i,S}P_i\) only modulo \(2^{j-a}\). Their lowest bits have at most \(2^k\) possibilities, and the others cost at most \(D(j-a-1)\) bits. On the exact kernel of the companion tests, alternating the evaluations over all coordinate toggles in \(S\) shows \(2^a\sum c_i z_{i,S}P_i\in2^j E^+(L)\). Cancellation and (1) make \(\sum c_i z_{i,S}T_i\) a rational double. It therefore takes at most \(r(j-a-1)\) bits modulo \(2^{j-a}\). Multiplying the image size of the first projection by the size on its kernel gives (3). ([Nakayama’s lemma](https://stacks.math.columbia.edu/tag/00DV))

**Choosing the signs.** Assume \(M\ge C_j(H/\ell)^j\). Set \(q=\max(1,\lfloor H/\ell\rfloor)\le M\), partition the marks into \(q\) blocks of sizes differing by at most one, and take \(d=\lceil\log_2(M+1)\rceil\). Give the indices distinct labels \(x_i\in\mathbb F_{2^d}\) and the blocks distinct labels \(\lambda_v\) in this field. Choose two independent uniform polynomials \(f_0,f_1\) of degree at most three. In block \(v\) use the sign
\[
 \eta_i=\epsilon_v(-1)^{\operatorname{Tr}(f_0(x_i)+\lambda_v f_1(x_i))},
\]
with an independent uniform sign \(\epsilon_v\) for each block and absolute field trace. These are characters in \(b=8d+q\) binary parameters. Since \(M\le\tau(n)\) and \(\log\tau(n)\ll H/\ell\), we have \(u\ll H/\ell\). The divisor estimate follows by splitting primes at \(\sqrt{\log n}\) in \(\sum_{p^e\parallel n}\log(1+e)\). Equation (3) now gives \(K_j\ll_j(H/\ell)^j\), including \(j=1\). A largest fiber among the \(2^M\) subset sums has size at least \(2^{M-K_j}\). When \(M\ge2K_j+O(1)\), this exceeds the size of a binary Hamming ball of radius \(M/10\), since the binary entropy at \(1/10\) is below \(1/2\). Two subsets in this fiber therefore differ on at least \(M/10\) indices.

Let \(c\) be their difference. Its support meets \(\gg q\) blocks. For fixed \(g\), apply real linear functionals to (2) that are nonzero on every active mark. In either scalar form, each active block has an inner sum \(Y\) before applying \(\epsilon_v\). Its signs are four-wise independent by polynomial interpolation, so \(\mathbb EY^4\le3(\mathbb EY^2)^2\) and \(\Pr(Y\ne0)\ge1/3\). Two distinct block polynomials \(f_0+\lambda_v f_1\) are independent since the corresponding two-by-two matrix is invertible. Chebyshev's inequality thus leaves \(\gg q\) nonzero block sums for each form with probability \(1-O(1/q)\). Conditional on the inner signs, the independent \(\epsilon_v\)'s make a form with \(w\) nonzero blocks vanish with probability at most \(2^{-w}\binom w{\lfloor w/2\rfloor}\ll w^{-1/2}\). Indeed, after making the coefficients positive, subsets at a given sum form an antichain, to which Sperner's inequality applies. Both points in (2) are therefore nontorsion with probability \(1-O(q^{-1/2})\) for every fixed \(g\). Averaging gives one \(t_0\) with this same proportion of good \(g\)'s. Take one such \(g_0\) and replace \(c_i\) by \(c_i\eta_i(t_0)\chi_i(g_0)\). The companion becomes a Galois conjugate, the rational family is permuted, and both ordinary sums are nontorsion.

## Power classes separate at logarithmic order

**Theorem 2.** If two distinct represented sums \(s>t\) have \(s/t\in\mathbb Q^{\times m}\), then
\[
                         4n>(3m/\log4)^{3m}.
\]
Conversely, for **every \(m\ge2\)** there is an \(n\) with \(\log n=6m\log m+O(m)\) for which two different represented sums are themselves integer \(m\)-th powers. Thus if \(m_{\max}(X)\) is the largest exponent admitting a rational power-class collision for any \(n\le X\), then
\[
 (1/6-o(1))\frac{\log X}{\log\log X}\le m_{\max}(X)
 \le(1/3+o(1))\frac{\log X}{\log\log X}.
\]

For the bound, write \(s=kA^m,t=kB^m\) with coprime \(A>B\). Since \(n<s^3,t^3\le4n\),
\[
       1\le A-B<A(1-e^{-(\log4)/(3m)})<A(\log4)/(3m).
\]
For the construction take \(U=u^3,V=v^3\) with \(V<U<2V\). The pairs
\[
       (v(U+V),v(2U-V)),\qquad (u(U+V),u(2V-U))
\]
have sums \(3u^3v,3uv^3\) and common cube sum \(9UV(U^2-UV+V^2)\), by expansion. For even \(m\), taking \(u=(3m+1)^{m/2},v=(3m)^{m/2}\) already gives the claimed size and an \(m\)-th-power ratio, since \(U/V<e^{1/2}<2\).

To make both sums integer powers, use a Pell solution \(x^2-3y^2=1\) with \(8m\le B=3y^2<128m\), and set \(A=x^2=B+1\). Such a solution comes from iterating \((x,y)\mapsto(2x+3y,x+2y)\) from \((2,1)\) until the lower bound holds. The growth factor of \(y\) is at most four. For even \(m\), use \(u=A^{m/2},v=B^{m/2}\) above and scale both pairs by \(3^{m/2-1}\). Their sums become \((3xyA)^m,(3xyB)^m\).

For odd \(m\), prescribe \(s=(6xyA)^m,t=(6xyB)^m\). Put \(J=7x^{3m}, W=3^{(3m-1)/2}y^{3m}, q=J/W\), and take coordinate differences \(\Delta_s=s(4-49/q)\), \(\Delta_t=t(q-12)/3\). These are even integers since
\[
 \Delta_s=6^my^m(4x^{3m}-7W),\qquad
 \Delta_t=2^m3^{(m-1)/2}x^m(J-12W).
\]
Here \(q=7\sqrt3(A/B)^{3m/2}\) and \(3/256\le(3m/2)\log(A/B)<3/16\), giving \(49/4<q<15\). Both differences lie strictly between zero and their associated sum. The pairs \((s\pm\Delta_s)/2\) and \((t\pm\Delta_t)/2\) therefore have positive integer coordinates. They represent the same integer because \((1+3(\Delta_t/t)^2)/(1+3(\Delta_s/s)^2)=q^2/147=(s/t)^3\). In both parities \(A,B\asymp m,\ x,y\asymp\sqrt m\), proving the asserted size. ([Exact integer checks for both parities](../code/verify-power-classes.mjs))

There are also genuine collisions **over the cyclotomic field** at \(\log n=3m\log m+O(m)\) for every \(8\mid m\). Take \(b+a\sqrt2=(1+\sqrt2)(3+2\sqrt2)^v\) for the first \(b\ge2\sqrt m\). Then \(2a^2=b^2+1\), and \(b<14\sqrt m\). In the same cubic identity use \(u=2^{m/4}a^{m/2},v'=b^{m/2}\) in place of \(u,v\). Their cube ratio is \((1+b^{-2})^{3m/4}\le e^{3/16}\). The ratio of the two coordinate sums is \((\sqrt2a/b)^m\). Its positive \(m\)-th root is irrational and belongs to \(\mathbb Q(\zeta_m)\). Since \(\log u,\log v'=(m/4)\log m+O(m)\), the size follows. ([Cyclotomic checks](../code/verify-power-classes.mjs))

## Every off-diagonal pair gives nontorsion

**Theorem 3.** Let \(M_*\) count the unordered representations with \(a>b>0\), and let \(p\ge5\) be prime. Write \(F=\mathbb Q(\zeta_p)\), \(L_p=F(q^{1/p}:q\mid2n,\ q\text{ prime})\), and let \(J_p\) be the Jacobian of the smooth curve \(C_p:X^p=1+3Y^2\). If \(N_p\) is the number of rational \(p\)-th-power classes among the \(M_*\) coordinate sums \(s=a+b\), then
\[
                    \operatorname{rank}_{\mathbb Z} J_p(L_p)\ \ge\ (p-1)N_p .
\]
In particular, for each fixed \(\epsilon>0\), each sufficiently large \(n\), and **every prime \(p>(1/3+\epsilon)H/\log H\)**, the lower bound is \((p-1)M_*\). Theorem 2 separates the classes at that exponent. Bertrand’s postulate supplies such a prime of order \(H/\log H\).

**Fixed genus two.** On every fifth-power-free \(n\), the divisors have distinct fifth-power classes, so the single genus-two Jacobian \(J_5\) satisfies \(\operatorname{rank}J_5(L_5)\ge4M_*\). The same bound holds when at most one prime \(q\) has \(v_q(n)\ge5\). A ratio of divisors in the same fifth-power class would then be \(q^{5k}\), and the ratio of two distinct represented sums in decreasing order lies strictly between \(1\) and \(4^{1/3}\).

For a represented sum \(s\), put \(\gamma_s=4n/s^3\), \(y_s=(a-b)/s\), \(Q_s=(\gamma_s^{1/p},y_s)\) using the positive root, and \(R_s=[Q_s-\infty]\in J_p(L_p)\), where \(\infty\) is the unique point at infinity. **Every \(R_s\) with \(a>b\) is nontorsion.** For \(p\ge7\) use \(X'=X/4^{1/p}\), \(Y'=(1+\sqrt{-3}Y)/2\) to identify the pointed curve over \(\overline{\mathbb Q}\) with \(X'^p=Y'(1-Y')\). Grant and Shaulis classify the points whose difference from infinity is torsion. They are infinity, the two points with \(X'=0\), and those with \(Y'=1/2\). Our marks have \(X'>0\) and \(Y'\ne1/2\). For \(p=5\), put \(U=-X,\ V=\sqrt{-3}Y\), so \(V^2=U^5+1\). Arul’s classification gives additional torsion only on the orbit with \(U^5=4,\ V^2=5\). Our marks have \(U^5=-\gamma_s<0\) and \(V^2<0\), so they avoid the entire list. ([Grant–Shaulis, Theorem 1.1](https://math.colorado.edu/~grant/publications/grant-shaulis.pdf#page=3), [Arul, Theorem 6.2.21](https://arxiv.org/pdf/1910.14251#page=2))

Write \(\rho(X,Y)=(\zeta_pX,Y)\). The quotient by \(\rho\) has coordinate \(Y\) and genus zero. Consequently \(1+\rho+\cdots+\rho^{p-1}=0\) on \(J_p\), being the pullback of the divisor norm to the quotient. This gives an action of \(F\) on \(J_p(L_p)\otimes\mathbb Q\), with \(\zeta_p\) acting by \(\rho\). The genus is \((p-1)/2\), and \(H^1(J_p,\mathbb Q)\) is one-dimensional over \(F\). In particular \(1-\rho\) is an isogeny of degree \(p\).

The Galois group \(G_p=\operatorname{Gal}(L_p/F)\) acts on \(R_s\) by \(\chi_s(g)=g(\gamma_s^{1/p})/\gamma_s^{1/p}\in\mu_p\). Two characters coincide precisely when \((t/s)^{3/p}\in F\). If a rational number is a \(p\)-th power in \(F\), taking its norm to \(\mathbb Q\) and using \([F:\mathbb Q]=p-1\) shows it is a rational \(p\)-th power. Since \(p\nmid3\), equality of characters therefore means precisely \(s/t\in\mathbb Q^{\times p}\). A nontorsion mark for each distinct character gives \(N_p\) independent vectors over \(F\), by character orthogonality. Multiplying by \([F:\mathbb Q]\) proves the bound.

The Jacobian polarization gives more precise height information. For one mark \(R\) of height \(h>0\), its \(p\) rotations have pairings \(-h/(p-1)\) between distinct rotations. Indeed every absolute Galois conjugate of \(R\) is a rotation, and the automorphisms of \(F\) transitively permute the nontrivial powers of \(\rho\). Thus these pairings agree, and summing all rotations gives zero. Different character spaces are orthogonal. The isometry \(\rho\) lets one move \(\chi_s(g)\) to the other side of the pairing as its inverse, and the average of \(\chi_s^{-1}\chi_t\) vanishes when the characters differ. Consequently in \(J_p(L_p)\otimes\mathbb Q\),
\[
              \widehat h((1-\rho)^{-1}R)=\frac{p+1}{12}\widehat h(R).
\]
Indeed \((1-\rho)^{-1}=-\sum_{k=0}^{p-1}k\rho^k/p\), and the pairing reduces the calculation to \(\sum_{k=0}^{p-1}(k-(p-1)/2)^2=p(p^2-1)/12\). The factor increases the height for \(p\ge13\).

## A fixed cubic twist rules out an ambient rank bound

**Theorem 4.** There are arbitrarily large fifth-power-free integers \(n=1729D^3\) and an absolute \(c>0\) such that, **simultaneously for every prime \(p\ge5\)**,
\[
             \frac{\operatorname{rank}_{\mathbb Z}J_p(L_p)}{p-1}
              \ \ge\ \exp\!\left(\frac{c\sqrt{\log n}}{\log\log n}\right).
\]
These \(n\) each have the two scaled representations coming from \(1729=1^3+12^3=9^3+10^3\), and \(R(n)\ll(1+\log n)^{C_0}\) for a fixed \(C_0\).

Let \(X\) be large and let \(h\sim X/(2\log X)\) count primes \(q\le X\) congruent to one modulo three. Take \(k=\lfloor\sqrt X/(10\log X)\rfloor\). Choose \(k\) distinct such primes. In the Eisenstein integers, choose one of the two conjugate prime factors at each, and multiply. These choices give \(2^k\binom hk\) distinct ideals and generators \(\alpha\) of modulus at most \(X^{k/2}\). Multiply each generator by a unit to put its argument in \([-\pi/6,\pi/6]\). Its trace is a positive integer at most \(2X^{k/2}\). No generator is real since its norm is a nontrivial square-free integer. Thus some common trace \(t\) occurs for at least \((2h/(k\sqrt X))^k/5\ge\exp(c_1 k)\) generators, using \(\binom hk\ge(h/k)^k\). Each norm \(N\) occurs at most twice at this trace, since \(\alpha\) solves \(Z^2-tZ+N=0\). ([Prime number theorem in arithmetic progressions, Theorem 4.12](https://kskedlaya.org/ant/chap-primes-in-ap.html))

Write \(\alpha=(t+b\sqrt{-3})/2\). Then \(0<|b|/t\le1/3\) by the angle restriction, and \(t,b\) have the same parity. The positive integers \((t+|b|)/2,(t-|b|)/2\) have sum \(t\) and cube sum \(tN\), since \(4N=t^2+3b^2\). Retain one generator per norm. The integers \(tN\) have pairwise distinct cube-free parts because the ratio of two distinct square-free norms has a prime valuation \(1\) or \(-1\).

Let \(D\) be the product of the distinct primes dividing \(t\prod_q q\), and set \(n=1729D^3\). Then \(n\) is fifth-power-free, and \(\log D=X/2+o(X)\) by the prime number theorem and \(\log t=O(k\log X)=O(\sqrt X)\). For every \(p\ge5\) the points
\[
      \left((4N/t^2)^{1/p},\,|b|/t\right)
\]
belong to \(C_p(L_p)\), since all prime divisors of \(2tN\) divide \(2n\). Each is nontorsion after subtracting infinity, by Theorem 3 applied to the positive pair at \(tN\). Distinct \(N\)'s give different Kummer characters since their ratios are never rational \(p\)-th powers. The character-space argument of Theorem 3 gives \(p-1\) independent rank directions per norm. Since \(\log n\sim3X/2\), this proves the displayed bound with the same \(n\) and an absolute \(c\) for all \(p\).

Meanwhile every representation of \(n=1729D^3\) gives a rational point \((a/D,b/D)\) on the single elliptic curve \(u^3+v^3=1729\). Its projective height is \(O(\log n)\), by using coordinates \([a:b:D]\). The hyperplane divisor is equivalent to three times the origin flex, so its canonical height is also \(O(\log n)\). The Mordell–Weil theorem gives this fixed rational group finite rank. Packing in its canonical-height norm gives the claimed fixed power of \(\log n\), unconditionally.

**A numerical example.** Take \(D=7\cdot13\cdot19\cdot31\cdot37\cdot43=85{,}276{,}009\) and \(n=1729D^3\). Enumerating all 8,000 divisors of \(n\) gives exactly the two unordered representations \((D,12D)\) and \((9D,10D)\). To check the rank discrepancy at \(p=5\), enumerate \(1\le v<u\le500\) with \(u+v\) and \(u^2-uv+v^2\) supported on the primes of \(2n\). Reducing the valuations of \(4(u^2-uv+v^2)/(u+v)^2\) modulo five gives 80 distinct classes. Theorem 3's character argument therefore proves \(\operatorname{rank}J_5(L_5)\ge320\). The two representations of \(n\) and their rotations generate a subgroup of rank eight. [Exact divisor and power-class enumeration](../code/verify-power-classes.mjs)

## What would give the pointwise bound?

Theorem 1 allows a signed sum with many terms. Its height can therefore exceed \(4^j\) times the minimum positive height, as divisibility requires. At separating primes the rotations of the actual representations in Theorem 3 generate a subgroup of rank exactly \((p-1)M_*\). Theorem 4 rules out a uniform polylogarithmic upper bound for the normalized ambient rank, even with a choice of prime depending on \(n\). The additional rank already comes from positive cube pairs with the right prime support and real range. Their values \(4N/t^2\) lie in distinct rational cube classes, while every actual value \(4n/s^3\) for a fixed \(n\) belongs to the *same* cube class and requires the integer divisor \(s\mid n\). Bounding the number of such values is the remaining pointwise question.

**Conditional solution.** Assume Pasten’s weak logarithmic-error Conjecture 2.3 for the fixed elliptic curve \(E:X^3+Y^3=Z^3\) over \(\mathbb Q\), divisor its origin \(O=[1:-1:0]\), and degree bound three. Theorem 3.3 of that paper gives \(\operatorname{rank}E(K)\le B\) for all number fields \(K\) of degree at most three, with a single \(B\). Write \(n=d_0t^3\) with \(d_0\) cube-free. Every ordered representation gives a distinct point \((a/\sqrt[3]n,b/\sqrt[3]n)\) on \(E(\mathbb Q(\sqrt[3]{d_0}))\). The coordinate \(X/Z\) has pole divisor linearly equivalent to \(3O\), so \(3\widehat h=h(X/Z)+O_E(1)\), and \(3h(a/\sqrt[3]n)=h(a^3/n)\le\log n\). Northcott’s theorem supplies a uniform positive lower bound for nontorsion heights and an absolute torsion bound on this fixed curve in degree at most three. Packing the points in the canonical-height norm now gives \(R(n)\ll_E(1+C_E\sqrt H)^B\). This proves Erdős’s assertion under exactly the stated conjectural input. ([Pasten, Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3), [earlier conditional argument and unconditional cofactor bounds](<Two cube representation bounds.md>))

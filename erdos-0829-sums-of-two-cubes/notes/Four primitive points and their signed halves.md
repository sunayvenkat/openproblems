# Four primitive points and their signed halves

Let \(N=dq^3>2\), with \(d>0\) cube-free. An unordered positive coprime pair \(a^3+b^3=N\) gives the sign pair \(\pm(a/q,b/q)\) on the elliptic curve \(F_d:u^3+v^3=d\) with the infinity flex as origin. Let \(G_q\) be the subgroup with reduced denominator divisible by \(q\), including the origin.

**Theorem.** Every rationally independent set of up to four represented points generates a saturated subgroup of \(G_q\). In particular any dependence modulo \(2G_q\) among four distinct unsigned primitive pairs comes from a genuine signed equality \(P_1+P_2=P_3+P_4\) after orienting the pairs. If the represented points span rank four, there are at most six different unordered pairs. Five independent points stay independent modulo every odd prime, six modulo every prime at least five, and seven modulo every prime at least seven.

## An exact height interval

For \(R=(a/w,b/w)\) on \(F_d\), choose coprime homogeneous coordinates with \(w>0\). Cube-freeness gives \(\gcd(a,b)=\gcd(ab,w)=1\). Use the isogeny

\[
 \phi(R)=Q=(-ab/w^2,\ a^3/w^3),\qquad E'_d:Y^2-dY=X^3 .
\]

Its three kernel points are the three infinity flexes on the Fermat cubic. Only the identity is real or rational. It is therefore an isomorphism of the real circles and is injective on rational points. The square-root denominator of \(X(Q)\) is exactly \(w\). This also realizes \(G_q\) as the pullback of the appropriate formal group filtrations. Use \(H(R)=\widehat h_{E'_d}(Q)\), the canonical height for \((O)\). The isogeny and the denominator assertion are also obtained directly from \(uv(u+v)\) and the displayed equation. [Explicit isogeny and height comparison](heights-and-units.md) · [Denominator subgroup](secants.md#distinct-primitive-representations-modulo-doubling)

Normalize each local Néron function by \(\lambda_v(Q)-\frac12\log|X(Q)|_v\to0\) at \(O\). In this convention \(H(R)=\sum_v\lambda_v(Q)\), and \(\lambda_v([m]Q)=m^2\lambda_v(Q)-\log|\psi_m(Q)|_v\) where applicable. Adding the discriminant constants in the invariant convention gives the same global sum by the product formula. The discriminant of the displayed integral model is \(-27d^4\). Its valuation is less than 12 at every prime, so this model is minimal. At nonsingular reduction the finite local height is \(\frac12\log^+|X|_p\). [Silverman, Proposition 3.1 and its proof](https://www.numdam.org/item/10.5802/jtnb.820.pdf) · [Cremona, Prickett and Siksek, Proposition 5, in twice this normalization](https://johncremona.github.io/papers/CPS.pdf)

At every \(p\mid w\), \(Q\) reduces to \(O\), and the local contribution is \(v_p(w)\log p\). At \(p\mid d,\ p\nmid w\), both \(a,b\) are units, so \(Q\) is a smooth affine point of the reduction \(Y^2=X^3\), including in characteristics two and three. The only other possible bad prime is 3. If \(3\nmid dw\), the reduction is singular exactly when \(a\equiv b\ne0\bmod3\), since \(2Y-d=(a^3-b^3)/w^3\). Write \(\delta(R)=1\) in this case, and zero otherwise.

At a singular point put \(v=v_3(2Y-d)\). Then \(v\ge2\) because cubes of equal units modulo three are equal modulo nine. The denominator of the duplication formula for \(X(2Q)\) is \(4X^3+d^2=(2Y-d)^2\), and its numerator is \(X(X^3-2d^2)\). Here \(X\) is a unit and \(X^3-2d^2=((2Y-d)^2-9d^2)/4\) has valuation exactly two. Thus \(2Q\) is formal of depth \(v-1\), and the local duplication identity gives \(4\lambda_3(Q)=(v-1)\log3-v\log3=-\log3\). If \(2Y=d\), the formula follows by continuity within the singular residue class. Consequently

\[
                    H(R)=\log w+\lambda_\infty(Q)
                                  -\frac{\delta(R)}4\log3 .                 \tag{1}
\]

Write \(t\in\mathbb R/\mathbb Z\) for the real period coordinate on \(E'_d\) with \(t(O)=0\). The two axis endpoints of the positive Fermat arc map to the order-three points \((0,0),(0,d)\) at \(1/3,2/3\). The positive arc lies between these parameters, on the side containing the order-two point \(T\) at \(1/2\). The minimum of \(\lambda_\infty\) over the whole real curve occurs at either axis endpoint \(A\), and its maximum on the closed positive arc occurs at \(T\).

For a proof, the automorphism \((X,Y)\mapsto(\zeta X,Y)\) fixes \(O,A\) and preserves the complex Néron function for \(O\). The additive constant in this invariance is zero by the normalization at \(O\), since \(|\zeta|=1\). The derivative at \(A\) vanishes, as a nontrivial rotation fixes no nonzero real covector. Evenness gives another stationary point at \(t=1/2\). Along the real uniformizing parameter \(z\) the sigma expression for the local height is \(-\log|\sigma(z)|\) plus a real quadratic and a constant. Its second derivative in \(t\) is a positive multiple of \(\wp(z)\) plus a constant, using \(-(\log\sigma)''=\wp\). The real \(\wp\) decreases strictly from infinity to the real half-period on this interval. This follows as well from its differential equation and its single real branch value. Thus \(\lambda_\infty'\) is strictly concave on \((0,1/2)\). Its zeros at \(1/3,1/2\) imply it is negative before \(1/3\) and positive after it. Symmetry gives the assertion on the rest of the circle. [Silverman, *Advanced Topics*, Chapter VI on the archimedean local height](https://www.math.brown.edu/johsilve/ATAECHome.html) · [Weierstrass function identities](https://dlmf.nist.gov/23.2)

Since \(2A=-A\) and \(|\psi_2(A)|=d\), the local duplication identity gives \(\lambda_\infty(A)=\frac13\log d\). At \(T\) one has \(Y=d/2,\ X^3=-d^2/4\), and \(\psi_3(T)=3X^4+3d^2X\). Using \(3T=T\) gives the exact oscillation

\[
 D=\lambda_\infty(T)-\lambda_\infty(A)
            =\frac{\log3}4-\frac{\log2}3
            =\frac1{12}\log(27/16)=0.0436040\ldots .                       \tag{2}
\]

For an input pair let \(\delta_0=\delta(P)\). It equals one precisely when \(N\equiv2,7\bmod9\), since unit cubes are \(\pm1\bmod9\). Every nonzero \(R\in G_q\) satisfies \(\delta(R)\le\delta_0\). Indeed if \(3\mid q\) then \(3\mid w\), and if \(3\mid d\) the point is nonsingular as above. In the remaining case \(3\nmid dq\), singular reduction at some point implies \(d\equiv\pm2\bmod9\), hence \(N\equiv\pm2\bmod9\). Therefore, with \(L=\frac13\log N-\frac14\delta_0\log3\), equations (1)–(2) yield

\[
  H(R)\ge L+\log(w/q)\quad(0\ne R\in G_q),\qquad
             L\le H(P)\le L+D\quad(P\text{ represented}).                 \tag{3}
\]

As a numerical check independent of the local duplication calculation, take the first six multiples of the points arising from \((1,2),(2,3),(1,4),(1,6),(1,12),(9,10),(7,8),(33193,6518),(10230894,11824693)\). Compute \(t\) by the real part of the elliptic logarithm divided by the real period. With \(\rho=-\exp(-\pi/\sqrt3)\), set \(f(t)=-\log|\sin\pi t|-\sum_{j=1}^{75}\log(1+\rho^{2j}-2\rho^j\cos 2\pi t)\). Substituting \(\lambda_\infty=(\log d)/3+f(t)-f(1/3)\) in (1) agreed with one half of PARI/GP 2.17.4's \(\mathtt{ellheight}\) at all 54 points, including three singular reductions at three. The maximum absolute difference at 77-digit working precision was under \(4\cdot10^{-60}\). [PARI functions and height normalization](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellheight)

## The four-point divisibility test

Suppose independent represented \(P_1,\ldots,P_4\) satisfy \(\sum P_i\in2G_q\). Every signed half \(R_\epsilon=\frac12\sum\epsilon_iP_i\) then belongs to \(G_q\) and is nonzero. The rational torsion on a positive-rank cubic twist is trivial, so all these halves may also be obtained by subtracting selected \(P_i\) from one fixed half. Group the eight sign classes modulo overall negation into two groups, one with even sign parity and one with odd. In each group take the representative with first sign positive. The resulting four sign vectors are mutually orthogonal. The quadratic height identity gives \(\sum_{\epsilon} H(R_\epsilon)=\sum_i H(P_i)\) for **each** group. If \(w_\epsilon\) is the reduced denominator of a half, (3) gives

\[
    \prod_{\epsilon}(w_\epsilon/q)\ \le\ e^{4D}
                       =3/2^{4/3}<2 .
\]

Every factor is a positive integer. All sixteen signed halves consequently have denominator exactly \(q\). This conflicts with the reduction at two in every case.

- If \(e=v_2(q)>0\), work with \(\phi(R_\epsilon)\) in the depth-\(e\) formal group modulo the subgroup of depth \(e+1\). This quotient has order two. The exact denominators of the \(P_i\) give nonzero residues, so changing one sign subtracts a nonzero residue. Some half must have deeper denominator.
- If \(q\) is odd and \(d\) even, the image of \(G_q\) lies in the nonsingular group of \(Y^2=X^3\bmod2\), which consists of \(O\) and \((1,1)\). All represented points reduce to \((1,1)\) since both coordinates of a primitive pair at even \(N\) are odd. Two halves differing by one sign again cannot both reduce away from \(O\).
- If \(dq\) is odd, the good reduction \(Y^2+Y=X^3\bmod2\) has the three points \(O,(0,0),(0,1)\). Every represented point has nonidentity reduction. Choose signs so that two signed reductions are each of the two nonidentity values. Their sum is zero, so the selected half reduces to \(O\) because doubling is invertible on this group of order three.

This rules out the four-point relation modulo \(2G_q\). The same shell (3), applied to independent random rounding of the half coefficients with mean zero, immediately excludes support at most three because the expected height is at most \(3(L+D)/4<L\). The two-torsion assertion also follows directly here from (3), since the least \(N>2\) with a positive coprime pair is nine. [Formal reduction quotients, Silverman, Chapters IV and VII](https://www.math.brown.edu/johsilve/AECHome.html)

For a direct arithmetic test, the Gascoigne fiber \(N=1801049058342701083\) has \(q=1\) and the four pairs \((92227,1216500),(136635,1216102),(341995,1207602),(600259,1165884)\). At \(p=5,17,41,53\) the smooth-order group sizes on \(E'_d\) are \(6,18,42,54\), all twice odd. Multiply each of the four images by half the indicated order and record 1 for the nonzero element of order two. The resulting rows are \(0001,1111,1011,1100\); they have binary rank four. This checks independence by an entirely finite calculation at an actual four-point input. [Gascoigne’s listed four-way value](https://oeis.org/A080642) · [A separate mod-three certificate](secants.md)

For completeness let an independent set have a nontrivial relation modulo an odd prime \(\ell\), with support \(t\le4\). Write \(S=(\sum a_iP_i)/\ell\in G_q\), \(0<a_i<\ell\). For each \(m=1,\dots,\ell-1\) let \(u_i=\{ma_i/\ell\}\). Independently select \(\eta_i=1\) with probability \(u_i\) and \(0\) otherwise. Then \(R=\sum_i(u_i-\eta_i)P_i\) belongs to \(G_q\) and is nonzero, since \(mS\) does not lie in the integer span of the independent points. The expected height for fixed \(m\) is \(\sum_i u_i(1-u_i)H(P_i)\). Averaging in \(m\) gives \(\frac{\ell+1}{6\ell}\sum_iH(P_i)\). The factor \(t(\ell+1)/(6\ell)\) is at most \(8/9\) here. But \(L>8D\) for \(N\ge7\), so this expected height is strictly below \(L\), contradicting (3). All prime indices are now excluded. This proves saturation of every independent set of up to four points in \(G_q\). [Random coefficient rounding proof](primitive%20pairs%20and%20the%20height%20regulator.md#which-independent-sets-of-pairs-can-lose-rank-modulo-a-prime)

If four different unsigned pairs are dependent modulo two, they are now dependent over \(\mathbb Q\). Every triple is independent by the [two-pair bound in rank two](primitive%20pairs%20and%20the%20height%20regulator.md). Each triple is therefore a basis for the saturation of the same rank-three subgroup. Express one point in the basis consisting of the other three. Replacing each basis vector in turn by that point gives a basis again, so the absolute value of each of its three coefficients is one. This proves the stated signed equality.

## Larger supports and the rank-four count

For an odd prime \(p\) choose a multiple of a proposed relation and signs of its independent points so that \(pR=\sum_{i=1}^t n_i P_i\) with \(1\le n_i\le(p-1)/2\). The letter \(P_i\) now denotes the chosen orientation, which remains a positive representation. Write \(\sigma=\sum_i n_i\). As the nonzero multiplier varies, the average of \(\sigma\) is \(t(p+1)/4\). The quadratic height identity

\[
 (2p-\sigma)H(R)+\sum_i n_i H(R-P_i)=\sum_i n_iH(P_i)                  \tag{4}
\]

follows by expansion and \(pR=\sum n_iP_i\). All points on its left are nonzero by independence, apart from the irrelevant empty relation. Thus if some multiplier gives \(\sigma<2p\), it is necessary that \((2p-\sigma)L\le\sigma D\). This is the weighted form of Watson's identity for short lattice vectors, here with the explicit error \(D\). [Martinet, *Bases of minimal vectors in lattices, II*](https://jamartin.perso.math.cnrs.fr/Publications/arch2a.pdf)

For \(t\le5,p=3\) take \(\sigma=t\le5\). For \(t\le6,p\ge5\), take \(\sigma\le t(p+1)/4\le9p/5\). In both cases \(\sigma/(2p-\sigma)\le9\), while \(L>9D\) already for \(N\ge9\). These exclude the asserted odd-prime dependencies for five and six points. For \(t=7,p\ge11\), the average bound gives \(\sigma/(2p-\sigma)\le21\). At \(p=7,t=7\) the average equals 14. If all three multipliers up to sign gave 14, then the counts of coefficient magnitudes \(1,2,3\) would all be equal. Multiplication modulo seven cyclically permutes these three magnitude classes, and equality of their three weighted sums with weights \(1,2,3\) forces equality of the counts. Their total is seven, so some \(\sigma\le13\) and \(\sigma/(14-\sigma)\le13\). For \(N\ge100\) one has \(L>21D\). A smaller \(N\) cannot have seven different pairs, since the smaller summand is at most three and determines the larger one. This gives the assertion for seven. In particular the possible prime divisors of the saturation index for an independent set of five, six, or seven pairs belong, respectively, to \(\{2\}\), \(\{2,3\}\), or \(\{2,3,5\}\).

There is an independent two-adic check at the critical value \(\ell=t=5\) of the random rounding argument. Its averaged height is exactly the mean of the five represented heights. Assuming a nontrivial congruence therefore gives \(\mathbb E\log(w(R)/q)\le D\). In the depth quotient of order two if \(q\) is even, or the additive reduction of order two if \(q\) is odd and \(d\) is even, varying any one \(\eta_i\) changes the residue by the nonidentity element. For each fixed \(m\), both choices have probability at least \(1/5\), so \(w(R)/q\) is even with probability at least \(1/5\).

For odd \(N\) use the good-reduction group of order three. Apart from translation, the reduction of \(R\) is a sum of five independent Bernoulli multiples of nonidentity elements. Each nontrivial Fourier coefficient of a summand has absolute value \(\sqrt{1-3u_i(1-u_i)}\le\sqrt{13/25}\). Fourier inversion bounds the probability of reduction to \(O\) from below by \((1-2(13/25)^{5/2})/3>1/5\). This again gives \(\mathbb E\log(w(R)/q)\ge(\log2)/5>D\). The contradiction proves independence modulo five.

Finally suppose the points span rank four. The binary residue columns give the same linear independence structure as the columns over \(\mathbb Q\), by the four-point theorem. No three different columns are dependent over either field. Indeed the prior bound \(M\le2^{s-1}\) on a subgroup of rank \(s\) allows only two pairs in a rank-two subgroup. If there is a binary odd circuit, it has length five, hence is equivalent to \(e_1,e_2,e_3,e_4,(1,1,1,1)\). Every other nonzero binary vector is a sum of two of these five, and would create a forbidden triple. If there is no odd circuit, parity of the coefficients defines a linear functional taking value one on each represented column. Thus the points belong to an affine binary 3-space of eight points. Removing one point from the eight gives the dual Fano matroid, which has no characteristic-zero representation. To see the identification, translate the omitted point to \((1,0,0,0)\); the remaining seven columns are \((1,v)\) with \(v\in\mathbb F_2^3\setminus\{0\}\). Their kernel is the row span of the three-by-seven matrix whose columns are the seven \(v\), by direct multiplication and its dimension three. This is a dual representation of the Fano plane. An affine set of size at least seven would contradict real representability. Hence there are at most six unordered primitive pairs in rank four. Whether the six-point alternative occurs on a rational fiber, and how to control failures with support at least five modulo two or three, remain open here. [Rank-two bound and classification of dependent quadruples](primitive%20pairs%20and%20the%20height%20regulator.md) · [Tutte’s Fano obstructions](https://www.math.lsu.edu/~oxley/ahjo.pdf)

Six pairs in rank four would force three positive secants with a common elliptic sum. The two missing vertices of the affine cube have a nonzero binary difference \(h\). The other six vertices therefore form three disjoint pairs with that binary sum. Given one pair \(P,Q\), associate its two unsigned elliptic points \([P+Q],[P-Q]\), where brackets identify negation. Any two of the three associated two-element sets intersect because their four endpoints lift to a signed parallelogram. The three sets are distinct, since the two unsigned sums recover the original pair up to signs by halving. Three distinct pairwise intersecting two-element sets either share one element or have the form \(\{U,V\},\{V,W\},\{W,U\}\). The latter would put all six original points in rational rank at most three. Thus all three share one elliptic point up to sign, and swapping the two coordinates of individual endpoints orients the three chords to have the same sum while retaining positivity. The same pairwise-intersection argument applies in every rank to pairs with any fixed binary sum. If more than three distinct pairs share that signature, all of them share a genuine unsigned sum or difference. [Three prescribed secant directions occur at finitely many primitive inputs](secants.md)

## A positive parallelogram determines its translate

Let \(S\) be the full set of signed positive primitive points for one \(N=dq^3>2\), so that \(S=-S\). Fix two nonzero elliptic points \(U,V\). There are at most two points \(P\) for which \(P,P+U,P+V,P+U+V\) all belong to \(S\). If both occur, the two parallelograms are negatives of each other. This holds when the directions are dependent or equal.

Indeed, write \(f(t)=\lambda_\infty(Q(t))\) on the open positive arc \(I=(1/3,2/3)\). On \(S\) the finite contribution \(H-f\) is the same constant by (1). Completing the square gives \((2Y-d)^2=4X^3+d^2\), so \(g_2=0\) in the Weierstrass uniformization. If \(\omega>0\) denotes the full real period, the sigma formula gives \(f''(t)=\omega^2\wp(\omega t)+c\). Consequently

\[
                f''''(t)=6\omega^4\wp(\omega t)^2>0 \qquad (t\in I).
\]

Here \(\wp=X<0\) on the open positive arc, as follows directly from \(X=-uv\). Evenness of the local height gives \(f(1-t)=f(t)\). [Weierstrass differential identity (23.3.12)](https://dlmf.nist.gov/23.3.E12)

Any oriented edge of a parallelogram in \(I\) has a unique common real increment in \((-1/3,1/3)\), because its residue modulo one is fixed. Reversing either direction translates the base vertex bijectively, so assume the two increments are \(\alpha,\beta>0\). Then every possible base parameter \(x=t(P)\) lies in \((1/3,2/3-\alpha-\beta)\). For the canonical-height pairing \(\langle U,V\rangle=(H(U+V)-H(U)-H(V))/2\), quadraticity gives

\[
  f(x+\alpha+\beta)-f(x+\alpha)-f(x+\beta)+f(x)
                     =2\langle U,V\rangle .
\]

The second derivative of the left side is the integral of \(f''''(x+s+t)\) over \(0\le s\le\alpha,\ 0\le t\le\beta\), hence is strictly positive. The left side is also invariant under \(x\mapsto1-\alpha-\beta-x\). A level therefore has at most two roots, related by that reflection. Injectivity of the real elliptic parameter shows that the reflected base is \(-P-U-V\), proving the assertion.

There is an algebraic version which records the normalized rational unit and also treats mixed-sign integer pairs. Work with the images of \(P,U,V\) on \(E'_d\); the isogeny is injective on the rational points under consideration. For the fixed nonzero directions take any rational function \(g\) with

\[
       \operatorname{div}(g)=(O)+(-U-V)-(-U)-(-V).
\]

The divisor has degree zero and elliptic sum zero, so it is principal over \(\mathbb Q\). There is no cancellation for nonzero \(U,V\), even when \(U=V\) or \(U=-V\). Thus \(g\) has degree two. At each finite prime \(p\), additivity, translation and the principal-divisor rule for local Néron functions give

\[
   \lambda_p(P+U+V)-\lambda_p(P+U)-\lambda_p(P+V)+\lambda_p(P)
                                     =-\log|g(P)|_p+c_{p,U,V}.
\]

At fixed \(N=dq^3\), every primitive representation, including a mixed-sign pair, has the same individual finite local heights derived in (1). A parallelogram of such points therefore makes the left side zero at every prime. Comparing two base points \(P,P'\) cancels \(c_{p,U,V}\), giving \(g(P)/g(P')\in\mathbb Q^\times\) of valuation zero at every prime, including three. This proves the exact unit identity \(g(P)/g(P')=\pm1\), independent of the scaling of \(g\). The signed primitive fiber with both signs of coordinates allowed has at most **four** base points for any fixed nonzero \(U,V\). In the positive problem its admissible real base interval is connected and avoids the divisor of \(g\), so the unit is \(+1\) and the bound becomes two. In a degree-two fiber \(\{P,P'\}\), the divisor of \(g-g(P)\) gives \(P+P'=-U-V\), identifying the second base point. [Néron functions under addition, principal divisors and translation, Müller and Stoll, Proposition 8.1](https://arxiv.org/pdf/1603.00640#page=26) · [Degree-zero divisors on an elliptic curve, Silverman, Chapter III](https://www.math.brown.edu/johsilve/AECHome.html)

More generally let \(\{T_i\}\) be distinct rational offsets admitting a nontrivial integer relation \(\sum_i c_i=0,\ \sum_i c_iT_i=O\), and set \(b=\sum_{c_i>0}c_i\). Form the function with divisor \(\sum_i c_i(-T_i)\). At every base \(P\) with all \(P+T_i\) primitive for one \(N\), the same local argument makes its nonzero rational value equal up to sign to its value at any other such base. Its degree is \(b\), so there are at most \(2b\) such bases with signs unrestricted. Positive bases number at most \(b\). Indeed, relative to one chosen offset all other increments have unique lifts in \((-1/3,1/3)\); the allowed base interval is an intersection of translates of \(I\). The rational function has constant sign there.

There is a coefficient-independent bound. If \(m\) coefficients of the relation are nonzero, the logarithmic differential \(dg/g\) has exactly \(m\) simple poles: the residue at each \(-T_i\) is \(c_i\), nonzero in characteristic zero. A nonzero meromorphic differential on an elliptic curve has divisor of degree zero, so \(dg/g\) has only \(m\) zeros counted with multiplicities. If \(k\) admissible positive bases have the same value of \(\log|g|\), Rolle's theorem gives \(k-1\) different real zeros between them within their common interval. Thus there are at most \(\min(b,m+1)\) positive translates. With signs unrestricted the \(m\) poles of \(dg/g\) cut the connected real circle into \(m\) intervals. Summing Rolle's theorem on the intervals gives at most \(2\min(b,m)\) translates.

In particular, suppose \(X,Y\) are nonempty sets of rational elliptic points and \(X+Y\) consists entirely of positive primitive points of one input. Let \(t\) be the rational rank of the subgroup generated by \(Y-Y\). If \(|Y|\ge t+2\), any \(t+2\) distinct offsets in \(Y\) admit an integer affine relation (clear denominators and any torsion). Applying the bound with \(m\le t+2\) gives \(|X|\le t+3\). In an ambient group of rank \(r\), every such complete additive rectangle satisfies \(\min(|X|,|Y|)\le r+3\). For these twists rational three-descent gives \(r\ll1+\omega(3d)\), so the smaller side is \(O(\log(2N)/\log\log(3N))\) uniformly. A finite set of many individual representations need not contain a large complete rectangle. [Rank estimate by descent](additive-structure.md)

Choose **any** one orientation from each of \(M\) different unsigned pairs, giving \(A\subset S\) with \(A\cap(-A)=\varnothing\). For each \(U\ne O\), the translate intersection \(A\cap(A-U)\) is a Sidon set in the elliptic group. Indeed, a nontrivial equality of two unordered pair sums there, with repetitions allowed, would give a parallelogram with two nonzero directions whose translate by \(U\) also lies in \(A\). The two base points differ, so the second parallelogram would be the negative of the first, contradicting the choice of orientations. Equivalently, every elliptic cube with vertices in \(A\) has at most two nonzero directions.

Let \(E(A)=\#\{(P_1,P_2,P_3,P_4)\in A^4:P_1+P_2=P_3+P_4\}\). For every \(j\ge1\), the number \(Q_j(A)\) of ordered tuples \((P,U_1,\ldots,U_j)\) with all \(2^j\) subset-sum vertices in \(A\) is exactly

\[
 Q_j(A)=M+jM(M-1)+\binom j2\bigl(E(A)-2M^2+M\bigr).
\]

Choose the zero, one or two positions containing a nonzero direction. The two-direction count removes the \(2M^2-M\) two-cubes with a zero direction from \(E(A)\). Thus \(Q_3(A)=3E(A)-3M^2+M\), and the unnormalized cube inequality \(Q_3(A)\ge E(A)^4/M^8\) gives \(E(A)\le3^{1/3}M^{8/3}\). The [separate binary-space proof](parity%20cubes%20and%20primitive%20sums.md) also bounds energy after reduction modulo two. The translate theorem concerns equalities in the elliptic group itself. [Kerr, Shkredov, Shparlinski and Zaharescu, Lemma 6.2](https://arxiv.org/pdf/2103.09405#page=31)

The exact local height in this argument carries additional information beyond its interval of length \(D\). In the [Craig-lattice construction](adaptive-clearing.md#a-divisor-model-satisfying-the-sharp-quadratic-height-comparison), the entire shortest shell consists of the signed weight-\(h\) binary vectors in one class of power sums, with \(\exp(\Omega(\sqrt r))\) unsigned vectors in rank \(r\). Their common integer linear functional \(e(z)=\sum z_i/h\) has value \(\pm1\), so every shortest vector has nonzero reduction modulo both two and three. Taking \(t(z)=e(z)/2+\sum_i\epsilon_i z_i\bmod1\), with \(1,\epsilon_1,\ldots,\epsilon_r\) rationally independent and \(|\epsilon_i|<1/(12h)\), gives an injective circle homomorphism placing the entire shell in \(I\). Thus neither the short height interval, the binary or ternary reduction at two, nor even injectivity and real-arc positivity together imply polynomial growth in rank. The parallelogram proof uses the exact equality \(H=f+\mathrm{constant}\) at each represented point. [Shortest-shell classification](adelic-denominator-completion.md) · [Bennett, Hhan, Li and Stephens-Davidowitz, Section 4](https://arxiv.org/pdf/2610.14380#page=13)

# Four relative Eisenstein directions across all twists

For a positive primitive pair \(P=(a,b)\) put \(F(P)=\omega(a+\omega b)\), where \(\omega^2+\omega+1=0\). Its **direction** is its class in \(K^\times/\mathbb Q^\times\), \(K=\mathbb Q(\omega)\). A direction specifies at most one primitive pair with positive coordinates in this orientation. Fix four distinct relative directions \(\gamma_0=1,\gamma_1,\gamma_2,\gamma_3\). Count ordered quadruples of primitive pairs with \(F(P_i)/F(P_0)\) in direction \(\gamma_i\), on the same positive cube-free twist, at any four denominators. Count a quadruple just once over all multipliers that clear it.

**The number of these quadruples over all twists together is at most \(C^{1+\omega(\Delta)}\), with \(C\) absolute.** To compute \(\Delta\), take coprime integral coefficient representatives \(\gamma_i=s_i+t_i\omega\), up to sign. Put
\[
 L_i(u,v)=\mathrm{Nm}(\gamma_i)\big((2s_i-t_i)u-(s_i+t_i)v\big),
 \qquad
 \Delta=6\prod_{i<j}|\det(L_i,L_j)|.
\]
The determinants use the two coefficients of each form. The bound ignores the heights and ranks of all the original twists, the prime supports of the denominators and all rational rescalings of the relative factors. Three directions can recur at distinct occupied denominators on infinitely many distinct twists, as proved below.

## The common norm cancels

For \(F=u+v\omega=F(a,b)\) one has \(u=-b,\ v=a-b\) and
\[
            h(F):=-\mathrm{Nm}(F)\operatorname{Tr}(F)=a^3+b^3.
\]
Consequently \(h(\gamma_i F)=-\mathrm{Nm}(F)L_i(u,v)\). If \(F(P_i)=r_i\gamma_i F(P_0)\) with \(r_i\in\mathbb Q^\times\) and \(h(F(P_i))=dq_i^3\), then
\[
                 \frac{L_i(u,v)}{L_0(u,v)}
                     = \left(\frac{q_i}{r_iq_0}\right)^3 .
\]
All four forms are nonzero at this point. Their branch points on the projective line are distinct, since the determinant of their coefficient vectors is, up to sign, \(3\mathrm{Nm}(\gamma_i)\mathrm{Nm}(\gamma_j)(s_i t_j-s_j t_i)\).

Every quadruple therefore gives a rational point on the normalization \(C_\gamma\) of the weighted projective curve
\[
                   y^3=L_0 L_1 L_2^2 L_3^2,\qquad \deg y=2.
\]
Indeed the right side divided by \(L_0^6\) is a product of rational cubes. From \([u:v]\) recover the unique primitive positive first pair, and then each subsequent primitive positive pair from its rotated direction. Each cube sum determines its cube-free part and denominator uniquely. Thus bounding \(C_\gamma(\mathbb Q)\) counts actual quadruples, even when no twist is fixed in advance. The genus-ten curve obtained by retaining all three cube roots is unnecessary.

As an exact check of the four-direction equation, the primitive triples \((a,b,q)=(1,12,1),(622072,2879081,240681),(1354057226,1824341643,170398403),(4763066489,6580902511,610319070)\) all satisfy \(a^3+b^3=1729q^3\). In each of their 24 orders, reducing each relative rotation to primitive coefficients gives four distinct forms, and \(y=L_0^2 z_1 z_2^2 z_3^2\) with \(z_i=q_i/(r_iq_0)\) satisfies the genus-two equation exactly.

## Rank bound for the genus-two curve

The degree-three map to the line is geometrically connected, with four totally ramified points and no other branch. Riemann–Hurwitz gives genus two. Away from \(6\Delta\) the four linear forms have unit content and their zero sections are disjoint. The normalized cover is smooth and proper there. Locally away from the sections it is étale; at a section its equation has the form \(y^3=z^e u\) with \(e=1\) or \(2\) and \(u\) a unit. After an étale unit cube root the normalization is given by \(z=t^3\). This also applies in the chart at infinity since the total degree is six.

Over \(K\) let \(\sigma(y)=\omega y\), \(J=\operatorname{Jac}(C_\gamma)\) and \(\lambda=1-\sigma\). The sum \(1+\sigma+\sigma^2\) acts as zero on \(J\), by norm and pullback through the projective line. Thus \(\lambda^2=-3\sigma\) and \(\deg\lambda=9\). The differences of the first and second branch points from a third one give two independent classes of order three in \(J[\lambda]\). Three times such a difference is principal by taking a ratio of linear forms. For independence, a function with divisor supported on the branch points is an eigenfunction of \(\sigma\), hence is \(y^j f(u/v)\) on an affine chart, using an unbranched point as infinity. At the unused fourth branch point its valuation must be zero for the proposed relation, forcing \(3\mid j\); now all four valuations are multiples of three. This accounts for all of the kernel, which is rational over \(K\). [Poonen and Schaefer, §6](https://math.mit.edu/~poonen/papers/descent.pdf)

Let \(S\) be the places of \(K\) over primes of \(\Delta\). The \(\lambda\)-Kummer image is in two copies of the cubic characters unramified away from \(S\), since \(\lambda\) is étale on the good abelian model away from \(S\). The Eisenstein ring has class number one, and its units modulo cubes have dimension one over \(\mathbb F_3\). Thus \(\dim J(K)/\lambda J(K)\le2(|S|+1)\). The free part of \(J(K)\) is a free Eisenstein module and its Eisenstein rank is at most this dimension. In particular \(\operatorname{rank}J(\mathbb Q)\le4(|S|+1)\), and \(|S|\le2\omega(\Delta)\). The uniform Mordell–Lang bound for genus-two curves gives the claimed \(C^{1+\omega(\Delta)}\). [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04)

## Exact dichotomy for three directions

For a realized triple put \(u_i=(b_i-a_i)/(a_i+b_i)\) and order the three by these real numbers. If the \(u_i\) form an arithmetic progression, the triple is its relative angular pattern's **unique** positive primitive realization over all twists. Otherwise the pattern occurs at three distinct occupied denominators on **infinitely many distinct twists**. Orientation is part of the pattern. No existence of an equally spaced triple is needed for this dichotomy.

For uniqueness, in fact consider the overlap between two lists on any twists \(d,d'\) after a common rotation \(\gamma\notin\mathbb Q^\times\). For each match \(F'=r\gamma F\), \(r\) rational, the norm cancellation gives
\[
 \mathrm{Nm}(\gamma)\big(\Re\gamma-\sqrt3\,\Im\gamma\,u\big)
       =\frac{d'}d\left(\frac{q'}{rq}\right)^3 .
\]
Both coefficients on the left are rational and the slope is nonzero. Therefore the \(u\)'s in the overlap form a subset of an affine image of the rational cubes. Three distinct rational cubes cannot form an arithmetic progression, by the exponent-three case of the Fermat equation \(X^3+Y^3=2Z^3\). The cubes in this application are nonzero. An identical angular pattern in two different triples would give just such a rotation; a rational rotation would leave all three primitive positive pairs identical. [Darmon and Merel, Main Theorem, part 1](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf)

For recurrence take the middle pair as index zero and the extremes as indices one and two. Use the actual raw factors to define \(\rho_i=F(P_i)/F(P_0)\). Put \(\Phi(z)=z\mathrm{Nm}(z)\). There are unique positive rationals \(A,B\) with \(A\Phi(\rho_1)+B\Phi(\rho_2)=1\). Indeed the directions of the three raw factors lie in a sector of width less than \(\pi\) and the zeroth direction is interior, while \(\Phi\) preserves angles. Taking traces gives \(A L_1+B L_2=L_0\) with these rational representatives. At the original point set \(x=q_1/q_0,\ z=q_2/q_0\). Then
\[
       Ax^3+Bz^3=1,\qquad Ax^3 u_1+Bz^3 u_2=u_0 .
\]
For the second identity divide the complex linear relation by the trace after multiplying by \(\Phi(F(P_0))\), or take imaginary parts and use \(\Im F/(\sqrt3\,\Re F)=u\). The two positive weights are equal exactly in the arithmetic progression case.

The smooth diagonal cubic maps nonconstantly to the positive Mordell curve
\[
 Y^2=X^3+16A^2B^2,\qquad
 (X,Y)=(-4ABxz,\ 4AB(Ax^3-Bz^3)).
\]
When the spacings differ, the image of the seed has \(X<0,\ Y\ne0\), hence infinite order. For completeness, on \(Y^2=X^3+c,\ c>0\) rational, reduction at good primes \(p\equiv2\bmod3\) gives \(p+1\) points. Choosing such primes in progressions and using injectivity on prime-to-\(p\) torsion shows rational torsion has exponent dividing six. The three-division polynomial \(3X(X^3+4c)\) allows only \(X=0\) for a real point of order three. Rational order six requires \(c\) both a square and a cube by the points of orders three and two. After scaling to \(Y^2=X^3+1\), the points of order six have \(X=2\), by adding \((-1,0)\) to \((0,\pm1)\). The only remaining negative torsion abscissa has \(Y=0\).

The diagonal cubic, based at the rational seed, is isogenous to the displayed elliptic curve by translating the map. Its rank is consequently positive. Rational points recur arbitrarily close to the seed in the real topology. Each point nearby gives the first direction from the nonconstant fractional linear equation \(L_1/L_0=x^3\), and \(L_2/L_0=z^3\) follows. Clearing the three directions separately preserves the positive primitive signs and their common cube-free part. Distinct nearby \((x,z)\) give distinct directions. The arguments below for distinct denominators and distinct twists apply to every such triple.

### An explicit recurring triple

On \(d=19\) take the three pairs, in this order,
\[
                 (33,92),\quad(3,5),\quad(1,8),
                 \qquad (q_0,q_1,q_2)=(35,2,3).
\]
Here choose the **raw** rotations \(\rho_i=F(P_i)/F(P_0)\) for the calculation, with \(\rho_0=1\). Their last two values are \((283-111\omega)/6517\) and \((677+172\omega)/6517\). The rational linear forms for these representatives satisfy \(58996L_1+12691L_2=19L_0\). Therefore the condition that both form ratios be cubes is the smooth diagonal cubic
\[
                   58996 x^3+12691 z^3=19 ,
\]
with the point \((2/35,3/35)\). Conversely any rational \((x,z)\) near this point recovers the first direction from \(L_1/L_0=x^3\), since the forms are independent. The second ratio is then \(z^3\). In a real neighborhood all three primitive pairs exist with the same choice \(0<a<b\). Clearing each direction separately multiplies its cube sum by a rational cube, so the three primitive cube sums have the same cube-free part.

To prove positive rank write \(A=58996,\ B=12691\). The nonconstant map
\[
            X=-4ABxz,\qquad Y=4AB(Ax^3-Bz^3)
\]
lands on \(Y^2=X^3+16A^2 B^2\,19^2\). At the indicated point \(v_5(X)=-2\), so the image has infinite order by Nagell–Lutz. The diagonal cubic has a rational origin and is isogenous to this elliptic curve (translate the map by the image of the origin). It therefore has positive rational rank. Infinitely many rational points approach the seed by recurrence in the compact real elliptic group. They give infinitely many first directions, since \(L_1/L_0\) and the two real cube roots determine the point.

The denominators are distinct except at finitely many of these directions. For an integral representative \(\gamma_i\), multiplication on the Eisenstein lattice is an integral matrix of determinant \(\mathrm{Nm}(\gamma_i)\). The content of the image of a primitive vector divides that determinant by the adjugate identity. Each normalizing scalar \(r_i\) thus has finitely many possibilities for a fixed rotation, also for a rational representative by fixed rescaling. Equality \(q_i=q_j\) prescribes one of finitely many values of the nonconstant ratio \(L_i/L_j\), giving finitely many first directions.

Finally a fixed twist contributes only finitely many configurations even of the first **two** directions. In the function field of the direction line use \(H_0=h(F), H_1=h(\gamma_1 F)\) in a common affine chart, homogenized cubically. The two cube roots of \(H_i/d\) are rational at each realized direction, using the primitive scalar. Over an algebraic closure the compositum has degree nine: the two cubics each have a different simple linear-factor zero where the other is a unit. Their common other two zeros come from the norm. Hence the union consists of four distinct branch points, each with inertia three (tame inertia is cyclic and the group has exponent three). Riemann–Hurwitz gives genus four. Faltings's theorem on its normalization proves the finiteness for any one \(d\). Thus the triples just constructed occur on infinitely many **different** twists. [Faltings](https://doi.org/10.1007/BF01388432)

## Consequences for Estimate B

At one input choose one oriented pair per occupied denominator. Let \(M=D_d(m)\), let \(R\) be the set of relative directions of these factors, and put \(K_R=|R|/M\) for \(M>0\). Every ordered quadruple of different witnesses determines a triple in \(R^3\). Summing the theorem over the triples of distinct nonidentity directions gives
\[
  M(M-1)(M-2)(M-3)
       \le \sum_{\gamma_1,\gamma_2,\gamma_3} C^{1+\omega(\Delta(\gamma))}.
\]
For \(M\ge4\), if the **mean** of the summands on those triples is \(B\), this gives \(M\ll B K_R^3\). A fixed power of \(\log(2dm^3)\) for both factors suffices on all such inputs. This uses angular quotients alone and permits arbitrary ordinary denominator quotients, prime exponents and elliptic ranks. The same inequality holds with an upper inventory of angles in place of \(R\), using its size in \(K_R\). No uniform upper bound on the right-hand side strong enough for unrestricted Estimate B is known here. [Earlier joint bound using raw factor and denominator quotients](Incidences%20of%20Eisenstein%20factor%20and%20denominator%20ratios.md)

At a fixed twist there is also a bound without the prime factor \(\omega(\Delta)\). For every nonidentity rotation the curve of pairs inside \(F_d\times F_d\) is geometrically irreducible with genus-four normalization, by the two-direction compositum above. Each projection has degree three. Its degree for the product principal polarization is six. It contains no translate of a positive-dimensional abelian subvariety. The uniform Mordell–Lang theorem for abelian varieties therefore bounds the number of pairs in a subgroup of rank \(r'\) by \(C_1^{1+r'}\), with \(C_1\) absolute. This holds on cosets too by translating the curve. Summing over nonidentity angles gives \(M(M-1)\le (|R|-1)C_1^{1+2r_d}\), where \(r_d=\operatorname{rank}F_d(\mathbb Q)\). The same argument bounds an angular match between two different twists by \(C_1^{1+r_d+r_{d'}}\). [Gao, Ge and Kühne, Theorem 1.1](https://arxiv.org/abs/2105.15085)

One can remove the rank altogether using the additive energy \(E\) of the chosen witnesses in the elliptic group. Write \(J_0=M^3/E\), so that a small \(J_0\) means many equal elliptic pair sums. Uniformly,
\[
                 M\ll (2J_0)^{C_2} K_R,\qquad
                 M\ll (J_0 K_R)^2 .
\]
For the first inequality, the Balog–Szemerédi–Gowers theorem gives a subset of size \(M/(2J_0)^{O(1)}\) with sum doubling \((2J_0)^{O(1)}\). Weak polynomial Freiman–Ruzsa in the torsion-free quotient then gives a further subset of size \(M/(2J_0)^{O(1)}\) in one coset of rank \(O(\log(2J_0))\). Rational torsion on these twists has bounded order, so projecting and lifting costs only absolute factors. Apply the preceding genus-four bound to ordered pairs from that coset, then sum over \(R\). Squaring the subset size gives the stated bound. [Quantitative Balog–Szemerédi–Gowers](https://arxiv.org/abs/2308.10245) · [Gowers, Green, Manners and Tao, Theorem 1.3](https://arxiv.org/abs/2311.05762)

The second inequality has an elementary geometric explanation. Orient every witness with its smaller numerator first, and take a lifted real elliptic parameter \(t\) on that half of the positive arc. (For arbitrary orientations split the list into the two halves and use the triangle inequality for the fourth-root energy.) In normalized affine coordinates \(x,y\) one has \(x'=c y^2,\ y'=-c x^2\) for a positive constant \(c\). Up to a fixed additive angle put \(f(t)=\arg(x+\omega y)\). Differentiating gives
\[
                  f'(t)=-\tfrac{\sqrt3}2 c(x+y),\qquad
                  f''(t)=-\tfrac{\sqrt3}2 c^2(y^2-x^2).
\]
The angle is strictly monotone with strictly convex or concave inverse on each half. Angle differences on a half have absolute value at most \(\pi/3\), so projective rotation identifies their real differences without wraparound. Lifted parameter differences likewise identify elliptic differences on the positive arc.

For a half-set of size \(b\), let \(U_h\) be its parameter differences with at least \(h\) ordered realizations. Put \(D\le|R|\) for the number of differences of angles on that half. Translate the graph of \(f^{-1}\) by minus a sample angle horizontally and minus a sample parameter vertically. These \(b^2\) graphs meet pairwise at most once by strict convexity, and two points are on at most one of the graphs (use the same strict finite-difference monotonicity). Each difference realization and each horizontal shift give a distinct incidence with the \(D|U_h|\) points in the corresponding Cartesian product. The crossing-number incidence inequality thus gives \(hb|U_h|\ll(D|U_h|b^2)^{2/3}+D|U_h|+b^2\). For \(h>C D/b\) this yields \(|U_h|\ll D^2 b/h^3+b/h\ll D^2 b/h^3\), using \(h\le b\le D\). Bound smaller multiplicities trivially up to \(C D/\sqrt b\); sum the tail dyadically above it. The half-set energy is \(O(D b^{3/2})\). Summing the two fourth-root energies gives \(E\ll |R|M^{3/2}\), as claimed. Thus fixed logarithmic powers for both \(J_0\) and \(K_R\) already imply the required logarithmic power for \(M\), with no hypothesis on ordinary denominator quotients. [Crossing-number incidence bound, Székely](https://doi.org/10.1017/S0963548397002976) · [Related calculation with coordinate sums](../../notes/divisor-products.md#incidence-proof-of-1)

There is an unconditional average over directions of bounded size. For \(Y\ge2\), summing the number of distinct ordered quadruples over **all twists** with \(\max(|s_i|,|t_i|)\le Y\) for \(i=1,2,3\) gives
\[
                         O\!\left(Y^6(\log(2Y))^{B_0}\right)
\]
for some absolute \(B_0\). To see this, factor each determinant into the two norms and the integer bracket \(s_i t_j-s_j t_i\) as above. Hölder reduces the assertion to bounding fixed positive moments of \(C^{\omega(\cdot)}\) for each such factor, over distinct directions. For an Eisenstein norm of size \(n\ll Y^2\) there are at most \(6\tau(n)\) representatives by unique factorization. For a bracket, fix one primitive vector of sup norm \(h\le Y\). Each nonzero bracket value \(k\) has \(|k|\le2Yh\) and occurs at most \(1+2Y/h\) times in the other vector, because the solutions differ by integer multiples of the fixed vector. This applies to the first direction \(1\) as well. Finally, for each fixed \(D\ge1\), both \(D^{\omega(n)}\) and \(\tau(n)D^{\omega(n)}\) are bounded by an ordinary divisor function \(\tau_b(n)\) of fixed integral order (take \(b\ge2D+1\) and check prime powers). Summing its ordered factorizations gives \(O_b(U\log(2U)^{b-1})\) through \(U\). These estimates give the claimed logarithmic loss for each factor. The bound controls repeated angular patterns; the number of different large rotations on an arbitrary occupied fiber remains unrestricted.

## An intrinsic rank test for any multiplier

Let \(S\) be any selected set of positive witnesses, one per occupied denominator, and let \(s\) be the multiplicative rank of the subgroup of \(K^\times/\mathbb Q^\times\) generated by their relative directions. If the witnesses lie in a translate of a rational elliptic subgroup of rank \(r\), then, absolutely,
\[
                            |S|\le C^{1+r+s}.
\]
Thus \(r+s\le A\log\log(3dm^3)\) proves the required logarithmic power for such a family, allowing arbitrarily many primes to change together. One may compute \(s\) over \(\mathbb Q\) as the rank of the matrix of signed prime-exponent differences \(e_p(P)-e_p(P_0)\) defined below. Indeed the norm-one character \([F]\mapsto F/\bar F\) is injective on directions and its split valuations are exactly these exponents. Inert and ramified valuations cancel, and the remaining unit kernel is finite. This differs from counting the full support of the multiplier when the valuation columns are dependent. [Earlier estimate in terms of the number of split multiplier primes](../../notes/Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md)

To prove the rank test, scale every twist over \(\overline{\mathbb Q}\) to the **same** elliptic curve \(E:x^3+y^3=1\). The map preserves the flex origin and the function \(f=F/\bar F\), where in this formula conjugation acts on the coefficients of the two linear forms. In the fixed semiabelian variety \(E\times\mathbb G_m\) take the graph of \(f\) away from its zeros and poles. It is closed there as a subvariety of \(E\times\mathbb G_m\): the two forms on the projective cubic have no common zero. This graph contains no positive-dimensional group translate. If it were such a translate, its projection to \(E\) would be nonconstant. A one-dimensional torus cannot map nontrivially to \(E\), and an elliptic subgroup has constant projection to the torus, whereas \(f\) is nonconstant. Apply Rémond's quantitative Mordell–Lang theorem to the graph translated by one selected graph point, and to the group generated by all the differences of the selected graph points. The ambient variety is fixed, and translations have constant degree in the product compactification \(E\times\mathbb P^1\) (they preserve numerical divisor classes). The theorem gives \(C^{1+\rho}\) points, where \(\rho\le r+s\) is the rank in the product. This uses a published theorem for a fixed ambient variety. [Rémond, Theorem 2.4](https://msp.org/pjm/2011/254-2/pjm-v254-n2-p09-p.pdf#page=5)

There is an independent replacement for \(r\). Let \(r_+\) be the multiplicative rank of the ratios of the normalized sums \((a+b)/q\) in the selected list. Then \(|S|\le C^{1+s+\min(r,r_+)}\). Indeed put \(z=F/(a+b)\), so \(z+\bar z=-1\), \(z/\bar z=F/\bar F\), and \(\mathrm{Nm}(z)=d(q/(a+b))^3\). The map from \(K^\times\) taking an element to its norm and its quotient by its conjugate has finite kernel. Hence the ratios of the \(z\)'s generate a group of rank at most \(s+r_+\). The pairs \((-z,-\bar z)\) belong to a multiplicative subgroup of rank at most \(1+s+r_+\) and solve the two-term unit equation. Its uniform bound gives the assertion; \(z\) determines the primitive pair. [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf)

## Almost every twist, simultaneously at every multiplier

At each split rational prime \(p\) choose one factor \(\pi_p\). Write
\[
 e_p(P)=v_{\pi_p}(F(P))-v_{\bar\pi_p}(F(P)),\qquad
 W(P,Q)=\sum_{p\equiv1\ (3)} |e_p(P)-e_p(Q)|\log p .
\]
For all \(X\ge2\) and fixed \(0<\epsilon<1/6\), outside
\[
                  O\!\left(X^{1-6\epsilon}(\log(2X))^{B_0}\right)
\]
positive cube-free \(d\le X\), **every** primitive positive \(P\) on \(F_d\) has at most **two other** primitive positive witnesses \(Q\) with
\[
                  W(P,Q)\le(1/3-2\epsilon)\log X-\log4 .
\]
One may choose the smaller numerator first throughout. There is no upper bound on any denominator involved. In particular the conclusion holds simultaneously for every multiplier on each nonexceptional twist.

To prove this, the primitive integral representative \(\gamma=s+t\omega\) of \(F(Q)/F(P)\) has norm equal to \(\exp(W(P,Q))\) times either 1 or 3. Inert primes are absent by primitivity. At a split prime only the difference of the two valuations survives rational scaling, and primitivity forces their minimum to be zero. At the ramified prime primitivity allows valuation zero or one. The inequality \(\max(|s|,|t|)\le2\sqrt{\mathrm{Nm}(\gamma)/3}\) now bounds this height by \(Y=X^{1/6-\epsilon}\). Three other witnesses give one of the ordered quadruples counted above. For bounded \(Y\) enlarge the absolute constant. Equivalently, over all twists and anchors together the sum of the third factorial moments of the counts of neighbors of relative height at most \(Y\) is \(O(Y^6(\log(2Y))^{B_0})\). For a sufficiently large **fixed** \(Y\), the \(d=19\) triple and its recurrences show that two other neighbors really do occur on infinitely many twists.

For application directly to divisor data, fix the signed exponents outside a set \(T\) of split primes dividing \(dm^3\). Within \(T\) let the allowed integer intervals have widths \(w_p\). If \(\sum_{p\in T}w_p\log p\) is within the displayed cutoff, this cell has at most three represented pairs on a nonexceptional twist, for any \(m\). Every pair in the cell is close to any chosen member. The test depends on the exponents that **vary**; primes with very large but fixed exponents cost nothing. A polynomial-size cover by such cells proves Estimate B on the covered fibers. Arbitrary occupied sets can have large mutual distances, and no cover of the required size has been proved in that case.

## Shared coordinate sums on every twist

Write \(n=dm^3\), \(L=\log n\), and \(s_P=a+b\). Orient all witnesses with \(a\le b\). Two distinct witnesses satisfy
\[
       \gcd(s_P,s_Q)\mid 3v,\qquad
       \log\gcd(s_P,s_Q)\le \tfrac12 W(P,Q)+\log 6,                 \tag{7}
\]
where \(u+v\omega\) is the primitive integral representative of the relative direction. This needs no common denominator. In the raw product \(F(Q)\overline{F(P)}\), the absolute value of the \(\omega\)-coefficient is the absolute coordinate determinant. Both sums vanishing modulo \(g=\gcd(s_P,s_Q)\) makes that determinant divisible by \(g\). Its primitive reduction divides the raw product by its integer content \(c\), with \(c^2\mid\mathrm{Nm}F(P)\mathrm{Nm}F(Q)\). At each \(p\mid g\) the first norm is \(3a^2\bmod p\) with \(a\) a unit, and likewise for the second. Only three can therefore occur in both \(c\) and \(g\). At three each norm then has valuation exactly one, by writing it as \((a+b)^2-3ab\). Thus \(g\mid3v\). Distinct positive primitive witnesses have \(v\ne0\); the norm formula above gives \(|v|\le2\exp(W/2)\). The factor three is needed for \((1,2),(1,5)\). An independent integer calculation checked the divisibility for all 441,330 unordered comparisons among the 940 primitive pairs \(1\le a\le b\le55\).

Take \(M>0\) witnesses in a cell of \(W\)-diameter \(\Delta\), and let \(Y_0\) be the mean of \(\log s_P\). Each \(s_P\) divides \(n\). For independent uniform draws the log gcd has mean \(\sum_{p^j\mid n} f_{p,j}^2\log p\), where \(f_{p,j}\) is the frequency of divisibility of the sum by \(p^j\). The corresponding first moment is \(Y_0\). By Cauchy–Schwarz and (7),
\[
 \frac{Y_0^2}{L}\ \le\ \mathbb E\log\gcd(s_P,s_Q)
 \ \le\ \frac{Y_0}{M}+
           \left(1-\frac1M\right)(\Delta/2+\log6).                 \tag{8}
\]
In particular \(\Delta/2+\log6\le Y_0^2/(2L)\) gives \(M\le2L/Y_0\). The same proof uses \(\log\operatorname{lcm}_P(s_P)\) in place of \(L\), or uses the actual off-diagonal mean distance in place of \(\Delta\).

Let \(r_\theta\) be the affine dimension over \(\mathbb Q\) of the signed exponent vectors. For every fixed \(0<\delta<1\), the witnesses with \(\log s_P\ge\delta L\) satisfy
\[
                             M\le C_\delta^{\,1+r_\theta}.          \tag{9}
\]
Indeed \(\|e(P)\|_{1,\log p}\le\log\mathrm{Nm}F(P)\le2\log s_P\le2L\). In the real affine span use a maximal separated set with separation \(\delta^2L/4\). The disjoint half-radius balls lie in a ball of radius \(4L+\delta^2L/8\) about one exponent vector. Volume comparison bounds the number of centers by \((1+32/\delta^2)^{r_\theta}\). The resulting covering cells have diameter at most \(\delta^2 L/2\), so (8) bounds each by \(2/\delta\) for \(L\ge4\log6/\delta^2\). Smaller \(n\) are covered by increasing \(C_\delta\). Since \(s_P^3\ge dq^3\), **for every \(m\le d^A\) the full fiber satisfies (9)** with \(\delta=1/(3+9A)\) for fixed \(A\ge0\) (take \(n>1\)). No bound on its elliptic rank or the rank of its coordinate sums is required. The count may include every primitive pair, as well as one witness per denominator.

There is also a bound for an arbitrarily large multiplier. Fix \(0<\eta\le1\), and suppose a list \(\mathcal B\) of positive divisors of \(n\) covers the selected witnesses in the following sense: each \(s_P\) has a divisor \(b\in\mathcal B\) with \(b\ge s_P^\eta\). Then
\[
                          M\le |\mathcal B| C_\eta^{\,1+r_\theta}.   \tag{10}
\]
For fixed \(b\), all the exponent vectors in question have norm at most \(2\log b/\eta\). Inequality (7) separates them by \(2\log(b/6)\), which is at least \(\log b\) for \(b\ge36\). The same disjoint-ball argument about one member gives at most \((1+8/\eta)^{r_\theta}\) points. If \(b<36\), then \(s_P\le36^{1/\eta}\), so the number of distinct primitive pairs is bounded in terms of \(\eta\) alone. Summing proves (10).

For instance the list of all prime powers dividing \(n\) has at most \(L/\log2\) members. Thus if every selected sum has a prime power divisor at least \(s_P^\eta\), then \(M\ll (1+L)C_\eta^{1+r_\theta}\), for all \(d,m\). Products of at most \(k\) prime powers give \(O_k((1+L)^k)\) possibilities for fixed \(k\). More generally one may combine (9) for the large sums with (10) for the rest. All these cases give a fixed logarithmic power when \(r_\theta=O(\log\log(3n))\).

**Replacing the rank hypothesis by a quotient count.** Let \(R\) be the set of relative directions of the selected \(M\) witnesses and \(K=|R|/M\). For the high-sum set in (9) one has \(M\le(2K)^{O_\delta(1)}\). Under the cover in (10) one has \(M\le |\mathcal B|(2K)^{O_\eta(1)}\). To see this, project to the finite set \(E\) of distinct integer exponent vectors. Every vector has at most six preimages: projective directions with the same signed valuations differ only by a unit and the possible ramified parity. A direction fixes a primitive positive pair. Thus \(|E|\ge M/6\) and \(|E-E|\le |R|\). Plünnecke–Ruzsa gives \(|E+E|\le(6K)^2|E|\) by applying the small-sum inequality with initial set \(-E\) and summand \(E\). The weak polynomial Freiman–Ruzsa theorem gives a subset of at least \(M/(2K)^{O(1)}\) different vectors of affine dimension \(O(\log(2K))\). Apply (9) or (10) to one witness for each of them. [Gowers, Green, Manners and Tao, Theorem 1.3](https://arxiv.org/pdf/2311.05762#page=2)

In particular a uniform polylogarithmic bound for the **angular quotient ratio alone** would suffice over every \(m\le d^A\), or with a polynomial-size divisor cover as in (10). Equation (9) does not control small coordinate sums for an unrestricted multiplier; equation (10) requires a cover of the specified size. A family of many small, smooth sums without that cover, or one with large angular rank and quotient ratio, remains possible under these arguments.

## A joint separation bound with no restriction on the multiplier

Write \(b(P)=(v_p(q_P))_p\), \(X_P=(e(P),b(P))\), and
\[
 V(P,Q)=\sum_p|b_p(P)-b_p(Q)|\log p,\qquad
 \|X_P-X_Q\|=2W(P,Q)+3V(P,Q).
\]
For every two distinct positive witnesses on the same cube-free twist,
\[
        \boxed{\ \|X_P-X_Q\|\ \ge\ \log s_P+\log s_Q-\log108.\ }   \tag{11}
\]
Indeed \(s_P\,\mathrm{Nm}F(P)=d q_P^3\). In the logarithmically weighted \(\ell_1\) distance between the prime exponents of two norm factors, the split part contributes at most \(W\), since its exponents are \(|e_p|\). The ramified part costs at most \(\log3\). Consequently the distance between the sum exponents is at most \(3V+W+\log3\). That same distance is exactly \(\log s_P+\log s_Q-2\log\gcd(s_P,s_Q)\). Substituting (7) proves (11). Also \(\|X_P\|\le7\log s_P\) because \(\log q_P\le\log s_P\) and \(\|e(P)\|_{1,\log p}\le2\log s_P\).

**Uniform rank bound.** If the \(X_P\) of one witness per occupied denominator have affine dimension \(r\) over \(\mathbb Q\), then
\[
                    D_d(m)\ll \log(2+\log n)\, C^{\,r}             \tag{12}
\]
for an absolute \(C\). On a shell \(Y\le\log s_P<2Y\), with \(Y\ge\log108\), points lie within radius \(28Y\) of an anchor and have mutual distance at least \(Y\). Disjoint balls of radius \(Y/2\) in the affine span give at most \(57^r\) points. The bounded initial range has absolutely boundedly many sums and positive pairs. There are \(O(\log(2+\log n))\) shells. This proves the requisite logarithmic power whenever \(r\le A\log\log(3n)\), with arbitrary elliptic rank, neutral prime support, and exponents in \(m\). This rank is measured on simultaneous exponent changes, so a direction shared by the angular and denominator coordinates only counts once.

**Removing the height factor.** In fact \(M\le 2^{17}\,768^r\) independently of \(d,m\) and of all heights. This version also applies to any finite set of primitive witnesses with multiple representatives per denominator. In the affine span of the \(X_P\), let \(u_p=e_p\) and \(h_p=v_p(d)+3b_p\) denote the signed exponent and total available exponent at a split prime. Every realized vector satisfies one of
\[
                     u_p=0,\qquad u_p=h_p,\qquad u_p=-h_p.
\]
On an affine subspace, if none of these three equalities holds identically for some \(p\), restrict to the at most three proper affine hyperplanes that they define there, dropping empty branches. Each step reduces the dimension by at least one. The leaves number at most \(3^r\). At each leaf one can choose, for **every** split prime, a single equality valid throughout the leaf. Thus on the realized portion the valuations of \(F\) above split primes are affine functions of \(X_P\), because \(h_p\ge0\). A zero available exponent causes no ambiguity in those valuations.

Split each leaf once more by the valuation at the ramified prime, either zero or one. Inert primes do not divide \(F\). Since \(s_P=dq_P^3/\mathrm{Nm}F(P)\), all valuations of \((-F(P)/s_P,-\overline{F(P)}/s_P)\) are now affine in \(X_P\). Ratios against an anchor therefore generate a multiplicative group of rank at most \(r\): the valuation map has finite kernel on pairs of Eisenstein numbers supported on the given primes because the Eisenstein units are finite. Including the anchor raises the rank by at most one. The two entries sum to one, and determine the primitive positive pair. The uniform two-term unit-equation bound gives at most \(2^{8(r+1)+8}\) solutions on each of at most \(2\cdot3^r\) leaves. This proves the claim. No bound on the number of coordinate hyperplanes or on the regulator is used. [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf)

### An absolute obstruction to multiplicative cubes

The same set \(\mathcal A\) cannot contain an affine cube with **18 nonzero directions**. A cube here means that all subset sums of the directions, translated by one base vector, belong to \(\mathcal A\). Repeated directions and coincident vertices are allowed. Thus the obstruction also applies to long arithmetic progressions. It concerns a cube in the joint exponent data; a cube of denominators alone need not lift to one of these cubes.

For a \(k\)-cube take uniform Boolean coordinates and put \(Y=\mathbb E\log s_P\). A nonnegative affine real-valued function \(f\) on the cube has sum of absolute step sizes at most \(2\mathbb E f\), by comparing its minimum with its mean. Applied prime by prime to \(b_p\), this gives \(\sum_i\|\Delta_i b\|_{1,\log p}\le2\mathbb E\log q_P\le2Y\). Each nonzero joint step changes the denominator since only one witness was chosen per denominator. Thus \(k\log2\le2Y\).

For a split \(p\), put \(u=e_p,\ v=v_p(d)+3b_p\). These are affine functions and every cube vertex satisfies \(u\in\{0,v,-v\}\), \(v\ge0\). We claim \(\sum_i|\Delta_i u|\le4\mathbb E|u|\). If \(u\) has constant weak sign, the previous nonnegative bound applies. Otherwise fix the bits on which \(u\) does not depend and reverse enough remaining bits that all its nonzero steps \(a_i\) are positive. Its extrema satisfy \(m_0<0<M_0\). The nonnegative affine function \(v-u\) vanishes at every vertex with \(u>0\) and is positive at the minimum vertex. Its zero set is a proper face containing the maximum vertex. Hence some coordinate \(i\) must be one at every positive vertex, giving \(M_0\le a_i\). The proper face where \(v+u=0\) similarly forces some coordinate \(j\) to be zero at every negative vertex and gives \(-m_0\le a_j\). If there are at least three nonzero steps, these forced coordinates can be chosen distinct: if both sets of defining coordinates were the same singleton, \(v-u\) and \(v+u\) would depend on only that bit, as would \(u\). Now \(\sum a_i=M_0-m_0\le a_i+a_j\) contradicts three positive steps. Thus a sign-changing \(u\) has at most two nonzero steps, and \(\mathbb E|u|\ge\max_i a_i/2\) by pairing vertices along a largest step. This proves the claim.

Summing it over split primes gives \(\sum_i\|\Delta_i e\|_{1,\log p}\le4\mathbb E\|e\|_{1,\log p}\le8Y\). Average (11) over the edges in each direction, and sum:
\[
               2kY\le 22Y+k\log108,\qquad
               k\le 11+\frac{\log108}{\log2}<18 .
\]
This also gives an elementary alternative to the quotient growth proof. Let \(Q_j\) count translated ordered \(j\)-cubes including zero directions and put \(D=|\mathcal A-\mathcal A|=KM\). For a fixed direction tuple let \(t\) be its number of bases. Its extensions by one new direction number \(t^2\), by choosing two bases. Cauchy–Schwarz over at most \(D^j\) tuples gives \(Q_{j+1}\ge Q_j^2/D^j\). Starting with \(Q_1=M^2\) gives \(Q_j\ge M^{j+1}K^{-(2^j-j-1)}\). Every 18-cube has a zero direction, so \(Q_{18}\le18Q_{17}\). Together these inequalities give the explicit bound \(M\le18K^{2^{17}-1}\). The exponent is coarse; the finite obstruction is independent of any inverse theorem.

### Keeping the actual direction excludes even a three-cube

Let \(\mathcal J=\{([F(P)],q_P)\}\) in \(K^\times/\mathbb Q^\times\times\mathbb Q_{>0}^\times\), using the same orientation and one witness for each denominator. **Every multiplicative three-cube in \(\mathcal J\) has an identity step.** This gives, without inverse theorems,
\[
       |\mathcal J/\mathcal J|\ge 3^{-1/3}M^{4/3},
       \qquad |\mathcal A-\mathcal A|\ge \tfrac16\,3^{-1/3}M^{4/3}.      \tag{13}
\]
In particular a joint quotient inventory of size \(KM\) implies \(M\le 3K^3\) for the full directions. For a fixed nonidentity joint step, its set of possible bases contains no parallelogram with two nonidentity steps.

Suppose all eight vertices of a cube occur. Each \(e_p\) and each \(b_p\) is affine on its Boolean parameters. For every split \(p\) the preceding local lemma shows that \(|e_p|\), as a real function on the cube, is a polynomial of degree at most two: for a constant weak sign it is affine, and a sign-changing function depends on at most two bits. Write \(t_P=\mathrm{Nm}F(P)\). At three, \(v_3(t_P)\) equals the bit \(\eta=\mathbf1_{3\mid d q_P}\). Indeed the norm has valuation one exactly when three divides the sum of cubes, by primitivity. The bit \(\eta\) is also the valuation of the projective direction at \(1-\omega\) modulo two: multiplication by a rational scalar changes this valuation by an even number. It is therefore affine over \(\mathbb F_2\) on the cube. If \(3\mid d\) it is constant. Otherwise its zero set is \(\{b_3=0\}\), a face (possibly empty or full) because \(b_3\) is a nonnegative real affine function. A nonconstant affine binary bit vanishes on precisely half the vertices. A face of that size fixes one bit, so \(\eta\) is real affine in this case as well. Consequently
\[
                 \log t_P=\eta\log3+\sum_{p\ {\rm split}}|e_p|\log p
\]
has zero third mixed difference.

On the real side put \(\theta=\arg(-F(P))\in[0,\pi/3)\). The projective direction specifies this angle modulo \(\pi\). A step has the same **real** angle increment at all its edges, since the interval of possible differences has length less than \(\pi\). Thus \(\theta\) is affine on this cube. Every nonidentity joint step has nonzero increment, since a direction determines its positive primitive pair and hence also its denominator. Moreover
\[
 \log t_P=\tfrac23\log d+2\log q_P-\tfrac23\log(2\cos\theta),
\]
by \(s_P=2\sqrt{t_P}\cos\theta\) and \(s_P t_P=dq_P^3\). The first two terms are affine. The third derivative of \(-\log(2\cos\theta)\) is \(2\sec^2\theta\tan\theta\), strictly positive in the open positive half-arc. The third mixed difference with three nonzero increments is the integral of this derivative over their three parameter intervals, with sign the product of the three increment signs. All arguments stay between the extreme vertex angles, and the integrand is positive on the interior. This difference cannot vanish. The contradiction works also for repeated steps and coincident nonadjacent vertices.

To prove (13) count cubes in the full group as above, putting \(D=|\mathcal J/\mathcal J|\). There are at most \(3Q_2\) three-cubes since one of their steps is the identity. The base-count inequality gives \(Q_3\ge Q_2^2/D^2\), hence \(Q_2\le3D^2\). The difference multiplicities give \(Q_2\ge M^4/D\). This proves the first bound. Projection to the integer exponent differences has kernel of size at most six on the direction factor, proving the second. This distinguishes the three-cube assertion for full directions from the weaker cube exclusion for the projection itself.

In fact there is **no nonconstant three-term geometric progression** in \(\mathcal J\). More generally, on a four-vertex parallelogram let \(a_p,b_p\) be the two signed exponent increments. If \(a_p b_p\ge0\) for every split prime, the mixed difference of \(|e_p|\) is nonnegative at every prime by convexity of the absolute value. It is an even integer since \(|e_p|\equiv e_p\bmod2\). The ramified contribution is affine by the same face argument as above. Thus \(t_{00}t_{11}/(t_{01}t_{10})\) is a positive integer square. The real formula puts it strictly between \(4^{-2/3}\) and \(4^{2/3}\), as the denominator ratio cancels and each cosine lies in \((1/2,1]\). The only such square is one. But \(-\log(2\cos\theta)\) has strictly positive second derivative, so its mixed difference cannot be zero for two nonzero angle increments. The case \(a_pb_p\le0\) throughout follows by reversing a step. Taking the same step twice proves the progression assertion. In any actual parallelogram there must consequently be split primes of **both** mixed-difference signs, with nonzero contributions to the norm ratio. In particular, a joint step whose angular part involves at most one split prime can occur only once. On a subset where at each split prime all exponent values have a common weak sign, every \(|e_p|\) is affine on a putative parallelogram, so the subset is multiplicatively Sidon.

As finite checks, enumeration of all three-bit affine functions \(u,v\) with coefficients in \([-3,3]\) gave 2,227 ordered pairs satisfying \(v\ge0,\ u\in\{0,v,-v\}\) throughout. In all 306 cases where \(u\) took both signs, it used at most two bits. The third mixed difference of \(|u|\) vanished in all 2,227 cases. An independent integer test of (11) compared all 34 same-twist unordered pairs from \(1\le a\le b\le100\), including 25 with unequal denominators, using the primitive rotation norm with its ramified factor removed. On \(d=1729\), take combinations of \((1,12),(9,10)\) with coefficients from \(-6\) through \(6\), retain positive pairs, orient them by their smaller coordinate, and take one per denominator. The resulting 26 points gave 650 distinct nonidentity joint quotients by exact rational arithmetic. These are checks on the identities; (11)–(14) use the proofs above and below.

### Expansion for the two separate quotient inventories

Let \(R\) denote the set of relative projective directions and \(U=\{q_Q/q_P\}\) the ordinary denominator quotient set. There is an absolute \(c>0\) such that on **every** twist and multiplier
\[
                         |R|\,|U|\gg M^{2+c}.                         \tag{14}
\]
In particular \(M\le (2(|R|/M)(|U|/M))^{O(1)}\) uniformly, even if individual angular or denominator exponents are arbitrarily large. The joint quotient bound (13) alone does not imply (14), since each of \(R,U\) already has at least \(M\) elements.

For a proof set \(K_0=2(|R|/M)(|U|/M)\). Apply weak polynomial Freiman–Ruzsa first to the angular exponent vectors, as in (9)–(10). Retain one witness per extracted vector. This gives at least \(M/K_0^{O(1)}\) witnesses with angular affine dimension \(O(\log K_0)\). Their denominators are all different, so their denominator exponent set has difference ratio at most \(K_0^{O(1)}\). A second application leaves a set of the same lower-bound form with **joint** affine dimension \(O(\log K_0)\). The height-independent rank bound gives at most \(K_0^{O(1)}\) such points, proving (14). This replaces the raw Eisenstein factor quotients of the earlier incidence estimate by projective directions, with a smaller unspecified power saving. The two separate quotient ratios can still both be large on an unrestricted input.

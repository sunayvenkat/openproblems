# Four independent points on cubic twists of the Fermat curve

For \(F_d:u^3+w^3=d\), write \(\operatorname{rk}F_d\) for its Mordell–Weil rank over \(\mathbb Q\). For all sufficiently large \(Y\),

\[
\#\{1\le d\le Y:\ d\ \text{square-free},\ \operatorname{rk}F_d\ge4\}
   \gg Y^{1/15}.
\tag{1}
\]

The construction gives an explicit family of **exact rank four over \(\mathbb Q(v)\)**. For Erdős #829 it gives absolute constants \(c,C>0\) such that, for \(k\ge1\) and \(\log X\ge Ck^{3/2}\),

\[
\#\{d>0:\ d\ \text{square-free},\ 
  \exists\,m\ge1,\ dm^3\le X,\ 
  \#\{(u,w):0<u<w,\ u^3+w^3=dm^3\}\ge k\}
 \ \ge c\exp\!\left(\frac{c\log X}{k^{3/2}}\right).
\tag{2}
\]

For four representations, the count has an explicit exponent. At least \(cX^{2/303}\) different integers below \(X\), with pairwise distinct square-free parts, have four independent representations by positive cubes. This follows from the full lattice of rational sections and the least common denominators of its first four positive points. [Exact lattice and sharp first four multipliers](../notes/Square-free%20four-section%20specializations.md#the-least-multiplier-for-each-of-the-first-four-pairs) · [PARI/GP certificate](../code/check_829_four_section_lattice.gp)

Stewart and Top obtained an unconditional rank-three family for cubic twists and a stronger numerical count of rank-four twists under the parity conjecture. Their unconditional rank-four construction for *sextic* twists concerns a larger class of curves. Equations (1) and (2) use four rational sections on cubic twists. [Stewart and Top, §§9, 11–12](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1995-1290234-5_0.pdf) · [Stewart, *Thue Equations and Elliptic Curves*, p. 8](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/cms-conf-proc-1995_0.pdf)

## A rational parameter and four points

Let \(b=1+v^2\) and put

\[
\begin{split}
N&=8v^{10}+40v^8+64v^6+40v^4+8v^2,\\
D&=v^{12}+8v^{10}+24v^8+30v^6+24v^4+8v^2+1,\\
t&=N/D,\qquad h=\frac{2t(t-1)}{b v^2},\\
(s_1,s_2,s_3,s_4)&=\left(2,\frac2{v^2},\frac{2t}{b},\frac{2(1-t)}{b}\right).
\end{split}
\]

The four functions \(q_i=s_i^2-4h/s_i\) are squares in \(\mathbb Q(v)\). Define

\[
\begin{array}{ll}
A=v^6+4v^4-1,&B=v^6+4v^4+8v^2+3,\\
C=v^6-4v^2-1,&G=3v^6+8v^4+4v^2+1.
\end{array}
\]

Square roots, in the order of the \(s_i\), are

\[
(z_1,z_2,z_3,z_4)=
\left(-\frac{2AB}{D},-\frac{2CG}{v^2D},
              \frac{2CA}{vD},\frac{2BG}{bD}\right).
\tag{3}
\]

These identities follow by multiplication. Consequently

\[
P_i=(X_i,Y_i)=\left(-\frac{4h}{s_i},\frac{4h z_i}{s_i}\right)
   \in E_h^+:\quad Y^2=X^3+16h^2.
\tag{4}
\]

The rational 3-isogeny from \(Y^2=X^3+k\) to \(Y^2=X^3-27k\) sends \((X,Y)\) to \(((X^3+4k)/X^2,\,Y(X^3-8k)/X^3)\). Here \(k=16h^2\). The target \(Y^2=X^3-432h^2\) is birational to \(F_h\) by
\((u,w)=((36h+Y)/(6X),(36h-Y)/(6X))\). Applying both maps to (4) gives four explicit points on \(F_h\).

Write \(F(v)=hD^3=-16H(v)\). The monic polynomial \(H\) is the product

\[
\begin{split}
H={}&(v^2-v+1)(v^2+1)(v^2+v+1)\\
&\cdot(v^3-2v^2-1)(v^3+2v-1)(v^3+2v+1)(v^3+2v^2+1)\\
&\cdot(v^4-v^3+4v^2-v+1)(v^4+3v^2+1)(v^4+v^3+4v^2+v+1).
\end{split}
\tag{5}
\]

This degree-30 polynomial has simple roots. For example, Euclid's algorithm gives \(\gcd(H,H')=1\) modulo 13. The cover \(z^3=h(v)\), which can also be written \(Z^3=F(v)\) with \(Z=Dz\), is therefore geometrically connected.

## Where the rational parameter comes from

Initially take \(t,v\) independent. Put \(\alpha=bv^2,\ \beta=b/v^4\). After removing the square factors \(s_i^2\), \(t^{-2}\), and \((1-t)^{-2}\) from \(q_i\), the four square conditions are

\[
\begin{array}{ll}
Q_1=1-t(t-1)/\alpha,&Q_2=1-t(t-1)/\beta,\\
Q_3=(t-b)(t-b/v^2),&Q_4=(t+v^2)(t+1/v^2).
\end{array}
\tag{6}
\]

Their branch pairs are the edges of the cycle \(b,-v^2,-1/v^2,b/v^2,b\). The divisor parities of the four edges have just one relation, their sum. The product \(Q_1Q_2Q_3Q_4\) is a square including its leading constant \(v^2/b^2\). Thus adjoining their square roots to \(\mathbb Q(v)(t)\) gives a geometrically connected cover \(\mathcal C\) of degree eight. Its four branch values have inertia two. Riemann–Hurwitz gives genus one. At \(t=0,1\) all four values in (6) are squares. The only value other than 1 in either fiber is \(b^2/v^2\), in the third and fourth slots, respectively.

The quotient \(E_0:Y^2=Q_3Q_4\) is a quartic elliptic curve. Give it the origin \((b,0)\), so its inverse changes the sign of \(Y\). The degree-four map \(\mathcal C\to E_0\) sends two rational points above \(t=0\) to \(V=(0,b/v)\) and \(-V\). Call these lifts \(O,U\), and give \(\mathcal C\) origin \(O\). The image of \(nU\) in \(E_0\) is \((1-2n)V\) since translation by \(-V\) makes the map an isogeny. Thus the \(t\)-coordinate of \(3V\) gives a rational point of the moving square-root cover. It is precisely the function \(N/D\) displayed above. To verify tripling, take \(x=1/(t-b)\) and \(y=Y/(t-b)^2\). The curve and point become

\[
y^2=(1+(2b-1)x)(1+(b+1/v^2)x)(1+(b-b/v^2)x),
\qquad V=(-1/b,1/(bv)).
\]

The usual chord and tangent formulas give \(t(3V)=N/D\). One can bypass the group-law computation by checking (3).

There is an independent positive-rank test for this construction before passing to the rational parameter. At \(v=2\), the quartic \(E_0\) has roots \(5,-4,-1/4,5/4\). Its numbers of points at the good primes 11 and 19 are 16 and 24, respectively, obtained by counting square roots of its quartic and adding two points at infinity. The isogenous curve \(\mathcal C\) has the same counts. Its rational torsion order therefore divides eight, while the two unramified fibers at \(t=0,1\) supply 16 rational points. In particular its rank is positive. On this fixed base, the four sections in (4) lie in distinct sign characters of the group of the degree-eight cover. Each is nontorsion, since \(X_i^3/h^2=-64h/s_i^3\) is nonconstant and a torsion point on the fixed elliptic curve has constant coordinates. Projecting a relation onto its four characters gives an alternative proof of independence over this positive-rank elliptic base.

## A four-by-four independence test

Over \(z^3=h\) the sections become maps to the fixed curve \(E^+:y^2=x^3+16\) through \(x=X_i/z^2,\ y=Y_i/z^3\). The pullback of \(dx/y\) is \(L_i\,dv/(3z^2)\), where

\[
 L_i=\frac{3hX_i'-2h'X_i}{Y_i}
     =\frac{3h\,s_i'/s_i-h'}{z_i}.
\]

Pullback of an invariant differential is additive in maps to an elliptic curve, and it vanishes on a constant map. Therefore a Mordell–Weil relation modulo torsion among the \(P_i\) gives the same linear relation among the \(L_i\). At \(v=2,3,4,5\), their reductions modulo 101 form the rows of

\[
\begin{pmatrix}
73&28&74&1\\94&43&78&44\\94&28&74&74\\33&19&1&33
\end{pmatrix},
\qquad \det\equiv50\pmod {101}.
\tag{7}
\]

All denominators in these four evaluations are units modulo 101. The matrix witnesses characteristic-zero independence. A rational relation could be cleared to a primitive integral relation, which would contradict (7). The isogeny in (4) preserves rank.

One specialization provides another certificate. At \(v=2\) one has \(t=23200/20769\) and \(h=5639920/20769^2\). Multiplying \(h\) by the cube of \(20769/2\) gives the positive square-free integer
\[
d=14\,641\,937\,310=2\cdot3\cdot5\cdot7\cdot11\cdot13\cdot17\cdot23\cdot29\cdot43.
\]
The four points on \(E_d^+\) obtained by scaling (4) are
\[
\begin{split}
&(-2819960,-58375991960),\qquad (-11279840,-44665346440),\\
&(-50489439/4,301371461391/8),\qquad (120460200,-1323399849240).
\end{split}
\]
For \(p=59,89,149,179\), each good reduction has \(p+1\) points since \(x\mapsto x^3\) permutes \(\mathbb F_p\). Multiply each of the four reductions by \((p+1)/5\), and use the resulting nonzero first point as generator of its order-five subgroup. The other three multiples belong to that subgroup as witnessed by their discrete logarithms. The four rows are
\[
\begin{pmatrix}
1&2&1&1\\1&1&1&0\\1&2&0&4\\1&3&0&1
\end{pmatrix},
\qquad \det\equiv1\pmod5 .
\]
Good reduction at 41 has 42 points, so there is no rational 5-torsion. The four rows force all coefficients in any relation to be divisible by five. Dividing a relation by five introduces no 5-torsion, proving independence by descent. Thus even a single rational fiber certifies the generic lower bound. [Exact arithmetic checker for the identities, reductions and Cartier bound](../code/check_829_four_sections.mjs)

An independent descent gives exact rank four on this fiber. In PARI/GP 2.17.4, set \(d=14641937310\) and apply \(\mathrm{ellrank}\) to \(\mathrm{ellinit}([0,0,0,0,-432d^2])\). Its certified lower and upper bounds both equal four, with a zero third entry. The computation of the generic rank below has its own upper bound. [PARI/GP documentation for ellrank](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank)

## The upper bound on the generic rank

Let \(C_0\) be the smooth projective curve \(Z^3=F(v)\), and let \(J\) be its Jacobian. Put \(\omega^2+\omega+1=0\). The cover automorphism \(\tau:Z\mapsto\omega Z\) and the target automorphism \(\sigma:(x,y)\mapsto(\omega x,y)\) satisfy \(g\tau=\sigma g\) for each section map \(g:C_0\to E^+\). The induced homomorphism \(J\to E^+\) loses only a constant equivariant map, whose value is fixed by \(\sigma\) and therefore torsion. Rationally independent sections yield homomorphisms independent even over \(\mathbb Z[\omega]\) acting on the target. Indeed, subtracting the complex conjugate of a relation with coefficients \(a_i+b_i\sigma\) shows that \((\sigma-\sigma^2)\sum b_i g_i=0\) on \(J\). The first factor is an isogeny, so first all \(b_i\), then all \(a_i\), vanish.

Reduce at a prime over 13 in \(\mathbb Q(\omega)\). Both curves have good reduction. Homomorphisms inject under specialization, as is seen on all prime-to-13 torsion. Over \(\mathbb F_{13}\), \(E^+\) is ordinary, and its endomorphisms contain the maximal order \(\mathbb Z[\omega]\). Its Frobenius \(\pi\) has norm 13 in this order. The module \(M\) of equivariant \(\mathbb F_{13}\)-homomorphisms \(J\to E^+\) is finite free over \(\mathbb Z[\omega]\), a principal ideal domain. Its rank is \(\dim_{\mathbb F_{13}}M/\pi M\).

Pulling back \(dx/y\) embeds \(M/\pi M\) in the differentials of \(C_0\). Use the rational branch point \((v,Z)=(2,0)\) in the reduction to view homomorphisms as pointed maps. When the pulled-back differential vanishes, the coordinate functions of a nonconstant map are thirteenth powers in \(\mathbb F_{13}(C_0)\). Taking their thirteenth roots gives an equivariant pointed map \(g'\) over \(\mathbb F_{13}\) and \(g=\pi g'\). Equivariance descends since \(\sigma\) is defined over the prime field and \(\pi\) is radicial. Conversely Frobenius kills the invariant differential. These are the usual good-reduction and invariant-differential properties of elliptic curves. [Silverman, *The Arithmetic of Elliptic Curves*, Chapters III and V](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

The image has \(\tau^*\)-eigenvalue \(\omega\) and Cartier eigenvalue 5, the latter from \([x^{12}](x^3+16)^6=5\bmod13\). The regular \(\omega\)-eigenspace has basis \(v^i\,dv/Z^2\) for \(0\le i\le18\). This follows at simple branch points using \(Z\) as uniformizer and at the three points above infinity using \(1/v\). The Cartier matrix in this basis has entries

\[
K_{ji}=[v^{13(j+1)-1-i}]F(v)^8,\qquad 0\le i,j\le18.
\]

Indeed \(Z^{24}=F^8\), so Cartier on \(v^iF^8\,dv/Z^{26}\) has exactly these coefficients. In \(K-5I\), the minor with rows \(0,\dots,12,14,18\) and columns \(0,\dots,12,14,16\) has determinant 6 modulo 13. Thus the joint eigenspace has dimension at most four. Together with (7) this proves \(\operatorname{rk}F_h(\mathbb Q(v))=4\). The computation bounds rational sections. Over a field containing \(\omega\) their complex multiples can supply further independent points.

## Specialization and different square-free parts

The family has trivial geometric function-field trace. Indeed its cubic trivializing extension is nontrivial even over \(\overline{\mathbb Q}(v)\) by (5). A homomorphism from a constant elliptic curve after trivialization would be invariant under that extension, while its image would have to be fixed by the nontrivial automorphism \(\sigma\). The fixed subgroup is finite. Silverman's specialization theorem now preserves the four independent sections at every rational parameter outside a set of bounded height, hence outside a finite set. [Silverman, *Canonical Heights in Families and Specialization Theorems*, §9](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf)

Let \(H_{\rm hom}(a,b)=b^{30}H(a/b)\). For coprime integers \(a,b\), \(b\ne0\), the class of \(h(a/b)\) modulo rational cubes is that of \(-2H_{\rm hom}(a,b)\), since \(30\) is divisible by three and \(-16=(-2)\cdot2^3\). Either sign of a Fermat right-hand side gives the same rank by simultaneous negation. The binary form \(2H_{\rm hom}\) has degree 30, nonzero discriminant and factors of degree at most four. Its value at \((0,1)\) is 2, so it has no fixed square divisor. A square-free nonzero value forces \(\gcd(a,b)=1\) by homogeneity.

For any open interval of real parameters, choose two adjacent Farey fractions in the interval. This is possible by taking two successive convergents of an irrational interior point. The unimodular change of variables with those numerator-denominator columns sends the positive quadrant to the desired cone and preserves the local square-free hypothesis and factor degrees. Theorem 1 of Stewart and Top gives \(\gg Y^{2/30}\) **distinct** square-free absolute values at most \(Y\). Its proof uses positive arguments of size \(O(Y^{1/30})\). Passing to absolute values loses at most a factor two. Omitting the finitely many exceptional rational parameters changes the count by \(O(1)\), since square-free values force primitive arguments. This proves (1), including the same bound with parameters in any fixed such interval. Stewart and Xiao later obtained a full asymptotic for distinct \(k\)-free values of binary forms under hypotheses that also apply to this form. [Stewart and Top, Theorem 1 and its proof, pp. 950–953](https://www.math.rug.nl/~top/StewartTop.pdf) · [Stewart and Xiao, *On the representation of \(k\)-free integers by binary forms*](https://doi.org/10.4171/rmi/1213)

There is also a one-variable proof that uses only the geometric connectedness and the degree bound. Pick the real point of \(Z^3=F(v)\) above each integer \(1\le v\le B\). Dvornicich and Zannier's field-diversity theorem gives \(\gg B/\log B\) distinct fields \(\mathbb Q(\sqrt[3]{F(v)})\). Equal positive cube-free parts give the same real field, and all these parts are \(O(B^{30})\) by (5). This yields \(\gg Y^{1/30}/\log Y\) distinct positive cube-free parts with rank at least four. The stronger square-free count in (1) uses the factorization in (5). [Bilu and Gillibert, *Counting Number Fields in Fibers*](https://arxiv.org/abs/1606.02341)

## Both root numbers occur

For each sign \(\epsilon=\pm1\), at least \(\gg Y^{1/15}\) of the square-free twists in (1) have global root number \(\epsilon\). Impose \(a\equiv0,\ b\equiv1\pmod {18}\). Then \(2H_{\rm hom}(a,b)\equiv2\pmod9\), and its value 2 at \((0,1)\) excludes a fixed square divisor on this congruence class. Choose one cone near \(v=0\), where \(H>0\), and another near \(v=2\), where \(H<0\) by (5). The square-free counting theorem permits the congruence condition in both cones. Their positive values \(d=2|H_{\rm hom}(a,b)|\) satisfy \(d\equiv2\) and \(d\equiv7\pmod9\), respectively. [Stewart and Top, Theorem 1](https://www.math.rug.nl/~top/StewartTop.pdf)

In both residue classes the local root number at 3 is \(+1\). For positive square-free \(d\) prime to 3, the product of the other finite local root numbers is \((-1)^{\#\{p\mid d:\ p\equiv2\bmod3\}}=\chi_3(d)\), where \(\chi_3\) is the nontrivial character modulo 3. The real place contributes \(-1\). Thus \(d\equiv2\pmod9\) gives root number \(+1\), and \(d\equiv7\pmod9\) gives \(-1\). [Birch and Stephens, *The parity of the rank of the Mordell–Weil group*](https://doi.org/10.1016/0040-9383(66)90021-8) · [Explicit local signs in Stewart and Top, §12](https://www.math.rug.nl/~top/StewartTop.pdf)

On the negative-sign subfamily the \(p^\infty\)-Selmer group has corank at least five **for every prime \(p\)**. Indeed the theorem of Tim and Vladimir Dokchitser applies to every elliptic curve over \(\mathbb Q\). It gives odd Selmer corank, and the four independent points give the lower bound four. Under Mordell–Weil parity the same subfamily has rational rank at least five. For an individual member, finiteness of the \(p\)-primary part of its Tate–Shafarevich group for any one prime also suffices, since the Selmer corank then equals the rational rank. [Dokchitser and Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Theorem 1.4](https://doi.org/10.4007/annals.2010.172.567)

## Positive integer representations

Choose a rational parameter where the four sections specialize independently. The multiples of any one of them are dense in the real group of the Fermat cubic, which has one connected component. Choose a multiple which, after identifying the fiber with \(F_1(\mathbb R)\) by the real cube root, belongs to the open arc \(0<u<w\). Call this section \(S\). On a compact interval \(I\) of parameters around that point, it stays a fixed positive circle distance from the two arc endpoints. Shrink \(I\) to avoid every pole and zero used in these identifications.

Choose the square-free parts in the proof of (1) obtained inside \(I\), with \(\max(|a|,|b|)\ll Y^{1/30}\). The canonical heights of \(S\) and of the four sections on these fibers are \(O(\log(2Y))\) by the specialization height theorem. Rational scaling to the positive square-free model preserves canonical height. In a box \([0,J)^4\) the integral combinations of the four sections give \(J^4\) distinct points. Partition the real circle into a fixed number of intervals shorter than the preceding distance. Subtract one anchor in the most populated interval and add \(S\). The resulting \(\gg J^4\) distinct points lie in the arc \(0<u<w\), and each has canonical height \(O(J^2\log(2Y))\).

For clarity, write \(u=U/q,\ w=W/q\) in common lowest terms on \(F_d\). The equality \(U^3+W^3=dq^3\) implies that both \(U,W\) are units at each prime dividing \(q\). The rational degree-three isogeny \(F_d\to (y^2-dy=x^3)\) sends \((u,w)\mapsto(-uw,u^3)\). Its \(x\)-coordinate has denominator exactly \(q^2\). After scaling \(x\) by \(d^{-2/3}\) to the fixed curve \(y^2-y=x^3\), the numerator \(UW\) is also a unit at primes dividing \(d\): at a prime dividing the square-free integer \(d\) but not \(q\), divisibility of either \(U\) or \(W\) would force divisibility of both and then of \(dq^3\) by the prime's cube. The same unit assertion holds if the prime also divides \(q\). The absolute logarithmic \(x\)-height is consequently at least \(2\log q\). Comparison with twice canonical height on this one fixed curve gives \(\log q\ll 1+\widehat h(u,w)\), with an absolute implied constant after the fixed-degree isogeny. [Height and denominator calculation](../notes/geometry.md)

Let \(m\) be the least common multiple of the denominators of the points constructed above. Then \(\log m\ll J^6\log(2Y)\). Multiplying their coordinates by \(m\) gives distinct positive integer pairs with sum of cubes \(dm^3\). Take \(J\asymp k^{1/4}\) large enough for at least \(k\) pairs, and choose \(Y=\exp(c_0\log X/k^{3/2})\) with sufficiently small \(c_0>0\). Then \(dm^3\le X\), and (1) gives (2). This is a lower bound on how often multiple representations occur. The uniform pointwise upper bound in Erdős #829 remains open. [Conjectures.io problem statement](https://conjectures.io/problems/erdos829-erdos-829) · [Erdős Problems AI, open status](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0829)

## Geometric rank and quadratic covers supported on the ten factors

Let \(f_1,\ldots,f_{10}\) be the monic factors in (5). The geometric ranks over both
\[
\overline{\mathbb Q}(v)\qquad\text{and}\qquad
\overline{\mathbb Q}(v)(\sqrt{f_1},\ldots,\sqrt{f_{10}})
\]
are **exactly eight**. The four sections and their multiples by \(\omega\) span the whole Mordell–Weil group up to finite index in either field. In particular, every finite multiquadratic Galois extension \(L/\mathbb Q(v)\) ramified only at the zeros of \(F\) and at infinity has rank four if \(\omega\notin L\) and rank eight if \(\omega\in L\). A regular such cover therefore preserves rank four.

To prove the geometric assertion, take a nonempty subset product \(g\) of the \(f_i\), of degree \(m\). Let \(D_g\) be the smooth completion of
\[
 Z^3=F(v),\qquad W^2=g(v).
\]
Write \(\iota\) for \(W\mapsto-W\). A section in the corresponding nontrivial sign character gives, modulo torsion, a homomorphism \(J(D_g)\to E^+\) that intertwines \(\tau\) with \(\sigma\) and \(\iota\) with inversion. For this pair of characters the regular differentials have basis
\[
 v^i\,\frac{W\,dv}{Z^2},\qquad
 0\le i<n,\qquad n=19-\lfloor m/2\rfloor.
\tag{8}
\]
At a common zero of \(F,g\) the orders of \(W,dv,Z\) are \(3,5,2\). At a zero of \(F/g\) they are \(0,2,1\). Thus a coefficient in \(\overline{\mathbb Q}(v)\) multiplying \(W\,dv/Z^2\) can have no finite pole. At infinity the base differential in (8) has order \(18-m/2\) when \(m\) is even and \(37-m\) when \(m\) is odd. In the latter case \(v\) has pole order two. These orders give (8). The trivial character uses \(C_0\), \(g=1\) and \(n=19\).

Let \(\mathcal H\) denote this geometric homomorphism module, with the indicated equivariance in each case. Its rank \(r\) over \(\mathcal O=\mathbb Z[\omega]\) is at most \(n\). Indeed \(r\) independent homomorphisms give a surjection \(J(D_g)\to(E^+)^r\) by complete reducibility and \(\operatorname{End}^0(E^+)=\mathbb Q(\omega)\). In characteristic zero its pullback of invariant differentials is injective. The module is finitely generated, and the absolute Galois group of \(\mathbb Q(\omega)\) acts through a finite subgroup of \({\rm GL}_r(\mathcal O)\), since a basis is defined over one number field. The order of every element divides
\[
 L_n=\operatorname{lcm}\{k:\ [\mathbb Q(\omega,\zeta_k):\mathbb Q(\omega)]\le n\}.
\]
In fact the roots of unity among the eigenvalues have those degree bounds, and a characteristic-zero finite-order matrix is diagonalizable. The degree is \(\varphi(k)/2\) if \(3\mid k\), and \(\varphi(k)\) otherwise, by the cyclotomic degree formula. The search \(k\le 8n^2\) suffices since \(\varphi(k)\ge\sqrt{k/2}\), as follows on prime powers and by multiplicativity. In particular \(L_{19}=1\,396\,755\,360\). [Milne, *Abelian Varieties*, §12](https://www.jmilne.org/math/articles/1986b.pdf)

At a prime \(p\equiv1\bmod6\) with \(F\) square-free in the reduction, the normalizations have good reduction. Locally at a branch section the degree-six Kummer equation \((ZW)^6=F^2 g^3\) has prime-to-\(p\) inertia and a unit times a power of a local parameter. Distinct branch sections stay disjoint. The same argument at infinity applies to the reciprocal parameter. Specialization of homomorphisms is injective and commutes with a Frobenius lift. Its \(L_n\)-th power fixes \(\mathcal H\), so every reduction in its image is defined over \(k_p=\mathbb F_{p^{L_n}}\).

Let \(a_p=[x^{p-1}](x^3+16)^{(p-1)/2}\bmod p\). At the split primes used below this is nonzero. In the basis (8) the Cartier matrix is
\[
 A_{ji}=[v^{p(j+1)-1-i}]\big((F/g)^4g\big)^{(p-1)/6},\qquad T=A/a_p .
\tag{9}
\]
Indeed \(W/Z^2=(W/Z^2)^p F^{2(p-1)/3}/g^{(p-1)/2}\). On a coefficient vector \(c\in k_p^n\) the action is \(A c^{1/p}\) componentwise. An eigenvector of Cartier with eigenvalue \(a_p\) satisfies \(Tc=c^p\), hence \((T^{L_n}-I)c=0\). Vectors fixed in this semilinear sense that are independent over \(\mathbb F_p\) remain independent over \(k_p\). To see this, take a shortest dependence with one coefficient 1, raise it to the \(p\)-th power, and apply \(T^{-1}\) on \(\ker(T^{L_n}-I)\). Subtraction forces every coefficient of the dependence into \(\mathbb F_p\).

As in the earlier rational rank bound, pullback of \(dx/y\) injects the full equivariant \(k_p\)-homomorphism module modulo \(\pi\) into these Cartier eigenvectors, where \(\pi\) is the Frobenius of \(E^+/\mathbb F_p\). This step can be done directly on Jacobians. Their regular differentials identify with those on their curves. A homomorphism with zero pulled-back differential has coordinate functions that are \(p\)-th powers over the perfect field \(k_p\). Taking roots gives a homomorphism \(g'\) with \(g=\pi g'\). It is still equivariant, since \(\pi\) is radicial and commutes with the target automorphisms. It follows that
\[
 r\ \le\ \dim_{\mathbb F_p}\ker(T^{L_n}-I).
\tag{10}
\]

For \(g=1\), take \(p=193\). Here \(a_p=23\), and the principal minor of \(T^{L_{19}}-I\) with indices \(0,\ldots,12,14,16\) has determinant \(19\bmod193\). Its nullity is at most four. The four existing \(\mathcal O\)-independent homomorphisms attain the bound. For the 1,023 nonempty products, the following table gives the number for which the first listed prime makes (10) zero. Every listed reduction has square-free \(F\).

| \(p\) | 13 | 19 | 31 | 37 | 43 | 61 | 67 | 73 | 79 | 97 | 103 | 109 | 127 | 139 | 151 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Products certified | 196 | 147 | 152 | 137 | 64 | 88 | 81 | 40 | 40 | 18 | 43 | 0 | 4 | 12 | 1 |

Thus every nontrivial character contributes zero geometric rank. The sign-character decomposition of the elementary abelian deck group, after tensoring with \(\mathbb Q\), proves the assertion over the displayed geometric field. [Finite arithmetic verifier](../code/check_829_four_sections.mjs)

Finally the ten displayed factors are irreducible over \(\mathbb Q\). The quadratics have negative discriminant, and the cubics have neither \(1\) nor \(-1\) as a root. The monic quartics also have no rational root. A quadratic factorization requires both constant terms to be \(1\) or both \(-1\). Comparing the two odd coefficients and the quadratic coefficient in (5) excludes either choice over \(\mathbb Z\). Every quadratic subextension of the stated \(L/\mathbb Q(v)\) has square class \(c\,g(v)\) for some \(c\in\mathbb Q^\times\) and one subset product, possibly empty. This follows by taking the parities of the finite-place valuations. Thus extension to \(\overline{\mathbb Q}\) embeds its sections in the eight-dimensional space just computed. If \(\omega\notin L\), the nontrivial automorphism of \(L(\omega)/L\) fixes the four rational sections and conjugates their Eisenstein coefficients, leaving a four-dimensional invariant space over \(\mathbb Q\). If \(\omega\in L\), all eight directions are present. The ramification statement here concerns quadratic characters defined over \(\mathbb Q(v)\), so the exhaustive test uses the ten rational factors as its indexing set.

The arithmetic dichotomy also has a shorter check. The constant multiplier \(c\) can be removed over \(\mathbb Q(\omega,\sqrt c)\), which has residue degree at most two at a split prime of \(\mathbb Q(\omega)\). More generally every finite multiquadratic constant field has residue degree at most two, since each residue Galois group is cyclic and has exponent at most two. Over \(\mathbb F_{p^2}\), expand a coefficient vector as \(x+\delta y\) with \(x,y\) over \(\mathbb F_p\) and \(\delta^p=-\delta\). The equation \(A(x+\delta y)=a_p(x+\delta y)^p\) is exactly \(Ax=a_px,\ Ay=-a_py\). Among the 1,023 nonempty products the first test prime making both kernels zero is 13, 19, 31 or 37 for 812, 175, 34 and 2 products, respectively. For \(g=1,p=13\), \(\det(A+5I)=12\bmod13\), while the earlier minor bounds the \(+5\) nullity by four.

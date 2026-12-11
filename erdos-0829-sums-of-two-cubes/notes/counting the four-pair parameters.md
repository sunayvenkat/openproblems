# Counting integers with four coprime representations

Among integers \(N\le B\), at least \(c(\log B)^3\) have four unordered representations \(N=a^3+b^3\) with both entries positive and coprime. At least \(c'(\log B)^{3/2}\) also have a fifth primitive representation of mixed sign. Both assertions hold for all sufficiently large \(B\). The first count uses six independent directions on an elliptic curve of parameters. A bound for the gcd of two integer values prevents different parameters in a suitable box from giving the same integer. [Construction of the four pairs](../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md)

## A rank certificate for the parameter curve

Write \(Q_1,Q_2\) for the chord discriminants with respective directions \((s,t)=(1303,756),(367,228)\), where

\[
Q_{s,t}(X,Y)=9(Xs^2+Yt^2)^2-12(s^3-t^3)(X^2s-Y^2t).
\]

The curve \(C\) has equations \(Z_i^2=Q_i(X,Y)\) and a rational origin \(O\) at the seed. The map to the quartic \(H:z^2=Q_1(x,1)Q_2(x,1)\) sends \(x=X/Y\) and \(z=Z_1Z_2/Y^2\). It has degree two, and both curves are smooth of genus one. Choosing the image of the seed as origin on \(H\) makes this map an isogeny over \(\mathbb Q\).

Write \(Q_1(x,1)Q_2(x,1)=ax^4+bx^3+cx^2+dx+e\). Its invariants are \(I=12ae-3bd+c^2\) and \(J=72ace+9bcd-27ad^2-27b^2e-2c^3\). The Jacobian of \(H\) has short Weierstrass coefficients \((-27I,-27J)\). Scaling by \(u=29448\) gives the isomorphic curve \(E:y^2=x^3+Ax+B\) with

\[
A=-274700407527963014949113842546050,\qquad
B=1752414923011424703437527184708376332725862745667.
\]

The scaling divides the two coefficients by \(u^4\) and \(u^6\), respectively. [Fisher, §2, equations (1)–(2)](https://doi.org/10.1007/s40993-022-00376-z)

Three points of \(E(\mathbb Q)\) found with PARI/GP are specified below by their two coordinates.

| Point | \(x\) | \(y\) |
|---|---:|---:|
| \(G_1\) | \(9699921302747963\) | \(22212034222019701840308\) |
| \(G_2\) | \(502856976651622741133126001623/52726608393481\) | \(2056029208719020171104182479395162589932542/382864196067059126629\) |
| \(G_3\) | \(1947572173962782913674208143740697/203851417434850084\) | \(227247640505803372906948038387664467350470990221/92038727020827937994222552\) |

Also \(T=(9573267796394027,0)\) has order two. Reduction at the good prime five gives just one nonzero rational point of order two on the reduction. Thus \(E(\mathbb Q)[2]=\{O_E,T\}\).

At a good odd prime \(p\) and a root \(e_p\) of \(x^3+Ax+B\) in \(\mathbb F_p\), reduction followed by evaluation of \(x-e_p\) gives a homomorphism to \(\mathbb F_p^\times/\mathbb F_p^{\times2}\). At the point \((e_p,0)\) use \(3e_p^2+A\), and at infinity use \(1\). The product of the three values on a secant or tangent is a square by evaluating its cubic intersection polynomial at \(e_p\). This also gives the extension at the root by using \(y\) as local parameter. In bits, with a nonsquare represented by one, the four evaluations are as follows.

| \(p\) | \(e_p\) | \(T\) | \(G_1\) | \(G_2\) | \(G_3\) |
|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 1 | 0 | 0 | 0 |
| 17 | 16 | 0 | 0 | 1 | 1 |
| 37 | 20 | 0 | 1 | 0 | 1 |
| 41 | 30 | 0 | 1 | 0 | 0 |

The matrix is invertible over \(\mathbb F_2\). If a nonzero integral relation among the \(G_i\) existed, write its coefficient vector as \(2^k b\) with some \(b_i\) odd. The point \(\sum b_iG_i\) is killed by \(2^k\). There is no point of order four over \(\mathbb Q\), since its double would be \(T\), which has nontrivial first character. Hence \(\sum b_iG_i\) is \(O_E\) or \(T\), and the character matrix rules out both cases. The dual isogeny transfers the rank lower bound of three to \(C\). Every coefficient, point and entry in the matrix is verified by integer arithmetic. [Reproducible certificate](../code/check_829.mjs)

## Regrouping the four representations gives six parameter directions

Keep the four positive pairs \(P_1,P_2,P_3,P_4\) of the numerical seed in the order of the [standalone proof](../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md#a-common-third-point). Inversion on the cubic interchanges the two coordinates, so \(P_1-P_3=P_4-P_2\) gives two more chords on the same positive seed. The pairs on these chords are \((P_1,-P_3)\) and \((P_4,-P_2)\). Their directions \((s,-t)\) have \((s,t)=(1153,2617),(313,769)\). Direct substitution gives their common third point

\[
R'=\left(\frac{42662376973}{1608},-\frac{40478042125}{1608}\right).
\]

Its two numerators are coprime. The new parameter curve \(C'\) is again the double-square cover for the two displayed directions. Modulo five, its binary forms in \(X^2,XY,Y^2\) order are \((0,3,0)\) and \((1,2,3)\). Their discriminants and resultant are \(4,2,2\bmod5\), so the four branch points are simple and pairwise distinct. As for \(C\), one obtains a smooth genus-one curve with a rational seed and a degree-two map to the quartic quotient. For both pencils the identity \(Q_{s,t}(-\zeta,1)=-3\zeta^2(s-t\zeta)^4\) for \(\zeta^3=1\) shows that all twelve points above the zeros of \((X/Y)^3+1\) are simple.

The new quotient Jacobian is isomorphic to \(E':y^2=x^3+x^2+a_4x+a_6\), with

\[
a_4=-8999568266894284413764796725408,\qquad
a_6=10391551655769513409547269375961283036103808820.
\]

With \(u=1215648\), its depressed cubic has coefficients \(a_4-1/3=-27I/u^4\) and \(a_6-a_4/3+2/27=-27J/u^6\), using the binary invariants of the new forms. Its rational nonzero point of order two is \(T'=(1733030011041490,0)\). There is just one nonzero point of order two on its reduction at five. PARI/GP found the following six rational points.

| Point | \(x\) | \(y\) |
|---|---:|---:|
| \(H_1\) | \(431937030989647\) | \(81147342389823858310074\) |
| \(H_2\) | \(1743438706556491\) | \(821490407736767850312\) |
| \(H_3\) | \(2685754795991842\) | \(74793156224386179171456\) |
| \(H_4\) | \(14399225711875989505171/8404201\) | \(32685191786903164496662674447252/24363778699\) |
| \(H_5\) | \(141861756923977699295659/83631025\) | \(1962078494196231208022238307878948/764805723625\) |
| \(H_6\) | \(555017469439445559473122/320087881\) | \(683174373586105401197880332662656/5726692278971\) |

The same finite-field characters give the following binary rows. The columns are \(T',H_1,\ldots,H_6\). At \(x=e_p\) use the derivative \(3e_p^2+2e_p+a_4\).

| \(p\) | \(e_p\) | Character row |
|---:|---:|:---|
| 5 | 0 | 1101001 |
| 11 | 4 | 0011011 |
| 13 | 5 | 0001001 |
| 17 | 0 | 1100110 |
| 23 | 2 | 1000110 |
| 41 | 24 | 0100010 |
| 43 | 15 | 1001000 |

The seven rows are independent. The first column also rules out rational four-torsion, since \(T'\) is not a double. The proof for the original pencil now gives rank at least six on \(C'\) over \(\mathbb Q\). The certificate checks all 127 nonzero binary coefficient vectors. [Exact verification of both pencils](../code/check_829.mjs)

For the new family use primitive integral \(X,Y\), with \(X>0\) near the new seed, and put \(N=(X^3+Y^3)/1608^3\). Divide every residual endpoint by \(1608\). Outside the primes dividing \(2\cdot1608 F_1F_2\), where \(F_i=s_i^3-t_i^3\), the normalized endpoints are integral and primitive by the fixed-direction argument. At the remaining primes require integrality and at least one unit coordinate for each *divided* endpoint. These are open conditions on the local parameter containing the seed, since its endpoints after division are the four original primitive pairs up to interchange. Changing a primitive local representative multiplies every endpoint by a unit. Thus all four pairs are globally integral and individually primitive throughout this local neighborhood. The seed's real signs and distinctness also persist. The fifth, mixed common point in this pencil has exact joint denominator \(1608\). The original pencil has integral mixed common point. If desired, the open conditions detecting rank three for the subgroup generated by the positive points can be maintained at \(7,19,61\) in both pencils.

## Repeated integer values force a large parameter difference

This argument applies to either fixed pencil. Write \(E_0\) for its elliptic curve of parameters with the rational seed as identity and \(\pi:E_0\to\mathbb P^1\) for \([X:Y]\). Write \(M(U)=|X^3+Y^3|\) for coprime integral coordinates. This absolute value is independent of their simultaneous sign. Let \(Z\) be the set of twelve geometric points above \(X^3+Y^3=0\). For rational parameters \(U,U'\) with \(V=U'-U\notin Z-Z\),

\[
 \log\gcd\bigl(M(U),M(U')\bigr)\ \le\
 \sum_{\delta\in Z-Z}\widehat h(V-\delta)+O(1)
 \ \ll\ 1+\widehat h(V).                                               \tag{1}
\]

Here \(Z-Z\) denotes distinct group differences and the constants depend only on the pencil. Work over a fixed number field \(K\) containing \(Z\), with locally weighted absolute values normalized for the global height. At good places outside a fixed finite set, \(\pi\) extends to the smooth proper integral group model, the twelve sections are disjoint, and their sum is the pullback of the vanishing divisor of the homogeneous cubic \(X^3+Y^3\), without vertical components. If a rational prime \(p\) divides both values to depth at least \(e>0\), at any such place over \(p\) the section \(U\) meets some \(Z_i\) to at least depth \(e\), measured with \(v(p)=1\), and \(U'\) meets some \(Z_j\) to that depth. Primitivity makes at least one of \(X,Y\) a unit, and the local multiplicity is exactly the valuation of the homogeneous value. Therefore \(V-(Z_j-Z_i)\) lies in the same depth-\(e\) formal subgroup. The good-place local height for \((O)\) at that difference is at least \(e\log p\). All other local heights in the sum over \(\delta\) are nonnegative there.

At an exceptional finite place the same inequality holds with a fixed additive loss. Here are the details. The local function on \(E_0(K_v)\) given by the negative logarithm of
\[
 \frac{|X^3+Y^3|_v}{\max(|X|_v,|Y|_v)^3}
\]
is a Weil function of the reduced divisor \(Z\). In pairwise disjoint small neighborhoods of its points \(Z_i\) it equals \(-\log|t(U-Z_i)|_v+O_v(1)\) for a formal parameter \(t\) at the identity, by the simple zero. It is bounded on the compact complement. Use neighborhoods within the formal group, where \(v(t(A-B))\ge\min\{v(t(A)),v(t(B))\}\). If the two local values are both large this bounds their minimum by \(\lambda_v(V-(Z_j-Z_i))+O_v(1)\) for the canonical local height \(\lambda_v\). Otherwise their minimum is bounded. The remaining local heights are bounded below at the place. Thus summing over \(\delta\) works in either case. At archimedean places the local heights are again bounded below. Summing with weights \([K_v:\mathbb Q_p]/[K:\mathbb Q]\) gives the first bound in (1). The triangle inequality for the canonical norm gives the second, since there are only finitely many fixed \(\delta\). [Silverman, §7, canonical local heights and their decomposition](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf)

## Counting on the Mordell–Weil lattice

Let \(G_1,\ldots,G_r\) be independent points of either parameter curve, using \(r=3\) or \(6\), respectively. Replace them by a common fixed multiple so that the subgroup they generate satisfies the seed's finitely many local conditions, belongs to the real identity component, and avoids every nonzero member of \(Z-Z\). The last property follows from the finiteness of \(Z-Z\) and the independence of the original generators. Use a compact subarc of positive length inside the admissible real neighborhood. In this arc

\[
 \log M(U)=3h(\pi(U))+O(1)=12\widehat h(U)+O(\sqrt{\widehat h(U)}+1).  \tag{2}
\]

Indeed the arc avoids the zero of the homogeneous cubic. Also \(\pi^*(\infty)\sim3(O)+(W)\) for fixed \(W\), giving \(h(\pi(U))=3\widehat h(U)+\widehat h(U-W)+O(1)\). The canonical height is a positive definite quadratic form on the coefficient vectors. [Silverman, canonical heights and functoriality, Ch. VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

In a coefficient box of side \(\eta R\) centered at \((R,0,\ldots,0)\), with \(0<\eta\le1/4\), every vector has canonical height between \(c_1R^2\) and \(c_2R^2\). The canonical height of a difference in that box is at most \(c_3\eta^2R^2\). Choose \(\eta>0\) small in terms of (1), (2) and these three fixed constants. If two distinct parameters in this box and arc gave the same integer \(N\), their \(M\)-values would be equal, since the dividing factor is fixed in each family. Formula (1) would give \(\log M\le C(1+c_3\eta^2R^2)\), contradicting (2) for sufficiently large \(R\). Thus every admissible parameter in the box gives a different integer.

There are \(\gg R^r\) such parameters. With the other coefficients fixed, varying the first through an interval of length \(\eta R\) runs an irrational rotation on the real circle, visiting the arc with frequency tending to its length uniformly in the starting point. This follows by approximating a continuous function supported inside the arc by trigonometric polynomials. All these values have \(\log N\ll R^2\). Taking \(R=c_0\sqrt{\log B}\) proves the asserted counts for every sufficiently large \(B\).

For either fixed rank-\(r\) subgroup this order is sharp as a count within that subgroup and arc. By (2), every parameter giving \(N\le B\) there has coefficients \(O(\sqrt{\log B})\), hence there are \(O((\log B)^{r/2})\) of them. The same gcd estimate also bounds the multiplicity of any fixed integer uniformly in this subgroup and arc. All its coefficient vectors lie in a ball of radius \(O(\sqrt{\log(2N)})\) and any two are separated by \(\gg\sqrt{\log(2N)}\) for large \(N\). A fixed number of smaller balls covers the first ball. The finitely many small \(N\) follow from (2).

## Quadratic polynomial families

**Proposition.** A rational binary sextic \(F\) has at most three unordered decompositions \(F=A^3+B^3\) into relatively prime rational binary quadratic forms. At any given nonzero real parameter, at most two such decompositions have both coordinates positive. Relative primeness here means that the two homogeneous forms have no common factor.

For each decomposition, \(R=A/B\) is a degree-two map of projective lines. Its quadratic function-field extension has a unique nonidentity automorphism, which acts on the parameter by a rational Möbius involution. It preserves the zero divisor of \(F\), since this is the pullback under \(R\) of the three distinct roots of \(z^3=-1\). This description includes repeated roots of \(F\). Distinct unordered decompositions give distinct involutions. In fact two maps with the same involution generate the same fixed rational-function field and therefore differ by a rational Möbius transformation of the target. Surjectivity shows that this transformation permutes the three roots of \(z^3=-1\). Its permutation commutes with complex conjugation, which exchanges the two nonreal roots, so it is the identity or the permutation induced by \(z\mapsto1/z\). Relative primeness then fixes the two forms up to a common scalar and interchange. Equality of the sextics fixes the rational scalar to \(1\).

Let \(G\) be the rational projective group preserving the zero divisor of \(F\). It is finite since the three disjoint fibers in that divisor contain at least three distinct points. Normalize representatives to have determinant of absolute value \(1\), include both signs, and average a positive quadratic form over the resulting finite linear group. In orthogonal coordinates for that form, the projective action consists of rotations and reflections. A rotation of projective order \(m\ge4\) would force \(F\) to have no real projective zeros. Every real orbit of this rotation has size \(m\), and all real zeros of \(F\) belong to \(A+B\), a nonzero quadratic. The resulting definite \(F\) is invariant under the normalized rotation, since the scalar relating the two sextics is positive and has finite order. On the unit circle a binary sextic has angular frequencies \(0,2,4,6\) and their negatives. A rotation of projective order \(m\ge4\) fixes only frequency zero. This gives \(F=cQ^3\) for a positive quadratic \(Q\) and \(c\ne0\). The purported decomposition would give a nonconstant map from the projective line to the smooth cubic \(u^3+v^3=c\) via \(u=A/Q,\ v=B/Q\), contrary to Riemann–Hurwitz. Thus the rotation subgroup has order at most three. A cyclic or dihedral projective group of this type has at most three involutions, proving the signed bound.

Three involutions can occur only in a Klein four group or the dihedral group of order six. In the Klein four case every involution is central, so every group element preserves each of the three unordered decompositions. To see that the action gives rational decompositions, a rational matrix \(M\) evaluates the normalized quadratic forms as \(A(Mv)/|\det M|\) and \(B(Mv)/|\det M|\). Multiplying both by the sign of the normalized action on \(F\) restores \(F\). If \(F\) is definite the sign is positive, and the order-two projective rotation fixes every coordinate sum \(A_i+B_i\). A quadratic invariant under a right-angle rotation is a multiple of the common invariant quadratic. If \(F\) has a real zero, the same rotation forces two distinct real zeros, and they determine every \(A_i+B_i\) up to scalar.

In either event write the three sums as \(c_i S\). The \(c_i\) are nonzero and distinct, since the sum and the sum of cubes determine an unordered pair. With \(T=F/S^3\),
\[
 \left(\frac{A_i-B_i}{S}\right)^2=\frac{4}{3c_i}
                         \left(T-\frac{c_i^3}{4}\right).
\]
Here \(T\) is nonconstant by the same genus-one argument as above. Multiplication gives a nonconstant map, over \(\mathbb C\), to the smooth elliptic curve \(y^2=\prod_i(T-c_i^3/4)\). This excludes the Klein four case.

In the dihedral case the order-three rotation permutes the three deck involutions transitively and \(F\) is definite, since it has at most two real projective zeros. Choose the polar axis along the reflecting line of one decomposition's own involution. Both forms are individually fixed by this reflection. Their restrictions to the unit circle are \(a+b\cos(2\theta)\) and \(c+d\cos(2\theta)\). Invariance of their cube sum under \(\theta\mapsto\theta+\pi/3\) annihilates its fourth angular harmonic, giving \(ab^2+cd^2=0\). If \(b=0,\ d\ne0\), this forces \(c=0\), and the second harmonic from \(d^3\cos^3(2\theta)\) violates the same invariance. The case \(d=0,\ b\ne0\) is symmetric, while \(b=d=0\) contradicts the degree of \(R\). Thus \(b,d\ne0\). The coordinate means over the three rotations are \(a,c\), since the three cosine values sum to zero. Positivity in all three decompositions would give \(a,c>0\), contradicting the fourth-harmonic equality.

Both bounds are attained. The three pairs
\[
 (7t^2\pm48t-27,\ 14t^2\mp12t+54),\qquad
 (-17t^2+45,\ 20t^2+36)
\]
have the common cube sum \(3087t^6+82215t^4-25515t^2+137781\). In the first two pairs a common zero would satisfy \(4B+A=63(t^2+3)\), which has no root in common with \(A\). The third pair has distinct roots in \(t^2\), and the three homogenized pairs have nonzero leading coefficients. At \(t=10\) they give \((1153,1334),(193,1574),(-1655,2036)\), each with gcd one.

# Three positive points on a Fermat cubic

Let \(n>0\), let \(F_n\) be the real elliptic curve \(a^3+b^3=n\) with its flex at infinity as origin, and write

\[
s(P)=a+b,\qquad
z(P)=\frac{1+i\sqrt3\,(b-a)/(a+b)}2,\qquad P=(a,b).
\]

**Triple uniqueness.** For three points on the open positive arc, the data
\[
\left(P_1+P_2+P_3,\quad z(P_1)z(P_2)z(P_3)\right)
\tag{1}
\]
determine the unordered triple, including repetitions. The result holds over the reals. For every sufficiently large \(X\), there are \(\asymp\log X\) different integers \(n\le X\) admitting three positive representations whose divisor sums \(a+b\) form a geometric progression of ratio \(169/196\) and whose respective gcds are \(1,182,196\). These representations give two different unordered quadruples with the same data. The same order holds when only the common gcd of all six coordinates is fixed to one. The integers have infinitely many cube-free parts. In the other direction, **any four distinct prescribed ratios** for \(a+b\) occur at only finitely many integers with the corresponding common gcd equal to one.

## Recovering the triple

Put \(\omega=(-1+i\sqrt3)/2\). Then \(z=-\omega(a+\omega b)/s\), \(|z|^2=n/s^3\), and its argument \(g\) lies in \((-\pi/3,\pi/3)\). In a group coordinate \(t\) of period one, the positive arc is \((1/3,2/3)\). Indeed its endpoints are the two finite real flexes of order three, and the arc avoids the identity. Choose the orientation in which \(a\) increases. The invariant differential gives \(a'=c b^2,\ b'=-c a^2\) for a constant \(c>0\). With \(f=\log s\), differentiation gives

\[
f'=c(b-a),\qquad
g'=\frac{\sqrt3}{2}\frac{ab'-ba'}{|a+\omega b|^2}
    =-\frac{\sqrt3}{2}c(a+b).
\tag{2}
\]

Two triples with the same signature have the same sums of \(t,f,g\) as real numbers. Their \(t\)-sums lie in \((1,2)\), the moduli of the products determine the \(f\)-sums, and their argument sums lie in \((-\pi,\pi)\).

For two such multisets \(U,V\), write \(D(t)=\#\{u\in U:u\le t\}-\#\{v\in V:v\le t\}\). If \(D\ne0\), it has at most two changes of sign, ignoring intervals where it vanishes. In fact its total variation is at most six, and a step function with integer values, zero endpoints and \(j\) sign changes has variation at least \(2(j+1)\). Integration by parts gives

\[
\int D\,dt=\int D f'\,dt=\int D g'\,dt=0.
\tag{3}
\]

By (2), the three integrands test \(D\) against all affine functions of \((a,b)\). Choose an affine function with the sign of \(D\) wherever \(D\ne0\), up to endpoints. A constant works for zero sign changes. For one change use \(a-a(t_1)\) or its negative. For two changes take the line through the two transition points and choose the sign of its defining form. The graph \(b=(n-a^3)^{1/3}\) is strictly concave, lying above this chord between the transitions and below its extension on both sides. The integral against this form is strictly positive, contradicting (3). Hence the triples coincide.

For four distinct real inputs, the derivative of the three sums of \(t,f,g\) already has rank three on any three of the inputs, by (2) and strict concavity. The implicit function theorem gives nonconstant families of quadruples with the same signature inside every open positive subarc. Integer examples require a separate construction.

There is also an algebraic bound for signed rational triples of prescribed sum \(S\ne O\). It is at most three for any specified product in (1). Given an initial triple with divisor \(D\), a second one has divisor \(D+\operatorname{div} f\) for \(f\in L(D)\) defined over \(\mathbb Q\), up to a rational constant. The divisor of \(z\) is \(3(T)-3(O)\) for a nonreal infinity flex \(T\). Weil reciprocity makes \(f(T)/f(O)\) one of the three cube roots of unity, and \(f(\bar T)/f(O)\) is its conjugate. Evaluation on \(O,T,\bar T\) is an isomorphism on the three-dimensional \(L(D)\) after extending scalars. Indeed the evaluation kernel has degree-zero divisor class \(D-O-T-\bar T\), corresponding to \(S\ne O\), hence has dimension zero. Each choice of root fixes at most one \(f\) up to scalars. [Sutherland on Weil reciprocity](https://math.mit.edu/classes/18.783/2022/LectureNotes23.pdf) · [Riemann–Roch on elliptic curves](https://public.websites.umich.edu/asnowden/teaching/2013/679/L02.html)

## Two counts for primitive triples

For a positive primitive representation of the integer \(n\), label its branch at each \(p^e\Vert n,\ p\equiv1\bmod3\) by \(0,+,-\) according to the root \(-a/b\bmod p\). Choose \(0\) for the root one. With the appropriate order of the two Eisenstein primes above \(p\), the valuations of \(z\) are respectively
\[
(-e,-e),\qquad(e,0),\qquad(0,e).
\]
The valuations at all other primes are fixed by \(n\). This follows from the three-factor decomposition of \(a^3+b^3\) and primitivity. The sum of the three labels at a given prime, viewed in \(\mathbb F_3\), depends only on the elliptic sum \(S\). Denote it by \(\chi_p(S)\). [Factor valuations](divisor-products.md) · [Proof of the local homomorphism](crt-lifts.md)

Let \(h\) count the split primes dividing \(n\), and \(k\) those where \(\chi_p(S)\ne0\). The number of **unordered** primitive triples with that elliptic sum is at most
\[
6\cdot4^{h-k}3^k .
\]
Indeed, a zero local sum has four possible multisets (three constant ones and one using all symbols). Each nonzero sum has three. A choice at all primes fixes the fractional ideal of the product in (1). There are six Eisenstein units, and triple uniqueness applies to each resulting complex number.

If \(B=s(P_1)s(P_2)s(P_3)\) is specified too, the bound becomes
\[
6\cdot2^{\,\#\{p\mid n:\ p\equiv1\bmod3,\ p\nmid B,\ \chi_p(S)=0\}}.
\tag{4}
\]
At every split prime, \(v_p(B)/e\) gives the exact number of zeros among its three labels. Combined with their sum this determines the multiset, with the sole ambiguity between three plus signs and three minus signs at the primes displayed in (4).

## Positive integer quadruples with the same signature

Swapping \(a,b\) gives \(-P\) and \(z(-P)=\overline{z(P)}\). Thus three distinct divisor sums satisfying \(s_0s_2=s_1^2\) give the colliding quadruples
\[
\{P_0,-P_0,P_2,-P_2\},\qquad
\{P_1,-P_1,P_1,-P_1\}.
\tag{5}
\]
Their sums are the origin and both products equal \(n^2/s_1^6\). The second quadruple has repeated points.

Here is a 121-digit example. The three rows have the same sum of cubes. Their values of \(a+b\), in the listed order, have common ratio \(169/196\).

| \(a\) | \(b\) |
|---:|---:|
| 19500504862877823064367632525014025823113 | 10363426315545708164589314236589978719927 |
| 20301029933272703873294927969702923132834 | 5448992358327177645550602656373999151726 |
| 20426574526274834993650042913441264152108 | 1776250816992409785354521759043429042232 |

Their individual gcds are \(1,182,196\). A nonconstant three-term geometric progression cannot occur among three individually primitive pairs. At each \(p\ne3\) the valuation of \(a+b\) for a primitive pair belongs to \(\{0,v_p(n)\}\), and at three its valuation is fixed by \(n\). An arithmetic progression of three valuations from a two-element set is constant.

To construct the family, fix \(t=14/13,\ v=t^3\). Prescribe \(s_i=t^{-2i}\) and write
\((a_i,b_i)=s_i(1+u_i,1-u_i)/2\) for \(i=0,1,2\). Each sum of cubes is \(s_i^3(1+3u_i^2)/4\). The three coincide if
\[
u_0^2=x,\quad u_1^2=v^2(x+\alpha),\quad u_2^2=v^4(x+\beta),
\qquad \alpha=(1-v^{-2})/3,\quad \beta=(1-v^{-4})/3.
\]
They are positive whenever \(0<x<(4/v^4-1)/3\). This interval is nonempty since \(t^{12}<4\).

Use \(E:y^2=x(x+\alpha)(x+\beta)\). For any rational point \(U\) with \(2U\ne O\), the three factors at \(x(2U)\) are rational squares. In coordinates translated to a root, \(Y^2=X(X^2+A X+B)\) has \(X(2U)=((X(U)^2-B)/(2Y(U)))^2\).

Here is a rational point of infinite order, with a small certificate independent of the search. Put \(P=14^6,\ Q=13^6,\ d_0=100101\), so \(3(P-Q)=9^2d_0\). An integral model is
\[
E':Y^2=X(X-d_0P)(X+d_0Q),\qquad
x=\left(\frac{9}{3P}\right)^2(X-d_0P),\quad
y=\left(\frac{9}{3P}\right)^3Y.
\]
One point on \(E'\) is
\[
G=\left(\frac{-16775193541999861063755956244}{222844740155506921},
         \frac{16783527020298662779097772175284183036000300}
              {105197054961136131871790219}\right).
\tag{6}
\]
Direct substitution verifies (6). The substitution \(X_{\rm short}=9X+3d_0(Q-P),\ Y_{\rm short}=27Y\) gives an integral short Weierstrass equation. Its \(X_{\rm short}(G)\) is nonintegral, so Nagell–Lutz gives infinite order. Doubling this point and clearing the least common denominator in the three pairs yields precisely the table. The exact integer and the point are verified together by [the checker](../code/check_829.mjs). PARI/GP's two-descent located (6). [PARI/GP documentation for ellrank](https://pari.math.u-bordeaux.fr/dochtml/ref-stable/Elliptic_curves.html#ellrank)

The even multiples \(2jG\) visit the open interval of allowed \(x\) with positive frequency. Indeed \(2G\) has infinite order in the real identity component, which is a circle and contains every \(x>0\) on both branches. Multiply each resulting rational triple by the least positive common denominator \(m_j\) of its six coordinates. The integer represented is \(n_j=m_j^3(1+3u_0^2)/4\). Its six coordinates have common gcd one, since their first pair sums to \(m_j\).

In fact for any rational \(U\) with \(x(2U)\) in the interval, the resulting integer satisfies
\[
\log n(U)=12\widehat h(U)+O(1).
\tag{7}
\]
Let \(D\) be the denominator of \(u_0\) in lowest terms. The relations \(u_i^2=v^{2i}u_0^2+(v^{2i}-1)/3\) imply \(\operatorname{den}(u_i)\mid C D\) for a fixed integer \(C\), by clearing the fixed coefficients by a common square. Thus the common denominator \(m\ll D\). Conversely \(m u_0\) is the difference of the first integer pair, so \(D\mid m\). Since \(|u_0|<1\), the logarithmic height satisfies \(h(u_0)=\log D=\tfrac12h(x(2U))\). Now \(h(x(2U))=8\widehat h(U)+O(1)\), proving (7). Just the multiples of \(G\) give \(\gg\sqrt{\log X}\) different \(n\le X\), since the integers are strictly increasing on all sufficiently large visiting indices.

A second independent point on \(E'\) is
\[
H=\left(\frac{-78281823947189670444}{164891281},
         \frac{148379119902688375776935894580}{2117368939321}\right).
\]
Here is an exact independence certificate. Use the two square classes \((X,X-d_0P)\) of the elementary two-descent. At a root use the derivative of the cubic in the vanishing entry. On \(T_0=(0,0),\, T_1=(d_0P,0)\) this gives \((-1,-d_0)\) and \((d_0,P+Q)\). On \(G,H\) respectively, square-free representatives are \((-100101,-174676245)\) and \((-149331,-57435)\). The parity of \(v_7\) in the first entry, of \(v_{73},v_{349}\) in the second, and the sign bit in the first give the following matrix with columns \(T_0,T_1,G,H\):
\[
\begin{pmatrix}0&0&0&1\\0&1&0&0\\0&1&1&0\\1&0&1&1\end{pmatrix}.
\]
It is invertible over \(\mathbb F_2\). Hence a relation between \(G,H\) has even coefficients. After halving, its value is a combination of \(T_0,T_1\); the same four independent columns force the torsion combination to vanish and both coefficients to be even again. This proves independence. [Two-descent via functions on the curve](https://arxiv.org/abs/1507.08325)

The parameter curve has **rank exactly two**. Write \(a=d_0P,\ b=d_0Q\), so \(E'\) has roots \(0,a,-b\). The only prime factors of \(2ab(a+b)\) form the set \(S=\{2,3,5,7,13,61,73,97,349,547\}\). The two global Kummer square classes are supported on \(S\) and the sign. At every other prime a denominator of \(X\) has even valuation, and at integral \(X\) the three factors have distinct roots modulo the prime, so their valuations are even. The two square classes therefore give \(22\) binary coordinates.

Here is an exact local calculation. Over \(\mathbb Q_p\), encode a square class by its valuation parity in bit zero and its nonsquare-unit bit in bit one at odd \(p\). At \(p=2\) encode the odd unit as \(3^\epsilon5^\sigma\bmod 8\), with \(\epsilon,\sigma\) in bits one and two. At infinity use the sign bit. For the two Kummer coordinates \((s,t)\), the row code is \(c(s)+2^j c(t)\), where \(j=1,3,2\) at \(\infty,2,\) and odd \(p\), respectively. The following abscissas yield local points, using the derivative rule at a root and the local square test on \(X(X-a)(X+b)\) elsewhere.

| Place | Abscissas | Independent local image codes | Global dimension after this place |
|---|---|---|---:|
| \(\infty\) | \(0\) | \(3\) | 21 |
| \(2\) | \(0,a,-4\) | \(22,4,54\) | 18 |
| \(3\) | \(0,a\) | \(14,9\) | 16 |
| \(5\) | \(a,1\) | \(4,12\) | 14 |
| \(7\) | \(0,7\) | \(10,5\) | 12 |
| \(13\) | \(2,13\) | \(2,1\) | 10 |
| \(61\) | \(0,a\) | \(12,11\) | 8 |
| \(73\) | \(a,1\) | \(12,8\) | 6 |
| \(97\) | \(a,-1\) | \(4,8\) | 4 |

The displayed vectors span the local images: full rational two-torsion and the derivative \(2\) of doubling give \(\#E'(\mathbb Q_v)/2E'(\mathbb Q_v)=4/|2|_v\). For example this index follows by comparing Haar measure under doubling on a sufficiently small open subgroup and counting its four kernel points. The last column can be reproduced by enumerating the \(2^{11}\) products of the entries of \((-1,2,3,5,7,13,61,73,97,349,547)\), each exponent zero or one. For each pair of products, retain the pair at each successive place if its local code is an XOR of the displayed codes. As a second check, encode the first product in bits zero through ten in that order and the second in bits eleven through twenty-one. The sixteen surviving masks are exactly the binary span of the four hexadecimal masks \(\mathtt{222801,1c4444,326c45,20ec35}\) from \(T_0,T_1,G,H\). Thus the global image has dimension four. Subtracting the two-torsion dimension leaves rank two. [Silverman, complete two-descent, Proposition X.1.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=328)

Write \(u(U)=u_0=(x(U)^2-\alpha\beta)/(2y(U))=A/B\) in lowest terms, with \(B>0\). The first pair, divided by its gcd \(k\), is \(((B+A)/g,(B-A)/g)\) up to interchange, where \(g=\gcd(B+A,B-A)\mid2\). Thus
\[
 n(U)=k^3 n_0(U),\qquad n_0(U)=2B(B^2+3A^2)/g^3 .
\]
The identity \(k=mg/(2B)\) and \(m\ll B\) in (7) bound \(k\) independently of \(U\).

On \(E\), the binary form \(B(B^2+3A^2)\) detects the divisor \(\mathcal T=u^*(\{\infty,\eta,-\eta\})\), where \(\eta^2=-1/3\). Its twelve geometric points are simple. Indeed \(u^2=x\circ[2]\), and the four poles of \(u\) are the two-torsion points, of order one. Its other eight indicated preimages lie over the two points \(Q,-Q\) with \(x=-1/3\), where the \(x\)-map is unramified, and doubling is étale. Thus
\[
 \mathcal T=[2]^{-1}\{O,Q,-Q\},\qquad
 \Delta=\{T'-T:T,T'\in\mathcal T\}=[2]^{-1}\{O,\pm Q,\pm2Q\},\qquad |\Delta|\le20.
\]

Fix a number field splitting \(\mathcal T\). Outside a finite set of rational primes the curve has good reduction, the field is unramified, \(u\) extends to a morphism, and these twelve sections have distinct reductions and multiplicity one. At such a prime \(p\), for each place above \(p\), \(v_p(n_0(U))>0\) precisely when \(U\) reduces to one of the sections \(T\). Its value then equals the formal depth of \(U-T\), since the primitive homogeneous form is a local parameter at \(T\) times a unit. If \(p\) divides both \(n_0(U)\) and \(n_0(U+V)\), their smaller valuation is at most the formal depth of \(V-(T'-T)\), because the points of at least that depth form a subgroup.

The finitely many remaining places introduce a bounded total error. At a fixed place \(w\), the continuous normalized value \(|B(B^2+3A^2)|_w/\max(|A|_w,|B|_w)^3\), composed with \(u\), has a positive lower bound outside small disjoint disks about the twelve zeros by compactness. In the disk about \(T\), its value is \(|t(U-T)|_w\) times a bounded factor bounded away from zero, since the zero is simple and \(t\) is the elliptic formal parameter. On sufficiently small disks the level sets of the formal depth are subgroups at bad reduction as well. The preceding comparison therefore holds with an additive local constant after taking logarithms.

Consequently for \(V\notin\Delta\),
\[
 \log\gcd(n(U),n(U+V))\le O(1)+\sum_{D\in\Delta}\widehat h(V-D)
 \le 20\widehat h(V)+O(1).
 \tag{7a}
\]
At good places the depth times \(\log p\) is \(\tfrac12\log^+|x_E(V-D)|_w\) on an integral Weierstrass model when \(V-D\) reduces to the origin. The same formula holds on sufficiently small formal disks at the finitely many other places. Sum with normalized local-degree weights: the cost per \(D\) is at most \(\tfrac12 h(x_E(V-D))=\widehat h(V-D)+O(1)\). The bounded factors \(k^3\) cost \(O(1)\) in the logarithmic gcd. Finally \(\Delta=-\Delta\), so the cross terms in the quadratic heights cancel. [Silverman, local heights, Chapter VI](https://www.math.brown.edu/johsilve/ATAECHome.html)

The rational points of \(\Delta\) are exactly \(E[2]\). To see this put \(l=v^{-2}=(13/14)^6\), so \(\alpha=(1-l)/3,\ \beta=(1-l^2)/3\). At \(x(Q)=-1/3\) the three factors in \(y(Q)^2\) are negative. The duplication formula based at the root \(-\beta\) gives
\[
 x(2Q)+\beta
 =\frac{((x(Q)+\beta)^2-\beta(\beta-\alpha))^2}{4y(Q)^2}
 =\frac{(l(l+l^2-1)/9)^2}{4y(Q)^2}<0,
\]
because \(l\) is rational and positive. Thus \(Q\) and \(2Q\) are both nonreal. A rational \(D\in\Delta\) can only have \(2D=O\).

In fact **at most three distinct unordered progression configurations occur at any sufficiently large normalized integer \(n\)**. Every positive triple with these ratios gives a rational point \((u_0^2,u_0u_1u_2/v^3)\) on \(E\). Its three root differences are squares, so two-descent gives a rational half \(U\). The value of \(x(2U)\) determines all three unsigned pairs after common normalization. Thus two parameters give the same configuration precisely when they differ by a rational two-torsion translation, possibly after negation. Choose the two signs of one parameter per configuration. By (7) their squared canonical norms are \((\log n)/12+O(1)\). Any difference of distinct chosen parameters lies outside \(\Delta\): a two-torsion difference would identify the configurations, and the two signs of a single parameter have this difference only at bounded height. By (7a) its squared norm is at least \((\log n)/20-O(1)\). After projection to the unit circle of the rank-two height lattice, the squared chordal distances are at least \(3/5-o(1)>2-\sqrt2\), so successive directions are separated by more than \(\pi/4\). At most seven directions fit. Their number is even, giving at most six directions and three configurations.

Finally take \(\Lambda=\mathbb ZG+\mathbb ZH\). In any fixed translate of \(M\Lambda\), a positive proportion of a coefficient square of side \(R\) visits the required real interval after doubling. Multiples of the first direction equidistribute on the real identity circle, uniformly in the initial translate. Take \(R=\lfloor c\sqrt{\log X}\rfloor\) with \(c>0\) sufficiently small. Equation (7) bounds the resulting integers by \(X\). Each configuration has at most eight rational parameters (two signs and four two-torsion translations) and each large integer at most three configurations. This gives \(\gg\log X\) distinct integers. The rank-two lattice has \(O(\log X)\) points with \(\widehat h(U)\le(\log X)/12+O(1)\), proving the matching upper bound for all normalized integers with these ratios.

The same count holds with the three individual gcds fixed to \(1,182,196\). Outside \(2,3,7,13\) the equations between the \(u_i^2\) and their inverses have integral coefficients with unit leading coefficient. All \(u_i\) therefore have equal denominator valuation. All \(s_i\) are units there, so each pair has local minimum valuation \(\min(0,v_p(u_i))\) before clearing denominators and minimum zero afterwards. At the four remaining primes each gcd valuation is locally constant near the explicit parameter \(G\). Indeed the signed square roots in the duplication formulas are rational functions of the parameter, with finite values there, and none of the six coordinates vanishes. The common scaling valuation is determined by the minimum across these coordinates and zero. Point interchange preserves the gcd. A translate \(G+M\Lambda\) lies in all four neighborhoods for \(M\) sufficiently divisible, by the existence of open finite-index subgroups in \(E(\mathbb Q_p)\). The same counting proof applies on this translate.

For a fixed positive cube-free part \(d\), every such \(jG\) lifts to a rational point of the cover
\[
w^3=\frac{1+3x(2U)}{4d},\qquad U\in E .
\]
Over the algebraic closure the numerator has eight simple zeros. The two points above \(x=-1/3\) are unramified for \(x\) since none of \(0,-\alpha,-\beta\) equals \(-1/3\), and doubling is étale of degree four. The four poles have order two. A simple zero makes the cover geometrically connected. Riemann–Hurwitz at all twelve branch points gives genus thirteen. Faltings's theorem therefore gives finitely many visiting \(j\) for each \(d\), proving that infinitely many different cube-free parts occur.

One may prescribe the exponent of each of **any fixed finite set of good primes** in the cube-free part. Exclude \(2,3\) and primes dividing the numerators or denominators of \(\alpha,\beta,\alpha-\beta\). At each of the remaining chosen primes \(p\), pick any \(e_p\in\{0,1,2\}\). Choose \(K\) divisible by the orders of all the finite reduction groups and put \(U=KG\). Then \(2U\) belongs to the formal group at every chosen prime. If its formal depth at \(p\) is \(b_p\ge1\), the valuation of \((1+3x(2U))/4\) is \(-2b_p\). The formal logarithm shows that replacing \(U\) by \(aU\) increases \(b_p\) by \(v_p(a)\). Choose \(a\) to give \(-2(b_p+v_p(a))\equiv e_p\bmod3\) simultaneously. These are open local conditions. They persist in a full-rank translate \(aKG+M(\mathbb Z G+\mathbb Z H)\), by taking \(M\) divisible by \(K\) and sufficiently high powers of the chosen primes. Clearing the common denominator contributes only a cube. The same real equidistribution and bounded multiplicity proof applies on this translate. This gives \(\gg_{\{p,e_p\}}\log X\) distinct normalized integers. Each cube-free part still occurs at only finitely many rational parameters by the genus-thirteen cover.

## Canonical heights when the divisor ratios vary

For any positive integer \(n\), take two distinct unordered representations, choose their orientations, and put \(s_i=a_i+b_i\), \(N_i=n/\gcd(a_i,b_i)^3\). Map the points to the fixed Fermat curve \(F_1\) by dividing their coordinates by \(\sqrt[3]n\). On that curve use canonical height for \((O)\), with pairing \(\langle P,P\rangle=\widehat h(P)\). Then, with absolute constants,
\[
\widehat h(P_i)=\tfrac19\log N_i+O(1),\qquad
|\langle P_i,P_j\rangle|\ll 1+h(s_i/s_j)\quad(i\ne j).
\tag{8}
\]
Here \(h(a/b)=\log\max(|a|,|b|)\) in lowest terms. The second estimate is uniform in both \(n\) and the ratios.

Indeed the short model \(Y^2=X^3-432\) has \(X_i=12\sqrt[3]n/s_i\). On this fixed curve \(2\widehat h(P)=h(X(P))+O(1)\). In coprime coordinates \(a',b'\) the reduced denominator of \(N_i/(a'+b')^3\) is \((a'+b')^2\) up to a divisor of three. This follows from \(\gcd((a'+b')^2,a'^2-a'b'+b'^2)\mid3\). The last rational number is at most one, and \(a'+b'\asymp N_i^{1/3}\), giving the diagonal assertion.

For the off-diagonal estimate normalize \(s_i\) to one and put \(r=s_j/s_i\ne1,\ x=4n/s_i^3,\ w^3=x/4\). Let \(u,v\) be the two normalized coordinate differences. They lie on the conic \(1+3u^2=r^3(1+3v^2)=x\). Over the fixed quadratic field with \(\eta^2=-1/3\), a parameter is \(\lambda=(u-\eta)/(v-\eta)\), giving
\[
 v-\eta=2\eta(r^3-\lambda)/(\lambda^2-r^3),\qquad
 u-\eta=\lambda(v-\eta).
\]
Negating \(v\) sends \(\lambda\) to \(M_r(\lambda)=(\lambda-r^3)/(\lambda-1)\). On the short curve the points have coordinates \((12w,36u)\) and \((12w/r,36v)\). The chord formula therefore gives
\[
X(P_i+P_j)^3
=\frac{\big[9(u-v)^2/(1-1/r)^2-3x(1+1/r)\big]^3}{(x/4)^2}
=R_r(\lambda).
\]
The corresponding value for \(P_i-P_j\) is \(R_r(M_r(\lambda))\). The displayed substitutions give a rational map of bounded degree in \(\lambda\), with coefficient height \(O(1+h(r))\). This estimate survives canceling common polynomial factors after specialization. For instance, the logarithmic heights of any monic factor of a polynomial of bounded degree are bounded by the original projective coefficient height plus a degree-dependent constant, by the multiplicative Mahler measure or the root-height bound; the remaining scalar quotients have the same order of height. For a nonconstant rational map of bounded degree and coefficient height \(H_0\), the upper estimate and the homogeneous resultant identity give \(h(R(z))=(\deg R)h(z)+O(1+H_0)\) uniformly in \(z\). A constant map makes the two values identical. Also \(h(M_r(\lambda))=h(\lambda)+O(1+h(r))\), by applying the upper estimate for this Möbius transformation and its inverse. Hence the two displayed \(X\)-cubes have heights differing by \(O(1+h(r))\). The fixed-curve height comparison and the polarization identity prove (8). [Heights of maps on the projective line and canonical height, Silverman, Chapter VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

There are two immediate rank consequences. For the constructed progression, each individual gcd is bounded: the preceding common-denominator argument applies starting from any of the three \(u_i\), and the gcd of the numerator sum and difference of a reduced rational \(u_i\) divides two. Thus \(N_i\asymp n\). For every sufficiently large member the Gram matrix of the three points is \((\log n)I/9+O(1)\); in particular **the three representations are independent**. More generally, in any fiber of rank \(r_d\ge1\), take \(k\) different unordered representations with \(N_i\ge V\) for all \(i\), where \(V\) is sufficiently large. If \(1+h(s_i/s_j)\le c\log V/\sqrt{r_d}\) for all \(i\ne j\), there are at most \(2r_d\) of them for a sufficiently small absolute \(c\). Normalize the height vectors to unit length. Their Gram matrix has trace \(k\) and rank at most \(r_d\), so the sum of its squared entries is at least \(k^2/r_d\). By (8), that sum is at most \(k+k(k-1)/(2r_d)\), giving the assertion.

## Four prescribed ratios

Fix \(k\ge2\) distinct positive rational numbers \(s_0=1,s_1,\ldots,s_{k-1}\). Normalizing the first sum to one as above gives
\[
 u_i^2=(x/s_i^3-1)/3,\qquad 0\le i<k .
\]
Over \(\overline{\mathbb Q}\) the \(k\) affine linear factors are independent modulo squares, by the simple zero at each \(s_i^3\). The smooth projective model is a connected cover of the \(x\)-line of degree \(2^k\). At each of the \(k\) finite branch points precisely one radical ramifies. At infinity all the ratios of the factors are units with square residue, so the inertia group there also has order two. Riemann–Hurwitz gives
\[
g=1+2^{k-2}(k-3).
\]
In particular the three-ratio curve has genus one and the four-ratio curve has genus five. For every \(k\ge4\), Faltings gives only finitely many rational points. Each yields at most one positive integer fiber after requiring the common gcd of the \(2k\) summands to be one. This proves finiteness for any prescribed pattern of four distinct rational divisor sums up to scale. It leaves open how the finite sets vary when the pattern varies with the integer \(n\).

For \(k=4\) one can bound the size of that finite set uniformly by \(C^{1+|S|}\), for an absolute \(C\). Write \(A_i=s_i^3\). Include in \(S\) the primes \(2,3\) and the numerator and denominator primes of the \(A_i\) and nonzero \(A_i-A_j\) for \(i\ne j\). For each of the five subsets \(I\) of size three or four, the curve \(E_I:y^2=\prod_{i\in I}(x/A_i-1)/3^{|I|}\) has genus one, rational branch points and good reduction outside \(S\). Choosing a branch point as origin gives full rational two-torsion. The five pullbacks of the invariant differentials to the genus-five curve carry the five distinct sign characters indexed by \(I\). They therefore span its differentials, giving a rational isogeny between its Jacobian and the product of the five elliptic curves. For each factor, two-descent embeds \(E_I(\mathbb Q)/2\) in two copies of the group of rational square classes unramified outside \(S\). The square-class dimension is \(|S|+1\), so each rank is at most \(2|S|\). The genus-five Jacobian has rank at most \(10|S|\). Uniform Mordell for curves over \(\mathbb Q\) gives the claimed exponential bound. [Dimitrov, Gao and Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04)

## What a large fiber would force

Let \(H=\log(2n)\). Among any \(M\) different positive representations, the number of possible signatures of subsets \(U\),
\[
\left(|U|,\ \sum_{P\in U}P,\ \prod_{P\in U}z(P)\right),
\]
is at most \(\exp(O((1+\omega(n))\log(2MH)))\), with an absolute constant. To see this, every \(z(P)\) is an Eisenstein unit away from \(n\), and each of its valuations has magnitude at most \(2v_p(n)\), by first dividing the pair by its gcd. For subsets the number of possibilities for the product is at most \(6\prod_{p\mid n}(1+4M v_p(n))^2\). In the fixed-curve height normalization, the points have norm \(O(\sqrt H)\), the nonzero lattice vectors have absolute minimum length bounded away from zero, and the torsion is absolutely bounded. Packing gives at most \(O(1)(1+C M\sqrt H)^{r_d}\) group sums, with \(r_d\ll1+\omega(n)\). [Height packing](geometry.md) · [Elementary descent bound](additive-structure.md)

Since \(\omega(n)\ll H/\log(2H)\), every block of \(C_0H\) points, for a sufficiently large absolute \(C_0\), contains two different subsets with equal signature. Canceling common elements leaves disjoint nonempty sets of equal size at least four by (1). If \(M/H\to\infty\), some one signature has at least \(\exp((\log2-o(1))M)\) preimages. For \(M\gg H^2\) one can locate \(\gg M/H\) disjoint relations in short arcs. Partition the positive arc into \(O(H)\) intervals on each of which both \(C_0H\) times the oscillation of \(t\) is less than one and \(C_0H\) times the oscillation of \(g\) is less than \(2\pi\). Subdivide the points in each interval into blocks of size \(\lceil C_0H\rceil\), making the arc bounds slightly smaller for rounding. The sums in (3) lift in each block, so the counting functions of its two surviving sides must change their relative order at least three times. Controlling the multiplicity of these higher-order relations for arbitrary \(n\) is still open.

## Exact generic rank of the three-ratio family

Let \(s_i=(13/14)^{2i}\) for \(i=0,1,2\). Write \(C\) for the smooth projective curve with function field \(K=\mathbb Q(\xi,u_0,u_1,u_2)\), where \(u_i^2=(\xi/s_i^3-1)/3\). Thus \(\xi=1+3u_0^2\). The elliptic curve \(F_{\xi/4}:a^3+b^3=\xi/4\) over \(K\), with origin \((-1:1:0)\), **has rank exactly three**. The three sections \(P_i=s_i(1+u_i,1-u_i)/2\) span its rational Mordell–Weil group after tensoring with \(\mathbb Q\).

Adjoin \(w\) with \(w^3=\xi/4\) and let \(D\) be the smooth projective normalization. The three independent square roots give degree eight over the \(\xi\)-line, as their finite branch values \(s_i^3\) are distinct. The cubic extension is disjoint from this extension, even over the algebraic closure of the constant field. Over \(D\), division of both coordinates by \(w\) identifies \(F_{\xi/4}\) with \(F_1\). A section induces a rationally defined morphism \(D\to F_1\) and hence a homomorphism \(J(D)\to F_1\). The kernel consists of constant maps fixed by the nontrivial cubic scaling on \(F_1\), a finite group. It therefore suffices to bound \(\dim_{\mathbb Q}(\operatorname{Hom}_{\mathbb Q}(J(D),F_1)\otimes_{\mathbb Z}\mathbb Q)\).

Over the \(w\)-line the group \(G=(\mathbb Z/2)^3\) changes the signs of the \(u_i\) independently. Its rational character projectors split the space of homomorphisms into eight subspaces. The invariant subspace factors through the Jacobian of the \(w\)-line and vanishes. For a nonempty index set \(I\), the quotient by the kernel of its sign character has model

\[
 H_I:\quad z^2=f_I(w)=\prod_{i\in I}\frac{4w^3/s_i^3-1}{3},\qquad z=\prod_{i\in I}u_i .
\]

The character subspace factors, up to isogeny, through \(J(H_I)\). Indeed, for the quotient map the composition of norm and pullback on \(J(D)\) is the sum of the actions of the kernel, which acts on this subspace as its order. A singleton \(H_{\{i\}}\) is isomorphic over \(\mathbb Q\) to \(F_1\) by \((w,u_i)\mapsto (a,b)=s_i(1+u_i,1-u_i)/(2w)\), with inverse \(w=s_i/(a+b)\), \(u_i=(a-b)/(a+b)\). Its rational endomorphism algebra is \(\mathbb Q\), since complex conjugation fixes only \(\mathbb Q\) in \(\mathbb Q(\sqrt{-3})\). The three sections contribute one nonzero map apiece in these three distinct characters. Changing the sign of \(u_i\) swaps the coordinates, which negates the point on \(F_1\).

The four remaining characters contribute zero. At the good prime \(p=19\), the three residues \(s_i^3\) are \(1,7,11\). Each factor of \(f_I\) is separable and their root sets are disjoint. For \(g=\lfloor(3|I|-1)/2\rfloor\), the matrix with entries \([w^{19a-b}]f_I(w)^9\), \(1\le a,b\le g\), gives the characteristic polynomial of Frobenius modulo 19 by \(\chi_I(T)\equiv T^g\det(T\,\mathrm{Id}-W_I)\). Expanding the three displayed factors gives the following diagonal matrices. [Harvey and Sutherland, coefficient formula and Frobenius congruence, §1](https://math.mit.edu/~drew/conm13352.pdf)

| \(I\) | Diagonal of \(W_I\) modulo 19 |
|---|---|
| Any singleton | \(12\) |
| Any pair | \(13,10\) |
| All three indices | \(16,8,8,4\) |

A nonzero rational homomorphism \(J(H_I)\to F_1\) would supply an elliptic quotient. The characteristic polynomial of its good Frobenius on the rational \(\ell\)-adic Tate module, \(\ell\ne19\), would divide that of \(J(H_I)\). Since \(F_1\) is a singleton quotient, this forces the nonzero residue \(12\) to be a root of \(\det(T\,\mathrm{Id}-W_I)\). The last two rows exclude it. Thus three is the full rank over \(K\). The finite computation checks all entries of the seven matrices, including the off-diagonal zeros. [Exact check](../code/check_829_cubic_residues.mjs)

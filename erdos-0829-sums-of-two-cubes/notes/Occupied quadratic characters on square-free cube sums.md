# Occupied quadratic characters on square-free cube sums

For a square-free integer \(N\), each representation \(N=a^3+b^3\) by unordered positive integers gives a different good Hecke trace system modulo four. Its quadratic character is represented by the squareclass \([3N/s]\), where \(s=a+b\). For two representations write \(D\) for the positive square-free representative of the quotient of their characters. Thus \(D\) is the square-free part of \(s_2/s_1\). The following results determine which individual \(D\) occur and give a uniform bound for integers on which two small directions occur together. [Hecke trace calculation](Hecke%20traces%20of%20primitive%20cube%20pairs.md)

**Theorem 1.** A square-free \(D>1\) occurs if and only if it has a factorization \(D=uv\) with \(u<v<4^{1/3}u\) and every prime factor of \(uv\) congruent to \(1\bmod3\). For each such factorization the number of distinct square-free \(N\le X\) with the exact ratio \(s_2/s_1=v/u\) is asymptotic to \(c_{u,v}X^{1/3}\). A positive volume and local-density formula for \(c_{u,v}\) is given below. The corresponding constant for direction \(D\) is the sum over its admissible factorizations.

**Theorem 2.** Uniformly for \(X,Y\ge2\), let \(B(X,Y)\) be the number of square-free \(N\le X\) admitting **two different unordered pairs of occupied characters**, each with quotient direction at most \(Y\). The two directions may agree. With an absolute implied constant,

$$
 B(X,Y)\ll Y^{11}X^{1/(2\sqrt6)}\log^4(2XY).
$$

For example, \(B(X,X^{1/100})\ll X^{0.314125}\log^4(2X)\). This is \(o(X^{1/3})\) even when compared with the family of a single prescribed admissible ratio. At one arbitrary exceptional \(N\) the total number of occupied characters remains uncontrolled.

For \(u=13,v=19\), the pairs \((1,12),(9,10)\) at \(1729\) and \((14,207),(140,183)\) at \(8\,872\,487=13\cdot17\cdot19\cdot2113\) give the same direction \(247\). Their sums in the second example are \(13\cdot17\) and \(19\cdot17\).

## The conic and its square-free values

Write \(Q=a^2-ab+b^2=N/s\). If \(p\equiv2\bmod3\), primitivity implies \(p\nmid Q\), since \(Q\) is an Eisenstein norm. If \(3\mid N\), then \(3\mid s\) and \(3\mid Q\), which is impossible here. Hence for \(s_1<s_2\) the coprime integers \(u=s_1/\gcd(s_1,s_2)\), \(v=s_2/\gcd(s_1,s_2)\) have only split prime factors. They are square-free, \(D=uv\), and \(N<s_i^3\le4N\) implies the strict ratio bound.

Conversely, put \(r=v/u\). Equality of the two cube sums is the smooth conic

$$
 C:\quad 3u T_1^2-3v T_2^2=(v^3-u^3)Z^2 . \tag{1}
$$

It gives the four projective coordinates \((uZ\pm T_1)/2,(vZ\pm T_2)/2\). To obtain a rational point, write \(r=A^2+3B^2\) with \(A,B\in\mathbb Q\), using unique factorization in the Eisenstein integers. Here \(B\ne0\) since \(r\) is a nonsquare. Then \((A/B)^2-r(1/B)^2=-3\), so \(-1/3\) is a norm from \(\mathbb Q(\sqrt r)\). Multiplying by the norm \(1-r^3\) of \(1+r\sqrt r\) and by \(u^2\) shows that \((v^3-u^3)/(3u)\) is a norm as well. This gives (1) at \(Z=1\). The conic is therefore isomorphic to \(\mathbb P^1_{\mathbb Q}\). Its real point with \(Z=1,T_2=0\) satisfies \(|T_1|<u\). A real interval around it gives four positive coordinates, and a smaller compact interval avoids equal coordinates within either representation.

Choose integral binary quadratic forms \(Z,T_1,T_2\) giving the projective parametrization. For primitive integer parameters \((x,y)\), use the integral forms \(A_i^\pm=u_iZ\pm T_i\), \(u_1=u,u_2=v\), and the common sextic

$$
 F=(A_1^+)^3+(A_1^-)^3=2uZ(u^2Z^2+3T_1^2).
$$

The forms \(A_i^+,A_i^-\) have no common projective zero, by (1). Their gcd therefore divides a fixed nonzero integer, by the binary resultant. All possible simultaneous scalings to two primitive integral pairs have the form \(1/G\), up to sign, where both pairwise gcds equal \(G\). The integer realized is then \(|F|/G^3\). The two zeros \(Z=0\) have residue field \(\mathbb Q(\sqrt r)\). The other four zeros satisfy \(T_i/Z=\pm u_i\sqrt{-3}/3\), with the two signs independent, and have residue field \(\mathbb Q(\sqrt{-3})\). Thus \(F\) is a product of three distinct irreducible binary quadratics up to a constant. None of its six zeros is in the closure of the real positive locus, since there \(|T_i|\le u_i|Z|\). Consequently \(|F(x,y)|\asymp_{u,v}\max(|x|,|y|)^6\) on that locus. This proves the upper estimate in Theorem 1.

For the lower estimate, at each prime we first construct local projective coordinates whose two pairs, after a common scaling, are both primitive and have square-free cube sum locally. Use \(Z=1\) and the coordinates with denominator two.

* At \(p\mid u\), put \(T_1=1\). The equation for \(T_2^2\) reduces to \(-v^2/3\), a nonzero square. Hensel lifting gives a point where the first sum has valuation one and its norm factor is a unit. Both pairs are primitive. Interchange indices for \(p\mid v\).
* At \(p=2,3\) take \(T_1=1\) and \(T_2^2=(u-(v^3-u^3)/3)/v\). At two it is \(1\bmod8\), since \(u,v\) are odd and odd cubes equal their bases modulo eight. At three it is \(1\bmod3\), since \(u,v\equiv1\bmod3\) implies \(9\mid v^3-u^3\). Both pairs have unit sums at the respective prime and the cube sum is a unit.
* At \(p\ge5\) prime to \(uv(v^3-u^3)\), the smooth conic has \(p+1\) points modulo \(p\). At most six are zeros of \(F\). For \(p=5\) only the at most two zeros of \(Z\) can be rational, since \(-3\) is nonsquare. Choose a point off the zeros and lift. If \(p\ge5\) divides \(v^3-u^3\) but not \(uv\), then \(v/u\) is a cube root of unity modulo \(p\) and hence a square. At \(Z=1\) choose \(T_1\ne0\) avoiding \(u^2+3T_1^2=0\), and use the resulting nonzero \(T_2\bmod p\) to lift. In both cases both sums and the cube sum are units.

Take a finite set \(S\) containing \(2,3\) and all primes in the coefficients' contents, resultants and discriminants from the forms above, and those dividing \(uv(v^3-u^3)\). The rational isomorphism with \(\mathbb P^1\) maps each selected local point back to a primitive \(p\)-adic parameter. The common scaling of its four coordinates gives the same raw gcd valuation \(g_p\) in both pairs. A congruence neighborhood preserves both valuations and \(v_p(F)-3g_p\in\{0,1\}\). Impose these finitely many conditions by CRT. Every primitive parameter in this class has \(G=\prod_{p\in S}p^{g_p}\).

For \(p\notin S\), primitive zeros of \(F\bmod p^2\) occupy at most six lines in \(\mathbb P^1(\mathbb Z/p^2)\). The local density removed by the square-free and coprimality requirements is \(O(p^{-2})\). These local densities are positive after enlarging \(S\) at finitely many primes. Here the square-free sieve has an elementary tail. In a parameter box of size \(T\), a prime whose square divides a nonzero quadratic factor is \(O_{u,v}(T)\); good primes cannot divide two factors at a primitive parameter. Each projective residue line yields a lattice of determinant \(p^2\) with \(O(1+T^2/p^2)\) **primitive** vectors in the box. Indeed, if it contains only one independent short vector, its line contains at most two primitive vectors. Otherwise its two successive minima have product comparable to \(p^2\), and ordinary lattice packing gives the bound. Summing over \(z<p\ll T\) costs \(O_{u,v}(T^2/z+T/\log(2T))\). Imprimitive parameters with a common prime \(p>z\) cost \(O(T^2/z+T\log(2T))\) by summing \(O((T/p+1)^2)\) for \(p\ll T\). CRT, the positive product of local densities and this tail give \(\gg_{u,v}T^2\) admissible parameters in a fixed compact positive cone with \(\max(|x|,|y|)\asymp T\).

For a separable binary sextic, all but \(o_F(T^2)\) parameter pairs of \(0<|F|\ll T^6\) represent integers for which every representation belongs to one rational linear automorphism orbit. The automorphism group is finite. We therefore obtain \(\gg_{u,v}T^2\) distinct \(N\ll_{u,v}T^6\). The asymptotic constant follows after controlling repeated witnesses. [Stewart and Xiao, Lemma 2.4](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/ontherep35.pdf#page=11)

The construction also allows disjoint finite sets of prescribed primes \(p\ge5,\ p\nmid uv\). A prime can divide both sums exactly when \((D/p)=1\), and can divide both norm factors exactly when \(p\equiv1\bmod3\). These necessities follow from (1) modulo \(p\) and from the norm form. For sufficiency in the first case take \(Z=p,T_2=1\) and lift the unit square \(T_1^2\equiv v/u\bmod p\). In the second take \(Z=1\) and \(T_i^2=(4p-u_i^3)/(3u_i)\), both unit squares. The common cube sum has valuation one in either case. Any finite set of other primes prime to \(6uv\) can be excluded using the unit constructions above. Adding the resulting congruences preserves the order of growth.

## Simultaneous directions

In the real projective coordinate \(\xi=(\sqrt u T_1+\sqrt v T_2)/Z\), the roots of \(F\) are \(0,\infty,\pm iA,\pm iB\), where

$$
A=(v^{3/2}+u^{3/2})/\sqrt3,\qquad B=(v^{3/2}-u^{3/2})/\sqrt3.
$$

The inverse follows by using the product of the two conjugate linear expressions divided by \(Z^2\), which equals \(AB=(v^3-u^3)/3\). A real projectivity between two such six-point sets preserves the real pair \(\{0,\infty\}\). It acts by \(\xi\mapsto a\xi\) or \(a/\xi\), so it preserves \(A/B=(r^{3/2}+1)/(r^{3/2}-1)\). This quantity strictly decreases in \(r>1\). Two different reduced ratios therefore yield binary forms inequivalent over \(\mathbb R\), even after scaling.

For the same ratio the only real projective automorphisms of the six roots are \(\xi\mapsto\pm\xi,\ \pm AB/\xi\). These are the independent sign changes of \(T_1,T_2\). After the positive primitive normalization, these transformations only swap entries within the unordered representations.

For two choices of ratio and normalization \(G_i\), every simultaneous realization gives a point of the sextic surface

$$
 G_2^3 F_1(x,y)=\pm G_1^3 F_2(z,w)\quad\text{in }\mathbb P^3.
$$

The surface is smooth since each binary sextic has simple roots. A line on it for which both coordinate projections have rank two gives a projective equivalence of the six roots. If only one projection had rank two, a separable sextic would equal a constant times a sixth power on the line. If both have rank at most one, they involve independent linear forms on the line, and equality forces the common value to be zero. These alternatives also bound the number of geometric lines absolutely, by pairing roots or by choosing a projective equivalence of two triples of distinct roots followed by one of six scalar lifts. A line defined over \(\mathbb Q\) with nonzero value therefore gives the same ratio and the same witness by the preceding sign calculation. Every other line contains at most one rational projective point. Each quadruple of integral parameters is primitive since each parameter pair is primitive, so each projective point gives at most two such quadruples. Salberger's Theorem 0.5 bounds the number of points of height at most \(H\) off all lines by \(O(H^{3/\sqrt6}\log^4(2H)+H)\), uniformly in the surface. [Salberger, *Counting rational points on projective varieties*, Theorem 0.5](https://research.chalmers.se/publication/535246/file/535246_Fulltext.pdf#page=4) · [Fouvry and Waldschmidt, related bound for inequivalent binary forms](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/doiA-aa220606-16-2.pdf#page=13)

Here are uniform bounds for the coordinates and the number of surfaces. Choose integers \(a_0,b_0\) with \(a_0^2+3b_0^2=4D\) by taking an Eisenstein integer of norm \(D\). Since \(D>1\) is square-free, \(b_0\ne0\). A rational base point \(P\) of (1) is

$$
 [u a_0+2v^2:v a_0+2u^2:3b_0] .
$$

This follows either by substitution or by the norm calculation above with \(A=a_0/(2u),B=b_0/(2u)\). Its first two coordinates are \(O(D)\) and the third is \(O(\sqrt D)\). Let \(Q_C\) be the ternary quadratic on the left minus the right in (1) and let \(B_C\) be its associated symmetric bilinear form, with \(B_C(P,P)=Q_C(P)\). In the coordinate order \(T_1,T_2,Z\), projection along \(W=(x,y,0)\) gives the parametrization \(Q_C(W)P-2B_C(P,W)W\). There is no base point since the smooth conic contains no line through \(P\). Because \(u,v\ll\sqrt D\), each integral binary quadratic \(A_i^\pm\) has coefficients \(O(D^2)\). Its pairwise resultant is a nonzero integer of size \(O(D^8)\). The degree-three Bézout identities for \((A_i^+,A_i^-)\), given by the adjugate of the four-by-four Sylvester matrix, express the resultant times each of \(x^3,y^3\) as a linear combination of the quadratics with linear forms having coefficients \(O(D^6)\). Consequently \(G\) divides that resultant and

$$
 \max(|x|,|y|)^2
 \ll D^6\max(|A_i^+|,|A_i^-|)
 \le D^6 G X^{1/3}\ll D^{14}X^{1/3}.
$$

There are \(O_\epsilon(Y^{1+\epsilon})\) possible ratios and associated \(G\) in total for \(D\le Y\), since both the number of factorizations of \(D\) and the number of divisors of its \(O(D^8)\) resultant are \(O_\epsilon(Y^\epsilon)\). Thus \(H\ll Y^7X^{1/6}\), and summing Salberger's bound over the possible pairs of sextics contributes a factor at most \(O_\epsilon(Y^{2+21/\sqrt6+\epsilon})\) along with \(X^{1/(2\sqrt6)}\log^4(2XY)\). The exponent of \(Y\) is less than 11 for a fixed sufficiently small \(\epsilon\). This proves Theorem 2.

To recover the constant in Theorem 1, let \(V\) be the area of the bounded region \(|T_i|<u_i|Z|\) for \(i=1,2\), \(0<|F|\le1\). For a prime \(p\) and \(g\ge0\) let \(\lambda_{p,g}\) be the normalized Haar measure of primitive parameters in \(\mathbb Z_p^2\) with both raw pairwise gcd valuations equal to \(g\) and \(v_p(F)-3g\in\{0,1\}\). Then

$$
 c_{u,v}=\frac{V}{8}\sum_G G\prod_p\lambda_{p,v_p(G)} >0 ,
$$

where \(G\) runs over the divisors of the fixed resultant. Indeed, the sieve above applies to every admissible local class and to the entire bounded region, which has boundary of area zero. Scaling \(|F|\le G^3X\) multiplies its area by \(GX^{1/3}\). For each witness there are four distinct projective points obtained by independently swapping summands and two primitive parameter vectors at each. Equal summands can only occur at \(N=2\), which has no two representations. The exceptional \(N\) with multiple witnesses each contribute at most \(O(\tau(N)^2)\) witnesses, since each sum is a divisor. Theorem 2 and \(\tau(N)\ll_\epsilon N^\epsilon\) make their total \(o(X^{1/3})\). The same estimate removes overlaps when summing over the finitely many factorizations of one direction. This proves the asserted asymptotics.
## A fixed-input restriction and a global Selmer obstruction

For a specified \(N\), odd inert primes can bound the number of occupied quadratic characters without choosing either representation. Let \(q_1,\ldots,q_h\) be the split primes whose valuations in \(N\) are odd. Form the binary matrix with rows indexed by odd inert \(p\mid N\) and entries \((1-(q_j/p))/2\), where the parentheses denote the Legendre symbol. The number of occupied characters is at most \(2^{h-\operatorname{rank}_{\mathbb F_2} L}\). Indeed every inert prime divides \(s\) to its full exponent, and \(Q\equiv 3b^2\bmod p\). Thus every character quotient has value \(+1\) at \(p\) and its support vector belongs to \(\ker L\). At the ramified prime the valuation of \(s\) is also the same across all representations. This gives a logarithmic power whenever \(h-\operatorname{rank}L=O(\log\log(3N))\). All-split \(N\) supply no rows. [Hecke trace calculation](Hecke%20traces%20of%20primitive%20cube%20pairs.md) · [Eisenstein quadratic tests](Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md)

There is a separate restriction on what the ranks of the individual auxiliary curves can detect. Take cube-free \(N>1\) prime to six and a positive divisor \(s\mid N\) satisfying the mandatory allocations of inert primes. Set

$$
 E^-:Y^2=X^3-432N^2,\qquad E_s^+:Y^2=X^3+108Ns^3 .
$$

Identify the two-torsion modules by \(\theta^3=4N\). The three nonzero points correspond to the three roots \(\theta\), with \(X=3\theta^2\) on \(E^-\) and \(X=-3s\theta\) on \(E_s^+\). In that common module, the groups \(\operatorname{Sel}_2(E_s^+)\) are identical for all admissible \(s\) in a fixed class modulo eight. Moreover,

$$
 \dim_{\mathbb F_2}\operatorname{Sel}_2(E_s^+)
 \ \ge\ \operatorname{rank}E^-(\mathbb Q)-2 ,
$$

with \(-1\) in place of \(-2\) if \(4N\) is not a cube in \(\mathbb Q_3\). For an actual positive pair, the two points \(X_-=12N/s\) and \(X_+=-3s^2\) have the very same Kummer class \([3s(\theta-s)]\) in the cubic algebra modulo squares. This last assertion follows by subtracting the corresponding two-torsion roots. The ordinate on \(E_s^+\) is \(-9s^2(a-b)\). [Auxiliary points and within-class bounds](Bounds%20within%20one%20mod-four%20trace%20class.md)

Here are the local details. At every \(p\ge5\) dividing \(N\), \(4N\) has valuation one or two, so the common two-torsion module has no invariant vector. Its local cohomology \(H^1\) is zero by local duality and the local Euler characteristic formula, since \(p\ne2\). At odd good primes the Kummer conditions coincide with the unramified subgroup. All these real curves are connected, so the real Kummer groups vanish. Ratios of admissible divisors are supported on split primes and are square units in \(\mathbb Q_3\). If their residues agree modulo eight their ratios are also squares in \(\mathbb Q_2\). The resulting local quadratic-twist isomorphisms induce our specified identification of the two-torsion modules. This proves equality of the global Selmer subspaces. To compare with \(E^-\), impose the \(E_s^+\) condition on \(\operatorname{Sel}_2(E^-)\) at two and three. The \(E^-\) local Kummer subspace at two has dimension one, since \(v_2(4N)=2\) excludes rational two-torsion, and its formal group has an open copy of \(\mathbb Z_2\). At three the local Kummer dimension is the dimension of invariant two-torsion, at most one since \(\sqrt{-3}\notin\mathbb Q_3\), and zero when \(4N\) is not a cube there. The total codimension lost is at most the asserted amount. [Klagsbrun, Mazur and Rubin, quadratic twist Selmer conditions](https://annals.math.princeton.edu/2013/178-1/p05)

**Uniform central vanishing on false candidates.** On every square-free \(N>1\) whose prime factors are \(1\bmod72\), all \(2^{\omega(N)}\) curves \(E_s^+\), \(s\mid N\), have root number \(-1\). In particular every one has \(L(E_s^+,1)=0\) and positive odd \(\ell^\infty\)-Selmer corank for every prime \(\ell\). At \(2,3\), \(N\) is a sixth power locally and \(s\) is a square, since both are \(1\bmod 8\) and \(1\bmod9\). Thus both local curves equal \(Y^2=X^3+108\) up to isomorphism. The latter curve has local root numbers \(-1,-1\) at \(2,3\), respectively, as given by the standard local algorithm. At \(p\mid N\), \(v_p(108Ns^3)\) is either one or four. The local signs are \((-1/p)\) and \((-3/p)\), respectively, both \(+1\). The remaining finite primes have good reduction, and the real sign is \(-1\). The functional equation and the Dokchitsers' parity theorem give the conclusions. The two exceptional local signs can be reproduced in PARI/GP with \(\texttt{E=ellinit([0,108]); [ellrootno(E,2),ellrootno(E,3)]}\). [Desjardins, local signs of cubic Mordell models](https://numdam.org/item/10.5802/jtnb.1112.pdf#page=14) · [PARI/GP root-number algorithm](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrootno) · [Dokchitser and Dokchitser, \(p\)-parity over \(\mathbb Q\)](https://annals.math.princeton.edu/2010/172-1/p11)

The joint quadratic and cubic construction gives infinitely many such **unrepresented** \(N\) with at least \(\exp(c\sqrt{\log N})\) different square-free divisors in the positive real window. Each passes the exact local discriminant tests at the primes dividing \(N\) and at every prime through \(c\sqrt{\log N}\). They all also pass central vanishing and the positive-corank test for every \(\ell\), and their two-Selmer subspaces coincide. Even under finiteness of the relevant primary parts of the Tate–Shafarevich groups, every corresponding auxiliary curve would have positive Mordell–Weil rank. The remaining obstruction is membership of the specified point with the specified coordinate. The number of occupied characters at one arbitrary square-free integer remains open. [Simultaneous local construction](joint%20quadratic%20and%20cubic%20filters.md)

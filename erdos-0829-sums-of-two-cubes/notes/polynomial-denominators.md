# How many polynomial representations fit in one denominator?

Fix a nonconstant cube-free polynomial \(d\in\mathbb Q[t]\). For a nonzero polynomial \(m\), let \(R_{\rm pol}(d m^3)\) count ordered pairs \(A,B\in\mathbb Q[t]\) with \(A^3+B^3=d m^3\). Both signs are allowed. Let \(r\) be the rank of \(F_d:u^3+v^3=d\) over \(\mathbb Q(t)\). For each such family of positive rank there is an explicit constant \(C_d>0\) such that

$$
 \max_{\deg m\le X} R_{\rm pol}(d m^3)
       \sim C_d X^{\,r/(r+2)}.                                      \tag{1}
$$

The exponent is less than one at every rank. The constant depends on the degree form of the sections. For Ramanujan's sextic family the rank is two and \(C_d=2.8260731\ldots\). For **positive integer pairs supplied by sections** of this family, the specialized maximum in (10) has its own exact leading constant between \(1.5479\) and \(1.5778\). Additional rational points can appear on the specialized curve.

## The constant

Write \(E:X^3+Y^3=Z^3\) with origin \(O=[1:-1:0]\), and let \(C\) be the smooth projective model of \(z^3=d(t)\). A section \(P=(u,v)\) defines the morphism \(f_P:C\to E\) given generically by \([u:v:z]\). In a basis of the section group write \(Q(a)=\deg f_a\) for \(a\in\mathbb Z^r\setminus\{0\}\), and \(Q(0)=0\). Equivalently \(Q(a)\) is the degree of the reduced rational function \(u/v\) on the parameter line. With Lebesgue volume normalized so that the lattice has covolume one, put

$$
 \gamma_d=\frac{\operatorname{vol}\{x\in\mathbb R^r:Q(x)\le1\}}2
 \prod_p\left[1+\frac{(1-p^{-2})^{-r/2}-1}{p^r}\right],
 \qquad
 C_d=2\left(\frac{r+2}{r}\right)^{r/(r+2)}\gamma_d^{2/(r+2)}.       \tag{2}
$$

Changing a lattice basis preserves the volume. For \(r=0\) there are no affine rational sections or polynomial pairs.

The cyclic cover \(C\to\mathbb P^1\) is geometrically connected since \(d\) has a zero of order one or two. Its deck transformation \(z\mapsto\omega z\) over \(\overline{\mathbb Q}\), for a primitive cube root of unity \(\omega\), acts on \(f_P\) by the group automorphism \(\sigma[X:Y:Z]=[X:Y:\omega Z]\). A constant equivariant map must be one of the three infinity flexes \(H=\ker(1-\sigma)\). Only \(O\) is rational. In particular the rational section group is torsion-free, since the image of a torsion section would be finite and hence constant. It injects into the finitely generated free group \(\operatorname{Hom}(J_C,E)\) by taking the homomorphism induced on Jacobians, whose kernel consists of constant maps. The degree of a map to \(E\) is the squared norm of its pulled-back invariant differential, when the differential on \(E(\mathbb C)\) is normalized to have squared area integral one. Pullback differentials add under the elliptic addition law. Thus \(Q\) is a quadratic form, integral on lattice vectors and positive on every nonzero such vector. Its matrix has rational entries and is positive definite since a rational singular matrix has a rational kernel vector. Composing \(f_a\) with \([X:Y:Z]\mapsto[X:Y]\) and comparing degrees using the degree-three map \(C\to\mathbb P^1\) proves the formula using \(u/v\). [Ono and Trebat-Leder on the same morphism for Ramanujan's family](https://doi.org/10.1007/s40993-016-0058-2)

## Common factors of denominators in independent directions

There is a **single finite set** \(S\subset C(\overline{\mathbb Q})\), depending on the family, outside which two independent integer combinations of the sections cannot both specialize to torsion. For \(r\ge2\) the image of \(C\) under the basis maps \(f_1,\ldots,f_r\) in \(E^r\) is contained in no translate of a proper algebraic subgroup. Indeed such a containment gives a nonzero relation \(\sum_i\lambda_i f_i=\mathrm{constant}\) with \(\lambda_i\in\operatorname{End}(E)=\mathbb Z[\sigma]\). Every proper abelian subvariety of \(E^r\) is killed by some nonzero such row, by complete reducibility. Write \(\lambda_i=b_i+c_i\sigma\), and subtract the complex conjugate of the relation. The maps \(f_i\) are defined over \(\mathbb Q\), and \(\overline\sigma=\sigma^2\). Thus \((\sigma-\sigma^2)\sum_i c_i f_i\) is constant. This nonzero endomorphism is finite, so \(\sum_i c_i f_i\) is constant. Equivariance and rationality force it to equal \(O\), whence the \(c_i\) vanish by independence. The same argument without conjugation then gives \(b_i=0\).

Viada's theorem for a curve in a power of a CM elliptic curve gives finiteness of its intersection with the union of all algebraic subgroups of codimension at least two. Two independent integer rows taking torsion values place the point in such a subgroup, after multiplication by their torsion orders. Pull back the finite set to \(C\). Include the points over the zeros of \(d\) and over infinity, and enlarge to complete fibers under \(C\to\mathbb P^1\). One can take \(S\) Galois stable by adjoining the finitely many conjugates of its points. At rank one only the extra fibers are necessary. [Viada, Theorem 2](https://www.numdam.org/item/ASNSP_2003_5_2_1_47_0/) · [Silverman on common denominators along two fixed sequences](https://arxiv.org/abs/math/0402016)

For each section \(a\ne0\), let \(W_a\in\mathbb Q[t]\) be its monic reduced common denominator. Index unsigned vectors by \(a=jb\) with \(j\ge1\) and one choice of sign for each primitive direction \(b\). Swapping summands sends a section to its negative. Introduce the isogeny \(\pi:E\to E/H\), and put \(\psi_b=\pi f_b\). For \(a=jb\) mark every \(x\in C\) for which **\(\psi_b(x)\) has order exactly \(j\)**. Give this occurrence the multiplicity \(e_x(\psi_b)\), the local degree of the map. The total multiplicity is

$$
  \deg(\psi_b)J_2(j)=3Q(b)J_2(j),\qquad
  J_2(j)=j^2\prod_{p\mid j}(1-p^{-2}).                              \tag{3}
$$

This counts the exact-order-\(j\) points of an elliptic curve in characteristic zero. Two distinct unsigned vectors have disjoint marks outside \(S\). On the same ray the orders are different. On distinct rays the two maps taking torsion values would contradict the definition of \(S\). Multiplication by \(j\) and \(\pi\) are étale. Riemann–Hurwitz for any nonconstant map \(C\to E/H\) gives \(e_x\le 2g(C)-1\), uniformly over all vectors. Positive rank implies \(g(C)\ge1\).

At a finite parameter \(\tau\) outside the image of \(S\), the three points of \(C\) above it are unramified and \(z\) is a unit. Use coprime polynomial coordinates \(f_a=[U:V:zW_a]\). A point above \(\tau\) maps to \(H\) exactly when \(W_a(\tau)=0\), with intersection multiplicity \(\operatorname{ord}_\tau W_a\). Indeed \(Z/X\) is a uniformizer at every point of \(H\), and \(U,V\) are units at a pole of the section. The zeros of \(W_{jb}\) there are precisely the points whose order under \(\psi_b\) divides \(j\). At a finite exceptional \(\tau\) where \(W_a\) vanishes, the same local parameter has order \(e(x/\tau)\operatorname{ord}_\tau W_a+\operatorname{ord}_x z\). This is at most \(2g(C)-1\), bounding the exponent in the lcm at each exceptional place independently of the set of sections. In particular one fixed polynomial contains the gcd of the monic denominators of **every** independent pair, with multiplicities.

Give the unsigned lattice vector \(a=jb\) the cost

$$
 c(a)=Q(b)J_2(j)=Q(a)\prod_{p\mid\gcd(a_1,\ldots,a_r)}(1-p^{-2}).
$$

For any finite unsigned set \(A\), put \(L_A=\operatorname{lcm}_{a\in A}W_a\). Summing its marks outside \(S\) shows

$$
 \deg L_A\ \ge\ \sum_{a\in A}c(a)-O_d(|A|).                        \tag{4}
$$

The factor three in (3) cancels against the three points above a good parameter. If \(A\) contains \(ib\) whenever it contains \(jb\) and \(i\mid j\), there is equality in (4) up to \(O_d(1+|A|)\). The union of the marks outside \(S\) is then the whole pullback of the lcm there. A mark belonging to a divisor \(i\mid j\) has the same multiplicity in the \(j\)th pullback, because multiplication by \(j/i\) is étale. The degree lost at \(S\) in (3) is \(O_d(1)\) per vector, and the exceptional contribution to the lcm is \(O_d(1)\) in total.

## Ordering the costs

In each ray a proper divisor has strictly lower cost since \(J_2(i)<J_2(j)\) for \(i\mid j,\ i<j\). Any first \(k\) vectors in order of increasing cost, with ties settled arbitrarily, therefore contain all these divisors. The number \(N(T)\) of unsigned vectors of cost at most \(T\) satisfies

$$
                       N(T)\sim\gamma_d T^{r/2}.                    \tag{5}
$$

To check (5), first keep only primes up to \(K\) in the cost. On each residue class modulo \(\prod_{p\le K}p\) the cost is a fixed multiple of the quadratic form. Counting lattice points in an expanding ellipsoid gives its volume times that class's density, with relative error tending to zero for fixed \(K\). Divisibility of all \(r\) coordinates has density \(p^{-r}\), independently at different primes in this finite product. Averaging the volume multiplier gives precisely the finite version of (2). The tail multiplier in the cost lies between \(\prod_{n>K}(1-n^{-2})\) and one, uniformly over vectors. Letting \(K\) increase proves (5), including for \(r=1\).

The sum of the \(k\) smallest costs is asymptotic to \(\frac{r}{r+2}\gamma_d^{-2/r}k^{1+2/r}\), by summing the asymptotic for the ordered terms from (5). Formula (4) lower-bounds the degree needed for any \(k\) pairs, and its equality case attains this leading term on the \(k\) cheapest vectors. Finally \(m\) clears precisely the points with \(W_a\mid m\). Each unsigned vector contributes two ordered pairs. Inverting the degree asymptotic proves (1).

## Explicit constant on the 1729 surface

Use the polynomial and the two sections from Ramanujan's identity,

$$
 \begin{split}
 d(t)&=63(3t^2-3t+1)(t^2+t+1)(t^2-3t+3),\\
 P&=(6t^2-4t+4,\,-3t^2-5t+5),\\
 Q_0&=(4t^2-4t+6,\,5t^2-5t-3).
 \end{split}
$$

Ono and Trebat-Leder proved that the rational rank is exactly two and these sections are independent. The degree form has value two on \(P,Q_0,P+Q_0\). The two displayed sections and \((6t^2-8t+6,-3t^2+11t-3)\) all lie on the cubic and on the line \(4x+y=21(t^2-t+1)\). The two coordinates of the third point are coprime polynomials since the first plus twice the second is \(14t\) and both have nonzero constant term. Interchanging its coordinates gives the sum. This gives the form \(2(x^2-xy+y^2)\) on the sublattice generated by the two sections. They generate the full group. The cover has six simple branch points and genus four by Riemann–Hurwitz, so a nonconstant map to \(E\) cannot have degree one. The squared minimum of the entire rank-two lattice is at least two. In a reduced planar basis each vector is at least \(\sqrt2\) long and the sine of the angle is at least \(\sqrt3/2\). The covolume is at least \(\sqrt3\), precisely the covolume already attained by \(P,Q_0\). [Ono and Trebat-Leder, Theorem 1.1 and §2](https://arxiv.org/pdf/1510.00735)

Substitution in (2) gives

$$
 C_d=2\sqrt{\frac{\pi}{\sqrt3}
             \prod_p\left(1+\frac1{p^2(p^2-1)}\right)}
       =2.8260731\ldots .
$$

For a numerical check, the product through 10,000 is \(1.10082313486950\ldots\), and the omitted log product is at most \(\sum_{n>10000}2/n^4< 2/(3\cdot10000^3)\).

## Integer specializations of the sections

Suppose now \(d\in\mathbb Z[t]\) has positive leading coefficient. For positive integers \(T,m\), write \(R_{\rm sec}(T,m)\) for the number of ordered positive integer pairs of cube sum \(d(T)m^3\) whose division by \(m\) is the specialization at \(T\) of a rational section. There is a constant \(\epsilon_d>0\) such that, for all sufficiently large \(T\),

$$
 R_{\rm sec}(T,m)\ll_d
 \left(1+\frac{\log m}{\log T}\right)^{r/(r+2)}
 \quad\text{if}\quad
 \log m\le(\log T)^{1+\epsilon_d}.                                  \tag{6}
$$

For the 1729 family the exponent \(1/2\) is sharp in this window. More precisely, if \(X=X(T)\to\infty\) and \(X\le(\log T)^{\epsilon_d}\), then

$$
 \frac{C_d}{3}-o(1)\ \le\
 \frac{\max_{\log m\le X\log T}R_{\rm sec}(T,m)}{\sqrt X}
 \ \le\ C_d+o(1).                                                    \tag{7}
$$

The constants and the window in (6) refer to one fixed polynomial family. The original integer question includes points on each specialized curve outside the subgroup obtained by specializing its sections.

**The height bound on the indices.** At \(t=T\), scale to the single curve \(E\) using \(z=\sqrt[3]{d(T)}\). The slope projection \(s:E\to\mathbb P^1,\ [X:Y:Z]\mapsto[X:Y]\) has \(s^*\mathcal O(1)\simeq\mathcal O_E(3O)\) because a hyperplane section is equivalent to three times the flex \(O\). Hence \(h(s(P))=3\widehat h_E(P)+O(1)\) uniformly on \(E(\overline{\mathbb Q})\). For a fixed section \(a\), the elementary height formula for a reduced rational function of one variable gives \(h(s(f_a(T)))=Q(a)\log T+O_a(1)\). Here and below \(f_a(T)\) uses the specified real cube root. The elementary formula follows by bounding numerator and denominator and using their resultant to bound the common integer factor. Apply this only to the basis vectors and their pair sums. Polarization of the canonical height then gives, for **all** coefficient vectors,

$$
 3\widehat h_E(f_a(T))=Q(a)\log T+O_d(\|a\|^2).                    \tag{8}
$$

In particular specialization is injective for all sufficiently large \(T\). For a vector counted at \((T,m)\), its slope is the ratio of two positive integers at most \(m d(T)^{1/3}\). Thus \(\|a\|^2\ll_d1+\log m/\log T\). [Canonical and projective heights, Silverman, Chapter VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

**A uniform lcm estimate under specialization.** There are constants \(K,C>0\) depending on the family such that for every \(B\ge2\), every nonempty set \(A\) of unsigned section indices of norm at most \(B\), and every integer \(T\) with \(\log T\ge K B^C\), the reduced positive integer denominators \(q_a(T)\) of both affine coordinates satisfy

$$
 \left|\log\operatorname{lcm}_{a\in A}q_a(T)
                 -(\deg L_A)\log T\right|\le K B^C.                 \tag{9}
$$

Here is a coefficient bound and proof to make the uniformity explicit. For an integral polynomial use its degree and the logarithm of the sum of the absolute values of its coefficients as size measures, assigning size zero to a zero polynomial. Each vector of norm at most \(B\) admits a projective triple of integral polynomials in which both measures are \(O_d(B^{C_1})\). To see this, use binary expansion of the coordinate vector, doubling the current point and adding one of a finite set of signed sums of basis points at each step. The elliptic group law and doubling are morphisms over \(\mathbb Q(t)\). They have homogeneous polynomial formulas on a fixed finite open cover of their projective source, after clearing the fixed denominators in \(t\). At a given pair use a chart on which the triple is defined. Substitution increases one plus the two size measures by at most a fixed factor per step, by submultiplicativity of the coefficient sum. There are \(O_d(\log(2+B))\) steps. Removing a common polynomial factor preserves a polynomial bound of this kind. For an integral factor \(g\) of \(F\), its coefficient sum is at most \(2^{\deg F}\|F\|_1\): apply multiplicativity of Mahler measure, \(1\le M(h)\le\|h\|_1\) for nonzero integral \(h\), and \(\|g\|_1\le2^{\deg g}M(g)\).

Normalize the resulting triple \((U_a,V_a,D_a)\) to have no common polynomial factor, and write \(W_a^0\) for the primitive integral polynomial associated to \(D_a\) with positive leading coefficient. The integer \(q_a(T)\) equals \(|D_a(T)|/\gcd(U_a(T),V_a(T),D_a(T))\). The log of this gcd is \(O_d(B^{C_2})\) uniformly in \(T\) away from poles. Indeed, for nonconstant \(D_a\) choose a small integer \(b\) such that \(U_a+bV_a\) does not vanish at any of its roots. Each root excludes at most one \(b\), and the nonzero integer resultant bounds the gcd. The determinant formula for the resultant gives the stated polynomial bound for its log. Constant \(D_a\) satisfy it directly. The log of the content of \(D_a\) has the same bound.

Take \(L\in\mathbb Z[t]\) primitive with positive leading coefficient associated to \(L_A\). It divides the product of the \(W_a^0\) in \(\mathbb Z[t]\). All degrees and log coefficient sums of \(L\) and \(C_a=L/W_a^0\) are \(O_d(B^{C_3})\), using the factor bound and \(|A|=O_d(B^r)\). Their coquotients satisfy \(\gcd_{a\in A}C_a=1\) in \(\mathbb Q[t]\). One again has \(\log\gcd_a|C_a(T)|=O_d(B^{C_4})\). For a nonconstant \(C_1\), enumerate the coquotients and choose \(v\le 1+|A|\deg C_1\) so that \(\sum_i v^{i-1}C_i\) and \(C_1\) have no common root. At each root of \(C_1\) at most \(|A|-1\) choices are forbidden. The log resultant is polynomial in \(B\). If \(C_1\) is constant it directly bounds the gcd. Since \(\operatorname{lcm}_a|W_a^0(T)|=|L(T)|/\gcd_a|C_a(T)|\), all modifications between this lcm and the lcm of \(q_a(T)\) cost \(O_d(B^C)\) in log, even summed over every vector. Finally \(\log|L(T)|=(\deg L)\log T+O_d(B^C)\) under the size condition in (9), by dominance of the leading coefficient. Enlarging \(K,C\) also excludes zeros of all the denominators used. This proves (9).

**Upper bound.** Use (8) on the positive points belonging to a common integer denominator \(m\). For a sufficiently small fixed \(\epsilon_d>0\), condition (6) gives \(K B^C=o(\log T)\) for their entire set of vectors. By (9), its polynomial clearing denominator has degree at most \(\log m/\log T+o(1)\). Applying (1) proves (6), and gives the upper constant in (7) when \(X\to\infty\).

**Lower bound in (7).** Fix \(0<\eta<1\). Take the cheapest \(k\) unsigned vectors from (4)–(5), with \(2k\sim C_d((1-\eta)X)^{1/2}\). Their lcm has degree \((1-\eta+o(1))X\); their norms are \(O_d(X^{1/4})\). Equation (9) clears all of their specializations by an integer \(m\) with \(\log m\le X\log T\). It remains to count which ones are positive. For the sextic above the two basis points on \(E(\mathbb R)\) have limits as \(T\to\infty\). At infinity \(Q_0\) is the point \((4,5)\) on \(F_{189}\) before scaling, or \((4/3,5/3)\) on \(F_7\). It is a nontorsion point: it is affine and \(F_7(\mathbb Q)\) is torsion-free. The real group of \(E\) is a circle, and the arc giving two positive summands has length one third in the period-one parameter. Its endpoints are the two real affine points of order three, and it avoids \(O\). [Silverman on \(F_7\)](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf)

The signed vectors below a cost cutoff are equidistributed in this real circle as \(X,T\to\infty\). For a detailed check, truncate the cost product to primes at most a fixed \(K_0\) as in (5). In each residue class modulo their product the vectors lie in an expanding ellipsoid. For each fixed nonzero Fourier mode, sum first in the coordinate of \(Q_0\). The geometric sum is \(O(1)\) per line uniformly as \(T\to\infty\), since the limiting angle is irrational, including after multiplication by the modulus and mode. The number of such lines is of smaller order than the ellipsoid volume. Removing the truncation changes only an annulus whose relative volume tends to zero as \(K_0\to\infty\), by the same comparison as in (5). Ties at a cutoff have size \(o(k)\), also by (5). Thus \(1/3+o(1)\) of the ordered pairs are positive. Taking \(\eta\) down to zero gives the lower constant in (7).

Equation (9) locates the obstacle to applying the polynomial result at a fixed integer parameter. Coprime polynomial denominators can acquire common prime divisors at specialization; their resultants control the extra gcd in (9). The bound grows with the section indices. Moreover, bounding the index vectors only applies to the subgroup of specialized sections. Both issues matter for the unrestricted integer maximum.

## Exact positive maximum for the specialized 1729 family

In the range of (7), there is a limit

$$
 \max_{\log m\le X\log T}R_{\rm sec}(T,m)
       \sim C^+\sqrt X,\qquad 1.5479<C^+<1.5778.                    \tag{10}
$$

The following formula works more generally at rank \(r\ge2\) if the basis angles on the scaled real Fermat curve converge as \(T\to\infty\) and at least one limiting angle is irrational. Write \(s=r/2\), \(I=(1/3,2/3)\subset\mathbb R/\mathbb Z\) and \(V=\operatorname{vol}\{Q\le1\}\). For \(u>0\) and an angle \(\theta\), put

$$
 F(u,\theta)=\max_D
     \left(\#\{j\in D:j\theta\bmod1\in I\}-u\sum_{j\in D}J_2(j)\right),
 \qquad
 K=\frac{V}{2\zeta(r)}
       \int_0^1\int_0^1 F(u,\theta)\,d\theta\,s u^{s-1}du .        \tag{11}
$$

Here \(D\) ranges over finite sets of positive integers containing the divisors of each member, including the empty set. The ordered positive maximum in the window of (6), for \(X\to\infty\) as in (7), is asymptotic to

$$
  2(s+1)s^{-s/(s+1)}K^{1/(s+1)}X^{s/(s+1)}.                       \tag{12}
$$

**Why each direction can be optimized separately.** On the primitive ray \(b\), the angle is \(\theta_b(T)\). A set \(D\) on that ray costs \(Q(b)\sum_{j\in D}J_2(j)\) and provides one unsigned positive point for each visit of \(j\theta_b(T)\) to \(I\). For an arbitrary collection actually realized at \(T\), include all divisors in each ray. This enlargement does not change the polynomial lcm outside the finitely many exceptional parameters in (4); at those parameters it changes the degree by at most \(O_d(1)\). By (8)–(9) the original degree is at most \(X+o(1)\). If the enlarged collection has \(N\) vectors, their ideal cost is at most \(X+O_d(N+1)\) by (4). Sorted costs from (5) give \(N\ll_d (1+X)^{s/(s+1)}\), so the cost is at most \(X+o(X)\). Conversely, collections of ideal cost less than \((1-\eta)X\), for fixed \(\eta>0\), have polynomial lcm degree at most this cost plus \(o(X)\). Each vector has norm \(O_d(\sqrt X)\), so (9) clears their specializations within \(X\log T\). This reduces the positive maximum to optimizing the total number of visits at a single ideal cost budget.

At price \(\lambda>0\) per unit of cost the maximum profit over all rays is

$$
 \Psi_T(\lambda)=\sum_{b\ \mathrm{primitive}/\{\pm1\}}
                    F(\lambda Q(b),\theta_b(T)).
$$

Each summand vanishes for \(\lambda Q(b)\ge1\). A maximizing \(D\) may be taken with \(j\le\sqrt{\zeta(2)/u}\) throughout, since a maximal element costing more than one is better deleted, and \(J_2(j)\ge j^2/\zeta(2)\). This gives \(F(u,\theta)\ll u^{-1/2}\). Its maximum is nonnegative, and \(K>0\) by taking \(D=\{1\}\) when \(\theta\in I\).

As \(T\to\infty\) and \(\lambda\downarrow0\),
\(\Psi_T(\lambda)\sim K\lambda^{-s}\). For \(u=\lambda Q(b)\ge\delta>0\) the function in (11) is bounded and piecewise continuous, with finitely many possible angular discontinuities. Lattice counting and the geometric-sum argument used for (7) give joint equidistribution of angle and scaled lattice position. Restricting to primitive vectors introduces the factor \(1/\zeta(r)\): apply Möbius inclusion-exclusion to the common divisor of the coordinates. On vectors of norm at most \(B\), divisors \(k>D_0\) contribute \(O_d(B^r\sum_{k>D_0}k^{-r})\), using that only \(k\ll_d B\) occur and omitting the zero vector. Fixed \(k\) retain angular equidistribution. The angular test is invariant under sign, supplying the factor \(1/2\). The remaining ellipsoid volume element for \(u\) is \(V s u^{s-1}du\). Finally the indices with \(u<\delta\) contribute \(O_d(\lambda^{-s}\delta^{s-1/2})\), by \(F\ll u^{-1/2}\) and summing over dyadic shells in \(Q(b)\). This is where \(r>1\) is used.

For any maximizing collection let \(L_T(\lambda)\) be its cost. Comparing \(\Psi_T\) at \((1-h)\lambda,\lambda,(1+h)\lambda\) bounds this cost by the two secant slopes of the convex profit function, with signs reversed. Use the joint asymptotic just proved and let \(h\downarrow0\). This gives \(L_T(\lambda)\sim sK\lambda^{-(s+1)}\), independently of how ties are resolved. Its unsigned count is \(\Psi_T(\lambda)+\lambda L_T(\lambda)\sim(s+1)K\lambda^{-s}\). Choosing price for budget \((1-\eta)X\) gives the lower bound in (12). The upper bound follows from the profit inequality \(\#\mathrm{visits}\le\Psi_T(\lambda)+\lambda(X+o(X))\) with \(\lambda=(sK/X)^{1/(s+1)}\). Letting \(\eta\downarrow0\) proves (12).

**Numerical enclosure.** For Ramanujan's family \(s=1,\ V=\pi/\sqrt3\), so \(C^+=4\sqrt{(\sqrt3/\pi)\,\Xi}\), where \(\Xi=\int_0^1\int_0^1 F(u,\theta)\,d\theta\,du\). Restricting \(D\) to \([1,26]\) gives \(\Xi_{26}\) between \(0.271648530818\) and \(0.271648532795\). The included verifier enumerates all 163,369 divisor-closed sets of indices and 237 angular intervals on a half-circle. For each possible visit count \(v\) it finds the least cost \(w\), and integrates the upper envelope of the lines \(v-uw\) exactly on each interval, with outward integer rounding after integration. The difference between the two integrals is at most

$$
 0\le\Xi-\Xi_{26}\le\sum_{j>26}\int_0^1\!\int_0^1
       (\mathbf1_I(j\theta)-uJ_2(j))_+\,d\theta\,du
      =\frac16\sum_{j>26}\frac1{J_2(j)}
      \le\frac{\zeta(2)}{6\cdot26}.
$$

Removing the indices above 26 preserves divisor closure, which justifies the first inequality for the tail. These bounds imply the interval in (10). [Exact finite verifier](../code/check_829_polynomial_arc.mjs)

For \(d(T)=c h^3,\ c\) cube-free, suppose \(c\ge T^\delta\) for a fixed \(\delta>0\). At every sufficiently large specialization of the 1729 family meeting this condition **and having rank two**, the specialized sections are the whole rational group. Thus (10) then counts every positive integer pair. At rank three one instead has the full-fiber upper bound \(O_{d,\delta}((1+X)^{3/5}\log(2+X))\), after shrinking the fixed window exponent \(\epsilon_d\) if necessary. The condition \(c\ge T^\delta\) holds on a set of density one for every \(\delta<6\). The frequency of an exact specialized rank is not part of these conclusions. [Saturation, estimates on each coset, and rank jumps](specialized-section-saturation.md)

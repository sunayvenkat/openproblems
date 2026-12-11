# Secant denominators and primitive sums of two cubes

Let \(N=dm^3\), with \(d>0\) cube-free. Let \(F_d:U^3+V^3=dW^3\), with the point at infinity as its identity. For a rational affine point \(P=(U/W,V/W)\), choose pairwise coprime \(U,V,W\in\mathbb Z\) with \(W>0\). Pairwise coprimality follows from cube-freeness and primitivity of the triple. The inverse \( -P\) interchanges \(U,V\). On \(E_d:Y^2-dY=X^3\) use the degree-three isogeny \(\phi(P)=(-UV/W^2,U^3/W^3)\). The reduced denominator of \(X(\phi P)\) is exactly \(W(P)^2\). [Fermat group law and torsion](https://arxiv.org/html/math/0703553)

## Distinct primitive representations modulo doubling

**Theorem.** Put \(G_m=\{O\}\cup\{P:m\mid W(P)\}\). The unordered positive primitive representations of \(N\) give distinct nonzero classes in \(G_m/2G_m\) when \(F_d(\mathbb Q)\) has positive rank \(r_d\). Consequently the number of ordered primitive representations is at most \(2(2^{r_d}-1)\), uniformly in \(m\).

For an integer representation \(x^3+y^3=dm^3\), the rational point \((x/m,y/m)\) has exact denominator \(m\) when \(\gcd(x,y)=1\). Conversely, an exact denominator \(m\) gives the primitive integer pair \((U,V)\). The group \(G_m\) is the intersection of the inverse images of the formal subgroups of the integral curve \(E_d\) at the prime powers dividing \(m\). It is a subgroup of rank at most \(r_d\) and is torsion-free at positive rank. [Formal subgroup filtration, Chapter IV §3](https://pub.math.leidenuniv.nl/~strengtc/mthesis.pdf)

For \(R=(U:V:W)\) distinct from a point of order two, the tangent formula gives

\[
 2R=(-V(2U^3+V^3):\, U(U^3+2V^3):\, W(U^3-V^3)).
\]

When a prime divides \(W\), the first two output coordinates are units there. When it divides \(U^3-V^3\), the first two coordinates are units except possibly at three. If \(3\mid U^3-V^3\), then \(U,V\) are congruent units modulo three, \(U^3\equiv V^3\bmod9\), and each numerator has valuation one. Therefore

\[
 W(2R)=W\,\frac{|U^3-V^3|}{\gcd(3,U^3-V^3)}
 \ge W(U^2+UV+V^2).
\]

For all real \(U,V\),

\[
 (U^2+UV+V^2)^3\ge\tfrac12(U^3+V^3)^2 .
\]

Indeed, for \(z=((U-V)/(U+V))^2\), the ratio on the left to \((U^3+V^3)^2\) is \((3+z)^3/[4(1+3z)^2]\). Its minimum \(1/2\) occurs at \(z=5\). In the application \(U+V>0\). This proves

\[
 W(2R)\ge 2^{-1/3}d^{2/3} W(R)^3. \tag{1}
\]

Take two different unordered primitive pairs \((a,b),(c,e)\). Their products differ, because for fixed \(ab\) the quantity \((a+b)^3-3ab(a+b)\) strictly increases with \(a+b\ge 2\sqrt{ab}\). On \(E_d\) the secant slope is

\[
 \frac{a^3-c^3}{m(ce-ab)} .
\]

The \(X\)-coordinate of the sum is the square of this slope minus the two \(X\)-coordinates, whose denominators divide \(m^2\). The analogous formula uses \(e^3\) in place of \(c^3\) for the difference. For \(P=(a/m,b/m)\), \(Q=(c/m,e/m)\), we get

\[
 W(P\pm Q)\le m|ab-ce|\le 2^{-2/3}d^{2/3}m^3 \tag{2}
\]

since \(ab,ce\le (N/2)^{2/3}\). The constants in (1) and (2) give a strict inequality against every double of an element of \(G_m\). This proves the distinctness of the classes. An exact-denominator point of \(G_m\) in its zero class would satisfy \(m\ge2^{-1/3}d^{2/3}m^3\), which requires \(N\le\sqrt2\). It cannot occur at positive rank. Each class represents at most the two ordered pairs interchanged by inversion. The primitive zero-coordinate cases have \(N=1\), and a primitive equal-coordinate case has \(N=2\).

## Sum-free signatures and a class-group consequence

For all sufficiently large \(N\), the indicated signatures form a sum-free subset of \(G_m/2G_m\). Thus the number of primitive ordered representations is at most \(2^{r_d}\) in this range. In the manuscript's canonical height normalization,

\[
 H(R)\ge\log W(R)+\tfrac13\log d-C,\qquad
 |H(P)-\tfrac13\log N|\le C
\]

for general affine \(R\) and positive exact-denominator-\(m\) points \(P\), with an absolute \(C\). If three distinct signatures of \(P,Q,T\) summed to zero, the four points \((P\pm Q\pm T)/2\) would lie in \(G_m\). Each is nonzero. A signed zero relation would place three distinct positive points on a line in the Fermat plane, because inversion interchanges positive coordinates. The positive arc is strictly concave and admits at most two distinct intersections with a line. Each half-sum therefore has height at least \(\tfrac13\log N-C\). Their four heights sum to \(H(P)+H(Q)+H(T)\le\log N+3C\), by the quadratic height identity. This is incompatible with \(N\) arbitrarily large. In a finite elementary 2-group a sum-free set and its translate by any one of its elements are disjoint, proving the factor-two saving.

There is also a uniform arithmetic majorant for the primitive count. Let \(\eta^3=d/2\), \(K=\mathbb Q(\eta)\), excluding the reducible case \(d=2\). The ordinary 2-descent on \((Y-d/2)^2=X^3+d^2/4\) maps the class of \(\phi(P)\) to

\[
 \beta(P)=\eta^2-UV/W^2\pmod{K^{\times2}} .
\]

The norm is \((U^3-V^3)^2/(4W^6)\). At every \(p\nmid6\) the valuation of \(\beta(P)\) at each prime over \(p\) is even. To check this, remove the square denominator \(W^2\). If \(p\mid dW\), \(\eta^2W^2-UV\) is a unit there. If \(p\nmid6dW\), the cubic polynomial for \(\eta^2\) has unit discriminant at \(p\). Divisibility of the element then selects at most one prime over \(p\), the degree-one prime given by the simple root \(\eta^2\equiv UV/W^2\). Its valuation is even by the norm formula.

Let \(S\) be the places over \(2,3\). The group of square classes of even valuation away from \(S\) has size \(|\mathcal O_{K,S}^\times/\mathcal O_{K,S}^{\times2}|\cdot|\mathrm{Cl}(\mathcal O_{K,S})[2]|\). The first factor is bounded absolutely, as the field has degree three and \(|S|\le6\). The second is at most \(|\mathrm{Cl}(K)[2]|\), since the localized class group is a quotient of the ordinary class group. The standard \(X-\theta\) descent has kernel \(2E_d(\mathbb Q)\), and an isogeny of odd degree preserves the quotient modulo two. Hence

\[
 R_{\mathrm{primitive}}(dm^3)\ll |\mathrm{Cl}(\mathbb Q(\sqrt[3]{d/2}))[2]|
\]

at positive rank, with an absolute constant. The relation between Mordell 2-descent and class groups of pure cubic fields is classical. A uniform polylogarithmic bound for this auxiliary class group has not been established here. [Eisenbeis, Frey and Ommerborn, *Computation of the 2-rank of pure cubic fields*](https://doi.org/10.1090/S0025-5718-1978-0480416-4) · [Nakano’s examples with 2-class rank at least six](https://doi.org/10.18910/4980)

The two quotients have different roles. With \(H=F_d(\mathbb Q)\), the secant argument proves injectivity into \(G_m/2G_m\). The map induced by inclusion \(G_m/2G_m\to H/2H\) has kernel \((G_m\cap2H)/2G_m\). Its composite with the global Kummer map can therefore identify primitive signatures. For example \(F_7\) has \(R=(2,-1)\) and \(2R=(5/3,4/3)\) by the tangent formula. This gives the positive primitive pair \(5^3+4^3=7\cdot3^3\). Its class in \(G_3/2G_3\) is nonzero, while its class in \(H/2H\), and hence the global Kummer class of its image under \(\phi\), is zero. The numerical class-group inequality follows because \(G_m\) is free of rank at most \(r_d\) and global descent bounds \(2^{r_d}=|H/2H|\). For \(m=1\) these two Mordell–Weil quotients coincide.

## A resultant across different denominator strata

For arbitrary rational affine \(P_i=(U_i/q_i,V_i/q_i)\) with \(P_1\ne\pm P_2\), the following divisibility holds:

\[
 W(P_1+P_2)W(P_1-P_2)
 \ \bigm|\ |U_1V_1q_2^2-U_2V_2q_1^2|. \tag{3}
\]

Set \(m=\operatorname{lcm}(q_1,q_2)\), \(g=\gcd(q_1,q_2)\), and scale to integer pairs \((a,b),(c,e)\) on \(F_{dm^3}\). On the resulting Weierstrass model, the reduced slope denominators for the two secants, which are also the square roots of the respective \(X\)-denominators, are

\[
 \frac{J}{\gcd(J,a^3-c^3)},\qquad
 \frac{J}{\gcd(J,a^3-e^3)},\qquad J=|ab-ce|.
\]

The identity \((a^3-c^3)(a^3-e^3)=(ce)^3-(ab)^3\) implies that their product divides \(J\). Scaling by \(m\) divides each sought denominator \(W_\pm\) by \(\gcd(W_\pm,m)\). At any prime where \(q_1,q_2\) have unequal valuations, the formal subgroup filtration puts either sum or difference at the smaller depth. At equal depths \(h\), both have depth at least \(h\). This gives \(\gcd(W_\pm,m)=g\) and proves (3). In particular, if two distinct positive points agree modulo \(2G_g\), applying (1) to both half-sums in (3) gives the necessary condition \(d^{1/3}g^3<q_1q_2\).

For the two unordered representations of \(1729\), the two secants have denominators \(3,26\), with \(3\cdot26=|1\cdot12-9\cdot10|=78\). For the primitive pairs \((517,2468),(709,2456),(1733,2152)\) on the cube-free twist \(15170835645\), the denominator pairs were \((13,35796),(613365,4),(183,10864)\). Their products equalled the three absolute product differences \(465348,2453460,1988112\). For the four primitive pairs \((92227,1216500),(136635,1216102),(341995,1207602),(600259,1165884)\) on \(1801049058342701083\), equality held in all six tests of (3). These examples check secants connecting genuine integral points.

For two primitive pairs on \(F_N\), the cofactor \(J/(B_+B_-)\) is exactly \(1\) or \(3\), where \(B_\pm\) are the two reduced slope denominators on \(E_N\). Indeed, put \(A=ab,D=ce\), \(F=a^3-c^3\), \(G=a^3-e^3\). For \(p\mid J\) with \(p\nmid A\), the identity \(FG=(D-A)(D^2+AD+A^2)\) gives \(v_p(F)+v_p(G)=v_p(J)\) unless \(p=3\). For \(p=3\) the sum is \(v_3(J)+1\), and the subtraction of the two truncated valuations contributes one extra factor of three exactly when both \(F,G\) are divisible by three. In that event both are divisible by nine, and \(a,b,c,e\) are all congruent units modulo three. When \(p\mid A,D\), each primitive pair has one unit and one nonunit coordinate, with \(p\nmid N\). At least one of \(F,G\) is a unit, and the other has valuation at least \(v_p(J)\). An example of cofactor three is \(149389=8^3+53^3=29^3+50^3\), for which \(J=1026\), \(B_+=114\) and \(B_-=3\).

## Kissing numbers and a moment uniform in the multiplier

Let \(H_0=(\log N)/3\). The exact projective height calculation gives

\[
 H(R)=\log W(R)+\tfrac13\log d+
 \tfrac12\log^+\!\left|X(\phi R)/d^{2/3}\right|+O(1)
\]

with an absolute error \(C\). Identify \(F_d(\mathbb R)\) with the fixed real circle \(F_1(\mathbb R)\) by scaling. On this circle the scaled \(X\)-coordinate has a pole at the identity. Divide the circle into an absolute number of small intervals so that, if distinct \(P,Q\) lie in one interval, the logarithmic term for \(P-Q\) exceeds \(2C\). Since \(P-Q\in G_m\), its height is at least \(H_0+C\), and both \(H(P)\) and \(H(Q)\) are at most \(H_0+C\). Consequently the squared distance between the associated height-lattice vectors is at least the greater of their two squared norms. Their normalized angle is at least \(60^\circ\). Writing \(K(r)\) for the kissing number, summing over intervals proves

\[
 \sup_{m\ge1}R_{\rm primitive}(dm^3)\ll K(r_d)\ll 2^{0.402r_d}
\]

for positive rank, with the finitely many rank-zero torsion exceptions absorbed separately. The last estimate uses the Kabatiansky–Levenshtein bound in high dimensions. Local repulsion and spherical codes are classical tools for bounding the number of integral points on elliptic curves. Here they apply to the entire exact-denominator stratum on each twist. [Cohn and Zhao, spherical code bound](https://arxiv.org/abs/1212.5966) · [Helfgott and Venkatesh, *Integral points on elliptic curves and 3-torsion in class groups*](https://doi.org/10.1090/S0894-0347-06-00515-7)

Set \(M(d)=\sup_{m\ge1}R_{\rm primitive}(dm^3)\). The class-group argument gives \(M(d)\ll|\mathrm{Cl}(K)[2]|^{0.402}\) for \(d\ne2\). Since \(2^{r_d}\le|\operatorname{Sel}_2(F_d)|\) and \(2.48\cdot0.402<1\), the average two-Selmer theorem of Alpöge, Bhargava and Shnidman implies

\[
 \sum_{\substack{d\le D\\d\ {\rm cube\text{-}free}}}M(d)^{2.48}\ll D .
\]

The nonnegative terms permit restriction from all twists to cube-free \(d\). The same moment bounds \(\sup_m R(dm^3)/\tau(m)\), because every representation reduces to a primitive pair in one stratum \(q\mid m\). [Alpöge, Bhargava and Shnidman, average two-Selmer theorem](https://arxiv.org/abs/2210.10730)

### How often can a cube-free part have two primitive pairs at any denominator?

Write \(B(d)=\sup_{q\ge1}P_d(q)\), counting unordered coprime positive pairs. Let \(\mathbb E_Y\) assign equal weight to the positive cube-free integers \(d\le Y\). Then

\[
 \limsup_{Y\to\infty}\mathbb E_Y B(d)<0.928018,\qquad
 \limsup_{Y\to\infty}\mathbb E_Y B(d)^2<1.582202 .
\]

Using the refined rank bounds through rank seven in the summation below improves these two upper bounds to \(0.926405\) and \(1.558897\). [Refined rank table](parity%20cubes%20and%20primitive%20sums.md#how-many-signatures-can-lie-in-a-small-binary-subspace)

The lower relative density of cube-free \(d\) for which \(P_d(q)\le1\) for **every** \(q\) is at least \(0.79875572\). For any fixed \(A>0\) the number of positive cube-free \(d\le Y\) for which **some** \(q\) has \(P_d(q)>(\log(2dq^3))^A\) is \(O_A(Y/(\log(2Y))^{2.48A})\).

To prove the assertions, let \(j(d)\) be Koymans and Smith's modified 3-Selmer rank for \(y^2=x^3-432d^2\). It bounds the rational rank \(r_d\). For all sufficiently large \(d\), the earlier sum-free bound gives \(B(d)\le g(j(d))\), where \(g(0)=0\) and \(g(j)=2^{j-1}\) for \(j\ge1\). Indeed \(dq^3\ge d\) for every \(q\), and large cube-free twists have trivial rational torsion by the uniform height bound. [Height calculation](geometry.md) · [Koymans and Smith, Definition 1.4, Theorem 1.5 and equation (1.1)](https://arxiv.org/html/2405.09311v1#S1)

The limiting relative frequencies of \(j(d)=j\) are

\[
 p_0=\tfrac12\prod_{k\ge0}(1-3^{-2k-1}),\qquad
 p_{j+1}=p_j\,3^{-j}/(1-3^{-j-1}).
\]

The published distribution is for all positive parameters. Each event \(j(d)=j\) is invariant under multiplying \(d\) by a cube. If its unrestricted counting function is \(A_j(Y)\), its cube-free counting function is \(\sum_{k\le Y^{1/3}}\mu(k)A_j(Y/k^3)\). Dominated convergence applies after division by \(Y\) since \(A_j(Y/k^3)/Y\le k^{-3}\). The cube-free count has density \(p_j/\zeta(3)\) among all integers. Taking \(j=0,1\) proves the asserted lower relative density \(p_0+p_1\).

The moment bound immediately above gives \(\sup_Y\mathbb E_Y B(d)^{2.48}<\infty\). Hence for \(0<s<2.48\), Hölder's inequality bounds the contribution to \(\mathbb E_Y B(d)^s\) from \(j(d)>J\) by a constant times \(\Pr_Y(j(d)>J)^{1-s/2.48}\). Its limiting upper bound tends to zero as \(J\to\infty\). On the finitely many other ranks take the limit term by term. This proves

\[
 \limsup_Y\mathbb E_Y B(d)^s\le \sum_{j\ge1}p_j\,2^{s(j-1)}.
\]

At \(s=1,2\) the sums are \(0.92801781\ldots\) and \(1.58220181\ldots\). For example, use the first 16 factors in \(p_0\), bounding the omitted product error by \(\sum_{k\ge16}3^{-2k-1}\). From \(j=8\) onward the ratio of successive summands is below \(0.00062\) at either exponent. Finally, for \(\sqrt Y<d\le Y\), an exceptional denominator implies \(B(d)>(\tfrac12\log Y)^A\). Markov's inequality at exponent \(2.48\), together with the \(O(\sqrt Y)\) smaller parameters, gives the quantitative exceptional-set estimate. [Alpöge, Bhargava and Shnidman, Theorem 1.4](https://arxiv.org/pdf/2210.10730#page=3)

## When colliding pairs come from a common elliptic sum or difference

Choose one orientation for every unordered positive pair so that its real-circle parameter \(t(P)\) lies between \(1/3\) and \(1/2\). The ends of the positive arc are the two axis flexes of order three, and the diagonal is the real point of order two. Choose a homomorphism \(\lambda:G_m\to\mathbb R\) lifting the circle parameter, by choosing a basis for the free group. Partition \(\lambda(P)\bmod2\) into an absolute number of sufficiently small intervals.

Take four distinct points \(P_1,\ldots,P_4\) in one interval whose classes sum to zero in \(G_m/2G_m\). The half of their total sum and the three balanced half-sums

\[
 A=(P_1+P_2+P_3+P_4)/2,\qquad
 B=(P_1+P_2-P_3-P_4)/2,\quad C,\quad D
\]

belong to \(G_m\), with \(C,D\) coming from the remaining pairings. The choice of interval places \(B,C,D\) close to the real identity, since the signed sums of their lifted parameters divided by two are close to integers. The actual sum of the four \(t(P_i)\) lies in \((4/3,2)\), so \(A\ne O\). The four heights sum to \(\sum_i H(P_i)\le 4(H_0+C)\), by orthogonality of the four sign patterns. If \(B,C,D\) were all nonzero, each would have \(H\ge H_0-C\) plus an arbitrarily large fixed real contribution, and \(H(A)\ge H_0-C\). Choosing the intervals small makes this impossible. Thus the four points satisfy a genuine balanced pair-sum relation in \(G_m\).

In particular, all pairs in one interval with a fixed nonzero sum modulo \(2G_m\) share either the same genuine sum or the same genuine difference up to sign. Distinct pairs in this collection are disjoint by the injectivity proved above. Write \(S_i=P_i+Q_i\) and \(D_i=\{\pm(P_i-Q_i)\}\). For each \(i\ne j\), the balanced pair-sum relation implies \(S_i=S_j\) or \(D_i=D_j\). If two \(S_i\) differ, they have a common \(D_i\), and any third pair must have that same difference.

No one interval can contain a three-dimensional affine subspace of signatures. To see this, choose a real linear functional injective on the finitely many points of interest. Suppose eight of them formed an affine \(\mathbb F_2^3\). Let \(h\) be the difference of the signatures of the real minimum and maximum. In each of the other three pairs separated by \(h\), their real images add to the sum of those two extremes, by the balanced relation and their order. After subtracting the common midpoint, the four pairs are \(\{\pm a_i\}\) for four distinct positive magnitudes. The selections of one element from each pair whose signatures sum to zero have a single fixed sign parity, giving eight selections. Every such selection would have a balanced real pair-sum relation, and hence would give a zero signed sum of the four \(a_i\). There is at most one zero sign pattern up to total reversal. Two different patterns would give signed zero sums on two complementary proper subsets, forcing an equal pair or a zero magnitude. The zero pattern has the same parity as the admissible selections since balanced sign patterns have two minus signs. The selection given by this zero pattern itself therefore must have a balanced pair-sum relation. Its total is zero, so this would require two magnitudes to agree. This contradiction excludes the affine subspace.

## Pair-sum relations modulo three and higher orders

Write \(S\subset G_m\) for the full set of positive points of exact reduced denominator \(m\), including both orders. It satisfies \(S=-S\). The real parameters of its elements lie in \((1/3,2/3)\). Consequently three elements of \(S\), allowing repetitions, cannot sum to the origin. The strict interval for the sum of their three parameters is \((1,2)\).

**Proposition.** There is an absolute \(N_0\) such that for \(N>N_0\), every relation \(P_1+P_2\equiv Q_1+Q_2\pmod{3G_m}\) in \(S\) is an equality in \(G_m\). In particular the projection to \(G_m/3G_m\) preserves the complete pair-sum multiplicity distribution. The target here is the full group quotient. The CRT character may have a larger kernel.

Put \(B=(\log N)/3\). The height formula above gives \(B-C\le H(x)\le B+C\) on \(S\) and \(H(x)\ge B-C\) on \(G_m\setminus\{O\}\), for one absolute \(C\). Set \((x_1,x_2,x_3,x_4)=(P_1,P_2,-Q_1,-Q_2)\). Write \(\sum x_i=3w\). The quadratic height identity gives

\[
\sum_{i=1}^4 H(w-x_i)=\sum_{i=1}^4H(x_i)-2H(w).
\]

If \(w\ne O\), the right side is at most \(2B+6C\). At \(B>9C\), three nonzero terms on the left would exceed this. Thus at least two of the \(x_i\) equal \(w\). Removing those two leaves two elements of \(S\) summing to \(w\), contradicting the real-parameter condition since \(-w\in S\). Hence \(w=O\). This is the specialization of Watson's quadratic identity to near-minimal height vectors. [Martinet, *Bases of minimal vectors in lattices, II*](https://jamartin.perso.math.cnrs.fr/Publications/arch2a.pdf)

For each \(h\ge2\) with \(B>(4h+1)C\), partition \((1/3,2/3)\) into \(O(h)\) intervals of length at most \(1/(100(h+2))\). On each piece, all actual \(h\)-term sum multiplicities are preserved by reduction modulo \(kG_m\) for some \(k\in\{h+1,h+2\}\). Indeed, if \(t_0\) is its midpoint, at least one of these choices has \(\|kt_0\|_{\mathbb R/\mathbb Z}\ge1/6\) since their difference has distance at least \(1/3\) from the integers. Let \(x_1,\ldots,x_{2h}\) be the signed terms of a balanced relation in the piece, and suppose \(\sum x_i=kw\). Then

\[
\sum_{i=1}^{2h}H(w-x_i)=\sum_iH(x_i)+(2h-2k)H(w).
\]

If \(w\ne O\), at least \(2k-2h\) terms equal \(w\). Otherwise the left side is at least \((4h-2k+1)(B-C)\) and the right side at most \((4h-2k)B+2kC\). Thus \(t(w)\) lies in the piece or in its negative. The distance of \(kt(w)\) to an integer then exceeds \(1/6-1/100\), whereas the balanced sum of parameters has distance at most \(1/100\). This proves the assertion.

For example, if \(E_h(S)\) counts equalities of two ordered \(h\)-sums and \(E_h(S)\le c_h|S|^h\), Cauchy–Schwarz on a largest piece gives \(|S|\ll h^2 c_h^{1/h}(h+2)^{r_d/h}\). An assumption at order two alone gives no such higher-order energy estimate in a torsion-free group. For example, for odd prime \(p\), the integers \(2pj+(j^2\bmod p)\), \(0\le j<p\), form a Sidon set of size \(p\) in \([0,2p^2)\). Equality of pair sums first determines the sum of the two indices, because the sum of two residues is less than \(2p\), and then their product modulo \(p\). Yet its \(h\)-fold sumset has at most \(2hp^2\) elements, so \(E_h\ge p^{2h-2}/(2h)\).

### A limit for fixed and slowly growing moments

Even imposing the minimum-height shell, the real arc, binary and ternary restrictions, and Sidon behavior at every order \(h=o(\log r)\) permits a superpolynomial number of points in an abstract rank-\(r\) lattice. In dimension \(r=2^j\), a Barnes–Wall lattice \(\Lambda\) has \(K=\prod_{i=1}^j(2^i+2)=\exp(\Theta((\log r)^2))\) shortest vectors. Choose a Haar-random homomorphism \(\tau:\Lambda\to\mathbb R/\mathbb Z\). Each nonzero vector maps to a uniform point, so for some injective \(\tau\) a fixed interval inside \((1/3,1/2)\) contains a constant fraction of these vectors. Injectivity holds almost surely by countability. [Nebe, *The second minimum of Barnes–Wall lattices*, Remark 3.4](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/BW.pdf)

Greedily retain a subset \(A\) in that interval with no nonzero integral relation having coefficient absolute values summing to at most \(2h\). With \(k\) vectors selected, a forbidden new vector \(v\) satisfies \(av=w\) for some \(1\le|a|\le2h\) and some sum \(w\) of at most \(2h-1\) signed old vectors. Torsion-freeness leaves at most \(4h(2k+1)^{2h-1}\) forbidden candidates. For \(2\le h=o(\log r)\), this permits \(|A|\ge\exp(c(\log r)^2/h)\), which exceeds every fixed power of \(r\). Put \(S=\pm A\). Any equality of two \(i\)-sums for \(i\le h\) must pair off its \(2i\) signed terms, so \(E_i(S)\le (2i-1)!!\,|S|^i\).

Different shortest vectors up to sign give different classes modulo \(2\Lambda\), by the parallelogram identity for their half-sum and half-difference. If three members of \(S\) sum to \(3w\) with \(w\ne0\), equality in the triangle inequality for shortest vectors forces all three to equal \(w\). A sum equal to zero is excluded by the real arc. Thus the lattice also satisfies the ternary cap and the pair- and higher-sum projection properties proved above. This construction models the minimum-height and group constraints. The Fermat coordinate and denominator identities put extra conditions on actual points.

Conversely, those group constraints alone permit a nontrivial pair-sum collision. In \(D_r=\{x\in\mathbb Z^r:\sum x_i\in2\mathbb Z\}\), the vectors \(e_i+e_j\), \(i<j\), are shortest. Put their parameters in a short interval inside \((1/3,1/2)\) by mapping each \(e_i\) close to the same real number and choosing rationally independent perturbations together with \(1\). The sum \((e_1+e_2)+(e_3+e_4)\) equals \((e_1+e_3)+(e_2+e_4)\).

## When can an elliptic sum have two different primitive chords?

Work on the scaled curve \(F_N:x^3+y^3=N\), where each member of \(S\) is an integral point \((a,b)\). Write \(H_N=N^{1/3}\). For an unordered pair of points, including a tangent pair, suppose their sum is nonzero, and write its negative as \((u/D,v/D)\) with \(D>0\) in reduced coordinates. These coordinates satisfy \(\gcd(u,v)=1\). Indeed the same rational point on the cube-free twist is \((U/W,V/W)\in G_m\), with \(U,V,W\) pairwise coprime. Scaling gives \(u=U,v=V,D=W/m\).

**Proposition.** If \(\{(a,b),(c,e)\}\) is one such unordered pair, its product vector \((A,B')=(ac,be)\) satisfies

\[
uA+vB'=ND. \tag{4}
\]

For a chord or tangent \(\alpha x+\beta y=\gamma\) through positive points, take \(\alpha,\beta>0\). The case \(\alpha=\beta\) passes through the origin at infinity and gives sum zero. For all other slopes, Vieta's formulas for the three intersections, with multiplicity, give the products of their \(x\)- and \(y\)-coordinates as \((N\beta^3-\gamma^3)/(\beta^3-\alpha^3)\) and \((\gamma^3-N\alpha^3)/(\beta^3-\alpha^3)\), respectively. They sum to \(N\), proving (4).

Different decompositions have different product vectors. In fact

\[
a^3+c^3=(N^2+A^3-(B')^3)/N,\qquad a^3c^3=A^3,
\]

so the vector recovers the unordered pair of first coordinates. All the vectors for one sum belong to the integral line (4), with primitive direction \((v,-u)\). Therefore their nonzero determinants are integer multiples of \(ND\). The CRT character already gives the factor \(N\) since its value on a chord sum is the residue of \(ac/(be)\). Equation (4) gives the additional denominator factor and the exact step in the product vector. [CRT character and primitivity](crt-lifts.md)

Every coordinate of a product vector is strictly between zero and \(H_N^2\). Order the vectors along the line. The determinant of the two extreme vectors is the sum of the consecutive determinants in this ordering, all of which have the same sign. It follows that the number of decompositions of a given nonzero sum is strictly less than \(1+H_N/D\). In particular \(D\ge H_N\) implies uniqueness on the whole positive set. The identity has the evident inverse-pair decompositions.

If \(P_1+P_2=P_3+P_4\ne O\) with different unordered pairs, the three nonzero points \(P_1+P_2,\ P_1-P_3,\ P_1-P_4\) have scaled Fermat denominators all dividing the same positive integer

\[
L=|a_1a_2b_3b_4-a_3a_4b_1b_2|/N < H_N.
\]

Indeed \(P_1-P_3=P_4-P_2\) and \(P_1-P_4=P_3-P_2\), and negation interchanges a point's two coordinates. Both product determinants after this interchange are the same determinant up to sign. Distinct decompositions have disjoint endpoints by cancellation. A reflected relation cannot give identical unordered pairs unless an endpoint is shared or \(P_1+P_2=O\).

**Local uniqueness.** Consider points with \(0<a\le b\) whose first coordinates lie in an interval of length \(U\). A nonzero sum with reduced denominator \(D\) has at most \(1+O(U^2/(H_ND))\) decompositions on this piece. Hence there is an absolute \(c>0\) such that every such interval of length \(cN^{1/6}\) is Sidon under elliptic addition. For the interval of length \(U\) ending at the diagonal \(a=2^{-1/3}H_N\), the stronger bound is \(1+O(U^3/(H_N^2D))\), giving a Sidon window of length \(cN^{2/9}\).

To prove these estimates, put \(x=a/H_N\), \(y=(1-x^3)^{1/3}\), and use a real group parameter \(t\) on the oriented arc with \(dt\) a fixed positive multiple of \(dx/y^2\). Thus \(t\)-width is \(O(U/H_N)\), and \(v(t)=x/y\) has bounded first and second derivatives up to both endpoints. All chords of a fixed sum have the same real midpoint \(t_*\), since sums of the representatives in \([1/3,1/2]\) have no wrap ambiguity. Their ratios \(A/B'\) are values of \(g(z)=v(t_*+z)v(t_*-z)\). Since \(g'(0)=0\) and its second derivative is uniformly bounded, these ratios occupy an interval of length \(O((U/H_N)^2)\). Distinct ratios are separated by at least \(ND/H_N^4=D/H_N\) by (4). For the diagonal estimate, restrict first to a fixed small neighborhood of the diagonal, where \(v\) is bounded away from zero. There \((\log v)'\) is a fixed positive multiple of \(1/(xy)\), whose derivative vanishes at \(x=y\). Hence \((\log v)''=O(U/H_N)\) on an interval abutting the diagonal, so the variation of \(\log g\), and of \(g\), is \(O((U/H_N)^3)\). For larger \(U/H_N\) the quadratic bound implies the same big-O estimate after changing its absolute constant.

Exact integer evaluations verified (4), the curve equation and \(\gcd(u,v)=1\) on all 68 nonzero unordered chord and tangent pairs obtained from the displayed integral solutions for \(N=513,1729,149389,15170835645,1801049058342701083\), including swaps and 24 tangents. Every nonzero elliptic sum in each tested set had one unordered decomposition. For instance the chord through \((1,12),(9,10)\) at \(N=1729\) gives \((u,v,D)=(-37,46,3)\) and \(-37\cdot9+46\cdot120=3\cdot1729\). The test provides no general global Sidon conclusion for \(D<N^{1/3}\). [Wilson's primitive three-way example](https://cs.uwaterloo.ca/journals/JIS/wilson10.html) · [Gascoigne's four-way example](https://oeis.org/A080642)

The four displayed points at \(N=1801049058342701083\) are independent. In their displayed order, their four CRT exponent vectors at \(p=7,31,43,163\), using the generators \(2,5,6,58\) respectively, give the matrix with rows indexed by primes

\[
\begin{pmatrix}0&1&0&1\\0&-1&0&1\\1&0&-1&1\\0&0&1&1\end{pmatrix}.
\]

The determinant is \(-2\). Thus a relation has all its coefficients divisible by three. Division gives another relation since the curve has no rational nonidentity three-torsion, proving independence by infinite descent.

## Prescribed chord directions and the genus of their common cover

**Theorem.** Fix \(h\) distinct positive rational numbers \(\lambda_i\ne1\). The geometric curve parametrizing a projective third point \([X:Y]\) and the ordered residual intersections in each of the \(h\) directions \((1,-\lambda_i)\) is geometrically connected. Its smooth projective model has genus

\[
g_h=1+2^{h-1}(h-2).
\]

In particular two prescribed directions always give genus one. Three prescribed directions give genus five. They can occur together for primitive pairs on only finitely many positive integers \(N\), even allowing arbitrary rank. Equivalently, given a finite list of directions, for all sufficiently large \(N\) every nonzero elliptic sum uses at most two directions from that list. The finiteness concerns variation of \(N\) for a fixed triple of slopes.

**Proof.** Normalize the affine third point to a coprime integer pair \((X,Y)\) by scaling the Fermat cubic. Write \(\lambda=t/s\) in lowest terms with \(s,t>0\) and \(F=s^3-t^3\). The two residual intersections have coordinates \((X+sz,Y-tz)\), where

\[
Fz^2+3(Xs^2+Yt^2)z+3(X^2s-Y^2t)=0. \tag{5}
\]

Thus the required double cover has equation \(Z^2=Q_{s,t}(X,Y)\), where

\[
Q_{s,t}=9(Xs^2+Yt^2)^2-12F(X^2s-Y^2t)
=3s^4\big((4\lambda^3-1)X^2+6\lambda^2XY+\lambda(4-\lambda^3)Y^2\big).
\]

The discriminant of the quadratic inside the parentheses is \(16\lambda(1-\lambda^3)^2\), so it has two simple branch points. The ratio of its \(X^2\) and \(XY\) coefficients, \((4\lambda^3-1)/(6\lambda^2)\), is strictly increasing for \(\lambda>0\). Hence different directions yield nonproportional binary quadratics. A common branch point would then be rational, since a common irrational root of two rational binary quadratics forces proportionality. At \(X=-Y\ne0\) the discriminant is \(-3(s-t)^4Y^2<0\). Every remaining rational branch point would give two distinct rational tangent points on the smooth cubic \(F_{X^3+Y^3}\), each with double equal to the negative of the same affine point \((X,Y)\). Their difference would be nonzero rational two-torsion. Inversion swaps coordinates, so such a point requires \(X^3+Y^3=2c^3\) for rational \(c\ne0\). The classical theorem on three rational cubes in arithmetic progression gives \(F_2(\mathbb Q)=\{O,(1,1)\}\). On its rational scalings every rational double is the origin, contradicting the prescribed affine value. This proves pairwise disjointness of all branch loci. [González-Jiménez, *Three cubes in arithmetic progression over quadratic fields*](https://matematicas.uam.es/~enrique.gonzalez.jimenez/research/papers/11_Gonzalez-Jimenez%20-%20Three%20cubes%20in%20arithmetic%20progression%20over%20quadratic%20fields.pdf) · [Fujita and Nara, Remark 1.9](https://doi.org/10.4064/aa168-1-1)

Over the algebraic closure the \(h\) quadratic square classes are independent, by taking the valuation at a branch point unique to each one. The degree of the joint cover of \(\mathbb P^1\) is \(2^h\), with ramification index two at each of the \(2h\) branch values and no other ramification. Riemann–Hurwitz gives \(2g_h-2=2^h(h-2)\). For \(h\ge3\), Faltings's theorem leaves finitely many rational ratios \([X:Y]\). For each ratio, the coprime choice \((X,Y)\) is unique up to sign, and (5) determines all the residual points. Scaling a nonzero rational point to a primitive integer pair determines the positive scaling factor uniquely whenever such a scaling exists. Hence only finitely many primitive \(N\) arise. [Faltings, *Finiteness theorems for abelian varieties*, Theorem 7](https://pazuki.perso.math.cnrs.fr/index_fichiers/Faltings83b.pdf)

**Local tests for two directions.** Suppose the residual points in (5) are rational. On the normalized cubic they are integral exactly when

\[
\frac{|F|}{\gcd(|F|,3)}\ \bigm|\ Xs^2+Yt^2. \tag{6}
\]

Indeed their parameter sum gives the necessity. For sufficiency write \(f=|F|/\gcd(|F|,3)\). Both \(s,t\) are units modulo \(f\) and \(s^3\equiv t^3\pmod f\), so (6) implies \(X^2s\equiv Y^2t\pmod f\) as well. The two roots of (5) have integral sum and product. Since they are rational, they are integers. Conversely an integral endpoint gives an integral parameter because \(s,t\) are coprime.

Whenever an integral endpoint has both coordinates divisible by a prime \(p\), reduction of its line equation shows \((X,Y)\equiv-z(s,-t)\pmod p\) with \(z\) a unit. Reduction of the cubic equation forces \(p\mid F\). Thus endpoint primitivity is automatic away from the primes dividing \(F\). To obtain four primitive points from two directions with the same scale, all four normalized endpoints must be integral with the same positive coordinate gcd \(D\). This criterion is necessary because the actual common third point has the form \((X/D,Y/D)\) with coprime numerators, as proved above, and sufficient by division. The constant \(D\) divides \(|s_1t_2-s_2t_1|\). Indeed it divides both line intercepts \(t_iX+s_iY\), and \(X,Y\) are coprime. This reduces primitivity to finitely many congruence tests depending only on the directions.

Consequently a smooth rational point on the two-direction curve satisfying these finite local tests and the positive real inequalities gives infinitely many such configurations if the genus-one curve has positive rank. The same conclusion holds if only the finite tests hold at the rational point and some nonempty positive open arc lies in its real connected component. To see this, choose a nontorsion rational point on the Jacobian, and pass to a multiple in the identity component at infinity and in sufficiently small subgroups at each of the finitely many relevant primes. Translates of its multiples stay in the required finite neighborhoods and are dense in the real component. Removing the finitely many tangent or coincident configurations leaves infinitely many projective configurations, hence infinitely many \(N\), since a fixed Fermat cubic has finitely many integral points. This implication requires a rational point satisfying the simultaneous finite tests and an appropriate real component.

**A fixed cube-free core.** Prescribing the cube-free core \(d\) adds the degree-three cover \(dZ^3=X^3+Y^3\). For \(\zeta^3=1\), the quadratic in parentheses above at \((X,Y)=(-\zeta,1)\) has value \(-\zeta^2(1-\lambda\zeta)^4\ne0\). Thus the three cubic branch directions avoid all quadratic branch loci. On the \(h\)-direction cover each of them has \(2^h\) geometric inverse images. Taking the cubic root is totally ramified at all these points, unramified elsewhere since the pole order on the affine chart is a multiple of three, and geometrically connected by the simple zero valuations. Riemann–Hurwitz gives the genus \(1+3h2^{h-1}\). In particular, on **each fixed twist**, a single prescribed rational direction other than zero, infinity or slope \(-1\) occurs in only finitely many rational chords for the positive directions treated here. The relevant genus for one direction is four.

### An infinite family of primitive mixed-sign parallelograms

The fully signed version of primitive elliptic Sidon uniqueness already fails on a cube-free integer. Put

\[
N=1\,299\,047\,398\,831=7\cdot13^2\cdot31\cdot73\cdot631\cdot769.
\]

The following four coprime pairs have cube sum \(N\). The two rows of each column form a chord.

| Positive chord | Mixed-sign chord |
| --- | --- |
| \((10455,5386)\) | \((-248712,248719)\) |
| \((1434,10903)\) | \((26511,-25880)\) |

Both lines pass through \((-17184051/592,17483059/592)\), which satisfies the same cubic equation. Their residual endpoint pairs therefore have the same nonzero elliptic sum. Their positive direction parameters are \(1839/3007\) and \(7041/7057\). On the normalized two-direction cover the two discriminant square roots at \((X,Y)=(-17184051,17483059)\) are \(37242877396224\) and \(55065902151936\). Their independent sign choices yield four distinct rational points.

This particular genus-one curve has positive rank. At \(p=5\), the coefficient triples of its two binary quadratics in \(X^2,XY,Y^2\) order are \((3,2,1)\) and \((1,2,3)\). At \(p=53\) they are \((3,48,50)\) and \((40,5,40)\). In each field both forms have distinct geometric roots and are coprime, so the joint cover has good reduction. Directly summing \((1+\chi(Q_1))(1+\chi(Q_2))\) over \([X:Y]\in\mathbb P^1(\mathbb F_p)\), with the quadratic character zero at zero, gives respectively \(4\) and \(54\) points. Taking one rational point as origin, the reduction theorem on prime-to-\(p\) torsion puts the rational torsion order at most \(\gcd(4,54)=2\). The residue characteristics themselves are excluded by the count at the other prime. The four rational points force positive rank. [Silverman, Chapter VII, Proposition 3.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

By the finite local tests, a neighborhood of this rational point preserves the normalized common endpoint gcd \(592\). A real neighborhood preserves both positive endpoints on the first chord and both mixed signs on the second. The preceding density argument now gives infinitely many integers with such a genuine primitive parallelogram. Infinitely many distinct cube-free cores occur, by the genus-thirteen finiteness result for a fixed core and two directions. The single displayed \(N\) is cube-free. The deformation proves no cube-freeness assertion for its other members.

The integer example was found by exhausting signed primitive representations for \(1\le N\le3\cdot10^{12}\). Write \(s=a+b>0\) and \(k=b-a\ge0\). Then \(4N=s(s^2+3k^2)\) and \(k\equiv s\pmod 2\). This gives finite loops over \(s\le(4N_{\max})^{1/3}\) and \(k\) with \(k^2\le(4N_{\max}/s-s^2)/3\). Retain \(\gcd((s-k)/2,(s+k)/2)=1\). Among 166,989,517 unordered primitive representations, 1,741 integers had precisely three and 18 had precisely four unordered representations. None had more. On these 1,759 integers all chord and tangent sums were compared exactly, including both coordinate orders. The displayed parallelogram and its five reflected or regrouped forms were the only repeated nonzero sums in that search. It supplies two fully positive endpoints, and no wholly positive repeated sum was found.

### Infinitely many genuine parallelograms with four positive coprime pairs

**Theorem.** For all sufficiently large \(B\), at least \(c(\log B)^{3/2}\) distinct positive integers \(N\le B\) have four different unordered representations as sums of two positive coprime cubes and a fifth by two coprime mixed-sign cubes. A second pencil gives at least \(c'(\log B)^3\) integers with the four positive primitive pairs. In both pencils the positive pairs can be oriented so that \(P_1+P_2=P_3+P_4\ne O\), and their subgroup has rank exactly three. The argument here first produces a cyclic subfamily and its recurrence estimate. The sharper counts use the full three- and six-dimensional subgroups certified separately. [Gcd-height count and both certificates](counting%20the%20four-pair%20parameters.md) · [Quantitative count of cube-free parts](cube-free%20parts%20of%20the%20four-pair%20family.md)

The following numerical representations were published by Uwe Hollerbach, who credited Christian Boyer with the extra mixed-sign representation in a note dated April 5, 2008. Their collinearities give a parameter curve with infinitely many rational points. Put

\[
N_0=2\,724\,248\,230\,569\,896\,697\,541
=7\cdot19\cdot61\cdot73\cdot109\cdot139\cdot409\cdot547\cdot661\cdot2053 .
\]

| First chord | Second chord |
| --- | --- |
| \(P_1=(10230894,11824693)\) | \(P_3=(3515718,13891669)\) |
| \(P_2=(8518752,12818077)\) | \(P_4=(13039368,7975069)\) |

The four coordinate gcds are one. Both lines meet the same cubic again at the primitive integral point \(R=(-41039550,41571781)\). Direct substitution gives their equations \(756x+1303y=23142130843\) and \(228x+367y=5899826227\). Thus \(P_1+P_2=P_3+P_4=-R\), and all four unordered positive pairs are different. The seed \(N_0\) is square-free. [Hollerbach, *Taxi, Taxi!*, including Boyer’s additional representation](https://oeis.org/A003825/a003825.html)

Take \(C\) to be the joint cover in the directions \((s_1,t_1)=(1303,756)\), \((s_2,t_2)=(367,228)\). At the displayed \(R\) its two discriminant square roots are \(2339135379054\) and \(975162360450\). Changing the two signs independently gives four rational points. The two pairs of binary quadratic forms, listed by coefficients of \(X^2,XY,Y^2\), reduce to \((3,2,1),(0,3,0)\) modulo five and to \((10,18,19),(1,3,22)\) modulo 23. At both primes the two forms are separable with disjoint geometric zeros, so the degree-four cover has good reduction. Summing the product of the two square-root counts over \(\mathbb P^1\), including infinity, gives \(\#C(\mathbb F_5)=6\) and \(\#C(\mathbb F_{23})=16\). Taking a rational point as origin, reduction on prime-to-residue-characteristic torsion bounds the rational torsion order by \(\gcd(6,16)=2\). The count at the other prime excludes each of the residue characteristics. The four rational points therefore give positive rank. [Silverman, Chapter VII, Proposition 3.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

The normalized common point has \(D=1\) at the seed. By (6) and the endpoint gcd argument, sufficiently small neighborhoods at the fixed primes dividing \((s_1^3-t_1^3)(s_2^3-t_2^3)\) guarantee all four endpoints are integral and primitive after normalizing \((X,Y)\) to coprime integers. These tests concern the projective tuple over \(\mathbb Z_p\), and so are unchanged by scaling its primitive coordinates by a \(p\)-adic unit. In a sufficiently small real interval around the seed there is a unique choice of the primitive sign with \(Y>0\). The four endpoints stay positive, distinct up to swaps, and the common point stays mixed. These are open inequalities. Choose a nontorsion \(T\in C(\mathbb Q)\), then replace it by a multiple inside the identity component at infinity and inside small open subgroups at the finitely many selected primes. With \(A\) the seed, every \(A+jT\) passes the finite tests. The sequence is equidistributed on the real component of \(A\), hence a positive proportion of positive indices hit the interval. The genus-thirteen finiteness theorem above gives infinitely many distinct cube-free parts. It does not supply square-freeness of the resulting integers.

For the counting bound take a smaller open interval with compact closure on which \(X^3+Y^3\asymp H^3\), where \(H=\max(|X|,|Y|)\). Write \(\pi:C\to\mathbb P^1\) for \([X:Y]\). The class of the degree-four divisor \(\pi^*(\infty)\) is \(3(O)+(V)\) for a fixed \(V\in C(\mathbb Q)\), by the genus-one identification with \(\operatorname{Pic}^1(C)\). Functoriality and additivity of Weil heights give

\[
h(\pi(A+jT))=3\widehat h(A+jT)+\widehat h(A+jT-V)+O(1).
\]

The right side is a quadratic polynomial in \(j\) with leading coefficient \(4\widehat h(T)>0\), up to bounded error. For hitting indices the logarithm of the resulting integer is \(3h(\pi(A+jT))+O(1)\). In particular all sufficiently large hitting indices produce strictly increasing integers. A positive proportion of the indices up to a sufficiently small constant times \(\sqrt{\log B}\) therefore yield distinct examples at most \(B\). The return times of the irrational rotation to a fixed open subinterval also have bounded gaps. Indeed, inverse translates of the subinterval cover the circle, and compactness gives a finite subcover. The quadratic growth formula then shows that every sufficiently large interval \([B,B\exp(c'\sqrt{\log B})]\) contains one of these examples, for a fixed \(c'>0\). [Silverman, Chapters III and VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

The displayed elliptic relation gives rank at most three for the subgroup generated by the four positive points. The [projective cap from the cubic-root character](crt-lifts.md) gives rank at least three, since the image of a subgroup of rank at most two contains at most two unsigned positive primitive pairs. This verifies the claim on every good parameter. At the numerical seed, take generators \(2,7,13\) of the cube roots modulo \(7,19,61\). The character digits of \(P_1,P_2,P_3\), with primes indexing rows, are \((1,2,2),(2,0,2),(0,1,0)\). This matrix has determinant \(2\) modulo three. The positive points thus attain the projective-plane cap bound of four in a rank-three subgroup, with a repeated nonzero pair sum.

In §2 of a 2004 paper, Michelle Bloms and her coauthors estimate the number of coprime positive pairs over every right-hand side \(1\le D\le X\). Independence then leads them to predict that only finitely many \(D\) have four such representations. They raise doubts about independence in §4. The theorem gives a quantitative counterexample to that prediction. Unbounded numbers of primitive positive pairs, or a polylogarithmic bound for all representations of every integer, are separate questions. [Bloms et al., *Integer Points on Cubic Twists of Elliptic Curves*, pp. 515–518](https://www.pme-math.org/journal/issues/PMEJ.Vol.11.No10.pdf#page=3)

**A second explicit member.** On \(C\), choose the seed lift with the two positive discriminant roots as origin. Let \(G\) be the lift obtained by changing the sign of the first square root. The point \(2G\) gives the coprime normalized third point

\[
\begin{aligned}
X&=-9524666759060982104751204927373678696953828168744415327001550,\\
Y&=\phantom{-}9661198775685992533055619482447300449945852278565569909028921 .
\end{aligned}
\]

The two positive discriminant roots at these integers are respectively

\[
1710482579605144009810599204563552457404319713735418758306097753186,\qquad
259887025338680034177353104883661107946172560029822628654299149650 .
\]

Inserting each sign into \(z=[-3(Xs^2+Yt^2)\pm\sqrt{Q_{s,t}(X,Y)}]/[2(s^3-t^3)]\) gives an integer. Direct substitution verifies that all four \((X+sz,Y-tz)\) have positive coordinates and gcd one, their coordinate sums are distinct, and all satisfy the same cubic equation. The integer \(N=X^3+Y^3\) has 182 decimal digits and \(v_7(N)=3\). The first example is square-free, while this second example exhibits primitive representations with a cube factor in \(N\). The parameter \(2G\) was obtained by the hyperplane group law on an elliptic normal quartic. In group coordinates with origin \(O\), let \(h\) be the point corresponding to the hyperplane divisor class minus \(4(O)\). A plane through \(P,Q,R\), taking tangent multiplicities where needed, has fourth point \(h-P-Q-R\). Apply this with \((G,G,O)\) and then with its fourth point and two copies of \(O\). The displayed coordinate and square-root checks verify the example on their own.

The cube-free core in this example is square-free. Dividing \(N\) by \(7^3\) gives the product of the following 25 distinct primes, in increasing order.

~~~~text
67 73 97 109 139 223 277 409 547 661 937 223921 27119107 41669689
42609139 409078141 629329297 3277506577 4305112621 30276695461
83469391261 645720988039 27120622807672189 2901287212014722353
355179765869692351669
~~~~

Exact multiplication verified this factorization. Each factor was proved prime recursively by factoring its predecessor \(p-1\) and finding a witness \(g\) with \(g^{p-1}\equiv1\bmod p\) and \(\gcd(g^{(p-1)/q}-1,p)=1\) for every prime \(q\mid p-1\). The recursion ended in trial division for primes below 1000.

### A direction invariant and the obstruction to positive deformation

Put \(\zeta=e^{2\pi i/3}\) and \(w(a,b)=-\zeta(a+\zeta b)=(a+b+i\sqrt3(b-a))/2\). The Fermat equation becomes \(w\bar w(w+\bar w)=N\), and negation is complex conjugation. Write a line of angle \(\theta\) in these complex coordinates as \(\bar w=\kappa w+c\), with \(\kappa=e^{-2i\theta}\). For a chord of nonzero sum, \(\kappa\ne-1\). Vieta gives \(\prod w_i=N/[\kappa(1+\kappa)]\) over its three intersection points, including a tangent with multiplicity. Taking the ratio with the complex conjugate gives \(\sum_i\arg w_i\equiv3\theta\pmod\pi\).

For equal sums \(P_1+P_2=P_3+P_4\ne O\), define

\[
\Gamma=\operatorname{dist}\!\left(\theta_1-\theta_2,(\pi/3)\mathbb Z\right).
\]

Three times \(\Gamma\) is the distance of \(\arg w(P_1)+\arg w(P_2)-\arg w(P_3)-\arg w(P_4)\) from \(\pi\mathbb Z\). This value is unchanged by regrouping the relation into either pair of equal differences, since negation interchanges coordinates. It is also unchanged during a deformation preserving the two chord directions, since it depends only on those directions. Thus any sequence of these two operations preserves \(\Gamma\).

Every wholly positive, nontrivial parallelogram satisfies \(0<\Gamma<0.114779\) radians. For each chord through a common mixed third point, swap the coordinates globally if necessary so this point has the form \((-r,1)\) up to positive scale, \(0<r<1\). Its positive chord directions have \(0<\lambda<1\). Indeed the curve in this scale has radius \(h=(1-r^3)^{1/3}\), and the line \(\lambda x+y=1-\lambda r\) must exceed the endpoint values \(h,\lambda h\) on the closed positive arc. For \(\lambda\ge1\), \(1-\lambda r\le1-r<h\). The other inequality comes from maximizing \(\lambda x+y\) on \(x^3+y^3=h^3\) in the positive quadrant. Thus with \(L=(1-h)/r\) one has \(\lambda<L\) and \(1-\lambda r\le h(1+\lambda^{3/2})^{2/3}\le h(1+2\lambda^{3/2}/3)\). Consequently

\[
0<L-\lambda\le\frac{2h(1-h)^{2/3}}{3(1+h+h^2)^{5/6}}.
\]

The right side is maximal at \(h_0=(\sqrt{33}-3)/6\), since its logarithmic derivative has the sign of \(6-9h-9h^2\). The derivative of the complex direction angle in \(\lambda\) has magnitude \(\sqrt3/[2(1+\lambda+\lambda^2)]\le\sqrt3/2\). This gives the upper bound \(h_0(1-h_0)^{2/3}/[\sqrt3(5/3)^{5/6}]=0.11477819\ldots\). Distinct positive chords through one point have distinct slopes, all in a sector narrower than \(\pi/3\), so the distance is positive. For the signed example \(\Gamma=0.13761184\ldots\). This follows also from \(\tan\Gamma=\sqrt3|\lambda_1-\lambda_2|/(2+\lambda_1+\lambda_2+2\lambda_1\lambda_2)\) for its displayed slopes. It therefore cannot be deformed into a wholly positive example by any succession of fixing two directions and regrouping.

There is also a multiplicative bound on the two slope gaps. Put \(\alpha=2^{2/3}-1\) and \(A=(1-\lambda r)/h\). Convexity of the \(\ell^{3/2}\)-norm gives \(1\le A\le(1+\lambda^{3/2})^{2/3}\le1+\alpha\lambda\) on \([0,1]\). The identity \(1-r=h^3/(1+r+r^2)\) and \(h(r+h)\le1+r+r^2\) give \(hL\le h-(1-r)\). Consequently \(r(1-L)\le r(1-\lambda)=Ah-(1-r)\le 2^{2/3}[h-(1-r)]=2^{2/3}r(1-L)\). The quantities \(1-\min(\lambda,1/\lambda)\) for two wholly positive chords through a fixed nonzero sum therefore differ by a factor at most \(4^{1/3}\).

A sharper absolute bound convenient for arithmetic is \(\tan\Gamma<\sqrt3/35\). Let \(v\in(0,1)\) be the unique solution of \(r=v(v^3+2)/(1+2v^3)\). The derivative of the right side is \(2(1-v^3)^2/(1+2v^3)^2>0\). The tangency condition, obtained by taking the chart ratio of the positive tangent point equal to \(v\), gives the limiting slope \(v^2\). Equivalently \(1-v^2r=h(1+v^3)^{2/3}\) while the left member of \(1-\lambda r\le h(1+\lambda^{3/2})^{2/3}\) decreases and the right increases. Thus \(v^2\le\lambda<L\). The identity \(h=(1-v^3)(1+v^3)^{1/3}/(1+2v^3)\) and the bound \((1+x)^{1/3}\ge(3+2x)/(3+x)\) for \(x\ge0\) give \(L\le4v^2/(3+v^3)\). The bound on the cube root follows by cubing, with difference \(x^3(2+x)\) after clearing denominators. Since the angle difference increases with its upper slope and decreases with its lower slope,

\[
\frac{\tan\Gamma}{\sqrt3}\le \frac{v^2(1-v^3)}{6+7v^2+2v^3+8v^4+v^5}<\frac1{35}.
\]

For the strict inequality one needs \(6-28v^2+2v^3+8v^4+36v^5>0\). Its derivative is \(2v(-28+3v+16v^2+90v^3)\), so there is one interior minimum, in \((608/1000,609/1000)\). On that interval, using the upper endpoint for the negative term and the lower for all positive terms gives a lower bound exceeding \(14/100\).

### An arithmetic restriction at every order of additive energy

Let \(P_1,\dots,P_h,Q_1,\dots,Q_h\) be finite primitive integer points of \(F_N\) with equal elliptic sums. At each split prime \(p^e\Vert N\), fix a prime \(\pi\) over \(p\) in \(\mathbb Z[\zeta]\) and set \(\epsilon_p(a,b)=e^{-1}v_\pi((a+\zeta b)/(a+\bar\zeta b))\). This is one of \(-1,0,1\). Indeed \(\gcd(a+b,a^2-ab+b^2)\mid3\) and the conjugate factors \(a+\zeta b,a+\bar\zeta b\) are coprime at split primes by primitivity. The zero digit occurs exactly at \(p\mid a+b\). The nonzero values correspond to the two nonidentity CRT letters, with one choice of sign convention at each prime. Hence the integer imbalance \(\Delta_p=\sum_i\epsilon_p(P_i)-\sum_i\epsilon_p(Q_i)\) is divisible by three by the [CRT homomorphism](crt-lifts.md).

The divisor \(D=\sum_i(P_i)-\sum_i(Q_i)\) is principal by the elliptic group law. Take \(g\in\mathbb Q(F_N)^\times\) with divisor \(D\), and let \(f=(a+\zeta b)/(a+\bar\zeta b)\). Its divisor is \(3(T)-3(\bar T)\), where \(T=(-\zeta:1:0)\) is a flex at infinity. The supports are disjoint. Weil reciprocity gives \(f(D)=(g(T)/g(\bar T))^3\). Multiply \(g(T)\) by a nonzero rational scalar to obtain an Eisenstein integer \(C\) whose two integer coefficients are coprime. Since \(g\) is rational, \(f(D)=(C/\bar C)^3\). At split primes the primitive choice places each valuation wholly in at most one conjugate factor. Inert primes cannot divide \(C\), and at the ramified prime \(1-\zeta\) its valuation is at most one. Thus for some \(\nu\in\{0,1\}\),

\[
\operatorname N C=3^\nu\prod_{\substack{p^e\Vert N\\p\equiv1\ (3)}}p^{e|\Delta_p|/3}. \tag{7}
\]

In a positive real parameter interval of width \(\delta\) with \(h\delta<1\), actual equality of the group sums forces equality of the two ordinary real parameter sums. On the closed positive arc of the normalized fixed cubic, \(\arg w(P(t))\) has uniformly bounded first and second derivatives. Taylor's formula therefore gives \(\operatorname{dist}(\arg C,(\pi/3)\mathbb Z)\ll h\delta^2\). On a window abutting the diagonal, inversion symmetry makes the angle an odd smooth function around the diagonal, improving this to \(O(h\delta^3)\). If \(f(D)\ne1\), rotating \(C\) by a unit to the nearest real direction leaves a nonzero imaginary part of magnitude at least \(\sqrt3/2\). Consequently the arithmetic quantity (7) is \(\gg(h^2\delta^4)^{-1}\), or \(\gg(h^2\delta^6)^{-1}\) in the diagonal window. At higher orders the condition \(f(D)=1\) has not been excluded for nonidentical sums. [Weil reciprocity and principal divisors](https://math.mit.edu/classes/18.783/2019/LectureNotes24.pdf)

For \(h=2\) the primitive associate of \((s_1-\zeta t_1)(s_2-\bar\zeta t_2)\) obtained by dividing its coefficients by their rational gcd may be used as \(C\), by the line product formula. Each nonzero \(\Delta_p\) is \(\pm3\), which occurs exactly when \(p\) divides precisely one of the four coordinate sums. The case \(f(D)=1\) would give \(\Gamma=0\), already excluded for nonidentical wholly positive decompositions. For the four displayed signed pairs one obtains \(C=1945+288\zeta\) with norm \(3\,305\,809=31\cdot13^2\cdot631\), exactly the three split prime powers occurring in a single coordinate sum.

In a nontrivial wholly positive parallelogram, after a unit rotation and possible conjugation write \(C=a+b\zeta\) with \(0<\arg C=\Gamma<\pi/6\). Then \(b\ge1\) and \(\sqrt3 b/(2a-b)=\tan\Gamma<\sqrt3/35\), so \(a\ge18b+1\). Equation (7) must therefore be at least \(19^2-19+1=343\). If \(N\) is cube-free, (7) is cube-free too, so \(343=7^3\) is excluded. The next possible norm in the sector is at least \(20^2-20+1=381\), since \(b\ge2\) already gives a larger norm.

### Which rational sections can give more primitive points in the positive family?

For the explicit positive family \(C\), there are precisely five unordered pairs of rational linear forms in \(X,Y,Z_1,Z_2\) satisfying \(A^3+B^3=X^3+Y^3\) on \(C\). They are the normalized pair \((X,Y)\) and the two residual endpoints from each of its two directions. Any fixed rational section distinct from these yields a positive primitive integer pair at only finitely many rational parameters.

**The finite calculation.** In the smooth degree-four model \(Z_i^2=Q_i(X,Y)\subset\mathbb P^3\), the section \(X^3+Y^3\) has 12 distinct simple zeros. The hyperplane bundle \(M=\mathcal O_C(1)\) has degree four and its full linear system is given by the four coordinate forms. Write \(\zeta^2+\zeta+1=0\) and \(\rho=1+2\zeta\), so \(\rho^2=-3\). The 12 points have coordinates

\[
(-\xi,\,1,\, e_1\rho\xi(s_1-t_1\xi)^2,\,e_2\rho\xi(s_2-t_2\xi)^2),
\qquad \xi=\zeta^k,\quad (k,e_1,e_2)\in\{0,1,2\}\times\{1,-1\}^2 .
\]

All lie in \(K=\mathbb Q(\zeta)\), and conjugation sends \((k,e_1,e_2)\) to \((-k,-e_1,-e_2)\), with \(k\) modulo three. For rational linear \(A,B\), the hyperplanes \(A+B,A+\zeta B,A+\bar\zeta B\) partition these points into three four-element subsets. They are distinct members of the pencil spanned by \(A,B\). The first subset is fixed by conjugation and the other two are exchanged.

The following exact computation over \(\mathbb F_{97}\), with \(\zeta=35\), bounds all possible partitions. Number the 12 rows in the order of the displayed Cartesian product, beginning with zero. For an ordered triple of rows \(r\) in four columns, let \(v(r)_j=(-1)^j\det(r_{\widehat j})\), where \(r_{\widehat j}\) deletes column \(j=0,1,2,3\). Compute every determinant in \(\mathbb F_{97}\). This pseudocode gives all the inputs and predicates for reproducing the census.

~~~~text
rows = the 12 displayed rows modulo 97, with (s1,t1)=(1303,756), (s2,t2)=(367,228)
H = empty dictionary
for each four-subset U of 0,...,11, in increasing order:
    v = alternating 3-by-3 minors of the first three rows indexed by U
    assert v is nonzero
    if v dot the fourth row indexed by U is zero:
        assert exactly the rows indexed by U are orthogonal to v
        H[U] = v
for every U in H fixed by conjugation:
    for every V in H with min(V) < min(conjugate(V)):
        W = conjugate(V)
        if W is in H and U,V,W are disjoint:
            retain (U,V,W) if all 3-by-3 minors of (H[U],H[V],H[W]) vanish
~~~~

There are 27 coplanar four-subsets, five fixed by conjugation, eleven candidate partitions before the last minor test, and five afterward. Their fixed subsets are respectively \(\{0,1,2,3\},\{4,5,10,11\},\{4,6,9,11\},\{5,7,8,10\},\{6,7,8,9\}\), with exactly one retained partition for each. A characteristic-zero plane through the four specified points gives a vanishing determinant upon reduction. The first-three-row minors reduce to nonzero plane coefficients, and linear dependence of any three plane equations also survives reduction. Thus all characteristic-zero candidates occur on this list; no assumption about lifting finite-field solutions is required.

For a retained partition, the three distinct hyperplanes determine \(A/B\) up to swapping \(A,B\). Indeed, in their common pencil they are the three fibers of this ratio over \(-1,-\zeta,-\bar\zeta\). Three prescribed fibers determine the projective-pencil coordinate. Exchanging the two conjugate fibers is realized by inversion. After fixing the ratio, the identity for \(A^3+B^3\) determines the scale, since \(\mathbb Q(C)\) contains no nontrivial cube root of unity. The five known pairs are already distinct and hence exhaust the list.

**The degree argument.** In the chart \(Y=1\), a rational section consists of \(a,b\in\mathbb Q(C)\) with \(a^3+b^3=(X/Y)^3+1\). The products \(A=Ya,B=Yb\) are rational sections of \(M\). They cannot have a common zero in a local trivialization, since the right side of \(A^3+B^3=X^3+Y^3\) has only simple zeros. Every pole is shared, with the same order, by cancellation of the pole on the right. Let \(J\) be their effective pole divisor. After adding \(J\), the two sections lie in \(H^0(C,M(J))\) with no common zero, giving a ratio map \(g=[A:B]\) of degree \(4+\deg J\). When \(J=0\), the sections are the five pairs just classified.

For \(J\ne0\), compare \(g\) to \(\pi=[X:Y]\) of degree four. For any fixed degree-\(e\) map \(\gamma\) on the elliptic curve \(C\), the same divisor argument as in the counting proof gives \(h(\gamma(T))=e\widehat h_C(T)+O_\gamma(\sqrt{\widehat h_C(T)}+1)\). This follows by writing \(\gamma^*(\infty)\sim(e-1)(O)+(V)\) and expanding \(\widehat h_C(T-V)\). At a parameter where the section specializes to positive coprime integers, the height of their ratio is the logarithm of the larger coordinate, hence

\[
h(g(T))\le\tfrac13\log N\le h(\pi(T))+\tfrac13\log2 .
\]

Since \(g\) has degree greater than four, the inequality bounds \(\widehat h_C(T)\). Northcott finiteness gives only finitely many such rational parameters for each fixed nonlinear section. [Silverman, Chapters III and VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

### The generic Mordell–Weil rank is exactly three

Let \(K=\mathbb Q(C)\) for this same two-direction pencil and \(u=X/Y\). The group of \(K\)-rational points on \(a^3+b^3=u^3+1\) has rank exactly three. Consequently any fifth unordered positive primitive representation in a good positive fiber forces its Mordell–Weil rank to exceed the generic rank. The four displayed sections, with the one relation in the theorem, are independent in triples by specialization to the numerical seed and its character determinant.

For the upper bound take the smooth genus-thirteen curve \(D\) obtained by adjoining \(v^3=u^3+1\) to \(K\). A rational section gives the morphism \(D\to E\) defined by \((a/v,b/v)\), with \(E:F_1\) the fixed Fermat cubic, and hence a \(\mathbb Q\)-homomorphism \(J_D\to E\). A morphism inducing zero on the Jacobian is constant, and \(E(\mathbb Q)\) is finite. The kernel on sections therefore has rank zero. All rational endomorphisms of \(E/\mathbb Q\) are integers, as its nonreal complex-multiplication endomorphisms are conjugated by complex conjugation. Poincaré complete reducibility now implies that rank \(s\) of the rational sections forces an isogeny factor \(E^s\) of \(J_D\) over \(\mathbb Q\). Thus the characteristic polynomial of Frobenius at a common prime of good reduction for \(J_D\) and \(E\) must contain the \(s\)-th power of the polynomial for \(E\). [Milne, *Abelian Varieties*, §12](https://www.jmilne.org/math/articles/1986b.pdf)

Use \(p=31\). In the chart \(Y=1\) the two quadratics reduce to \(q_1=25u^2+19u+29,\ q_2=12u^2+14u+27\). The quadratics and the cubic \(m=u^3+1\) are separable and pairwise coprime modulo 31, with the same branch data as in characteristic zero. This gives good reduction of the smooth fiber product. Let \(H\) be the smooth curve given by \(w^2=q_1q_2\). Counting its two signs above \(u\in\mathbb P^1(\mathbb F_{31})\) and the three cube roots of \(m\) for \(E\) gives \(\#H(\mathbb F_{31})=32\) and \(\#E(\mathbb F_{31})=36\). Write \(P_E(t)=t^2+4t+31\), \(P_H(t)=t^2+31\). The simple nonzero root of \(P_E\bmod31\) is \(t=-4\).

The following six polynomials, of degree at most three, complete the calculation. For \(F=q_1,q_2,q_1q_2\) and \(k=1,2\), put \(f=F^{15}m^{10k}\bmod31\), \(\nu=\deg(f)/30\), and let \(M_k(F)_{ij}=[u^{31j-i}]f\) for \(1\le i,j<\nu\). The table gives \(\det(tI-M_k(F))\).

| \(F\) | \(k=1\) | \(k=2\) |
| --- | --- | --- |
| \(q_1\) | \(t+12\) | \(t^2+25t+22\) |
| \(q_2\) | \(t+26\) | \(t^2+30t+11\) |
| \(q_1q_2\) | \(t^2+22t+21\) | \(t^3+9t^2+23t+23\) |

To verify that this computation bounds the full Jacobian, take \(Q=31^j\), put \(\chi(0)=0\) for the quadratic character of \(\mathbb F_Q\), and put \(e(u)=\#\{v:v^3=m(u)\}-1\). The number of points of \(D\) above any projective \(u\) is \((1+\chi(q_1))(1+\chi(q_2))(1+e)\), using leading coefficients at infinity. The two separate quadratic covers have genus zero. Expanding the product and using the Frobenius point-count formula gives the sum of the traces for \(E,H\) and the three mixed terms \(-\sum_{u\in\mathbb P^1}\chi(F(u))e(u)\) as the trace for \(J_D\). [Milne, *Jacobian Varieties*, §11](https://wstein.org/edu/Fall2003/252/references/milne-jacobians/Milne-Jacobian_Varieties.pdf)

For each mixed term, \(\chi(F)e\) on the affine chart reduces modulo 31 to the sum, for \(k=1,2\), of \(f(u)^{(Q-1)/30}\). Positive powers of \(u\) sum to zero over \(\mathbb F_Q\) except at multiples of \(Q-1\), where their sum is \(-1\). The constant contributes zero modulo 31. To extract a coefficient of \(u^{a(Q-1)}\) in \(\prod_{\ell=0}^{j-1}f(u^{31^\ell})\), choose digit exponents \(b_\ell\) and carries \(c_\ell\) satisfying \(c_0=c_j=a\) and \(b_\ell=31c_{\ell+1}-c_\ell\). All carries lie between zero and \(\nu\). On summing \(1\le a\le\nu\), the strictly interior carries give \(\mathrm{tr}\,M_k(F)^j\). A positive carry cannot reach zero, and the carry \(\nu\) cannot be reached from a smaller one, since \(0\le b_\ell\le30\nu\). Its diagonal contribution is the leading coefficient of \(f\) to the \(j\)-th power. The two leading contributions cancel the negative infinity term \( -2\chi(\operatorname{lc}F)\). Hence the mixed trace is congruent to \(\mathrm{tr}\,M_1(F)^j+\mathrm{tr}\,M_2(F)^j\bmod31\).

The resulting traces of every power agree with those of the degree-26 characteristic polynomial \(t^{11}P_E(t)P_H(t)\prod_{F,k}\det(tI-M_k(F))\) modulo 31. Newton’s identities recover the polynomial through degree 26 because \(26<31\). At \(t=-4\), the six table entries in row order have values \(8,0,22,0,11,11\) modulo 31. The two vanishing entries have derivatives \(17,22\). Together with \(P_E\), the multiplicity of \(t+4\) is exactly three. Four independent sections are therefore impossible.

For a separate computational check, direct finite-field enumeration of the three mixed traces over degrees \(j=1,\ldots,5\) gave respectively \((-6,12,-48,-1248,-18726)\), \((6,-120,-372,-912,5226)\) and \((0,74,636,-722,-7680)\). The small coefficient calculation alone suffices for the proof. Since the positive cap in a subgroup of rank at most three has at most four unsigned points, every possible fifth positive pair in the good real interval must lie outside the rational span of the specialization of the generic group.

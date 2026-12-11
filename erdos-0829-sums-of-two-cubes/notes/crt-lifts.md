# Small CRT lifts, a cap condition, and a Mordell–Weil character

Write \(R_{\rm prim}(N)\) for the number of **ordered positive** solutions of \(a^3+b^3=N\) with \(\gcd(a,b)=1\). All the bounds on projective caps below count unordered pairs. The strict equality case of the real three-factor Hölder inequality gives a restriction on which modular roots can occur. A second calculation puts the resulting cap in a vector space of dimension at most the Mordell–Weil rank of the cube-free twist.

## Small rational representatives

### The exact chord denominator from the modular roots

Let \(P=(a,b)\), \(Q=(c,e)\) be distinct primitive integral points, of either sign, on \(x^3+y^3=N>0\). Take the primitive direction \((s,-t)\) of their line and \(F=s^3-t^3\ne0\). Put \(\Delta=ae-bc\). If the third point is \((U/D,V/D)\) in reduced coordinates with \(D>0\), then

\[
 |F|=D\,3^\eta\,\gcd(N,3\Delta),
 \qquad \eta=\mathbf1_{\{3\mid D,\ 3\nmid N\}} .
\]

The factor \(\gcd(N,3\Delta)\) is a unitary divisor of \(N\). Away from three its primes are exactly the primes dividing \(N\) where the residue labels \(-a/b\) and \(-c/e\) agree. This measures which full prime powers of \(N\) disappear from the denominator of the third intersection.

**Proof.** All three integers \(U,V,D\) are pairwise coprime. For this assertion one may write \(N=dm^3\) with \(d\) cube-free. The input points on the \(d\)-twist have exact denominator \(m\). The points whose denominators are divisible by \(m\), together with the origin, form a subgroup by the formal group. Its third point has denominator \(W\) divisible by \(m\). In a primitive presentation on the cube-free twist its numerators are coprime to each other and to \(W\). Scaling back gives \(D=W/m\). [Formal subgroup and coordinate proof](secants.md)

Taking \(P\) as parameter zero on the line, \(Q\) has an integral parameter since the direction is primitive. The sum of the two residual parameters is \(-3(as^2+bt^2)/F\). The denominator of the third parameter equals \(D\) since \(s,t\) are coprime, hence \(D\mid F\). For each cube root of unity \(\rho\) one has

\[
(a+\rho b)(c+\rho e)(U+\rho V)/D
      =N(s-\rho t)^3/F .
\]

Indeed substituting the line into the cubic gives a polynomial with leading coefficient \(F\) and the three intersection parameters as roots. At the point on the line where \(x+\rho y=0\), the polynomial takes the value \(-N\).

Fix \(p\ne3\), working in the unramified extension of \(\mathbb Q_p\) where all cube roots of unity exist. Write \(k=v_p(N), f=v_p(F), d_p=v_p(D)\). If a primitive integral pair represents a number of valuation \(k>0\), exactly one of its three factors has valuation \(k\) and the other two have valuation zero. If \(k=0\), all three valuations vanish. For \(f>0\), let \(\rho_0\) be the unique root with \(s-\rho_0t\equiv0\bmod p\). For \(d_p>0\) the third point in projective coordinates reduces to \([s:-t:0]\), so \(U+\rho V\) is a unit for both \(\rho\ne\rho_0\).

If \(k=0\), the product identity at either such \(\rho\) gives \(f=d_p\), also when \(d_p=0\). If \(k>0\), the same identity shows \(k-(f-d_p)\) is a nonnegative multiple of \(k\). For \(d_p=0\) its three terms are simply the three primitive integer factors. As \(f\ge d_p\), the alternatives are \(f-d_p=k\) or \(f=d_p\). In the first case both other labels are absent from \(P,Q\), so both have label \(\rho_0\). In the second case with \(d_p>0\), each other label occurs once between \(P,Q\). If \(f=d_p=0\), each of the three labels occurs once among all three primitive points. Thus for \(k>0\), \(f-d_p=k\) exactly when the labels of \(P,Q\) agree. Distinct cube roots modulo \(p\) lift uniquely modulo \(p^k\), and \(b,e\) are units. Agreement is equivalent to \(p^k\mid\Delta\), while disagreement gives \(p\nmid\Delta\). This proves the prime-by-prime assertion away from three.

At three let \(\zeta\) be a primitive cube root of unity, with \(v_3(3)=1\). For a primitive pair of coordinates \(x,y\), the valuation of \(x+\zeta y\) is \(1/2\) if \(3\mid x^3+y^3\), zero otherwise. The corresponding valuation of \(s-\zeta t\) is \(1/2\) if \(3\mid F\), zero otherwise. In the product formula this gives

\[
 \mathbf1_{k>0}+\tfrac12\mathbf1_{k+3d_p>0}-d_p
    =k+\tfrac32\mathbf1_{f>0}-f .
\]

If \(k>0\) this forces \(f>0\) and \(f-d_p=k\). Both \(a+b\) and \(c+e\) have valuation \(k-1\) since \(v_3(a^2-ab+b^2)=1\) for primitive pairs of this type. Thus \(3^k\mid3\Delta\). If \(k=0\), either \(f=d_p=0\) or \(d_p>0\) and \(f-d_p=1\). This is precisely the factor \(3^\eta\). The proof applies to tangents by counting their repeated root and taking \(\Delta=0\).

For \(1729=1^3+12^3=9^3+10^3\), the direction is \((4,-1)\), \(D=3\), and \(\gcd(1729,3\Delta)=7\), giving \(63=3\cdot3\cdot7\). When \(D=1\), the factorization and its projective consequences for the infinite family are recorded in the [short proof](../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md).

### Lifts of the modular roots

Let \(N>1,\ H=\lfloor N^{1/3}\rfloor\) and \(T_N=\{r\in(\mathbb Z/N\mathbb Z)^\times:r^3=1\}\). Each ordered primitive pair has \(\gcd(ab,N)=1\) and gives \(r=-a/b\bmod N\). Conversely, suppose \(1\le a,b\le H,\ \gcd(a,b)=1\), and \(a+rb\equiv0\bmod N\) for \(r\in T_N\). Then \(N\mid a^3+b^3\). The only way to attain the upper endpoint \(2N\) would be \(a=b=N^{1/3}\), which contradicts primitivity for \(N>1\). Thus \(a^3+b^3=N\). If two such pairs give the same root, their cross determinant is divisible by \(N\) and has absolute value at most \(H^2<N\). The fractions are equal, and primitivity gives equality of the pairs.

Consequently \(R_{\rm prim}(N)\) is exactly the number of \(r\in T_N\) whose determinant-\(N\) lattice \(\{(a,b):a+rb\equiv0\bmod N\}\) contains a primitive vector in the positive box \([1,H]^2\). Such a vector in the determinant-one normalization has Euclidean norm at most \(\sqrt2 N^{-1/6}\). The CRT gives
\[
\dim_{\mathbb F_3} T_N
=\#\{p\mid N:p\equiv1\bmod3\}+\mathbf1_{9\mid N}.
\]
This follows from the unit groups of prime powers. At \(3^e,\ e\ge2\), the three roots are \(1+k3^{e-1}\), \(k=0,1,2\). In particular the ramified coordinate matters. The two pairs for \(N=9\) give \(4,7\bmod9\).

## A symmetric cap and its arithmetic origin

Let \(C_N\subset T_N\) be the roots with positive primitive lifts. If \(r_1r_2r_3=1\), put
\[
S=a_1a_2a_3+b_1b_2b_3 .
\]
The defining congruences give \(N\mid S\), and Hölder gives
\[
0<S\le\prod_{i=1}^3(a_i^3+b_i^3)^{1/3}=N.
\]
Equality forces the positive vectors \((a_i^3,b_i^3)\) to be proportional. Their common coordinate sum is \(N\), so the three pairs coincide. This proof includes repeated inputs, ramified primes, and arbitrary prime powers.

Swapping \(a,b\) inverts the root. For \(N>2\), the identity cannot occur, since \(0<a+b<a^3+b^3\). Thus \(C_N\) consists of opposite pairs in the additive notation for \(T_N\). The projective points \(C_N/\{\pm1\}\) form a cap: three different projective points on a line have a dependence with three nonzero coefficients, each \(1\) or \(-1\). Selecting the corresponding orientations would give a forbidden zero-sum triple. For \(N=2\) the only pair is \((1,1)\), and its letter is the identity.

The amount of strictness in the real bound is also explicit. Summing \(u^3+v^3+w^3-3uvw=(u+v+w)((u-v)^2+(v-w)^2+(w-u)^2)/2\) at the two coordinates gives
\[
6(N-S)=(a_1+a_2+a_3)\sum_{i<j}(a_i-a_j)^2
       +(b_1+b_2+b_3)\sum_{i<j}(b_i-b_j)^2.
\]
For three lifts whose coordinates each vary by at most \(L\), this gives \(N-S\le 3N^{1/3}L^2\). If their product letter is the identity modulo a divisor \(D\mid N\) with \(D>3N^{1/3}L^2\), the three lifts coincide. This records a real-scale condition on approximate zero-sum triples as well.

## The full residue map respects the elliptic group

Write \(N=dm^3\) with \(d>1\) cube-free and \(m\ge1\). Put \(F_d:U^3+V^3=dW^3\), with origin \(O=(-1:1:0)\). Choose coprime projective integral coordinates. Let \(G_m\) consist of \(O\) and the rational points with \(m\mid W\). This is a subgroup. Indeed the isogeny to \(Y^2-dY=X^3\) sends an affine point to \((-UV/W^2,U^3/W^3)\), and if a prime divides \(W\) then both \(U,V\) are units at that prime. The denominator of \(X\) in lowest terms is \(W^2\). Thus at a factor \(p^u\mid m\) the condition is the inverse image of the level-\(u\) formal subgroup of an integral Weierstrass curve. Intersect over \(p^u\Vert m\). The same subgroup is used in the [secant argument](secants.md). [Silverman, Chapters III–IV](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

**Theorem.** The map
\[
\chi_N:G_m\longrightarrow T_N,\qquad (U:V:W)\longmapsto -U/V\bmod N
\]
is a group homomorphism. Hence \(C_N/\{\pm1\}\) lies in the projective space of \(V_N=\chi_N(G_m)\). Its dimension as a vector space satisfies
\[
\dim_{\mathbb F_3}V_N\le\min\{\dim_{\mathbb F_3}T_N,\ \operatorname{rank}F_d(\mathbb Q)\}.
\]

**Proof.** Write \(e=v_p(N)=t+3u\), \(t=v_p(d)\in\{0,1,2\}, u=v_p(m)\). For \(P\in G_m\), \(dW^3\) is divisible by \(p^e\). Thus if \(p\mid U\) or \(p\mid V\), both would be divisible by \(p\). When \(p\mid W\) this contradicts primitivity of the coordinates. When \(p\nmid W\), it would force \(v_p(d)\ge3\). So \(U,V\) are units for every \(p\mid N\) and \(\chi_N(P)^3=1\).

For a collinear triple \(P_i\in G_m\), counted with intersection multiplicity, take a rational line \(\alpha U+\beta V+\gamma W=0\). Write \(r_i=-U_i/V_i,\ z_i=W_i/V_i\). These are \(p\)-integral, \(r_i\) are units and \(v_p(z_i)\ge u\). If \(\gamma=0\), the three ratios are the same. Their product is then \(1\bmod N\). Otherwise eliminate \(z\) to get a cubic in \(r\), giving
\[
\prod_i r_i=\frac{\gamma^3+d\beta^3}{\gamma^3+d\alpha^3}.
\tag{1}
\]
Because \(d>1\) is cube-free, the denominator in (1) is nonzero. If all three residue letters at \(p^e\) agree, their product is already \(1\bmod p^e\).

For \(p\ne3\), distinct letters modulo \(p^e\) have distinct reductions modulo \(p\). Subtract \(-\alpha r_i+\beta+\gamma z_i=0\) at two such points. It gives \(\alpha/\gamma\in p^u\mathbb Z_p\), and then \(\beta/\gamma\in p^u\mathbb Z_p\). Divide numerator and denominator of (1) by \(\gamma^3\). Both are \(1\bmod p^e\).

At \(p=3,\ e=1\) the target group is trivial. For \(e\ge2\), write \(r_i=1+3^{e-1}k_i\) in \(\mathbb Z_3\). The equation \(1-r_i^3=dz_i^3\), reduced after division by \(3^e\), gives
\[
k_i\equiv -(d/3^t)(z_i/3^u)\pmod3.
\tag{2}
\]
Here cubing on \(\mathbb F_3\) is the identity. If two letters differ, their \(k_i\) differ modulo three, and (2) gives \(v_3(z_i-z_j)=u\). The line equation then gives \(\alpha\ne0\) and \(v_3(\gamma/\alpha)=e-1-u\). We have \(\beta/\alpha=r_i-(\gamma/\alpha)z_i\equiv1\bmod3^{e-1}\). Also \(v_3((\gamma/\alpha)^3/d)=2e-3\ge1\). On dividing (1) by \(d\alpha^3\), its numerator and denominator are congruent modulo \(3^e\), and its denominator is a unit.

Thus each collinear triple has product letter the identity. Inversion on \(F_d\) swaps \(U,V\) and \(\chi_N(O)=1\), proving the homomorphism. Since \(T_N\) has exponent three, \(\chi_N\) factors through \(G_m/3G_m\). There is no rational nonidentity \(3\)-torsion for cube-free \(d>1\). Indeed the determinant of the Hessian of \(U^3+V^3-dW^3\) is a nonzero multiple of \(UVW\), so its flexes lie on the coordinate lines. The only rational flex is \(O\). The rank bound follows by finite generation. An integer primitive representation gives \(P=(a:b:m)\in G_m\) with no common projective factor. This completes the proof.

For \(d=1\) a positive representation would give a nonzero solution of \(a^3+b^3=m^3\), ruled out by Fermat's theorem for exponent three. At \(9\mid N\), an exact-denominator primitive point has \(v_3(z)=u\), so (2) forces its ramified letter to be nonzero. In that case one may choose an orientation of every unordered pair in the affine hyperplane where that letter equals \(1\).

## Rank bounds and an exact independence certificate

If \(D=\dim_{\mathbb F_3}V_N\) and \(N>2\), then \(D=0\) gives no positive primitive pair, and \(D=1\) gives at most one unordered pair. For \(D\ge2\) the number is at most \(3^{D-2}+1\). In the projective plane over \(\mathbb F_3\) a cap has at most four points. Take three as the coordinate points. A fourth has all coordinates nonzero and can be normalized by diagonal scalings to \((1,1,1)\). Any fifth has all coordinates nonzero and has two equal coordinates since the only nonzero scalars are \(1,-1\). It then belongs to a line joining the fourth point to a coordinate point, a contradiction. In ambient vector dimension \(D\), fix two cap points. Each of the \((3^{D-2}-1)/2\) projective planes through their line contains at most two additional cap points, proving the bound.

The resulting unordered upper bounds for \(D=1,2,3,4\) are \(1,2,4,10\). The known projective cap maxima for \(D=5,6\) give \(20,56\). The ordered bounds are twice these numbers. Pellegrino proved the dimension-four projective maximum, and Hill proved the dimension-five projective maximum. Hill's primary article also identifies and cites Pellegrino's theorem. [Hill, *On the largest size of cap in \(S_{5,3}\)*](https://www.bdim.eu/item?id=RLINA_1973_8_54_3_378_0) [Hill, *Caps and codes*](https://doi.org/10.1016/0012-365X(78)90120-6)

As a concrete rank certificate, take
\[
N=15\,170\,835\,645=3^2\cdot5\cdot7\cdot31\cdot37\cdot199\cdot211.
\]
The pairs \((517,2468),(709,2456),(1733,2152)\) all have gcd \(1\) and cube sum \(N\). For \(p=7,37,199\), use the cube-root generators \(2,10,92\), respectively. The three restricted letter vectors are
\[
\begin{pmatrix}1&1&0\\1&-1&1\\0&0&-1\end{pmatrix},
\]
whose determinant is \(2\) modulo three. These three rational points are therefore independent. Indeed an integral relation would have all three coefficients divisible by three. Division by three gives a new relation since rational \(3\)-torsion is trivial. Repetition leaves only the zero relation. The three pairs are recorded in Wilson's Table 2. [Wilson, *The Fifth Taxicab Number*](https://cs.uwaterloo.ca/journals/JIS/wilson10.html)

A ramified example with \(3\mid m\) is \(513=19\cdot3^3=1^3+8^3\). On \(F_{19}\), \(P=(1:8:3)\) and \(2P=(4112:-1025:1533)\). Their letters modulo \(513\) are \(64\) and \(505=64^2\bmod513\). Modulo \(27\) these are the two different nonidentity roots \(10,19\).

## Separating one pair by a few cubic characters

For fixed \(N>2\), use one orientation \(P_i=(a_i,b_i)\) for each of the \(M\) unordered primitive positive pairs. Put \(s_i=a_i+b_i\). At each split prime \(p\mid N\), identify the three cube roots with \(\mathbb F_3\), taking \(1\) to zero. Denote the vector of these letters by \(v_i\) and the span of all such vectors by \(V\), of dimension \(r\le\#\{p\mid N:p\equiv1\bmod3\}\). Orientation changes \(v_i\) to \(-v_i\). Let \(\pi_i\) keep just the coordinates \(p\mid s_i\). Then \(\pi_i(v_i)=0\) and \(\pi_i(v_j)\ne0\) for every \(j\ne i\). Indeed, \(p\mid a+b\) puts the full split prime power of \(N\) in \(a+b\), while all nonsplit factors of \(a+b\) are fixed across the fiber. If \(\pi_i(v_j)=0\), then \(s_i\mid s_j\). Both sums belong to \((N^{1/3},(4N)^{1/3}]\), whose endpoint ratio is less than two. Hence \(s_i=s_j\), and the sum determines the unordered pair. [Valuations and the divisor interval](primitive-meridians-and-units.md#an-exact-small-support-consequence)

Fix \(k\ge0\). Count the indices \(i\) for which some \(k\) linear forms on \(\pi_i(V)\) have no simultaneous zero among the vectors \(\pi_i(v_j)\) with \(j\ne i\). Repeated or zero forms are allowed. The number of such indices is at most
\[
       D(r,k)=\sum_{\substack{0\le d\le2k\\ d\ {\rm even}}}
                     [z^d]\,\bigl(1+z+z^2\bigr)^r
       \ \le\ \binom{r+2k}{2k}.
\]
In fact, compose the forms with \(\pi_i\) to obtain \(L_{i,t}\in V^*\). Then \(f_i(x)=\prod_{t=1}^k(1-L_{i,t}(x)^2)\) is one at \(v_i\) and zero at every other \(v_j\). Their evaluation vectors are linearly independent over \(\mathbb F_3\). In coordinates on \(V\), reduction by \(x_j^3=x_j\) does not increase total degree and preserves its parity. The resulting polynomials lie in the span of the \(D(r,k)\) indicated monomials. For \(k=1\) the bound is \(1+r(r+1)/2\).

Thus a fixed \(k\) that works for each pair proves \(M\ll_k(\log(2N))^{2k}\). It suffices, for example, that for every \(i\) the coordinate characters at the split factors of \(s_i\) span a space of dimension at most \(k\). Their number and the global rank \(r\) may grow. The proof also gives a necessary condition for any exceptionally large fiber. For each index beyond at most \(D(r,k)\) exceptions, the directions of the nonzero vectors \(\pi_i(v_j)\) meet every subspace of codimension \(k\) in \(\pi_i(V)\). There must then be at least \((3^{k+1}-1)/2\) distinct such directions. For the last assertion start from the zero subspace and extend a subspace avoiding the directions one dimension at a time. Until it has codimension \(k\), the quotient has at least \((3^{k+1}-1)/2\) projective directions, so fewer forbidden directions permit one more extension. An absolute \(k\) for the actual integer pairs remains open.

It also suffices to isolate **one pair in every nonempty subcollection** with the same fixed \(k\). Starting with the whole fiber, repeatedly remove a pair as soon as \(k\) forms isolate it among the remaining pairs. Its polynomial is one on the removed pair and zero on all later removed pairs. If the forms were chosen on the span of the current collection, extend them linearly to \(V\). The evaluation matrix for the successive removals is triangular with diagonal one, so there are at most \(D(r,k)\) removals in total. If \(M>D(r,k)\), the remaining collection has size at least \(M-D(r,k)\). For **each** pair in this remaining collection, the other pairs in that same collection supply projected directions meeting every codimension-\(k\) subspace. This gives a concrete obstruction that any proposed exceptional integer must realize for every fixed \(k\) with \(D(r,k)<M\).

## An absolute power saving for primitive additive energy

Let \(A\) be any nonempty subset of the ordered positive primitive representations of \(N=dm^3\), viewed in \(G_m\). Put \(M=|A|\), let \(E(A)\) count ordered pairs of pairs with the same elliptic sum, and set \(J=M^3/E(A)\). With \(\theta=\log(2.756)/\log3<1\), define
\[
 \eta=\frac{1-\theta}{3\theta},\qquad
 \delta=\left(\frac12+\frac{12\theta}{1-\theta}\right)^{-1}.
\]
Uniformly in every \(d,m\), rank and subset,
\[
 |A+A|\gg M^{1+\eta},\qquad E(A)\ll M^{3-\delta}.
 \tag{3}
\]
In particular a bound for \(J\) alone bounds the cardinality of a primitive fiber by a fixed power of \(J\). This has no denominator dependence.

Indeed, \(C=\chi_N(A)\) has the same cardinality as \(A\), and every zero-sum triple in \(C\) is diagonal by Hölder. For such a cap, choose the least integer \(D\) with \(3^D>|3C|\), so \(3^D\le3|3C|\). A uniformly random linear map from the ambient vector space to \(\mathbb F_3^D\) kills any specified nonzero vector with probability \(3^{-D}\). A union bound gives a map with no nonzero element of \(3C\) in its kernel. Its restriction to \(C\) is injective, since \(x-y=x+y+y\), and its image is still a cap. The Ellenberg–Gijswijt bound in dimension \(D\) therefore gives \(M\ll |3C|^\theta\). For \(K=|A+A|/M\), Plünnecke's inequality gives \(|3C|\le |3A|\le K^3M\). This proves the first estimate. [Ellenberg and Gijswijt, cap-set theorem](https://annals.math.princeton.edu/wp-content/uploads/annals-v185-n1-p08-p.pdf) · [Petridis on Plünnecke's inequality](https://arxiv.org/abs/1101.3507)

For the energy bound, the quantitative Balog–Szemerédi–Gowers theorem gives \(B\subseteq A\) of size at least \(M/(2\sqrt J)\) with \(|B-B|\ll J^4|B|\). Applying Plünnecke with summand \(-B\) yields \(|3B|\ll J^{12}|B|\). The same projection argument applied to \(\chi_N(B)\) gives \(|B|\ll (J^{12}|B|)^\theta\), and hence \(M\ll J^{1/\delta}\). This proves (3), with the finitely many boundary cases absorbed into the absolute constants. [Reiher and Schoen, quantitative energy theorem](https://arxiv.org/abs/2308.10245)

More generally let \(A\) be any set of positive representations on the twist with \(T\ge1\) distinct reduced denominators. Its parts \(A_q\) at denominator \(q\) satisfy (3) by applying the character at \(dq^3\). On the compact dual of the finitely generated point group, \(E(A)^{1/4}\) is the \(L^4\)-norm of \(\sum_{P\in A}\chi(P)\), by character orthogonality. The triangle inequality and concavity give
\[
 E(A)^{1/4}\le\sum_q E(A_q)^{1/4}
 \ll \sum_q |A_q|^{(3-\delta)/4}
 \le T^{(1+\delta)/4}M^{(3-\delta)/4}.
\]
Consequently a fiber with frequent repeated elliptic sums must use at least \(\gg(M^\delta/J)^{1/(1+\delta)}\) different denominators. The [rank-one full fibers](full-fiber-energy.md) with maximal-order energy and unbounded size illustrate why a restriction on the denominator strata matters. The power saving on \(E\) gives an upper bound on coincidences. Its direction leaves the sparse unbounded-rank case open.

For a finite check, enumerate all primitive projective triples satisfying \(-75\le U,V\le75,\ 1\le W\le15,\ 2\le d=(U^3+V^3)/W^3\le400\) with \(d\) integral and cube-free. Add \(O\) on every twist that occurs. For each unordered pair of enumerated points, allowing equality, compute the sum by the rational chord or tangent, and for each positive divisor \(m\) of \(\gcd(W_1,W_2)\) check \(m\mid W(P+Q)\) and \(\chi_{dm^3}(P+Q)=\chi_{dm^3}(P)\chi_{dm^3}(Q)\). For \((O,O)\) use \(m=1\). Exact integer arithmetic checked 824 cases over 66 twists, including 264 with \(m>1\), 217 with \(9\mid N\), and 115 with \(3\mid m\). In the last group 69 cases had different ramified letters at the two inputs. All identities held.

## A limitation of cap-based and interval-discrepancy estimates

There is an obstruction to improving the base \(2\) in a general rank bound using only the new ternary cap and the binary secant injection. In the single free abelian group \(\mathbb Z^r\), take the incidence vectors of all \(k\)-element subsets and their negatives, with \(k=\lfloor r/2\rfloor\ge1\). Their \(\binom rk\) sign pairs have different nonzero images modulo two. Their images modulo three form a projective cap. Three unsigned incidence vectors sum to zero modulo three precisely when all three agree in every coordinate. A signed relation \(u+v=w\) for unsigned incidence vectors would force the two supports to be disjoint and the third to have size \(2k\). These exhaust the sign patterns up to a global sign change. Thus the two restrictions permit at least \(\binom r{\lfloor r/2\rfloor}\asymp 2^r/\sqrt r\) abstract sign pairs in rank \(r\). This model uses no canonical-height or denominator information.

The cap restriction is compatible with the large abstract CRT codes previously constructed in the [weighted-distance note](weighted-ternary-code.md). Start from either of its pools of \(\exp((\log3-o(1))h)\) admissible ternary words. In its greedy procedure select opposite pairs, exclude the two Hamming balls and the used zero support, and also exclude every projective line through two previously selected projective points. With \(M\) sign pairs selected, all those projective lines together involve \(O(M^2)\) words. To make this count once over the whole procedure, keep the union of forbidden words. The balls and support restrictions together forbid \(M\exp((H(1/3)+(\log2)/3+o(1))h)\) words. For each fixed \(\epsilon>0\) both costs are smaller than the initial pool while \(M\le\exp(((\log2)/3-\epsilon)h)\), since \(2(\log2)/3<\log3\). Therefore the existing lower rate \((\log2)/3\) persists for symmetric projective caps. These examples have no small global positive lift. This addresses the cap and distance conditions in the ambient CRT group. It gives no lower bound on the dimension of \(\chi_N(G_m)\) in these examples.

The target for interval equidistribution also shrinks. For a lift with \(0\le r<N\), let \(j=(rb+a)/N\). Then \(\gcd(j,b)=1\), because any common factor divides \(a\), and
\[
0<j/b-r/N\le H/(Nb),\qquad 1\le b\le H.
\]
Modulo one, the union of these Farey intervals has total length at most \(H N^{-1}\sum_{b\le H}\varphi(b)/b\le H^2/N\) and may require \(O(H^2)\) separate intervals. For \(H^2<N/2\), the displayed inequality is below \(1/(2b^2)\), so \(j/b\) is a continued-fraction convergent of \(r/N\). This recovers candidate lifts one root at a time.

For the full sets \(T_q\), Kowalski and Soundararajan's Theorem 1.2 bounds the mean ordinary interval discrepancy over \(q\le X\) by \(O(\exp(-\frac16\sum_{p\le X,\ p\equiv1\bmod3}1/p))=O((\log X)^{-1/12})\). Here every local root set is nonempty, so their assumption on the support of moduli holds. At a fixed modulus, applying an interval-discrepancy bound \(\Delta_q\) separately to the Farey intervals gives an error \(O(H^2|T_q|\Delta_q)\) in the count. A nonempty empirical distribution on \(|T_q|\) points has interval discrepancy at least \(1/|T_q|\), as seen by shrinking an interval around one atom. A pointwise estimate for the simultaneous Farey target would require more information than this interval-by-interval argument. Shparlinski's large-sieve result on ratios of small integers treats subgroups modulo a prime and averages over a dyadic interval of primes. Neither source gives a bound for the number of actual lifts at every composite modulus. [Kowalski and Soundararajan, Theorem 1.2](https://doi.org/10.1016/j.aim.2021.107776) [Shparlinski, *Ratios of Small Integers in Multiplicative Subgroups of Residue Rings*](https://doi.org/10.1080/10586458.2015.1091754)

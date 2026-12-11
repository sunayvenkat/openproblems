# Synchronous deep denominators on primitive rational lines

## How widely can prescribed prime powers recur on primitive rational lines?

### Takeaway

Fix a positive cube-free \(d\) and a saturated free summand \(\Gamma\) of rank \(r\ge2\) of \(F_d(\mathbb Q)\), where \(F_d:x^3+y^3=d\). Write \(q(P)\) for the reduced common denominator of the two affine Fermat coordinates. Fix a nonempty finite set \(S\) of primes \(p\ge5\) with \(p\nmid d\). Choose positive integer weights \(w_p\), and put \(D=\prod_{p\in S}p^{w_p}\).

There is a fixed integer \(j\ge1\) with the following property. One may take \(j=1\) if
\[
 r>\#\{p\in S:p\equiv2\bmod3\}
      +2\#\{p\in S:p\equiv1\bmod3\}.
\]
For arbitrary \(S,r\ge2\), one may take any fixed \(j\) annihilating the reduction of the isogeny image of \(\Gamma\) at every \(p\in S\). There are positive offsets \(c_p\) depending on the fixed data. For each fixed \(0<B\le1/(r+1)\), there are infinitely many \(n=dm^3\), with \(L=\log(2n)\), and sets of at least
\[
                     \gg L^{(r-2B)/(r+2)}                              \tag{1}
\]
distinct unordered positive representations coming from \([j]G\) on different **globally primitive** rational lines. All their denominators have the same exact simultaneous profile
\[
 v_p(q([j]G))=c_p+ew_p\quad(p\in S),\qquad
 \prod_{p\in S}p^{c_p+ew_p}\gg L^B,                                  \tag{2}
\]
with \(e\to\infty\) along the examples. Here \(m\) is the least common multiple of the selected denominators. The implied constants may depend on all the fixed data, including \(B\). At \(j=1\) every chosen \(p\) first occurs at the represented point on each of these saturated lines. The offsets can each be increased independently by any prescribed nonnegative integer. In rank two one can also select \(\gg_\epsilon L^{(1-B)/2-\epsilon}\) different exact canonical heights on the same integer for every \(\epsilon>0\). For any rank, all selected positive pairs may be oriented by \(a<b\) and have the same branch of the oriented root \(a/b\bmod p^{3(c_p+ew_p)}\) at every prime in \(S\), with the branch at each place fixed across the examples.

These are statements about primes selected in advance and exact depths tending to infinity at the same time at each prime. The construction allows other prime factors of the denominators. It gives a lower bound compatible with the conjectured polylogarithmic upper bound. It does not settle the unrestricted direction count.

### Cited Findings

- The formal elliptic logarithm describes the filtration on the kernel of good reduction. The quadratic height differs by a curve-dependent constant from half the logarithmic abscissa height. [Silverman, Chapters IV, VII and VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)
- The rational cubic twist with \(d=19\) has rank two, with the two listed integral generators on its short Weierstrass model. [Everest, Ingram and Stevens, Figure 2](https://arxiv.org/pdf/math/0703553#page=32)
- The project obtained large common primes varying with the integer, and separately duplicated a fixed seed's finite list of exact levels at many heights. [Large common primes](../large-common-prime.md) · [Fixed seed and first occurrences](../Primes%20first%20occurring%20on%20several%20rational%20lines.md)

### Inferences

#### Formal groups and primitive residue classes

Use the origin at infinity with coordinates \((1:-1:0)\) and the rational isogeny
\[
 \phi:F_d\longrightarrow E'_d,\quad
 (x,y)\longmapsto(-xy,x^3),\qquad E'_d:Y^2-dY=X^3 .
\]
If \(P=(a/q,b/q)\) is reduced, \(\gcd(ab,q)=1\): if a prime divided \(a,q\), it would divide \(b\) by the cubic equation, and likewise interchanging \(a,b\). Thus the reduced abscissa denominator is exactly \(q^2\). At a chosen good prime, \(p^h\mid q(P)\) precisely when \(\phi(P)\in E'_{h}(\mathbb Q_p)\), the formal subgroup of depth \(h\ge1\). The formal logarithm identifies \(E'_h\) with \(p^h\mathbb Z_p\), preserving valuation. [Silverman, Chapters IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

The finite group \(E'_d(\mathbb Q_p)/E'_h\) needs at most two generators. Away from \(p\) this follows from \(E'_d(\mathbb F_p)\), whose rational \(\ell\)-torsion has dimension at most two. Its \(p\)-primary quotient is an extension of a group with cyclic \(p\)-part by a cyclic formal kernel. Indeed in characteristic \(p\) the geometric \(p\)-torsion has at most \(p\) points. At \(p\equiv2\bmod3\) the whole finite quotient is cyclic. In \(y^2=x^3+(d/2)^2\), cubing is a bijection of \(\mathbb F_p\), so the group order is \(p+1\) and there is just one nonzero point of order two. The smaller invariant factor of \(E'_d(\mathbb F_p)\) divides \(p-1\) by the Weil pairing and divides \(p+1\), so it is \(1\) or \(2\). Uniqueness of the nonzero 2-torsion point rules out \(2\). The cyclic formal kernel has \(p\)-power order coprime to \(p+1\).

Choose a nonzero \(Q_0\in\Gamma\) such that \([j]\phi(Q_0)\) is formal at every chosen prime. A multiple of any nonzero point by the finitely many reduction exponents does this. Write \(c_p=v_p(q([j]Q_0))\), finite by nontorsion. Replacing \(Q_0\) by an integer multiple increases these depths by independently prescribed valuations. Put
\[
  Q_e=[D^e]Q_0,\qquad
  K_e=\{W\in\Gamma:[j]\phi(W)\in E'_{c_p+ew_p+1}
            \text{ for all }p\in S\}.
\]
Throughout the coset \(Q_e+K_e\), the valuation of the formal logarithm of \([j]\phi(G)\) is exactly \(c_p+ew_p\) at each \(p\). For a fixed integer \(J_0\), we have \(J_e\Gamma\subset K_e\) with \(J_e=J_0D^e\). For example, take \(J_0=\prod_{p\in S}\# E'_d(\mathbb F_p)p^{c_p}\). Also \([\Gamma:K_e]\asymp J_e\). The upper bound follows from the sizes of the local quotients. The image of \(Q_0\) at \(p\) has exact order \(p^{ew_p+1}\) by its formal depth; these orders are powers of distinct primes. Their product divides the order of \(Q_0\bmod K_e\), giving the lower bound.

Call a vector modulo \(J=J_e\) primitive modulo \(J\) if its coordinates are not all zero modulo any \(\ell\mid J\). A fixed positive proportion of the \(J^r/[\Gamma:K_e]\asymp J^{r-1}\) residue classes in \(Q_e+K_e\bmod J\Gamma\) are primitive modulo \(J\). Indeed \(\Gamma/K_e\) is a subgroup of a finite abelian group with at most \(s_{\mathrm{inert}}+2s_{\mathrm{split}}\) generators. Under the first hypothesis this number is less than \(r\). Under the other hypothesis on \(j\), the local images are in the cyclic formal quotients, of pairwise coprime prime-power order, so \(\Gamma/K_e\) is cyclic. Thus at every \(\ell\mid J\), the image of \(K_e\) in \(\Gamma/\ell\Gamma\) has positive dimension. The coset is uniform on an affine space there, and the proportion avoiding the zero vector is at least \(1-1/\ell\). The conditions for different \(\ell\) are independent by the primary decomposition of \(K_e/J\Gamma\). The product of these lower bounds is bounded away from zero since \(\operatorname{supp}J\) is fixed.

More precisely, a coset contains a globally primitive vector exactly when it is contained in no \(\ell\Gamma\). At the primes dividing the quotient exponent this is the affine image test just given. The remaining primes may be sieved as in the next section, or by the standard positive density of primitive vectors in any admissible fixed lattice coset. For the varying cosets it suffices that the test hold along the subsequence under consideration.

#### The real arc, the sieve and the endpoint

Identify \(\Gamma\) with \(\mathbb Z^r\) by a fixed basis and consider \(G\) with coefficients in \([T,2T]^r\). Identify the connected real group \(F_d(\mathbb R)\) with \(\mathbb R/\mathbb Z\), and choose an open subarc \(I\) compactly inside a sector where both affine Fermat coordinates are positive. The angle \(\theta\) of \([j]G_1\), for the first basis member \(G_1\), is irrational because \([j]G_1\) is nontorsion. A trigonometric polynomial with some degree \(h_0\) minorizes \({\bf1}_I\) and has strictly positive mean \(\mu\). For instance use uniform approximation to a continuous nonnegative tent function supported on \(I\), then subtract the approximation error.

The following elementary fact avoids any equidistribution assumption on lacunary multiples of an elliptic logarithm. For irrational \(\xi\), integer \(D>1\) and fixed \(h_0\), infinitely many \(e\) satisfy \(\|hD^e\xi\|\ge\delta(D,h_0)>0\) for every \(1\le h\le h_0\). Otherwise all sufficiently late \(D^e\xi\) lie within a sufficiently small distance \(\delta\) of the finite set of rational classes of denominator at most \(h_0\). Their nearest such classes \(b_e\) must satisfy \(b_{e+1}=Db_e\bmod 1\): both candidates are within \((D+1)\delta\), smaller than the minimum separation of the finite rational set (for a singleton one can use separation 1). The signed errors then multiply by \(D\) while remaining smaller than \(\delta<1/(2D+2)\). They must be zero, contradicting irrationality.

Fix a large cutoff \(K\), and put \(A=\prod_{\ell\le K,\ \ell\nmid J_0D}\ell\). In every primitive residue class modulo \(J\), a proportion \(\prod_{\ell\mid A}(1-\ell^{-r})\ge1/\zeta(r)\) of its lifts modulo \(AJ\) avoid all common divisors \(\ell\le K\). Apply the elementary fact to \(\xi=J_0A\theta\). On the resulting infinite subsequence, the average of the trigonometric minorant along the first coordinate of each lifted class is at least \(\mu/2\), uniformly in all shifts, provided \(T/(AJ)\) exceeds a fixed constant. Indeed each nonconstant Fourier mode has a geometric sum \(O(1/\delta)\). For fixed \(K,A\) and \(T=CJ^{1+\alpha}\), with \(\alpha\ge0\), choose \(C\) sufficiently large. Each lifted class has between fixed multiples of \((T/(AJ))^r\) points in the box, with universal factors \(2^{\pm r}\). Consequently the number on the arc, primitive at all \(\ell\mid J\) and all \(\ell\le K\), is at least
\[
                       c_* T^r/J .                                    \tag{3}
\]
The constant \(c_*>0\) may be chosen independently of \(K,C\); \(C\) is chosen after \(K\). It depends on the fixed lattice, fixed local data, rank and arc. The trivial residue count also gives \(O(T^r/J)\) points in the coset.

For completeness, the following large-prime sieve works even at \(\alpha=0\). In the Euclidean coefficient norm let \(\lambda_1,\ldots,\lambda_r\) be the successive minima of \(K_e\). Minkowski's second theorem gives \(\prod_i\lambda_i\asymp_r[\Gamma:K_e]\asymp J\), and each \(\lambda_i\ge1\). Further,
\[
                             \lambda_1\gg\sqrt{\log J}.                 \tag{4}
\]
Indeed \(D^e\mid q([j]W)\) for any nonzero \(W\in K_e\), whereas \(\log q([j]W)\le \widehat h([j]\phi W)+O_d(1)\ll_{d,\Gamma,j}1+\|W\|^2\). The height inequality follows directly from the global comparison between the canonical and naive abscissa height on this fixed curve.

Uniformly for a coset of \(K_e\), a box of side \(U\) contains \(O_r(\prod_i(1+U/\lambda_i))\) lattice points. One proof projects a difference lattice orthogonally to a shortest primitive vector \(b_1\). Each fiber in the box has \(O_r(1+U/\lambda_1)\) elements. The \(i\)-th minimum of the projected lattice is at least \((\sqrt3/2)\lambda_{i+1}\). To see this, lift \(i\) independent projected vectors of length at most its \(i\)-th minimum with components along \(b_1\) bounded by \(\lambda_1/2\); nonzero lifts have length at least \(\lambda_1\), so the lift length bound and \(\lambda_1\le\lambda_{i+1}\) yield the stated inequality. Induct in the projected Euclidean ball circumscribing the box.

For \(\ell\nmid J\), dividing \(\ell\)-divisible vectors in \(Q_e+K_e\) by \(\ell\) places them in a single coset of \(K_e\), since \(\ell\) is invertible on \(\Gamma/K_e\). Their number is at most \(O_r(\prod_i(1+T/(\ell\lambda_i)))\). Sum this over \(K<\ell\le2T\), since the coordinates in our box are positive. The term of degree \(r\) costs \(O(T^r/(JK^{r-1}))\). Terms of degrees \(2\le k<r\) cost \(O_r(T^k K^{1-k})\) each, using \(\lambda_i\ge1\). For \(T\ge J\), all are \(O_r((T^r/J)/K)\). The degree-one term is \(O_r(T\log\log(3T)/\lambda_1)=o(T^r/J)\) by (4), including at \(r=2,\alpha=0\). The constant term is \(O(T/\log(2T))=o(T^r/J)\) by the upper bound for the prime-counting function. Choose \(K\) large relative to \(c_*\) in (3), then \(C\), and finally \(e\) large in the lacunary subsequence. At least a fixed positive fraction of (3) remains. Thus we obtain \(M_e\asymp T^r/J\) coefficient vectors giving positive \([j]G\), primitive in \(\Gamma\) and hence in the full group by saturation. The positive coefficient box contains no pair of opposite vectors; distinct primitive vectors therefore give distinct rational lines and unordered representations.

Let \(m\) be the lcm of their \(q([j]G)\). Positive integral pairs at \(dm^3\) are obtained by multiplying the rational coordinates by \(m\). The heights in the box give \(\log(2dm^3)\ll M_eT^2\ll J^{(r+2)(1+\alpha)-1}\). This integer tends to infinity by (2). Set \(B=1/((r+2)(1+\alpha)-1)\); then (1) and (2) follow, including \(B=1/(r+1)\) at \(\alpha=0\).

For the oriented-root assertion take \(I\) in the positive sector with first summand smaller than the second. At \(p\in S\), the reduced ratio satisfies \((a/b)^3=-1\bmod p^{3v_p(q)}\). At these good primes the roots are simple, hence each residue is the reduction of one of at most three roots in \(\mathbb Z_p\). Keep the largest joint branch class, losing a factor at most \(3^{|S|}\), then choose an infinite subsequence with that branch tuple fixed. Take the lcm after this restriction. In rank two, sorting the different heights of this subset shows that a power of \(L\) many heights can all agree on every one of those growing denominator levels with a power of \(L\) many strictly earlier heights represented at that same integer.

For the rank-two height addendum, equal values of a fixed positive definite real binary quadratic form \(Q\) imply equal values of some fixed positive definite integral binary form \(Q_*\). Expand the three real coefficients in a basis of their finite-dimensional rational span. Sending the basis elements to sufficiently close rational numbers preserves positive definiteness, and sends every zero coefficient relation to zero. Now clear denominators. Each positive \(Q_*\)-level of size \(O(T^2)\) has \(T^{o(1)}\) representations. In fact completing the square for \(ax^2+bxy+cy^2=N\) produces an injective map to imaginary quadratic integers of norm \(4aN\) by \((x,y)\mapsto 2ax+by+y\sqrt{b^2-4ac}\). The number of ideals of this norm is at most \(\tau(4aN)\) by quadratic prime factorization; each principal ideal has at most six generating units. This applies to \(Q(G)=\widehat h([j]\phi G)\). The loss \(T^{o(1)}\) in the count changes the exponent in (1) by an arbitrarily small amount.

#### A fixed prime first occurring at index two

For \(d=19\) a full rational basis of \(y^2=x^3-432d^2\) is \((156,1908),(228,3420)\). The original Fermat coordinates are \(((36d+y)/(6x),(36d-y)/(6x))\). At \(p=7\), use \(E'_d\) with the shifted ordinate \(Y-d/2\). The two images \((-uv,u^3-d/2)\) of the basis reduce to \((3,0)\) and \((6,0)\), which are distinct nonzero 2-torsion points. Thus the kernel of reduction of the **full** Mordell–Weil group after \(\phi\) is exactly \(2\Gamma\). Every primitive \(G\) consequently has reduction order exactly two; 7 first occurs at \([2]G\) on every line. Equations (1)–(2), applied with \(r=2,j=2,S=\{7\},w_7=1,B=1/3\), give infinitely many \(n=19m^3\) with \(\gg L^{1/3}\) such directions and \(7^{v_7(q([2]G))}\gg L^{1/3}\) of the same exact depth. The number of different exact heights is \(\gg_\epsilon L^{1/3-\epsilon}\). [Everest, Ingram and Stevens, Figure 2](https://arxiv.org/pdf/math/0703553#page=32)

##### Two exact finite checks

The Fermat basis is \(A=(36,-17)/13,\ B=(3,-2)\). Up to coordinate interchange, \(2A=(1325880,1502783)/670397\) and \(2B=(33,92)/35\). Their denominators have exact 7-adic depth one and both oriented smaller-to-larger numerator ratios are \(19\bmod343\). Clearing by their lcm \(3\,351\,985\) gives
\[
 3\,160\,443^3+8\,810\,932^3
 =6\,629\,400^3+7\,513\,915^3
 =715\,582\,647\,297\,069\,335\,875.
\]

For depth two use \(G_1=2A+9B\) and \(G_2=3A+10B\). Each coefficient vector is primitive and their determinant is \(-7\), proving independence. Reduced triples \((u,v,w)\) mean \((u/w,v/w)\).

| Point | \(u\) | \(v\) | \(w\) |
|---|---:|---:|---:|
| \(G_1\) | 35272686903418722837923 | −8559523273134053543994 | 13155389963609096339393 |
| \(G_2\) | −286351230455990862073503 | 854840536538313685540192 | 316291616251776028987939 |

Double each triple by the tangent law
\[
 (u,v,w)\ \longmapsto\
 \big(v(2u^3+v^3),\,-u(u^3+2v^3),\,w(v^3-u^3)\big).
\]
Divide the three entries by their common gcd and change their common sign if necessary to make the denominator positive. Both resulting coordinate pairs are positive. If \(q_i=q(2G_i)\), the resulting \(q_i\bmod343\) are \(245,196\) in the displayed order. Hence \(v_7(q_1)=v_7(q_2)=2\). Their gcd is exactly 49. Ordering the two positive numerators \(a_i<b_i\) in each pair gives \(a_i-82682b_i\equiv0\bmod117649\) for both, so even the oriented root at \(7^6\) agrees. The 90- and 96-digit denominators therefore clear at the 184-digit multiplier \(m=q_1q_2/49\), and \(19m^3\) has 552 digits. The table and tangent law specify the entire integer and both representations exactly. I checked the generators and the two doubles separately on the original short Weierstrass equation. [Project implementation of the Fermat chord and tangent laws](../../code/check_829_rank_two_prime_minima.py)

In fact \(G_1,G_2\) form a basis of **all** \(G\) satisfying \(49\mid q(2G)\), with the origin included. Every \(\phi(2G)\) belongs to \(E'_1(\mathbb Q_7)\). The homomorphism \(G\mapsto\log_{E'}(\phi(2G))/7\bmod7\) is surjective because \(q(2A)\) has exact depth one. Its kernel therefore has index 7, and the two displayed kernel vectors have determinant \(-7\). In the original coefficient pair this is exactly \(i\equiv j\bmod7\). At depth \(h\ge1\) the analogous index is \(7^{h-1}\), since the formal logarithm value of \(\phi(2A)\) generates \(7\mathbb Z_7/7^h\mathbb Z_7\).

The same explicit pair gives infinitely many common multipliers \(m\) with \(\gg(\log(2m))^{1/3}\) different positive heights whose denominators each have gcd **exactly 49** with the fixed represented denominator \(q(2G_1)\). Take \(U_k=G_2+21kG_1\). Every common prime factor of its two coefficients divides \(\det(G_1,U_k)=-7\), while \(U_k\equiv G_2\not\equiv0\bmod7\). The resulting primitive lines are all different. For any \(\ell^a\mid q(2G_1)\), the points \(\phi(2U_k)\) and \(\phi(2G_2)\) differ by a member of the same formal subgroup \(E'_a(\mathbb Q_\ell)\), so \(\ell^a\mid q(2U_k)\) if and only if \(\ell^a\mid q(2G_2)\). This formal-subgroup fact holds even at bad primes of the integral model. Thus the stated gcd is constant. The factor 7 in \(21\) keeps the exact 7-depth equal to two. The factor 3 preserves the reduction of \(2G_2\) on the original Fermat model at 7 because the reduction of \(2G_1\) is in the kernel of the good degree-three isogeny. A positive proportion of \(1\le k\le T\) put \(2U_k\) on the same ordered positive real arc as \(2G_2\), by irrational rotation. They consequently have the same smaller-to-larger oriented root \(82682\bmod117649\) as \(2G_1\). The quadratic polynomial \(\widehat h(\phi(2U_k))\) in \(k\) is eventually strictly increasing. Clearing the anchor and all those points costs \(\log m\ll\sum_{k\le T}(1+k^2)\ll T^3\); the growing number of distinct positive pairs forces \(m\to\infty\).

More generally at a fixed \(d\), divisor \(V\) supported at good primes, and torsion-free full lattice \(\Lambda\), let \(\Lambda_V=\{P:V\mid q(P)\}\), including the origin. This is a finite-index subgroup. If its least Smith invariant is \(h\), then \(\Lambda_V\subset h\Lambda\); hence every represented point in it has primitive-line index divisible by \(h\). For the original project's rank-independent first-occurrence estimate, all such points are covered if \(h^2\ge C_0(1+\omega(m_g))\), where \(m_g\) is the good split part of \(m\). Their combined count is then \(O((1+\log(2n))^{5/2})\) by its theorem (A). At the opposite extreme, the construction above shows that exact, large simultaneous depths at a fixed list need not force large primitive-line indices. [Prior first-occurrence estimate and the index-three example on \(F_{37}\)](../Primes%20first%20occurring%20on%20several%20rational%20lines.md)

The existing fixed-seed result copies a finite list of exact prime levels fixed as \(n\) varies. The earlier large-common-prime construction selects a common split prime that varies with \(n\) and can itself exceed \((\log n)^A\). Here the primes are prescribed in advance and the exact common depth at each of them grows with \(n\). A universal proof of Erdős 829 would still have to control all the other prime powers allowed in the actual least common denominator. [Prior fixed-seed construction](../Primes%20first%20occurring%20on%20several%20rational%20lines.md) · [Prior large common prime theorem](../large-common-prime.md)

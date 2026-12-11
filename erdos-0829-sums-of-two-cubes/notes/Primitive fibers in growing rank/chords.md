# Distances and chord directions at one cube sum

Let \(N=dq^3>2\), \(d>0\) cube-free. Write \(F_d:x^3+y^3=d\) with identity \([1:-1:0]\). Each positive primitive pair \(a^3+b^3=N\) gives \((a/q,b/q)\) of exact reduced denominator \(q\). Let \(A\) contain any one orientation for each of any \(M\) distinct unordered primitive pairs. Write \(V=F_d(\mathbb Q)\otimes\mathbb Q\), \(H(P)=\widehat h(\phi P)\) for the canonical quadratic form on the isogenous \(E'_d:y^2-dy=x^3\), \(\phi(x,y)=(-xy,x^3)\), and \(B\) for its symmetric polarization. Put \(\mathcal A=\log(\overline{\mathbb Q}\cap\mathbb R_{>0})\) and \([t]=t+\mathcal A\). These cosets form a rational vector space. The squared distance from \(X\) to \(Y\) is \(H(Y-X)\).

## How many marked points can have the same relative distances?

### Takeaway

For any \(X,Z\in V\) with \(X\ne Z\), any one value of \([H(Y-X)-H(Y-Z)]\) occurs at most **four** times among the marks \(Y\in A\). Two independent center differences reduce this maximum to **two**. Three independent differences determine \(Y\) uniquely in the full rational vector space. The bounds are uniform in the rank and in \(d,q\).

### Cited Findings

- For \(G_q\) the subgroup of rational points with reduced denominator divisible by \(q\), including the identity, every nonzero \(R\in G_q\) has \(H(R)\ge L\) and every primitive mark has \(H(R)\le L+D\). Here \(L=(\log N)/3-\delta(\log 3)/4\), \(\delta\in\{0,1\}\), and \(D=\log(27/16)/12\). Both orientations of each positive representation lie on the positive real arc, with group parameter modulo one strictly between \(1/3\) and \(2/3\), on the Fermat cubic. [Exact local height computation, Eq. (3)](../Four%20primitive%20points%20and%20their%20signed%20halves.md) · [Real group arc](../secants.md)
- For nonzero rational subspaces \(U,W\subset V\) such that \(B(U,W)\subset\mathcal A\), the earlier project proves \(\dim U+\dim W\le3\). The original proof is a periodic interpolation argument, whose hypotheses are checked below. [Real periods and distinct heights, computations (1)–(6)](../Real%20periods%20and%20distinct%20heights.md) · [Weierstrass quasi-period identities](https://dlmf.nist.gov/23.2) · [Jensen's formula](https://www.math.mcgill.ca/darmon/courses/25-26/complex/stein.pdf#page=154)

### Inferences

**Primitive marks in an affine plane.** If \(N\ge4\), \(L>3D\); \(N=3\) has no positive pair. The nonzero height gap makes \(G_q\) torsion-free whenever such a mark exists. Its marks are nonzero modulo \(2G_q\), since a double would have height at least \(4L\). If two different unsigned marks agreed modulo two, their two signed halves would be nonzero and have sum of heights at most \(L+D<2L\). If three distinct marks summed to zero modulo two, their four signed halves up to total negation would be in \(G_q\). None could be the origin, since a signed sum of three positive points has real parameter strictly between 1 and 2 before reduction modulo one. Their heights sum to the three original heights by cancelling all mixed terms, giving a contradiction to \(4L>3(L+D)\). For any sublist generating a rank-\(s\) subgroup \(\Gamma\subset G_q\), the same argument applies modulo \(2\Gamma\). Its binary signatures are distinct, nonzero, and sum-free. Translation by any one signature thus takes the whole set to a disjoint one, giving at most \(2^{s-1}\) marks for \(s\ge1\). In particular every affine plane of rational dimension at most two contains at most four chosen marks, since it is contained in a vector space of dimension at most three. A rational affine line contains at most two.

**Height-pairing input.** Here are the steps verifying the rank-sum statement for this family. Clear denominators in independent rational bases \(G_1,\ldots,G_s\) and \(V_1,\ldots,V_j\) of \(U,W\). Transfer the curve by the positive real cube root of \(d\) to \(E:Y^2-Y=X^3\). Denote its full real period by \(\omega\) and corresponding quasi-period by \(\eta\), and put \(D_*(z)=\sigma(z)e^{-\eta z^2/(2\omega)}\). On the real axis the exact decomposition gives
\[
 e^{-H(R)}=c_*|D_*(z_R)|/(q(R)d^{1/3}e^{c(R)}),
 \qquad 4c(R)\in\{0,\log3\}
\]
for nonidentity rational \(R\), with \(q(R)\) the reduced Fermat denominator. Only the algebraicity and bounded height of \(e^{4c(R)}\) matter. Write \(g_i=z_{G_i}\) and \(f_i(z)=(e^{H(G_i)}D_*(z+g_i)/D_*(z))^4\). The \(s+1\) functions \(Y,f_1,\ldots,f_s\) have period \(\omega\) and are algebraically independent. Translation by a second period multiplies an \(f\)-monomial with exponent vector \(a\) by \(\exp(\pm 8\pi i\sum a_i g_i/\omega)\). Distinct monomials have distinct multipliers, since equality would give a torsion combination of the \(G_i\). A Vandermonde system on successive translates separates the coefficients of any proposed polynomial relation, and the elliptic \(Y\) is nonconstant.

Sample \(R=\sum_{a=1}^j t_a V_a\), \(0\le t_a<S\), on a fixed compact real interval of positive length avoiding all poles. There are \(\gg S^j\) distinct points there by irrational rotation along \(V_1\), uniformly in the other coordinates. If \(B(U,W)\subset\mathcal A\), the values
\[
       f_i(z_R)=e^{-8B(R,G_i)}
          (q(R+G_i)/q(R))^4 e^{4(c(R+G_i)-c(R))}
\]
belong to the field generated by the finitely many positive algebraic \(e^{-8B(V_a,G_i)}\). Their logarithmic heights are \(O(S^2)\) by the quadratic height bound and \(\log q(R)\le H(R)+O_d(1)\). The remaining coordinate \(Y\) is rational and has the same height bound, by boundedness on this interval and its rational denominator dividing \(d q(R)^3\).

At a large initial \(T\), use \(\ell\asymp T^{j/(s+1)}\) with sufficiently large fixed implied constant. A polynomial of degree \(\le\ell\) in these \(s+1\) coordinates can vanish on the sample at \(T\) with integer coefficients of logs \(O(\ell T^2)\): take field traces and apply integer pigeonholing to more than twice as many monomials as rational equations. After multiplication by \(D_*^{4\ell}\) its value is entire and real-periodic, with log maximum on the radius-\(R\) disk \(O(\ell R^2+\ell T^2+\ell)\) by sigma quasi-periodicity. If it vanishes on the sample at \(S\), the real-period translates provide \(\gg RS^j\) zeros within distance \(R/2\) of each point of the compact interval. Jensen with \(R=c S^j/\ell\) gives log size at most \(O(\ell T^2)-c' S^{2j}/\ell\). Any nonzero value at the sample with bound \(2S\) has log size at least \(-O(\ell S^2+\ell T^2)\) by the norm of an algebraic number and the lower bound for \(|D_*|\) on the interval. Thus if \(j-1>j/(s+1)\), zeros propagate from \(T\) to \(2T,4T,\ldots\), contradicting algebraic independence. This excludes \(s,j\ge2\) and \(s\ge1,j\ge3\); symmetry excludes \(s\ge3,j\ge1\). The interval, number field, and interpolation constants may depend on the chosen vectors. The resulting dimension bound is absolute.

**Relative distances.** Write \(K_U=\{v\in V:B(v,U)\subset\mathcal A\}\) for a nonzero rational subspace \(U\). For a list of centers \(X_0,\ldots,X_s\), subtracting the relative distances at two points \(Y,Y'\) leaves \(2B(Y-Y',X_0-X_i)\). Thus any joint level is an affine translate of \(K_U\), with \(U=\langle X_i-X_0\rangle\). Nonzero \(K_U\) has dimension at most \(3-\dim U\). The three asserted bounds follow from the preceding plane and line counts. This also verifies the assertion for actual rational centers provided their stated independence is taken modulo torsion. In particular every single choice of two different marked centers distinguishes at least \(\lceil M/4\rceil\) relative-distance classes.

### Gaps

For a full input with differing coordinate gcds the exact-denominator group changes from mark to mark. The plane bound of four applies separately in each primitive stratum. For the union on \(n=dm^3\), the earlier affine rank-two count replaces four by \(O(\sqrt L\log(2L))\), where here \(L=1+\log m/\log(2d)\); canonical-height packing alone gives \(O(L)\). The bound is \(O_\epsilon(1)\) if \(d\ge n^\epsilon\). [Integral points of different denominators on the same relative-height level](../Real%20periods%20and%20distinct%20heights.md)

## What does this imply for simultaneous chord directions?

### Takeaway

At least half of all marks see at least \(M/10\) distinct squared chord distances modulo \(\mathcal A\), including the distance to themselves. In a set of \(D\) distinct rational projective chord directions, \(O(D^{4/3}+D)\) ordered pairs have pairing in \(\mathcal A\).

### Cited Findings

- Incidences between \(m\) points and \(t\) distinct lines of a real plane number \(O(m^{2/3}t^{2/3}+m+t)\). [Szemerédi and Trotter, Theorem 1](https://trotter.math.gatech.edu/papers/38.pdf#page=1)

### Inferences

Let \(A_0\) consist of \(u\) primitive marks as above and \(B_0\) of \(v\) arbitrary centers distinct in \(V\). For \(Y\in A_0\) let \(r_Y(c)\) count the centers \(X\) with \([H(Y-X)]=c\). Any ordered pair of different centers has at most four witnesses with equal classes, giving
\[
 \sum_{Y,c}r_Y(c)^2\le uv+4v(v-1).
\]
For \(A_0=B_0=A\) this bounds the number of unoriented bases and chosen apices of isosceles triangles, even with equality taken modulo \(\mathcal A\), by \(4\binom M2\). At least \(M/2\) of the apices have second moment at most \(10M\). Cauchy–Schwarz then gives at least \(M/10\) distinct classes at each such apex, or \(M/10-1\) if the self distance is removed. More generally \(h\) prescribed classes can occur on at most \(\sqrt{u h(uv+4v(v-1))}\) ordered pairs. Thus covering a fixed positive fraction of a primitive fiber's ordered chords takes \(\gg M\) classes. One fixed class has \(O(M^{3/2})\) ordered occurrences. These are bounds on all realized triples with this equality condition, independent of the number of prime factors of \(N\).

For sets \(\mathcal U,\mathcal V\) of \(u,v\) distinct rational projective directions, count pairs with \(B(U,V)\in\mathcal A\), independent of the chosen rational representatives. For fixed \(U\), its possible partners belong to \(\mathbb P(K_{\langle U\rangle})\). A zero- or one-dimensional vector kernel contributes at most one pair per \(U\). Every two-dimensional kernel contributes a projective line. Two distinct \(U\)'s cannot have the same such line, since that would give two independent directions against two independent kernel elements. Generically project the finitely many lines and points to a real projective plane. This preserves the recorded incidences, keeps all points and all lines distinct within their respective families, and contracts none of the lines. In an affine chart avoiding all these points and any whole line the incidence theorem gives
\[
       \#\{(U,V)\in\mathcal U\times\mathcal V:B(U,V)\in\mathcal A\}
            \ll (uv)^{2/3}+u+v .
\]
If the ambient projective dimension is at most one the dimension bound itself gives \(O(u+v)\). This applies in particular to differences or sums of pairs of actual primitive marks, after identifying proportional rational directions. Chord lengths with different scalar multiples are counted separately in the preceding pinned-distance bound.

### Gaps

A lower bound on distinct distance classes does not give a finite list of possible classes. The relation \(H(Y-X)\ll\log(2N)\) bounds the real size; an interval can contain arbitrarily many classes modulo \(\mathcal A\). A uniform polynomial-size set of classes carrying positive density of the chords would suffice for the primitive bound.

Here the distinction has a rigorous abstract example. In dimension \(r=2^m\), the Barnes–Wall lattice has \(\frac12\prod_{j=1}^m(2^j+2)=S\) unsigned shortest vectors. Normalize their squared length to \(L_0\). Their original separation is at least \(\sqrt{L_0}\), so any subspace of dimension at most three contains \(O(1)\) of them by packing disjoint radius-\(\sqrt{L_0}/2\) balls. Choose representatives greedily outside the spans of all triples chosen so far. This gives \(\gg S^{1/3}\) vectors with every subset of up to four independent, a superpolynomial number in \(r\). Add an arbitrarily small positive-definite perturbation to the Gram form, keeping all these squared lengths in \([L_0,L_0+D]\) and all nonzero lattice lengths squared at least \(L_0\). The new Gram coefficients can be chosen linearly independent over \(\mathbb Q\) modulo the countable group \(\mathcal A\), since a countable union of rational-affine hyperplanes has measure zero. Then \(B(u,v)\notin\mathcal A\) for every nonzero rational \(u,v\), and \(H(u)-H(v)\in\mathcal A\) only for \(u=\pm v\), by the symmetric outer product identities. All distinct unordered chords of the chosen set have different squared heights modulo \(\mathcal A\). Thus a short lattice shell and even the strongest possible distance-class separation still permit far more than polynomially many points in the rank. This example imposes no elliptic branch equation. [Barnes–Wall kissing number, Remark 3.4](https://www.math.rwth-aachen.de/~Gabriele.Nebe/papers/BW.pdf#page=6)

## What do the individual relative distances measure on the real cubic?

### Takeaway

The individual classes are the logarithms of a real ratio of translated sigma functions. Opposite coordinate orderings have a product determined up to a fixed factor by a rational ratio of ordinary coordinate products. This identity leaves room for the required many individual classes.

### Cited Findings

- Weierstrass sigma satisfies the addition formula \(\sigma(u+v)\sigma(u-v)/(\sigma(u)^2\sigma(v)^2)=\wp(v)-\wp(u)\). The real-normalizing Gaussian in \(D_*\) cancels in that formula. [NIST DLMF 23.10.3](https://dlmf.nist.gov/23.10.E3)
- The exact-height identity and four primitive solutions for \(N=2724248230569896697541\) appear in the previous work. [Height formula (1)](../Real%20periods%20and%20distinct%20heights.md) · [Four-pair fixture](../Algebraic%20sets%20of%20primitive%20directions.md)

### Inferences

Use rational centers \(X,Z\) with real logarithms \(x,z\) on the fixed isogenous curve, and let \(u\) be the parameter of \(Y\). At the points where both differences are nonzero,
\[
 [H(Y-X)-H(Y-Z)]=-[\log R(u)],\qquad
 R(u)=\left|D_*(u-x)/D_*(u-z)\right|.
\]
All denominator, twist and bad-prime terms that differ contribute only logs of positive algebraic numbers. A real period preserves the ratio in absolute value. A second period multiplies the signed holomorphic ratio by \(\exp(\pm 2\pi i(z-x)/\omega)\); this is a root of unity exactly when the difference of the centers is torsion. Thus a nontorsion displacement gives an infinite-order multiplier. If the difference is torsion then canonical heights of the two translates are equal at every point.

Only one reference representation \(T\) is needed: take \(X=T,Z=-T\). The resulting class is \([-4B(Y,T)]\), defined from heights even at the two poles of the analytic expression. It takes at least \(\lceil M/4\rceil\) values on \(A\). More generally, any affine rational \(k\)-subspace of classes receives at most \(2^{k+2}\) marks, since its inverse image under the linear map \(Y\mapsto[4B(Y,T)]\) has affine dimension at most \(k+2\). This character's occupied class count and the primitive representation count therefore differ by a factor at most four. The dimension of the linear span of all possible classes is at most the Mordell–Weil rank, which by itself does not bound occupancy.

For \(X,Z\ne O\) and \(Y\ne\pm X,\pm Z\), the exact product identity is
\[
 R(u)R(-u)=
 \left|\frac{D_*(x)}{D_*(z)}\right|^2
 \left|\frac{\wp(u)-\wp(x)}{\wp(u)-\wp(z)}\right|.
\]
For marks of common \(N=dq^3\) the fixed-curve abscissa is \(-ab/(q^2d^{2/3})\); the last ratio is rational. In the earlier four-pair fixture, in order
\[
 (10230894,11824693),\ (8518752,12818077),\
 (3515718,13891669),\ (13039368,7975069),
\]
integer arithmetic gives common cube sum \(2724248230569896697541\), four coordinate gcds of one, and the four products
\[
120977180665542,\quad109194019079904,\quad48839190753342,\quad103989859516392.
\]
With centers 2 and 3, dividing the product at mark 1 by the product at mark 4 gives exactly \(103150673268415294302393/59590096840334573206928\). This tests the algebraic cross-ratio. Algebraicity of an individual analytic branch is a different assertion and is not inferred numerically.

### Gaps

The product of the two branches removes their variable class in \(\mathbb R/\mathcal A\). The argument does not bound the number of realized classes of one branch from the prime factorization of \(N\), or the unrestricted primitive count.

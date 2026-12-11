# A rank-two denominator estimate using complex multiplication

Let \(d>0\) be cube-free and suppose the rational rank of \(F_d:u^3+v^3=d\) is two. Write \(t=\log(2d)\). Let \(m_+\) contain the prime powers of \(m\) at primes \(p\equiv1\bmod3\), and set \(L=1+\log(m_+)/t\). Use the elliptic curve \(E_d:Y^2-dY=X^3\) and \(\phi(u,v)=(-uv,u^3)\). Let \(m_b\) contain precisely the full prime powers of \(m_+\) at primes \(p\nmid d\) where \(E_d(\mathbb F_p)\) is noncyclic. Put \(L_b=\log(m_b)/t\). All split primes dividing \(d\) have cyclic local quotients at every depth.

**Theorem.** Let \(A\) be the covolume of \(\Lambda=\phi F_d(\mathbb Q)\) in the rank-two Euclidean Mordell–Weil lattice with squared norm \(\widehat h(P)/t\). Then

\[
 R(dm^3)\ll
 \sqrt L+\left(A^{-1/3}L^{1/3}+\sqrt{L_b/A}\right)\log(2L).
 \tag{1}
\]

All constants are absolute, and \(A\) has an absolute positive lower bound. In particular \(R(dm^3)\ll_C\sqrt L\) if \(L_b\le C L/\log^2(2L)\). The same conclusion holds for general \(m\) when \(A\ge c\log^2(2L)\), with a constant depending on \(c>0\). If the smaller group invariant factor at every split prime dividing \(m\) of good reduction is bounded by \(B\), the square-root upper bound holds with a constant depending only on \(B\). The general square-root lower construction over all multipliers does not specify these local groups.

## Counting local subgroups by their index

Write \(\Gamma_{p,e}=\{P\in\Lambda:P\in E_e(\mathbb Q_p)\}\), where \(E_e\) is the \(e\)-th formal subgroup. For each level \(p^e\mid m_+\) give this sublattice the weight \(\mu_{p,e}=(\log p)/t\), and write \(I_{p,e}=[\Lambda:\Gamma_{p,e}]\). Local compactness makes the index finite. Different levels may give the same sublattice, and their weights are added. The relation \(p^e\mid W(R)\) is equivalent to \(\phi(R)\in E_e\), because the reduced denominator of \(X(\phi R)\) is \(W(R)^2\). The total weight is \(L-1\). At positive rank \(F_d(\mathbb Q)\) is torsion-free, and its normalized lattice has absolute positive minimum length by the uniform height estimate in the main manuscript. [Everest, Ingram and Stevens on torsion and primitive divisors](https://arxiv.org/html/math/0703553)

For \(Z\ne O\) in \(E_d(K)\), \(K=\mathbb Q(\omega)\) with \(\omega^2+\omega+1=0\), choose in advance one prime over each split rational prime. Then

\[
 \sum_{\substack{(p,e)\\ Z\in E_e(K_{\mathfrak p})}}\mu_{p,e}
 \ll 1+\widehat h(Z)/t.
 \tag{2}
\]

Each level costs one \(\log p\) and \(-v_{\mathfrak p}(X(Z))\) is at least twice the deepest level. The corresponding valuations are included in the global height \(h(X(Z))\), with the normalization \([K:\mathbb Q]=2\). Finally \(h(X(Z))\le h(X(Z)/d^{2/3})+\tfrac23\log d=2\widehat h(Z)+O(t)\) by scaling to \(E_1\). These inequalities also hold for rational \(Z\). [Silverman, Chapter VIII §9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For \(U\ge1\) the weights of the levels of index at most \(U\) satisfy

\[
 \sum_{I_{p,e}\le U}\mu_{p,e}\ll A U^2,\qquad
 \sum_{\substack{I_{p,e}\le U\\p\nmid m_b}}\mu_{p,e}
 \ll A U^{3/2}.
 \tag{3}
\]

Choose a reduced lattice basis \(P_1,P_2\) of lengths \(\lambda_1\le\lambda_2\). Its determinant satisfies \(A\asymp\lambda_1\lambda_2\), with \(\lambda_1\gg1\). For the first inequality choose a box of \(>U\) integer linear combinations. Its difference set has \(O(U)\) vectors of squared norm \(O(AU)\). When \(U\ge\lambda_2/\lambda_1\), give the two coordinates side lengths comparable to \(1+\sqrt{AU}/\lambda_i\), taking an absolute enlargement to ensure \(>U\) points. When \(U<\lambda_2/\lambda_1\), use \(0,P_1,\ldots,\lceil U\rceil P_1\), for which \(\lambda_1^2 U^2\ll AU\). Each quotient of order \(\le U\) identifies two box points. Summing (2) over all their possible nonzero differences proves the first part of (3).

For the second part work on \(E_d(K)\). The endomorphism \([\omega](X,Y)=(\omega X,Y)\) preserves canonical height. The four points \(P_1,\omega P_1,P_2,\omega P_2\) are independent over \(\mathbb Z\). Indeed, subtracting the conjugate of a relation kills its rational coefficients and gives \((\omega-\omega^2)(b_1P_1+b_2P_2)=O\), which implies \(b_1=b_2=0\). The remaining two coefficients vanish by independence.

At every split prime, \(K_{\mathfrak p}=\mathbb Q_p\) and \([\omega]\) preserves \(E_e\) because it multiplies the formal parameter \(-X/Y\) by the unit \(\omega\). At a split prime of good reduction, \(p\ge7\) and \(E_d(\mathbb F_p)\) has order prime to \(p\). The flex \((0,0)\) is a nonzero point of order three, and the Hasse bound makes \(p\) the only possible multiple of \(p\) in the interval for the group order. The exact sequence for reduction and the formal logarithm give a cyclic kernel \(E_1/E_e\) of order \(p^{e-1}\). When \(E_d(\mathbb F_p)\) is cyclic, \(E_d(\mathbb Q_p)/E_e\) is therefore cyclic.

At a split prime \(p\mid d\), let \(s=v_p(d)\in\{1,2\}\). The model has \(v_p(\Delta)=4s<12\), hence is minimal, and its reduction \(Y^2=X^3\) is additive. Its only nonzero Weierstrass coefficient is \(a_3=-d\). Pannekoek's theorem gives \(E_0(\mathbb Q_p)\simeq\mathbb Z_p\), including \(p=7\) because \(a_6=0\) and the exceptional congruence is \(a_6\equiv14\bmod49\). Each \(E_0/E_e\) is therefore cyclic of order \(p^e\). [Pannekoek, Theorem 1 and the filtration on pages 1–2](https://arxiv.org/pdf/1211.5833#page=1)

The component group has exactly three elements. Here is a direct check on this model. Put \(T=(0,0)\); its two nonzero multiples have singular reduction. Let \(P=(x,y)\) be any other point with singular reduction, and normalize \(v_p(p)=1\). Then \(x,y,y-d\) all have positive valuation and \(y(y-d)=x^3\). Exactly one of \(y,y-d\) has valuation \(s\) and the other has larger valuation. Indeed, if their valuations were equal to some \(u\le s\), the equality \(2u=3v_p(x)\) would force \(3\mid u\), impossible for \(u=1,2\). Their minimum cannot exceed \(s=v_p(d)\), and a minimum below \(s\) would force equality. Consequently \(3v_p(x)\ge2s+1\), which gives \(v_p(x)\ge s\) for \(s=1,2\). The secant formulas give \(X(P+T)=dy/x^2\) and \(X(P-T)=-d(y-d)/x^2\). One of these has valuation \(2s-2v_p(x)\le0\), so that translate reduces to the identity or to a point with unit \(X\). It lies in \(E_0\). Thus \(E_d(\mathbb Q_p)/E_0\) is generated by the class of \(T\) and has order three. The two coprime cyclic factors show that \(E_d(\mathbb Q_p)/E_e\) is cyclic of order \(3p^e\) for every \(e\ge1\).

For each \(p\nmid m_b\) under consideration, the cyclic local quotient has a unique subgroup of each order, stable under \(\omega\). The image of \(\Lambda\) and that of \(\mathbb Z[\omega]\Lambda\) consequently have the same order \(I_{p,e}\).

For \(U\ge(\lambda_2/\lambda_1)^2\), choose a four-dimensional box with two sides comparable to \(1+(A\sqrt U)^{1/2}/\lambda_i\) for each \(i\). It has \(>U\) points, \(O(U)\) differences and squared norm \(O(A\sqrt U)\) throughout its difference set. For smaller \(U\), use only \(P_1,\omega P_1\) with side lengths of order \(\sqrt U\); the squared norm is then \(O(\lambda_1^2 U)\ll A\sqrt U\). The pigeonhole argument with these four independent directions and (2) proves the second part of (3) at every prime-power depth.

## Reciprocal squared lengths in the kernel

For any one of the sublattices \(\Gamma\), write \(a_\Gamma\) for its shortest nonzero length. The total weight of all levels with \(a_\Gamma\le s\) is \(O(s^4)\) for \(s\) above the absolute minimum length. Each such level is seen by a lattice vector of length \(\le s\), there are \(O(s^2)\) vectors, and each accounts for \(O(1+s^2)\) weight by (2). Dyadic summation with this bound and the total weight \(\le L\) gives

\[
 \sum_\Gamma\mu_\Gamma a_\Gamma^{-2}\ll\sqrt L.
 \tag{4}
\]

More generally, if total weight is \(M\) and the weight of index \(\le U\) is \(O(BU^\gamma)\), \(\gamma>1\), splitting at \((M/B)^{1/\gamma}\) or using integration gives \(\sum\mu_\Gamma/I_\Gamma\ll_\gamma B^{1/\gamma}M^{1-1/\gamma}\). This remains true when \(M<B\) because all indices are at least one. Applying (3) to the two sets of levels gives

\[
 \sum_\Gamma\mu_\Gamma/I_\Gamma
 \ll A^{2/3}L^{1/3}+\sqrt{A L_b}.
 \tag{5}
\]

A plane lattice of determinant \(A I_\Gamma\) has its points on parallel lines separated by \(A I_\Gamma/a_\Gamma\), with spacing \(a_\Gamma\) along each. A reduced basis, or \(A I_\Gamma\gg a_\Gamma^2\), shows the number of nonzero points of length at most \(z\) is \(O(z/a_\Gamma+z^2/(A I_\Gamma))\) for \(z\ge a_\Gamma\). Partial summation thus yields

\[
 \sum_{\substack{P\in\Gamma\\0<\|P\|\le T}}\|P\|^{-2}
 \ll a_\Gamma^{-2}+\frac{\log(2+T)}{A I_\Gamma}.
 \tag{6}
\]

Represented points have \(\|P\|\ll\sqrt L\). Except for \(O(1)\) short points, positivity and \(W_0^3\mid 3(U+V)\) for the nonsplit part of the reduced denominator give \(\log W_+(P)/t\gg\|P\|^2\), as proved in the main manuscript. For these points this is exactly the total weight of all levels of \(m_+\) containing \(P\). Summing (6) with weights, then substituting (4) and (5), proves (1).

If the smaller invariant factor of \(E_d(\mathbb F_p)\) divides an integer at most \(B\), adjoining \(\omega\) enlarges an image of cardinality \(I\) to cardinality at most \(BI\). Indeed both the image and its conjugate under \(\omega\) are killed by the exponent \(n\) of the image, and the local group's \(n\)-torsion has order at most \(Bn\le BI\). This uses that the formal \(p\)-power factor is coprime to the reduction order and hence does not change the smaller invariant factor. Thus (3) holds with \(A(BU)^{3/2}\) for these levels, so (1) holds with an additional factor \(B\) in front of \(A^{-1/3}L^{1/3}\). More generally a bound \(O(I^\nu)\) for the CM-closed local image, with fixed \(\nu<4/3\), saves a power over the exponent two in (3) and gives the logarithm-free conclusion if all levels satisfy it.

## Bounding the exceptional primes of one multiplier

There are further cases of the square-root bound in rank two where the smaller invariant factors can grow without bound. Keep the definitions of \(A,t,L\) and let \(h_p\) be the smaller invariant factor of \(E_d(\mathbb F_p)\) at each good split prime. For \(B\ge1\) put \(s_B=\#\{p\mid m:p\text{ good split},\ h_p>B\}\). Uniformly in the twist, in \(B\), and in every prime exponent of the multiplier, one has
\[
 R(dm^3)\ll \sqrt L+
       \bigl(BA^{-1/3}L^{1/3}+s_B\bigr)\log(2L).                     \tag{7a}
\]
In particular the sharp upper exponent \(1/2\) holds unconditionally if either of the following conditions holds, with the indicated fixed constants.

- At most \(K\sqrt L/\log(2L)\) good split primes of the multiplier have \(h_p>\max(1,L^{1/6}/\log(2L))\).
- For some fixed \(0<\delta<2/3\), every good split prime of the multiplier is at most \(L^{2/3-\delta}\). Arbitrarily high exponents are allowed.

There is a larger range for square-free multipliers. Put \(L_0=1+t^{-1}\sum_{p\mid m,\ p\text{ good split}}\log p\). If \(m\) is square-free, for every fixed \(0<\delta<7/6\) one has
\[
 \max_{p\mid m,\ p\text{ good split}}p\ \le L_0^{7/6-\delta}
          \quad\Longrightarrow\quad R(dm^3)\ll_\delta\sqrt{L_0}.       \tag{7b}
\]
Use a vacuous prime restriction if the set is empty. Under rational \(abc\), (7b) holds for arbitrary multipliers with the same \(L_0\), independent of the exponents. In the square-free case the range with exponent strictly between one and \(7/6\) permits a dense interval of split primes on a fixed twist.

**The contribution of all depths at one prime.** Fix a good split \(p\). Let \(I=[\Lambda:\Gamma_{p,1}]\) and \(b=\min_{0\ne V\in\Gamma_{p,1}}v_p(q(V))\), writing \(q\) for the Fermat denominator of the preimage. The formal logarithm embeds the first formal group isometrically in \(p\mathbb Z_p\), since \(p\ge7\). The closure of the image of \(\Gamma_{p,1}\) is \(p^b\mathbb Z_p\). An element of valuation \(b\) alone generates a dense additive subgroup there. Consequently
\[
                  I_{p,e}=I p^{\max(0,e-b)}.
\]
The shortest nonzero vector \(V\) of \(\Gamma_{p,1}\) has \(\|V\|^2\ll AI\) by the planar lattice bound. Thus (2) gives \(b\log p/t\ll AI\), since the first \(b\) levels all contain \(V\). Summing the geometric tail gives
\[
                  \sum_{e\ge1}\frac{\log p}{t I_{p,e}}
          =\frac{\log p}{t I}\left(b+\frac1{p-1}\right)\ll A.
\]
Use this separately at the \(s_B\) primes. At all remaining levels the CM estimate preceding (7a) gives \(\sum\mu/I\ll A^{2/3}B L^{1/3}\). Substitution in (4) and (6) proves (7a). The absolute lower bound for \(A\) allows the stated choice of \(B\). Bounded \(L\) is covered by lattice packing. [Formal logarithm, Chapter IV](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

**Counting primes with large \(h_p\).** At a good split prime the Frobenius is an Eisenstein integer \(\pi_p\) of norm \(p\). The group order is prime to \(p\) as above. All of \(E_d[h_p]\) is rational over \(\mathbb F_p\), since both group invariants are divisible by \(h_p\). Hence \(\pi_p-1\in h_p\mathbb Z[\omega]\). Indeed the endomorphism vanishes on the full separable \(h_p\)-torsion, so it factors through multiplication by \(h_p\). The resulting quotient belongs to the CM field and is an algebraic integer. For an integer \(h>B\), there are \(O(X/h^2)\) nonzero elements of \(h\mathbb Z[\omega]\) with complex absolute value at most \(1+\sqrt X\), including when the disk contains none. Different rational primes have different norms. Summing over all \(h>B\) gives
\[
       \#\{p\le X:p\text{ good split},\ h_p>B\}\ll X/B               \tag{7c}
\]
for \(X\ge2\), uniformly in the twist. Taking \(B=\max(1,L^{1/6}/\log(2L))\) proves the second consequence of (7a), since \(L^{-\delta}\log^2(2L)\) is bounded. [Frobenius and the Eisenstein lattice count](The%20size%20of%20primes%20new%20on%20a%20rational%20line.md#counting-the-possible-frobenius-elements)

For a numerical check on \(d=1729\), enumerating each finite group directly gave \(h_p=\gcd(x-1,y)\) for \(\pi_p=x+y\omega\) at all 77 good split primes below 1000. The largest \(h_p\) in that range was 21 at 421. At 157 the group is \((\mathbb Z/12)^2\). For the subgroup generated by \(U=(1,12)\), \(V=(9,10)\) on the Fermat curve, its image there has order four as computed below. The denominators of \(U-2V\) and \(4V\) are respectively 240681 and 8039730003652351, both of exact depth one. Thus its successive indices at this prime are exactly \(4\cdot157^{e-1}\), even though the ambient reduction has two large invariant factors.

**Square-free weights.** At every sufficiently high positive point of a square-free multiplier, good split primes have total log weight \(\gg H(P)\). The split part carries \(\ge 2H(P)/3-O(t)\), and removing primes dividing \(d\) costs at most \(\log d\) for a square-free denominator. Under \(abc\) the good split primes of exact exponent one already have that lower bound up to a smaller absolute constant, for arbitrary positive high points. The points of \(H(P)\le Ct\) contribute \(O(1)\) by planar packing, with \(C\) fixed. We can therefore use (4) and (6) with just the first levels at the good split primes of \(m\), with total weight \(L_0-1\), and all represented norms \(\ll\sqrt{L_0}\). [Split and exponent-one weights](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

Set \(X=\max(2,L_0^{7/6-\delta})\) and \(B=\max(1,L_0^{1/6}/\log(2L_0))\). By (7c), all the levels with \(h_p>B\) together have weight at most \(M\ll X\log(2X)/(Bt)\ll_\delta L_0/\log^2(2L_0)\). Their weight at index at most \(u\) is also \(O(Au^2)\) by (3). Splitting the reciprocal-index integral at \(\sqrt{M/A}\) gives \(\sum\mu/I\ll\sqrt{AM}\). The other first levels contribute \(O(A^{2/3}B L_0^{1/3})\). Now (4) and (6) give (7b).

## What remains at the other primes

The maximal local enlargement occurs for a subgroup generated by genuine primitive representations. On \(F_{1729}\) take \((1,12),(9,10)\). On \(E_{1729}\) their images modulo \(157\) are \(P=(145,1)\) and \(Q=(67,101)\), with equation \(Y^2-2Y=X^3\). The tangent slope at \(Q\) is \(43\), giving \(2Q=P\), while \(P\) is a nonzero point of order two. The rational image generated by \(P,Q\) thus has order four. A choice of \(\omega\bmod157\) is \(12\). Consequently \(2\omega Q=\omega P=(13,1)\), distinct from \(2Q\). The two cyclic subgroups of order four generated by \(Q,\omega Q\) intersect trivially, so their CM closure has order sixteen. The statement concerns this explicit rational subgroup.

On a general split prime the rational reduction subgroup can be a cyclic subgroup of a noncyclic ambient group. The \(\mathbb Z[\omega]\)-module it generates may have cardinality as large as its order squared, so the four-dimensional pigeonhole estimate alone cannot give the second bound in (3). Existing lower bounds on the sizes of reduced rational subgroups hold for a density-one set of primes and do not control every multiplier's exceptional prime powers. Primitive divisors of \(W(nP)\) can recur on other, independent rational directions. The sharp rank-two upper bound for arbitrary multipliers and a rank-independent exponent for all ranks remain open here. [Akbary and Murty, Theorem 1.3](https://www.cs.uleth.ca/~akbary/npr2.pdf) · [Everest and Shparlinski on translates](https://arxiv.org/abs/math/0404129)

## Allocating weight among kernels with a fixed finite quotient

The small remaining range of indices admits a separate estimate which uses the represented points themselves. Put \(\ell=\log(3L)\) and retain the levels at primes dividing \(m_b\) with

\[
 \sqrt{L/A}/\ell\ \le I_{p,e}\le\sqrt{L/A}\,\ell .
 \tag{8}
\]

For each pair \(a\mid b\), let \(L_{a,b}\) be the sum of these levels' weights for which \(\Lambda/\Gamma_{p,e}\simeq\mathbb Z/a\mathbb Z\times\mathbb Z/b\mathbb Z\). Write \(\sigma_{-1}(q)=\sum_{g\mid q}g^{-1}\). Then

\[
 R(dm^3)\ll\sqrt L+
 \left(\sum_{a\mid b,\,L_{a,b}>0}
 L_{a,b}^{1/4}\sqrt{\frac{\sigma_{-1}(b/a)}a}\right)^2 .
 \tag{9}
\]

To restrict to (8), the low-index first bound in (3) gives \(\sum_{I<U}\mu/I\ll AU\); the high-index contribution satisfies \(\sum_{I>V}\mu/I\le L/V\). With the two cutoffs in (8) their combined contribution to (6), after summing over levels, is \(O(\sqrt L)\), using (4) and \(A\gg1\). The previously treated levels at \(p\nmid m_b\) contribute \(O(\sqrt L)\) by the sharper estimate (3). Thus the represented vectors receiving at least a fixed positive fraction of their squared norm from these omitted levels number \(O(\sqrt L)\). Every other represented vector above an absolute lower length has \(\sum_{a,b} f_{a,b}(v)\ge c\|v\|^2\) for an absolute \(c>0\), where \(f_{a,b}(v)\) is the weight of its retained levels of type \((a,b)\).

Fix a type, set \(q=b/a\), and write \(M=L_{a,b}\). Each associated sublattice is \(aH\), with \(H\subset\Lambda\) having cyclic quotient of order \(q\), by Smith normal form. In particular \(a\) divides both coordinates of every vector \(v\) it contains. Write \(v=au\) in a fixed basis and \(g=\gcd(u_1,u_2,q)\). The reduction of \(H\) modulo \(q\) is a line generated by a unimodular vector. Its reduction modulo \(q/g\) is a line of the same kind, and \(u/g\) is unimodular modulo \(q/g\). The membership \(u\in H\) is equivalent to equality of these two projective directions modulo \(q/g\). For modulus one there is just one direction. Consequently, for each fixed \(g\mid q\), the possible directions partition all the kernels of this type into disjoint sets. Every vector of one direction and this \(g\) receives exactly the total mass \(w\) of its set.

For \(0<\theta\le1\), count vectors with \(f_{a,b}(v)\ge c\theta\|v\|^2\). Each vector in a set of mass \(w>0\) belongs to the intersection of all its kernels. Every nonzero vector of that intersection has squared length \(\gg w\) by (2) and the positive absolute minimum length in \(\Lambda\). The candidate vectors lie in a ball of squared radius \(O(w/\theta)\), so planar packing bounds their number by \(O(1/\theta)\). Their total squared norm is \(O(w/\theta^2)\). Sum over the disjoint sets to bound the total squared norm, for fixed \(g\), by \(O(M/\theta^2)\). All these distinct nonzero vectors also lie in \(ag\Lambda\). The sum of the squared norms of \(j\) such vectors is \(\gg (ag)^2 j^2\), by packing. Thus at most \(O(\sqrt M/(ag\theta))\) of them occur. Summing in \(g\) gives \(O(\sqrt M\,\sigma_{-1}(q)/(a\theta))\).

Now give the nonempty types positive shares \(\theta_{a,b}\) summing to one. Every counted vector exceeds the corresponding threshold for at least one type. Taking the shares proportional to \(L_{a,b}^{1/4}\sqrt{\sigma_{-1}(b/a)/a}\) proves (9).

For example, if there are at most \(K\) retained quotient orders and all retained quotients are cyclic, (9) gives

\[
 R(dm^3)\ll \sqrt L\left(1+K^{3/2}\log\log(9L)\right).
\]

Indeed each order is \(O(\sqrt L\log(3L))\). The estimate \(\sigma_{-1}(q)\ll\log\log(3q)\) follows by splitting its Euler product at \(\log(3q)\) and using Mertens' product formula below the split. If there are at most \(K\) retained quotient orders and each has at most \(s\) distinct prime divisors, then \(R(dm^3)\ll_{K,s}\sqrt L\), allowing noncyclic rational and ambient reduction groups. For fixed order \(n=ab\), the possible \(a\) satisfy \(a^2\mid n\), and \(\sum_{a^2\mid n}a^{-1/2}\le(1-2^{-1/2})^{-s}\), while \(\sigma_{-1}(b/a)\le2^s\). Summing the resulting fourth roots of the weight over the \(K\) orders costs at most \(K^{3/4}\) before squaring. In particular, one common prime-power index, of arbitrary size and depth, has an absolute square-root bound.

A noncyclic rational reduction occurs on the same genuine points at \(d=1729\). Modulo \(61\), their images are \(P=(49,1)\), \(Q=(32,58)\), with \(2P=(19,41)\) and \(2Q=(39,41)\). These are distinct nonzero points of order two since \(2\cdot41\equiv1729\bmod61\). Hence \(P,Q\) generate a subgroup of order sixteen isomorphic to \((\mathbb Z/4\mathbb Z)^2\). The good-reduction group has order \(48\): its order is divisible by sixteen and three and must lie in the Hasse interval about \(62\). The isogeny \(\phi\) over \(\mathbb F_{61}\) has all three kernel points over this field because \(61\equiv1\bmod3\). The two isogenous elliptic curves have the same finite-field order, so the entire rational reduction image of \(\Lambda\) has order sixteen and equals the displayed subgroup. Formula (9) therefore applies to quotient types that occur arithmetically and have both invariant factors greater than one.

## The sharp denominator cost of a translated net in any rank

Fix \(d\) and \(k\ge1\) independent directions \(P_1,\ldots,P_k\in F_d(\mathbb Q)\). For a rational point \(T\), let

\[
 \mathcal B(T,J)=\left\{T+\sum_{i=1}^k j_iP_i:0\le j_i<J\right\}.
\]

Let \(m(T,J)\) be the least common multiple of the reduced denominators of its positive points. Put \(H(T)=\widehat h(\phi T)\). Then, uniformly in **every** rational translate \(T\) and every sufficiently large integer \(J\),

\[
 \log m(T,J)\asymp_{d,P_1,\ldots,P_k}J^k\bigl(H(T)+J^2\bigr).
 \tag{7}
\]

The upper bound follows from \(\log W(P)\ll_d 1+H(P)\) and the triangle inequality for \(\sqrt H\). In fact the lower bound holds for every subset \(S\) of positive points in the box with \(|S|\ge\eta J^k\), with a constant depending also on \(\eta>0\).

To prove the latter assertion, first discard the points with \(\sqrt{H(P)}<c_\eta(\sqrt{H(T)}+J)\). When \(\sqrt{H(T)}\) is larger than twice the diameter of the box, every point has at least half this norm. Otherwise the box lies in the affine span of a fixed \(k\)-dimensional lattice, and any ball of radius \(c_\eta(\sqrt{H(T)}+J)\) contains \(O_{P_i}((1+c_\eta J)^k)\) of its points. Take \(c_\eta>0\) small so that at least \(\eta J^k/2\) points survive. Subdivide the original coefficient box into subboxes of side at most \(\delta J\). Some subbox contains at least \(c_k\eta(\delta J)^k\) surviving points. Call their set \(S_0\).

For positive \(P\), \(\log W(P)=H(P)+O_d(1)\), so the sum of these logarithms over \(S_0\) is \(\gg_{\eta,d,P_i}(\delta J)^k(H(T)+J^2)\). For each prime-power level present in \(S_0\), choosing one member in its formal subgroup and subtracting it from the others gives distinct nonzero differences at that level. Consequently

\[
 \log\operatorname{lcm}_{P\in S_0} W(P)
 \ge\sum_{P\in S_0}\log W(P)
 -\sum_{D\in(S_0-S_0)\setminus\{O\}}\log W(D).
\]

All differences are integer combinations of the \(P_i\) with coefficients of size \(\le\delta J\), so this last sum is \(O_{d,P_i}((\delta J)^k(1+\delta^2J^2))\). Choose \(\delta>0\) sufficiently small in terms of the preceding constants. This gives the required lower bound for all sufficiently large \(J\).

Finally, the full translated box contains a fixed positive fraction of positive points. The real group is a circle; positive points contain a fixed open arc. Every nontrivial character has box average bounded in modulus by the geometric average in the first direction, which tends to zero because \(P_1\) has infinite order. Translation only multiplies this average by a unit-modulus scalar. Approximating the arc from below by a continuous function and then by trigonometric polynomials gives the lower density uniformly in \(T\). This proves (7).

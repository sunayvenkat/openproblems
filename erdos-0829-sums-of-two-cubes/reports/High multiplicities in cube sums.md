# Counting representations by two and three cubes

Let \(U(n)\) count the unordered pairs \(1\le a\le b\) with \(a^3+b^3=n\). Erdős asked whether the ordered count is \(O((\log(2n))^C)\) for some absolute \(C\). Ordering and allowing zero change the count from \(2U(n)\) by at most two. Every large binary multiplicity forces a quantitative supply of squarefree three-cube targets whose representations share their largest coordinate. An exponential tail at sufficiently high fixed multiplicities would settle the problem for every \(n\). At multiplicity two we prove that the proposed normalization already diverges. A separate genus-five argument gives a pointwise upper bound outside a single quantified set of cube-free cores. The unrestricted upper bound remains open. [Erdős problem 829](https://www.erdosproblems.com/829)

## One binary fiber forces a limiting density

For \(k\ge1\), let \(b(k)\) be the largest number of representations \(k=x^3+y^3+t^3\) with \(1\le x\le y<t\) and the **same** \(t\). Set \(b(k)=0\) if there are none. Write \(\mathcal A_\eta(X)\) for the squarefree \(k\in[X/8,X]\) whose prime factors all exceed \(X^\eta\), and put
\[
D_\eta(j)=\liminf_{X\to\infty}\frac{\log X}{X^{2/3}}
        \#\{k\in\mathcal A_\eta(X):b(k)\ge j\}.
\]

**Theorem 1.** There are absolute \(\eta,c>0\) with the following property. Write \(n=dm^3\) with \(d\) cube-free, let \(e=\prod_{p\mid n,\ 3\mid v_p(n)}p\), and put \(H=\log(3n)\). If \(U(n)>0\), then
\[
             D_\eta(U(n))\ \ge\ c\,w(n),\qquad
 w(n)=\frac{\varphi(e)/e}{n^{1/3}\log(3d)}
       \gg \frac{1}{n^{1/3}H(1+\log H)} .                                \tag{1}
\]
For squarefree \(n\) this weight is \(1/(n^{1/3}\log(3n))\). There is also a finite, uniform version. Put \(A=\log(3d)e/\varphi(e)\). For an absolute sufficiently large \(C_0\),
\[
 X\ge C_0 n^2 A^6\quad\Longrightarrow\quad
 \#\{k\in\mathcal A_\eta(X): b(k)\ge U(n)\}\gg \frac{X^{2/3}}{\log X}\,w(n).
\]
In particular, it would suffice to prove that for some \(a,\delta,C>0\) and every sufficiently large **fixed** integer \(j\),
\[
                            D_\eta(j)\le C e^{-a j^\delta}.                 \tag{2}
\]
Indeed, substituting \(j=U(n)\) gives \(aU(n)^\delta\le \frac13\log n+\log H+\log(1+\log H)+O(1)\). An upper bound along a different unbounded sequence of \(X\) for each \(j\) suffices. Inequality (2) is an open analytic hypothesis.

**Proof of (1).** Set \(\theta=\sqrt[3]n,\ T=X^{1/3},\ V=T/\theta\). Use integers
\[
           T/2<t\le3T/4,\qquad V/8<u\le V/4,\qquad k=t^3+nu^3 .
\]
Then \(X/8<k<X\). Each original pair gives \((ua,ub,t)\) with \(t>ub\), so \(b(k)\ge U(n)\). Squarefreeness of \(k\) makes these ternary triples primitive even when an original pair has a common divisor. The rest of the proof counts distinct eligible \(k\). This box and the large-square argument also appear in the earlier transfer. [Earlier transfer, Theorem 3](<Divisor classes of elliptic differences.md>)

For \(p\nmid3n\) let \(\nu_p\) be the number of roots of \(r^3=-n\bmod p\). The local density of \(p\mid k\) is \(g(p)=[1+(p-1)\nu_p]/p^2\). For \(p\mid3n\) it is \(1/p\). Thus \(g(p)\le3/p\). The number of residue pairs modulo squarefree \(a\) with \(a\mid k\) is \(\rho(a)=\prod_{p\mid a}p^2g(p)\le a3^{\omega(a)}\). The error in counting these pairs in the box is \(O(\rho(a)(T/a+1))\). Summation to \(T^{1/3}\) costs \(T^{4/3+o(1)}\). The lower-bound fundamental lemma, with dimension at most three and sufficiently small absolute \(\eta\), leaves \(\gg TV\prod_{p\le z}(1-g(p))\) pairs, up to this error, at \(z=X^\eta\). [Fundamental lemma of the sieve](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf#page=3)

Fermat's theorem for exponent three makes \(n\) a noncube, so \(K=\mathbb Q(\theta)=\mathbb Q(\sqrt[3]d)\) has degree three. At \(p\nmid3n\) the number of degree-one primes above \(p\) is \(\nu_p\), and \((1-g(p))\zeta_{K,p}(1)=1+O(p^{-2})\) with an absolute constant. At \(p\mid n\) with \(3\nmid v_p(n)\), the valuation of \(\theta\) forces total ramification, so this factor is exactly one. At the other bad primes it is at least \(1-1/p\). Put \(\sigma=1+1/\log z\). The product of the local zeta factors at \(1\) through \(z\) is \(O(\zeta_K(\sigma))\), uniformly in \(K\). Indeed the change of logarithm costs \(O(1+\sum_{p\le z}(p^{-1}-p^{-\sigma}))=O(1)\), using \(\sum_{p\le z}(\log p)/p\ll\log z\). Consequently
\[
                 \prod_{p\le z}(1-g(p))\gg\frac{\varphi(e)/e}{\zeta_K(\sigma)}
                            \gg\frac{1}{A\log z}.
\]
The prime \(3\) costs at most an additional absolute factor.

For the last inequality, put \(E=\mathbb Q(\sqrt{-3})\). Induction from a nontrivial cubic character of \(\operatorname{Gal}(KE/E)\) gives \(\zeta_K(s)=\zeta(s)L_E(s,\chi)\). The conductor \(\mathfrak f\) satisfies \(\mathfrak f^2=\operatorname{disc}(KE/E)\mid(27d^2)\), so \(Q=N\mathfrak f\le27d^2\). In the Eisenstein principal ideal ring, evaluate \(\chi\) at generators and extend it by zero on nonunits modulo \(\mathfrak f\). Its sum over one period vanishes. A disk of radius \(\sqrt x\) meets \(O(1+\sqrt{x/Q})\) boundary period cells, each containing \(Q\) lattice points. Thus the partial ideal character sum is \(O(Q+\sqrt{xQ})\), with six generators per ideal. The absolute sum of reciprocal ideal norms through \(Q\) is \(O(\log(2Q))\) by disk area. Partial summation above \(Q\) costs \(O(1)\), uniformly for real \(1\le s\le2\). Hence \(|L_E(s,\chi)|\ll\log(3d)\), and \(\zeta(\sigma)\ll\log z\). [Artin factorization for non-Galois cubics, Proposition 3.1](https://link.springer.com/article/10.1007/s00222-025-01373-6) · [Conductor–discriminant formula](https://people.math.osu.edu/cogdell.1/Artin-www.pdf#page=15)

To remove squares \(p^2\mid k\) with \(p>z\), first discard pairs with \(p\mid(t,u)\), or with \(p\mid(t,n)\). These cost \(O(TV(1+\omega(n))/z)\). At each remaining \(p^2\mid k\), \(u\) and \(n\) are units modulo \(p\). There are at most three choices \(t\equiv \xi u\bmod p^2\) by Hensel lifting. In the coordinates \((t,\theta u)\) each such lattice has determinant \(\theta p^2\) and shortest nonzero length \(\gg p^{2/3}\). Indeed \(t^3+nu^3\) is then a nonzero multiple of \(p^2\), of absolute value at most twice the cube of that length. The planar lattice count is \(O(1+T/p^{2/3}+T^2/(\theta p^2))\). Summing over primes \(p\le T^{3/2}\) by Chebyshev's bound gives \(O(T^{3/2}/\log T+TV/z)\). Relative to the sieve main term, the first error is \(O(An^{1/3}/\sqrt T)\), small at the stated threshold. The remaining errors, including \(T^{4/3+o(1)}\), are negligible uniformly there since \(A\ll(\log X)^2\) and \(TV\gg T^{3/2}\).

Finally \(t+u\theta\) has norm \(k\). A squarefree \(k\) has at most \(3^{\omega(k)}\) integral ideals of norm \(k\), bounded in terms of \(\eta\) by roughness. Positive real generators from this box lie between \(k^{1/3}\) and \((4k)^{1/3}\). Two generators of the same ideal differ by a norm-one unit with bounded real absolute value and reciprocal, whose two complex conjugates have equal modulus. Northcott's theorem bounds uniformly the number of such units of degree at most three. This bounds repetitions and proves (1).

The exponent in a possible tail has a constraint already. The fixed Fermat cubic of Elkies and Rogers with eleven independent rational points supplies, for each large \(j\), an input \(n\) with \(U(n)\ge j\) and \(\log n\ll j^{13/11}\). In a box of side \(J\) in their span, \(\gg J^{11}\) points lie on a positive real arc disjoint from its inverse. This follows by equidistribution in one nontorsion direction, uniformly in a translation of the arc. Each point has canonical height \(O(J^2)\), hence logarithmic denominator \(O(J^2)\) on this fixed curve. Clearing the denominators costs \(O(J^{13})\) in \(\log n\). Take \(J\asymp j^{1/11}\) with a sufficiently large constant. Inequality (1) then yields \(D_\eta(j)\gg\exp(-C_1 j^{13/11})\), ruling out \(\delta>13/11\) in (2). [Elkies–Rogers, §5](https://arxiv.org/pdf/math/0403116#page=10)

## Different cube classes contribute separately

**Theorem 1a.** For every finite collection \(\mathcal N\) of distinct cube-free cores represented by inputs \(n_d\) with \(U(n_d)\ge j\),
\[
                    D_\eta(j)\ \ge\ c\sum_{d\in\mathcal N} w(n_d).
\]
At level two one has the quantitative result
\[
                       \#\{k\in\mathcal A_\eta(X):b(k)\ge2\}\gg X^{2/3}
                       \quad\text{for all sufficiently large }X.          \tag{3}
\]
In particular \(D_\eta(2)=+\infty\), so imposing a finite upper tail starting at \(j=2\) would be false.

For two contributing inputs \(n,n'\) from different cores, a common target gives \(t^3+nu^3=t'^3+n'u'^3\) with all coordinates \(O(X^{1/3})\). This smooth diagonal cubic surface has no rational line. The three pairings that describe its lines would require \(n/n'\) to be a rational cube, or \(n\) and \(n'\) both to be cubes. A nonrational line has at most one rational projective point. Salberger bounds the rational points of height at most \(B\) off the lines on a smooth degree-\(h\) surface in \(\mathbb P^3\) by \(O_h(B^{3/\sqrt h}(\log B)^4+B)\). Since \(3/\sqrt3<2\), there are \(o(X^{2/3}/\log X)\) common targets, even after summing over common contents. Subtract the pairwise intersections for each fixed finite collection before taking the liminf. [Salberger, Theorem 0.5 and Corollary 0.7](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/plms.12508)

For (3), the binary sextic
\[
F(r,u)=7(13u^2+114ru+252r^2)(19u^2+138ru+252r^2)(u^2+6ru+12r^2)
\]
has two distinct positive cube pairs throughout \(R\le r,u\le2R\). Their first coordinates are \(u^2+26ru+84r^2\) and \(9u^2+58ru+84r^2\), and their sums are the respective first two quadratic factors. Write \(cR^6\le F\le CR^6\) there. The three factors are squarefree and pairwise coprime as polynomials. [Earlier polynomial identities and resultants](<Divisor classes of elliptic differences.md>)

For instance \(F(1,1)=20{,}616{,}463\) gives the prime target
\[
        41{,}187{,}287=111^3+268^3+274^3=151^3+258^3+274^3 .
\]

Take geometrically spaced sizes \(R\) with \(X^{1/20}\le R^6\le X^{1/10}\) and disjoint intervals \([cR^6,CR^6]\). There are \(\gg\log X\) such sizes. Set \(T=X^{1/3},\ V=T/(8C^{1/3}R^2)\), take \(T/2<t\le3T/4,\ V<v\le2V\), and put \(k=t^3+F(r,u)v^3\). In each four-dimensional box of volume \(\asymp T^2\), \(k\in[X/8,X]\) and both representations use \(t\) as strict largest coordinate.

Sieve the joint conditions \(p\mid k\) or \(p^2\mid F\). Outside a fixed set of primes their union has density \(1/p+O(p^{-3/2})\). For an inert prime the cube map is bijective. For a split prime use a cubic character \(\chi\). Averaging the number of cube roots of \(-F(r,u)\) costs an error \(O(p^{-1/2})\) by Weil's bound on \(\sum_x\chi(F(x,1))\), since the sextic has six simple roots and \(u^6\) is a cube. Counting \(v=0\) separately gives the asserted density for \(p\mid k\). The additional condition \(p^2\mid F\) has density \(O(p^{-2})\) by the simple roots and the possibility \(p\mid(r,u)\). At every prime the choice \((r,u,t,v)=(0,1,1,0)\) ensures positive local survival because \(F(0,1)=1729\) is squarefree. For a squarefree modulus \(l\) the conditions are periodic modulo \(l^2\). The box-count error is \(O(T^2 l^2/R)\) when \(l^2\ll R\), by counting residue cells and using that the shortest side has length \(R\). At level \(Q_0=X^{1/2000}\) the sum is \(O(T^2 Q_0^3/R)\). The dimension-one lower sieve therefore leaves \(\gg T^2/\log X\) parameters per box at \(z=X^\eta\) after taking \(\eta\) sufficiently small. [Weil's character-sum bound, Theorem 11.23](https://people.math.ethz.ch/~kowalski/ik-ant-exp-sums.pdf#page=23) · [Fundamental lemma](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf#page=3)

Large squares are negligible. For \(p>z\), nonprimitive parameters or \(p^2\mid F\) cost \(O((R^2/z+R)TV)\). For primitive parameters such a \(p\) is \(O(R)\), since it squares into one quadratic factor. Each lifted projective root gives an index-\(p^2\) lattice with \(O(1+R^2/p^2)\) primitive vectors in the box. This follows from the successive minima when two independent vectors occur, and otherwise there are at most two primitive vectors. For each source \(n=F(r,u)\), the large-square estimate for \(k\) from Theorem 1 costs \(O(T^{3/2}+TV(1+\omega(n))/z)\). Summing over \(O(R^2)\) sources costs \(o(T^2/\log X)\), since \(R^2\le X^{1/30}\).

It remains to count distinct values. The equality \(F(r,u)=F(r',u')\) defines a smooth sextic surface. Salberger's bound and summation over contents give \(O(R^{3/\sqrt6}(\log R)^4+R\log R)\) integer coincidences off its lines. Discard their first parameter pairs. Also discard the \(O_F(R)\) pairs on the projections of lines whose projection onto the first two affine coordinates has rank at most one. These deletions cost \(o(T^2/\log X)\) quadruples. Every remaining parameter has \(O_F(1)\) partners with the same \(n\), since each full-rank line gives at most one and there are finitely many lines. For each \(n,k\), the norm argument for (1) bounds the multiplicity in \((t,v)\). Thus every box supplies \(\gg T^2/\log X\) distinct pairs \((n,k)\).

All selected \(n\) are squarefree and the blocks have disjoint source ranges. There are \(O(X^{1/30})\) possible \(n\) in total by the parameter count. For distinct sources the smooth cubic intersection estimate above is uniform, and costs \(O(X^{1/\sqrt3}(\log X)^4)\) common targets per pair. Their total cost is \(O(X^{1/15+1/\sqrt3}(\log X)^4)=o(X^{2/3})\). Summing over the \(\gg\log X\) boxes proves (3). [Salberger's uniform surface theorem](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/plms.12508)

## Prime targets retain the common largest coordinate

**Theorem 2.** Fix \(n\) with \(U(n)>0\). For a fixed modulus \(q\), let \(c\bmod q\) be any invertible value of \(t^3+nu^3\bmod q\). For all sufficiently large \(X\) there are at least \(X^{2/3-o_{n,q}(1)}\) primes \(p\in[X/2,X]\) in that class with \(b(p)\ge U(n)\). Furthermore, given just \(j\ge1\) and \(q\), the bound \(X^{2/3-o_{j,q}(1)}\) holds for \(b(p)\ge j\) in every reduced class, excluding \(c\equiv\pm4\bmod9\) if \(9\mid q\). Those two classes are locally impossible for three cubes.

For the first assertion choose an integer \(L>\sqrt[3]n\). The binary cubic \(F(x,y)=(x+Ly)^3+ny^3\) is irreducible. Prescribe classes of \(x,y\bmod q\) realizing \(c\). No prime divides every value on this progression. At primes of \(q\) all values are units, and at every other prime one can arrange \(x+Ly=1,\ y=0\). Heath-Brown and Moroz's theorem counts **distinct primes** of this polynomial on a shrinking square in the positive quadrant. Choosing its center so the leading term is \(3X/4\) places all values in the stated interval. Each prime has \(u=y,\ t=x+Ly>u\sqrt[3]n\), as required. The theorem allows its constants, logarithmic loss and onset to depend on the fixed polynomial. [Heath-Brown–Moroz, Theorem 2 and its box](https://ora.ox.ac.uk/objects/uuid%3Af9bbed32-c170-427e-b683-8fd72a426827/files/m98f5c889f0f41496bdbd5f3cfca2b711#page=2)

For the progression assertion choose \(T>1\) divisible by \(3\) and all prime factors of \(q\) other than \(7\), with \(T\equiv1\bmod7\) if needed. Write \(N=1+T^3\). On \(F_N:x^3+y^3=N\), \(P=(1,T)\) has infinite order. Good primes \(\ell\equiv2\bmod3\) have \(\#F_N(\mathbb F_\ell)=\ell+1\). Torsion reduction and Dirichlet's theorem imply that rational torsion has order dividing six. The 3-division polynomial on \(Y^2=X^3-432N^2\) requires \(X=0\), which has no real ordinate, or \(X^3=1728N^2\), equivalent to \(N\) being a cube. Finally \(P\) is distinct from its inverse \((T,1)\). Choose \(D>0\) so that the progression \((1+Dk)P\) stays in an integral affine neighborhood of \(P\) at every prime of \(q\). This is possible by finite index of open subgroups locally. On the connected real curve, choose \(j\) members on a positive arc disjoint from its inverse. Their common denominator \(m\) is coprime to \(q\). Thus \(n=Nm^3\) has \(U(n)\ge j\), and the local values of the binary cubic for \(n\) and for \(N\) coincide modulo \(q\). [Silverman, Chapters V–VII](https://doi.org/10.1007/978-0-387-09494-6)

At primes \(\ell\equiv2\bmod3\), the cube map on units modulo every \(\ell\)-power is bijective. At split \(\ell\ge13\) the smooth cubic \(t^3+Nu^3=cz^3\) has more than three points by Hasse's bound and at most three at infinity, so an affine solution lifts. At \(7\), residues \(0,\pm1\) plus \(0,\pm2\) cover the field. At \(3\) the unit cubes in \(\mathbb Z_3\) are exactly the classes \(\pm1\bmod9\). Since \(N\equiv1\bmod9\), choosing \(u=0\) or \(u=\pm1\) reaches the admissible unit classes. The Chinese remainder theorem and the first assertion finish the proof.

For example, the prime \(127241889823=3988^3+9^3\cdot87539319\) has the three triples \((1503,3924,3988),(2052,3807,3988),(2295,3726,3988)\). Enumeration of every largest coordinate gives \(b(p)=3\), attained only at \(3988\). [Exact verification](../code/verify-high-multiplicities.py)

For fixed \(j\ge2\) the conjectural Manin exponent on the **one fixed** surface \(x_1^3+x_2^3=x_3^3+x_4^3\) would give the matching upper exponent \(2/3\). Each selected \(t\) yields at least \(\binom j2\) distinct off-line solutions of height \(O(X^{1/3})\). Distinct positive unordered rows exclude the coordinate-swap and opposite-coordinate lines. Heath-Brown's bound \(O_\epsilon(B^{4/3+\epsilon})\), summed over \(O(X^{1/3})\) choices of \(t\), gives \(O_\epsilon(X^{7/9+\epsilon}/[j(j-1)])\) targets even without primality. The conjectural \(O_\epsilon(B^{1+\epsilon})\) gives \(2/3+\epsilon\) in the numerator. Summing over common contents preserves these upper exponents. The conjectural power of \(X\) alone leaves the decay in (2) open. [Heath-Brown, Theorem 1](https://doi.org/10.4064/aa-79-1-17-30)

## Four divisor sums constrain entire cube classes

Write \(\operatorname{core}(n)=d\) for the unique cube-free integer such that \(n=dm^3\). Let \(\tau(v)\) count the positive divisors of \(v\).

**Theorem 3.** For every integer \(G\ge1\) there is a set \(\mathcal E(G)\) of cube-free positive integers, independent of \(n\), with
\[
 |\mathcal E(G)|\le B(G):=\exp\!\left(C\frac{\log(2G)}{\log\log(3G)}\right),
 \qquad
 \operatorname{core}(n)\notin\mathcal E(G)
 \ \Longrightarrow\ U(n)\le3\,\tau\bigl(n/\gcd(n,G)\bigr),                \tag{4}
\]
where \(C\) is absolute. This applies to arbitrary \(n,G\).

For a represented coordinate sum \(s=a+b\), the identity \(3sab=s^3-n\) gives \(s\mid n\) and determines the unordered pair from \(n,s\). Group the sums by \(v=s/\gcd(s,G)\). At every prime the exponent of \(v\) is \(\max(v_p(s)-v_p(G),0)\), hence \(v\mid n/\gcd(n,G)\).

If a group contains four distinct sums, write them as \(m_0 u_1,\ldots,m_0 u_4\) in increasing order with \(\gcd(u_1,\ldots,u_4)=1\). Each \(u_i\mid G\), since the unnormalized ratios \(s_i/v\) already divide \(G\). With \(T=4n/m_0^3,\ y_i=(a_i-b_i)/m_0\), the four coordinates satisfy
\[
                     y_i^2=(T-u_i^3)/(3u_i),\qquad 1\le i\le4.            \tag{5}
\]
For fixed \(\mathbf u\), any such rational tuple determines the cube class of \(n\) from \(T/4\). No pairwise coprimality of original summands enters.

Over the \(T\)-line the four squareclasses are geometrically independent, by their valuations at the four distinct simple roots \(u_i^3\). The degree-16 cover has inertia two at each root and at infinity, and is unramified elsewhere. At infinity the four linear factors have the same ramified squareclass over the geometric local field. Riemann–Hurwitz gives \(2g-2=-32+5\cdot8=8\), so its smooth projective model has genus five. For the five subsets \(S\subset\{1,2,3,4\}\) of size three or four, the functions \(T,\prod_{i\in S}y_i\) give elliptic quotients. Each has rational branch points and full rational 2-torsion. Their pulled-back differentials transform by five distinct sign characters and span the five-dimensional differential space. The Jacobian is therefore isogenous over \(\mathbb Q\) to the product of the five elliptic curves. [Stoll, diagonal genus-five curves](https://mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf)

These quotients have good reduction away from the primes of \(\Delta_{\mathbf u}=6\prod_i u_i\prod_{i<j}|u_i^3-u_j^3|\). Full rational 2-torsion puts each 2-descent in two rational squareclass groups unramified away from those primes and infinity. Their ranks are \(O(1+\omega(\Delta_{\mathbf u}))\). The uniform Mordell–Lang theorem of Dimitrov, Gao and Habegger now bounds the number of rational tuples by \(C_0^{1+\omega(\Delta_{\mathbf u})}\). If a curve has no rational points it contributes no core. Since \(\Delta_{\mathbf u}\le(2G)^{O(1)}\), its number of distinct prime factors is \(O(\log(2G)/\log\log(3G))\). The number of choices of \(\mathbf u\) is at most \(\tau(G)^4\), also bounded by \(B(G)\) after adjusting the absolute constant. Summing gives (4). [Dimitrov–Gao–Habegger, Theorem 1.1](https://annals.math.princeton.edu/2021/194-1/p04) · [Silverman, Chapter X](https://doi.org/10.1007/978-0-387-09494-6)

There is a quantitative bound on repeated occurrences. Choose at most one \(n_d\) per cube-free core and put \(V_d=\tau(n_d/\gcd(n_d,G))\). Then
\[
                       \sum_d\frac{(U(n_d)-3V_d)_+^4}{24V_d^3}\le B(G).  \tag{6}
\]
Within a group of \(r\) sums there are \(\binom r4\ge(r-3)_+^4/24\) four-subsets. For the fixed \(n_d\), a normalized tuple in (5) recovers \(m_0^3=4n_d/T\) and so its four-subset. Across different cores \(T/4\) distinguishes them. Summing the fourth-power inequality over groups and applying convexity gives (6).

For example \(n=6963472309248\) has exactly four positive pairs. Their sums have \(m_0=48\) and ratios \(448,508,589,624\). In increasing-sum order the absolute values of \(y_i\) are \(2777/8,563/2,164,827/12\). Thus rational \(y_i\) in (5) matter even for positive integer inputs. [Exact divisor and genus-five checks](../code/verify-high-multiplicities.py)

For \(X\) large take \(G=\operatorname{lcm}(1,\ldots,\lfloor\log X\rfloor)\), for which \(\log G=O(\log X)\). The **same** set of at most \(X^{O(1/\log\log X)}\) exceptional cores works for the entire interval \(X/2\le n\le X\). Their cubic multiples account for at most \(X^{1/3+O(1/\log\log X)}\) individual integers up to \(X\), since \(\sum_{d\in\mathcal E(G)}(X/d)^{1/3}\ll X^{1/3}|\mathcal E(G)|^{2/3}\). Outside these inputs (4) holds for every residual factorization. In particular \(\tau(n/\gcd(n,G))\le(\log X)^A\) gives \(U(n)\le3(\log X)^A\). The other remaining inputs can have many residual divisors from primes beyond \(\log X\), or from prime powers exceeding those in \(G\).

## What would settle every input?

The open step in the analytic approach is (2), a bound on the frequency of large shared-coordinate multiplicities on squarefree, rough integers. The divergence at level two explains why the starting threshold matters. On the arithmetic side, (4) allows both exceptional cube classes and large residual divisor counts. Neither result alone decides Erdős's question.

There is a separate complete **conditional** argument using a published conjecture. Assume Pasten's Conjecture 2.3 for the fixed Fermat elliptic curve \(F_1\), its origin divisor and degree bound three. His Theorem 3.3 gives an absolute bound \(B_3\) for the rank of \(F_1(L)\) at such degrees. All pairs for \(n\) map to \([a:b:\sqrt[3]n]\) on \(F_1\) over the same field \(L=\mathbb Q(\sqrt[3]n)\) with canonical height \(O(\log(2n))\). Northcott's theorem on this fixed curve bounds the degree-three torsion and gives a uniform positive lower bound on nonzero canonical heights. Euclidean packing in the Mordell–Weil lattice gives \(U(n)\ll(\log(2n))^{B_3/2}\) for every \(n\). The fixed-level hypothesis (2) would give an all-input bound without a rank assumption. [Pasten, Conjecture 2.3 and Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3) · [Earlier conditional proof](<Cube sums with restricted split primes.md>)

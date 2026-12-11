# Sums of two cubes along a fixed cubic twist

## How does a common denominator constrain the Mordell–Weil lattice?

### Takeaway

Write \(n=a m^3\) with \(a>0\) cube-free, and put \(E_a:x^3+y^3=a\). Each ordered positive integral representation of \(n\) gives a distinct rational point of \(E_a\) with both coordinates positive and common denominator dividing \(m\). On a fixed positive-rank twist, representability forces the denominator to grow quadratically in the lattice norm on the logarithmic scale. The estimates below are uniform in the twist. [Silverman's cube-free case](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf) [Jędrzejak's height estimates](https://doi.org/10.1017/S0004972700034997)

### Proof

Use the group law with origin \(O=[1:-1:0]\), the unique rational point at infinity. Swapping \(x,y\) negates a point by the chord law. If \(v_p(a)=1\) or \(2\), unequal valuations of \(x,y\) would give \(3\mid v_p(a)\), and two positive valuations would give \(p^3\mid a\). Thus \(v_p(x)=v_p(y)\le0\) at these primes. At any prime where a denominator occurs, both valuations coincide and are negative. Writing \(x=b/q\) in lowest terms therefore gives the common denominator \(q\) and \(\gcd(b,a)=1\). Points with a zero coordinate require \(a=1\).

The isomorphism \(E_a\to E_1\) over \(\mathbb Q(\sqrt[3]{a})\) divides both affine coordinates by \(\sqrt[3]{a}\). The function \(u=X/Z\) on \(E_1\) has pole divisor the section of the line \(Z=0\), linearly equivalent to \(3O\) because the tangent at the flex \(O\) cuts out \(3O\). Its logarithmic height is \(h(u)=3\widehat h(P)+O(1)\) with an absolute constant, by functoriality of the Weil height and the canonical height for the divisor \(O\) on the one fixed curve. The function has no base points, since \(X=Z=0\) has no solutions on \(E_1\). Taking cubes gives \(9\widehat h(P)=h(b^3/(a q^3))+O(1)\). This fraction is reduced. Its height is at least \(\log a+3\log q\), with equality before the bounded error whenever both \(x,y\) are positive. All logarithms are natural.

Consequently \(\widehat h(P)\gg\log(2a)\) uniformly for every non-torsion point. This follows directly for large \(a\), and finitely many smaller \(a\) have positive minima by Mordell–Weil. Large \(a\) have trivial torsion by the same inequality. Everest, Ingram and Stevens record that all positive-rank cube-free twists in this family have trivial rational torsion. [Primitive divisors on twists of the Fermat cubic, p. 2](https://arxiv.org/pdf/math/0703553#page=2)

For an exact denominator identity use the integral elliptic curve \(E'_a:Y^2-aY=X^3\) and the morphism \(\phi(x,y)=(-xy,x^3)\). The equation follows by multiplication. Its extension to the smooth projective curves takes \(O\) to the identity, so it is an isogeny. Over the algebraic closure the generic fiber has three choices for \(x\) and one corresponding \(y\), giving degree three. Its only rational kernel point is \(O\). In lowest terms the \(X\)-coordinate of \(\phi(P)\) has denominator \(q^2\). Since \(\widehat h(\phi P)=3\widehat h(P)\), every positive point satisfies
\[
 \log q=\widehat h(\phi P)-\tfrac13\log a+O(1).
\]
For every affine rational point, \(\log q\) is at most the right side, up to the same absolute bounded error.

The same estimate follows entirely with Weierstrass \(X\)-coordinates. Write \(x=U/q,y=V/q\), and scale \(E'_a\) to the fixed curve \(Y_1^2-Y_1=X_1^3\) using \(X_1=X/a^{2/3}\) and \(Y_1=Y/a\). Then
\[
 h(X_1)=\tfrac13\log\max\{|UV|^3,a^2q^6\}.
\]
Indeed, the two integers within the maximum are coprime by the valuation argument. The height differs from \(2\widehat h(\phi P)\) by an absolute bounded constant on the one fixed curve. For positive coordinates, \(4(xy)^3\le (x^3+y^3)^2=a^2\), so the second term in the maximum wins.

### Earlier results

Silverman proved an exponential-in-rank bound for cube-free integral right-hand sides. Everest, Ingram and Stevens showed every multiple beyond the first of a non-torsion point has a primitive denominator divisor, and that a rank-one cube-free twist has at most two ordered integral solutions. Earlier work already supplied lower bounds for canonical heights of the cubic twists. [Silverman](https://doi.org/10.1080/00029890.1993.11990409) [Everest, Ingram and Stevens](https://arxiv.org/abs/math/0703553) [Height estimates](https://doi.org/10.1017/S0004972700034997)

## What follows for bounded rank?

### Takeaway

Let \(r=\operatorname{rank}E_a(\mathbb Q)>0\) and \(L=1+\log m/\log(2a)\). A common-denominator argument gives an unconditional bound \(O(L^{1/3})\) for \(r=1\), \(O(L^{1/2}\log(2L))\) for \(r=2\), and \(O_r(L^{r/4})\) for \(r\ge3\). The upper exponent decreases further at \(r\ge5\) by using higher moments, as detailed below. These bounds count ordered positive solutions. The rank-one exponent is sharp on each fixed rank-one twist. The implicit constants can be taken uniform within each displayed rank.

### Proof of the upper bounds

Put \(t=\log(2a)\), \(\|P\|^2=\widehat h(\phi P)/t\). The minimum spacing of the lattice exceeds an absolute positive constant. Let \(S\) be any finite set of represented points, and let \(q(P)\) be the common denominator. For each prime power \(p^e\), the set of points with \(p^e\mid q(P)\), augmented by \(O\), is a subgroup. Indeed, on the integral Weierstrass model \(E'_a\), these are the points of the formal group with parameter \(-X/Y\) of valuation at least \(e\), pulled back by \(\phi\). This remains valid at primes of bad reduction, since the origin is smooth in this model. Anchor one point of \(S\) inside each nonempty such subgroup. Subtracting it injects all the other qualifying points into the nonzero elements of \(S-S\) in the subgroup. Sum over prime powers dividing \(m\), weighted by \(\log p\), to obtain
\[
 \sum_{P\in S}\log q(P)
 \le \log m+\sum_{w\in(S-S)\setminus\{O\}}\log q(w).
\]
This concerns distinct differences, hence gives a gain over summing all pairwise differences.

All represented points have norm \(O(\sqrt L)\). Set \(s=L^{1/(r+2)}\). The inner ball of radius \(O(s)\) contains \(O_r(s^r)\) lattice points by spacing. For each shell \(T\le\|P\|<2T\) beyond this ball, cover it with \(O_r((T/s)^r)\) balls of radius \(s\). All differences within one ball have norm at most \(2s\), so at most \(O_r(s^r)\) distinct nonzero lattice points occur. Each has \(\log q(w)\ll t(s^2+1)\), whereas every represented point of the shell has \(\log q(P)\gg tT^2\) beyond an absolute inner radius. The number of represented points in one covering ball is therefore \(O_r((L+s^{r+2})/T^2)=O_r(L/T^2)\). This gives shell bound \(A_1(T)\ll_r L^{2/(r+2)}T^{r-2}\). Its dyadic sum proves the rank-one and rank-two assertions.

A second bound improves the large shells. Give each subgroup \(H\) attached to \(p^e\mid m\) weight \(\lambda_H=(\log p)/t\), keeping repetitions when different prime powers give the same subgroup. Their total weight is at most \(L\). Put \(F(P)=\sum_H\lambda_H1_H(P)\), so \(F(P)\asymp T^2\) for represented points on a sufficiently large shell and \(F(w)\ll1+\|w\|^2\) for all nonzero lattice points. For a cell \(S\) of \(M\) points put \(N_H=|S\cap H|\). If its radius is \(\sigma\), Cauchy–Schwarz and subgroup subtraction give
\[
 \frac{M^2T^4}{L}\ll \sum_H\lambda_H N_H^2
 \ll MT^2+M^2(1+\sigma^2).
\]
The diagonal contributes \(O(MT^2)\). For distinct \(P,Q\), their shared weight is at most \(F(P-Q)\ll1+4\sigma^2\). Taking \(\sigma=cT^2/\sqrt L\) with sufficiently small fixed \(c\) absorbs the off-diagonal term for \(T\gg L^{1/4}\), giving \(M\ll L/T^2\). Cover the shell at this radius to obtain \(G(T)\ll_r L^{1+r/2}T^{-r-2}\). For \(r>2\), \(A_1(T)\) increases and \(G(T)\) decreases. They cross at \(T=L^{(r+4)/(4(r+2))}\), above both \(s\) and \(L^{1/4}\), up to harmless fixed factors. Summing geometric series on its two sides yields \(O_r(L^{r/4})\).

For any integer \(1\le k<r/2\), \(F^k\) is itself a weighted sum of indicators of subgroup intersections. Their total weight is at most \(L^k\). Applying the anchored difference inequality, a radius-\(s_k\) cell satisfies
\[
 \sum_{P\in S}F(P)^k\le L^k+\sum_{w\in(S-S)\setminus\{O\}}F(w)^k
 \ll_r L^k+s_k^{r+2k}.
\]
With \(s_k=L^{k/(r+2k)}\) this produces \(A_k(T)\ll_r L^{2k^2/(r+2k)}T^{r-2k}\). Balancing \(A_k(T)\) with \(G(T)\) gives the uniform exponent
\[
 E(r,k)=\frac{r^2(r+2)}{4(r+2k)(r+1-k)}.
\]
Indeed the crossover is \(T=L^\tau\), where \(\tau=((r+2)(r+2k)-4k^2)/(4(r+2k)(r+1-k))\). The inequalities \(\tau>1/4,\ \tau>k/(r+2k)\) follow from \(r>2k\). The inner ball has exponent \(rk/(r+2k)\), at most \(E(r,k)\) because the shell bound is increasing and agrees in order with the inner ball at \(s_k\). Choosing an admissible integer nearest \((r+2)/4\) gives the best exponent of this form. The values at ranks five and six are \(175/144\) and \(36/25\), and the optimized exponent is asymptotic to \(2r/9\). For rank two, the elementary first-moment shell bound is constant in \(T\), so the logarithm remains.

### Lower bound and limitations

On a fixed positive-rank twist, take coefficient vectors in \([1,J]^r\) in a Mordell–Weil basis. Each denominator has logarithm \(O_a(J^2)\), and their least common multiple \(m_J\) has \(\log m_J=O_a(J^{r+2})\). The real locus is connected because the standard form \(Y^2=X^3-432a^2\) has one real root, so the real group is a circle. The multiples of any non-torsion rational basis point are equidistributed there. More explicitly, Weyl's criterion for the box follows by factoring each finite geometric sum over its coordinates, and at least one irrational angle suffices. The set of points with \(x,y>0\) is an open arc of positive measure, so at least \(c_a J^r\) of these distinct box points give positive representations of \(a m_J^3\). An unbounded sequence of \(m_J\) follows because infinitely many distinct bounded-positive points cannot have bounded denominators. Thus infinitely often \(R(a m^3)\gg_a(\log m)^{r/(r+2)}\). Stewart's rank construction and the literature on cubic Thue equations predate this argument. [Stewart](https://doi.org/10.1093/imrn/rnn040)

The all-ranks bound still depends on \(r\). No rank-independent exponent follows, and general optimality beyond rank one is open in this argument. I did not find the upper bounds for common cube multiples stated in the cited works. This search does not establish priority.

## What holds along a polynomial denominator window on average?

### Takeaway

For some absolute \(c>0\), let \(U(a)\) count unordered positive rational representations of \(a\) across all reduced denominators \(q\le c a^{1/3}\). For every sufficiently large cube-free \(a\),
\[
 U(a)\le 2^{\operatorname{rank}E_a(\mathbb Q)}-1.
\]
The upper bound holds separately on every sufficiently large core. An elementary argument gives zero mean and a stronger scarcity conclusion over cores for every reduced denominator cutoff \(H=X^{1-\varepsilon}\).

### Proof

On \(E_a\) itself, put \(\lambda=(\log a)/9-C\). Every nonzero point has canonical height at least \(\lambda>0\) for sufficiently large \(a\). Positive points in the denominator window have height at most \(H=(\log a)/9+\tfrac13\log(ca^{1/3})+C<2\lambda\) after fixing a sufficiently small \(c\). For \(P,Q\) in this window that agree modulo \(2E_a(\mathbb Q)\), the points \((P-Q)/2\) and \((P+Q)/2\) exist. If \(P\ne\pm Q\), both are nonzero and their heights sum to at least \(2\lambda\). The parallelogram identity gives their sum as \((\widehat h(P)+\widehat h(Q))/2\le H\), a contradiction. The zero class is excluded by \(\widehat h(2P)=4\widehat h(P)\). Torsion is trivial here and \(-P\) interchanges the summands. This proves the bound for unordered pairs.

For the elementary average, reduce the equation to \(U^3+V^3=aq^3\). Cube-freeness implies \(\gcd(U,V)=\gcd(UV,q)=1\). The unit \(UV^{-1}\) modulo \(q^3\) is a root of \(-1\) under cubing, with at most \(3^{\omega(q)}\) choices by the structure of units at a prime power. For each root \(r\), the primitive vector \((U,V)\) belongs to the index-\(q^3\) lattice \(U\equiv rV \pmod{q^3}\). A rank-two lattice of determinant \(D\) contains \(O(1+B^2/D)\) primitive vectors in a disk of radius \(B\). Below the second successive minimum all its vectors lie on one line and at most two are primitive. Above that minimum, the fundamental parallelogram attached to a reduced planar basis has diameter \(O(B)\), and the area bound applies. Scaling axes gives the same estimate for a centered rectangle with \(B^2\) replaced by its area. For two positive coordinates, \(U,V\le X^{1/3}q\), so the number of points over all \(a\le X\) with \(q\le H\) is
\[
 O\!\left(X^{2/3}\log^3(2H)+H\log^2(2H)\right).
\]
Here \(3^{\omega(q)}\le d_3(q)\), and summing the elementary three-divisor convolution gives the logarithmic factors.

For opposite signs, let \(W=U+V>0\), using a unimodular change of coordinates. By swapping if necessary take \(U>0\) to be the largest absolute coordinate. When \(U\) is of order \(B>X^{1/3}q\), the factorization \(U^3+V^3=W(U^2-UV+V^2)\) gives \(W\ll Xq^3/B^2\). The dyadic rectangle in \((U,W)\) has area \(O(Xq^3/B)\), giving \(O(1+X/B)\) primitive vectors. Since \(W\ge1\), there are only \(O(\log(2Xq))\) rectangles, and the \(X/B\) contributions form a geometric series. For all signed affine solutions the bound becomes
\[
 O\!\left(X^{2/3}\log^3(2H)+H\log^2(2H)\log(2XH)\right).
\]
Thus for each fixed \(\varepsilon>0\), every affine rational point on a density-one set of positive cube-free twists has \(q>a^{1-\varepsilon}\). The logarithmic height bound then gives \(\widehat h(P)\ge(4/9-\varepsilon)\log a\) for all their rational affine points for large \(a\). Small coordinates \(U=0\) or \(V=0\) contribute only a bounded exceptional term at \(a=1\).

Theorem 1.4 of Alpöge, Bhargava and Shnidman gives mean two-Selmer size \(3\) on each acceptable set of cubic twist parameters. Cube-freeness specifies the sets \(\mathbb Z_p\setminus p^3\mathbb Z_p\), so it is acceptable. The signed average equals the positive average because the associated Weierstrass curve \(Y^2=X^3-432a^2\) depends only on \(a^2\). The injection of \(E_a(\mathbb Q)/2E_a(\mathbb Q)\) into the two-Selmer group controls the rank in the pointwise inequality. [Average two-Selmer size, Theorem 1.4](https://arxiv.org/pdf/2210.10730#page=3)

Koymans and Smith's Theorem 1.5 gives an explicit limiting distribution for a three-Selmer upper bound \(r_3(a)\) for the rank. It has a tail \(O(3^{-R(R-1)/2})\) for \(r_3(a)\ge R\). Their arithmetic invariant is stable under multiplication by cubes. Möbius inversion gives the cube-free count as \(\sum_{d\le X^{1/3}}\mu(d)\#\{n\le X/d^3:r_3(n)=k\}\). Division by \(X\) and dominated convergence contribute \(1/\zeta(3)\), so the relative limiting density on cube-free cores is unchanged. Outside the indicated tail the bounded-rank upper estimate applies at *every* multiplier. In particular, \(r_3(a)\le1\) on a set of relative density \(\tfrac54\prod_{j\ge0}(1-3^{-2j-1})=0.7987557207\ldots\). Every core in that set obeys the uniform exponent \(1/3\) along its whole tower, including the bounded rank-zero cases. The stated limiting distribution alone supplies no higher-moment control without uniform integrability. [Theorem 1.5 and Definition 1.4](https://arxiv.org/html/2405.09311v1#S1)

### Gap

The average over cores and the sharp rank-one result leave high-rank exceptional cores uncontrolled. The complete problem asks for a fixed exponent for every integer. [Erdős problem 829](https://www.erdosproblems.com/829)


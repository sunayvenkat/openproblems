# Counting a canonical height level in Erdős 829

Using the real period in the interpolation step improves the bound below to \(O(\log(2X))\) and allows logarithmic shifts by algebraic numbers of bounded degree and controlled Weil height. The real intersection argument in this note is used in that proof. [Linear bound for a family of different heights](Real%20periods%20and%20distinct%20heights.md#counting-algebraic-shifts-of-one-height)

**Theorem.** There is an absolute constant \(K\) with the following property. For each real \(h\) and each \(X\ge2\), at most \(K(\log(2X))^2\) unordered coprime positive integer pairs \(u,v\) with \(u^3+v^3\le X\) have canonical height \(h\) in the normalization below. This counts pairs across **all** right-hand sides and cube-free parts at once.

For a single integer \(n\), each positive unordered representation has a different coprime reduction. Consequently the same bound applies to the representations of \(n\) on **one exact canonical height level**, including all coordinate gcds. The missing arithmetic question is how many different heights occur for the denominators dividing one integer. A conditional answer using primitive denominator primes is given below.

In fact, among all coprime positive pairs at height \(h\), the right-hand side is automatically \(O(e^{3h})\) by (1) and compactness of the real arc. Thus the whole level has \(O((1+h)^2)\) pairs even without specifying \(X\).

## The integer that lies on a transcendental graph

Choose \(u\le v\), put \(D=u^3+v^3=dq^3\) with \(d\) cube-free, and set \(r=u/v\). Use the fixed elliptic curve \(E:Y^2-Y=X^3\) with its usual origin. The point and canonical height in the statement are
\[
 T(r)=\left(-\frac{uv}{D^{2/3}},\frac{u^3}{D}\right)
     =\left(-\frac{r}{(1+r^3)^{2/3}},\frac{r^3}{1+r^3}\right),
 \qquad h=\widehat h_E(T(r)).
\]
The positive real cube root is understood. For fixed \(d\), this is the degree-three isogeny \((x,y)\mapsto(-xy,x^3)\) on the cubic twist followed by an isomorphism over \(\mathbb Q(\sqrt[3]d)\). Heights are three times the canonical heights on that twist. [Isogeny and exact denominators](geometry.md)

Let \(\lambda_\infty\) be the archimedean Néron function for the origin in the usual global height decomposition. There is a **fixed finite set** \(\mathcal C\subset\mathbb R\) such that
\[
             \widehat h_E(T(r))=\tfrac13\log D+\lambda_\infty(T(r))+c,
                         \qquad c\in\mathcal C.                         \tag{1}
\]
Finiteness, beyond boundedness of the error, matters here. At any \(p\mid D\), \(u,v\) are \(p\)-adic units. Thus the normalized contribution of the naive local function \(\tfrac12\log^+|X(T)|_p\) is exactly \(v_p(D)\log(p)/3\), and it is zero at \(p\nmid D\). At \(p\ne3\) the model has good reduction, so this is the local canonical contribution. The possible archimedean conjugates permute \(X\) by multiplication by a cube root of unity and fix \(Y\). These automorphisms preserve the origin and the normalized Néron function, so every archimedean term is the indicated real one.

In the discriminant-normalized local height convention the correction is exactly
\[
 c=0\quad\text{if }u\equiv v\not\equiv 0\pmod3,\qquad
 c=\tfrac14\log3\quad\text{otherwise}.
\]
To verify this at 3, take \(\pi^4=3,\ \alpha^3=-1/4\) in a finite local extension. Put \(X=\alpha+\pi^2 x,\ Y-1/2=\pi^3 y\). The resulting equation
\[
                        y^2=x^3+\alpha\pi^2x^2+\alpha^2x
\]
has smooth reduction, so its local height is \(\tfrac12\log^+|x|_3\). If \(3\mid D\), then \(v_3(X)=-2v_3(D)/3<0\), giving the stated naive contribution plus \(\tfrac14\log3\). If \(3\mid uv\), then \(X-\alpha\) is a unit, again giving \(\tfrac14\log3\). The only remaining case has \(u\equiv v\ne0\bmod3\). If \(u\ne v\), then \(v_3(u^3-v^3)=1+v_3(u-v)\ge2\). As
\[
     X^3-\alpha^3=(Y-1/2)^2=\frac{(u^3-v^3)^2}{4D^2},
\]
its valuation is at least four. The three cube roots of \(-1/4\) are mutually separated by valuation \(1/2\). A distance of valuation less than \(1/2\) from any one of them would have that same valuation from all three, contradicting the valuation of their product. Thus \(x\) is integral and the local height is zero. The same distance conclusion holds directly if \(u=v=1\). These computations hold at every place over 3 and give (1). [Local height formulas](https://msp.org/ant/2008/2-2/ant-v2-n2-s.pdf#page=108)

Write \(F(r)=\exp(-\lambda_\infty(T(r)))\). On a height level (1) gives the **rational point**
\[
                          (r,D)=\big(r,e^{3(h-c)}F(r)^3\big).           \tag{2}
\]
Here the second coordinate is the original primitive integer. Both coordinates have multiplicative rational height at most \(X\). The ratio \(r\) determines \((u,v)\) by coprimality.

## Pfaffian differential equations and nonalgebraicity

Write the complex uniformization in the form \(X=\wp(z)\), \(2Y-1=\wp'(z)\), so \((\wp')^2=4\wp^3+1\). On a neighborhood of the real interval \(0\le r\le1\) choose the real elliptic logarithm \(z=z(r)\) continuously. The entire arc avoids the origin, and the real locus is connected since the cubic \(4X^3+1\) has one real root. Direct differentiation gives
\[
             \frac{dz}{dr}=\frac{dX/dr}{2Y-1}=(1+r^3)^{-2/3}.
\]
The apparent singularity at \(r=1\) cancels. Take a real primitive period \(\omega\) and its quasi-period \(\eta\). Up to a constant and a fixed sign on this arc, the real sigma formula gives
\[
 F(r)=\sigma(z(r))\exp\big(-\eta z(r)^2/(2\omega)\big).
\]
In particular \(F\) is restricted Pfaffian. Explicitly, with \(a=(1+r^3)^{-1/3}\) and \(\zeta=\sigma'/\sigma\), a triangular system on a neighborhood of the closed interval is
\[
 a'=-r^2a^4,\qquad z'=a^2,\qquad
 (\zeta(z))'=r a^4,\qquad F'=F(\zeta(z)-(\eta/\omega)z)a^2.
\]
The third equation uses \(\zeta'(z)=-\wp(z)\). All right-hand sides are polynomials in \(r\) and the functions up to the stated one. [Néron's sigma formula](https://www.mathe2.uni-bayreuth.de/stoll/papers/PhdThesisMueller.pdf#page=55) · [Weierstrass identities and quasi-periods](https://dlmf.nist.gov/23.2)

No nonempty open piece of the graph of a positive constant times \(F^3\) is semialgebraic. Otherwise an algebraic relation on that arc, continued analytically, would make
\[
                   G(z)=\sigma(z)\exp(-\eta z^2/(2\omega))
\]
algebraic over the elliptic function field. Indeed \(r^3=Y/(1-Y)\), so adjoining \(r\) to that field is algebraic, and taking a cube root preserves algebraicity. For a period \(\omega'\) independent of \(\omega\), the sigma transformation formula gives \(G(z+\omega')/G(z)=c'\exp((\eta_{\omega'}-\eta\omega'/\omega)z)\) with \(c'\ne0\). The coefficient of \(z\) is nonzero by Legendre's relation. The infinitely many translates \(G(z+j\omega')\) are thus distinct meromorphic functions. If \(G\) were algebraic over the elliptic function field they would all satisfy one fixed nonzero polynomial over that field, which is impossible. [Sigma transformation and Legendre relation](https://dlmf.nist.gov/23.2#iii)

The graphs \(y=c_0 F(r)^3,\ 0\le r\le1,\ c_0>0\) form a restricted sub-Pfaffian family of fixed format and degree. Thus the theorem of Binyamini, Novikov and Zak already gives some absolute logarithmic exponent uniformly in \(c_0\). The next argument gives exponent **two** by using the particular elliptic differential equations. [Binyamini–Novikov–Zak, *Wilkie's conjecture for Pfaffian structures*](https://annals.math.princeton.edu/2024/199-2/p05)

## Why the exponent is two

Put \(f=F^3\), \(\theta=\eta/\omega\), and \(\psi=\zeta(z)-\theta z\). On our compact arc,
\[
           (\log f)'=3a^2\psi,\qquad \psi'=r a^4-\theta a^2,
                   \qquad a^{-3}=1+r^3.                              \tag{3}
\]

**Intersection bound.** Every nonzero plane polynomial of total degree \(l\ge1\) intersects the graph \(y=c_0 f(r)\), \(0\le r\le1\), in \(O(l^2)\) distinct points, with an absolute constant independent of its coefficients and of \(c_0>0\).

It suffices to treat a geometrically irreducible component of degree \(e\). Vertical factors contribute at most their degree, and \(y=0\) gives no intersections. Components not fixed by complex conjugation have their real points in their intersection with their conjugates, which costs \(O(e^2)\) by Bézout. For a real component, its singular points cost \(O(e^2)\) by Bézout with a nonzero partial derivative. Pass to its smooth projective normalization and adjoin \(w\) satisfying \(w^3=1+r^3\), normalizing the components of the resulting cover. There are at most three. The original genus is \(O(e^2)\) by the plane genus bound, and the function \(r\) has degree at most \(e\). The new cover has degree at most three and can ramify only over the zeros and poles of \(1+r^3\), at \(O(e)\) points. Riemann–Hurwitz therefore gives genus \(O(e^2)\) on each new component. The degrees of \(r,y,w\) as meromorphic functions are \(O(e)\). This follows for \(r,y\) by projection, and for \(w\) from its cubic equation. Every real nonsingular point in the interval lifts using the positive real cube root. On that branch \(a=1/w\).

Separate the real locus with \(0<r<1,\ y>0,\ w>0\) into arcs on which \(r\) is a coordinate. There are \(O(e^2)\) such arcs. Indeed, a real smooth projective curve of genus \(g\) has at most \(g+1\) real components. Cut these at the fibers of the endpoints, the zeros and poles of \(w,y\), and the zeros and poles of \(dr\). The last differential has pole degree at most \(2\deg r\), hence zero degree \(O(e^2)\). Constant nonzero \(y\) needs no cuts for its zeros or poles. Every removed point contributes at most once per component to the count. A circle with no critical point cannot carry a nonconstant finite real-valued function everywhere. This gives the asserted subdivision.

On a regular arc define the meromorphic function \(K_1\) and meromorphic differential \(\Xi\) on its algebraic curve by
\[
       K_1=\frac{w^2}{3}\frac{dy/y}{dr},\qquad
       \Xi=dK_1-(r a^4-\theta a^2)\,dr .
\]
The pole degree of \(K_1\) is \(O(e^2)\): the poles of \(dy/y\) are simple and lie at zeros and poles of \(y\), and the zero divisor of \(dr\) has degree \(O(e^2)\). The pole degree of \(dK_1\) is at most twice the pole degree of \(K_1\); the other term in \(\Xi\) has pole degree \(O(e)\). Thus, unless identically zero, \(\Xi\) has a total of \(O(e^2)\) zeros by the degree of a canonical divisor.

Now differentiate \(\log(c_0 f/y)\) along each arc. By (3) its derivative is \(3a^2(\psi-K_1)\); the differential of \(\psi-K_1\) is \(-\Xi\). Two applications of Rolle's theorem bound the intersections on each arc by its number of zeros of \(\Xi\) plus two. If \(\Xi\) vanishes identically, \(\psi-K_1\) is constant on the arc, so the log ratio is strictly monotone or constant. A constant zero would contradict the proved nonalgebraicity. Summing over the arcs, and then over the polynomial components using \(\sum e^2\le l^2\), proves the intersection bound.

**Determinant bound.** A fixed number of algebraic curves of degree \(O(\log(2X))\) cover all points of (2) belonging to one value of \(c_0=e^{3(h-c)}\). To see this directly, subdivide \([0,1]\) into a fixed number of real intervals about centers \(r_*\), with \(|r-r_*|\le R/4\), on whose complex disks of radius \(R\) the fixed analytic function \(f\) is holomorphic and bounded. Compactness gives a common \(R>0\) and bound \(M\ge1\) for both \(|r|\) and \(|f|\) on these disks. If any point exists, \(c_0\le X/\min_{[0,1]}f\).

Take all monomials \(r^i y^j\) of degree at most \(l\), with \(s=(l+1)(l+2)/2\) of them. For any \(s\) points in one subinterval, first evaluate at \(y=f(r)\). The absolute determinant is bounded by
\[
              (s!)^2 M^{ls}(4/3)^s\,4^{-s(s-1)/2}.
\]
Indeed the Taylor coefficient of order \(t\) of \(r^i f(r)^j\) has modulus at most \(M^lR^{-t}\). Expand the determinant by Cauchy–Binet in the powers of \(r-r_*\). The terms with exponents \(0\le t_1<\cdots<t_s\) are bounded by \((s!)^2 M^{ls}4^{-\sum t_i}\); their geometric sum contributes at most \((4/3)^s 4^{-s(s-1)/2}\). Absolute convergence justifies the expansion.

Replacing \(f\) by \(c_0 f\) costs at most \(\max(1,c_0)^{ls}\). At our points \(y=D\) is an integer, and \(r=u/v\) has denominator at most \(X\). Multiplying each row by \(v^l\) makes the determinant an integer, at a further cost at most \(X^{ls}\). Its upper bound has logarithm
\[
        -\tfrac12s(s-1)\log4+2ls\log X+O(ls+s\log(2s)).
\]
For \(l=\lceil C\log(2X)\rceil\) with a sufficiently large absolute \(C\), this is negative. All such determinants vanish, so the evaluation matrix has a nontrivial kernel. This also holds if there are fewer than \(s\) points. A nonzero polynomial in this kernel, of degree at most \(l\), vanishes on every point in the subinterval. The intersection bound gives \(O(l^2)\) points. There are a fixed number of subintervals and two possible values of the finite-place correction. This proves the stated exponent.

## A conditional bound for every integer, without a bounded-rank hypothesis

Write \(n=dm^3\) as above. For \(P=(u/q,v/q)\) on \(F_d:x^3+y^3=d\), put \(H(P)=\widehat h_E(T)\) on its isogeny image after scaling to \(E\), and use \(q(P)\) for its reduced common denominator. This height is defined on the whole group through the isogeny. For each prime \(p\), the points with \(p\mid q(P)\), together with the origin, form a subgroup \(G_{d,p}\). For a subgroup containing a nontorsion point write \(h_{d,p}\) for its smallest **positive** canonical height. This minimum exists by the Mordell–Weil theorem. [Formal subgroup description](geometry.md)

The following are the two hypotheses of the conditional result.

1. Ordinary Vojta for rational points with empty boundary on the fixed fourfold \(\operatorname{Bl}_{H^4}(F_1^4)/\mu_3\), where \(H\) is the divisor at infinity. The result from the earlier notes that we use is that for every fixed \(B\), the total number of positive rational points on each \(F_d\) with \(q(P)\le(2d)^B\) is \(O_B(1)\), uniformly in \(d\). For bounded \(d\) in this restricted window the claim follows directly by finiteness. [Fourfold and proof](high-rank.md)
2. There is an absolute \(b>0\) such that every positive rational point on \(F_d\) with \(H(P)>b\log(2d)\) attains \(H(P)=h_{d,p}\) for some \(p\mid q(P)\). This is a **twist-uniform hypothesis** about the first height at which a denominator prime appears. Stange asked the related question for points of sufficiently large height in a fixed elliptic net. Her question leaves the cutoff dependent on the net. The relative cutoff above is additional. It does not assume uniqueness of a point attaining the minimum. [Stange, ICMS lecture, slide 48](https://math.colorado.edu/~kstange/talks/ICMSTalk-corrected.pdf#page=119)

Under these hypotheses \(R(n)\ll(\log(2n))^3\) for every \(n\). Indeed (1) and compactness of the real arc give \(H(P)=\log q(P)+\tfrac13\log d+O(1)\). The points below the cutoff in hypothesis 2 have \(q(P)\le(2d)^B\) for some fixed \(B\), hence contribute \(O(1)\) by hypothesis 1. Above the cutoff, every represented point has \(q(P)\mid m\). All its possible heights therefore belong to the list \(\{h_{d,p}:p\mid m\}\), of cardinality at most \(\omega(m)\). Apply the unconditional height-level theorem for each member of this list with \(X=\max(2,n)\). Scaling a coprime positive pair to \(n\) has at most one multiplier. Restoring both orders and at most two axial pairs gives
\[
                   R(n)\ll 1+\omega(m)(\log(2n))^2
                         \ll (\log(2n))^3.
\]
For one fixed \(d\), even a \(d\)-dependent cutoff in the denominator-minimum hypothesis suffices for exponent three independent of the rank. The finitely many points below that fixed cutoff can then be absorbed in a \(d\)-dependent constant without Vojta. The argument does not establish the asserted minimum-prime property in higher rank.

The hypothesis has a check in rank one. These positive-rank Fermat twists have torsion-free rational group. Write it as \(\mathbb ZG\). For \(|j|>1\), the Fermat primitive-divisor theorem gives a prime of \(q(jG)\) absent from every \(q(iG)\) with \(0<i<|j|\). The height of \(jG\) is then the minimum in the corresponding subgroup. At \(|j|=1\) any prime of the denominator is a witness, and a positive generator of denominator one satisfies \(H(G)=\tfrac13\log d+O(1)\). Thus hypothesis 2 holds on all rank-one twists with an absolute cutoff. [Everest–Ingram–Stevens, Theorem 1.1](https://arxiv.org/abs/math/0703553)

One can weaken the high-rank hypothesis by allowing a witness consisting of at most a fixed \(s\) prime-power levels dividing \(q(P)\), and requiring the point to realize the least positive height in their common subgroup. There are at most \(\sum_{i=0}^{s}\binom{\Omega(m)}{i}=O_s((1+\log m)^s)\) such witnesses, since the total number of permitted levels \(p^j\mid m,\ j\ge1\), is \(\Omega(m)\). The same proof then yields exponent \(2+s\). This variant keeps the arithmetic question independent of the multiplier used to clear a collection of points.

There is also a route using only a published conjecture. Assume Pasten's Conjecture 2.3 for the fixed Fermat elliptic curve over \(\mathbb Q\), its origin, and degree bound three. His Theorem 3.3 bounds its ranks over all fields of degree at most three by some \(r_0\). Scaling embeds the rational group of each \(F_d\) into that curve over \(\mathbb Q(\sqrt[3]d)\). On the fixed curve, Northcott finiteness in bounded degree gives an absolute positive lower bound for nontorsion canonical height and an absolute bound for torsion. The scaled representations have height \(O(\log(2n))\). Packing separated points into a ball of radius \(O(\sqrt{\log(2n)})\) in rank at most \(r_0\) gives \(R(n)\ll(1+\log(2n))^{r_0/2}\). This is the bounded-rank argument already in the folder. [Pasten, Conjecture 2.3 and Theorem 3.3](https://arxiv.org/html/1805.11205v2#S3) · [Earlier conditional proof](../reports/Counting%20sums%20of%20two%20cubes.md)

## Independent numerical check of the height identity

On the curve \(E\), the rational coordinate \(w=X^3\) satisfies \(w(2T)=w(w-2)^3/(4w+1)^3\). For \(w=a/b\) in lowest terms, the two new homogeneous coordinates are \(a(a-2b)^3\) and \(b(4a+b)^3\). Their common factor divides \(3^6\), since only 3 can divide both linear factors and their common 3-adic valuation is at most two. If \(M=\max(|a|,|b|)\), their maximum before cancellation lies between \(M^4/8\) and \(125M^4\). For the lower bound, if \(|b|<M/4\) or \(|a|<M/8\), use the larger coordinate directly. Otherwise use \(9a=(a-2b)+2(4a+b)\) and \(9b=(4a+b)-4(a-2b)\). Consequently, for finite \(w(2^jT)\),
\[
 \left|\widehat h(T)-\frac{h_{\mathbb Q}(w(2^jT))}{6\cdot4^j}\right|
                         \le\frac{\log(8\cdot3^6)}{18\cdot4^j}.
\]
The same bound follows projectively with \(h_{\mathbb Q}(\infty)=0\).

Separately, the real differential equations can be integrated with boundary values \(\log F(0)=\tfrac14\log3,\ \log F(1)=\tfrac13\log2\). The endpoints give points of order three and two. Also \((\log F)'(1)=0\), since \(T(1/r)=-T(r)\). On 14 primitive pairs, including the two pairs at 1729 and the two primitive reductions at 4104, the numerical archimedean formula and seven rounds of exact rational doubling differed by at most \(0.00000651\), within the \(0.00002941\) rigorous truncation bound for the doubling side. [Arithmetic and numerical verifier](../code/check_829_height_levels.py)

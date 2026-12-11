# Exact local factors of a difference on a Fermat cubic

Let \(n=dm^3\), \(d>0\) cube-free, and take distinct unordered positive representations, oriented once. As in the companion reports they give points \(P_i=(a_i/W_i,b_i/W_i)\) on \(F_d:x^3+y^3=d\), with \(a_i,b_i,W_i\) pairwise coprime and \(W_i\mid m\). The rational origin is the infinity flex \(O=[1:-1:0]\); negation interchanges the coordinates. A difference of distinct unordered marks is a nonidentity affine rational point. It can have signed numerators. Write
\[
 R=P_i-P_j=(u/w,v/w),\qquad w>0,\qquad Q_R=u^2-uv+v^2 .
\]
For the pair set \(l=\operatorname{lcm}(W_i,W_j)\), \(N=dl^3\). The two rows \((a,b)=(l/W_i)(a_i,b_i)\), \((c,e)=(l/W_j)(a_j,b_j)\) on \(F_N\) have no prime dividing all four coordinates. Equivalently they result from dividing the original four integers by their common gcd. Use the integer \(\kappa_{ij}\) defined by \(D=\gcd(a^2+ac+c^2,b^2+be+e^2,ab-ce)\) and \(\kappa_{ij}=D/\gcd(D,3)\). Write \(\kappa_{i,-j}\) for the value after interchanging \(c,e\).

## What does a single rotation modulus measure at every prime?

### Takeaway

The norm factor \(Q_R\) is a cube of the individual rotation modulus times an explicit common factor from the two starting denominators and their local roots. This identifies the full valuations including at primes dividing the core and at common denominator primes of arbitrarily large depths.

### Cited Findings

- The preceding project characterized every prime power in \(\kappa_{ij}\) by simultaneous rotation of the four normalized integers. Its earlier norm-side bound allowed an additive loss \(v_p(N)\). [Prime collisions across cube representations, §1](<../../reports/Prime collisions across cube representations.md>)
- Reduction of the group law on a smooth elliptic curve, and the identity between formal parameter depth and congruence depth on a smooth integral model, are used below. [Silverman, Chapters IV and VII](https://doi.org/10.1007/978-0-387-09494-6)

### Inferences

For a split prime \(p\equiv1\bmod3\), set \(t_i=v_p(d)+3v_p(W_i)\), and define \(t_j\) in the same way. When \(t_i>0\), both primitive numerators are \(p\)-units and \(\sigma_{ip}=a_i/b_i\bmod p\) is one of the three cube roots of \(-1\). Define
\[
 C_{ij}=\prod_{\substack{p\equiv1\ (3),\ t_i,t_j>0\\
                           \sigma_{ip}\ne\sigma_{jp}}}p^{\min(t_i,t_j)}.
\]
Then
\[
 Q_R=3^{\mathbf1_{3\mid dw}}\, C_{ij}\,\kappa_{ij}^3 .              \tag{1}
\]
In particular, every prime of \(C_{ij}\) divides \(dW_i\), an integer depending only on the anchor. Some primes divide *both* \(C_{ij}\) and \(\kappa_{ij}\).

For a local proof, fix \(p\equiv1\bmod3\) and work over \(L=\mathbb Q_p(\sqrt[3]d)\), using the valuation extending \(v_p(p)=1\). The scaled fixed Fermat curve \(F_1\) has good reduction, with three distinct infinity flexes. Write \(\zeta\in\mathbb Q_p\) for a primitive cube root of unity. The map
\[
             U[X:Y:Z]=[\zeta X:\zeta^{-1}Y:Z]
\]
is translation by a nonidentity infinity flex; its square translates by the other. For example it moves \(O\) to one of the other flexes, has order three and has no geometric fixed point in characteristic zero or in residue characteristic \(p\). An elliptic automorphism with nonidentity linear part has a geometric fixed point because its linear part minus one is an isogeny. This proves the translation assertion also on the special fiber.

A primitive \([a_i:b_i:W_i]\) goes to \([a_i:b_i:\sqrt[3]d\,W_i]\). If \(t_i>0\) it is at distance of valuation \(t_i/3\) from the unique infinity flex determined by \(\sigma_{ip}\). In the chart of a unit first coordinate, \(Z/X\) is a uniformizer of that flex, proving the depth statement. If \(t_i=0\) the reduction is affine. For \(R\), a nonidentity infinity flex means precisely \(p\mid Q_R\), and in that case \(v_p(Q_R)=v_p(d)+3v_p(w)\), three times the local depth. At the identity flex \(p\mid u+v\) and \(p\nmid Q_R\).

If one starting point is affine and the other at infinity after reduction, their difference is affine. The normalized integer rows then have different \(p\)-contents, precluding a rotation congruence. If both are affine, the common \(Z=\sqrt[3]d\,l\) is a unit. The difference reduces to a nonidentity flex precisely for a rotation congruence of the two rows. The greatest depth is exactly \(v_p(\kappa_{ij})\), obtained by comparing the two affine coordinates. If both points have the same infinity label their difference reduces to the identity. A nonidentity rotation cannot identify their primitive residue vectors in this case. Thus \(\kappa_{ij}\) is a unit there too.

Suppose the infinity labels differ. Exactly one of \(U,U^2\) aligns them. If \(t_i\ne t_j\), the formal group law after this alignment gives depth \(\min(t_i,t_j)/3\): the leading terms of different valuations cannot cancel. The two normalized integer rows have different \(p\)-contents, so \(v_p(\kappa_{ij})=0\). For \(t_i=t_j=t>0\) both normalized rows are made of units. Denote the rotated second pair by \((c',e')\) and put \(h=\min(v_p(a-c'),v_p(b-e'))\). This is \(v_p(\kappa_{ij})\), since the other nonidentity rotation fails already at the infinity label. In primitive homogeneous representatives with common last coordinate \(\Theta=\sqrt[3]d\,l\) of valuation \(t/3\), the two minors involving \(\Theta\) have minimum valuation \(t/3+h\). The third minor has valuation at least \(t+h\). Indeed \(a/b\) and \(c'/e'\) have the same residue, and the cube map is étale at that residue. Their cubes differ by \(N(b^{-3}-e'^{-3})\), which has valuation at least \(t+h\). Primitive projective representatives with a common unit chart are congruent exactly to the minimum valuation of their minors. Thus the difference has depth precisely \(t/3+h\) about the nonidentity flex, giving \(v_p(Q_R)=t+3v_p(\kappa_{ij})\).

Inert primes never divide \(Q_R\) for coprime \(u,v\), since a nontrivial cube root of unity would then exist modulo the prime, or both coordinates would be divisible by it. At three, \(Q_R=(u+v)^2-3uv\) has valuation exactly one if \(3\mid dw\), and zero otherwise. The original \(\kappa\) has only split primes. This completes (1).

For \(n=1729\), taking \((9,10)-(1,12)\) gives \(R=(-397,453)/26\), \(C_{ij}=247\), \(\kappa_{ij}=13\), and \(Q_R=542659=247\cdot13^3\). For \(4104=19\cdot6^3\), the normalized points \((1,8)/3,(3,5)/2\) give \(R=(613,-594)/103\), \(Q_R=103^3\), and \(C_{ij}=1\); the infinity labels agree at 19. Reversing the second orientation gives \(R=(3,-2)\), \(Q_R=19\), \(C_{ij}=19\), and \(\kappa=1\). An independent projective secant calculation checked (1) and (2) below on all 566 oriented choices of pairs arising with \(1\le A\le B\le320\), including 79 checks in which a prime divided both correction and rotation modulus.

### Gaps

Controlling the multiplier alone bounds the support of \(C_{ij}\). It gives no proved universal bound on the support of \(\kappa_{ij}\).

## Can the two orientations together be computed from the integer sum divisors?

### Takeaway

Writing \(s=a+b,\ t=c+e\), the product of the two orientations admits an exact, positive divisor formula. It is comparable to \(N^{1/3}\gcd(s,t)\) for every normalized pair, regardless of squarefreeness.

### Cited Findings

- The earlier elliptic calculation gives \(s(P+Q)s(P-Q)=N(s-t)^2/[N+st(s+t)]\) at one integer. It supplies the polynomial in the numerator below. [Prior sum function calculation](<../Prime collisions across cube representations/primitive.md>)

### Inferences

Let \(\eta(N)=1\) when \(3\mid N\), \(3\) when \(N\equiv\pm1\bmod9\), and \(9\) when \(N\equiv\pm2\bmod9\). These exhaust represented \(N\). Then
\[
       \eta(N)\gcd(N,st)\,\kappa_{ij}\kappa_{i,-j}
                           =N+st(s+t).                              \tag{2}
\]
Equivalently, with \(h=\gcd(s,t)\), \(e_0=N/\operatorname{lcm}(s,t)\), and \(\eta'=9\) for \(N\equiv2,7\bmod9\), \(3\) otherwise,
\[
                  \eta'\,\kappa_{ij}\kappa_{i,-j}=e_0+h(s+t).
                                                                    \tag{3}
\]

First consider a split \(p\ne3\). Put \(r=\zeta a+\zeta^{-1}b,\ \bar r=\zeta^{-1}a+\zeta b\); the bar exchanges the two \(p\)-adic choices. Then
\[
                     (t-r)(t-\bar r)=t^2+st+N/s.                    \tag{4}
\]
We verify the exact exponents, including double roots. For integral points \(X,Q\) on the cubic whose sums \(S,T\) are \(p\)-units, put \(\delta_p(X,Q)=\min(v_p(x_X-x_Q),v_p(y_X-y_Q))\). If \(S\equiv T\bmod p\), set \(v=x_X-y_X,\ z=x_Q-y_Q\). Both squares equal \(\mathcal D(S)\) and \(\mathcal D(T)\) respectively, for \(\mathcal D(S)=(4N-S^3)/(3S)\). If \(v\) is a unit, exactly one of \(z-v,z+v\) is a unit, and the other has valuation at least \(v_p(S-T)\). If \(v\) is a nonunit, \(\mathcal D'(S)\equiv -S\bmod p\) is a unit, so \(v_p(z-v)+v_p(z+v)=v_p(S-T)\). Since \(2\) is a unit and negation exchanges coordinates, in both cases
\[
                    v_p(T-S)=\delta_p(X,Q)+\delta_p(-X,Q).
\]
If \(S\not\equiv T\bmod p\) both depths and the left side vanish; this observation also applies when only one of \(S,T\) is a unit. For \(p\nmid N\) all rotated sums in (4) are units. Using \(X=U P_i,U^2P_i\) awards their four depths to the two rotation moduli, proving (2) at \(p\), including when two geometric signs meet in the residue field. At an inert prime \(p\nmid N\), a root of (4) would force \(a\equiv b\bmod p\) and \(t\equiv-a\bmod p\). For odd \(p\) this forces \(ce\equiv a^2\bmod p\) by \(N=t^3-3tce\); then \(c,e\) would be roots of \(X^2+aX+a^2\), impossible since \(a\) is a unit. At \(2\nmid N\), both \(s,t\) are odd and the right side of (2) is odd.

For \(p\mid N,\ p\ne3\), put \(T=v_p(N)\). At least one row is primitive at \(p\), by normalization. A primitive row has sum valuation either \(0\) or \(T\), by the local factorization into neutral and nonneutral branches. If the other row has content valuation \(j>0\), its sum valuation \(x\) satisfies \(0<x<T\), indeed it is either \(j\) or \(T-2j\). When the primitive row's sum valuation is \(0\), the right side of (2) has valuation \(x\). When it is \(T\), the right side has valuation \(T\). In both cases this equals \(v_p(\gcd(N,st))\) and the different contents preclude any rotation. If both rows are primitive and both sums are neutral, all three integers \(N,\gcd(N,st),N+st(s+t)\) have valuation \(T\), and a nonidentity rotation cannot preserve the neutral label. This finishes all inert primes dividing \(N\) as well. For the remaining split cases choose the unit sum as \(t\). In (4) each nonunit rotated sum differs from \(t\) by a unit and contributes zero. For a unit rotated sum the preceding two-sheet calculation applies, also at this bad prime. Thus \(v_p(\kappa_{ij}\kappa_{i,-j})=v_p(N+st(s+t))-v_p(s)\). Here \(v_p(s)=v_p(\gcd(N,st))\) because \(v_p(s)=0\) or \(T\).

At three the rotation moduli are units. If \(3\mid N\), one primitive row has sum valuation \(T-1\) for \(T=v_3(N)\ge2\), and the other has positive sum valuation. Hence the valuations of the right side and of \(\gcd(N,st)\) both equal \(T\). If \(3\nmid N\), use the Eisenstein norm (4), with \(\lambda=1-\zeta\) of norm 3. The factor \(t-r=(t-s+3b)+\lambda(a-b)\). In the case \(N\equiv\pm1\bmod9\), one of \(a,b\) is a 3-unit and the other is divisible by three. All sums satisfy \(s\equiv t\equiv N\bmod3\). The two terms therefore have \(\lambda\)-valuation at least two and exactly one respectively. This gives a single factor of three in the norm. If \(N\equiv\pm2\bmod9\), both coordinates of each row have the same nonzero residue modulo three. Since \(s^3+3s(a-b)^2=4N\), we have \(s^3\equiv t^3\bmod27\), hence \(s\equiv t\bmod9\) by the cube-difference valuation. The first term of \(t-r\) now has \(\lambda\)-valuation exactly two and the second at least three, giving two factors of three in its norm. This completes (2).

The cases for \(p\mid N\) above also show \(\gcd(N,st)=\operatorname{lcm}(s,t)\) away from three. When \(3\mid N\) its 3-part is three times that of the lcm. This proves (3). For \(p\ne3\) dividing \(h\), one normalized row is primitive at \(p\) and neutral, hence \(p\nmid e_0\). Thus \(\gcd(h,\kappa_{ij}\kappa_{i,-j})=1\) for every normalized pair. Positivity gives \(N^{1/3}<s,t\le(4N)^{1/3}\), so (3) proves \(\kappa_{ij}\kappa_{i,-j}\asymp hN^{1/3}\) with absolute constants. In particular the scaled symmetric entry \(\eta'\kappa_{ij}\kappa_{i,-j}/h=s+t+N/(st)\) is strictly increasing in \(t>N^{1/3}\) at fixed \(s\), and its matrix on a fixed primitive fiber with common \(N\) has ordinary additive rank at most three.

### Gaps

An additive rank-three representation gives no upper bound here for the multiplicative rank of the individual factors. In the fully general mixed-denominator fiber, the \(N\) in (3) belongs to the pair. For original sums \(S,T'\) and pairwise common content \(g\), the scale-independent scalar is instead \(\eta\kappa_{ij}\kappa_{i,-j}\gcd(n,gST')/(ST')=S+T'+n/(ST')\); this matrix has additive rank at most three on the full list.

## How many difference points can one anchor support with a given correction or norm class?

### Takeaway

One fixed anchor suffices to bound all leaves when their oriented corrections take few values and their rotation moduli are small. A second unconditional estimate permits arbitrarily large moduli on restricted prime supports. Independently, every occurring squareclass of the norm factor yields a point on a complementary elliptic curve; except for the diagonal on \(d=2\), it has infinite order. These tests use the actual differences, including those of signed coordinates.

### Cited Findings

- Rank estimates for solutions of a two-variable unit equation are uniform in the coefficients once a fixed translate has been included as a generator. [Beukers–Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1)
- The earlier cyclic support and division results restrict supports for points in specified multiple subgroups. The present construction translates by one marked point and reads the remaining support from its individual rotation moduli and common reduction branches. [Earlier fixed-rank split-support result](<../../reports/Cube sums with restricted split primes.md>) · [Earlier high-division restriction](../Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md)
- On a fixed elliptic curve canonical height differs by a constant from half the logarithmic abscissa height. Northcott supplies a positive minimum on nontorsion points of bounded degree. Under the weak Lang conjecture, the genus-two uniformity theorem gives an absolute bound for rational points on any one genus-two curve over \(\mathbb Q\). [Silverman, Chapter VIII](https://doi.org/10.1007/978-0-387-09494-6) · [Caporaso's account of the uniformity implication](https://www.mat.uniroma3.it/users/caporaso/CountingPoints.pdf)

### Inferences

**One-anchor counts.** At each split \(p\mid C_{ij}\) choose the prime above \(p\) dividing \(\alpha_R=u+\omega v\), and take it with exponent \(v_p(C_{ij})\). This defines the oriented ideal \(\mathfrak c_{ij}\). It can be read from the difference of the two infinity labels in the order-three flex group. The triple \(u,v,w\) is primitive, so at a split prime at most one of the primes above it divides \(\alpha_R\). Unique factorization of ideals and (1) give
\[
      (\alpha_R)=(1-\omega)^{\epsilon}\mathfrak c_{ij}\mathfrak g_{ij}^3,
             \qquad N\mathfrak g_{ij}=\kappa_{ij},\quad
             \epsilon=\mathbf1_{3\mid dw}.
\]
If \(\mathfrak c_{ij}\) takes at most \(D\) values over the leaves and \(\kappa_{ij}\le X\), there are \(O(DX)\) leaves with an absolute constant. There are \(O(X)\) Eisenstein ideals of norm at most \(X\), by counting generators in planar disks. The ideal of \(\alpha_R\) determines it up to six units. Its coefficients give \(u,v\), then \(w>0\) is determined, and the anchor recovers the leaf. In particular if an oriented correction record differs from a fixed template on at most \(k\) input primes then \(D\ll_k(1+\log(2n))^k\). At a fixed anchor the sum over its \(p\mid dW_i\) of the numbers of possible positive exponent-and-orientation choices is \(O(\sum_{p\mid dW_i}(1+v_pW_i))=O(\log(2n))\); choose the changed positions and their new values, including zero. Arbitrarily many large prime powers may occur in the common correction.

There is also a count uniform in the magnitudes of **all** the \(\kappa_{ij}\). If \(\operatorname{supp}(C_{ij}\kappa_{ij})\) lies in \(S\) plus at most \(k\) other primes chosen from a pool of \(b\) primes, the number of leaves is
\[
                      \le C^{1+|S|+k}\sum_{j=0}^k\binom bj.
\]
It suffices to prove a uniform \(C^{1+|S|}\) count for signed \(R\) whose norm \(Q_R\) is supported on \(S\cup\{3\}\). Let \(\alpha=u+\omega v,\ \beta=\bar\alpha,\ z=\alpha/\beta\). These are units outside the allowed primes. Write \(z=z_0G^3\) with \(G\) an \(S\cup\{3\}\)-unit; there are at most \(6\cdot3^{2|S|+1}\) choices of \(z_0\) by Eisenstein unique factorization. Set \(A=-\omega,\ B_0=-\omega^2,\ c^3=d/(B_0z_0)\). Then \(dw^3=\beta^3z(Az+B_0)\), so \(V=cw/(\beta G)\) satisfies \(V^3=1+(A/B_0)z\). The three nonzero factors \(V-\omega^j\) are integral outside the allowed places and their product is a unit there. Subtract two factors to get a unit equation in a field of degree at most six. Its joint unit rank is \(O(1+|S|)\). The solutions determine \(V\), then \(z\), then the projective ratio \(u:v\), and hence the signed rational point on the fixed twist. This proves the claim. If \(C_{ij}=\kappa_{ij}=1\), then \(Q_R=1\) or \(3\); enumerating those two norms gives \(d\in\{1,2,9\}\). In particular such a pair is impossible on any other core.

**Squareclass bound.** Write \(Q_R=B k^2\) with \(B\ge1\) squarefree. This squareclass is precisely that of \(3^\epsilon C_{ij}\kappa_{ij}\). Let \(x=k/w>0,\ y=(u-v)/(u+v)\); the denominator is nonzero since the sum of the cubes is positive. Then
\[
        3y^2=4B^3x^6/d^2-1,\qquad
        (X,Y)=(-3/x^2,\,9y/x^3)\in E^+_{B,d}(\mathbb Q),\quad
        E^+_{B,d}:\ Y^2=X^3+108B^3/d^2 .                           \tag{5}
\]
Indeed \(4Q_R=(u+v)^2+3(u-v)^2\) and \((u+v)Q_R=dw^3\). The second formula follows on substitution. Since \(X\) gives the positive \(x\), the pair \((X,Y)\) gives \(y\), and \(y\) recovers \(R\) by \(((u+v)/w)^3=4d/(1+3y^2)\) with positive sum. Thus the map at fixed \(B,d\) is injective. It is the quotient of the genus-two sextic by \((x,y)\mapsto(-x,-y)\). The other elliptic quotient via \((x^2,y)\) is isomorphic to \(Y^2=X^3-432d^2\): writing \(a_0=4B^3/d^2\), the intermediate model has constant \(-27a_0^2=-432d^2(B/d)^6\). Distinct squarefree \(B\)'s give distinct quadratic-twist classes of the displayed \(E^+_{1,d}\), because the ratio of their coefficients is a sixth power only if the ratio of the \(B\)'s is a square.

The indicated point on \(E^+\) is nontorsion unless \(R=(1,1)\) on \(d=2\). For any \(E:Y^2=X^3+c,\ c>0\), the rational torsion order divides six. At good primes \(p\equiv2\bmod3\) its reduction has \(p+1\) points by the bijectivity of cubing. Choosing these primes in progressions and using injectivity on prime-to-\(p\) torsion excludes every prime larger than three, bounds the 2-part by two and the 3-part by three. Rational nontrivial 3-torsion has \(X=0\): the other root \(X^3=-4c\) of the 3-division polynomial gives \(Y^2=-3c\). If 6-torsion exists, both rational 2- and 3-torsion exist, so \(c\) is both a rational cube and square, hence a sixth power. On the isomorphic \(Y^2=X^3+1\) the six torsion points are \(O,(-1,0),(0,\pm1),(2,\pm3)\). In all cases a torsion point with negative \(X\) must have \(Y=0\). Equation (5) would then give \(u=v\). Primitivity and the positive cube sum force \(u=v=1,\ d=2,\ w=1\). For \(d=1\) there are no positive original marks by the exponent-three case of Fermat's theorem. At \(d=2\) the displayed exception contributes at most one leaf per anchor.

Let \(H=1+\log(2n)\), \(r_B=\operatorname{rank} E^+_{B,d}(\mathbb Q)\). For a fixed anchor and \(B\), the number of leaves satisfies the absolute bound
\[
               \#\{j:Q_{P_i-P_j}\in B\mathbb Q^{\times2}\}
            \le C\left(1+C\sqrt{\frac{H}{1+\log(dB)}}\right)^{r_B}. \tag{6}
\]
To verify the upper height bound, apply a secant to the original homogeneous rows \([A:B':m]\), \([E:C':m]\), with the second row interchanged for subtraction. The two coefficients of the third linear factor in the cubic on this secant are \(A^2E+(B')^2C'-n\) and \(AE^2+B'(C')^2-n\), both \(O(n)\). Every initial coordinate is \(O(n^{1/3})\); the three coordinates of the unnormalized third intersection are \(O(n^{4/3})\). Reduction and negation preserve this upper bound for \(|u|,|v|,w\). Thus \(B,k,w\), the rational \(X\), and \(c=108B^3/d^2\) all have logarithmic heights \(O(H)\). Over \(\mathbb Q(\sqrt[6]c)\), scale to \(Y^2=X^3+1\), which shows \(\widehat h(X,Y)\ll H\) absolutely.

For the matching minimum, replace \(c\) by the sixth-power-free positive integer \(c_0\) representing \(108B^3d^4\) modulo rational sixth powers. If \(p\ge5\) divides \(dB\), the exponent \(3v_pB+4v_pd\) is nonzero modulo six since \(v_pB\in\{0,1\}, v_pd\in\{0,1,2\}\). Thus \(\operatorname{rad}(c_0)\ge\operatorname{rad}(dB)/6\). For any nontorsion rational point \((X_0,Y_0)\) on the \(c_0\)-model write \(X_0^3/c_0=U/V\) in lowest terms with \(V>0\). Every \(p\mid c_0\) divides \(UV(U+V)\). Only \(v_p(U/V)=0\) requires checking: \(3v_p(X_0)=v_p(c_0)\) then forces \(v_p(c_0)=3\), and \(Y_0^2=c_0(U+V)/V\) forces \(p\mid U+V\). The three factors are nonzero since 2- or 3-torsion was excluded. It follows that \(h(U/V)\ge(\log\operatorname{rad}(c_0)-\log2)/3\). On the fixed curve the canonical height equals \(h(U/V)/6+O(1)\), since \(U/V\) is the cube of the scaled abscissa. Finally \(\operatorname{rad}(dB)^3\ge dB\). Northcott on the fixed curve over degree at most six supplies a uniform positive lower bound for the remaining bounded range. Thus the least nonzero canonical height is \(\gg1+\log(dB)\). Euclidean packing in the norm \(\sqrt{\widehat h}\), with the torsion of size at most six, proves (6).

In particular \(dB\ge n^\delta\) allows even \(r_B=O_\delta(\log\log n)\) while giving a fixed logarithmic power per class. On a rank-zero complementary twist the class is absent for \(d\ne2\). Under genus-two uniformity over \(\mathbb Q\), the smooth projective form of the first curve in (5) gives an absolute bound per squareclass independently of both ranks.

### Gaps

The full number of squareclasses at an anchor is uncontrolled, and nothing established here bounds the original count across them. The degree-two map and the height gap give an actual new class bound with a different elliptic rank. Ordinary genus-two uniformity alone supplies no count of the classes. The original polylogarithmic upper bound remains open.

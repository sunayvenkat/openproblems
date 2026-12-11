# Effective rank tests for ratios of coordinate sums

## When do two occurrences on the three-sum elliptic curve force rank at least two?

### Takeaway

Two occurrences of the same three normalized sums at a sufficiently large common primitive input give independent auxiliary elliptic points. In auxiliary rank at most two there are at most three occurrences. The threshold is an effective absolute power of the largest ratio. Individual primitivity of the three pairs is unnecessary when their six coordinates have a prescribed common gcd. The proof gives a lower bound for the height of **each** of the sum and the difference, including across distinct common gcds.

### Cited Findings

- The previous project constructed the three-sum curve and its height annulus. It obtained eventual independence for each fixed triple by an ineffective Faltings argument for a cubic cover in the torsion-translate case. [Prescribed ratios of primitive coordinate sums](../Prescribed%20ratios%20of%20primitive%20coordinate%20sums.md)
- Explicit comparison between the canonical and naive heights is available for a Weierstrass equation. The elementary resultant proof recalled below suffices for the variation in this family. [Cremona, Prickett and Siksek](https://johncremona.github.io/papers/CPS.pdf)
- Positive rational numbers cannot satisfy \(r^3+s^3=t^3\). This is the exponent-three case of Fermat's last theorem. [Darmon and Merel, §1](https://doi.org/10.1515/crll.1997.490.81)

### Inferences

Fix distinct positive integers \(u_1,u_2,u_3\) of gcd one and \(U=\max u_i\). An occurrence at \(n\) consists of the three coordinate sums \(s_i=m u_i\) of positive representations. For that occurrence put
\[
 g=\gcd(a_1,b_1,a_2,b_2,a_3,b_3),\qquad N=n/g^3,\qquad l=m/g .
\]
The integer \(g\) divides \(m=\gcd_i s_i\). Write \(t_i=|a_i-b_i|/g\), \(T=4N/l^3=4n/m^3\), and
\[
 A=3u_1u_2u_3,\quad e_i=A u_i^3,\quad
 E:y^2=F(x)=x^3+a_2x^2+a_4x+a_6=\prod_i(x-e_i).
\]
Then \(T-u_i^3=3u_i(t_i/l)^2\), so
\[
 R=(AT,3A^2 t_1t_2t_3/l^3)\in E(\mathbb Q).
\]
The case of an equal-coordinate row would force \(n=2a^3\); in that case Fermat's theorem on \(x^3+y^3=2z^3\) leaves only equal coordinates. Thus this case supplies no triple. Choose the positive ordinate. For two distinct scales \(m,m'\) at the same \(n\), the two abscissas differ and hence both \(R'-R\) and \(R'+R\) are nonidentity.

**The two-sign bound.** With \(N,N'\) the two collective primitive inputs, there is an effective absolute constant \(c\) such that
\[
 \log\gcd(N,N')\le 12\widehat h(R'\pm R)+c\log(2U).                       \tag{1}
\]
The normalization of \(\widehat h\) is \(\widehat h=\tfrac12h(x)+O_E(1)\). The same argument works across different original inputs if the two displayed abscissas are distinct.

Here are the four arithmetic steps.

1. **Height of one mark.** Write \(T=H/B\) in lowest positive terms. Because each \(l u_i\) divides \(N\), \(l\mid N\), whence \(B\mid l^2\). If \(b_i\) is the denominator of \(t_i/l\), then \(b_i^2\mid 3u_i B\). The numbers \((u_i\pm t_i/l)/2\) are the six collectively primitive coordinates divided by \(l\); their least common denominator is exactly \(l\). Therefore \(l\mid 2\operatorname{lcm}_i b_i\), and
   \[
          l^2\mid 12B\operatorname{lcm}_i u_i.
   \]
   Positive summands give \(U^3\le T<4U^3\) and \(l\asymp N^{1/3}/U\). In particular \(h(T)=\frac23\log N+O(\log(2U))\). Multiplication by \(A\) changes its height by at most \(\log A\). All coefficients of the nonsingular integral model are bounded by fixed powers of \(2U\). The degree-four pair defining \(x(2R)\) on the projective line has coefficients and nonzero resultant of this size. The resultant identities bound the discrepancy \(|h(x(2R))-4h(x(R))|\ll\log(2U)\), including common denominators. Telescoping gives, with effective absolute constants,
   \[
                \widehat h(R)=\tfrac13\log N+O(\log(2U)).                 \tag{2}
   \]

2. **Depth at an arbitrary prime.** Let \(p^a\parallel N\). Some row after the simultaneous division by \(g\) is primitive at \(p\). For that row \(N=(a_i/g+b_i/g)((a_i/g)^2-(a_i/g)(b_i/g)+(b_i/g)^2)\). If \(p\) divides its sum, the quadratic factor is a unit for \(p\ne3\); it has valuation precisely one for \(p=3\), by substituting \(a_i/g=-b_i/g\bmod3\). Thus either \(v_p(l)=0\) or \(v_p(l)=a-v_p(u_i)-\delta\) with \(0\le\delta\le v_p(3)\). Since \(x(R)=4AN/l^3\),
   \[
           |v_p(x(R))|\ge a-7v_p(6u_1u_2u_3).                            \tag{3}
   \]
   Indeed in the latter case \(v_p(x)=v_p(4A)-2a+3v_p(u_i)+3\delta\), and \(v_p(4A)+3v_p(u_i)+3\delta\le7v_p(6u_1u_2u_3)\). If the right side of (3) is negative its use below costs no valuation. This argument includes bad reduction and arbitrary imprimitive rows.

3. **Boundary points and the addition correspondence.** Write \(D=R'\pm R\ne O\) and \(v=x(D)=b/c\) in lowest terms with \(c>0\). The two points at abscissa zero are \(Z=(0,\sqrt{a_6})\) and \(-Z\), and \(a_6<0\). The number \(x(2Z)=a_4^2/(4a_6)-a_2\) cannot be the abscissa of any rational point. If it were, \(2Z\) itself would be rational, since it would equal one of the two points with that abscissa. Conjugation negates \(Z\), so \(4Z=O\). For a point \(P\) with \(2P=(e_i,0)\) the identity
   \[
           (x(P)-e_i)^2=(e_i-e_j)(e_i-e_k)
   \]
   follows by translating the root to zero and using the doubling formula. Substituting \(x(P)=0\) yields \(1/e_i=1/e_j+1/e_k\), or \((1/u_i)^3=(1/u_j)^3+(1/u_k)^3\), which is impossible. Also \(v\ne0\). These facts exclude all rational nonzero boundary differences, irrespective of the torsion structure of \(E\).

   For \(x=x(R),z=x(R')\), the usual sum and difference of abscissas give the biquadratic
   \[
    (x-v)^2z^2-2[xv(x+v)+2a_2xv+a_4(x+v)+2a_6]z
      +(xv-a_4)^2-4a_6(x+v+a_2)=0 .
   \]
   It follows by substituting the chord slopes for \(R\pm D\); as a polynomial identity it also extends to the exceptional finite chords. Homogenize separately in \(x,z\) and multiply by \(c^2\). Its corner coefficients at \((\infty,\infty),(\infty,0),(0,\infty),(0,0)\) are respectively
   \[
                 c^2,\qquad b^2,\qquad b^2,\qquad
                 c[(a_4^2-4a_6a_2)c-4a_6 b].
   \]
   Each is a nonzero integer by the preceding boundary argument.

4. **Product of the forced prime powers.** For \(a=\min(v_p N,v_p N')\), set \(h_p=\max(0,a-7v_p(6u_1u_2u_3))\). By (3) the two abscissas reduce independently to zero or infinity modulo \(p^{h_p}\) in primitive projective coordinates. If \(h_p>0\), all but the corresponding corner monomial vanish modulo \(p^{h_p}\); its coordinate factors are units. Thus \(p^{h_p}\) divides its corner coefficient. The two middle coefficients are equal, and each prime need only be assigned once. Taking the product of the three distinct coefficients gives
   \[
    \log\gcd(N,N')\le7\log(6u_1u_2u_3)+6h(b/c)+O(\log(2U)).
   \]
   Apply the canonical comparison in step 1 to \(D\). This proves (1).

**Effective independence.** If \(N=N'\), write \(L=\log N\), \(J=\log(2U)\). For \(L>CJ\), (2) makes both marks nontorsion. If they lie on one rational line modulo torsion, choose the sign such that
\[
 \widehat h(R'\pm R)=(\sqrt{\widehat h(R')}-\sqrt{\widehat h(R)})^2
                      \ll J^2/L .
\]
Compare with (1) to conclude \(L\ll J\), a contradiction on increasing the absolute effective \(C\). Thus at rank at most one, at most **one** scale occurs in a given collective content whenever \(N>(2U)^C\). In particular this holds throughout any cube-free input (not just squarefree), since every row then has unit common divisor. For arbitrary \(n\), (1) also rules out a nonzero torsion difference whenever its cube-free core is larger than \((2U)^C\), since that core divides both \(N,N'\).

**A sharper local bound and the rank-two conclusion.** The following improvement is uniform even at bad primes:
\[
        \log\gcd(N,N')\le5\widehat h(R'\pm R)+O(\log(2U)).                \tag{1a}
\]
Use \(L_0=2|a_6|\) and the integral change of model \(X=L_0^2 x,Y=L_0^3 y\). The three points \(O,Z,-Z\) still have abscissas infinity and zero. The points \(\pm2Z\) now have the integral rational abscissa \(\xi=L_0^2(a_4^2/(4a_6)-a_2)\). Their ordinates and those of \(\pm Z\) are algebraic integers in \(K=\mathbb Q(\sqrt{-3})\) by the tangency formula \(y(2Z)=-\sqrt{a_6}-a_4 x(2Z)/(2\sqrt{a_6})\) in the old coordinates. All these fixed coordinates have height \(O(\log(2U))\). Fix one extension of each \(v_p\) to \(K\) normalized by \(v_p(p)=1\). For a formal point \(F\) reducing to \(O\) use parameter \(t=-X(F)/Y(F)\) and depth \(v_p(t)=-v_p(X(F))/2>0\). The formal group law has integral coefficients on any integral Weierstrass model, so points of depth at least \(b>0\) form a subgroup. [Silverman, Chapters IV and VII](https://doi.org/10.1007/978-0-387-09494-6)

Put \(M=6u_1u_2u_3 L_0\), so \(\log M\ll\log(2U)\). For \(p^a\parallel N\), step 2 before taking absolute values shows that either \(v_p(X(R))\ge a\) or \(v_p(X(R))\le-2a+C_1v_p(M)\). In the latter case \(R\) is formal of depth at least \(a-C_2v_p(M)\) whenever this is positive and \(C_2\) is large enough. In the former case let \(z_0=L_0^3\sqrt{a_6}\). The integral equation gives \(v_p(Y(R)^2-z_0^2)\ge a\). If \(a>2v_p(2z_0)\) then for a suitable sign \(\sigma\), \(v_p(Y(R)+\sigma z_0)=v_p(2z_0)\) and \(Y(R)\) is close to \(\sigma z_0\). The chord formula gives
\[
 X(R-\sigma Z)=\big((Y(R)+\sigma z_0)/X(R)\big)^2-L_0^2 a_2-X(R).
\]
Consequently \(R-\sigma Z\) is formal of depth at least \(a-v_p(2z_0)\). Here \(v_p(2z_0)\ll v_p(M)\) also over the ramified prime. For all \(a\) this proves that above depth \(a-C_3 v_p(M)>0\) each mark is in one of the three formal neighborhoods of \(O,\pm Z\).

With \(e=\min(v_pN,v_pN')\), their sum or difference \(D\) is therefore formal-close to some \(S\in\{O,\pm Z,\pm2Z\}\) at depth \(b_p=e-C_3v_p(M)\) if this is positive. For an integral affine \(S\) and formal \(F\) of depth at least \(b_p\), the relation \(X(S+F)=X(S)+O_p(p^{b_p})\) holds on this model, even in bad reduction. Indeed the standard formal Laurent series are \(X(F)=t^{-2}-L_0^2a_2+O(t^2),Y(F)=-X(F)/t\). The slope of the chord to \(S=(X_S,Y_S)\) is \(-1/t-X_S t-Y_S t^2+O(t^3)\); all coefficients are integral because \(1-X_S/X(F)\) is a unit power series. Substitution into \(X(S+F)=\text{slope}^2-L_0^2a_2-X(F)-X_S\) gives constant term \(X_S\) and integral higher terms.

Write \(X(D)=a'/b'\) in lowest terms. The three cases above imply respectively \(b_p\le\tfrac12v_p(b')\), \(b_p\le v_p(a')\), or \(b_p\le v_p(a'-\xi b')\). Neither of these numerators vanishes by the boundary argument in step 3. The three groups of primes may be disjointly assigned to one of the possibilities, and summation proves
\[
 \log\gcd(N,N')\le C_3\log M+\tfrac12\log b'+\log|a'|+
     \log|a'-\xi b'|\le\tfrac52 h(X(D))+O(\log(2U)).
\]
The coordinate scaling changes \(h\) by at most \(2\log L_0\). This proves (1a).

For a fixed collective \(N\) with \(\log N>C\log(2U)\), normalize the signed nonzero free vectors to unit length. Equations (1a) and (2) show that the squared chord between distinct directions from different occurrences is at least \(3/5-O(\log(2U)/\log N)\), for both signs. Explicitly divide \(\widehat h(R'\pm R)-(\sqrt{\widehat h(R)}-\sqrt{\widehat h(R')})^2\) by \(\sqrt{\widehat h(R)\widehat h(R')}\). The lower bound is bigger than \(2-\sqrt2\) for large absolute \(C\). In rank two eight directions on the unit circle include two with angle at most \(\pi/4\), violating that inequality. Thus there are at most six signed directions and **three occurrences**. This extends the previous special rank-two progression calculation to all three-sum shapes with an effective absolute-power threshold. [Earlier progression-specific angular estimate (7a)](../triples-and-divisor-products.md)

**Counting when contents vary.** Let \(d\) be the cube-free core and \(r=\operatorname{rank}E(\mathbb Q)\). In one fixed \(n\), (2) places all marks in a ball of radius \(O(\sqrt{\log(2n)+J})\). If \(\log d\ge C J\), (1) keeps distinct marks at distance \(\gg\sqrt{\log d}\) in the free lattice. Disjoint Euclidean balls bound their count by
\[
        \left(1+C'\sqrt{\frac{\log(2n)+J}{\log d}}\right)^r .
\]
The bound applies on every cube multiplier without enumerating all contents. The rank is that of the single auxiliary triple.

### Gaps

- Rank one can support many positive triples at different normalized inputs. Rank at least two can support two or more independent marks at one input. The estimates above yield an effective restriction on repeated patterns, without a uniform bound for all patterns. [Original examples and rank certificates](../Prescribed%20ratios%20of%20primitive%20coordinate%20sums.md)

## What can be certified on a particular exceptional core, including large divisor factors?

### Takeaway

A rank-one certificate for triples forbids a complete three-by-two incidence pattern in a single cube-free input and can be used even when both divisor blocks have many divisors. Torsion on any of the five elliptic quotients gives a computable finite list of normalized four-row inputs.

### Cited Findings

- A smooth intersection of the relevant three diagonal quadrics has genus five, with five sign-character elliptic factors of its Jacobian. [Stoll, §2](https://arxiv.org/pdf/1711.00500#page=2)
- An elliptic curve over \(\mathbb Q\) with full rational two-torsion has torsion exponent dividing 24 by Mazur's classification. Factoring division polynomials therefore suffices to enumerate it. [Mazur](https://www.numdam.org/item/PMIHES_1977__47__33_0/) · [Silverman, Chapters III and VIII](https://doi.org/10.1007/978-0-387-09494-6)
- Under Vojta's height conjecture, rational point heights in a smooth family of projective genus-at-least-two curves over a scheme are bounded linearly in a height of the parameter plus a constant. The stack-discriminant term vanishes for a scheme parameter space. [Ascher and Javanpeykar, Theorem 1.1 and remarks](https://nyjm.albany.edu/j/2017/23-80v.pdf#page=3)

### Inferences

**A divisor-incidence inequality.** Let \(n\) be cube-free, \(G\) arbitrary, and let \(\mathcal V\) be any superset of the actual buckets \(v=s/\gcd(s,G)\), for example the divisors of \(n/\gcd(n,G)\). Use the divisors \(x\) of \(\gcd(n,G)\) as left vertices, and the buckets as right vertices; each actual \(s\) gives exactly one edge \((\gcd(s,G),v)\). Write \(D=\tau(\gcd(n,G)), V=|\mathcal V|\). For a left triple \(x_1,x_2,x_3\), remove its common gcd to form \(u\); \(U\le G\). Any two distinct common right neighbors would give two different scales of \(u\) at this same primitive input. If \(n>(2G)^C\), this requires two independent points on \(E_u\). Define a hypergraph \(\mathcal H\) on the left vertices whose edges are triples *allowed* to have rank at least two. One explicit choice admits a triple when the computable upper bound \(\dim_{\mathbb F_2}\operatorname{Sel}_2(E_u)-2\) is at least two. The set of common left neighbors of any two right vertices has all its triples in \(\mathcal H\); let \(b\ge2\) bound the size of such a clique. Double counting paths yields
\[
    \sum_{x}\binom{\deg(x)}2\le b\binom V2,\qquad
    U(n)\le\frac{D+\sqrt{D^2+4bD V(V-1)}}2 .                        \tag{4}
\]
Thus if each feasible triple has certified rank at most one, \(b=2\), regardless of the complexity of the residual divisors. A clique bound from a weaker set of certificates also works. Cube-free is more than required if all occurrences under consideration have one common content. The saving in (4) is a factor of order \(\sqrt D\) over the crude \(DV\) in balanced cases; it alone still allows superpolylogarithmic counts when both sides grow.

The rank-two theorem also prohibits three left vertices of certified auxiliary rank at most two from sharing four right neighbors. Let \(b_2\ge2\) bound the maximum size of a set of left vertices all of whose triples are allowed auxiliary rank at least three. Then \(\sum_x\binom{\deg(x)}4\le b_2\binom V4\). Since \(\binom j4\ge(j-3)_+^4/24\), convexity gives \(U(n)\le3D+b_2^{1/4}D^{3/4}V\). In particular \(b_2=2\) suffices if all relevant Selmer rank bounds are at most two.

**Four-quotient torsion test.** For any quartet of distinct normalized ratios \(u_i\mid G\) use
\[
       C:\quad y_i^2=(T-u_i^3)/(3u_i).
\]
Each quotient \(F_I:Y^2=\prod_{i\in I}(T-u_i^3)/(3u_i)\), with \(|I|=3,4\), is elliptic after choosing a rational branch point as origin. Its map to the \(T\)-line has degree two. For the triples take infinity as origin. For the quartic use \(T=a+1/z\) at one branch \(a=u_i^3\), \(Y'=z^2Y\), obtaining a cubic in \(z\); scaling its leading coefficient gives a monic model. The substitutions and inverse linear fractional transformations have bounded degree and coefficients of logarithmic height \(O(\log(2G))\). Thus \(h(T)=2\widehat h_I(P_I)+O(\log(2G))\) by the same duplication proof as before. If any quotient image is torsion, \(h(T)\ll\log(2G)\). Reduce all eight original coordinates by their common gcd \(g\); the step-1 denominator proof works for four rows and gives \(n/g^3\le (2G)^{C'}\), effective and absolute. Explicitly, factor each 24-division polynomial, evaluate its rational torsion abscissas, convert back to \(T\), and test the four rational squares and the positive range. This lists the actual normalized input for every candidate. Whenever any factor has certified rank zero this gives the full list for its shape. Every quartet with \(n/g^3>(2G)^{C'}\) has all five factors of positive rational rank.

There is a fast local check on the fourth quotient. Above \(T=0\) its two points are rational, with ordinates \(\pm\prod u_i/9\). At any good \(p\ge5\) away from \(3\prod u_i\prod_{i<j}(u_i^3-u_j^3)\) dividing the numerator of nonzero \(T\), the actual point reduces to one of them. Its difference from this boundary point is nonzero in the formal group and has infinite order (the formal group at an odd prime of good reduction over \(\mathbb Q_p\) is torsion-free). Thus the quartic quotient has positive rank even without an archimedean size condition.

**Conditional cap on all exceptions.** Use the family of the four diagonal equations over the open affine scheme of distinct nonzero parameters \(u_i\) with distinct cubes, with smooth projective fibers given in \(\mathbb P^4\) by eliminating \(T\) in three diagonal quadrics. The parameter coordinates have height \(O(\log(2G))\). The total space admits a projective compactification; on the positive affine chart \(T=u_1^3+3u_1 y_1^2\) has height bounded by a fixed multiple of the total-space and base heights plus a constant. The cited uniform height theorem, applied to this family, therefore gives \(h(T)\ll\log(2G)\) under Vojta. The same denominator argument bounds every collectively primitive four-row input by \((2G)^{C_V}\). In particular if the cube-free core is larger than this, every bucket has at most three rows. The constant from the conjectural theorem is not claimed effective. This does not constrain the complementary large-\(G\) range, and previously published project conditions on Vojta also exist.

### Gaps

- No rank-one bound for every collection of three divisors was found. Some realized three-sum curves have certified rank two. The bound (4) is a decidable certificate, and ranks not certified small can be retained as hyperedges. The unconditional division-polynomial list covers torsion images only. [Prior rank-two construction](../Prescribed%20ratios%20of%20primitive%20coordinate%20sums.md)

## How much does independence of the original marked points control one occupied ratio group?

### Takeaway

A dependent tuple of \(k\) marks on the original twist has collectively primitive input at most an effective power of its normalized ratios. The existing canonical pairing estimate gives a stronger linear-in-\(k\) exponent. Short independent supports yield a signed-subset counting bound, which still depends on the rank of the original twist.

### Cited Findings

- Points on a transverse curve in \(E^k\) lying in a proper algebraic subgroup have explicitly bounded height, with linear dependence on curve height at fixed degree. The result includes CM curves over the algebraic closure. [Veneziano and Viada, Theorem 1.2](https://arxiv.org/pdf/2006.02538#page=2)
- The earlier calculation gives \(\widehat h(P_i)=\frac19\log N_i+O(1)\) and \(|\langle P_i,P_j\rangle|\ll 1+h(s_i/s_j)\), uniformly in individually imprimitive rows and the twist. A signed Gram argument there already bounds close ratio groups by twice their rank under its stated angular hypothesis. [Earlier formulas (8) and rank consequences](../triples-and-divisor-products.md)

### Inferences

Write \(n=dm_0^3\) with \(d\) cube-free. For each selected row let \(g_i=\gcd(a_i,b_i), N_i=n/g_i^3\). Dividing its coordinates by \(m_0\) gives a rational point on \(F_d\) with least common denominator \(q_i=m_0/g_i\), since \(g_i\mid m_0\). If \(g=\gcd_i g_i\), the collective primitive input is **exactly**
\[
        N=n/g^3=d\operatorname{lcm}_i(q_i)^3=\operatorname{lcm}_i N_i .
\]
In particular \(\log N\le\sum_i\log N_i\). To apply the transverse-curve theorem, divide the original coordinates by \(\sqrt[3]n\) and pass to the fixed curve \(E:F_1\), equivalently \(Y^2=X^3-432\) with \(X_i=12\sqrt[3]n/s_i\). The projective height of one coordinate is comparable to \(\log N_i\) by the first identity above. The height on the product is the sum of canonical heights, so it bounds \(\log N\) from below up to the factor nine and an additive \(O(k)\); one must not replace it by the height of any one mark without further justification.

Put \(u_i=s_i/\gcd_j s_j\) and \(U=\max u_i\). The subvariety of \(E^k\) defined by common \(u_i X_i\) is an irreducible curve after taking closure of its affine locus. Over the common coordinate \(X\) the radicands are \((X/u_i)^3-432\). Their finite simple zero sets are pairwise disjoint since the positive \(u_i\)'s are distinct, so the \(k\) squareclasses are independent. Each independent sign change negates one elliptic coordinate and fixes the others. If the curve lay in a proper abelian translate then a nonzero row of endomorphisms of \(E\) would be constant on it (a proper abelian subvariety in a power of an elliptic curve is killed by such a row). Subtracting the identity after a single sign change forces twice the corresponding nonzero endomorphism to be constant on a nonconstant projection, a contradiction. The degree is \(O_k(1)\) by ordinary Bézout. Its normalized Chow height is \(O_k(\log(2U))\): take common \(X\) to be roots of unity, yielding infinitely many points of projective height \(O_k(\log(2U))\); the resulting Zariski-dense set bounds the essential minimum, and Zhang's inequality gives the claimed Chow bound. [Veneziano and Viada, §2, including Zhang's inequality](https://arxiv.org/pdf/2006.02538#page=5)

Thus any endomorphism dependence modulo torsion places the tuple in a proper algebraic subgroup and gives \(\log N\ll_k\log(2U)\). Comparably, the project's canonical estimates sharpen this for rational linear dependence. For any \(p\mid n\), the original common-divisor exponent of a single row is 1-Lipschitz as a function of the sum exponent: away from three the function on allowed exponents is \(x\mapsto\min(x,(v_p(n)-x)/2)\); the three-adic endpoint obeys the same Lipschitz inequality. Equivalently one may avoid that local detail here: since a normalized coordinate-sum tuple has least common denominator \(l\) as in step 1, individual reduced differences have denominators whose *squares* all divide \(3u_i B\). More directly use the proved Lipschitz bound to conclude \(g_i/g\mid \operatorname{lcm}_j u_j\), since at each prime some \(g_j\) has the minimal local exponent and \(|v_pg_i-v_pg_j|\le|v_p s_i-v_p s_j|\le\max_j v_p u_j\). Therefore for a general tuple \(N_i\ge N/(\prod_j u_j)^3\ge N/U^{3k}\). The off-diagonal entries of its Gram matrix are \(O(\log(2U))\). Strict diagonal dominance now gives
\[
        \log N>C k\log(2U)\quad\Longrightarrow\quad
        P_1,\ldots,P_k\text{ are linearly independent over }\mathbb Q .
\]
If all \(u_i\mid G\), replace the factor \(U^{3k}\) by \(G^3\). The constants in the earlier rational-map proof are effective. Because the points in \(F_d\) are rational and the nonreal CM endomorphism is negated to its conjugate by complex conjugation, rational independence implies independence over the CM endomorphism ring as well: subtract the conjugate of a putative \(a_i+b_i\omega\) relation to annihilate \(\sum b_iP_i\), then use rational independence twice. [Local Lipschitz proof, equations (6) and (7)](../Separation%20of%20the%20coordinate%20sums.md)

**Sparse subset bound.** Suppose a group of \(M\) marks in \(F_d(\mathbb Q)\) has all subsets of cardinality at most \(2s\) independent, \(2s\le M\), and put \(r=\operatorname{rank}F_d(\mathbb Q)\). All \(2^s\binom Ms\) signed sums with support exactly \(s\) are distinct modulo torsion. Random independent signs make their mean squared height at most \(Cs\log(2n)\), by cancellation of cross terms, so at least half lie inside the corresponding ball of radius \(\sqrt{2Cs\log(2n)}\). Every nontorsion point of \(F_d(\mathbb Q)\) has height \(\gg\log(2d)\) uniformly. Indeed on the fixed short curve \(X^3=1728d/(a+b)^3\); if \(X^3/1728=A/B\) is reduced then \(d\mid |A|B^2\), so \(h(X)\ge\frac19\log d-O(1)\). The fixed-curve canonical comparison and Northcott for the finitely many remaining \(d\)'s finish the claim. Packing disjoint balls gives
\[
       2^{s-1}\binom Ms
         \le \left(1+C\sqrt{\frac{s\log(2n)}{\log(2d)}}\right)^r .       \tag{5}
\]
For instance the independence hypothesis holds in a fixed \(G\)-bucket if \(\log d>C's\log(2G)\). Compare (5) with the often stronger existing Welch bound when all pair ratios are small. Neither argument bounds arbitrarily large separated families at growing rank.

**An exact independence certificate.** At the squarefree input \(1729\), the rows \((1,12),(9,10)\) give \(P=(1596,-52668),Q=(1092,-3276)\) on \(y^2=x^3-432\cdot1729^2\). At good inert 11, \([4]P=O,[4]Q=(5,5)\); at good inert 23, \([8]P=(16,6),[8]Q=O\). These are ordinary chord calculations modulo the indicated primes. The nonzero outputs have order three, since the group orders are 12 and 24 (cubing is bijective). Rational torsion is trivial: reduction at 5 and 11 bounds its order by six; the two-division cubic has no rational root and \(\psi_3=3x(x^3-1728\cdot1729^2)\) gives no rational point of order three. A primitive linear relation would have both coefficients divisible by three, a contradiction.

### Gaps

- To cover a whole fiber by (4) or (5) one would need a uniform bound on possible high-rank patterns or on the number of separated groups. The known squarefree quartet and rank-two triple examples allow both possibilities. The explicit height theorem controls tuples with a dependence and gives no upper bound on the number of independent tuples across unknown divisor groups. No unconditional solution of problem 829 follows. [Earlier squarefree quartet and exceptional-core bound](<../../reports/High multiplicities in cube sums.md>)

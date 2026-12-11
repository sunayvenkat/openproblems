# Uniformity for represented divisors and division in cyclotomic Jacobians

## How many represented sums can two different inputs share after a projective change?

### Takeaway

Except for cubic scaling, a projective change matches at most \(C^{1+r_n+r_m}\) sums, uniformly in both integers, their multipliers and the change of variable. Uniformity for rational points in genera two and three would replace this by an absolute constant.

### Cited findings

- A curve of fixed degree in an abelian variety of fixed dimension meets a rank-\(r\) group in at most \(C^{1+r}\) points if it contains no positive-dimensional abelian translate. [Gao, Ge and Kühne, Theorem 1.1](https://web.math.princeton.edu/~tg1476/articles/UML.pdf#page=1)
- Caporaso–Harris–Mazur relate uniform point counts for fixed genus to Lang's conjecture. A previous project argument treated nontrivial multiplicative ratios at one input. [Uniformity of rational points](https://doi.org/10.1090/S0894-0347-97-00195-1) · [Authors' corrections](https://arxiv.org/abs/2012.14461) · [Project's multiplicative test](../A%20sieve%20for%20products%20of%20represented%20divisors.md)

### Inferences

Let \(D_n=\{a+b:a,b\in\mathbb Z_{>0},\,a^3+b^3=n\}\), let \(r_n\) be the rational rank of \(F_n:A^3+B^3=nW^3\), and suppose \(4n,4m\) are noncubes. For every \(\varphi\in\mathrm{PGL}_2(\mathbb Q)\), the intersection \(D_n\cap\varphi^{-1}(D_m)\) satisfies the claimed bounds, except when \(\varphi(x)=\lambda x,\ m=\lambda^3n\). The unconditional bound even works for all finite rational coordinate sums in the two fibers. Each \(s\) determines at most one unordered representation because \(3s(a-b)^2=4n-s^3\).

Indeed the degree-two map \(s:F_n\to\mathbb P^1\) has square condition \(f_n(s)=(4n-s^3)/(3s)\) and branch set \(B_n=\{0\}\cup\{x:x^3=4n\}\). Its three nonrational branches form a transitive Galois orbit. The number \(c=|B_n\cap\varphi^{-1}B_m|\) belongs to \(\{0,1,3,4\}\), by rationality of \(\varphi\). If \(c=4\) then \(\varphi(0)=0\), so \(\varphi(x)=ax/(1+bx)\). Reducing \(a^3x^3=4m(1+bx)^3\) modulo \(x^3-4n\) forces \(b=0,\ m=a^3n\), exactly the exception claimed.

For \(c<4\) the two quadratic function-field extensions have different branch sets and are geometrically independent. Their fiber product in \(F_n\times F_m\) projects with degree two to both factors, hence has degree four for the product principal polarization. The normalization has genus \(5-c\): the degree-four map has inertia order two over each of \(8-c\) branch values, including shared branches. It contains no positive-dimensional abelian translate. Gao–Ge–Kühne with the full rational Mordell–Weil group gives the unconditional bound. For \(c=0,1\), the double cover \(y^2=f_n(x)f_m(\varphi(x))\) has respectively eight or six simple branch values, hence genus three or two. For \(c=3\) use the genus-two normalization of the full fiber product. Positive represented abscissas avoid the branch loci, giving rational lifts. For all finite rational sums one can also allow the at most two rational branch abscissas separately. At \(n=m\), any nonidentity \(\varphi\) has \(c\le1\): a rational transformation stabilizing the cubic orbit commutes with \(S_3\), fixes its three members and is the identity.

### Gaps

Even the absolute intersection bound for *all* nonidentity projectivities cannot on its own control \(|D_n|\). Any \(L\)-element set of rational numbers has a subset of size \(\gg L^{1/7}\) meeting each nonidentity projective image in at most four points. Greedily add \(x\). If an intersection reaches five, deleting \(x\) removes at most two matched pairs. Three old source-target pairs therefore determine the transformation, in \(O(k^6)\) ways for final subset size \(k\). A new match puts \(x\) in the image or inverse image of the final subset, or among at most two fixed points, giving \(L\ll 1+k^7\). For squarefree products of \(h\) similar-sized split primes with \(\log n\asymp h\log h\), exponentially many divisors already satisfy \(n<s^3<4n\). The construction applies to these actual divisors, although the square condition remains unverified for them. [Balanced divisor construction](<../Two cube representation bounds/global-incidences.md>)

## Which representations are stably integral on the rational elliptic curve?

### Takeaway

Away from 2 and 3 the exceptional primes are exactly those dividing the *primitive coordinate sum*. Thus Lang–Vojta gives a bound independent of the input and of all common factors whenever that sum uses a fixed set of primes.

### Cited findings

- Under Lang–Vojta, for each fixed number field and fixed finite set of places, the number of stably integral points on a varying elliptic curve is bounded uniformly. Integrality is checked after semistable reduction against the zero section. [Abramovich, Theorem 1 and §4](https://arxiv.org/pdf/alg-geom/9505038)

### Inferences

On \(E_n:y^2=x^3-432n^2\), the rational point with abscissa \(12n/s\) corresponds to the representation. Over \(\mathbb Q(\sqrt[3]n)\), scaling to \(E_1\) gives abscissa \(12n^{1/3}/s\). At \(p\ge5\) this fixed model has good reduction. The point reduces to the origin precisely when \(3v_p(s)>v_p(n)\). Write \(a=gA,b=gB\), \(\gcd(A,B)=1\). Then \(n=g^3(A+B)(A^2-AB+B^2)\), and the two primitive factors have gcd dividing three, as follows by reducing the second modulo \(A+B\). Consequently the inequality is equivalent to \(p\mid A+B\). For any fixed finite prime set \(S\) containing 2 and 3, Abramovich therefore bounds the number with all prime divisors of \((a+b)/g\) in \(S\), by a constant depending only on \(S\).

### Gaps

These exceptional primes can vary arbitrarily even for a single genuine representation. For any squarefree \(Q\) coprime to six, the pair \(1,Q-1\) gives \(n=Q(Q^2-3Q+3)\), and every \(p\mid Q\) occurs with \(v_p(n)=v_p(s)=1\). The fixed-\(S\) theorem supplies no uniformity in this increasing set.

## Does division by \(1-\zeta_m\) force small points on the growing-dimensional Jacobian?

### Takeaway

For the primitive cyclotomic factor of \(C_m:x^m=1+3y^2\), the first two uniformizer divisions of the marks are automatic modulo a common two-torsion point. No choice of uniformizer can decrease the canonical height of an integer combination of distinct-character marks before depth \(m/4\). Fixing \(m=8\) and assuming uniformity just for a single genus-three twist family controls repeated characters for arbitrary \(n\).

### Cited findings

- Galois invariance and quadraticity of the Néron–Tate height apply to a Galois-invariant symmetric polarization. The automorphism of a curve acts by isometries on its Jacobian's polarization. [Milne, *Abelian Varieties*, §§11, 13 and 17](https://www.jmilne.org/math/CourseNotes/AV.pdf)
- The conjectural bound used with \(m=8\) is the specialization of fixed-genus point-count uniformity to \(\gamma u^8=1+3y^2\). [Caporaso–Harris–Mazur](https://doi.org/10.1090/S0894-0347-97-00195-1)

### Inferences

Write \(m=2^k\ge8,\ d=m/2,\ F=\mathbb Q(\zeta_m),\ \pi=1-\zeta_m,\ \rho(x,y)=(\zeta_m x,y),\ \tau=\rho^d\), and \(A=\operatorname{im}(1-\tau)\) on \(J(C_m)\). Mark \(P_s=((4n/s^3)^{1/m},(a-b)/s)\), using the positive root, and \(R_s=[P_s-\tau P_s]\). With \(B=(1,0)\) and \(U=\sum_{i=0}^{d/2-1}\rho^{2i}\), we have \((1+\tau)U=0\) on \(J\), since it is the norm to \(C_m/\langle\rho^2\rangle\), the genus-zero conic \(u^2=1+3y^2\). The connected image \(U(J)\) lies in \(\ker(1+\tau)^0=A\). Hence
\[
R_s-R_B=(1-\rho^2)\,U[P_s-B]\in\pi^2 A(L)
\]
over the natural Kummer splitting field \(L=F(p^{1/m}:p\mid2n)\). Here \(v_\pi(1-\zeta_m^2)=2\) and this element is associated globally to \(\pi^2\). The point \(R_B\) is two-torsion by the hyperelliptic pencil. After adjoining \(\sqrt{-3}\) the fixed basepoint \((0,\sqrt{-1/3})\) eliminates this torsion correction.

For any \(\beta\in F\), a marked point of positive height satisfies
\[
\widehat h(\beta R_s)=
\frac{\operatorname{Tr}_{F/\mathbb Q}(\beta\bar\beta)}d\,\widehat h(R_s)
\]
in \(A(\overline{\mathbb Q})\otimes\mathbb Q\). Indeed the quadratic form in \(\beta\) is invariant under multiplication by \(\zeta_m\), so on \(F_\mathbb R\) it is a sum of positive multiples of \(|\sigma(\beta)|^2\) indexed by conjugate embedding pairs. Every Galois conjugate of \(R_s\) is \(\rho^aR_s\) since \(y_s\) is rational. Galois invariance therefore makes these coefficients identical. Distinct \(L/F\)-characters are orthogonal even after CM multiplication: averaging their pairing moves the product of one character and the other's inverse to one side and yields zero. Thus the same trace formula holds for any integer combination of distinct-character marks.

The power basis \(1,\zeta_m,\ldots,\zeta_m^{d-1}\) is orthonormal for the normalized trace form. If \(\beta\in\pi^{-j}\mathcal O_F\) has \(v_\pi(\beta)=-j\), \(1\le j\le d\), the parity vector of the integral coefficients of \(2\beta\) has multiplicity exactly \(d-j\) at \(X=1\) in \(\mathbb F_2[X]/(X+1)^d\). A word of exact multiplicity \(t\) has weight at least \(2^{\operatorname{popcount}(t)}\). To prove this, split the polynomial into halves \(P_0+X^{d/2}P_1\). For \(t<d/2\) use induction on \(P_0+P_1\), whose weight is at most the combined weight. For \(t\ge d/2\), \(P_0=P_1\), and induction doubles the weight bound at \(t-d/2\). Consequently the height multiplier is at least
\[
 \tfrac14\,2^{\operatorname{popcount}(d-j)}
   =\frac{d}{4\,2^{\operatorname{popcount}(j-1)}} .
\]
This is at least one for every \(j<d/2\). At \(j=d/2=m/4\), \((1-i)^{-1}\) attains multiplier \(1/2\). At \(j=1\), \(\pi^{-1}=(1+\cdots+\zeta_m^{d-1})/2\) attains \(m/8\).

There is a low-genus alternative to growing \(m\). At \(m=8\) equal characters imply \(x_s/x_t\in F\cap\mathbb R=\mathbb Q(\sqrt2)\). A positive eighth root of a rational number in this field is rational or \(\sqrt2\) times rational, since its only real conjugates are its two possible signs. Thus one character accounts for at most two rational eighth-power classes of \(4n/s^3\). Within each class \(\gamma\), the distinct \(s\)'s give distinct rational abscissas on \(\gamma u^8=1+3y^2\), a smooth genus-three curve. Uniformity for these twists gives at most \(2B_3\) sums per character. Away from \(2,3\), any prime with \(v_p(4n/s^3)\not\equiv0\bmod8\) gives nontrivial inertia on that mark's character. Labels with at most one such prime arise from \(O(1+\omega(2n))\) rational eighth-power classes: choose the prime, its nonzero residue exponent and the two exponents at 2 and 3 modulo eight.

### Gaps

Fixed-order root extraction can therefore retain a positive proportion of a large fiber, assuming genus-three uniformity and discarding \(O(B_3(1+\omega(2n)))\) exceptional marks. Unconditionally, for general \(m=2^k\ge8\) the only real quadratic subfield of \(F\) is \(\mathbb Q(\sqrt2)\), so there are still at most two rational \(m\)-th power classes per character (cubing is invertible on these classes). In each class write \(s=s_0a^m\) with fixed \(m\)-th-power-free integer \(s_0\) and \(a\in\mathbb Z_{>0}\). From \(n\le s^3\le4n\) the interval for \(a\) gives at most \(1+O(n^{1/(3m)}/m)\) choices. This makes \(m\asymp\log n/\log\log n\) sufficient for polylogarithmic character multiplicity, but the necessary height-descent depth still grows. The fixed-\(m\) forced divisible sums can have long support. The projective intersections, stable integrality and cyclotomic division arguments give no pointwise polylogarithmic bound for all \(n\).

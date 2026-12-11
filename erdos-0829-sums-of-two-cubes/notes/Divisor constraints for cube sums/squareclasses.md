# Repeated squareclasses of coordinate sums

Let \(M_c(n)\) count unordered positive integral representations \(a^3+b^3=n\) for which \(a+b=cu^2\), where \(c>0\) is squarefree and \(u>0\) is an integer. No common-divisor restriction is imposed. Orient by \(a\ge b\). The conclusions below concern one class at a time.

## Which fixed variety controls every squareclass, including all common divisors?

### Takeaway

Nondensity of rational points on one explicit fourfold of general type implies an absolute uniform bound on every \(M_c(n)\). The same diagonal quotient in dimension three has Kodaira dimension zero. These geometric statements are unconditional. The nondensity input is an instance of weak Bombieri–Lang.

### Cited Findings

- The existing notes identify a class with a twist of the genus-two curve \(y^2=1-x^6\) and its two elliptic quotients. Their bound on fixed denominator squareclasses uses cubic class groups and the number of split primes. The separate sextic determinant bound concerns primitive pairs and the squarefree part of the represented integer. [Denominator squareclasses](../denominator-squareclasses.md) · [Primitive sextic determinants](../primitive%20square%20classes%20and%20sextic%20determinants.md)
- The general fibered-power argument of Caporaso, Harris and Mazur deduces uniform bounds for rational points on curves of fixed genus and field from weak Lang. The particular fourfold and its critical dimension are derived below. [Caporaso, Harris and Mazur, *Uniformity of rational points*](https://iris.uniroma3.it/handle/11590/132640)
- For a cyclic quotient without quasireflections, the Reid–Shepherd-Barron–Tai age condition for every nontrivial element characterizes canonical singularities. [Reid, §4.11](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf#page=17)

### Inferences

Set \(w=(a-b)/(a+b)\), \(t=4n/c^3\). Then
\[
             1+3w^2=t(1/u)^6 .
\]
Thus after setting \(x=t^{1/6}/u\), all marks of the same class lie on the fixed smooth projective model
\[
 C:\quad 1+3w^2=x^6.
\]
Every Galois element multiplies **all** their \(x\)-coordinates by the same sixth root of unity and fixes every \(w\). Hence every ordered \(k\)-tuple maps to a rational point of \(W_k=C^k/\mu_6\), where \(\mu_6\) acts diagonally on \(x\) and fixes \(w\). Quotients and twists are defined over \(\mathbb Q\), with \(\mu_6\) viewed as a group scheme. Distinct unordered representations have distinct \(s=a+b\), hence distinct nonzero \(x\). Their tuples lie in the free-action locus.

Conversely, for any positive rational \(t\) and any finite collection of rational points \((X_i,w_i)\) with \(X_i>0,\ 0\le w_i<1\) and \(1+3w_i^2=tX_i^6\), take a common square integer \(S\) divisible by all denominators of \((1\pm w_i)/(2X_i^2)\). The two positive integers \(S(1\pm w_i)/(2X_i^2)\) have square sum \(S/X_i^2\) (the sum is a rational square and an integer), and their cubes sum to \(S^3t/4\), independent of \(i\). Thus absolute uniform boundedness of \(M_1(n)\) is exactly uniform boundedness on this positive arc of all sixth twists. Even for logarithmic bounds it suffices to study the class \(c=1\): scaling both coordinates by \(c\) sends the original class to square sums at \(c^3 n\le4n^2\).

**Geometry of \(W_4\).** On \(C_{\overline{\mathbb Q}}\) let \(D_0\) be the two points \(x=0\). The differential \(\eta=x\,dx/w\) has divisor \(D_0\). At each of the six zeros of \(w\), \(w\) is a local parameter and \(dx/w\) is nonvanishing. At either infinity use \(1/x\) as parameter and \(w/x^3\) as a unit. At the two points of \(D_0\), \(x\) is a local parameter. The full order-six stabilizer at a tuple occurs exactly when all entries lie in \(D_0\), and it acts with weights \((1,\ldots,1)\). Other nontrivial stabilizers have order at most three, because at infinity only the subgroup of order three fixes each point and no other points have stabilizer. At \(k\ge3\), any such nontrivial stabilizer element has age at least \(k/3\ge1\) (each tangent eigenvalue has the order of the element). The corresponding singularities are canonical.

At a full-stabilizer corner, an invariant \(m\)-canonical tensor descends holomorphically to the blowup resolution of the scalar quotient precisely if it vanishes to total order at least \((6-k)m\). Indeed the blowup chart \(x_1=z,\ x_j=zy_j\) contributes \(z^{(k-1)m}\) to the form. The smooth quotient has coordinates \(z^6,y_2,\ldots,y_k\); rewriting \((dz)^m\) costs \(z^{-5m}\). Scalar invariance ensures the remaining powers are integral powers of \(z^6\).

For \(12\mid m\) the \(m\)-canonical tensors \(\eta^m x^{-6l}\) with \(0\le l\le m/12\) are independent, holomorphic, invariant, and vanish to order at least \(m/2\) at both points of \(D_0\). Their exterior products on \(C^4\) therefore descend to a smooth projective resolution of \(W_4\); at a full corner the vanishing is at least \(2m\). They yield \((1+\lfloor m/12\rfloor)^4\) independent sections. Consequently \(W_4\) is of general type.

**Why dimension three changes the calculation.** In each \(V_m=H^0(C,mK_C)\), filter by \(F^b=H^0(C,mK_C-bD_0)\). This stops at \(b=m\) and \(F^m\) is generated by \(\eta^m\), since \(K_C\sim D_0\). On \(V_m^{\otimes k}\) the minimum order of vanishing simultaneously on all \(2^k\) corners is the tensor-product filtration by total order. Here is a direct justification. For either point of \(D_0\), use \(x\) as parameter and the same locally nonvanishing trivialization for each factor. The leading coefficients at the two points embed \(F^b/F^{b+1}\) into a two-dimensional vector space. For any multidegree \((b_1,\ldots,b_k)\), tensoring these maps embeds its graded tensor product into the coefficients of \(x_1^{b_1}\cdots x_k^{b_k}\) at all corners. Distinct multiindices of the same total degree have different monomials. Therefore a nonzero lowest graded piece gives a coefficient of that degree at some corner.

For \(k=3\) the required order \(3m\) is the maximum possible. Only \((\eta^m)^{\boxtimes3}\) survives, and this form is invariant (\(\eta\mapsto\zeta^2\eta\)) and extends across every singularity. Every form on a resolution pulls back to a regular pluriform on the smooth \(C^3\), since the fixed locus is finite and the canonical sheaf is locally free. Thus every positive plurigenus equals one and \(W_3\) has Kodaira dimension zero. For \(k=2\) the necessary order \(4m\) already exceeds \(2m\), so the plurigenera vanish. The curve \(W_1\) is the projective \(w\)-line. Four is the first dimension of general type in these diagonal powers.

**The conditional bound.** Assume only that the rational points of some smooth projective resolution of \(W_4\) are not Zariski dense. A fixed proper closed set then contains all their images together with the singular locus. Its inverse image in \(C^4\) is proper. Choose one polynomial on our affine model for \(C^4\) vanishing there, nonzero on \(C^4\), and let \(D\) be its maximum degree in a single input pair. Every Cartesian fourth power of a marked set \(S\) is contained in its zeros. If \(|S|>6D\), Bézout forces a polynomial of degree \(\le D\) vanishing on \(S\) in one factor to vanish on \(C\). Extend the first, second, third and fourth factors successively to obtain vanishing on all of \(C^4\), a contradiction. Hence \(M_c(n)\le 6D\) for all \(n,c\); an additive constant for omitted charts is unnecessary for the displayed finite marks. There is no known value of \(D\) from this argument.

The old example \(14145^3+1231^3=9187^3+12717^3=2832011508016\) has sums \(16\cdot31^2,16\cdot37^2\). Multiplying both input pairs by any positive integer preserves their common squareclass (allowing its label to change). Thus an absolute bound here would have to be at least two. [Project example and square-ratio families](../Hecke%20traces%20of%20primitive%20cube%20pairs.md)

### Gaps

General type alone does not prove the required nondensity. Even an unconditional absolute bound per class would leave the number of occupied squareclasses at a fixed input uncontrolled.

## How do the two elliptic projections repel one another?

### Takeaway

For each pair of distinct representations in a single squareclass, the sum of the absolute values of their two elliptic height pairings is at most half the sum of their individual heights plus an absolute constant. After fixing one projection in a small ball, the other projections are consequently nearly orthogonal.

### Cited Findings

- Mumford’s Proposition 3 and Corollary 1 express the Jacobian pairing through the diagonal height and use its lower bound off the diagonal. The explicit divisor computation below uses the two elliptic quotients directly, with fixed curves and absolute heights. [Mumford, *A remark on Mordell’s conjecture*, pp. 1013–1014](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1965a--MordellConj-JS.pdf)
- On a fixed elliptic curve, the canonical height for \((O)\) is half the logarithmic height of the abscissa up to a bounded difference, and the absolute canonical height is invariant under pointed isomorphism. [Silverman, Chapters VIII.6 and VIII.9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

### Inferences

Use instead the isomorphic fixed curve \(C_0:y^2=1-X^6\), with
\[
 X_i=\frac{\sqrt{s_i}}{(4n)^{1/6}},\qquad
 y_i=\frac{\sqrt{3s_i}(a_i-b_i)}{2\sqrt n}.
\]
Indeed \(X=1/x,\ y=\sqrt3\,w/x^3\) in the previous notation. Within a class all these points lie in \(\mathbb Q(\sqrt c,\sqrt3,(4n)^{1/6})\) of degree at most 24. Define the two degree-two maps
\[
 A(X,y)=(-X^2,y)\ \text{on }E_1:Y^2=Z^3+1,\qquad
 B(X,y)=(X^{-2},y/X^3)\ \text{on }E_2:Y^2=Z^3-1 .
\]
Their values are the earlier companion and rational points after scaling to fixed curves. Let \(H_i=h(X_i)\). The usual height formula gives \(\widehat h(A_i)=H_i+O(1)=\widehat h(B_i)+O(1)\) and, exactly,
\[
 H_i=\tfrac16\log\!\left(\frac{4n}{\gcd(s_i^3,4n)}\right)
\]
since \(X_i^6=s_i^3/(4n)\le1\).

Put \(\iota(X,y)=(X,-y)\) and \(\tau(X,y)=(-X,y)\). On \(C_0^2\), let \(\Delta\) be the diagonal and \(\Gamma_\gamma\) the graph of \(\gamma\). The origin pulls back under \(A(P)-A(Q)\) to \(\Delta+\Gamma_\tau\) and under \(B(P)-B(Q)\) to \(\Delta+\Gamma_{\iota\tau}\). The diagonal of \(\mathbb P^1\times\mathbb P^1\) pulls back under the pair of \(X\)-coordinates to \(\Delta+\Gamma_\iota\), and under the pair of \(X^2\)-coordinates to the sum of all four graphs. These are equality of divisors, since each cover is separable and generically unramified. The diagonal of \(\mathbb P^1\times\mathbb P^1\) has bidegree \((1,1)\). Combining the four pullbacks gives for fixed choices of absolute heights
\[
 \widehat h(A_P-A_Q)+\widehat h(B_P-B_Q)
    =h(X_P)+h(X_Q)+2h_\Delta(P,Q)+O(1).
\]
An effective-divisor height is uniformly bounded below off its support. This yields the pairing inequality for the indicated signs. The maps \(\iota,\tau\) allow either sign on either projection independently, and replacing \(Q\) by any of these four points preserves distinctness from \(P\) for distinct unsigned representations (their positive \(X\)'s are different). Thus
\[
 |\langle A_i,A_j\rangle|+|\langle B_i,B_j\rangle|
   \le \tfrac12(H_i+H_j)+O(1),\qquad i\ne j.                        \tag{1}
\]
Here \(\langle U,V\rangle=(\widehat h(U+V)-\widehat h(U)-\widehat h(V))/2\); in particular \(\|U\|^2=\widehat h(U)\). A useful equivalent consequence is
\[
 |\langle B_i,B_j\rangle|
       \le \tfrac12\min\{\|A_i-A_j\|^2,\|A_i+A_j\|^2\}+O(1).       \tag{2}
\]
Every constant is independent of \(n,c\), all common coordinate divisors, and the shared number field. Formula (1) also holds by the same argument when the two marks come from different squareclasses. In that case the first pairing vanishes by the distinct Galois sign characters.

### Gaps

There are exponentially large abstract spherical codes in two comparable growing dimensions satisfying comparable pairwise angular inequalities. The Diophantine content beyond (1), or substantially restricted variation in one projection, is necessary for a general logarithmic bound by this route.

## What bound does this give without a coprimality hypothesis?

### Takeaway

Write \(a,b\) for the dimensions of the real Mordell–Weil spans of the two marked projections. The full class admits a bound polynomial in \(b\) of degree \(1+a/4\), times a factor exponential in \(a\) and logarithmic in the height bound. The ranks can be exchanged. In particular the result handles growing ranks whenever \(a\log(2+b)=O(\log\log n)\).

### Cited Findings

- Uniform Mordell–Lang bounds the number of rational points of any genus-two curve over \(\mathbb Q\) by \(C^{1+\mathrm{rank} J(\mathbb Q)}\). The existing mod-four trace result proves \(C^{\min(r_+,r_-)}\) for primitive pairs, with an important common-denominator estimate on that primitive fiber. [Dimitrov, Gao and Habegger](https://arxiv.org/abs/2001.10276) · [Primitive mod-four trace classes](../Bounds%20within%20one%20mod-four%20trace%20class.md)
- The genus-two Jacobian here splits up to isogeny into the rational curves \(E_+:Y^2=Z^3+108nc^3\) and \(E_-:Y^2=Z^3-432n^2\). The earlier cubic-field descent bounds the rational ranks on each cube-free twist and its companions. Elementary Kummer estimates also give both ranks \(O(\log(2n))\) here, since \(c\mid n\). [Quotient maps and rank descent](../denominator-squareclasses.md)

### Inferences

Let \(a=\dim\operatorname{span}_{\mathbb R}\{A_i\}\), \(b=\dim\operatorname{span}_{\mathbb R}\{B_i\}\) after factoring out torsion. These are bounded by the respective rational elliptic ranks, via the common scaling and quadratic untwisting. From (2) one obtains, with an absolute \(C\),
\[
 M_c(n)\ \le\ C(1+\log\log(3n))(1+b)\,[C(1+b)^{1/4}]^a,           \tag{3}
\]
and the same with \(a,b\) exchanged. In particular a class cannot place more than \(O(1+b)\) marks of heights \(H_i\in[H,2H]\) in one \(A\)-ball of radius \(\epsilon\sqrt H/(1+b)^{1/4}\) when \(H\ge C\sqrt{1+b}\), without any hypothesis on \(a\).

Indeed both fixed curves have uniformly bounded torsion and uniformly positive least nontorsion canonical height over the number fields of degree at most 24 in question. This follows directly from Northcott by considering all degree-at-most-24 points of height at most one on the fixed curve. For \(H_i\le C\sqrt{1+b}\), packing in the free \(a\)-dimensional span shows there are at most \(C[C(1+b)^{1/4}]^a\) possibilities for \(A_i\), including torsion multiplicity. The positive \(X_i\) are distinct, so \(A_i\) determines the mark. If \(b=0\) one can also apply the absolute torsion bound directly to \(B_i\).

In a high shell \(H\le H_i<2H\) all \(A_i\) occupy a ball of radius \(O(\sqrt H)\). Cover it by at most \([C(1+b)^{1/4}]^a\) balls of the stated radius by Euclidean volume packing. In any one ball, (2) bounds the absolute off-diagonal pairings of the \(B_i\) by \(2\epsilon^2H/\sqrt{1+b}+O(1)\). Choose \(\epsilon\) small and the constant in \(H\ge C\sqrt{1+b}\) large. Normalizing the \(B_i\) to unit vectors gives off-diagonal Gram entries of magnitude at most \(1/(2\sqrt b)\). For a group of \(m\) such vectors, Gram rank at most \(b\) and Cauchy–Schwarz on its eigenvalues give
\[
       m^2\le b\left(m+\frac{m(m-1)}{4b}\right),
\]
so \(m\le 4b/3\). There are \(O(1+\log\log(3n))\) dyadic shells by the exact height formula. This proves (3). If \(a\log(2+b)=O(\log\log n)\) and \(a\ge1\), (3) is a fixed logarithmic power. If \(a=0\), the bound follows directly from torsion on \(E_1\). Both ranks can be unbounded under this condition, including an opposing rank \(b\) that grows faster than \(\log\log n\).

### Gaps

No argument here bounds the local covering number in the first projection when the two marked spans both grow freely. The fourth-power quotient criterion and the hybrid packing estimate apply to arbitrary input and class, but neither yields an unconditional solution of Erdős 829.


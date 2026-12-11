# The second elliptic quotient and its common binary class

Let \(N=dq^3\), with \(d>0\) cube-free. Start with the oriented words remaining after the Eisenstein quadratic graph, the cubic rows and the available ninth-order rows have all been imposed on the same word. For a candidate sum \(s\) put \(D=\operatorname{sf}(3N/s)\), the positive square-free part. The following restriction is global and applies to each such word before counting its sum.

**Theorem.** Each positive primitive representation \(a>b\) with sum \(s\) gives a point of infinite order on
\[
 C_{d,D}:\quad Y^2=X^3+4D^3d^4.
\]
Under a common identification of the two binary descent algebras, the class of this point equals the binary Kummer class of the original point on the Fermat cubic. Moreover, points arising from distinct \(D\)'s give mutually orthogonal nonzero vectors on the single elliptic curve \(C_{d,1}\) over the field obtained by adjoining all the \(\sqrt D\). No independence assumption on the squareclasses is required.

**Construction.** Write \(S=s/q,\ U=(a-b)/q,\ V=v/q\), where \(3N/s=Dv^2\). Then \(DSV^2=3d\) and \(3U^2=4d/S-S^2\). On \(C_{d,1}\) take
\[
                (-dS,\ dS V\sqrt D\,U).
\]
Squaring the ordinate gives \(d^3(4d-S^3)\), as required. Twisting gives the rational point
\[
             Q=(-DdS,\ D^2dS VU)\quad\text{on } C_{d,D}.
\]
This is the second elliptic quotient of the curve obtained by adjoining the square root of the norm factor. In fact \(Z=3DV^2U\) satisfies \(Z^2=4D^3V^6-27d^2\). The two involutions \((V,Z)\mapsto(-V,Z)\) and \((V,Z)\mapsto(-V,-Z)\) give the two elliptic maps, via \(V^2,Z\) and \(V^{-2},Z/V^3\), respectively.

For \(b_0>0\), a rational torsion point on \(y^2=x^3+b_0\) with \(x<0\) must have \(y=0\). To see this, at every good prime \(p\equiv2\bmod3\) the group has order \(p+1\) because cubing permutes the residues. Good reduction injects rational prime-to-\(p\) torsion. Dirichlet's theorem lets one exclude every prime divisor of the torsion order above three and exclude divisibility by four or nine, by choosing \(p+1\) indivisible by the indicated number. The three-division polynomial is \(3x(x^3+4b_0)\), and the second root has negative \(y^2\). A rational point of order six would therefore require \(b_0\) both a square and a cube, by its multiples of orders three and two. Scaling to \(y^2=x^3+1\), adding \((-1,0)\) to \((0,\pm1)\) gives abscissa \(2\) for both points of order six. The claim follows. Our point has \(X<0,\ Y>0\). On untwisting, Galois acts on it by the character of \(\sqrt D\). The Néron–Tate pairing is Galois invariant, so distinct characters have pairing zero. This proves the rank and orthogonality assertions, including the trivial character. [Silverman, good reduction and torsion](https://www.math.brown.edu/johsilve/Wyoming/WyomingEllipticCurveJune7.pdf#page=73)

**The common binary class.** Use the cubic étale algebra \(K=\mathbb Q[\eta]/(\eta^3-4d)\), a field when \(4d\) is not a cube. The roots \(3\eta^2\) and \(-Dd\eta\) of the two Weierstrass cubics index their two-torsion through the same three maps from \(K\) to \(\overline{\mathbb Q}\). The abscissa-minus-root formula in \(K^\times/K^{\times2}\) gives, respectively,
\[
 \left[\frac{12d}{S}-3\eta^2\right]=[3S(\eta-S)],
 \qquad [-DdS+Dd\eta]=[Dd(\eta-S)].
\]
Their quotient is trivial because \(Dd/(3S)=(DV/3)^2\). Thus the *same* class must belong to the rational Kummer images for both curves, and in particular to the intersection of their two-Selmer groups. This identity uses the actual zero coordinates of the word through \(s\) and \(D\). [Schaefer, two-descent via the étale algebra](https://doi.org/10.1006/jnth.1995.1044)

**A fixed-input bound.** Let \(\mathcal D\) consist of the \(D\)'s of the surviving candidate sums. It is enough to use necessary conditions to construct this list. Set \(F=\mathbb Q(\sqrt D:D\in\mathcal D)\). If \(N>2\) is square-free, then
\[
 P_N(1)\ \le\ \#\{D\in\mathcal D:\operatorname{rank} C_{N,D}(\mathbb Q)>0\}
 \ \le\ \operatorname{rank} C_{N,1}(F).
\]
Indeed \(3\mid s\) would imply \(9\mid N\). Away from three the full prime power goes to exactly one of \(s,t=N/s\). Hence \(t=D/3\) for square-free represented \(N\), and a fixed \(D\) specifies the unordered pair. The right inequality follows by taking one non-torsion point in each indicated character space. More generally at fixed \(N\), each retained \(D\) of positive rank contributes at most \(2^{b_D}\) sums, where \(b_D\) counts primes \(p\ge5\) of positive even valuation in \(N\) with \(p\equiv1\bmod3\) and \((D/p)=1\). At odd valuations the role is determined by \(D\); an even valuation permits both roles only at a prime splitting in both quadratic fields. At two and three the factorization is fixed by primitivity. The possible diagonal contributes only at \(N=2\).

**A limitation of two-descent on the square-free core.** Suppose \(q=1\), \(d>2\) is square-free and prime to six. All candidate fields here are taken from the prime-factor allocations, so \(D\mid3d\). Outside \(6d\) the two curves have good reduction and their binary local images equal unramified cohomology under the common identification. At \(p\mid d\), the totally ramified cubic algebra is a field and there is no rational local two-torsion. Consequently \(H^1(\mathbb Q_p,E[2])=0\), by local duality and the local Euler characteristic formula. Only two and three can distinguish the binary Selmer spaces. In particular the intersection has codimension in the original Selmer space at most \(\sum_{p=2,3}\dim H^1(\mathbb Q_p,E[2])\), an absolute constant. At the real place both cubics have one real root and the binary cohomology is zero. If all \(p\mid d\) satisfy \(p\equiv1\bmod72\), every \(D/3\) is a square at two and three. All the companion Selmer spaces for these candidates are then **identical** under the common identification: at these two places the quadratic twisting isomorphism induces the chosen root identification. Thus a count based solely on the dimensions of these binary intersections cannot force an unbounded rank saving on this family. The actual ranks in the character spaces may still differ. [Local binary comparison on the square-free core](../../notes/Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md)

**Using the binary comparison with the graph, higher rows and sphere.** On square-free \(N=d>2\), let \(V\) be the original binary Selmer space of dimension \(r\). For each sum surviving the simultaneous graph and ternary rows use a subspace \(U_s\subset V\) containing all possible common rational Kummer images at its companion twist. Intersecting the two binary Selmer spaces is one choice; certified upper bounds from higher descent or proved Mordell–Weil generators can narrow it. Discard a sum with \(U_s=0\). At denominator one the actual binary classes are distinct and nonzero by the project’s saturation theorem. Call two sums compatible if some words for them surviving all the rows satisfy the necessary pairwise spherical determinant inequalities. Every two different occupied sums are compatible. [Binary saturation](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md) · [Spherical determinant tests](geometry.md)

Suppose for each remaining sum \(s\) one can choose a binary linear map \(L_s:V\to\mathbb F_2^k\) injective on \(U_s\). Suppose also that for every compatible pair \(s,t\), at least one of \(L_s(U_t),L_t(U_s)\) is zero. Then
\[
                   P_N(1)\le\left(\sum_{j=0}^{\min(k,r)}\binom rj\right)^2 .
\]
These hypotheses refer to whole subspaces attached to the candidate words; they require no choice of an unknown represented binary class. To prove the bound, let \(b_t\) be the actual nonzero class at each occupied sum and evaluate \(1-\prod_{\nu=1}^{k}(1+(L_s b_t)_\nu)\) over \(\mathbb F_2\). The diagonal is one. For each off-diagonal pair at least one of its two transposed entries is zero. The matrix has rank at most the displayed monomial count before squaring, by multilinear reduction. Its entrywise product with its transpose is the identity and has rank at most the square of the original rank. This proves the claim. For fixed \(k\) it gives the desired logarithmic power whenever \(r\) is bounded by a power of \(\log(2N)\). The identical companion Selmer spaces above explain why verification for unrestricted \(N\) would require more information.

**Checks.** For \(1729=12^3+1^3=10^3+9^3\), the two sums \(13,19\) give \(D=399,273\). The two rational points on the indicated twists therefore give orthogonal points of infinite order over \(\mathbb Q(\sqrt{399},\sqrt{273})\). Exact integer arithmetic also checked \(Y^2=X^3+4D^3N^4\) at \(X=-DNs,\ Y=D^2Ns v(a-b)\) on all 6,858 coprime pairs \(1\le b\le a\le150\), including the diagonal. Dividing \(X,Y\) by \(q^4,q^6\) gives the displayed rational model.

The bound leaves open how many positive-rank character spaces can supply represented sums at a single input, even when \(q=1\). Counting dimensions of the common binary Selmer intersections does not settle that question.

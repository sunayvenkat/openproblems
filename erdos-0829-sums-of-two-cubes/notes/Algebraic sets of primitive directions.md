# How many primitive cube pairs can lie on one algebraic curve?

Write \(N=dq^3>2\), with \(d\) positive and cube-free. Each unordered positive coprime solution of \(a^3+b^3=N\) gives a point up to sign on \(F_d:u^3+v^3=d\). Let \(G_q\) be the subgroup of \(F_d(\mathbb Q)\) consisting of the origin and points whose reduced Fermat denominator is divisible by \(q\). Write \(A_N\) for the set of projective directions of the represented points in \(\mathbb P(G_q\otimes\mathbb Q)\).

**Pointwise theorem.** For every pure \(h\)-dimensional projective algebraic set \(V\) over \(\mathbb Q\), of degree \(D\),

$$
                         |A_N\cap V|\le 2^hD .                         \tag{1}
$$

For components of different dimensions, sum \(2^{h_i}D_i\) over the components. In particular a degree-\(D\) curve contains at most \(2D\) actual unordered pairs on one input. All three of the ambient rank, the coefficients of the equations and the reduction type of \(V\) at two are unrestricted.

## Reduction to a binary incidence bound

When the fiber is nonempty, \(G_q\) is torsion-free. Every represented point is nonzero modulo \(2G_q\). Different unordered pairs have different residues, and three of those residues never sum to zero. Here the group must impose the denominator condition at \(q\). One proof uses the exact canonical height interval of the primitive points and the independence modulo two of each set of at most three independent points. Every three distinct unsigned pairs are rationally independent. These facts supply an injection from unordered pairs to a sum-free set \(C\subset G_q/2G_q\). They also show that one projective rational direction represents at most one unordered pair. [Primitive signatures and their independence](parity%20cubes%20and%20primitive%20sums.md) · [Exact height interval and divisibility proof](Four%20primitive%20points%20and%20their%20signed%20halves.md)

Choose an integral basis of \(G_q\). The actual vector representing each pair has an odd coordinate. Its projective reduction at two is therefore exactly its binary signature. Replacing the vector by its negative has no effect.

First take \(V\) irreducible and close it scheme-theoretically in projective space over \(\mathbb Z_{(2)}\). The closure is flat, since its affine coordinate rings are torsion-free over this discrete valuation ring. The special fiber has pure dimension \(h\). Constancy of the Hilbert polynomial gives total degree \(D\), counting multiplicities. Thus the sum of the degrees of its reduced irreducible components is at most \(D\). Each rational direction on \(V\) reduces to a point of this special fiber. This argument uses the closure of the generic variety even when a chosen list of defining equations reduces to zero. [Conrad, fiber dimension over a discrete valuation ring](https://virtualmath1.stanford.edu/~conrad/249BW17Page/handouts/fiberdim.pdf) · [Stacks Project, constancy of Euler characteristics applied to each twist](https://stacks.math.columbia.edu/tag/0B9T)

**Finite-field lemma.** If \(C\) is sum-free in \(\mathbb F_2^{r}\) and \(Z\) is a projective pure-dimensional algebraic set over \(\overline{\mathbb F}_2\), then

$$
             |C\cap Z|\le 2^{\dim Z}\deg Z .
$$

Identify nonzero binary vectors with their projective points. It suffices to prove the result for an irreducible \(Z\), and to sum over components. Dimension zero follows from the definition of degree. Suppose \(h=\dim Z\ge1\), put \(D=\deg Z\), and work in its smallest binary projective linear span \(\mathbb P^n\), allowing \(Z\) to be geometrically defined. Every binary hyperplane intersects \(Z\) properly. Each such section has dimension \(h-1\) and degree \(D\) with multiplicities. Induction bounds its intersection with \(C\) by \(2^{h-1}D\). Counting incidences with all binary hyperplanes gives

$$
 |C\cap Z| \le 2^{h-1}D\,\frac{2^{n+1}-1}{2^n-1}
          =2^hD+\frac{2^{h-1}D}{2^n-1}.
$$

If the last fraction is less than one, integrality gives the result. Otherwise \(2^hD\ge 2(2^n-1)\ge 2^n\). The whole vector space of the span contains at most \(2^n\) elements of \(C\), because translation by any of them takes this subset disjointly off itself. This proves the lemma. Applying it to the special fiber proves (1). For comparison, the ordinary projective point bound uses \(1+2+\cdots+2^h\) in place of \(2^h\). [Lachaud and Rolland, Theorem 2.1](https://arxiv.org/abs/1405.3027)

## Sharpness and polynomially parametrized directions

The bound \(2D\) for a curve can be attained on an actual smooth conic. For \(N=2724248230569896697541\), take the positive points

$$
 (10230894,11824693),\quad (8518752,12818077),\quad
 (3515718,13891669),\quad (13039368,7975069).
$$

The secant through the first two and the secant through the last two meet the Fermat cubic again at the same point \((-41039550,41571781)\). Thus \(P_1+P_2=P_3+P_4\). The three independent points \(P_1,P_2,P_3\) give coordinates in which the four directions are \([1:0:0],[0:1:0],[0:0:1],[1:1:-1]\). The conic \(2xy+xz+yz=0\) is smooth and contains all four. The same example attains (1) for a projective plane. [Original table of numerical representations](https://oeis.org/A003825/a003825.html) · [Collinearity and primitive families](secants.md)

More generally suppose directions are given by rational functions in \(k\) variables that, after clearing common denominators and homogenizing, define a rational map from \(\mathbb P^k\) by forms of degree \(e\ge1\). If the image closure has dimension \(h\), its degree is at most \(e^h\). Indeed, first cut the domain by general hyperplanes to dimension \(h\), retaining a generically finite dominant map onto the image, and then pull back \(h\) general target hyperplanes. Bézout bounds their isolated intersections off the base locus by \(e^h\). Thus one such map produces at most \((2e)^h\) distinct primitive directions at one \(N\). This includes Mordell–Weil coefficient vectors given by rational polynomials with arbitrarily large denominators. In particular, in a rank-two contraction, an algebraic curve containing one actual lift of each of \(K\) projected directions must have degree at least \(\lceil K/2\rceil\).

The same estimate counts tuples using the Segre embedding. For sum-free binary signature sets \(C_1,\ldots,C_k\), the set of their pure tensors is also sum-free. If two distinct pure tensors differ in at least two factors, flattening with one of these factors on one side gives a sum of matrix rank two. If they differ in just one factor, sum-freeness in that factor excludes a third marked tensor. Reduction of the integral tensor commutes with this embedding. Consequently an \(h\)-dimensional projective family of Segre degree \(D\) contains at most \(2^hD\) ordered tuples of primitive directions, also for fixed distinct input integers in the different factors.

For Erdős #829, (1) would give a fixed power of \(\log N\) if one could cover the primitive directions by coefficient varieties with \(\sum_i 2^{h_i}D_i\ll(\log(2N))^C\) uniformly. The normalized elliptic-net identities are equations in the *elliptic parameters* once coefficient rows have been chosen. Turning them into a cover of this degree in the *coefficient directions* on an arbitrary input remains an open step. [Fixed-pattern identity and its scope](Rank-two%20projections%20and%20division%20indices%20of%20primitive%20pairs.md#finitely-many-completions-of-a-fixed-set-of-projected-directions)

## How large a common cover do multiple denominators require?

Fix a cube-free twist of rank \(r\ge2\), with Mordell–Weil lattice \(\Lambda=F_d(\mathbb Q)\). In its rational projective space put \(\mathcal U_d(X)=\bigcup_{q\le X} A_{dq^3}\). The inclusion \(G_q\subset\Lambda\) identifies their rational spans, since the formal denominator conditions have finite index. Let \(V_d\) be the volume of the unit canonical-height ellipsoid in an integral basis of \(\Lambda\), using \(H=\widehat h_{E'_d}\circ\phi\). Then

$$
 |\mathcal U_d(X)|\sim
 \frac{V_d}{2\zeta(r)}
 \left(\frac13+\frac23\sum_{j=2}^{\infty}\frac{1}{j^{r+1}(j-1)}\right)
 (\log X)^{r/2}.                                                        \tag{2}
$$

Every rational direction occurs at some denominator. Indeed, the real parameter \(t\in\mathbb R/\mathbb Z\) of its primitive generator is irrational, since the group is torsion-free, and some positive multiple belongs to \(I=(1/3,2/3)\). On the positive arc, \(\log W(P)=H(P)+O_d(1)\) uniformly for reduced denominator \(W(P)\), by the exact height formula. Thus if \(J(t)\) is the first positive \(j\) with \(jt\in I\bmod1\), membership of the direction up to \(X\) is sandwiched between \(J(t)^2H(P)\le\log X-C_d\) and \(J(t)^2H(P)\le\log X+C_d\), for a fixed \(C_d\). The sign of the generator is immaterial. [Real parameter and height formula](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

The generator angles of primitive lattice vectors equidistribute in every growing height ellipsoid. To see this, on all lattice vectors first apply the Weyl criterion to boxes and sum a geometric progression along one generator with irrational angle. Approximate a fixed ellipsoid by boxes before dilating. Use Möbius inversion to impose primitivity. Fixed common divisors preserve equidistribution, and in a ball of radius \(T\) the nonzero multiples of integers \(m>K\) contribute \(O_d(T^r\sum_{m>K}m^{-r})\), since only \(m=O_d(T)\) occur. The density is \(1/\zeta(r)\), and overall negation contributes \(1/2\).

The angle interval for \(J=1\) has length \(1/3\). On \(0<t<1/3\) the first multiple to pass \(1/3\) is still below \(2/3\), and \(J(1-t)=J(t)\). Thus \(J=j\ge2\) has measure \(2/(3j(j-1))\), ignoring endpoints. For fixed \(j\) the preceding lattice count has ellipsoid scale \(\sqrt{\log X}/j\). Directions with \(J>J_0\) are contained in a ball of radius \(O_d(\sqrt{\log X}/J_0)\), so taking \(J_0\to\infty\) proves (2).

The same asymptotic holds with \(q\) restricted to multiples of any fixed \(q_0\), after dividing its leading constant by \([\Lambda:G_{q_0}]\). Apply the proof in an integral basis of \(G_{q_0}\). Each rational direction has a unique generator up to sign in this sublattice, and its unit ellipsoid has volume \(V_d/[\Lambda:G_{q_0}]\) in these coordinates. In particular, every rational direction still occurs after any fixed finite collection of prime-power requirements on the denominators.

In particular, a common projective cover of \(\mathcal U_d(X)\) of pure dimension \(h<r-1\) must have total degree

$$
                           D\gg_d(\log X)^{(r-h-1)/2},                  \tag{3}
$$

even when its coefficients depend on \(X\). The primitive generators lie in a coordinate box of side \(O_d(1+\sqrt{\log X})\). An algebraic set of pure dimension \(b\) and degree \(D\) contains at most \(D|S|^b\) points of a grid \(S^r\). For an irreducible component, slice by a nonconstant coordinate taking its values in \(S\) and induct on dimension, using degree at most the previous degree per slice. Apply this to the affine cone, of dimension \(h+1\) and degree \(D\), and compare with (2). Formula (3) concerns covers used across denominators; (1) permits different covers on different inputs. Moreover the map sending a positive rational point to its Mordell–Weil direction cannot extend to a rational map on the Fermat cubic when \(r\ge2\). Infinitely many positive multiples of each nontorsion point have one fixed projective image, which would force the extended map to be constant. Two independent directions contradict this.

## Real chambers for a fixed two-variable pattern

The height equations also give a sharper estimate for repeated realizations of a fixed pattern. Use the setup of the [two-parameter finiteness theorem](Rank-two%20projections%20and%20division%20indices%20of%20primitive%20pairs.md#finitely-many-completions-of-a-fixed-set-of-projected-directions). Its \(k\) outputs are \(A_i+[a_i]X+[b_i]Y\), with fixed rational anchors and nonzero, pairwise nonparallel rows \(v_i=(a_i,b_i)\). Under that theorem's independence hypotheses and \(k>2r_0+1\), the height-level equations on the complement of the pole divisors have zero-dimensional common complex locus. Here \(r_0\) is the rank of its displayed coefficient matrix. Let \(\Lambda_0=\sum_i\mathbb Z v_i\) and \(m=[\mathbb Z^2:\Lambda_0]\). The number of distinct ordered output tuples arising from positive primitive completions, across all common denominators on this twist, is at most

$$
                       C_k\sum_{i<j}\frac{|\det(v_i,v_j)|}{m}.         \tag{4}
$$

The constant depends only on \(k\). In particular the coefficients used to form the anchors and the sizes of the elliptic-net exponents disappear from this estimate.

On the normalized real elliptic circle the outputs have parameters \(\alpha_i+v_i\cdot z\bmod1\). Replace the parameter torus \(\operatorname{Hom}(\mathbb Z^2,\mathbb R/\mathbb Z)\) by \(\operatorname{Hom}(\Lambda_0,\mathbb R/\mathbb Z)\) via restriction. This is surjective with finite kernel, identical outputs on its fibers, and determinants of the rows in a basis of \(\Lambda_0\) are \(\det(v_i,v_j)/m\). Denote the new rows by \(v_i'\). The positive locus is cut out by the conditions \(\alpha_i+v_i'\cdot z\in I\bmod1\).

The two boundary levels for row \(v_i'\) consist of \(2\gcd(v_{i1}',v_{i2}')\) circles. A specified boundary level for \(i\) meets one for \(j\) in \(|\det(v_i',v_j')|\) points. Adding the boundary circles one at a time bounds the number of complementary regions by

$$
           1+2\sum_i\gcd(v_{i1}',v_{i2}')+4\sum_{i<j}|\det(v_i',v_j')|.
$$

Each circle increases the region count by at most one plus its number of intersections with prior circles. Also, the coordinate gcd of a row divides its nonzero determinant with any different row. These observations bound the number of regions by a constant times the sum in (4).

Each positive region lifts to an open convex intersection of strips in \(\mathbb R^2\), with no lattice stabilizer. Indeed all coordinates have unique lifts into \(I\), and two independent rows force each lifted strip intersection to be bounded. On this intersection the normalized archimedean local height is a fixed real analytic function \(g\) on a neighborhood of \(\overline I\). The equations are \(\sum_i c_{ji}g(\beta_i+v_i'\cdot z)=\eta_j\) for at most \(k\) choices of \(j\). The \(\beta_i\) absorb the strip integers. The coefficients, the offsets and the levels may all be included as real parameters. After restricting \(g\) to \(\overline I\), these equations and the strip inequalities form a single family definable in \(\mathbb R_{\mathrm{an}}\) for each \(k\). The zero-dimensionality cited above makes the relevant real fibers finite, also after the change of tori since the covering is surjective and finite. By uniform finiteness of definable fibers their size is bounded by a constant depending only on \(k\). Multiplying by the region count gives (4). [Denef and van den Dries, restricted real analytic functions](https://annals.math.princeton.edu/1988/128-1/p04) · [Van den Dries, cell decomposition and uniform finiteness](https://www.cambridge.org/core/books/tame-topology-and-ominimal-structures/cell-decomposition/04F570063CE5D7F34AE6152836529552)

Here (4) bounds repetitions of the same pattern, while (1) counts the points contributed by a coefficient variety on the specified integer. A single realization of many rows meets any positive upper bound for its number of repetitions. The normalized determinant sum in (4) still depends on the projected directions.

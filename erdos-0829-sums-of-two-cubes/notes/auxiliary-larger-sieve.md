# An intrinsic exponent for the larger sieve on primitive cube-sum slopes

Let \(n>1\) be cube-free and have a positive representation \(a^3+b^3=n\). Then \(\gcd(a,b)=1\). Put \(H=n^{1/3}\), and let \(n_+,n_-\) be the parts of \(n\) supported on primes \(1,2\bmod3\), respectively, omitting three. Consider the projective slopes \([a:b]\) and the complete set of slopes of primitive \(\mathbb Z_p\)-solutions at each prime. Write \(\nu_{p^j}\) for the number of residue classes in \(\mathbb P^1(\mathbb Z/p^j)\) achieved by that local set. This uses local solutions to the full equation to arbitrary \(p\)-adic precision.

**Theorem.** In the projective larger sieve using the uniform pair determinant bound \(H^2\), optimize over *every* finite selection of distinct prime-power levels. Its best upper-bound expression is

\[
  (n_+/n_-)^{1/6}\,(\log(3n))^{O(1)}
\]

in the two-sided sense: the quotient of the optimized expression by \((n_+/n_-)^{1/6}\) lies between \((\log(3n))^{-C}\) and \((\log(3n))^C\) for an absolute \(C\). In particular this method yields \(n^{1/6+o(1)}\) on all-split inputs. It cannot yield a logarithmic power on any growing sequence of represented cube-free inputs using these data, since \(n_-\mid a+b\le(4n)^{1/3}\) implies \((n_+/n_-)^{1/6}\gg n^{1/18}\).

## Exact local capacities

For \(p\nmid3n\) put \(g_p=\gcd(3,p-1)\) and write \(p+1-a_p\) for the point count on the smooth projective cubic over \(\mathbb F_p\). Then

\[
 \nu_p=(p+1-a_p-g_p)/g_p,\qquad
 \nu_{p^j}=p^{j-1}\nu_p.
\]

There are \(g_p\) rational points at infinity, and the affine solutions on each achieved projective direction differ by the \(g_p\) possible scalars of cube one. Every lift of an achieved direction remains locally possible, since the cube of the required unit scalar has a simple root. Hasse's bound gives \(|a_p|\le2\sqrt p\). For each small \(p\) the hypothesis of an actual representation ensures \(\nu_p\ge1\). [Silverman, Chapter V, Theorem 1.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For \(p^f\Vert n,\ p\ne3\), both coordinates are units, and the local capacities are

\[
 \nu_{p^j}=
 \begin{cases}
 g_p,&1\le j\le f,\\
 (p-1)p^{j-f-1},&j>f.
 \end{cases}
\]

Indeed \(t=a/b\) has \(1+t^3=p^f(n/p^f)b^{-3}\). In the neighborhood of each of the \(g_p\) roots modulo \(p\), \(1+t^3\) is a local analytic coordinate with unit derivative. The right side divided by \(p^f\) takes \((p-1)p^{j-f-1}/g_p\) values modulo \(p^{j-f}\) as \(b\) ranges over units. This calculation includes \(p=2\). At three, choose a unit coordinate of an actual primitive pair. In that chart all slopes congruent to it modulo \(3^4\) remain possible: since \(v_3(n)\le2\), the new unit scalar cubed differs from one by a multiple of nine. Every \(3\)-adic unit congruent to one modulo nine is a cube. Thus \(\sum_{j\ge1}(\log 3)/\nu_{3^j}=O(1)\).

For example, the first four capacities at seven are \(3,6,42,294\) on \(1729\), and \(3,3,6,42\) on \(7\cdot1729\). Direct enumeration at the good primes \(31,37,43,61,97\) on \(1729\) gives projective capacities \(12,8,12,15,30\).

## Optimization of all prime-power choices

For a finite set of levels \(\mathcal L\), let

\[
 W=\sum_{(p,j)\in\mathcal L}\log p,\quad
 A=\sum_{(p,j)\in\mathcal L}\frac{\log p}{\nu_{p^j}},\quad
 Y=2\log H.
\]

For two different positive representations the determinant \(ab'-a'b\) is nonzero and has absolute value at most \(H^2\). At \(p\) its valuation counts all levels where their primitive projective directions agree. Summing over ordered pairs of distinct points, and applying Cauchy–Schwarz to the occupancy counts at each level, gives the familiar upper bound

\[
 M\le (W-Y)/(A-Y)\qquad (A>Y).
\]

Denote by \(G(n)\) the infimum of this expression over \(\mathcal L\) with \(A>Y\). [Gallagher, *A larger sieve*](https://matwbn.icm.edu.pl/ksiazki/aa/aa18/aa1819.pdf)

Put \(U=(\log n_+)/3+\log n_-\). At singular primes other than three, the levels \(j\le v_p(n)\) contribute at most \(U\). All higher singular levels contribute \(O(\sum_{p\mid n}\log p/p)=O(\log\log(3n))\): split the sum at \(\log(3n)\) and use \(\sum_{p\mid n}\log p\le\log n\). The good levels \(j\ge2\) contribute \(O(\sum_p\log p/p^2)=O(1)\). At good first levels, \(\nu_p^{-1}=g_p/p+O(p^{-3/2})\) with an absolute error after enlargement for bounded \(p\). The fixed progressions \(1,2\bmod3\) give

\[
 \sum_{p\le Q}\frac{g_p\log p}{p}=2\log Q+O(1)
\]

by the fixed-modulus prime number theorem and partial summation. Omitting the bad primes costs \(O(\log\log(3n))\). For an arbitrary choice of levels, selected primes \(p>2+W\) contribute \(O(W/(2+W))\) at the good first levels. Therefore

\[
 A\le U+2\log(2+W)+O(\log\log(3n)).
\]

The weaker error \(O(\log\log Q)\) in the progression estimate also suffices for every conclusion, and follows directly by partial summation from Williams’s product estimate. [Williams, *Mertens’ Theorem for Arithmetic Progressions*, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf)

Here \(Y-U=\frac13\log(n_+/n_-)+O(1)\). Accordingly \(A>Y\) forces \(W\gg(n_+/n_-)^{1/6}(\log(3n))^{-C}\). Since \(n_-\le(4n)^{1/3}\), this lower bound is polynomially large in \(n\). The numerator \(W-Y\) is then at least \(W/2\), while the denominator is \(O(\log(3n)+\log(2+W))\). The function \(W/(\log(3n)+\log(2+W))\) is increasing, proving the claimed lower estimate for \(G(n)\).

Conversely, take all the singular levels \(j\le v_p(n)\) away from three, and all good first levels up to \(Q=(n_+/n_-)^{1/6}(\log(3n))^B\) for a sufficiently large fixed \(B\). They give \(A\ge U+2\log Q-O(\log\log(3n))\), so \(A-Y\ge1\) for large \(n\), while \(W\ll\log n+Q\). This proves the matching upper estimate for the sieve expression. It does not assert that any fiber has size near this expression.

## All fixed linear projections on the all-split core

The same obstruction applies to integer coordinate projections. Fix coprime integers \(u,v\), and sieve the distinct values of \(L=ua+vb\) using their interval of length \(O_{u,v}(H)\). A value has at most three preimages on the smooth irreducible cubic. On all-split represented cube-free \(n\), the optimized scalar larger-sieve expression is

| Projection | Optimized expression, up to powers of \(\log(3n)\) |
| --- | ---: |
| Either coordinate, or \(a+b\), up to nonzero scalar | \(n^{1/6}\) |
| Every other fixed linear form | \(n^{2/9}\) |

At each split \(p\mid n\), every unit value of \(L\) occurs locally. In the special fiber choose one of the three distinct lines on which \(L\) is nonzero; its intersection with \(L=\lambda\) for a unit \(\lambda\) is transverse, hence lifts over \(\mathbb Z_p\). Thus singular levels contribute only \(O(\log\log(3n))\). The archimedean cost for differing integer values is now \(Y=\log H+O_{u,v}(1)\).

At good primes, a coordinate has image \(p/g_p+O(\sqrt p)\), since the remaining coordinate has \(g_p\) choices except when it is zero. The map \(a+b\) has degree two, with two rational points in each nonbranch fiber that has a rational point. Its finite-field image size is \(p/2+O(\sqrt p)\). In both cases the coefficient of \(\log Q\) in the good-prime reciprocal sum is two.

For \(uv(u^3-v^3)\ne0\), work away from the finitely many primes of \(6uv(u^3-v^3)\). The map is the base-point-free projection \((uX+vY)/Z\) of degree three. Its geometric monodromy is \(S_3\). Indeed the connected cover has transitive monodromy. At a tangent with \(X/Y=r,\ r^2=u/v\), choose a sign with \(1+r^3\ne0\), and take a finite affine point on the cubic with this ratio. It has \(XYZ\ne0\), hence is not a flex by the Hessian criterion. The tangent has slope \(L=\text{constant}\) and meets the cubic twice there and once at an unramified point. Its simple ramification supplies a transposition. In particular the off-diagonal ordered fiber product is geometrically irreducible, since \(S_3\) acts transitively on ordered pairs of different sheets.

The normalization of that fiber product has bounded genus. Over the complement of the at most six branch values it is the degree-six Galois closure, with tame ramification in characteristic exceeding three. Riemann–Hurwitz gives a uniform bound. Hasse–Weil therefore gives \(p+O(\sqrt p)\) ordered pairs of distinct rational points over the same unramified finite value. Such a value has either zero, one or three rational preimages. The three-point values account for six ordered pairs each, so their number is \(p/6+O(\sqrt p)\). The total number of rational source points is \(p+O(\sqrt p)\), giving \(p/2+O(\sqrt p)\) one-point values. Consequently \(|\operatorname{im}L|=2p/3+O(\sqrt p)\), with reciprocal-sum coefficient \(3/2\). [Aitken, Fried and Holt on Frobenius and value sets](https://www.math.uci.edu/~mfried/paplist-ff/davpairs07-22-04PJ.pdf)

All unramified achieved mod-\(p\) values lift to every class above them. Thus the good higher levels contribute \(O(1)\). For the finitely many exceptional primes, the local scalar image contains an open ball, uniformly over all soluble cube-free \(n\) for fixed \(L\). At each such prime there are finitely many possibilities for \(n\) modulo unit cubes and its valuation is bounded. In each soluble model a nonconstant linear coordinate has a noncritical integral point, by the local analytic parameter around an integral point and the finiteness of the ramification locus in characteristic zero. The inverse function theorem then gives the open ball; unit scaling preserves the number of achieved classes. Optimizing \(W\) exactly as above with reciprocal-sum coefficient two or \(3/2\) proves the table.

A nonnegative combination of separate larger-sieve inequalities with a common counting variable cannot improve on their best individual ratio. For each inequality put \(T=W-Y, D=A-Y\), so \(T-D=W-A\ge0\). If each positive-denominator expression has \(T/D\ge B\ge1\), then \(T-BD\ge0\) also for \(D\le0\). Summing with nonnegative weights preserves that inequality. When the projections have repetitions, the individual projected counts can first be converted to point bounds using the at most three preimages. A proof reaching a logarithmic power must use additional information, for example joint arithmetic restrictions on which locally admissible directions can occur for the same \(n\). The obstruction concerns the direct use of local cardinalities and the stated uniform height bounds.

## Intersecting fixed-degree isogeny conditions

Here \(n\) is cube-free and supported on split primes, and \(E\) denotes its Fermat cubic with the rational infinity flex as origin. Consider any collection of packets, each specifying a translate of the image of several isogenies \(\phi_i:E_i\to E\) at every completion, as in a simultaneous Selmer descent. Suppose that the product of the degrees divides a fixed integer \(D\) on every packet and the union contains an actual integral point. Define \(\nu^*_{p^j}\) from the full local admissible sets of that union at each prime. This definition retains whatever correlations among Kummer labels were used in choosing the packets; the subsequent larger-sieve inequality uses their single-prime projections.

For \(p^f\Vert n\) with \(p\nmid 3D\), let \(\ell_p\) count the distinct labels among the three infinity flexes which occur in this local union. Then

\[
 \nu^*_{p^j}=\ell_p\quad (j\le f),\qquad
 \nu^*_{p^j}=\frac{\ell_p}{3}(p-1)p^{j-f-1}\quad(j>f).
\]

To prove this, scale \([U:V:W]\) to \([U:V:\sqrt[3]n\,W]\) on \(E_1\) over \(K=\mathbb Q_p(\sqrt[3]n)\). This extension is totally ramified. In a primitive projective presentation of any local point, \(U,V\) are units: a common positive valuation would force \(v_p(n)\ge3\) or all three coordinates to be nonunits. The same conclusion holds at infinity. Thus reduction on the smooth model of \(E_1\) maps the subgroup \(E(\mathbb Q_p)\) into its three infinity flexes. Its kernel is a closed subgroup of the formal group over \(K\), a pro-\(p\) group. Multiplication by \(D\) is bijective on this abelian kernel, which is therefore contained in \([D]E(\mathbb Q_p)\). By the dual isogeny identity, \([D]E(\mathbb Q_p)\) belongs to each \(\phi_i E_i(\mathbb Q_p)\). Hence if any point with a given label belongs to an intersection of translates, every point with the same label does. The local calculation above now counts the slopes exactly. [Isogenies, reduction and formal groups, Silverman, Chapters III, IV and VII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

At \(q\nmid3Dn\) all the isogenous curves have good reduction. On \(E(\mathbb F_q)\) the image of each isogeny has index at most its degree: the two curves have equal point counts and the kernel has at most that degree. The intersection of the images has index at most \(D\). A packet containing the actual point gives a nonempty intersection of translates, and all points above these allowed residue classes are allowed locally. Indeed each local isogeny image contains the formal kernel of reduction since its degree is prime to \(q\), and all residue-field points lift. At most \(g_q\) residue points are at infinity. Therefore

\[
 \nu^*_q\ge\frac{\#E(\mathbb F_q)/D-g_q}{g_q}.
\]

Each achieved affine slope lifts to all \(q^{j-1}\) slope classes above it by the preceding local parameter argument. For \(q\) sufficiently large in terms of \(D\), these inequalities bound the good first-level contribution by \(2D\log(2+W)+O_D(1)\), and the good higher levels together by \(O_D(1)\). At the finitely many remaining primes the sum of reciprocal capacities is \(O_D(1)\). To see uniformity, the possible local models up to unit cube scaling are finite at a fixed prime, and every specified intersection contains, around the actual integral point, a coset of the open subgroup \([D]E(\mathbb Q_q)\). There are finitely many such cosets on each model. On any coset meeting the primitive integral locus there is an open neighborhood of primitive integral points whose slope image contains an open ball. This also handles primes dividing \(D\).

It follows that the modified sum satisfies

\[
 A^*\le\sum_{\substack{p^f\Vert n\\p\nmid3D}}
    \frac{f\log p}{\ell_p}
       +2D\log(2+W)+O_D(\log\log(3n)).
\]

If all three labels survive at each \(p\nmid3D\), the larger-sieve expression is at least \(n^{1/(6D)}(\log(3n))^{-O_D(1)}\). More generally, if the displayed singular mass is at most \((2/3-\delta)\log n\) for fixed \(\delta>0\), the corresponding lower bound is \(n^{\delta/(2D)}(\log(3n))^{-O_D(1)}\). The statement permits correlated choices of global Selmer packets and arbitrarily many auxiliary prime powers; it quantifies the remaining obstruction when the bad-prime marginals are sufficiently dispersed. It does not assert that every descended family retains three labels at every bad prime.

## An infinite obstruction from genuine integral points

There are \(\gg Y^{1/6}\) different all-split square-free \(n\le Y\) for which the four actual ordered representations alone force the fixed-degree sieve expression above to be at least \(n^{5/(36D)}(\log(3n))^{-O_D(1)}\). This holds for every union of isogeny packets of product degree dividing \(D\) that contains the full positive fiber. Even restricting to smaller-coordinate-first pairs gives an obstruction of \(n^{1/(12D)}(\log(3n))^{-O_D(1)}\).

Take a sufficiently large \(r\equiv2\bmod14\) and put

\[
\begin{aligned}
 a&=3r^2+16r-7,& b&=6r^2-4r+14,\\
 c&=3r^2-16r-7,& e&=6r^2+4r+14,\\
 S_1&=9r^2+12r+7,& S_2&=9r^2-12r+7,& T&=3r^2+49.
\end{aligned}
\]

Direct expansion gives \(a^3+b^3=c^3+e^3=S_1S_2T=n\) with \(a+b=S_1,\ c+e=S_2\). These formulas come from the rational conic on the equal-sums cubic surface cut out by \(a-c=4(e-b)\). The smaller coordinates are \(a,c\), respectively. None of \(2,3,7\) divides \(n\). The three factors are pairwise coprime: \(S_1-S_2=24r\), and \(S_1-3T=4(3r-35)\), \(S_2-3T=-4(3r+35)\). A prime other than \(2,3\) dividing both \(T\) and \(3r\mp35\) would divide \(35^2+147=4\cdot7^3\). Their discriminants as quadratic polynomials in \(r\) are \(-3\cdot6^2,-3\cdot6^2,-3\cdot14^2\), respectively. Hence every prime factor is \(1\bmod3\).

A positive proportion of \(r\equiv2\bmod14\) give square-free \(n\). To prove this, first sieve a fixed set of primes \(p\le Z\). Away from \(2,3,7\) the three polynomials have at most six roots in total modulo \(p^2\) by their discriminants and simple-root lifting. No \(r\) is excluded by \(2,3,7\) on this progression, and \(6<p^2\) at the other primes. The Chinese remainder theorem gives the finite-product density; the infinite product is positive by \(\sum_p p^{-2}<\infty\). For \(r\in[X,2X]\), every prime whose square divides a factor has \(p\le C X\) since each factor is quadratic. By pairwise coprimality it suffices to check the individual factors. The omitted primes \(p>Z\) rule out at most \(O(X/Z+\pi(CX))\) values using the same six root classes. Since \(\pi(CX)=o(X)\), this proves positive lower density. The polynomial \(n(r)\asymp r^6\) is eventually strictly increasing and yields the count claimed. The four pairs at a square-free \(n\) are primitive.

At every prime of \(S_1\) or \(S_2\) one unordered pair has neutral label and the other has a nonneutral label. Interchanging this other pair's coordinates supplies the second nonneutral label. At every prime of \(T\) either pair and its reverse supply two labels. Since \(S_1,S_2,T\asymp n^{1/3}\), the weighted singular mass is at most

\[
 (\log S_1+\log S_2)/3+(\log T)/2=(7/18)\log n+O(1).
\]

Comparing with \(Y_n=(2/3)\log n\), the determinant height cost, gives the asserted loss \(5\log n/18\) before the \(2D\) good-prime contribution. For the smaller-first orientation alone, the two slopes are distinct at primes dividing \(S_1S_2\). At any \(p\mid T\), the cross determinant

\[
 ae-bc=8r(27r^2+49)=8r(9T-392)
\]

is a unit as \(p\nmid2\cdot7r\). Thus \(\ell_p\ge2\) at every bad prime even after orienting both pairs smaller first, giving singular mass at most \((\log n)/2\).

At \(r=16\), the square-free \(n=4333251169\) has the two pairs \((1017,1486),(505,1614)\), with \(S_1=2503,\ S_2=13\cdot163,\ T=19\cdot43\). The argument uses only the representations displayed, regardless of whether a fiber has others. The conclusion is a lower bound on what the specified proof method can deliver, and does not bound the actual number of representations from below beyond these pairs.

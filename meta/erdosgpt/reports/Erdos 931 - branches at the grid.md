# Where an infinite family for Erdős 931 would have to branch

Fix integers \(k\ge\ell\ge3\). Write \(x,y\) for the nonnegative integers immediately preceding the two blocks. Call a pair admissible if \(y\ge x+k\) and the products of the \(k\) and \(\ell\) consecutive terms have the same prime divisors. Put \(V=\{-1,\ldots,-k\}\) and \(H=\{-1,\ldots,-\ell\}\). Both catalogs list the ordered assertion as open. [Conjectures.io](https://conjectures.io/problems/erdos931-erdos-931) · [Erdős Problems status](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931)

**Theorem 1.** If a fixed irreducible plane curve contains infinitely many admissible pairs, at least one point in \(V\times H\) has two or more distinct geometric preimages on its normalization. In particular every plane curve smooth at the grid contains only finitely many admissible pairs.

**Theorem 2.** On *every* fixed plane curve, only finitely many admissible pairs have a multiplicative dependence among their \(k+\ell\) block entries. The integer exponents in the dependence may vary freely from pair to pair.

**Theorem 3.** Across the entire plane, only finitely many admissible pairs have two linearly independent multiplicative relations among their entries. In particular only finitely many have at most \(k+\ell-2\) distinct common prime divisors. This conclusion is unconditional.

A rational curve can have a multibranch singularity. Even two triples can share their prime divisors while all six entries are multiplicatively independent. The proof of Theorem 2 includes an explicit example.

## Marked points on the parameter line

Suppose a curve contains infinitely many admissible pairs. A constant coordinate gives only finitely many pairs by the \(S\)-unit equation applied to two consecutive entries of the other block. Infinitely many rational points force the irreducible component containing them to be defined over \(\mathbb Q\). Removing finitely many singular image points, lift the pairs to the normalization. The integral-point theorem gives a rational parameter line with either one rational pole for both coordinates or two common real quadratic conjugate poles. The poles of an individual coordinate constitute a nonempty Galois-stable subset of those poles. In the two-pole case its two pole orders agree. [Alvanos, Bilu and Poulakis](https://arxiv.org/abs/0907.2097)

Write \(f,g\) for the two coordinate functions. Put \(E_f=f^{-1}(V)\), \(E_g=g^{-1}(H)\), and \(S=E_f\cap E_g\), all as geometric sets. As shown in the earlier paper, the number of poles plus \(|E_f\triangle E_g|\) is at most two. Indeed, away from a fixed finite set of primes, an integral point cannot reduce to an unmatched marked point. At such a reduction one block would have a prime divisor absent from the other. Siegel's theorem gives the stated bound on the number of punctures. In what follows assume each occupied cell of \(V\times H\) has just one geometric lift. Each common marked point is then rational by Galois invariance. The sole unmatched point, when present, is also rational. In particular all points in both marked sets are real. [Integral-point and polynomial-graph arguments](Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md)

## One pole

The coordinate functions are real rational-coefficient polynomials of degrees \(m,n\). On an infinite positive branch the order \(y\ge x+k\) gives \(m\le n\). An affine relation is covered by the fixed-line result, so the four derivatives of \(f,g,g+f,g-f\) are nonzero.

Let \(N=|S|\), \(a=|E_f\setminus S|\), \(b=|E_g\setminus S|\), and \(s=a+b\le1\). On the parameter line, at least \(N-1-s\) gaps between successive common marked points contain no unmatched point. On such a gap each coordinate changes between the endpoints by \(0,1\), or \(-1\). A larger change would cross an intervening marked level. Rolle's theorem therefore gives a zero of one of the four derivatives in each open gap. At the marked points themselves, \(f'\) and \(g'\) have respectively \(km-N-a\) and \(\ell n-N-b\) zeros, counting multiplicity. The sum of degrees of the four derivatives is at most \(m+3n-4\). Hence
\[
 N-1-s \le m+3n-4-(km-N-a)-(\ell n-N-b).
\]
Using \(N\le km-a\) gives
\[
 (\ell-3)n\le m-3+2s-a\le m-1.
\]
Thus \(\ell=3\). This argument for \(\ell\ge4\) used only the reality of the marked points.

Translate the later levels to \(\{-1,0,1\}\). For a real polynomial whose fibres over two distinct real values consist entirely of real roots, every intermediate value has as many distinct real preimages as the degree. To see this, Rolle's theorem applied to each real-rooted fibre shows that all critical points are real. A repeated critical point would have to be a root in both fibres, since the logarithmic derivative of a real-rooted polynomial has strictly negative derivative away from its roots. Thus the critical points are simple. The polynomial has one monotone branch between successive critical points. Each of the two endpoint fibres fills every branch when roots are counted with multiplicity, and intermediate values lie strictly inside every branch's range.

In particular, the central fibre of \(g\) has \(n\) distinct points. At most \(b\) miss the earlier grid. Uniqueness of the lift in each cell gives \(n\le k+b\). Each of the \(k-2\) interior earlier levels has \(m\) distinct points and at most three of these can occupy its three cells. If \(m\ge4\), each interior row needs an unmatched point, so \(k=3,a=1,b=0\), giving \(n\le3<m\). Thus \(m\le3\).

The case \(m=1\) is the polynomial-graph theorem. Equal degrees \(m=n=2\) or \(3\) are covered by the earlier equal-degree trace argument, which excludes all prime-power degrees. [Equal-degree trace proof](../research_notes/Open%20Erdos%20problem%20candidates/additive.md)

For \(m=2\), complete the square in \(f\). Since every marked lift is rational, the \(k\) earlier levels give \(k\) distinct rational squares in arithmetic progression. Fermat's four-squares theorem forces \(k=3\). None of these squares is zero, since the next two squares would then have ratio two. Thus \(f\) has six distinct marked lifts, \(|E_g|\le7\), and \(2n+1\le7\). For \(n=3\) equality is required. Both simple critical points of \(g\) occur at the two outer marked values and are rational. Write them \(t_0\pm h\) with \(h\ne0\). After shifting the argument and subtracting its central value, \(g\) is proportional to \(z^3-3h^2z\), with \(z=t-t_0\). The central marked fibre would contain \(t_0\pm\sqrt{3}h\), a contradiction. [Conrad, *Arithmetic progressions of four squares*](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/4squarearithprog.pdf)

It remains to consider \(m=3,n>3\). At least \(k-2-a\) earlier interior rows have three distinct lifts taking all three values \(-1,0,1\). The field trace \(T(X)\) of \(g\) over \(f=X\) is a polynomial of degree at most \(\lfloor n/3\rfloor\). Polynomiality follows from the monic equation for the inverse roots, and its growth at infinity gives the degree bound. On each of these rows \(T\) vanishes. For \(k\ge5\), if \(a=1\) then \(n\le k\) and \(k-3>\lfloor k/3\rfloor\). If \(a=0\) then \(n\le k+1\) and \(k-2>\lfloor(k+1)/3\rfloor\). Thus \(T=0\).

For \(k=3\), \(n>3\) requires \(n=4,b=1,a=0\). Since \(N\ge2n+1-b=8\), at least two rows have three distinct lifts. Their traces vanish, so the affine polynomial \(T\) vanishes. For \(k=4\) one has \(n\le5\), so two such rows again suffice. If there are fewer than two, the unmatched point must lie in one interior row, since the other interior rows each take all three levels. Both outer rows are then full but have fewer than three lifts, placing the two simple rational critical points of \(f\) at the extreme levels. Using their rational midpoint and half-distance to normalize the parameter puts \(f\), up to an affine output change, in the form \(z^3-3z\) with critical values \(\pm2\). The two interior levels are \(\pm2/3\). Neither has a rational inverse image. If \(z\) is integral at 3 then \(z^3-3z\) is integral there, and otherwise its valuation is \(3v_3(z)\), never \(-1\). This contradicts rationality of all marked lifts.

A full row with a double critical root would consequently give \(2u+v=0\) at two distinct values \(u,v\in\{-1,0,1\}\), which is impossible. Triple critical roots were excluded by the real-fibre argument. Every full row therefore takes the three distinct values and the trace of \(g^2\) equals two there. That trace has degree at most \(\lfloor2n/3\rfloor<k-a\), so it is identically two. Since the parametrization is birational, the minimal equation of \(g\) over \(\mathbb Q(f)\) has degree three. Its first two coefficients are \(0,-1\) by Newton's identities. The curve consequently satisfies \(Y^3-Y=P(X)\) with \(P\in\mathbb Q[X]\), and the fixed separated-equation theorem proves finiteness. [Separated-equation theorem](Erdos%20931%20-%20fixed%20multiplicities.md)

## Two poles

Use a real parameter placing the two poles at zero and infinity. The coordinates are Laurent polynomials with exponents from \(-d\) to \(d\) and \(-e\) to \(e\), respectively, with both extreme coefficients nonzero. The order of the blocks forces \(d\le e\). The marked sets agree exactly, of size \(N\), and uniqueness of lifts gives \(N\le k\ell\).

The two real arcs contain at least \(N-2\) gaps between successive marked parameters. Each gives a distinct zero of the derivative of one of \(f,g,g+f,g-f\). Using the logarithmic derivative operator \(t\,d/dt\), their respective numbers of zeros away from the poles, with multiplicity, are at most \(2d,2e,2e,2e\). Subtract the \(2kd-N\) and \(2\ell e-N\) zeros of the first two at the marked points. This yields
\[
 N-2\le 2d+6e-(2kd-N)-(2\ell e-N),
 \qquad (\ell-3)e\le d+1
\]
using \(N\le2kd\) in the second inequality. The separate ramification bounds give \(2(k-1)d\le N\) and \(2(\ell-1)e\le N\).

If \(\ell\ge5\) this forces \(d=e=1\) or a contradiction. For \(\ell=4\), either \(e=d\), or \(e=d+1\) and every inequality needed for the last upper bound is an equality. In that case \(N=2kd\le4k\), giving \(d\le2\). For \(\ell=3\), \(2(k-1)d\le3k\) gives \(d\le2\). When \(d=2\) it further gives \(k\le4\), and \(4e\le3k\) gives \(e\le3\).

If \(d=1\) or \(e=d\), the earlier trace theorem for integral pole-order ratios applies. For the remaining \(d=2,e=3\), the trace of \(f\) over \(g\) is constant, that of \(f^2\) over \(g\) is affine, and that of \(g\) over \(f\) is affine. Indeed these functions have no finite poles in the base and their growth exponents at infinity are at most \(2/3,4/3,3/2\), respectively. [Integral pole-order ratio theorem](../research_notes/Open%20Erdos%20problem%20candidates/additive.md)

If \(\ell=4\), there are \(N=4k\) lifts and every grid cell is occupied. Since \(18\le N\le24\), \(k=5\) or \(6\). Each earlier multiplicity is one. For \(k=6\) every later multiplicity is also one. For \(k=5\), each later column has exactly one double lift and four simple ones. Constancy of the trace of \(f\) makes the doubled row the same in all four columns.

If \(\ell=3\), the bounds \(12\le N\le3k\) and \(k\le4\) force \(k=4,N=12\). Each row has one double lift and two simple lifts. Its trace of \(g\) is the sum of the three distinct later values plus the repeated value. An affine function taking integer values in a span of two on four consecutive integers must be constant, so the repeated column is the same in every row. Each later column has the four earlier labels once, plus two further labels counting multiplicity. Translate the earlier labels to \(0,1,2,3\). The sum of the two extra labels is constant by the trace of \(f\). In this four-element set, at most two unordered pairs realize any fixed sum. The affine trace of \(f^2\) thus takes at most two values at three points and is constant. The sum and sum of squares determine the unordered pair of extra labels. Consequently later multiplicities depend only on the row.

In both cases write \(A_i\) for the later multiplicity in row \(i\), and \(B_j\) for the earlier multiplicity in column \(j\). At each lift the two vanishing orders of the products \(\prod_i(f-v_i)^{A_i}\) and \(\prod_j(g-h_j)^{B_j}\) agree. Their total finite zero orders are equal, and each has its total pole order divided equally between the two poles. Their quotient is constant, yielding a fixed separated equation and finiteness. This completes Theorem 1. The inequality \((\ell-3)e\le d+1\) also applies when all marked lifts are real and several lifts occupy a cell.

## Varying multiplicative relations

Map the open part of the given curve into the algebraic torus by
\[
 (x,y)\longmapsto (x+1,\ldots,x+k,y+1,\ldots,y+\ell).
\]
If its image lies in a translate of a proper algebraic subgroup, there is an integer character, with nonzero exponent vector, that is constant on the curve. A point with positive integer coordinates makes this constant rational. If the character involves just one block, its coordinate is constant because the distinct linear factors have distinct roots. If it involves both blocks, rearrangement gives a fixed relation \(P(x)=Q(y)\) between two nonconstant rational functions. In either case there are only finitely many admissible pairs. [Fixed separated-equation theorem](Erdos%20931%20-%20fixed%20multiplicities.md)

Otherwise the curve is contained in no proper coset. The bounded-height theorem of Bombieri, Masser and Zannier bounds the height of all points on it lying in any proper algebraic subgroup, uniformly over the subgroups. Every multiplicatively dependent tuple lies in such a subgroup. These tuples are rational, so bounded height gives finiteness, proving Theorem 2. Coupling this with the earlier Vojta reduction would give global finiteness of all dependent admissible tuples, conditional on Vojta's truncated-counting conjecture. [Bombieri, Masser and Zannier](https://doi.org/10.1155/S1073792899000628) · [Habegger, Theorem 1 and its restatement](https://arxiv.org/pdf/1201.3255) · [Vojta reduction](Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md)

The triples starting at \(2650\) and \(58563\) illustrate the other possibility. The factorizations are
\[
\begin{array}{c|c@{\qquad}c|c}
2650&2\cdot5^2\cdot53&58563&3^5\cdot241\\
2651&11\cdot241&58564&2^2\cdot11^4\\
2652&2^2\cdot3\cdot13\cdot17&58565&5\cdot13\cdot17\cdot53
\end{array}
\]
In a multiplicative relation let \(a,b,c,d,e,f\) be the exponents in increasing order of the six entries. The valuations at \(5\) and \(53\) give \(2a+f=a+f=0\), so \(a=f=0\). The valuations at \(13,3,241,11\), in that order, then give \(c=d=b=e=0\). This verifies independence while the table verifies equality of prime support.

The remaining possibility under Vojta is a curve with a multibranch point on the grid whose general admissible tuples have full multiplicative rank. The arguments here determine neither its existence nor the global finiteness of the ordered pairs.

## Two independent relations on the whole plane

Put \(N=k+\ell\), \(H=\log(y+\ell)\), and \(u=(x+1,\ldots,x+k,y+1,\ldots,y+\ell)\). Suppose there is an infinite sequence of distinct admissible pairs with at least two independent relations. By Theorem 2 every fixed proper algebraic subset of the plane contains only finitely many members of the sequence. We can take \(H\to\infty\).

First, \(x/H^B\to\infty\) for every fixed \(B>0\). Indeed, applying Stewart and Yu to \(1+(y+1)=y+2\) gives
\[
 H\ll_\eta\operatorname{rad}((y+1)(y+2))^\eta
 \le ((x+k)^k)^\eta
\]
for every \(\eta>0\). Choose \(\eta<1/(kB)\). [Stewart and Yu, Theorem 2](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf)

**The two logarithmic heights are comparable.** In the prime-valuation matrix of \(u\), the entries are integers of size \(O(H)\) and there are \(N\) columns. A nonzero minor of maximal rank and Cramer's rule give two independent integer kernel vectors with coefficients \(O_N(H^N)\). For each vector write \(A,B\) for the sums of its earlier and later exponents. Taking real logarithms in the relation gives
\[
 A\log x+B\log y=O_N(H^N/x).
\]
Eliminating \(\log y\) from the two equations gives \(|A_1B_2-A_2B_1|\log x=O_N(H^{2N}/x)\). The integer determinant is zero for all sufficiently large members. An integer linear combination therefore gives a nonzero kernel vector \((a,b)\) with both block sums zero and coefficients \(O_N(H^{2N})\). This also holds if the two original pairs of sums are both zero.

For a nonzero block \(a=(a_i)\) of sum zero, some first moment \(\sum_i i^r a_i\) is nonzero for \(1\le r\le k-1\), by the Vandermonde determinant. Expanding \(\sum_i a_i\log(x+i)\) to this first nonvanishing order bounds its absolute value below by \(c_kx^{-r}\) and above by \(C_k H^{2N}x^{-r}\). The first nonzero numerator is an integer and the remainder is \(O_k(H^{2N}x^{-r-1})\). The same bounds hold on the other side with \(y,t,\ell\) in place of \(x,r,k\). Neither block can vanish because its nonzero partner would then have logarithmic sum zero. Since the two sums cancel, \(y^t\ll_N H^{2N}x^r\). Consequently \(\log y\le k\log x\) for all sufficiently large members. Here \(\log H=o(\log x)\) follows from the preceding Stewart–Yu bound.

**The relations stay independent in both coordinate blocks.** For every real vector \(v=(v_i)\) and integer \(x\) tending to infinity,
\[
 \sum_p\left|\sum_i v_i\,v_p(x+i)\right|\log p
 =\|v\|_1\log x+O_k(\|v\|_1).
 \tag{1}
\]
Without cancellation, the left side would be \(\sum_i|v_i|\log(x+i)\). Cancellation occurs only for \(p\le k\). For each such prime, all terms but one have valuation at most \(\max_{1\le h\le k}v_p(h)\), since \(p^j\) dividing two entries divides their difference. The triangle inequality bounds the error by twice the contribution of these lower valuations. This proves (1), uniformly in real \(v\).

Choose two orthonormal rows spanning a real two-dimensional subspace of the relation space at each point, and pass to a convergent subsequence of these \(2\times N\) matrices, with limit \(M\). For every \((a,b)\) in a relation plane the two prime sums on the left of (1) are identical, one evaluated on each block. The comparability of \(\log x,\log y\) now gives \(\|a\|_1\asymp_N\|b\|_1\), uniformly on the plane. Hence both coordinate projections of the limiting plane are injective. In particular there are an earlier column \(i\) and a later column \(k+j\) in \(M\) whose two-by-two determinant is nonzero.

**The height contradiction.** For a large positive integer \(Q\), round \(QM\) entrywise to an integer matrix \(\Phi\). Its two rows are characters of the \(N\)-dimensional torus. They give a map from the fixed block surface \(X\) with coordinates \(u\) to the two-dimensional torus. Its generic degree \(\Delta\) is at least the absolute determinant of the two selected columns of \(\Phi\), hence \(\Delta\gg_M Q^2\).

Here is a local verification of the degree assertion. At the grid cell \((-i,-j)\) take \(z=x+i,\ w=y+j\). The two characters are monomials in \(z,w\) times analytic units with nonzero values at the origin. Since the exponent minor is nonsingular, taking local logarithms of the two units absorbs them into a coordinate change \((z,w)\mapsto(zU,wV)\) with \(U,V\) analytic units. In the new coordinates, the monomial map has a kernel of order the absolute determinant, consisting of pairs of roots of unity. All inverse images of a sufficiently small generic source point's image under this local monomial map stay in the coordinate bidisc and are distinct. Thus the original rational map is dominant and its generic degree has the claimed lower bound.

On a dense Zariski-open subset of the fixed surface, Habegger's height inequality for a rank-two character map is
\[
 h(\Phi(u))\ge c_X\,\frac{\Delta}{\|\Phi\|}\,h(u)-C_{\Phi}.
 \tag{2}
\]
The open subset and additive constant may depend on the fixed matrix, and \(c_X>0\) does not. This is the open-subset inequality for an individual map. It applies on our product surface even though its vertical and horizontal curves are anomalous. We use the projective sup height, for which \(h(u)=H\). Habegger's Euclidean archimedean convention differs by a bounded additive term absorbed in \(C_\Phi\). By Theorem 2 only finitely many sequence points fall outside the open set for this fixed \(Q\). [Habegger, *Effective height upper bounds on algebraic tori*, equation (2.2), Proposition 6.1 and Lemma 7.2](https://arxiv.org/pdf/1201.3255#page=6)

For each fixed \(Q\) the rows of \(\Phi\) differ from \(Q\) times the orthonormal rows at sufficiently late sequence points by at most one in each entry. Those real rows have zero sum against every prime-valuation vector and against the archimedean logarithm vector at their point. In computing the height of either rational output character, one may therefore replace its exponents place by place with the bounded errors. The sum over all places of the absolute logarithms of one entry \(u_i\) is \(2\log u_i\). Consequently \(h(\Phi(u))\le4NH\) on this tail, with the constant independent of \(Q\).

The lower bound in (2) is at least \(c_{X,M}QH-C_\Phi\). Fixing \(Q\) large enough, then sending \(H\) to infinity, gives a contradiction. This proves Theorem 3. If the common radical has at most \(N-2\) prime divisors, the valuation matrix has at most \(N-2\) rows, giving the stated corollary.

## Exact results for bounded gaps

For two triples there are exactly 15 ordered pairs with \(y-x\le1000\), allowing every nonnegative starting value. Their preceding integers \((x,y)\) are
\[
\begin{gathered}
(2,7),\ (3,7),\ (4,13),\ (4,47),\ (11,25),\\
(12,62),\ (13,47),\ (19,53),\ (19,97),\ (32,118),\\
(33,48),\ (53,97),\ (54,74),\ (88,622),\ (168,322).
\end{gathered}
\]
The corresponding counts are 23 for lengths \((4,3)\) and gap at most 500, and five for lengths \((4,4)\) and gap at most 250.

For fixed \(d=y-x\), any prime dividing \(y+j\) also divides some \(x+i\), hence one of the nonzero integers \(d+j-i\). Any two consecutive later terms therefore have all prime factors in a computable finite set depending only on the gap and the indices. Lehmer's theorem on consecutive smooth numbers enumerates all possibilities using finitely many Pell equations. Checking the original blocks yields the displayed list. The same prime-divisor observation with Stewart and Yu gives \(d>(\log y)^B\) eventually for every fixed \(B>0\) along any infinite sequence. The proof there also permits rational slopes of polylogarithmic height. [Gap proof and enumeration method](../research_notes/Open%20Erdos%20problem%20candidates/gap_bounds_and_progressions.md) · [Reproducible certificate](../research_notes/Open%20Erdos%20problem%20candidates/gap_strip_certificate.txt)

One further result excludes a class of mixed equations. For equal lengths, write \(P\) for the block product as a polynomial in the center, making an affine rescaling if needed. For every fixed choice of positive integer exponents, the equations \(P(x)^a=\lambda P(y)^b(y-x)^c(y+x)^d\), with fixed nonzero rational \(\lambda\), have only finitely many ordered positive disjoint blocks in these centered coordinates. The cubic case uses a logarithmic differential on a resolved line arrangement, followed by an exact finite ramification check. [Proof and finite calculation](../research_notes/Open%20Erdos%20problem%20candidates/two_diagonal_pencil.md)

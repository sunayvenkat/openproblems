# Large common denominator primes on actual fibers of sums of two cubes

Fix a positive cube-free \(d\) for which \(F_d:u^3+v^3=d\) has positive rational rank \(r\). Let \(W(P)\) be the reduced common denominator of a rational affine point. In a representation of \(n=dm^3\), the point is \(P=(a/m,b/m)\) and \(W(P)\mid m\). Write \(H=\log(2n)\). Points on the positive arc are counted up to interchange of their coordinates.

**Theorem.** For each fixed \(0<A<r/2\), there are infinitely many integers \(n=dm^3\), single primes \(p>H^A\) with \(p\equiv1\bmod3\), and sets \(T\) of at least

\[
             c_{d,A}H^{(r-2A)/(r+2)}
\]

distinct unordered positive representations of \(n\), such that **all** \(P\in T\) have the same exact valuation \(v_p(W(P))=e\ge1\). The multiplier \(m\) may be taken to be their least common denominator, so \(v_p(m)=e\) and their integral coordinate gcds are all prime to \(p\). When \(r>3+5A\), choose one orientation per representation. A proportion tending to one of their ordered four-tuples consists of linearly independent points in \(F_d(\mathbb Q)\).

In particular the Elkies–Rogers twist of rank at least eleven has infinitely many single integers with \(\gg H^{9/13}\) such representations at an actual prime \(p>H\), and almost every four-tuple from the constructed set is independent. One may run the proof inside a fixed rank-eleven subgroup, so the exact rank is unnecessary. Thus four independent rational points need not have their common denominator bounded by \(\log(2n)\), even when counting a single common prime. The construction distinguishes a large prime dividing \(m\); other prime powers in \(m\) can be larger. [Elkies and Rogers](https://arxiv.org/abs/math/0403116) · [The reduction involving the largest prime power](pairwise-denominator-threshold.md)

## Finding one positive point with a large prime

Take independent directions spanning the chosen free rank-\(r\) group and the coefficient box \(0\le j_i<J\). Identify \(F_d(\mathbb R)\) with its circle in the group coordinate. Choose a fixed closed arc \(I\) in the interior of the half with \(u>v>0\), avoiding the diagonal and both endpoints. It can be enlarged slightly while staying in that half. The box has \(\gg_d J^r\) points in \(I\) by equidistribution. Their heights \(\widehat h(\phi P)\) are \(O_d(J^2)\), for \(\phi(u,v)=(-uv,u^3)\) on \(Y^2-dY=X^3\).

The logarithm of the lcm of the split parts \(W_+(P)\), formed from primes \(1\bmod3\), of these denominators is \(\gg_d J^{r+2}\). Here are the details of the split-prime version. For positive points one has \(\log W_+(P)\ge c\widehat h(\phi P)-O_d(1)\) for an absolute \(c>0\), while \(\log W_+(D)\ll_d1+\widehat h(\phi D)\) for any nonzero difference. Discard the points with norm \(\sqrt{\widehat h(\phi P)}<c_dJ\), choosing \(c_d\) so a positive proportion remains. A subbox of side at most \(\delta J\) contains \(\gg_d(\delta J)^r\) remaining points. For every split prime-power level, subtracting an anchor from the other points in its formal subgroup gives distinct nonzero differences at the same level. Consequently the log lcm is at least the sum of their split log denominators minus the sum of split log denominators of the distinct nonzero differences. The first term is \(\gg_d(\delta J)^r J^2\). The second is \(O_d((\delta J)^r(1+\delta^2J^2))\). Fixing \(\delta>0\) sufficiently small proves the assertion. [Translated-box lcm proof](cm-denominator-nets.md) · [Height and denominator normalization](geometry.md)

For the split height inequality just used, write \(P=(U/W,V/W)\) primitively. At \(p\equiv2\bmod3\) dividing \(W\), the form \(U^2-UV+V^2\) is a unit. At \(3\mid W\) its valuation is one, since \(U+V\equiv0\bmod3\) and \(U,V\) are units. Factoring \(dW^3=(U+V)(U^2-UV+V^2)\) therefore gives \((W/W_+)^3\mid3(U+V)\). On the positive arc \(U+V\le (4d)^{1/3}W\), so \(\log W_+\ge(2/3)\log W-O_d(1)\). The positive-point height identity is \(\log W=\widehat h(\phi P)+O_d(1)\).

For each prime the maximum logarithm of its contribution is \(O_d(J^2)\), by the individual height bound. Therefore \(\gg_d J^r\) **distinct** split primes occur. By \(\pi(z)\ll z/\log(2z)\), at least one such prime and its positive anchor \(P_0\in I\) satisfy

\[
      p\gg_d J^r\log J,\qquad p\mid W(P_0),\qquad
      \widehat h(\phi P_0)\ll_d (p/\log p)^{2/r}.
      \tag{1}
\]

Indeed \(p/\log p\) increases for large \(p\) and is \(\gg_d J^r\) at the indicated lower bound. We can choose these primes tending to infinity and away from \(3d\).

There is a second choice useful below. After omitting any fixed finite set of primes, the remaining log lcm still exceeds \(c_d J^{r+2}\) for all sufficiently large \(J\). A collection of prime powers at most \(Y\) has lcm with logarithm at most \(\log\operatorname{lcm}(1,\ldots,\lfloor Y\rfloor)\ll Y\) by Chebyshev's estimate. Consequently there are compact-arc anchors with **exact** denominator components

\[
        g=p^e\gg_d J^{r+2},\qquad
        \widehat h(\phi P_0)\ll_d g^{2/(r+2)}.
        \tag{2}
\]

Successively omitting the previously used primes lets one require that the base primes tend to infinity and are good split primes.

## Bounding the number of distinct formal depths in a ball

Let \(\Lambda\) be a rank-\(r\) Mordell–Weil lattice on an elliptic curve and let its minimum nonzero length be \(\lambda\). At a good prime \(p\ge5\), consider nonzero points of length at most \(B\) lying in the formal subgroup \(E_1(\mathbb Q_p)\). The number of distinct formal depths among them is at most

\[
 r\left(1+\left\lfloor
       \frac{r\log(C\sqrt r\max(1,B/\lambda))}{\log p}
       \right\rfloor\right)
       \tag{3}
\]

for an absolute \(C\). Formal depth is the valuation of the formal logarithm, equal here to \(v_p(W(P))\) on the image of \(\phi\). To prove (3), consider a minimally dependent set of vectors from the ball, with span of dimension \(k\le r\). A primitive integer relation on them has all its nonzero coefficients at most \(D=(C\sqrt r\max(1,B/\lambda))^r\). In fact, signed \(k\)-dimensional minors relative to a basis of the saturated lattice in their real span give an integral relation. Each absolute value is at most \(B^k\) divided by that lattice's covolume by Hadamard. Packing the balls of radius \(\lambda/2\) gives covolume at least \((c\lambda/\sqrt{k})^k\). Division by the coefficients' common gcd preserves the upper bound. This argument also applies to any dependent subset of at most \(r+1\) points by selecting a circuit.

If \(r+1\) depths were separated pairwise by more than \(\log_p D\), their vectors would be independent. Otherwise applying the formal logarithm to such a relation would give a sum of \(p\)-adic numbers with a unique term of least valuation. Greedily choosing the smallest remaining integer depth and deleting it and the following \(\lfloor\log_p D\rfloor\) depths proves (3). In particular if \(r,d\) are fixed and \(B\) is at most a fixed power of \(p\), only a bounded number of depths occur, independent of synchronous high valuations at that prime. [Silverman, formal group and logarithm, Theorem IV.6.4](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

There is a four-point gcd bound for a different quantity, valid even when the common divisor itself is large. Let \(P_1,\ldots,P_k\) be a minimally dependent family on a positive-rank twist, with normalized norms \(\sqrt{\widehat h(\phi P_i)/\log(2d)}\le B\). Let \(c_i\) be the coefficients of a primitive integer relation. Write \(g=\gcd_i W(P_i)\) and \(b_i=\gcd_{j\ne i}W(P_j)/g\). Then

\[
             \prod_{p\mid g}p^{v_p(b_i)}\mid |c_i|
             \le (C\sqrt{k}\max(1,B))^{k-1}.
\]

Indeed for \(p\mid g\) all the points already lie in the formal group. If \(v_p(b_i)>0\), the logarithm of \(c_i\phi(P_i)\), equal to minus the sum of the other terms, has valuation at least \(\min_{j\ne i}v_p(W(P_j))\). In this particular Weierstrass model the formal logarithm preserves valuation on the entire first formal subgroup even at bad primes and at \(2\). Its expansion is \(t+\sum_{n\ge2}a_n t^n/n\) with integral \(a_n\), and the coefficient \(a_2\) equals the Weierstrass coefficient \(a_1^{\rm Weierstrass}=0\). This is the linear coefficient of the invariant differential in \(t=-X/Y\). For odd \(p\) every \(n\ge2\) satisfies \(n-v_p(n)>1\), and for \(p=2\) every \(n\ge3\) does. This proves the divisibility; the coefficient bound is the preceding minor estimate with the absolute normalized minimum height. For a four-point circuit each common-prime part of \(b_i\) is \(O(\max(1,B)^3)\). For an additive relation with all coefficients \(+1\) or \(-1\), one has \(b_i=1\) at **all** primes: any formal level containing all other summands contains the last one. [Silverman, invariant differential and formal logarithm, Chapters IV.1 and IV.5](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

## Producing a whole positive fiber at the chosen prime

Use the prime and the anchor in (1). For an integer side length \(Z\), a coefficient box contains \(Z^r\) distinct points and its differences have norm \(O_d(Z)\). The kernel of ordinary reduction at \(p\) on the chosen group has index at most \(\#E_d(\mathbb F_p)\le4p\) by Hasse. Partition the box by its cosets and by a fixed number of sufficiently short real arcs. Subtract one anchor from the most populous cell. This gives \(\gg_d Z^r/p\) distinct differences \(D\) in the reduction kernel, with real coordinate as close to the identity as the chosen subdivision requires. All \(P_0+D\) are then in the enlarged half-arc, are distinct up to transposition, and have \(p\mid W(P_0+D)\).

Choose

\[
   Z=\left\lfloor c_0 p^{(1+1/A)/(r+2)}\right\rfloor ,
\]

where \(c_0>0\) is a small fixed constant. Since \(A<r/2\), one has \(Z^r/p\to\infty\) and \(\widehat h(\phi P_0)=O_d(Z^2)\) for all sufficiently large \(p\). Thus every resulting point has height \(O_d(Z^2)\), with a constant independent of \(c_0\) after increasing the starting prime. Applying (3) and keeping a largest depth class leaves \(\gg_{d,A} Z^r/p\) points. Keep a subset \(T\) of comparable size, in particular \(|T|\ll_d Z^r/p\), and choose \(m=\operatorname{lcm}_{P\in T} W(P)\). Positivity and the height upper bound give

\[
 H=\log(2dm^3)\ll_d 1+|T|Z^2\ll_d 1+Z^{r+2}/p.
\]

Fix \(c_0\) small enough to obtain \(H^A<p\) for all sufficiently large primes. Substituting the value of \(Z\) into \(|T|\gg Z^r/p\) proves the asserted power of \(H\). The integers \(n\) tend to infinity since the size of each constructed set tends to infinity.

Any three-dimensional linear subspace contains only \(O_d(Z^3)\) vectors of the chosen lattice of norm \(O_d(Z)\), by packing. For \(r>3+5A\), \(Z^{r-3}/p\to\infty\), so \(Z^3=o(|T|)\). For each of four successive uniform choices, the span of the previous vectors then eliminates only \(o(|T|)\) candidates. This proves the independence assertion.

## A single exact prime power above a higher threshold

Taking the anchor (2) gives an additional range. For \(0<A<(r+2)/2\), infinitely many \(n=dm^3\) have a single prime power \(g=p^e>H^A\), with \(p\to\infty\), that divides every denominator in a set of size

\[
       \gg_{d,A} H^{(1-2A/(r+2))/3}
\]

to exactly level \(e=v_p(m)\). On the rank-eleven example this is unbounded even for \(A=6\).

To see this, take \(K=\lfloor c_1 g^{1/(3A)-2/(3(r+2))}\rfloor\). Partition \(0,P_0,\ldots,KP_0\) into sufficiently short real arcs, and subtract an anchor in a most populous arc. There are \(\gg K\) distinct differences \(D=kP_0\) near the identity. For each, both \(P_0+D\) and \(P_0-D\) lie in the enlarged positive half-arc. Modulo the next formal level, at most one has zero residue, since \(P_0\) has exact depth \(e\), \(p\) is odd, and the quotient of successive formal levels has exponent \(p\). Choose the other translate. Each output occurs at most twice. Its height is \(O_d(K^2 g^{2/(r+2)})\), so clearing all denominators gives \(H\ll_d 1+K^3g^{2/(r+2)}\). Choosing \(c_1\) sufficiently small proves the assertion.

Using the actual prime and the stronger logarithmic factor in (1) at the endpoint, the same ray argument with \(K=\lfloor c_2(\log p)^{2/(3r)}\rfloor\) gives infinitely many \(n\) with an actual prime \(p>H^{r/2}\) of one common exact depth on \(\gg_d(\log H)^{2/(3r)}\) points. Here \(H\ll_d1+K^3(p/\log p)^{2/r}\) suffices. This endpoint construction uses a single Mordell–Weil direction; the independence conclusion above requires its displayed strict inequality.

## Prescribing any sufficiently large prime when the core may vary

For every real \(A>0\) and every sufficiently large rational prime \(p\), there is an integer \(n=dm^3\), with \(d\) cube-free, for which \(p>H^A\) and

\[
      \gg_A (H/\log H)^{3/5}
\]

unordered positive representations have a common exact denominator valuation \(e=v_p(m)\ge1\). A proportion tending to one of the triples from this set is Mordell–Weil independent. Here the cube-free core can vary with \(p\).

Use \(f(t)=(t^6-1)(t^6-9)\). Stewart and Top constructed three independent rational sections on \(xy(x+y)=f(t)\), which is rationally isogenous to \(F_{f(t)}\). Equivalently the former curve has model \(y^2=x^3+16f(t)^2\) and the Fermat cubic has model \(y^2=x^3-432f(t)^2\), with the usual degree-three isogeny. Fix three independent sections \(S_i=(u_i(t),v_i(t))\) on the Fermat model. [Stewart and Top, §9, pp. 961 and 964–965](https://www.math.rug.nl/~top/StewartTop.pdf)

Fix a real transcendental number \(t_0>2\). Choose an integer \(b>0\), coprime to \(p\), within distance two of \(p^3/(t_0-1)\), and put \(a=b+p^3,\ t=a/b\). Then \(t\to t_0\), \(h(t)=3\log p+O(1)\), and \(v_p(t-1)=3\). Write

\[
      (a^6-b^6)(a^6-9b^6)=d h^3,\qquad d>0\text{ cube-free}.
\]

At every \(p>3\), the root \(1\) of \(f\) is simple and \(p\nmid b\), so \(v_p(d)=0,\ v_p(h)=1\). The isomorphism to \(F_d\) multiplies both affine coordinates by \(b^4/h\). For each section, the \((t-1)\)-orders of \(u_i,v_i\) are equal and nonpositive. Unequal orders would give \(3\mid\operatorname{ord}_{t=1} f\), and two positive orders would give an order at least three. Outside finitely many primes, the unit parts at \(1\) have unit specialization at \(a/b\). Thus the three specialized points on \(F_d\) have exact denominator depths \(1-3\operatorname{ord}_{t=1}u_i\ge1\), uniformly in \(p\).

They specialize independently for all sufficiently large \(p\), and their individual canonical heights are \(O(\log p)\). One direct verification uses the slope function of degree three on the fixed Fermat curve after scaling. For each fixed section \(S\), its slope height at \(t\) is \(\deg(u_S/v_S)h(t)+O_S(1)=3\widehat h(S_t)+O(1)\). The normalized height Gram matrix on our three generators converges by polarization. Its entries are rational and its quadratic form is positive on every nonzero integer vector, since a constant section slope on \(F_f\) would make \(f(t)\) a constant times a cube, contrary to the simple zero. It is therefore positive definite. This supplies injectivity and the height upper bound on the necessary subgroup. [Degree form and specialization calculation](polynomial-denominators.md) · [Silverman on heights in families](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf)

Use the box of integer coefficient vectors \(0\le j_i<J\). Its specialized points have height \(O(J^2\log p)\). A fixed positive proportion are in one prescribed open half-arc with both coordinates positive. In fact the angles of \(S_1(t)\), after the positive real scaling to the fixed curve, tend to the irrational angle of \(S_1(t_0)\). At a transcendental \(t_0\) no nonconstant section multiple can become the identity: that would give an algebraic zero or pole of a nonzero rational function. Each nontrivial Fourier character has box average bounded by the geometric-sum average in this one coordinate, tending to zero for any \(J\to\infty\). This proves the assertion by equidistribution.

Let \(e\) be the smallest depth of the three generators. The classes of their images under \(\phi\) at the quotient of the \(e\)-th formal subgroup by the next one give a nonzero linear functional on \(\mathbb F_p^3\). Thus at most \(J^2\lceil J/p\rceil\) box vectors have depth greater than \(e\). For \(p,J\to\infty\) this costs \(o(J^3)\), leaving \(\gg J^3\) positive points at exact depth \(e\). Each rational plane in coefficient space accounts for \(O(J^2)\) box vectors, which gives the assertion about triples.

Take \(J=\lfloor c_A(p^{1/A}/\log p)^{1/5}\rfloor\), and let \(m\) clear exactly these positive points. Their common exact valuation gives \(v_p(m)=e\). The bound \(\log d\ll\log p\) follows from the homogeneous polynomial above. The individual denominator height bound and \(\#T\le J^3\) now give \(H\ll J^5\log p\). Choose \(c_A>0\) sufficiently small to have \(H^A<p\). Finally \(p^{1/A}\ge H\) implies \(p^{1/A}/\log p\gg_A H/\log H\), since \(x/\log x\) increases for large \(x\). This proves the stated lower bound.

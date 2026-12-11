# Counting heights by early occurrences of prime powers

There is an **unconditional** class of positive points on the cubic twists with both of the following properties. It includes a density-one subset of every positive-rank twist, of any rank. At *every* integer \(n\), the number of its positive unordered representations is
\[
                   O\!\left(\frac{\log(2n)}
                             {\sqrt{\log(2+\log(2n))}}\right),         \tag{1}
\]
with an absolute constant independent of rank. This also bounds its distinct represented heights. No analytic conjecture enters either assertion.

To specify the class, write \(n=dm^3\) with \(d\) cube-free. Use \(H=3\widehat h_{F_d}\) and the reduced Fermat denominator \(q\). On a positive-rank twist let
\[
 B_d(p^a,h)=\#\bigl\{\{W,-W\}:0<H(W)\le h,\quad p^a\mid q(W)\bigr\}.
\]
This counts points of either coordinate sign on the entire rational group. Let \(T(h)=\max(1,\lceil\sqrt{\log(2+h)}\rceil)\). Include a positive \(P\) if for some \(p\equiv1\bmod3,\ p\nmid d\), and some exponent \(a=2^i,\ i\ge0\),
\[
                 p^a\mid q(P),\qquad B_d(p^a,H(P))\le T(H(P)).        \tag{2}
\]
Ties count in full. The label may have appeared several times before \(P\). Include all points on rank-zero twists, whose torsion is absolutely bounded.

In the shell \(Y\le H(P)<2Y\) of any *fixed* positive-rank twist of rank \(r\), all but a proportion
\[
                   O_d\!\left((\log Y)^{-1/2}+(\log Y)^{-1/r}\right) \tag{3}
\]
of the positive points satisfy (2) with \(p>Y^{r/2}\). Under rational \(abc\), the same conclusion holds with \(a=1\) and \(p\) occurring to exponent exactly one in \(q(P)\). The ambient prefix bound then concerns an ordinary prime. The proof below also permits any nondecreasing \(T(Y)\to\infty\) with \(T(Y)=o(\log Y)\), with exceptional proportion \(O_d(T(Y)/\log Y+T(Y)^{-2/r})\). Integral parts or ceilings in \(T\) do not affect these estimates.

For an example where the allowance for earlier occurrences matters, take \(d=114589\) and \(P=(719,1656)/35\). Both 5 and 7 occur at strictly smaller heights. Yet \(B_d(7,H(P))=2=T(H(P))\). The height bounds force every signed competitor to have denominator below 49. At multiples of 7 in that range the only primitive signed solutions up to interchange are \(P\) and \((3,340)/7\), as certified by the divisor-square test. The point therefore qualifies for (1) even though it has no ordinary primitive prime. [Integer example and height intervals](Which%20shorter%20points%20can%20cover%20a%20denominator.md#an-integer-which-needs-two-primes-simultaneously) · [Exact finite verification](../code/check_829_cm_annihilator.py)

## Why the bound at a single integer is uniform

For every positive representation at \(n\), one has \(q(P)\mid m\) and \(H(P)\le C\log(2n)\) for an absolute \(C\). At any fixed label \(p^a\), monotonicity of \(B_d\) bounds the *total* number of qualifying points of that height range by \(T(C\log(2n))\). Indeed, at the largest qualifying height all the preceding qualifiers are counted. The available label count is at most
\[
              \sum_{p^b\parallel m}(1+\lfloor\log_2 b\rfloor)
                  \ll \frac{\log(2n)}{\log(2+\log(2n))}.             \tag{4}
\]
For a direct bound let \(L=\log(2n)\) be large. Primes \(p\le\sqrt L\) contribute \(O(\sqrt L\log(2L))\). Above \(\sqrt L\) use \(1+\lfloor\log_2 b\rfloor\le b\) and \(\sum b\log p\le L\). This proves (4) and hence (1). With a general \(T\) the factor \(\sqrt{\log(2+L)}\) multiplying (4) becomes \(T(CL)\). [Uniform height comparison and denominator divisibility](geometry.md)

## Why most points meet the test

Fix the twist and an integral basis of its free rational group. Put \(U=T(Y)\) and \(Z=32Y/U^{2/r}\), so eventually \(1\le Z\le Y\). Say a denominator level is old if it occurs at some \(0<H(W)\le Z\). Give \(p^v\) weight \(\log p\) for each integer \(v\ge1\). The total weight of all old levels is
\[
                     \le\sum_{0<H(W)\le Z}\log q(W)\ll_d Z^{1+r/2}.
\]
Here and below either orientation may be used in upper bounds. This follows from lattice counting and \(\log q(W)\ll_d1+H(W)\). Let \(S\) consist of the primes at most \(Y^{r/2}\) and the prime divisors of \(3d\). Chebyshev's bound gives \(|S|\ll_d Y^{r/2}/\log Y\).

Cover the coefficient shell by \(O_d((Y/Z)^{r/2})\) boxes of side at most \(\sqrt Z\), so differences in a box have \(H\ll_d Z\). In each box the total weight of occurrences of old levels is \(O_d(Z^{1+r/2})\). For each occurring old level select one point in the box. Every further point at that level has a distinct nonzero difference from the selected point in the same denominator subgroup. Across all levels any one difference is charged at most \(\log q(W)\).

The corresponding total for *all* levels at primes in \(S\) is \(O_d(|S|Y+Z^{1+r/2})\) in one box. At each such prime take one point of maximal depth in the box. This one point's whole depth costs \(O_d(Y)\). At each of its levels charge the other occurrences to differences from that same point as before. Thus an arbitrarily large exponent at a small prime is covered by this bound. [Denominator subgroups and the two charging arguments](Higher-rank%20primitive%20primes%20under%20specialization.md#how-often-can-much-shorter-points-account-for-the-whole-denominator)

Suppose a positive point has no split prime outside \(S\) with a dyadic exponent level dividing its denominator that is absent up to height \(Z\). For a split \(p\notin S\), choose the largest power of two \(a\le v_p(q(P))\) if this valuation is positive. All levels through \(a\) are then old and account for at least half the weight at \(p\). At primes in \(S\) the full weight was already counted. The logarithm of the split part of the denominator is \(\gg_dY\) at each positive point, as the nonsplit part satisfies \(q_-^3\mid3(u+v)\) in its primitive numerators. Each such failure therefore consumes \(\gg_dY\) in the two box estimates. The number of failures is at most
\[
 O_d\!\left((Y/Z)^{r/2}(|S|+Z^{1+r/2}/Y)\right)
 \ll_d Y^{r/2}\left(U/\log Y+U^{-2/r}\right).
\]
The positive shell has \(\gg_dY^{r/2}\) points, by real equidistribution in a coefficient box inside the shell. [Real equidistribution](geometry.md#lower-bound-and-limitations) · [Split denominator weight](Products%20of%20denominators%20at%20one%20integer.md#the-logarithmic-weight-of-the-split-primes)

At every surviving level the subgroup has no nonzero vector of height \(\le Z\). Balls of radius \(\sqrt Z/2\) about its vectors are disjoint. The number of its vectors up to height \(2Y\), even with both signs and the origin included, is at most
\[
              \bigl(1+2\sqrt{2Y/Z}\bigr)^r
              = (1+\tfrac12 U^{1/r})^r\le U
\]
for large \(Y\) on this fixed twist. This proves the general bound and (3). Under \(abc\), the split good primes of exact exponent one contribute \(\gg_dY\) at every sufficiently high positive point. Run the same proof counting their first levels only. [Exponent-one prime weight](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

The density in (3) is taken in a height shell on a fixed twist. A chosen multiplier \(m\) can select a sparse subset of the shell. Controlling how many of the exceptional points have \(q(P)\mid m\), uniformly even as the twist varies, remains necessary for the full Erdős bound.

## A count depending only on the multiplier

There is a second choice of the allowable number of earlier occurrences. At each level \(p^{2^i}\) retain points through a given height only if their total unsigned count there is at most
\[
                         K(p)=\lceil\log\log(9p)\rceil .
\]
For every \(d\) of positive rank this defines a class before the multiplier has been specified. On each fixed twist this class still has density one in the positive height shells. In the preceding proof take \(U=\max(1,\lfloor\tfrac12\log\log(9Y)\rfloor)\). Since the resulting \(p>Y^{r/2}\), one has \(K(p)\ge U\) for all sufficiently large \(Y\). The previous \(O_d(U/\log Y+U^{-2/r})\) estimate applies.

Write \(m_+\) for the split part of \(m\) outside \(d\) and \(L=\log(3m_+)\). For this class, on every twist, the number of its representations at \(dm^3\) is at most
\[
             \sum_{p^b\parallel m_+}K(p)(1+\lfloor\log_2 b\rfloor)
               \ \ll\ 1+\frac{L\log\log(9+L)}{\log(2+L)}.             \tag{5}
\]
For \(p\le\sqrt L\), use \(O(\sqrt L)\) primes, \(K(p)\ll1+\log\log(9+L)\) and \(1+\log_2 b\ll\log(2+L)\). For \(p>\sqrt L\) and large \(L\), \(K(p)/\log p\ll\log\log(9+L)/\log(2+L)\) by eventual monotonicity of \(\log\log(9x)/\log x\) and \(\lceil u\rceil\le u+1\). Sum \(b\log p\le L\). Bounded \(m_+\) is covered by the constant. The sum is zero if \(m_+=1\) on positive-rank twists. Rank-zero contributions can be added with an absolute additive constant. Under \(abc\) only the first level is needed and the label count becomes \(\sum_{p\mid m_+}K(p)\).

One concrete sufficient condition for the full problem is now weaker than requiring a first occurrence. Suppose every positive point above \(C\log(2d)\) has some dyadic level \(p^a\mid q(P)\) at which the number of **distinct** unsigned heights up to \(H(P)\), including its own, is at most \(C(1+H(P))^A\), for fixed \(A,C\). The same label count (4) bounds all these distinct represented heights at one \(n\) by \(O((1+\log(2n))^{A+1})\). Combined with the small-height bound under Vojta and the existing \(O((\log(2n))^2)\) bound per exact height, this would prove the full logarithmic bound. The density theorem verifies a stronger local condition for almost every point on each fixed twist. [Small-height count](high-rank.md) · [Counting an exact height](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md)

## A positive proportion attain a genuine minimum

Fix a cube-free \(d\) of rank \(r>0\). For each good split prime \(p\) and \(a=1,2,4,8,\ldots\), assign \(p^a\) to the unordered **positive** point of smallest canonical height whose denominator it divides. Omit a level if it never occurs. Break ties by the primitive numerator pair in lexicographic order, with the smaller numerator first. Make the assignments on the whole twist, before choosing a multiplier. Let \(w(P)\) be the sum of \(a\log p\) over the levels assigned to \(P\). It is finite and \(w(P)\le 2\log q(P)\).

There are constants \(c_d,\kappa_d>0\) such that, for every sufficiently large \(Y\), at least \(c_dY^{r/2}\) distinct positive points of height at most \(Y\) each receive weight at least \(c_dY\) **from primes \(p>\kappa_dY^{r/2}\log Y\)**. In particular these points have height \(\gg_d Y\), and they form a positive lower proportion in height balls. The assertion also holds if both the assignments and the conclusion range over *all* signed points up to interchange. In that version the minimizers can have mixed-sign coordinates. Under rational \(abc\) both conclusions hold using just the level \(a=1\).

Here is the least-common-multiple argument. Use an integral lattice basis and a small coefficient cube of side \(\delta\sqrt Y\) centered at \(\sqrt Y\) times a fixed nonzero vector. Choose the center and then \(\delta>0\) so that the whole cube has \(Y/2\le H\le Y\) and is disjoint from its negative. For fixed sufficiently small \(\delta\), real equidistribution gives at least \(c_d\delta^rY^{r/2}\) positive points for large \(Y\), with \(c_d\) independent of \(\delta\). Each has split denominator weight \(\gg Y\) by (4) of the [split-weight calculation](Products%20of%20denominators%20at%20one%20integer.md#the-logarithmic-weight-of-the-split-primes). Denote this positive set by \(S\) and the split part by \(q_+\).

At each level \(p^i\) that occurs in \(S\), choose an anchor in \(S\) at that level. Subtracting the anchor injects the other occurrences at this level into the nonzero differences at that level. Consequently
\[
 \log\operatorname{lcm}_{P\in S}q_+(P)
 \ \ge\ \sum_{P\in S}\log q_+(P)
       -\sum_{D\in(S-S)\setminus\{O\}}\log q(D).
\]
The difference sum is \(O_d((1+\delta\sqrt Y)^r(1+\delta^2Y))\) by the coefficient box and the quadratic height upper bound. Take \(\delta\) small enough that this is less than half the first sum for large \(Y\). The log lcm is therefore at least \(c'_dY^{1+r/2}\). This is the split-prime version of the [translated-box estimate](cm-denominator-nets.md#the-sharp-denominator-cost-of-a-translated-net-in-any-rank).

Each prime contributes at most \(C_dY\) to this log lcm. Chebyshev's upper bound for \(\pi(x)\) therefore permits deletion of all \(p\le\kappa_dY^{r/2}\log Y\) and all \(p\mid 3d\), retaining at least half the mass if \(\kappa_d>0\) is sufficiently small. At each remaining prime of lcm exponent \(e\), keep just \(a=2^{\lfloor\log_2e\rfloor}\). This costs at most another factor two. The owner of this level has height at most \(Y\), whether the competition is positive or signed. There are \(O_d(Y^{r/2})\) possible owners. Each receives at most \(C_dY\), even after summing over all retained primes, since its denominator contains all of its assigned levels. A total \(\gg_d Y^{1+r/2}\) forces \(\gg_dY^{r/2}\) owners to receive \(\gg_dY\) each.

Under \(abc\), at each positive point the good split primes of exact exponent one already contribute \(\gg Y\). Use just those incidences in \(S\). At a prime \(p\) their excess over the first incidence still injects into differences divisible by \(p\). The log of the product of the distinct remaining primes satisfies the same lower bound. Now assign each ordinary prime to its first point, allowing competitors of every positive valuation. This proves the ordinary-prime assertion without requiring that the minimum itself have valuation one. [Exponent-one input](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

### The sharp count at one multiplier for these points

For every \(d,m\), in either assignment convention,
\[
          \sum_{P:\,q(P)\mid m}w(P)\ \le\ 2\log m_+ ,                 \tag{6}
\]
where \(m_+\) is the good split part for this twist. Indeed, each level has one owner, and \(\sum_{2^j\le e}2^j<2e\). Thus for any \(\tau>0\) the points with \(w(P)\ge\tau H(P)\) that represent a given integer have *total height* at most \(2\log m_+/\tau\). Every positive height witnessed by a minimum, even if all ties are retained, is one of the minima for the available levels. Their number is \(O(1+\log(2m_+)/\log(2+\log(2m_+)))\) by (4), uniformly in the rank. With ordinary primes the corresponding count is at most \(\omega(m_+)\).

On each fixed twist take \(\tau=\tau_d>0\) small enough for the positive-proportion theorem. A set of \(M\) distinct lattice points up to sign has total height \(\gg_d M^{1+2/r}\), by summing the inverse of the lattice ball bound. Hence at every \(m\) the positive points in this class number \(O_d((1+\log m_+)^{r/(r+2)})\). The exponent is attained for infinitely many multipliers. Clear all positive points of height at most \(Y\) by their lcm \(m(Y)\). Its log is \(O_d(Y^{1+r/2})\) by summing \(\log q(P)\), and the theorem supplies \(\gg_dY^{r/2}\) qualifying positive points. This sharp exponent refers to the positive assignment. Formula (6) also applies to signed assignments.

### How many different minimum heights occur?

For every fixed rank \(r\ge5\), the positive minimum owners with weight comparable to their height attain the sharp exponent \(r/(r+2)\) even for heights distinct modulo the logarithms of positive algebraic numbers. The argument uses a bound on the number of pairs with algebraically related exponentials of their heights. [Sharp count for distinct minimum heights](Real%20periods%20and%20distinct%20heights.md#many-heights-even-modulo-logarithms-of-algebraic-numbers)

For fixed \(d\), the first-occurrence points above realize at least
\[
 \gg_d
 \begin{cases}
  \sqrt Y & r=1,\\
  Y/\log(2Y) & r=2,\\
  Y & r\ge3
 \end{cases}                                                         \tag{7}
\]
distinct heights up to \(Y\). In rank two this gives infinitely many single integers with \(\gg_d\sqrt{\log n}/\log(2+\log n)\) distinct positive minimum heights, by using \(m(Y)\). The ordinary-prime version has the same bound under \(abc\).

To handle ties, write \(H(x)\) in lattice coordinates as a real positive definite quadratic form. In a rational basis of the finite \(\mathbb Q\)-span of its coefficients write \(H=\sum_i\eta_i Q_i\) with rational quadratic forms \(Q_i\). An equality of two values of \(H\) forces equality of every \(Q_i\) at the two vectors. Approximate \(\eta_i\) by rationals closely enough to retain positive definiteness, then clear denominators. This gives a fixed positive definite integral symmetric matrix \(A\) for which any tie in \(H\) is also a tie in \(x^\mathsf{T}Ax\).

Put \(T=\sqrt Y\). There are \(O_d(T^r)\) diagonal pairs. For another tied pair set \(u=x-y=g u_0\), with \(g>0\) and \(u_0\) primitive, and \(v=x+y\). Then \((Au_0)\cdot v=0\) and both vectors have size \(O_d(T)\). For \(h=\|u_0\|_\infty\) there are \(O_r(h^{r-1})\) choices of \(u_0\) and \(O_d(T/h)\) choices of \(g\). The gcd of the entries of \(Au_0\) divides \(|\det A|\) by the adjugate identity. Its primitive normal vector therefore has largest coordinate \(M\asymp_d h\). Reduce the equation for \(v\) modulo \(M\), omitting that coordinate. For \(r\ge2\) the other \(r-1\) coefficients give a surjection onto \(\mathbb Z/M\), so there are \(M^{r-2}\) allowed residue tuples. They give \(O_d(T^{r-1}/h)\) lifts in the box, as \(M=O_d(T)\) and the omitted coordinate is determined. Summing gives \(O_d(T^2\log(2T))\) tied pairs for \(r=2\), and \(O_d(T^{2r-2})\) for \(r\ge3\). Cauchy–Schwarz on the \(\gg_dT^r\) qualifying points proves (7). For \(r=1\), each unsigned nonzero lattice vector has a different height.

The lower proportion here is in a ball on a fixed twist, and (6) is pointwise in the multiplier. A multiplier can still clear points with arbitrarily small assigned weight. The proof does not bound their contribution to the unrestricted problem.

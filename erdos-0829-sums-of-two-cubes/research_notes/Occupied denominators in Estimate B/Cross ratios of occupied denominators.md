# Cross ratios of occupied denominators

Fix a positive-rank cube-free twist \(F_d:x^3+y^3=d\) with identity the infinity flex. Write \(W(P)\) for the reduced denominator, \(t(P)\in\mathbb R/\mathbb Z\) for the real period coordinate and \(I=(1/3,2/3)\) for its positive arc. Fix two nonzero rational increments \(A,B\), which may be equal. At starts \(P\) for which \(P,P+A,P+B,P+A+B\) are all positive, define
\[
 C(P;A,B)=\frac{V(P+A+B)V(P)}{V(P+A)V(P+B)},\qquad
 V(P)=W(P)^4/3^{\delta(P)} .
\]
Here \(\delta(P)\) indicates singular reduction of the isogeny image at three as in the exact height formula. **Each value of \(C\) occurs at at most two starts.** If two occur, they are \(P\) and \(-P-A-B\). Requiring all four vertices in one fixed half of \(I\) leaves at most one start per value.

The identical multiplicity bound holds for the ordinary cross ratio formed from \(W\), with no correction at three, for **every prescribed positive rational ratio**. Indeed \(f\) oscillates by only \(D=\log(27/16)/12\) on \(I\). The mixed second differences of \(f\) therefore have total range at most \(4D<(\log3)/4\). For two starts with equal ordinary cross ratios, the difference of these mixed second differences must be an integer multiple of \((\log3)/4\) by the height identity below. It vanishes, so the corrected cross ratios agree as well.

## Why the cross ratio determines the center

On the positive arc use real lifts of all four periods in \(I\). The increments lift uniquely to \(a,b\in(-1/3,1/3)\), common to all eligible starts: two differences in this interval cannot differ by a nonzero integer. The eligible starting periods thus form an interval, their four lifts being \(t,t+a,t+b,t+a+b\). Put \(c=t+(a+b)/2\). Under reflection \(P\mapsto-P-A-B\) the center becomes \(1-c\).

Write \(h(P)=3\widehat h(P)\). The finite local calculation and the fixed-curve scaling give
\[
 \tfrac14\log V(P)=h(P)-(\log d)/3-f(t(P))
\]
for a smooth \(f\) symmetric about \(1/2\) on \(I\). Along the real uniformizing line the sigma expression for \(f\) is \(-\log|\sigma(\Omega t)|\) plus a quadratic and a constant, with \(\Omega>0\) the real period of the scaled curve. Thus \(f''(t)=\Omega^2\wp(\Omega t)+\text{constant}\). The invariant \(g_2\) is zero, so \(f^{(4)}(t)=6\Omega^4\wp(\Omega t)^2\ge0\), positive away from isolated points. In particular \(f''\) is strictly convex. [Exact height formula and normalization](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval) · [Weierstrass differential equations](https://dlmf.nist.gov/23.3) · [Logarithmic derivatives of sigma](https://dlmf.nist.gov/23.2)

The mixed second difference of \(h\) is the constant \(2\langle A,B\rangle_h\). The mixed second difference of \(f\), divided by \(ab\), is
\[
      \int_0^1\int_0^1 f''(c+(s-1/2)a+(u-1/2)b)\,ds\,du .
\]
The rectangle stays in \(I\) by convexity. The integral is strictly convex in \(c\) and symmetric under \(c\mapsto1-c\); it increases strictly with \(|c-1/2|\). Neither increment has zero period. Thus equality of two corrected cross ratios forces equal or reflected centers, proving the assertion. Equivalently the signed fourth difference of \(\log V\) on every positive affine four-cube with nonzero increments has sign opposite the product of the four lifted increments.

## Removing the correction at three on multiplicative parallelograms

For **every** prime \(p\), suppose the raw denominators at the four vertices satisfy
\[
 v_p W(P)+v_p W(P+A+B)=v_p W(P+A)+v_p W(P+B).
\]
Then the multisets of the two valuations on the two sides are identical. To see this, inspect successively the subgroup tests \(p^e\mid W\). At no level can exactly three vertices pass, since then the parallelogram identity puts the fourth in the subgroup as well. While both diagonals have equal counts their contribution to the difference of valuation sums is zero. When the counts first become unequal, all currently passing vertices must belong to just one diagonal. Later levels can only remove vertices, so the imbalance cannot cancel. Equality of the sums forces equality at every level. This also works for repeated vertices.

For \(3\mid d\) or \(d\not\equiv\pm2\bmod9\), \(\delta=0\) on the twist. For \(d\equiv\pm2\bmod9\), \(\delta(P)=\mathbf1_{3\nmid W(P)}\). Indeed in primitive coordinates with \(3\nmid W\), the congruence \(a^3+b^3=dW^3\equiv\pm2\bmod9\) requires both units with the same residue modulo three. Conversely these are exactly the singular inputs. Consequently a raw multiplicative parallelogram \(W(P)W(P+A+B)=W(P+A)W(P+B)\) always has corrected cross ratio one. For fixed \(A,B\) it occurs at most once on one half of \(I\), even when the common denominator ratios of its edges are allowed to vary.

In particular there is no affine three-cube of positive points on one half of \(I\), with three nonzero rational increments, whose denominators multiply independently along the three directions. Its two opposite faces would give two distinct starts with the same cross ratio. On the full arc two such faces would have to be reflections, so opposite cube vertices would have identical denominators. Eight distinct denominators rule this out on the full arc too. Even a four-term rational arithmetic progression cannot give four distinct denominators in geometric progression: its two consecutive three-term faces with \(A=B\) would be reflections, forcing equal middle denominators.

More explicitly, when the four denominators divide \(m\), put
\[
       l_{A,B}=m/\operatorname{lcm}(\gcd(m,W(A)),\gcd(m,W(B))).
\]
If \(A\) or \(B\) belongs to a level subgroup then membership of the four vertices is invariant in that direction, so the level contributes zero to the cross ratio. Each remaining level contributes at most two to the absolute valuation. Consequently the numerator and denominator in lowest terms both divide \(l_{A,B}^2\). In one half of \(I\) the total number of eligible starts for these fixed increments is at most \(\prod_{p\mid l_{A,B}}(4v_p(l_{A,B})+1)\). In particular two directions whose denominators together cover \(m\) permit at most one occupied parallelogram on that half, uniformly in rational rank.

The real phases give a second bound \(5(1+C|ab|\,l_{A,B}^4)\) on the same number of starts. For each of the five possible mixed differences of \(\delta\), the log cross ratios lie in an interval of length \(O(|ab|)\), by the integral formula and boundedness of \(f''\) on the closed positive arc. Two distinct log ratios are separated by at least \(\log(1+l_{A,B}^{-4})\), since their quotient in lowest terms has numerator and denominator at most \(l_{A,B}^4\). If \(|ab|l_{A,B}^4\) is sufficiently small, there is at most one start per correction value. For example in the no-transfer branch, polynomial-height directions killed by the nearest character have phases \(H^{-\omega(1)}\). If both directions are of this kind and \(l_{A,B}\le H^{O(1)}\), they support at most five such starts for large \(H\). [Global phase-error bound](Dual%20distances%20and%20positive%20denominator%20lifts.md#the-least-positive-height-and-a-distance-in-the-dual-lattice)

## A counting inequality in arbitrary rank

Choose one witness per occupied denominator \(q\mid m\), orienting it by rational negation into \(1/3<t<1/2\). Negation swaps the positive coordinates. The midpoint has order two and is absent on the positive-rank twists. Call the resulting set \(S\) and put \(M=|S|\). For \(M\ge2\) count the distinct differences and joint differences by
\[
 D_1=|\{P-Q:P,Q\in S\}|,\qquad
 D_2=|\{(P-Q,W(P)/W(Q)):P,Q\in S\}|.
\]
The following inequalities are uniform in the twist, rank and choice of witnesses:
\[
   \frac{M^2(M-1)^2}{D_2-1}
         \le M(M-1)+(D_1-1)^2,\qquad
   M\ll (D_2/M)(D_1/M)^2 .                                           \tag{1}
\]
For fixed \(A\ne O\) and ratio \(u\), let \(n_{A,u}\) count starts with \(P,P+A\in S\) and \(W(P+A)/W(P)=u\). Two distinct starts differing by \(B\ne O\) give a raw multiplicative parallelogram. For fixed ordered \(A,B\) the preceding uniqueness allows at most one first start across **all** ratio buckets. Thus \(\sum n_{A,u}(n_{A,u}-1)\le(D_1-1)^2\). Since \(\sum n_{A,u}=M(M-1)\), Cauchy–Schwarz gives (1). The second inequality uses \(D_1\ge M\).

In particular the joint difference set has at least \(cM^{4/3}\) elements. A polynomial bound on its expansion factor \(D_2/M\) in \(H=\max(3,\log(2dm^3))\) suffices for Estimate B; the weaker product criterion in (1) also suffices. This controls affine configurations of rational witnesses rather than hypothetical local divisor lists. A general upper bound for either expansion criterion remains unavailable.

There is a range in which the expansion test can be applied directly to finite reductions. Set \(\rho:\Gamma\to\Gamma/K_m\), where \(K_m\) tests divisibility by \(m\), and let \(S\) lie in any height-norm ball of radius \(R\) with \(4R<\lambda_1(K_m)\). Then both \(D_1,D_2\) in (1) are unchanged upon replacing every rational difference by its finite reduction. Indeed a collision of two difference classes gives a four-term relation in \(K_m\) of length at most \(4R\), since the center of the ball cancels. The relation is zero. In particular any cube of finite residues lifted by witnesses in that ball is a genuine affine cube: its face relations lift and successive edge increments consequently agree. Thus a local cube with eight distinct independently multiplying denominator labels cannot be simultaneously occupied in that ball. One may take \(\lambda_1(K_m)^2\ge(\log d)/3+\log m-(\log3)/4\) from the all-sign height bound. This supplies an explicit finite test on the small-denominator range or within any sufficiently small ball of a cover.

**Arithmetic check.** Using the project's exact isogeny and rational group law, take the coefficient box \([-7,7]^2\) on \(d=1729\) with generators \((1,12),(9,10)\), and \([-25,25]\) on \(d=91,9\) with generators \((3,4)\), \((1,2)\), respectively. Run over all ordered nonzero increments with each coefficient in \([-4,4]\). Among rectangles with all four vertices positive and in the box the counts are \(19\,048,80,8\). The corresponding numbers of repeated raw cross ratios at fixed increments are \(9\,432,36,4\); every repeated start is the predicted reflection. On the half selected by \(0<Y<d/2\) on the isogenous curve there are no repetitions. [Rational group-law routines](../../code/check_829_denominator_subgroups.py)

## Ordinary denominator ratios and elliptic differences

Keep one half-arc witness per occupied denominator, put \(\mathcal Q=W(S)\), and let
\[
 K_-=\frac{|S-S|}{M},\qquad K_\times=\frac{|\mathcal Q/\mathcal Q|}{M}.
\]
Then, with an absolute constant,
\[
                        M\ll K_-^5K_\times^4 .                 \tag{2}
\]
In particular at least one of the two ordinary sets has size \(\gg M^{10/9}\). Thus polynomial bounds in \(\log(2dm^3)\) for both expansion factors suffice. The earlier bound (1) uses the ratio and the elliptic difference **paired on the same edge**. A joint set of pairs can be large even with both marginals small, so that bound alone does not give (2).

For \(M\ge2\), some nonzero \(A\) occurs as a difference at least \(M(M-1)/(|S-S|-1)\) times. Retain starts \(P\) with \(P,P+A\in S\) in one class of \(\Delta=\delta(P+A)-\delta(P)\). Their number \(n\gg M/K_-\), since there are only three classes. The increment has a fixed real lift \(a\in(-1/6,1/6)\). On \(J=(1/3,1/2)\cap((1/3,1/2)-a)\) set
\[
 g(t)=f(t+a)-f(t)-h(A)-(\log3)\Delta/4,\qquad
 L(P)=2\langle A,P\rangle_h,\quad u(P)=W(P+A)/W(P).
\]
The exact height formula gives \(g(t(P))=L(P)-\log u(P)\). The symmetric strictly convex function \(f''\) is strictly decreasing on the left half. Hence \(g''=f''(t+a)-f''(t)\) has constant strict sign on \(J\).

Use the graphs \(y=g(x+t(Q))-L(Q)+\log b\) on \(x+t(Q)\in J\), for \(Q\in S,\ b\in\mathcal Q/\mathcal Q\). Distinct horizontal shifts meet at most once because their difference has a derivative of constant strict sign. With the same shift the graphs are disjoint. Every triple consisting of a retained start \(P\), a point \(Q\in S\) and a denominator \(v\in\mathcal Q\) gives an incidence. Choose the curve with \(b=v/W(P)\) and its point
\[
          (t(P)-t(Q),\,L(P-Q)+\log(v/W(P+A))).
\]
The curve and abscissa recover \(Q,b,P\), then \(v\), so these are \(nM^2\) distinct incidences. The abscissa is the unique lift of the rational difference in \((-1/6,1/6)\). The cloud therefore has at most \(K_-K_\times M^2\) points and there are \(K_\times M^2\) curves. The crossing-number incidence inequality gives
\[
 M^3/K_-\ll K_-^{2/3}K_\times^{4/3}M^{8/3}+(K_-+1)K_\times M^2 .
\]
For the first term take cubes after cancellation. If the second dominates, \(M\ll K_-^2K_\times\), which also implies (2). The same proof works on any subset with distinct denominators. [Székely, crossing-number proof of the incidence inequality](https://www.cs.tau.ac.il/~michas/szekely.pdf)

## Three pairs with a common sum give a two-term unit equation

Fix three distinct unordered pairs of rational offsets \(\{U_i,V_i\}\), \(i=0,1,2\), with \(U_i+V_i=D\) independent of \(i\). Repeated endpoints within one pair are allowed. Count starts \(P\) for which all six points \(P+U_i,P+V_i\) belong to \(S\). Put \(j=\operatorname{rank}_{\mathbb Z}\langle q/q':q,q'\in\mathcal Q\rangle\). The number of starts for this fixed shape is at most \(2^{16j+33}\), with no dependence on the twist, rational rank, or prime exponents.

On \(E'_d:Y^2-dY=X^3\), take a projective line \(L_i\) through \(-\phi(U_i),-\phi(V_i)\), using the tangent at a double endpoint. Its third point is \(\phi(D)\), with multiplicity. The lines are distinct: after deleting one copy of the common third point their intersection divisors are the distinct pairs, by injectivity of \(\phi\) on rational points. Thus \(F_i=L_i/L_0\) for \(i=1,2\) are degree-two rational functions and satisfy \(\alpha F_1+\beta F_2=1\) for some nonzero rational constants. The identity just expresses three lines through a point in a two-dimensional space of linear forms. After cancelling the common point the identity holds as rational functions, including at any removable singularities.

For an eligible start define \(R_i(P)=V(P+U_i)V(P+V_i)/(V(P+U_0)V(P+V_0))\), using the corrected denominator \(V\) from the opening formula. If \(P_0\) is one such start, the exact identity is
\[
        \left(\frac{F_i(\phi P)}{F_i(\phi P_0)}\right)^4
                          =\frac{R_i(P)}{R_i(P_0)}.                \tag{3}
\]
All these function values are finite and nonzero. At each finite prime the divisor of \(F_i\) and the translation rule give the two-pair difference of local heights as \(-\log|F_i(\phi P)|_p\) plus a constant independent of \(P\). The local heights equal \(v_p(W)\log p\), with \(-\delta\log3/4\) added at three. Subtract the equation at \(P_0\). Both sides of (3) are positive rationals with identical valuations at every prime, proving equality. [Local heights on this model and the principal-divisor rule](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

The right side of (3) lies in the multiplicative group generated by 3 and denominator ratios, of rank at most \(j+1\). Taking fourth roots does not change rank. Hence the pairs \((\alpha F_1(\phi P),\beta F_2(\phi P))\) lie in a group of rank at most \(2j+3\), including the pair of constants from the base point. The unit equation bounds their number by \(2^{8(2j+4)}\). The first function alone has fibers of degree two. This proves the stated bound for starts. [Beukers and Schlickewei, Theorem 1.1](https://bibliotekanauki.pl/articles/1390978.pdf)

There is a version depending only on primes that distinguish the three pairs. Write \(K_{p^e}\) for the subgroup testing \(p^e\mid W\). For \(p^e\parallel m\), discard \(p\) if the three unordered pairs of offsets have identical multisets in the quotient by \(K_{p^e}\). At every lower level the three pairs then have the same counts after translation into the level subgroup. Thus their denominator valuation sums agree at \(p\) for every start. If \(s\) primes remain one may replace \(j\) in the bound by \(\min(j,s)\), keeping 3 as the possible extra generator. In particular the size of a distinguishing prime power has no effect on this bound.

To count shapes let \(K_+=|S+S|/M\). For each \(T\in S+S\) write \(r_T=\#\{(P,Q)\in S^2:P+Q=T\}\). Then
\[
                             M\ll 2^{16j+33}K_-^3 K_+^2.          \tag{4}
\]
If \(M/K_+<16\) this is immediate. Otherwise sums with \(r_T\ge M/(2K_+)\ge8\) carry at least \(M^2/2\) ordered pairs. For each such sum the number of ordered triples of oriented pairs with distinct underlying unordered pairs is at least \(r_T(r_T-2)(r_T-4)\gg r_T^3\). Summing gives \(\gg M^4/K_+^2\) triples. Translate each triple by minus its first endpoint. Its offsets take the form \((0,D),(B,D-B),(C,D-C)\), where \(B,C,D\in S-S\). There are at most \(|S-S|^3\) shapes. The bound for their starts proves (4). Replacing \(j\) by any uniform upper bound for the smaller prime count on these shapes works as well. Consequently polynomial elliptic sum and difference expansion and \(j=O(\log\log(3dm^3))\) suffice for Estimate B, even if the ordinary ratio set has large expansion.

For an exact arithmetic check use the pairs \((O,O),(iG,-iG),(2iG,-2iG)\) with \(1\le i\le5\). Their functions on \(E'_d\) are \(x-x(\phi(iG))\) and \(x-x(\phi(2iG))\). On \(d=9,65,91,1729\), with \(G=(1,2),(1,4),(3,4),(1,12)\) respectively, take starts \(kG\) with \(-40\le k\le40\) and omit infinite vertices. In all 380 cases per twist, both \(F_j(\phi P)^4/R_j(P)\) were constant as the start varied at fixed \(i\), in exact rational arithmetic. Of these, respectively 0, 0, 4 and 12 had all vertices positive. At \(d=65\), omitting the correction at three changed the pair of invariants from the reference pair at 114 of the 380 starts.

## A rank bound for a complete grid of occupied points

Suppose every sum in a grid \(X+Y\) of rational points is positive on \(F_d\) and has denominator dividing \(m\). The elements within \(X\), and within \(Y\), are distinct. Put \(r_X=\dim_{\mathbb Q}\langle X-X\rangle_{\mathbb Q}\) in the rational Mordell–Weil space. With an absolute constant,
\[
       \min(|X|,|Y|-2)\ \le\ r_X+O\!\left(1+\sum_{p^e\parallel m}p^e\right). \tag{5}
\]
In particular a proper affine cube of \(2^k\) such points, in any rank, satisfies
\[
                         2^k\ll \left(1+\sum_{p^e\parallel m}p^e\right)^2. \tag{6}
\]
For \(H=\log(2dm^3)\) and \(p^e\le H^A\) for every exact prime power of \(m\), this gives \(2^k\ll H^{2A+2}\) for \(H\ge2\). Denominators at different vertices may be arbitrary divisors of \(m\), including repeats.

**Rank from the real place.** Set \(C_{ij}=\frac14\log V(X_i+Y_j)\) and let \(R\) be its real matrix rank. We claim
\[
                 R+r_X+1\ \ge\ \min(|X|,|Y|-2).
\]
If \(|X|>R+r_X+1\), choose \(R+r_X+2\) rows. There are nonzero real coefficients \(c_i\) supported on these rows which annihilate the corresponding row combination of \(C\), sum to zero, and satisfy \(\sum c_i(X_i-X_1)=0\) in the real height space. These conditions impose at most \(R+1+r_X\) linear constraints. Consequently \(\sum c_i h(X_i+Y_j)\) is independent of \(j\), by quadraticity. By the exact height identity the function \(G(t)=\sum c_i f(t+u_i)\) assumes a common value at every column, where \(u_i\) is the period offset from \(X_1\) and the column parameter is the lift of \(t(X_1+Y_j)\). The positive-arc lifts all lie in one interval: \(u_i\in(-1/3,1/3)\) is determined using any column, and the allowed parameters form \(\bigcap_i(I-u_i)\), including \(I\) itself by retaining the reference offset. The column parameters are distinct there.

Let \(s\) be the number of nonzero coefficients. The sigma formula shows that \(G'\) extends on the complex uniformizing line to a sum of shifted Weierstrass zeta functions and a constant. The terms linear in \(t\) and the additive quasi-periods cancel by \(\sum c_i=0\). Thus \(G'\) is elliptic with exactly \(s\) simple poles at the distinct shifted origins, with nonzero residues. It has exactly \(s\) zeros counted over the complex elliptic curve. Rolle's theorem gives \(|Y|-1\le s\le R+r_X+2\), proving the claim. This step works for arbitrary real row relations. [Sigma and zeta identities](https://dlmf.nist.gov/23.2)

**Rank from finite primes.** For each \(p^a\mid m\), \(a\ge1\), the indicator matrix of \(X_i+Y_j\in K_{p^a}\) is a sum of rank-one matrices, one for each common class of \(X\) and \(-Y\) in the quotient by \(K_{p^a}\). Sum the indicator matrices with weights \(\log p\). On the grid this gives exactly \(\log W\). The correction \(-(\log3)\delta/4\) adds at most a constant matrix and a multiple of the first level at three, by the formula for \(\delta\) above. Hence one can use the **sum of numbers of matched residue classes** over the levels, plus one, in place of the upper bound for \(R\).

At the first level the quotient on the rational image in \(E'_d(\mathbb Q_p)\) has size \(O(p)\). At good reduction this follows by counting affine solutions and the origin. At \(p\mid d\) all image points have smooth reduction, as in the local height calculation. At \(3\nmid d\) with bad reduction at three, a singular image doubles into the first formal subgroup (including the order-two case). Its possible classes therefore lie in the 2-torsion of the local quotient, of size at most four: multiplication by two is an automorphism on the formal subgroup at three, so each such class lifts to a local 2-torsion point. The smooth classes still number \(O(p)\). Each further formal level has index at most \(p\) in the preceding one, by its parameter modulo the next power of \(p\). This bounds a level index by \(O(p^a)\) with an absolute constant. Summing the geometric series at each prime proves (5). [Denominator and reduction calculations](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

For (6) divide the cube directions into two parts of sizes \(\lfloor k/2\rfloor,\lceil k/2\rceil\) to obtain the grid, absorbing its translate into one side. Properness gives the full powers of two for the side lengths and \(r_X\le\lfloor k/2\rfloor\). Absorb the linear term into the exponential for large \(k\). The statement for smooth prime powers follows from \(\omega(m)\le H/\log2\). This argument bounds entire cubes of actual points or residue cubes whose additive relations lift as above. An arbitrary occupied set need not contain a comparably large cube.

### Removing large prime powers using their nested residue classes

For **any** subset \(\mathcal T\) of \(t\) exceptional prime factors of \(m\),
\[
       4^{-t}\min(|X|,|Y|)
          \ll 1+r_X+\sum_{\substack{p^e\parallel m\\p\notin\mathcal T}}p^e . \tag{7}
\]
In particular proper occupied cubes satisfy the polylogarithmic bound if all but \(O(\log H)\) exact prime powers are at most \(H^{O(1)}\), irrespective of the exponents on the exceptional primes. For **arbitrary** \(m\), their sizes satisfy \(2^k\le\exp(O(\sqrt H))\).

To discard a prime \(p^e\parallel m\), take the combined list of row points \(X_i\) and negated column points \(-Y_j\), retaining separate tokens for multiplicities. Order the tokens so that every coset of each \(K_{p^a}\), \(1\le a\le e\), forms an interval among the tokens it contains. Such an order follows by ordering the children in the nested coset tree. Choose a token \(z\) between the two sample medians, allowing equality with one median. Retain at least half the rows on one side of \(z\) and half the columns on the opposite side, including endpoints. Let \(d_p(u,v)\) be the greatest common level at most \(e\), with level zero automatic. The interval property gives \(d_p(x,y)=\min(d_p(x,z),d_p(z,y))\) on the retained pairs. Compare the medians of the two lists of depths to \(z\). In the list with smaller median retain its lower half, and in the other its upper half. The minimum now depends only on the token on the first side. This leaves at least one quarter of each original side, and the contribution of \(p\) to \(\log W\) on every remaining grid entry is this minimum times \(\log p\). The possible correction at three is likewise a function of that one token when three is discarded.

Repeat for the \(t\) exceptional primes, keeping the previous one-variable properties upon restriction. The sum of all discarded contributions is a row function plus a column function, of matrix rank at most two. The finite-prime bound for the remaining levels and the unchanged real-place argument prove (7). With a split cube this gives \(2^{\lfloor k/2\rfloor}\ll 4^t(1+k+\sum_{p\notin\mathcal T}p^{v_p(m)})\). Taking logarithms absorbs \(\log(1+k)\) for sufficiently large \(k\). For the unrestricted bound discard every exact prime power larger than \(\exp(\sqrt H)\). There are at most \(\sqrt H\) such primes since their logarithms sum to at most \(\log m\le H\). The retained sum is \(O(H\exp(\sqrt H))\). This proves \(k=O(\sqrt H)\).

Both growth bounds extend to any complete proper generalized arithmetic progression of positive points with denominators dividing \(m\). In each coefficient interval of length \(n_i\ge2\), the first \(2^{\lfloor\log_2 n_i\rfloor}\) choices are independent binary digits with directions given by powers of two times that interval's step. Properness persists on restriction. Since \(\lfloor\log_2 n_i\rfloor\ge\frac12\log_2 n_i\), the resulting cube has at least the square root of the size of the progression. The proof needs occupancy of all its vertices. Containment of a sparse witness set in a progression does not supply that hypothesis.

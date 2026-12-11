# Heights above the local order cutoffs

The rank-eleven construction below now gives exponent \(11/13\) for heights distinct even modulo logarithms of positive algebraic numbers. The new argument bounds how often two points in the box can have heights in the same class. [Improved exponent and cutoff comparison](Real%20periods%20and%20distinct%20heights.md#many-heights-even-modulo-logarithms-of-algebraic-numbers)

Write \(n=dm^3\), where \(d>0\) is cube-free. A positive point \(P=(u/q,v/q)\) of \(F_d:x^3+y^3=d\), written in lowest terms, gives a representation of \(n\) exactly when \(q=q(P)\) divides \(m\). Use \(H(P)=\widehat h(\phi P)\), where \(\phi(x,y)=(-xy,x^3)\) on \(E'_d:y^2-dy=x^3\). Set \(t=\log(2d)\), \(b=(\log d)/3\). All nonzero points in positive rank have \(H(P)\gg t\). Every signed point satisfies \(\log q(P)\le H(P)-b+O(1)\), with equality up to \(O(1)\) for a positive point. Each condition \(p^e\mid q(P)\), together with the origin, defines a subgroup. The constants here are absolute. [Height and denominator facts](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

Two unconditional conclusions concern the high points at one integer. A separate [multiplication-table argument](Multiplication%20tables%20and%20a%20single%20denominator%20test.md) gives a single private denominator level on every sufficiently high point of an independent translate against a growing transverse strip.

* On **any** translate \(T+\mathbb ZG\) in **any** rational rank, the number of positive represented points is
  \[
                 O\!\left(\left(1+\frac{\log m}{H(G)}\right)^{1/3}\right).
  \]
  This holds for every nontorsion step \(G\), every rational translate and every choice of occupied indices. The constant is absolute. The cube-root exponent is attained on translates consisting entirely of indivisible points on different rational lines through the origin.
* On the explicit rank-eleven twist of Elkies and Rogers, infinitely many \(n\) have \(\gg(\log n)^{7/9}\) **distinct** heights of positive, globally indivisible points. Every selected height exceeds the pair-reduction cutoff by a factor \(\gg(\log n)^{8/117}\). The triple-reduction cutoff is bounded on this twist for *all* multipliers. These statements use all rational reduction classes in computing the cutoffs. [Elkies and Rogers, pp. 7 and 10](https://arxiv.org/pdf/math/0403116#page=7) · [Definitions of the two cutoffs](Counting%20heights%20by%20coincidences%20of%20three%20reductions.md)

## The bound for an arbitrary translate

Put \(g=H(G)\) and \(s=\lceil(1+\log(m)/g)^{1/3}\rceil\). For any finite set \(A\) of positive represented points in a block of \(s\) consecutive indices,
\[
 \sum_{P\in A}\log q(P)
    \le \log m+\sum_{0<|i|<s}\log q([i]G)
    \ll \log m+gs^3\ll gs^3.                                      \tag{1}
\]
At each level \(p^e\mid m\) that occurs, choose one member of \(A\) at the level. Subtract it from the other members there. The resulting differences are distinct, nonzero and still at that level. Summing charges any difference \(iG\) at most \(\log q(iG)\). The bound then follows from the signed height inequality and \(H(iG)=i^2g\).

Complete the square in the height pairing to write
\[
                      H(T+jG)=B+g(j+a)^2,\qquad B\ge0.
\]
For \(Y\ge Cgs^2\), all points of height in \([Y,2Y)\) have \(\log q(P)\ge Y/2\), with an absolute \(C\) because \(t\ll g\). Their indices belong to an interval of length at most \(2\sqrt{2Y/g}\). Cover it with \(O(\sqrt{Y/g}/s)\) blocks. Equation (1) gives
\[
   \#\{P\in T+\mathbb ZG:q(P)\mid m,\ P\text{ positive},\ Y\le H(P)<2Y\}
                          \ll s^2\sqrt{g/Y}.                          \tag{2}
\]
Summing in dyadic shells above \(Y\) has the same bound. Below \(Cgs^2\) the interval contains \(O(s)\) integers. In particular the bound for the whole line and the following refinement have absolute constants:
\[
   \#\{P\in T+\mathbb ZG:q(P)\mid m,\ P\text{ positive},\ H(P)\ge Y\}
             \ll \frac{s}{\sqrt{1+\max(Y,B)/(gs^2)}}.                \tag{3}
\]
The distance of the affine line from the origin, \(\sqrt B\), can therefore strengthen the estimate. For a translate far from the origin one can also certify a private prime-power level at an individual point. If its height is \(h\), the other points on the same translate of height at most \(h\) have index differences \(0<|i|\le 2\sqrt{(h-B)/g}\). All levels they share with the point have total weight at most
\[
    \sum_{0<|i|\le2\sqrt{(h-B)/g}}\log q(iG)
                 \ll g\,\big\lfloor2\sqrt{(h-B)/g}\big\rfloor^3 .
\]
Thus whenever this last sum is less than \(\log q(P)\), some level of \(P\) occurs at no other index up to that height on the translate, including competitors of either sign. A prime can have occurred before at a smaller exponent.

For sharpness fix any twist of rank at least two and choose \(T,G\) as the first two members of a basis of the full rational group. Each \(T+jG\) is indivisible and different indices give different rational lines through the origin. A positive proportion of \(J\le j<2J\) give positive points, by irrational rotation on the connected real elliptic group. Their heights are \(\asymp_{T,G}J^2\), strictly increasing for large \(J\) by the displayed quadratic. Their least common denominator \(m_J\) has \(\log m_J\ll_{T,G}J^3\) by summing the positive denominator logs. Equation (3) gives the reverse bound. This supplies \(\asymp_{T,G}(\log n_J)^{1/3}\) distinct heights on a single translated line, where \(n_J=dm_J^3\). [Real group and positive arc](geometry.md#lower-bound-and-limitations)

## Repeated denominator weight on an independent translate

Now assume \(T,G\) independent. Write \(\Delta=\sqrt{gB}\) for the covolume of \(M=\mathbb ZT+\mathbb ZG\) in its real plane with norm \(\sqrt H\). Let \(I\) be any set of integer indices of diameter \(D\ge1\), and write \(q_j=q(T+jG)\). Even for signed points, with an **absolute** implied constant,
\[
   0\le \sum_{j\in I}\log q_j-\log\operatorname{lcm}_{j\in I}q_j
                              \ll \Delta D^2.                          \tag{4}
\]
At every level that occurs, the reduction \(T=-jG\) makes the image of \(M\) cyclic, generated by \(G\). Denote its order by \(k\). The indices at this level form exactly one residue class modulo \(k\). If it has \(N\) hits in \(I\), then \(N-1\le D/k\), and a repeated level has \(k\le D\). The total weight, over all levels with image order at most \(K\), is at most \(C\Delta K^2\).

For the last assertion take a reduced basis of \(M\) of lengths \(v_1\le v_2\), with \(v_1v_2\asymp\Delta\). If \(K\le v_2/v_1\), the first \(\lfloor K\rfloor+1\) multiples starting at zero of the short basis vector suffice for the pigeonhole argument. The sum of their nonzero difference heights, counting each difference only once, is \(O(v_1^2K^3)=O(\Delta K^2)\). Otherwise take a rectangular box with side counts \(\lfloor R/v_i\rfloor+1\), \(R=\sqrt{Kv_1v_2}\). It has more than \(K\) points, \(O(K)\) differences, and every difference has height \(O(\Delta K)\). At every level with image order at most \(K\) some difference reduces to zero, and its log denominator is \(O(H)\). This proof works at every rational prime with absolute constants. Summing the bound in dyadic order ranges gives \(\sum_{k\le D}(\log p)/k\ll\Delta D\), with one summand per level. Multiplication by \(D\) proves (4). The total weight of all incidences at repeated levels is at most twice the left side of (4), since \(N\le2(N-1)\) when \(N\ge2\).

It follows that on a fixed independent translate, **all but \(O_{T,G,\eta}(1)\) positive indices in each dyadic interval \(J\le |j|<2J\)** have at least \((1-\eta)\log q_j\) of their denominator weight at levels private against every other point of equal or smaller height on that translate. Indeed all competitors have \(|i|\le 2J+O_{T,G}(1)\), and each failure costs \(\gg_{T,G}\eta J^2\) in repeated incidences. The implied bound is \(O(1+\Delta/(\eta g))\) once \(J\) is sufficiently large for this fixed line. Thus the exceptional set through \(J\) has size \(O_{T,G,\eta}(\log(2J))\). This concerns prime-power levels. At a prime that divides two denominators, its higher levels can still be private.

There is a wider version even before using any conjecture. Consider competitors \(aT+bG\) of height at most \(H(T+jG)\) with \(|a|\le K\), \(K\ge1\). At a shared level its order \(k\) divides \(b-aj\). If this determinant vanishes, the competitor is a multiple of the target and equal or smaller nonzero height forces its sign pair. For the others, at \(J\le|j|<2J\) one has \(0<|b-aj|\ll_{T,G}KJ\), by the height bound in the fixed basis. Thus all such shared levels have \(k\ll_{T,G}KJ\). Their first hits contribute \(O_{T,G}(K^2J^2)\) by the small-index estimate, and the repeats cost \(O_{T,G}(J^2)\) by (4). Outside \(O_{T,G,\eta}(K^2)\) indices in the dyadic interval, at least \((1-\eta)\log q_j\) is private against this whole strip up to the target height. For instance one may take \(K=J^{1/3}\) and lose at most \(O_{T,G,\eta}(J^{2/3})\) positive indices.

## The exact maximum on one independent translate

Fix \(T,G\) as in (4). The following maximum runs over integer multipliers with \(\log m\le L\). For **distinct heights** on this translate it is asymptotic to
\[
                        \left(\frac{3\beta^2 L}{g}\right)^{1/3}
                         \qquad(L\longrightarrow\infty).              \tag{5}
\]
The constant \(\beta\) can be given without a conjecture about the height pairing. Denote by \(\mathcal A\) the open arc of the real group on which both Fermat coordinates are positive and by \(\mu\) its normalized Haar measure. Put \(\delta=\mu(\mathcal A)=1/3\). Indeed its endpoints are the two nonidentity real flexes, of order three with the chosen origin, and the arc avoids the origin. For the real number \(a=\langle T,G\rangle/g\) in the completed square above, take
\[
 \beta=
 \begin{cases}
    2\delta,&2a\notin\mathbb Z,\\
    \mu\bigl(\mathcal A\cup(2T+cG-\mathcal A)\bigr),
               &c=-2a\in\mathbb Z .
 \end{cases}
\]
For the maximum number of **points**, always use \(\beta=2\delta=2/3\). Different points of this translate cannot be negatives of each other because \(T,G\) are independent.

For the proof, the count of available distinct positive heights through \(gR^2\) is \(\beta R+o(R)\). With no reflection symmetry this follows by equidistribution in the positive and negative index intervals. With the reflection \(j\leftrightarrow c-j\), use one half of the indices. The level occurs if \(T+jG\) or its reflected point \(2T+cG-(T+jG)\) belongs to \(\mathcal A\), which gives the stated union of arcs. Hence the sum of the least \(N\) available different heights is \(gN^3/(3\beta^2)+o(N^3)\). Clearing one positive representative at each of these heights costs at most this sum plus \(O_{d}(N)\), proving the lower bound in (5).

For the reverse direction take any multiplier under the budget. For fixed \(K\ge1\), the number of its indices with \(|j|>K L^{1/3}\) is \(O_{T,G}(L^{1/3}/K)\) for large \(L\), by (3). Among the remaining indices retain one representative per height. By (4) their denominator logs sum to at most \(L+O_{T,G}(K^2 L^{2/3})\). Replacing those logs by heights costs \(O_d(KL^{1/3}+1)\). The lower bound for the sum of the least available heights bounds their number by \((3\beta^2 L/g)^{1/3}+o_K(L^{1/3})\). First let \(L\) tend to infinity and then \(K\) tend to infinity. The same argument with every positive index retained proves the point version.

## A shape-independent comparison under ordinary Vojta

For a positive target \(P\) of height \(Y\) indivisible in a rational plane lattice \(M\) of covolume \(\Delta\), fix any complement \(G\) completing it to a basis. At a level of \(q(P)\), let \(i\) be the order of \(G\), which equals the image order of \(M\). Under ordinary Vojta, for every fixed \(L_0>0\), the split dyadic test levels with
\[
                             i\le L_0\sqrt{Y/\Delta}                  \tag{6}
\]
carry \(o(Y)\) weight as \(Y/t\to\infty\), uniformly in the plane and ambient rank. A dyadic test at \(p^e\parallel q(P)\) uses \(p^{2^{\lfloor\log_2 e\rfloor}}\) with weight \(2^{\lfloor\log_2 e\rfloor}\log p\). To verify the uniform little-oh, all tests of a fixed order \(i\) contain the same lattice \(\mathbb ZP+i\mathbb ZG\). Its shortest vector, or the independent-pair gcd bound in a reduced basis, bounds their total weight by \(\epsilon\Delta i+C_\epsilon t\) for every fixed \(\epsilon>0\). Sum to \(K=\lfloor L_0\sqrt{Y/\Delta}\rfloor\). If \(K\ge1\) the two terms are \(O(\epsilon L_0^2Y)\) and \(O(C_\epsilon L_0\sqrt{tY})\), since \(\Delta\gg t\). Sending \(\epsilon\) to zero after taking the height limit proves (6). These split tests carry \(\gg Y\) altogether. Under rational \(abc\) one can use only good primes of exact exponent one, with the same conclusion. [The fixed-index weight bound (6)](Farey%20fractions%20and%20denominator%20tests.md#two-tests-when-the-totient-ratios-are-bounded) · [Positive split weight](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

For \(P=T+jG\) with \(T,G\) fixed, \(\sqrt{Y/\Delta}\asymp_{T,G}|j|\). In this case the multiplication-table estimate gives an unconditional logarithmic improvement on the order of one test and excludes every other nonzero competitor up to sign in a growing strip. Formula (6) applies to arbitrary \(P\) and arbitrary plane shapes. [Unconditional single-test proof](Multiplication%20tables%20and%20a%20single%20denominator%20test.md)

## How much weight can have small local image?

Let \(\Gamma=\phi F_d(\mathbb Q)\), and let \(k_{p,e}\) be the order of its image in \(E'_d(\mathbb Q_p)/E_e(\mathbb Q_p)\) at a prime-power level. Fix \(r\ge1\) independent rational points. Constants below may depend on these points and \(d\). Write \(W(K)\) for the sum of \(\log p\) over **all** levels with \(k_{p,e}\le K\), with no restriction to a multiplier. Then
\[
                            W(K)\ll_{d,r} K^{1+2/r}\quad (K\ge1).     \tag{7}
\]
Indeed a box \(\{0,\ldots,\lfloor K^{1/r}\rfloor\}^r\) has more than \(K\) points. At every indicated level two of them have the same reduction. There are \(O_r(K)\) distinct nonzero differences in the box, each of height \(O_{d,r}(K^{2/r})\). The signed denominator bound charges each difference at most this much. This also proves that the sum defining \(W(K)\) is finite. One can take \(r\) to be the full rank or choose a smaller independent family. [Rank-two predecessor](cm-denominator-nets.md#counting-local-subgroups-by-their-index)

Let \(S\) be the sum of \(\log p\) over any finite selection of levels and put \(U=\sum(\log p)/k_{p,e}\) there. Dyadic summation in (7) through \(K\), followed by the bound \(S/K\) above \(K\), gives
\[
                         U\ll_{d,r}(1+S)^{2/(r+2)} .                  \tag{8}
\]
Take \(K=(1+S)^{r/(r+2)}\). More generally \(\sum_{p,e}(\log p)/k_{p,e}^{\sigma}\) converges whenever \(\sigma>1+2/r\), by (7) on dyadic ranges and a geometric series. In particular in rank at least three the triple cutoff \(V_3=t+\sum_{p^e\mid m_g}(\log p)/k_{p,e}^2\) is bounded in terms of the fixed twist alone. Here \(m_g\) is supported on the good split primes of \(m\), and the pair cutoff is \((b+U)/2\) on these same levels. With \(r=2\), (8) already shows that the sharpness example for (3) has \(U\ll_{T,G}J^{3/2}\), while all its selected heights are of order \(J^2\).

## A power of \(\log n\) in distinct heights above both cutoffs

Fix \(r\ge3\) and a saturated summand of rank \(r\) in the rational group of a fixed twist. Choose \(r\) members of a full basis. For arbitrarily large \(J\), a box with every basis coefficient in \([J,2J)\) contains \(\gg_{d,r}J^r\) globally indivisible points on a fixed open positive arc \(0<x<y\). To see this, first require that no prime \(\ell\le K\) divide every coefficient. On every retained residue class modulo the product of those primes the real group coordinates equidistribute, since a nonzero multiple of the first basis point gives an irrational rotation. The retained residue classes have density \(\prod_{\ell\le K}(1-\ell^{-r})\ge1/\zeta(r)>0\). The number of remaining nonprimitive vectors is at most \(\sum_{K<\ell\le2J}(1+J/\ell)^r\ll_r J^r\sum_{k>K}k^{-r}\). Choose \(K\) large, then let \(J\) tend to infinity. Indivisibility in the full group follows from the choice of a saturated summand. All these heights are between two positive fixed multiples of \(Y=J^2\).

The exact-height estimate in this folder gives \(O((1+h)^2)\) coprime positive numerator pairs at any prescribed height \(h\), even across twists. A numerator pair determines its reduced denominator on a fixed twist. The box therefore has \(\gg_{d,r}Y^{r/2-2}\) distinct heights. It also has \(\gg_{d,r}Y\) distinct heights by the independent quadratic-form tie count, which applies to any positive-density subset of this box. [Exact-height bound and determinant proof](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md#why-the-exponent-is-two) · [Quadratic-form tie count](Counting%20heights%20by%20early%20occurrences%20of%20prime%20powers.md#how-many-different-minimum-heights-occur)

Set \(a=\max(1,r/2-2)\). Take precisely \(M=\lfloor c_{d,r}Y^a\rfloor\) different heights and one point at each. Let \(m\) be the lcm of just these \(M\) denominators. Selection **before** clearing is important. We have
\[
 \log n\ll_{d,r} MY\ll_{d,r}Y^{a+1},\qquad
 U\ll_{d,r}Y^{2(a+1)/(r+2)},\qquad V_3\ll_{d,r}1.                   \tag{9}
\]
The integers \(n\) tend to infinity because a single positive point in the box has \(\log q(P)\gg_{d,r}Y\). The number of selected heights is at least a constant times \((\log n)^{a/(a+1)}\). Each satisfies
\[
                \frac{H(P)}{1+b+U}
         \gg_{d,r}(\log n)^{\,1/(a+1)-2/(r+2)} .
\]
The exponent is positive for every \(r\ge3\). Distinct selected points belong to different rational lines, since they are indivisible and the positive arc uses only one orientation.

In particular take \(d=13293998056584952174157235\), for which Elkies and Rogers exhibit eleven independent points on the isogenous curve. A rational isogeny preserves rank. Taking \(r=11\) gives \(a=7/2\), \(a/(a+1)=7/9\), and \(1/(a+1)-2/(r+2)=8/117\). This counts different heights on actual integers without a conjecture about height-pairing coefficients or independent-pair gcds. A polynomial upper bound in unrestricted rank is compatible with (9). What still requires proof is an upper bound on how many different translates must be counted at an arbitrary multiplier. [Rank-eleven integer and independent points, pp. 7 and 10](https://arxiv.org/pdf/math/0403116#page=7)

On this example an arbitrary affine \(k\)-flat contains \(O_d(Y^{k/2})\) rational points through height \(O_d(Y)\), by packing with the fixed positive minimum. To cover one representative apiece of the selected heights therefore needs \(\gg_d(\log n)^{(7-k)/9}\) such flats for each \(1\le k<7\), even if alternative representatives of the same heights are allowed. In particular at least \(\gg_d(\log n)^{2/3}\) translated lines are needed.

The arithmetic verifier checks the eleven published rational points on \(y^2+y=x^3+(d^2-1)/4\). At the good primes \(29,89,149,179,239,269,359,389,419,449,479\), reducing them and multiplying by \((p+1)/5\) gives eleven independent rows of discrete logarithms modulo five. At each prime the curve has \(p+1\) points since cubing permutes its residue field. Reduction at 11 excludes rational 5-torsion. An integral relation must consequently have all coefficients divisible by five and would yield another relation after division, proving independence. On core 19 the verifier also gives a multiplier with exactly ten different positive heights on an entire specified affine line and reconstructs its repeated-level weights. [Exact integer verifier](../code/check_829_translated_heights.py)

# Counting heights by coincidences of three reductions

Write \(n=dm^3\) with \(d>0\) cube-free, \(t=\log(2d)\), and let \(m_g\) be the part of \(m\) supported on good split primes \(p\equiv1\bmod3,\ p\nmid d\). Put \(S=\log m_g\). On \(F_d:x^3+y^3=d\) use \(H(P)=\widehat h(\phi P)\), where \(\phi(x,y)=(-xy,x^3)\in E'_d:y^2-dy=x^3\). Let \(\Gamma=\phi F_d(\mathbb Q)\) and
\[
 k_{p,e}=\#\bigl(\Gamma\bmod E_e(\mathbb Q_p)\bigr),\qquad
 V_j=t+\sum_{p^e\mid m_g,\ e\ge1}\frac{\log p}{k_{p,e}^{j-1}}
                      \quad(j\ge3).
\]
Each sum runs over prime powers, including all the levels at a repeated prime. The exponents, orders and groups can vary independently from prime to prime.

**Unconditional theorem.** Put \(b=(\log d)/3\) and \(U=\sum_{p^e\mid m_g}(\log p)/k_{p,e}\). At one \(n\), in arbitrary rational rank, the positive representations with
\[
                           2H(P)\le b+U
\]
number \(O(\log(2n))\). With an additional \(K\log\log(3n)\) on the right the bound is \(O_K((\log(3n))^{1+K})\), for any fixed \(K\ge0\). In the strict range \(2H(P)\le b+(1-\eta)U\), \(U>0\) and \(0<\eta<1\) fixed, the count is \(O_\eta(1+S/U)\). In particular if the local images all have order at most \(k\), the logarithmic bound holds through \((b+S/k)/2\) and the stricter cutoff \((b+(1-\eta)S/k)/2\) gives \(O_\eta(1+k)\) points. The proof also permits using every prime of \(m\) and its formal quotients in \(U,S\).

**Conditional theorem.** Assume ordinary empty-boundary Vojta over fixed number fields as in the fixed-curve blowup and fourfold arguments below. For each \(B\ge1\),
\[
 \#\{P\text{ positive up to sign}:q(P)\mid m,\ H(P)\le B V_j\}
   \ll_B 1+\left(\frac{S}{V_j}\right)^{1/(j-1)}.                       \tag{1}
\]
The constant is independent of \(j,d,m\) and the rational rank. The same estimate holds for the number of distinct represented heights in this range. For \(j=3\) it is a square-root bound. For example, if every local image has order at most \(k\), the points through height \(B(t+S/k^2)\) number \(O_B(1+k)\), even when \(k\) grows with \(n\) and the local orders have a very large least common multiple.

The actual occupied residue classes give a stronger form. Fix one orientation for each point of a nonempty set \(T\) of unsigned positive representations, write \(D=|T|\), and suppose \(H(P)\le Y\) throughout. For each level \(\lambda=(p,e)\), let \(f_{\lambda,a}\) be the fraction of \(T\) in residue class \(a\) of \(E'_d(\mathbb Q_p)/E_e(\mathbb Q_p)\). Include **all** occupied residue classes, including nonzero ones. Define the weighted probability that \(j\) independent draws all agree by
\[
           I_j(T)=\sum_{\lambda=(p,e)}(\log p)\sum_a f_{\lambda,a}^j.
\]
For any fixed \(\delta>0\), if \(I_j(T)\ge\delta Y\), then
\[
                      D\ll_\delta 1+(S/Y)^{1/(j-1)}.                   \tag{2}
\]
In particular a bound for the entire height range at one multiplier follows whenever its occupied reductions meet this condition at the largest represented height. Any subset of the test levels can be used in (2), with \(S\) replaced by their total weight. A sparse subset consisting of higher levels still gives a valid inequality since the sum of its matched weights is bounded by the full formal depth. For (1) one may likewise use the actual numbers of occupied classes of a specified set in place of the full image orders in its height cutoff and count that set.

## Pair coincidences and the unconditional endpoint

For the same set \(T\), use \(I_2(T)\) with the exponent two in the occupancy formula. Let \(\bar H\) be the average height and \(z\) the centroid of the points in \(\Gamma\otimes\mathbb R\) with squared norm \(\widehat h\). The mean squared distance, including diagonal pairs, is exactly \(2(\bar H-\|z\|^2)\). Every distinct pair has matched level weight at most \(\log q(P-P')\le H(P-P')-b+C\) with an absolute \(C\), since its signed Fermat coordinates have projective height at least \(b+\log q(P-P')\) on the fixed curve. The diagonal weight is \(S\). Thus
\[
 I_2(T)\le 2(\bar H-\|z\|^2)-b+C+\frac{S+b}{D}.                       \tag{4}
\]
Since \(I_2(T)\ge U\), (4) gives \(D\ll_\eta (S+b)/U\) in the strict range when \(U\) is sufficiently large in terms of \(\eta\). For a nonempty set, combining the cutoff with \(H(P)\ge b-C\) yields \(b\le(1-\eta)U+2C\). This gives the asserted bound since \(U\le S\). For bounded \(U\), it bounds both \(b\) and the heights of the selected points in terms of \(\eta\), so Northcott on the fixed Fermat curve in degree at most three supplies a uniform constant. When the orders are at most \(k\), use \(U\ge S/k\); if \(S=0\) use the bounded-height argument directly. [Height bounds for signed points](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

To reach the endpoint in (4), include one extra reduction test at every prime \(p\le D\) with \(p\nmid6dm\). Its squared occupancy is at least \(1/(p+1+2\sqrt p)\) by Cauchy–Schwarz and Hasse. The diagonal cost of these extra primes is \(O(1)\) after division by \(D\), since \(\sum_{p\le D}\log p\ll D\). Their combined lower bound is \(\log D-\log\log(6dm)-O(1)\). Indeed \(\sum_{p\le D}(\log p)/p=\log D+O(1)\), the Hasse correction is summable, and the omitted primes contribute at most \(\log\log(6dm)+O(1)\), by splitting at \(\log(6dm)\). The new and old tests use disjoint primes. Evaluating them together at each nonzero difference proves
\[
 \log D\le 2(\bar H-\|z\|^2)-b-I_2(T)
                +\log\log(6dm)+O(1)+\frac{S+b}{D}.                    \tag{5}
\]
Here \(I_2(T)\) refers to the originally selected tests. At each level \(\sum f_{\lambda,a}^2\ge1/k_{p,e}\). Under the claimed cutoff the first three terms together are at most \(K\log\log(3n)\). If \(D\le S+b\) the logarithmic bound already holds; otherwise the final fraction is bounded and exponentiation proves the result. In fact (5) suffices under the weaker average condition \(2(\bar H-\|z\|^2)\le b+I_2(T)+K\log\log(3n)\). [Auxiliary-prime argument for primitive-coordinate determinants](aggregate-secants.md#critical-branch-concentration-with-unrestricted-rank) · [Mertens' prime sum](https://doi.org/10.1515/crll.1874.78.46)

The same unconditional estimate controls a ball about **any center** in the real height space. Its squared radius bounds \(\bar H-\|z\|^2\), the least mean squared distance to a center. Hence every ball of squared radius \((b+U+K\log\log(3n))/2\) contains at most \(O_K((\log(3n))^{1+K})\) points of the rational group. Their individual heights can be arbitrarily high after translation. This uses the full rational image orders in \(U\); applying (5) to the occupied classes of a given set gives the corresponding assertion for that set.

For any integer \(a\ge1\) this gives a global descent criterion through the larger cutoff \(2Y\le a^2(b+U)\):
\[
                |T|\ll \log(2n)\,\#\{\phi P\bmod a\Gamma:P\in T\}.
\]
In one occupied coset choose \(P_0\) there. The rational points \((\phi P-\phi P_0)/a\) lie in a translated ball of squared radius \(Y/a^2\); their reductions at the test primes still have at most \(k_{p,e}\) classes. No coprimality between \(a\) and the local group orders is needed. Thus polynomially many occupied global division classes suffice for a polynomial height count at this enlarged cutoff. In the inert construction below all the binary marks are already distinct modulo two in the lattice.

### Sharp linear dependence on the local order bound

On the rank-one twist \(d=9\), let \(G\) generate the rational group and take
\[
                  m_L=\operatorname{lcm}_{1\le i\le L} q([i]G).
\]
Every retained level occurs at some \([i]G\) with \(i\le L\), so its image order divides \(i\) and is at most \(L\). The good split primes first occurring at each sufficiently large index \(i\), with their full valuations there, have weight \(\gg i^2 H(G)\). In particular the largest local order actually equals \(L\). Different first indices have disjoint prime sets. On the other hand \(\log q([i]G)\ll i^2H(G)\). Summing gives \(S\asymp\log m_L\asymp L^3\). In particular \(U\ge S/L\gg L^2\). Grouping levels by their common order \(i\) bounds their weight by \(\log q([i]G)\) and also gives \(U\ll L^2\). [Good split weight at signed multiples](The%20size%20of%20primes%20new%20on%20a%20rational%20line.md#exact-primitive-weight-on-a-signed-rational-line) · [Rank of the twist 9](https://www.lmfdb.org/EllipticCurve/Q/243/a/1)

Take any fixed \(0<\eta<1\) and a sufficiently small fixed \(c_\eta>0\). Every \([i]G\) with \(1\le i\le c_\eta L\) then satisfies \(2H([i]G)\le b+(1-\eta)S/L\). A fixed positive fraction of these are positive by equidistribution of an irrational rotation on the connected real elliptic curve and the open positive arc. They are represented at \(9m_L^3\) and their heights \(i^2H(G)\) are distinct. Thus the unconditional \(O_\eta(k)\) estimate in the strict range is attained in order of magnitude with \(k=L\) by genuine integers. Their number of qualifying heights grows as \((\log(9m_L^3))^{1/3}\).

## Why triples give a square root

Choose \(P_0,\ldots,P_{j-1}\) independently and uniformly in \(T\), with replacement. The expected log weight of the levels where all \(j\) reductions agree is exactly \(I_j(T)\). When two entries differ, their nonzero rational difference passes every such level. Consequently its total matched weight is \(\le\log q(P_i-P_l)\ll H(P_i-P_l)\le4Y\), up to an absolute constant factor. This bound includes mixed-sign differences. Positive-rank twists have trivial rational torsion and the isogeny is injective on their rational group. Rank zero contributes absolutely boundedly many representations throughout. [Denominator subgroups and uniform height bounds](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

Now consider the two differences \(U=\phi(P_1-P_0)\), \(V=\phi(P_2-P_0)\). Outside a **fixed** proper closed subset \(Z_\epsilon\subset E_1'^2\) for their scaled pair, their shared good formal depth has log weight at most
\[
                \epsilon Y+C_\epsilon t .
\]
Indeed the exceptional divisor on the blowup of \(E_1'^2\) at \((O,O)\) is its canonical divisor. Its local height at a good prime bounds the common depth of \(U,V\), and their combined canonical height is at most \(8Y\). The fixed-field equivariant descent absorbs the variable cube root of \(d\) in \(C_\epsilon t\). Add the two axes to \(Z_\epsilon\). This use of Vojta requires only its estimate away from the proper closed set, including when many of the differences come from a single rational line. [Fixed-field inequality on the blowup](Which%20shorter%20points%20can%20cover%20a%20denominator.md#obtaining-the-same-estimate-from-ordinary-vojta)

For each fixed \(P_0\) the scaled differences range over a set of \(D\) distinct points of \(E'_1\). Its square meets \(Z_\epsilon\) in at most \(C_\epsilon D\) ordered pairs. Indeed there are finitely many vertical components, and the nonvertical components have uniformly bounded fibers by their projection degrees. Thus the first three entries yield an exceptional pair with probability \(O_\epsilon(1/D)\). Even in that event the weight is \(O(Y)\) whenever two of the \(j\) entries differ. The tuple with **all entries equal** has probability \(D^{1-j}\) and weight \(S\). It follows that for all \(j\ge3\) with the very same constants,
\[
               I_j(T)\le \epsilon Y+C_\epsilon t
                       + C_\epsilon Y/D + S/D^{j-1}.                   \tag{3}
\]
When sampling three *distinct* entries, the final term disappears and the exceptional probability is still \(O_\epsilon(1/D)\) for \(D\ge3\). Thus if three distinct draws have expected agreement weight at least \(\delta Y\), the set has \(O_\delta(1)\) points, regardless of \(S\).

Choose \(\epsilon<\delta/4\). For \(Y>C_\delta t\), (3) proves (2) by absorbing its first two terms and then either bounding \(D\) by a constant or estimating its last term. For \(Y\le C_\delta t\), the fixed-fourfold small-height theorem already gives \(D\ll_\delta1\). [Small positive heights](high-rank.md#what-does-ordinary-vojta-imply-on-this-family)

At every level convexity gives \(\sum_a f_{\lambda,a}^j\ge k_{p,e}^{1-j}\). At \(Y=BV_j\), if \(V_j\ge2t\) then \(I_j(T)\ge V_j-t\ge Y/(2B)\), proving (1) by (2). If \(V_j<2t\), use the small-height theorem. For the order-\(k\) example apply (2) at \(Y=B(t+S/k^2)\) when \(S/k^2\ge t\), and use the small-height theorem otherwise.

## An integer with agreement at a nonzero residue

Take \(d=19\), \(m=131009970\), and \(p=13\). Three positive Fermat points, given by their two numerators and reduced common denominator, are
\[
       (191021,214203,95978),\qquad (92,33,35),\qquad(1,8,3).
\]
All three denominators divide \(m\) and are prime to 13. All three isogeny images reduce to \((2,1)\) on \(E'_{19}(\mathbb F_{13})\). Their coefficient pairs in the published rank-two basis are \((-2,-5),(0,2),(1,2)\). Their two differences from the first have determinant \(-7\) and are independent. For three draws from this set the level at 13 contributes its full weight \(\log13\) even when the draws must be distinct. In fact \(19m^3=42\,723\,482\,166\,935\,349\,812\,487\,000\) has **exactly four** positive unordered representations, of four different heights. The fourth reduced triple is \((3,5,2)\). The verifier checks all 32,768 divisors \(s\) of \(19m^3\) for which \((4n/s-s^2)/3\) could be an integer square and certifies disjoint height intervals by duplication. [Integer verification](../code/check_829_cm_annihilator.py) · [Basis in Figure 2](https://arxiv.org/pdf/math/0703553#page=32)

## Genuine heights above both cutoffs

Even on the actual twist 9, both ranges omit an unbounded set of distinct heights at a single integer. Along infinitely many \(n\) the omitted set has size at least
\[
                    \exp\!\left(c\frac{\log\log n}{\log\log\log n}\right).
\]
In this example the entire set of heights has an exact description by divisors, so it still satisfies Erdős's bound.

On a fixed rank-eleven twist a stronger lower bound is \(\gg(\log n)^{7/9}\) different heights above both ranges, all from globally indivisible points on different rational lines. In rank at least three the full reciprocal-square prime-power sum defining \(V_3-t\) converges on each fixed twist. [Construction and local index estimates](Heights%20above%20the%20local%20order%20cutoffs.md#a-power-of-log-n-in-distinct-heights-above-both-cutoffs)

Keep the rank-one generator \(G\) above. At \(m=q([j]G)\), each local image order \(a\) divides \(j\). Its total weight over levels of order \(a\) is bounded by \(\log q([a]G)\ll_G a^2\). Therefore \(U\ll_G\sum_{a\mid j}a\le C_Gj(1+\log j)\), while \(V_3\ll_G1+\tau(j)\). Every positive divisor multiple \([i]G\), \(i\mid j\), is represented there. Conversely, every index \(i\ge2\) on this twist has a good split denominator prime first occurring at \(i\), by the signed primitive-prime result. If its denominator divides \(q([j]G)\), that prime forces \(i\mid j\). Thus the entire unsigned positive height set is exactly \(\{i^2H(G):i\mid j,\ [i]G\text{ positive}\}\). [Signed first occurrences, including index two](The%20size%20of%20primes%20new%20on%20a%20rational%20line.md#exact-primitive-weight-on-a-signed-rational-line)

One can keep many positive indices \(i\ge j^{2/3}\). Identify the real group with a circle and write \(\theta\) for the irrational angle of \(G\). For a convergent denominator \(Q\to\infty\), take \(J\) to be the product of primes up to \(c_1\log Q\), and \(D_0\) the product up to \(c_2\log Q\) with \(0<c_2<c_1\) sufficiently small. Chebyshev's bounds permit \(J\le\sqrt Q\), \(D_0\le J^{1/3}\), and \(\log\tau(D_0)\gg\log Q/\log\log Q\), with \(\log J\asymp\log Q\). For each \(e\mid D_0\) above a fixed constant, a positive proportion of \(1\le k\le Q\) put both \(kJ\theta\) and \(k(J/e)\theta\) in a fixed positive arc. Indeed the continuous proportion is its length squared plus \(O(1/e)\), by integrating a periodic indicator. The union has \(O(J)\) endpoints, and sampling the convergent grid costs \(O(J/Q)\). Averaging gives one \(k\) with \(j=kJ\) positive and \(\gg\tau(D_0)\) positive indices \(i=j/e\ge j^{2/3}\). Then \(i^2H(G)\ge j^{4/3}H(G)\) exceeds both \((b+U)/2\) and \(BV_3\) for every fixed \(B\) at large \(j\). Finally \(\log\log(9q([j]G)^3)=2\log j+O_G(1)\) by positivity, and \(\log j\asymp\log Q\). This proves the lower bound. [Convergent-grid averaging proof](Common%20CM%20annihilators%20and%20distinct%20heights.md#sharp-growth-when-divisible-points-are-included)

In unrestricted rank the [inert local construction](Inert%20torsion%20and%20distinct%20heights%20at%20one%20multiplier.md) exhibits the further difficulty. All its rational first-level images have order \(\ell\), \(S\asymp\ell A\), and its exponentially many modeled heights equal \(A+b+O(1)\), while \(U=A+O(1)\) and \(V_3\asymp A/\ell\). On an actual higher-rank twist a prime first occurring on one line can already have appeared on another. The divisor classification in the rank-one argument uses exactly the absence of those other lines.

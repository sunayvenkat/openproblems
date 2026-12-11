# Products of denominators at one integer

Let \(n=dm^3\) with \(d>0\) cube-free. Write \(R(n)\) for the ordered nonnegative representations by two cubes. Let \(m_+\) be the part of \(m\) supported on primes congruent to \(1\bmod3\), with \(\tau(m_+)\) divisors. Let \(s=\#\{p:p\mid m,\ p\equiv1\bmod3,\ p\nmid d\}\).

**Theorem.** Assume ordinary Vojta with empty boundary on the fixed pair-proximity fourfold \(X_2\) described below. For every \(\epsilon>0\), uniformly in \(d,m\),
\[
                         R(dm^3)\ll_\epsilon \tau(m_+)^\epsilon.     \tag{1}
\]
Assume also the rational \(abc\) conjecture. Then for every \(\epsilon>0\),
\[
                         R(dm^3)\ll_\epsilon 2^{\epsilon s}.          \tag{2}
\]
The same upper bounds hold for the number of distinct canonical heights at \(n\). In particular (2) gives a uniform constant if every split prime of the multiplier already divides the core. If \(s\le A\log\log(3n)\) for fixed \(A\), it gives \(R(n)\ll_{A,\delta}(\log(3n))^\delta\) for every \(\delta>0\). Neither estimate assumes a primitive divisor in higher rank. The second estimate leaves the general Erdős bound open when \(s/\log\log n\) is unbounded.

With ordinary Vojta alone one can also allow arbitrary exponents: counting all split primes of \(m\), a square-root embedding of their valuation weights gives a bound exponential in an arbitrarily small multiple of their number, times a logarithm of the height range. There are unconditional bounds using the rank and much thinner prime sets on divisible points. [Bounds and hypotheses](Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md#counting-without-a-rank-factor-under-ordinary-vojta)

## A height comparison for pairs

Select one orientation per positive representation. Each resulting point \(P\) on \(F_d:x^3+y^3=d\) has a reduced denominator \(q_P\mid m\). Put \(b=(\log d)/3\). For each fixed \(0<\eta\le1\), connect distinct points \(P,Q\) when
\[
 b+\log\gcd(q_P,q_Q)\ \ge\
       \eta\bigl(b+\log\max(q_P,q_Q)\bigr).                          \tag{3}
\]
The pair-proximity theorem under the stated fourfold conjecture gives \(O_\eta(|T|)\) edges on **every** finite set \(T\) on one twist. Hence a fixed number \(C_\eta\) of colors suffices for every \(T\), by successively deleting vertices of bounded degree. In each color, (3) fails for every pair. The denominator on the right of the ratio uses the two points' own sizes. This allows the same coloring across the full range of heights. [Pair-proximity theorem and its intrinsic version](pair-proximity-and-division.md#a-conditional-bound-on-the-number-of-pairs-with-a-large-common-denominator) · [Silverman on Vojta and gcd heights](https://arxiv.org/abs/math/0407415)

## The logarithmic weight of the split primes

Write \(a^3+c^3=dq^3\) for the coprime positive numerators at a represented denominator \(q\), and put \(q_+=\prod_{p\equiv1\bmod3}p^{v_p(q)}\) and \(q_-=q/q_+\). Then \(q_-^3\mid 3(a+c)\). Indeed, at an inert prime of \(q\) the factor \(a^2-ac+c^2\) is a unit, since a nontrivial cube root of unity does not exist in its residue field. At three, if \(3\mid q\) then \(3\mid a+c\), \(a,c\) are units, and \(a^2-ac+c^2=(a+c)^2-3ac\) has valuation exactly one. Since \((a+c)^3\le4dq^3\), we obtain
\[
              \log q_-\le \tfrac13\log q+\tfrac19\log d+O(1).        \tag{4}
\]
In particular \(\log q_+\ge (b+\log q)/2\) when \(\log q>K\log(2d)\) for a sufficiently large absolute \(K\). [Split denominator estimate](large-common-prime.md#finding-one-positive-point-with-a-large-prime)

For each fixed \(K\), the positive points with \(\log q\le K\log(2d)\) form a clique for (3) at a fixed \(\eta>0\) when \(d\ge2\), since \(\log(2d)\le2\log d\). Their number is at most \(C_\eta\). For \(d=1\) this window has bounded denominators and numerators.

## Counting products exactly

Fix \(k\ge1\) and color the points above the small-denominator window at \(\eta=1/(2k)\). In one color, different \(k\)-element subsets have different products of their **split parts** \(q_+\). Indeed, cancel their common points in a putative equality. Pick \(q_*\) maximal among the remaining full denominators, with its point on one side. On the opposite side are \(q_1,\ldots,q_j\), \(1\le j\le k\). At each split prime the sum of their exponents is at least its exponent in \(q_*\). Thus
\[
            \sum_{i=1}^j\log\gcd(q_*,q_i)\ \ge\ \log (q_*)_+
                                   \ge (b+\log q_*)/2.
\]
One opposite point satisfies (3), since \(\max(q_*,q_i)=q_*\). This is a contradiction.

If the color has \(M\ge k\) points, its subset products all divide \(m_+^k\), giving
\[
            (M/k)^k\le {M\choose k}\le \tau(m_+^k)
                         =\prod_{p^e\parallel m_+}(1+ke).
\]
For \(e\ge1\), \(1+ke\le(1+e)^{\log_2(k+1)}\) by convexity on \([0,\infty)\) and the secant on \([0,1]\). Including the smaller colors and restoring the two orders and axial points gives the more precise bound \(R(dm^3)\ll_k\tau(m_+^k)^{1/k}\). Let \(k\) be a fixed integer with \(\log_2(k+1)/k<\epsilon\). This proves (1).

## Counting products modulo squares

The three terms in \(a^3+c^3=dq^3\) are pairwise coprime. Apply \(abc\) with exponent \(1+1/11\). Since \(ac\le d^{2/3}q^2\),
\[
     (dq^3)^{11/12}\ll \operatorname{rad}(acdq)
                  \le d^{5/3}q^2\operatorname{rad}(q).
\]
This gives \(\operatorname{rad}(q)\gg q^{3/4}d^{-3/4}\). For the square-free kernel \(\operatorname{sf}(q)=\prod_{v_p(q)\ {\rm odd}}p\), prime-by-prime comparison gives \(\operatorname{rad}(q)^2\le q\,\operatorname{sf}(q)\). Consequently
\[
                         \operatorname{sf}(q)\gg q^{1/2}d^{-3/2}.
\]
Removing all nonsplit prime factors costs at most \(q_-\). Thus (4) yields \(\operatorname{sf}(q_+)\gg q^{1/6}d^{-29/18}\). Define \(a(q)\) by removing from \(\operatorname{sf}(q_+)\) also the primes of \(d\). This costs a factor at most \(d\). In particular there is an absolute \(K\) such that for \(\log q>K\log(2d)\),
\[
                          \log a(q)\ge (b+\log q)/12.                \tag{5}
\]
Only a single fixed exponent of \(abc\) is used. [Silverman, *Wieferich's criterion and the abc-conjecture*](https://doi.org/10.1016/0022-314X%2888%2990019-4)

Color the points above this window at \(\eta=1/(24k)\). Within each color the products of the \(a(q)\) for distinct \(k\)-subsets are distinct **modulo rational squares**. Otherwise their symmetric difference would be a nonempty set of at most \(2k\) distinct points for which the product of the \(a(q)\) is square. Choose a member of maximal full denominator \(q_*\). Every prime of \(a(q_*)\) occurs in at least one other member, so the sum of the logs of its gcds with the others is at least \(\log a(q_*)\). By (5) some pair satisfies (3), contrary to the coloring.

These products live in the group of positive rational square classes supported on the \(s\) split primes of \(m\) outside \(d\), which has exactly \(2^s\) elements. Thus \({M\choose k}\le2^s\) in each color and \(M\le k\,2^{s/k}\), including \(M<k\). For every *fixed* \(k\) this proves
\[
                         R(dm^3)\ll_k 2^{s/k}.
\]
Taking \(k\ge1/\epsilon\) proves (2). More generally one can discard a further set of split primes whose product is at most \((2d)^A\), with the constant now depending on \(A\): enlarge \(K\) in (5) to absorb the loss of at most \(A\log(2d)\). In particular \(\operatorname{rad}(m_+)\le(2d)^A\) gives \(R(dm^3)=O_A(1)\). The constants depend on the coloring at threshold \(1/(24k)\). The argument supplies no polynomial control of that dependence if \(k\) is allowed to grow with \(m\).

There is a rank obstruction to controlling the coloring constant in this way. On any **fixed** twist of positive rank \(r\) with \(d>1\), all positive points of height \(H(P)\le bk/2\) are pairwise joined at threshold \(1/k\) for sufficiently large \(k\). Indeed \(b+\log q_P\le H(P)+O(1)\) while the left side of (3) is at least \(b\). There are \(\gg_d k^{r/2}\) such points up to sign. Take a sufficiently small coefficient box of side \(c_d\sqrt{k}\) in a basis and use equidistribution in the real circle to retain a fixed positive proportion on the positive arc. Their lcm clears them at a single integer. Thus a polynomial upper bound \(C_{1/k}\ll k^A\) on the coloring constants for *all* multipliers would itself imply \(r\le2A\) on every twist. A proof permitting arbitrary rank would need to retain information about the particular multiplier in this step. [Real equidistribution and the common-denominator construction](geometry.md#what-follows-for-bounded-rank)

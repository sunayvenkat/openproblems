# Which shorter points can cover a denominator?

Let \(d>0\) be cube-free, let \(F_d:x^3+y^3=d\), and use the rational infinity flex as origin. Write \(q(P)\) for the reduced denominator and \(Y=H(P)=3\widehat h_{F_d}(P)\). Positive points with \(q(P)\mid m\) give the positive representations at \(n=dm^3\). Swapping the coordinates negates the point. All competitors below may have either coordinate sign and need not represent \(n\).

**Theorem.** Assume the bounded-degree form of Vojta's conjecture with empty boundary, and rational \(abc\). For each fixed \(k\ge1\) there is a constant \(C_k\), independent of the twist and the rank, with the following property. Let \(P\) be positive with \(H(P)>C_k\log(2d)\). Discard the denominators of every shorter point on the rational line of \(P\), and choose any \(k\) further points \(W_i\ne\pm P\) with \(0<H(W_i)\le H(P)\). There is a prime \(p\equiv1\bmod3\), \(p\nmid d\), occurring to exponent exactly one in \(q(P)\) and occurring in none of those denominators. The prime can depend on the list.

The bounded-degree input can throughout be replaced by ordinary Vojta with empty boundary for rational points over **fixed number fields**. The descent below uses a threefold and surfaces arising from fixed exceptional curves. The constants are independent of the changing cubic field and of the rational rank.

If \(q(P)\) has at most \(k\) distinct prime factors, **one prime works against the entire rational group at once**. In particular, at one \(n=dm^3\) the number of unordered positive representations whose reduced denominator has at most \(k\) prime factors satisfies
\[
 U_{\le k}(n)\le \#\{p\mid m:p\equiv1\bmod3,\ p\nmid d\}+O_k(1).       \tag{1}
\]
The same bound applies to their distinct heights. The coefficient of the prime count is one for every \(k\). The generally unbounded number of prime factors in an *individual* denominator is the restriction in (1). Without \(abc\), the argument supplies prime-power witnesses, including the finite-list assertion, under the indicated Vojta conjecture alone.

## An inequality for every independent pair

For every \(\epsilon>0\), the bounded-degree conjecture gives, for all independent rational \(P,W\) on all the twists,
\[
 \log\gcd(q(P),q(W))
 \le \epsilon\bigl(H(P)+H(W)\bigr)+C_\epsilon\log(2d).                 \tag{2}
\]
There is no exceptional pair left in (2). Use the conjectural inequality \(h_K\le\epsilon h_A+c\,d_{\mathbb Q}(x)+O(1)\) off a proper closed subset for each fixed degree bound, with ample \(A\) and normalized logarithmic field discriminant \(d_{\mathbb Q}(x)\). Any fixed discriminant coefficient suffices here, even one depending on the test variety and \(\epsilon\). [Vojta, §24](https://math.berkeley.edu/~vojta/cime/cime.pdf#page=88) · [Bounded-degree formulation and the discriminant coefficient](https://doi.org/10.1017/S0305004124000392)

Work on the fixed curve \(E:Y^2-Y=X^3\). For \(P=(a/q,b/q)\) the scaled isogeny image \(P'\) has coordinates \((-ab/(d^{2/3}q^2),a^3/(dq^3))\), using the real cube root. Its canonical height is \(H(P)\). Both coordinates of \(P'\) and \(W'\) lie in the *same* field \(\mathbb Q(\sqrt[3]d)\), regardless of their denominators. Blow up the single point \((O,O)\) of \(E^2\) and denote the exceptional curve by \(D\). The canonical divisor on this fixed surface is linearly equivalent to \(D\). The height \(h_D\) is the sum of local minima of the two local heights of \(O\), up to \(O(1)\). One may take \(\tfrac12\log^+|X|_v\) as a Weil function because \(X\) has pole divisor \(2O\). At finite \(p\) this gives \((v_p(q(P))+v_p(d)/3)\log p\) at \(P'\), using coprimality of \(ab\) with \(dq\) where a pole occurs. The archimedean terms are nonnegative. Thus
\[
 h_D(P',W')\ \ge\ \tfrac13\log d+\log\gcd(q(P),q(W))-O(1).
\]
An ample height upstairs is at most \(C(1+H(P)+H(W))\) off \(D\). Indeed, a high multiple of the product polarization pulled back from \(E^2\), minus \(D\), is ample, and \(h_D\) is bounded below off \(D\). The discriminant of the pure cubic field divides the discriminant of \(x^3-d\), of absolute value \(27d^2\), for \(d>1\). The case \(d=1\) has trivial extension. This proves (2) outside the image of the exceptional set in Vojta's inequality. [Weil heights of subschemes and blowups](https://arxiv.org/abs/math/0407415) · [Height and denominator normalization](geometry.md)

The image to check is a fixed finite union of points and curves. The point components and singular points have bounded height. Normalize each curve over a fixed field \(K\) defining all components and containing \(\zeta_3\). At a nonsingular pair its lift is defined over \(K(\sqrt[3]d)\). Its normalized discriminant is \(O_K(\log(2d))\) by the relative discriminant bound for the same polynomial and the discriminant tower formula. On each component of genus at least two, use the bounded-degree conjecture on its normalization with \(A=K_C\) and error coefficient \(1/2\). It gives \(h_{K_C}\ll_K\log(2d)\), including the finitely many exceptional points after enlarging the constant. This height dominates the restricted product polarization up to a fixed factor and additive constant. There is no rational curve in \(E^2\).

A genus-one component is an elliptic subgroup translate and satisfies \(f(P',W')=T\), where \(f(R,S)=\alpha R+\beta S\) and \(\alpha,\beta\in\mathbb Z[\zeta_3]\) are fixed and not both zero. This follows by taking the quotient by the subgroup and an isogeny of that quotient to \(E\). If \(T\ne O\), the inclusion \((O,O)\subset f^{-1}(O)\) bounds \(h_D(P',W')\) by \(h_O(T)+O_f(1)\). If \(T=O\), conjugate the relation using reality of \(P',W'\). Writing the coefficients in the basis \(1,\zeta_3\) and subtracting the conjugate gives an integer dependence after applying the conjugate of \(\zeta_3-\bar\zeta_3\), or gives an integer relation immediately when both coefficients are rational. The isogeny preserves rational independence. This exhausts the exceptional set and proves (2), also for mixed-sign competitors.

## Obtaining the same estimate from ordinary Vojta

Let \(K\) be a fixed number field containing \(\zeta=\zeta_3\), let \(V/K\) be smooth and projective, and let \(g\) be a \(K\)-automorphism with \(g^3=1\). Fix an ample divisor \(B\) on \(V\). For a positive cube-free integer \(d\), put \(\alpha=\sqrt[3]d\). Consider \(R\in V(K(\alpha))\) for which \(\sigma R=gR\) if \(\sigma\alpha=\zeta\alpha\) generates the cubic extension. When \(\alpha\in K\), simply take \(R\in V(K)\). Under ordinary empty-boundary Vojta over \(K\), for each \(\epsilon>0\) there is a fixed proper closed \(Z_V\subset V\) such that
\[
          h_{K_V}(R)\le \epsilon h_B(R)+C_{\epsilon,V,K}\log(2d)
                         \qquad (R\notin Z_V).                         \tag{3}
\]

To prove this, take a smooth projective resolution \(X\) of
\[
   (V\times\mathbb P^1)/\langle (R,z)\longmapsto(gR,\zeta z)\rangle
\]
which is an isomorphism on the smooth quotient over \(z^3\ne0,\infty\). On this open the quotient map is finite étale: the action is free on the second coordinate. Use \(x(R,z)\) for the induced point of \(X\). For an ample \(A\) on \(X\), on this open one has
\[
 \begin{split}
 h_{K_X}(x(R,z))&=h_{K_V}(R)+O(1+h(z)),\\
 h_A(x(R,z))&\le C(1+h_B(R)+h(z)).
 \end{split}
\]
For the first comparison resolve the graph over \(V\times\mathbb P^1\), leaving the open unchanged. The pullbacks of \(K_X\) and \(K_{V\times\mathbb P^1}\) agree there by étaleness. Their difference is represented by a divisor supported above 0 and \(\infty\). Its coefficients in absolute value are bounded by a fixed multiple of the total pullback of these two fibers, since each vertical component appears in that pullback with positive multiplicity. Heights of effective divisors are bounded below off their supports. This bounds the difference in both directions by \(O(1+h(z))\), also absorbing \(h_{K_{\mathbb P^1}}(z)\). The second comparison is the height upper bound for the rational map from the product, or follows by expressing its projective coordinates as homogeneous polynomials on charts. [Height functoriality and subscheme heights](https://arxiv.org/abs/math/0407415)

For every nonzero rational \(c\), \(x(R,c\alpha)\) is \(K\)-rational by diagonal equivariance. Apply ordinary Vojta on \(X\) with parameter \(\epsilon/C\). Pull its exceptional set back on the open and take its closure \(Z\) in \(V\times\mathbb P^1\). The locus \(Z_V\) of \(R\) whose entire fiber is contained in \(Z\) is proper and closed. Every other fiber meets \(Z\) in at most a fixed \(D\) points, by taking defining multihomogeneous equations. Some \(1\le c\le D+1\) avoids them. The bound \(h(c\alpha)\le\frac13\log d+\log(D+1)\) proves (3). In particular avoiding the exceptional set increases the additive constant without multiplying \(h_B(R)\) by the height of a group endomorphism.

Take \(V=\operatorname{Bl}_{(O,O)}E^2\) and let \(g\) be induced by \((X,Y)\mapsto(\zeta X,Y)\) in both factors. The scaled pair in the preceding section has exactly the required Galois action, and the blowup lift is equivariant. Since \(K_V\) is the exceptional divisor, (3) and the local height computation prove (2) away from a fixed finite union of curves and points in \(E^2\).

For the exceptional curves enlarge \(K\) once, so that all components and their normalizations are defined there. A point on a component \(C\) with \(gC\ne C\) and \(\alpha\notin K\) also belongs to \(g^{-1}C\), since its Galois conjugate belongs to \(C\). These intersections are finite. If \(\alpha\in K\), genus at least two gives finitely many \(K\)-rational points by Faltings. On a \(g\)-stable component of genus at least two, apply (3) to its normalization with \(B=K_C\) and \(\epsilon=1/2\); \(g\) lifts to that normalization. This bounds its canonical-divisor height by \(O(\log(2d))\) away from finitely many points, and hence bounds the heights of both projections by the same order. The genus-one translates, singularities, and isolated points are disposed of exactly as in the preceding section, for any \(d\). This proves (2) for **every independent pair**, including signed competitors, under fixed-field ordinary Vojta alone.

## How much of a denominator is new on its own line?

Put \(t=\log(2d)\). In positive rank write \(P=[j]G\), with \(j\ge1\) and \(G\) the generator, up to sign, of the saturated rational line. Positive-rank twists in this family have trivial rational torsion. Split primes mean primes \(1\bmod3\). There are absolute \(c>0\) and \(C\) such that for \(Y>Ct\) the full split prime powers \(p^e\parallel q(P)\) whose underlying prime first occurs at index \(j\) have total logarithm at least \(cY\). Under \(abc\), this still holds retaining **only** \(e=1,\ p\nmid d\). One can take \(c=1/12\) in both assertions, after enlarging \(C\).

Indeed \(Y=\tfrac13\log d+\log q(P)+O(1)\) for a positive point, and \(\log q(R)\le H(R)-\tfrac13\log d+O(1)\) at every other affine point. The nonsplit part \(q_-\) satisfies \(q_-^3\mid3(a+b)\), and \((a+b)^3\le4dq^3\). Hence the logarithm of the split part is at least \(2Y/3-O(t)\). For each split \(p\mid q(P)\), the indices \(h\) with \(p\mid q([h]G)\) form the multiples of an integer \(j_p\mid j\), by the denominator subgroup property. If \(j_p<j\), choose a prime \(\ell\mid j/j_p\). On \(E'_d:Y^2-dY=X^3\) the isogeny image of \([j/\ell]G\) is in the formal group at \(p\). Its formal depth equals the denominator exponent. The formal logarithm is an isometry on the first formal subgroup for \(p\ge7\), including on the integral model at a bad split prime. Multiplication by \(\ell\) therefore raises the depth by \(v_p(\ell)\). Summing over old primes gives
\[
 \sum_{j_p<j}v_p(q(P))\log p
 \le \sum_{\ell\ {\rm prime},\,\ell\mid j}\log q([j/\ell]G)+\log j
 \le Y\sum_{\ell\ {\rm prime}}\ell^{-2}+O(\log(2j)).
\]
The sum on the left is over split primes of \(q(P)\). The prime-square reciprocal sum is at most \(1/4+\sum_{i\ge1}(2i+1)^{-2}=\pi^2/8-3/4<0.484\). Also \(j^2\ll Y/t\) by the lower height bound on \(G\). Subtracting leaves the claimed margin. [Formal denominator filtration and height lower bound](geometry.md) · [Elliptic formal logarithm, Chapter IV](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For the square-free assertion apply \(abc\) with exponent \(1+\delta\), \(\delta=1/200\), to the coprime equation \(a^3+b^3=dq^3\). Since \(ab\le d^{2/3}q^2\), it yields
\[
 \log(q/\operatorname{rad}q)
 \le \frac{3\delta}{1+\delta}\log q
   +\left(\frac53-\frac1{1+\delta}\right)\log d+O_\delta(1).
\]
All prime powers of exponent at least two together cost at most \(2\log(q/\operatorname{rad}q)\). After removing them, the primes dividing \(d\) cost at most \(\log d\). The remaining coefficient of \(Y\) before the lower-order terms is at least \(2/3-0.484-6/201>0.15\). This proves the assertion at \(c=1/12\).

## The finite list and the count at one integer

Let \(V(P)\) be the product of the retained primes of exact exponent one. It has \(\log V(P)\ge cY\) and no prime of it occurs earlier on the line. If \(k\) independent-of-\(P\) competitors covered these primes, then
\[
 cY\le\sum_{i=1}^k\log\gcd(q(P),q(W_i))
       \le k(2\epsilon Y+C_\epsilon t).
\]
Take \(\epsilon=c/(8k)\) and then \(Y>C_k t\). This contradicts the display. Competitors on the line have already been accounted for, including all lower indices at once.

If \(V(P)\) has at most \(k\) prime divisors, one of them has \(\log p\ge cY/k\). Inequality (2) excludes *every* independent competitor of height at most \(Y\) at this prime. The only tied points on the line are \(\pm P\). Thus this one prime witnesses a unique unsigned minimum in the full rational group. This conclusion also holds whenever the largest \(k\) factors of \(V(P)\) carry any fixed positive fraction of \(Y\), with a corresponding change in \(C_k\).

At one integer each such high positive sign-pair can be assigned a different prime of \(m\). The low positive points \(H(P)\le C_k t\) number \(O_k(1)\) by the rational degree-one fourfold case of Vojta already proved in the project. This proves (1). With full powers use \(\log p^e\) in the same argument. A winning level \(p^e\) then has its unique unsigned minimum, and assigning distinct levels gives \(\Omega(m)+O_k(1)\) without \(abc\) for the bounded-support points. [Small-height bound on a whole twist](high-rank.md#what-does-ordinary-vojta-imply-on-this-family)

## An integer which needs two primes simultaneously

At \(d=114589=19\cdot37\cdot163\), the following points are primitive in their displayed homogeneous coordinates:
\[
 P=(719,1656)/35,\qquad W_1=(3,340)/7,\qquad W_2=(467,658)/15 .
\]
Cubing verifies the same core in all three rows. They represent the same integer with multiplier \(m=105\). Both \(W_i\) are strictly shorter than \(P\). Indeed on positive points the deviation of \(H-\tfrac13\log d-\log q\) ranges over an interval of width at most \(\tfrac14\log3+\tfrac1{12}\log(27/16)<\log(35/15)\). The primes 5 and 7 of \(q(P)\) already occur, one in each competitor.

Nevertheless **their joint divisibility singles out \(P\) up to sign among all points of height at most \(H(P)\)**. For any point \(W\) whose denominator is divisible by 35, the exact lower bound in (3) of the linked height note implies that \(q(W)\ge70\) puts it strictly above \(P\). At \(q=35\) the only primitive signed solution, up to interchange, is \((719,1656)\). To check it, set \(N=4913003375=d\cdot35^3\). Test the divisors \(s\mid N\) with \(s>0,\ s^3\le4N\) for \(4N/s-s^2=3z^2\), \(z\equiv s\bmod2\), \(\gcd((s-z)/2,(s+z)/2)=1\). Only \(s=2375,\ z=937\) survives. This includes mixed signs. Also \(H(P)<4(\tfrac13\log d-\tfrac14\log3)\), so \(P\) is indivisible in its rational group and both shorter competitors are independent of \(P\). [Exact global and positive height intervals](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

The theorem leaves the case where an unbounded number of different shorter independent competitors cover the prime factors, each contributing a small fraction. The constants depend on the number \(k\) of competitors. A uniform rate as \(k\) grows with the multiplier remains open.

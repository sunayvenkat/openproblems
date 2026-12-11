# Prescribed ratios of primitive coordinate sums

Let \(u=(u_1,\ldots,u_k)\) be distinct positive integers in a specified order with \(\gcd(u_1,\ldots,u_k)=1\), and put \(U=\max_i u_i\). An occurrence at \(N\) is an integer \(m>0\) for which each \(s_i=m u_i\) is the coordinate sum of a coprime positive pair at \(N\). Each \(s_i\) determines its unordered pair. Write \(T_N(u)\) for the number of occurrences. All constants below that are described as absolute are independent of the ratios.

## Three sums at one input

For \(k=3\) put \(A=3u_1u_2u_3,\ e_i=A u_i^3\), and form the elliptic curve
\[
       E_u:\quad y^2=(x-e_1)(x-e_2)(x-e_3).
\]
There are absolute constants \(B,C\) such that
\[
   N\ge (2U)^B \quad\Longrightarrow\quad
   T_N(u)\le C^{1+\operatorname{rank} E_u(\mathbb Q)}.                \tag{1}
\]
In particular, uniformly for every \(u,N\),
\[
             T_N(u)\le \exp\!\left(O\!\left(
                    \frac{\log(2U)}{\log\log(3U)}\right)\right).      \tag{2}
\]
For ratios of size at most \((\log(2N))^a\), with fixed \(a\), the multiplicity is \((\log(2N))^{o(1)}\). For any fixed ratios there is an absolute-in-\(N\) bound. These estimates allow arbitrarily many small prime factors of \(N\) and arbitrary rank of the original cubic twist.

Let \(t_i>0\) be the difference between the larger and smaller summand of row \(i\). An equal primitive pair occurs only at \(N=2\), which cannot supply three sums. Set \(T=4N/m^3\). The identities \(T=u_i^3+3u_i(t_i/m)^2\) give a rational point
\[
          R_m=(A T,\ 3A^2t_1t_2t_3/m^3)\in E_u(\mathbb Q).
\]
Its \(x\)-coordinate recovers \(m\) at fixed \(N\), and \(y>0\). Also \(u_i^3<T<4u_i^3\) for every \(i\), since each pair has positive unequal coordinates.

We use the canonical height normalized by \(\hat h(R)=\frac12h(x(R))+O_{E_u}(1)\). In this family the error is \(O(\log(2U))\) with an absolute implied constant. Indeed the integral homogeneous polynomials of degree four giving \(x(2R)\) have coefficients polynomial in the \(e_i\) and have nonzero resultant since the roots are distinct. Their coefficient sizes and the sizes of all Bézout coefficients for the resultant are bounded by fixed powers of \(2U\). The resultant identities bound the common divisor after substitution of coprime coordinates, and also bound the archimedean loss. Thus \(h(x(2R))=4h(x(R))+O(\log(2U))\). Telescoping gives the assertion, including torsion with \(h(\infty)=0\). [Cremona, Prickett and Siksek, height differences](https://johncremona.github.io/papers/CPS.pdf)

At \(p^e\parallel N\), away from 3 the exponent of \(p\) in each \(s_i\) is either \(0\) or \(e\). At 3 the common exponent is \(e-1\), and at 2 it is \(e\) if \(N\) is even. These facts follow from \((a+b)(a^2-ab+b^2)=N\) and \(\gcd(a+b,a^2-ab+b^2)\mid3\) for a primitive pair. In particular \(2,3\nmid u_1u_2u_3\) for every realized pattern. If a prime divides the product of the \(u_i\), some \(u_j\) is a unit there, so \(p\nmid m\), and \(p^e\) divides at least one \(u_i\).

For \(p\ge5\) not dividing the \(u_i\) assign one of three local labels. If \(p\mid m\), then \(v_p(m)=e\) and \(v_p(x(R_m))=-2e\). The label is the origin with formal parameter of valuation at least \(e\). If \(p\nmid m\), then \(x(R_m)\equiv0\bmod p^e\) and \(y(R_m)\) reduces to one of the two square roots of \(-e_1e_2e_3\bmod p^e\). These are units, hence define smooth points modulo \(p\), including when the displayed cubic has bad reduction elsewhere. Two points with the same label have difference in the elliptic formal group at depth \(e\). For the two affine labels this follows from equality of their reductions modulo \(p^e\) in the smooth group locus. Equivalently, lift the corresponding point above \(x=0\) by Hensel's lemma and translate it to the origin. At 2 every occurrence is in the formal subgroup at depth \(\max(0,e-1)\) when this depth is positive, and at 3 at depth \(\max(0,e-2)\), by \(x=4AN/m^3\).

Give a regular prime the weight \(e\log p\), the exceptional primes 2 and 3 their indicated depths times \(\log p\), and primes dividing the \(u_i\) weight zero. The total weight is at least \(\log N-3\log U-\log18\). If the labels of two different points agree at primes of total weight \(W\), their difference has square-root denominator divisible by the product of those prime powers. Thus its canonical height is at least \(W-O(\log(2U))\). All \(R_m\) themselves have height \(O(\log(2N)+\log(2U))\).

Among \(l\) points the mean weight of agreements on distinct pairs is at least \((l-3)/(3(l-1))\) times the total, by Cauchy–Schwarz on at most three labels at each prime. For \(l\ge6\) this is at least one fifth of the total. Choose \(B\) sufficiently large. A ball of radius \(c\sqrt{\log N}\), for a small absolute \(c>0\), can then contain at most five \(R_m\), with torsion identified in the height norm. Indeed the diameter bound for squared distances contradicts the mean lower bound. The full ball of radius \(O(\sqrt{\log N})\) in the real Mordell–Weil space is covered by \(C^{1+\operatorname{rank}E_u(\mathbb Q)}\) such balls by volume comparison. This proves (1).

Full rational 2-descent on \(E_u\) bounds its rank by \(O(1+\omega(\Delta_u))\), where
\[
                \Delta_u=6\prod_i u_i\prod_{i<j}|u_i^3-u_j^3|.
\]
In fact the two independent square classes of the coordinates \(x-e_i\) can be supported only at primes of \(\Delta_u\) and the sign: at a different prime, a pole has even valuation and two different factors cannot both have positive valuation. The same support assertion holds at a two-torsion point by the usual limiting formula. Since \(\Delta_u\le (2U)^{O(1)}\), its prime count is \(O(\log(2U)/\log\log(3U))\) by the primorial bound. If \(N<(2U)^B\), the elementary bound \(T_N(u)\le\tau(N)\) and the uniform maximal-order divisor bound give (2) directly. [Silverman and Tate, Chapter III](https://www.math.brown.edu/johsilve/RPECHome.html)

## Across all inputs a triple can recur infinitely often

Suppose \(u\) occurs at least once and let \(r=\operatorname{rank}E_u(\mathbb Q)\). If \(r=0\), only finitely many inputs can realize it. If \(r>0\), the number of **distinct** integers \(N\le X\) with \(T_N(u)>0\) is
\[
                              \asymp_u(\log X)^{r/2}.                 \tag{3}
\]
Infinitely many cube-free parts occur in this latter case.

For every occurrence the square-root denominator of \(x(R_m)\) is \(m/c_m\) with \(c_m\mid6\). At primes dividing \(m\) this follows from the valuations above. The remaining primes produce no denominators. Thus \(h(x(R_m))=2\log m+O(\log(2U))\), since \(x=A T\) lies between \(1\) and \(4A U^3\). This gives the thin height interval
\[
                     \hat h(R_m)=\tfrac13\log N+O(\log(2U)).         \tag{4}
\]
For a given rational point the value of \(T\) recovers the three positive \(t_i/m\) and hence the rational slopes. Primitivity fixes the scale. Lattice counting in the height ball gives the upper bound in (3).

For the lower bound take a point \(R_0\) of an actual occurrence and any point \(R=(x,y)\) in \(R_0+2E_u(\mathbb Q)\). Descent gives the same square classes of \(x-e_i\) as at \(R_0\). On a sufficiently small open real arc about \(R_0\), with \(y>0\), take
\[
           v_i=\sqrt{(x-e_i)/(3A u_i)}>0,\qquad
           a_i'=(u_i+v_i)/2,\quad b_i'=(u_i-v_i)/2.
\]
All \(a_i',b_i'\) are positive rational numbers and have the same sum of cubes. A common scale gives three primitive integer pairs precisely when \(\min(v_p(a_i'),v_p(b_i'))\) is independent of \(i\) at every prime \(p\). At \(p\nmid6\prod u_i\) this is automatic. If \(T=x/A\) is integral, all \(v_i\) are integral, and the unit \(u_i\) precludes positive gcd valuation. At a pole of \(T\), all \(v_i\) have the same negative valuation. At the finitely many remaining primes the seed satisfies the equality, which persists in a small \(p\)-adic neighborhood of the seed. The sign of a square root merely swaps two entries. The local conditions thus hold on a coset of a finite-index subgroup of \(2E_u(\mathbb Q)\), by compactness of \(E_u(\mathbb Q_p)\). After scaling, the common scale is an integer because all \(s_i=m u_i\) are integers and \(\gcd_i u_i=1\).

When \(r>0\), the real identity component is a circle; a nontorsion multiple in the finite-index subgroup is dense in it. Restrict to the seed's component. Finitely many translates of the open arc by such multiples cover the component. They change the height norm by bounded amounts. Counting this lattice coset in a height ball therefore gives \(\gg_u(\log X)^{r/2}\) points producing inputs at most \(X\), by (4). Their multiplicity per input is bounded by (1), with bounded \(N\) absorbed. Finally, for fixed cube-free \(d\) the points lie on the cyclic cover \(z^3=x/(4Ad)\) of \(E_u\), since \(x=4Ad(q/m)^3\). The function \(x\) has two simple zeros and a double pole, so the cover has genus four by Riemann–Hurwitz. Faltings gives only finitely many occurrences for each \(d\). [Faltings, finiteness theorems](https://doi.org/10.1007/BF01388432)

There is a further restriction within a single input. For every fixed \(u\) and all sufficiently large \(N\), two different occurrences give points independent modulo torsion on \(E_u\). If they lay on one rational line with distinct absolute lattice coordinates, their heights would differ by \(\gg_u\sqrt{\log N}\) using the positive minimum of the fixed Mordell–Weil lattice and (4). If the absolute coordinates agree, the two points differ by a sign and a rational torsion translation \(D\). Sign alone gives the same \(m\). For \(D\ne O\), the quotient \(x(P+D)/x(P)\) would be a rational cube, by \(x=4AN/m^3\). The cyclic cubic cover defined by this quotient has genus at least two. Indeed the support of \({\rm div}(x)\) modulo three consists of \(O\) and the two points above \(x=0\), all with coefficient one modulo three. The latter points have \(y^2=-27(u_1u_2u_3)^6<0\). Translation by \(D\ne O\) rational cannot stabilize that set, as it would have to send \(O\) to a different rational member. Thus the cover is ramified, and Riemann–Hurwitz applies. Faltings and finiteness of rational torsion leave only finitely many exceptional pairs. In particular, rank one gives \(T_N(u)\le1\) eventually. This finiteness argument supplies no numerical threshold.

Vojta's primitive pairs \((517,2468),(709,2456),(1733,2152)\) at \(15\,170\,835\,645\) have \(m=15\) and \(u=(199,211,259)\). The seed has infinite order. Reduction at 11 and 17 bounds the torsion order by four, and all four points of order dividing two are already visible. A 2-descent gives a rank upper bound of two. Hence (3) gives between \(\gg\sqrt{\log X}\) and \(\ll\log X\) distinct inputs up to \(X\) with these three prescribed ratios. Tripling the seed point on \(E_u\) produces another occurrence at a 117-digit input. The verifier reconstructs all six positive coordinates and checks their gcds and sums of cubes. [Silverman, §3, recording Vojta's example](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf#page=7) · [Rank upper bound and integer verifier](../code/check_829_sum_ratio_patterns.gp)

A second triple gives an exact order of growth. At \(N=24\,641\,518\,275\,703\) the three pairs are \((3687,29080),(4575,29062),(15039,27694)\). Their normalized sums are \(u=(32767,33637,42733)\). Here the rational seed has infinite order and a 2-descent gives a rank upper bound of one. Thus exactly this pattern occurs on \(\asymp_u\sqrt{\log X}\) distinct inputs up to \(X\), and at most once per input for every sufficiently large \(N\). [Catalogue of primitive triples, entry 9](https://oeis.org/A023050/b023050.txt) · [Exact seed and rank check](../code/check_829_sum_ratio_patterns.gp)

An exact rank-two example has the small ratios \(61:79:91\). At
\[
 N=638814646554873885716347,\qquad m=1500223
\]
the primitive pairs are \((86117088,5396515),(84281686,34235931),(70830330,65689963)\). Thus (3) gives \(\asymp\log X\) **distinct** integers \(N\le X\) realizing these three ratios. On the model
\[
 H:\quad Y^2=X^3-1481341852473563350452X+398841854880699930439620121696
\]
given by \(x=9X+646212387639,\ y=27Y\), take
\[
\begin{aligned}
 P &=(-5341389474699642/935089,\ 2663131613950831896803840/904231063),\\
 Q &=(62678322873530/361,\ 483895681772543736696/6859).
\end{aligned}
\]
The group orders at the good primes \(11,23,71\) are \(8,24,84\). Thus rational torsion has order prime to three. At 23, \([8]P=(18,14)\) and \([8]Q=O\). At 71, \([28]P=O\) and \([28]Q=(54,62)\). The two nonzero reductions have order three. If \(aP+bQ\) is torsion, multiplying by 8 at 23 and by 28 at 71 kills its reduction, because its order is prime to three. Both \(a,b\) are consequently divisible by three. Dividing the coefficients gives another relation modulo torsion, proving independence by descent. A rational 2-descent gives rank at most two. On the original model the seed above is \(P-Q\) translated by \((e_1,0)\) after the change of coordinates. [Integer, rank, and finite-field certificate](../code/check_829_sum_ratio_patterns.gp)

For a reproducible upper bound use the two square classes \(X-r_1,X-r_2\) of the coordinates on \(H\), where its three roots in order are \(-38622126088,269256806,38352869282\). At a vanishing factor use the product of its differences from the other roots. Both global classes are supported on \(-1,2,3,5,7,13,61,79,379,5851,7237\), from the discriminant and the parity of every good-prime valuation. Start with the 22 binary coordinates. Imposing local conditions successively at infinity and at the ten displayed primes leaves dimensions \(21,18,16,14,12,10,8,6,5,4,4\). To compute each local image put \(T_i=(r_i,0)\). The point \(T_1\) spans at infinity. At 2 use \(T_1,T_2,Q\), at 5 use \(T_1,P\), at 5851 use \(T_1,Q\), and at the other odd primes use \(T_1,T_2\). The verifier checks that their local square classes attain the full dimensions, respectively one at infinity, three at 2, and two at odd primes. These dimensions follow from full rational two-torsion and the local index of doubling on the open formal subgroup. The global group \(H(\mathbb Q)/2H(\mathbb Q)\) therefore has dimension at most four. Its dimension is the rank plus two, giving the upper bound used above. [Full square-class matrices and reduction checks](../code/check_829_sum_ratio_patterns.gp)

## A fixed ratio of two coordinate sums on one twist

Let \(d\) be cube-free and \(r_d=\operatorname{rank}F_d(\mathbb Q)\), where \(F_d:a^3+b^3=d\). For any two distinct coprime \(u,v>0\), there is an absolute \(C\) with
\[
                      \sum_{q\ge1}T_{dq^3}(u,v)\le C^{1+2r_d}.
\]
The constant is uniform in the ratio, including when its numerator and denominator have arbitrarily many prime factors.

Here is a common proof of this estimate and a restriction on triples. Let \(f:E\to\mathbb P^1\) be a degree-two function on a rational elliptic curve. For \(c\in\mathbb Q^\times\), suppose the branch set of \(f\) differs from that of \(cf\). The curve \(f(P)=c f(Q)\) inside \(E^2\) is geometrically irreducible. Over the rational function field its two quadratic extensions have different branch sets and therefore intersect trivially. Over an algebraic closure each branch value has inertia two, including a branch value shared by the covers, because the local field in characteristic zero has only one ramified quadratic extension with algebraically closed residue field. If the union has \(b\) elements, Riemann–Hurwitz gives genus \(b-3\ge2\) for the normalization. Each projection to \(E\) has degree two, giving degree four under the product principal polarization. The image contains no translate of a positive-dimensional abelian subvariety since its normalization has genus at least two. Uniform Mordell–Lang bounds its rational points by \(C^{1+2\operatorname{rank}E(\mathbb Q)}\), uniformly in \(f,c,E\). [Gao, Ge and Kühne, Theorem 1.1](https://pmihes.centre-mersenne.org/articles/10.5802/pmihes.26/)

On \(F_d\) take \(f(a,b)=a+b\). For \(s=f(a,b)\), the equation is \((a-b)^2=(4d-s^3)/(3s)\). Its four branch values are zero and the three cube roots of \(4d\). Multiplication by \(u/v>0\), \(u\ne v\), moves all three nonzero branch values. The resulting curve has genus four. An occurrence maps to the two rational points obtained by dividing the integer coordinates by \(q\), with the smaller coordinate first in each pair. Primitivity recovers \(q\) as the common denominator and hence also recovers \(m\). This proves the estimate.

For a fixed triple \(u\) with auxiliary rank \(r=\operatorname{rank}E_u(\mathbb Q)\), fix any rational dilation \(\lambda>1\). Over **all** integers \(N\) together the number of simultaneous occurrences of \(m u\) and \(\lambda m u\) is at most \(C^{1+2r}\), independently of \(\lambda\). Indeed their two auxiliary points satisfy \(x(R_m)=\lambda^3 x(R_{\lambda m})\). The branch values for \(x\) are \(\infty,e_1,e_2,e_3\); the finite positive set changes under multiplication by \(\lambda^3\). Apply the same product argument. The points recover the primitive scales as in (3). Thus adding any specified dilation to a triple yields a total bound depending only on the rank attached to the original triple, even when two of the new sums coincide with old sums.

## Four sums have uniformly bounded total multiplicity

For four distinct \(u_i\), over **all** inputs at once the total number of occurrences satisfies
\[
                  \sum_{N\ge1} T_N(u)\le C^{1+\omega(\Delta_u)},       \tag{5}
\]
with \(\Delta_u\) defined by the same product over four indices. Qualitative finiteness was known in the notes for a common primitive normalization of the eight coordinates. The estimate here also holds with that normalization, by the same uniqueness of the scale. [Earlier four-ratio finiteness proof](triples-and-divisor-products.md#four-prescribed-ratios)

The normalized curve with function field generated by \(v_i^2=(T-u_i^3)/(3u_i)\) is the degree-16 cover of the \(T\)-line branched at the four distinct \(u_i^3\) and infinity, with inertia two. Independence of the four square classes follows at their four finite simple roots. It has genus five. For each three-element or four-element subset \(I\) there is a quotient
\[
                  w^2=\prod_{i\in I}(T-u_i^3)/(3u_i).
\]
Its genus is one. Its Jacobian has full rational 2-torsion, from the differences of its rational branch points, and good reduction away from \(\Delta_u\). Indeed the leading coefficient is a local unit and the branch points remain distinct at those odd primes. The five quotient maps give an isogeny decomposition of the genus-five Jacobian over \(\mathbb Q\). The five elliptic differentials pull back to distinct characters of the sign-change group, and exhaust the five-dimensional space of differentials. Full 2-descent therefore bounds the total rank by \(O(1+\omega(\Delta_u))\). Equivalently each quotient contributes at most two quadratic characters unramified away from \(\Delta_u\), per generator of the square classes of \(\mathbb Q\) so supported. Uniform Mordell–Lang in genus five now gives (5), since an occurrence supplies a rational base point and every rational point gives at most one primitive scale on the positive arc. [Stoll, diagonal genus-five curves](https://mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf) · [Dimitrov, Gao and Habegger](https://annals.math.princeton.edu/2021/194-1/p04)

Consequently over **every** \(N\) together, the number of ordered positive primitive quartets whose sums satisfy \(\max s_i/\gcd_i s_i\le Y\) is \(O(Y^4(\log(2Y))^c)\), for an absolute \(c\). To sum (5), factor each difference into \( (u_i-u_j)(u_i^2+u_i u_j+u_j^2)\). Hölder reduces the average to a fixed moment of \(K^{\omega(|F|)}\) for one factor \(F\) at a time. For a single variable or a nonzero difference its average over the box is a power of \(\log(2Y)\), by the elementary divisor moments. For the quadratic factor the number of pairs of a given value \(b\) is at most \(6\tau(b)\), by unique factorization in the Eisenstein integers. Summing \(6\tau(b)K^{\omega(b)}\) to \(3Y^2\) costs \(O_K(Y^2(\log(2Y))^{O_K(1)})\). For example, each summand without the six is at most the ordered \(J\)-fold divisor function for an integer \(J\ge 2\max(1,K)\), as checked on prime powers. This proves the claimed average.

In particular, allowing normalized four-sum ratios as large as a fixed power of \(\log X\) still gives only a fixed logarithmic power of occurrences over all inputs up to \(X\). A single input can have widely separated ratios. Controlling their number remains necessary for the uniform primitive estimate.

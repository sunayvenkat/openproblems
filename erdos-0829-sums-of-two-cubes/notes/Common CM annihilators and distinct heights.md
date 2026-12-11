# Common CM annihilators and distinct heights

Write \(n=dm^3\) with \(d>0\) cube-free, \(t=\log(2d)\), and let \(m_+\) be the part of \(m\) at primes congruent to \(1\bmod3\). Write \(E'_d:y^2-dy=x^3\), \(\phi(x,y)=(-xy,x^3)\), \(H(P)=\widehat h(\phi P)\), \(K=\mathbb Q(\omega)\), and \(\mathcal O=\mathbb Z[\omega]\), where \(\omega^2+\omega+1=0\). The automorphism \([\omega]\) multiplies the abscissa by \(\omega\).

## A restriction on the clearing multiplier in arbitrary rank

Assume ordinary Vojta with empty boundary over fixed number fields as in the [independent-pair argument](Which%20shorter%20points%20can%20cover%20a%20denominator.md#obtaining-the-same-estimate-from-ordinary-vojta). Let \(G_1,G_2\) be independent rational points on \(F_d\) and let \(0\ne\alpha_1,\alpha_2\in\mathcal O\). Take any finite collection of distinct good split primes \(p\nmid 3d\) and positive integers \(e_p\). At each \(p\) choose **one** of the primes of \(K\) over it, using the same choice for the two points. Suppose both \([\alpha_i]\phi(G_i)\) lie in formal level \(e_p\) at this place. Then, uniformly in the two scalars, the rank and the choice of places,
\[
 \sum_p e_p\log p
 \le \epsilon\big(N(\alpha_1)H(G_1)+N(\alpha_2)H(G_2)\big)
          +C_\epsilon t.                                                \tag{1}
\]
Here \(N(a+b\omega)=a^2-ab+b^2\). In particular a split Eisenstein prime above a rational prime \(\ell\) costs \(\ell\) in (1). Applying the rational multiplication-by-\(\ell\) map would cost \(\ell^2\).

To prove (1), scale \(E'_d\) to the fixed \(E:y^2-y=x^3\) over \(K(\sqrt[3]d)\). For each of the two resulting points \(R_i\), cubic Galois conjugation acts by the same fixed CM automorphism as for \(\phi(G_i)\), since every \([\alpha_i]\) is defined over \(K\) and commutes with that automorphism. Apply the ordinary-Vojta descent on the blowup of \(E^2\) at \((O,O)\). Its exceptional height is at least \(\tfrac12\sum_p e_p\log p-O(1)\). Good reduction and \(p\nmid d\) make the scaling a local unit, so the finite local minimum is at least \(e_p\log p\) at each chosen completion of \(K\). The factor \(1/2\) accounts for the absolute height normalization over the two places of \(K\) above a split prime. Conjugate places in the scaling extension above the chosen place have the same formal depth. The two canonical heights upstairs are exactly \(N(\alpha_i)H(G_i)\).

The exceptional-set analysis in the cited descent applies to this pair. A genus-one component through the origin would impose a nontrivial \(\mathcal O\)-linear relation. For the original rational \(\phi(G_i)\), conjugating such a relation and subtracting gives an integer relation on the coefficients of \(\omega\), up to a fixed isogeny. The remaining coefficients then give another integer relation. Rational independence eliminates both. Multiplying each point by a nonzero \(\alpha_i\) preserves this independence. On a nonzero translate the exceptional height is bounded by the height of the translating quotient point. On a component of genus at least two the fixed-field argument bounds the height by \(O(t)\). After the fixed extension defining the components, a nontrivial cubic action sends a point on a nonstable component to an intersection of distinct curves. If the scaling field is already contained in the fixed field, Faltings applies on the normalization. Rescaling the Vojta error coefficient absorbs the factor two and the fixed polarization constants, proving (1). [Blowup, exceptional components and equivariant descent](Which%20shorter%20points%20can%20cover%20a%20denominator.md) · [CM action on the denominator subgroups](cm-denominator-nets.md)

**Counting consequence.** For each \(0\ne\alpha\in\mathcal O\) and each good split \(p\mid m\), let \(e_p(\alpha)\) be the greatest \(e\le v_p(m)\) for which \([\alpha]\phi(\Lambda)\) is contained in formal level \(e\) at *one* place of \(K\) above \(p\), using zero if there is no positive such \(e\). Here \(\Lambda=F_d(\mathbb Q)\). Form
\[
       S_\alpha=\sum_p e_p(\alpha)\log p,\qquad
       T(d,m)=\max_{0\ne\alpha\in\mathcal O}
                         \frac{t+S_\alpha}{N(\alpha)}.                  \tag{2}
\]
The maximum exists since \(S_\alpha\le\log m_+\) and the choice \(\alpha=1\) gives at least \(t\). For every fixed \(B\ge1\), under the same ordinary Vojta conjecture,
\[
   \#\{P\text{ positive up to sign}:q(P)\mid m,\ H(P)\le B T(d,m)\}
                              \ll_B 1 .                                 \tag{3}
\]
The bound is uniform in the norm of the maximizing scalar. If \(T(d,m)>C_Bt\), all points in (3) lie on a single rational line. For example if a scalar of bounded norm kills the rational image at levels accounting for a fixed positive fraction of \(\log m_+\), (3) bounds **all** representations by a constant depending only on that norm bound and fraction, in arbitrary rank and with arbitrarily many split primes. Indeed every represented positive point satisfies \(H(P)\ll t+\log m_+\).

In fact one may replace \(\Lambda\) in (2) by any subgroup and count just its positive represented points. Take a maximizing \(\alpha\), write \(S=S_\alpha\), and suppose two independent points lie in (3). Inserting them in (1) with \(\alpha_1=\alpha_2=\alpha\) gives \(S\le2\epsilon B(t+S)+C_\epsilon t\). Choosing \(\epsilon\) first gives \(S\ll_Bt\). Whenever \(S\ll_B t\), the fixed-fourfold consequence of ordinary Vojta bounds the number of positive points of height \(O_B(t)\) by \(O_B(1)\). Otherwise the points in (3) are collinear. Let \(G\) generate their integer subgroup. The formal levels at the chosen places contain \([\alpha]\phi(G)\). The one-point height bound over \(K\) gives \(S\ll N(\alpha)H(G)+t\), since the local abscissa height includes each selected depth, with the same splitting normalization as above. Taking \(S\) sufficiently large compared to \(t\) now gives \(N(\alpha)H(G)\gg S\). Every surviving \(jG\) has \(j^2N(\alpha)H(G)\le B(t+S)\), so \(|j|\ll\sqrt B\). Rank zero contributes only an absolute constant. [One-point CM height estimate](cm-denominator-nets.md#counting-local-subgroups-by-their-index) · [Small-height fourfold estimate](high-rank.md#what-does-ordinary-vojta-imply-on-this-family) · [Positive split weight](Which%20shorter%20points%20can%20cover%20a%20denominator.md#how-much-of-a-denominator-is-new-on-its-own-line)

## A different scalar and different primes for every point

Fix \(B\ge1\) and \(0<\rho\le1\). Choose **any one divisor** \(M\mid m\) supported on good split primes, and put \(S=\log M\). For a represented positive point \(P\), allow a separate \(0\ne\alpha_P\in\mathcal O\). Require
\[
 N(\alpha_P)H(P)\le B(t+S),\qquad
 \sum_{p\mid M} a_p(P)\log p\ge\rho S,                                \tag{4}
\]
where \(a_p(P)\) is the largest depth up to \(v_p(M)\) attained by \([\alpha_P]\phi(P)\) at either place over \(p\), with depth zero allowed. Each point chooses its own subset of primes and its own places. The primes tested need not divide \(q(P)\).

**Theorem.** Under ordinary Vojta, at one \(n\) and one \(M\), the indivisible \(P\) satisfying (4) give \(O_{B,\rho}(1)\) unsigned representations. For all \(P\) satisfying (4), including arbitrary division indices, the number of unsigned representations and hence of distinct heights is
\[
                    O_{B,\rho,\eta}\big((1+S/t)^\eta\big)
                    \qquad\text{for every fixed }\eta>0.               \tag{5}
\]
The constants are independent of the rank, the scalar norms, the number of primes, and the choices of places. More precisely, **only \(O_{B,\rho}(1)\) distinct CM images** \([\alpha_P]\phi(P)\) can occur for chosen witnesses when \(S>C_{B,\rho}t\). At smaller \(S\), the small-height theorem bounds the original positive points directly.

Choose one orientation and one witnessing scalar for each point. From each distinct image \(R\) choose one representative. At each prime, select one place realizing its maximal depth and record the formal levels \(1,\ldots,a_p\) there, each of weight \(\log p\). These are subsets of a single list of total weight \(2S\), and each subset has weight at least \(\rho S\). For \(D\) different images, Cauchy–Schwarz on the weighted list bounds the sum of the intersections over ordered pairs, diagonal included, below by \(D^2\rho^2 S/2\). Call an intersection large when its weight is at least \(\delta S\), with \(\delta=\rho^2/4\). Since each intersection has weight at most \(S\), at least \(\rho^2D^2/4\) ordered pairs have a large intersection.

For sufficiently large \(S/t\), (1) applied with \(\epsilon\) small in terms of \(B,\rho\) excludes every large intersection arising from two independent rational lines. The common labels agree on the chosen place, as required by (1). Two nonzero images from independent rational lines cannot be equal, by \(\mathcal O\)-independence. Taking just one representative per rational line in the preceding count shows that there are at most \(4/\rho^2\) such lines. On one saturated rational line, fix a generator \(G\) and write its different images as \(R_i=[\gamma_i]\phi(G)\), \(\gamma_i\in\mathcal O\). For a large intersection take an Eisenstein gcd \(\gamma_0=(\gamma_i,\gamma_j)\). The formal subgroups are stable under \([\omega]\) at a split place, so Bézout over \(\mathcal O\) puts \([\gamma_0]\phi(G)\) in every shared formal level. Thus
\[
            \delta S\ll N(\gamma_0)H(G)+t,\qquad
            N(\gamma_i)H(G),\,N(\gamma_j)H(G)\le B(t+S).
\]
For large \(S/t\) the norms of both \(\gamma_i/\gamma_0\) and \(\gamma_j/\gamma_0\) are \(O(B/\delta)\) with an absolute constant. Once \(\gamma_i\) is fixed, \(\gamma_j/\gamma_i\) is a ratio of two elements of this finite norm ball. The ball has \(O(1+B/\delta)\) Eisenstein integers by planar area comparison. Each image therefore has \(O((1+B/\delta)^2)\) large-intersection partners. Comparison with the quadratic lower bound proves \(D\ll\rho^{-2}(1+B/\rho^2)^2\) above the \(B,\rho\)-dependent height cutoff.

Finally an image \([\gamma]\phi(G)\), \(\gamma=a+b\omega\), can come only from \(P=\pm jG\) with \(j\mid\gcd(|a|,|b|)\), since \(\gamma=\pm j\alpha_P\). This includes \(a=0\) or \(b=0\). There is at most one unsigned indivisible point per image. In general \(\gcd(|a|,|b|)^2\le N(\gamma)\ll_B1+S/t\) by the minimum rational height on a positive-rank twist. The elementary divisor bound \(\tau(k)\ll_\eta k^\eta\) proves (5). The independent-pair input acts on different CM multiples, and the divisor bound is applied just to the common integer content of the finitely many remaining Eisenstein scalars.

For an explicit calculation take \(P=(1,12)\), \(Q=(9,10)\) on \(F_{1729}\), and \(M=151\cdot193\). Both original denominators are one. At the places \(\omega\equiv118\bmod151\) and \(\omega\equiv108\bmod193\) one has
\[
            [5+2\omega]\overline{\phi(P)}=O,\qquad
            [7-\omega]\overline{\phi(Q)}=O .
\]
Their scalars have respective norms \(19\) and \(57\). Thus both points give full logarithmic coverage of \(M\) using different scalar multiples. The verifier checks the two group laws over the residue fields and certifies independence of \(P,Q\) by a strictly positive lower bound for their height Gram determinant. [Integer certificate](../code/check_829_cm_annihilator.py)

## Allowing a second rational point to help at the primes

There is also a rank-independent count for complex linear combinations of **two freely chosen rational points**. It works at primes that divide neither original denominator. Keep the good split divisor \(M\), \(S=\log M\), and the choices of place and depth in (4). Put \(\Gamma=\phi F_d(\mathbb Q)\) on a positive-rank twist. Among all nonzero \(R\in\mathcal O\Gamma\) such that
\[
          \widehat h(R)\le B(t+S),\qquad
          \sum_{p\mid M} a_p(R)\log p\ge\rho S ,
\]
there are \(O_{B,\rho}(1)\) **distinct points** under ordinary Vojta. Here \(a_p(R)\) is the greatest depth up to \(v_p(M)\) attained at either place.

For \(S/t\) sufficiently large, use the same weighted intersection count as for (4), now on one representative of each distinct \(R\). At least \(\rho^2D^2/4\) ordered pairs of the \(D\) points share weight at least \(\rho^2S/4\) at matching places. Scale the pair to \(E_1'^2\). Every \(R\in\mathcal O\Gamma\) has the same cubic Galois equivariance, so ordinary Vojta on the blowup at \((O,O)\), with the fixed-field descent above, puts every such pair in one fixed proper closed subset of \(E_1'^2\). For this step the inequality is used only outside its exceptional set. That subset contains \(O_{B,\rho}(D)\) points of any \(D\)-by-\(D\) grid of distinct elliptic points. It has finitely many vertical fibers and a uniformly bounded number of points in every other fiber, by degree of the projection on each remaining curve. The quadratic lower bound gives the result, including pairs coming from the same CM line.

For bounded \(S/t\), write \(R=U+\omega V\), \(U,V\in\Gamma\). This decomposition is unique: conjugating a relation and subtracting kills its real part, and \(\Gamma\) is torsion-free. The canonical-height pairing gives \(\widehat h(R)\ge(\widehat h(U)+\widehat h(V))/2\). There are uniformly boundedly many rational points of either sign with \(H(P)\le C t\) under the same ordinary Vojta hypothesis. Here is the sign detail. On the fixed Fermat curve the scaled point \([u:v:q\sqrt[3]d]\) has projective height \(H(P)+O(1)\). In the fourfold proof each finite local proximity to the infinity hyperplane is still \((v_p(q)+v_p(d)/3)\log p\) for signed coordinates. Its archimedean proximity is nonnegative by the sup norm. Thus the canonical-divisor height downstairs on every four-tuple is at least \((\log d)/3-O(1)\), and its ample height is \(O(1+Ct)\). The same Vojta inequality and Cartesian-grid proof bound the signed set. Bounded \(d\) is covered by Northcott, and the origin contributes at most one point. Apply this bound to \(U,V\). [Fixed fourfold, height and grid argument](high-rank.md#the-two-height-estimates)

Two consequences concern heights at a single \(n=dm^3\).

1. With the fixed formula \(R=\phi P+[\omega]\phi Q\), allow any rational \(Q\), depending on \(P\). At most \(O_{B,\rho}(1)\) represented \(P\) qualify, since \(R\) determines both rational components. The same holds for any *fixed* coefficients \(\alpha,\beta\in\mathcal O\) with \(\alpha/\beta\notin\mathbb Q\), with the same bound.
2. Even when both coefficients vary with \(P\), with \(\alpha/\beta\notin\mathbb Q\) and \(R=[\alpha]\phi P+[\beta]\phi Q\), all qualifying \(P\) lie in \(O_{B,\rho}(1)\) rational planes. In fact write \(\alpha=a+b\omega,\ \beta=c+e\omega\). The matrix with rows \((a,c),(b,e)\) takes \((\phi P,\phi Q)\) to \((U,V)\) and has nonzero determinant. Thus \(\phi P\) belongs to the rational span of \(U,V\), even with arbitrarily large coefficients and cancellation. In each plane the positive represented points have \(H(P)\ll t+\log m_+\) and distinct rational points are separated by \(\gg\sqrt t\) in the height norm. Disk packing gives \(O(1+\log m_+/t)\) points per plane. In particular, a polynomial number of choices of \(M\) with such witnesses would suffice for a polynomial bound on distinct qualifying heights in arbitrary rank.

One sufficient condition for the fixed formula is directly in the simultaneous reduction group. Fix one place over each \(p\mid M\), let \(A_M\) be the image of \(\Gamma\) in the product of the local quotients modulo the specified depths, and let \(K_M\) be its kernel in \(\Gamma\). Suppose \(\omega A_M=A_M\), and each element of \(A_M\) has a representative in \(\Gamma\) of canonical height at most \(B(t+S)\). For every \(P\) with \(H(P)\le B(t+S)\), choose a representative \(\phi Q\) of \(-\omega^{-1}\phi P\) in this product. Then \(R=\phi P+\omega\phi Q\) reaches every prescribed level and \(\widehat h(R)\le4B(t+S)\). The representative bound follows, for example, if the covering radius of \(K_M\) in the height norm is at most \(\sqrt{B(t+S)}\). The test uses the joint reduction image, so it includes any correlations between different primes.

For an actual example set \(d=1729\), \(M=m=37\), \(P=(1,12)\), \(Q=(9,10)\). Both denominators are one. At \(\omega\equiv10\bmod37\) the abscissas of \(\phi P\) and \(\omega\phi Q\) agree because \(12\equiv90\omega\), and their ordinates sum to \(d\) because \(1+729\equiv1729\). Thus \(\phi P+\omega\phi Q\) reduces to the origin. At the conjugate place the roles of \(P,Q\) reverse. The two positive representations at \(1729\cdot37^3\) have different canonical heights, certified by disjoint duplication intervals. [Integer certificate](../code/check_829_cm_annihilator.py)

## Sharp growth when divisible points are included

Put \(L=1+S/t\). The argument for (5) actually bounds the number of qualifying heights by
\[
           O_{B,\rho}\!\left(\exp\!\left(C_B
               \frac{\log(2+L)}{\log\log(10+L)}\right)\right).
\]
Indeed, for \(g^2\ll_B L\) use the elementary maximal-order upper bound for \(\tau(g)\). One proof separates prime factors at \(z=\sqrt{\log(3g)}\). Smaller primes contribute at most \(O(z\log\log(3g))\) to \(\log\tau(g)\). For the others use \(e+1\le2^e\) and \(\sum e\le\log(g)/\log z\). The same upper bound is unconditional for the preimages of any one nonzero CM image of height at most \(B(t+S)\) coming from rational points of the twist.

Infinitely many **actual integers** attain
\[
             \exp\!\left(c\frac{\log L}{\log\log L}\right)
\]
distinct positive heights in (4), for fixed \(B\) and \(\rho=1\), all leading to **one single image**. This lower bound is unconditional. It gives the order of the exponent in the upper bound, and explains the effect of removing the indivisibility hypothesis.

Fix \(G=(1,12)\) on \(F_{1729}\). Its nontorsion follows, for example, from the height certificate above. The real Mordell curve has only one real root of its Weierstrass cubic, so its compact real group is a circle. Let \(\theta\in\mathbb R/\mathbb Z\) correspond to \(G\). It is irrational. Choose an interval \(I\) of length \(a>0\) lying in the open positive arc. [Real group and positivity on the twist](geometry.md#lower-bound-and-limitations)

Let \(Q\) run through the denominators of the continued-fraction convergents of \(\theta\). Choose \(J\) to be the product of the primes up to \(\kappa\log Q\), with \(\kappa>0\) an absolute constant small enough that \(J\le\sqrt Q\) for large \(Q\). Chebyshev's bounds give \(\log J\asymp\log Q\) and \(\log\tau(J)\gg\log Q/\log\log Q\). For all but \(O_a(1)\) divisors \(j\mid J\) the set
\[
              E_j=\{x\in\mathbb R/\mathbb Z:jx\in I,\ Jx\in I\}
\]
has measure at least \(a^2/2\). In fact \(z=jx\) is Haar-uniform, and integrating \({\bf1}_I((J/j)z)\) over \(I\) gives \(a^2+O(j/J)\) by splitting into full periods. Only boundedly many \(j\) have \(J/j\) below the required constant. The set \(E_j\) has at most \(O(J)\) interval components, by counting endpoints of both inverse images.

For every interval, the proportion of \(1\le k\le Q\) with \(k\theta\) in it differs from its length by \(O(1/Q)\). Indeed the \(Q\) multiples of the convergent with denominator \(Q\) are precisely the grid of spacing \(1/Q\), and the corresponding irrational multiples differ by at most \(1/Q\). Applying this to all components of \(E_j\) costs \(O(J/Q)\). Summing over \(j\mid J\) and averaging over \(k\) gives one \(1\le k\le Q\) for which \(kJG\) is positive and \(kjG\) is positive for at least \(c_a\tau(J)\) different divisors \(j\).

Take \(m=q(kJG)\) and let \(M\) be its whole good split part. The full-valuation estimate for positive multiples of index at least two gives \(S=\log M\asymp H(kJG)=(kJ)^2H(G)\). Every \(q(kjG)\) divides \(m\) by the formal subgroup property. For each retained divisor set \(\alpha_{kjG}=J/j\). Their CM images all equal \(\phi(kJG)\), which covers all levels of \(M\). Their heights \((kj)^2H(G)\) are distinct. Finally \(\log L\asymp\log Q\) since \(\log J\asymp\log Q\) and \(k\le Q\). This proves the lower bound at \(n=1729m^3\). For example at the smaller index 30 the positive divisors on this line are \(1,10,30\), and the three points already lead to the same image. [Full good split weight at large indices](The%20size%20of%20primes%20new%20on%20a%20rational%20line.md#keeping-the-full-valuations-removes-the-abc-assumption) · [Integer certificate](../code/check_829_cm_annihilator.py)

## A high-rank obstruction with distinct heights

The distinction between rational and CM pairs in (1) can be tested on the [existing abstract lattice and its CM extension](adaptive-clearing.md#a-divisor-model-satisfying-the-sharp-quadratic-height-comparison). The next construction concerns denominator data at a multiplier. Its marked points are integer lattice vectors. It makes no assertion that a Fermat curve realizes them.

Use \(\ell\equiv1\bmod3\) for the model's prime parameter, \(h=2\lfloor\sqrt\ell/4\rfloor-1\), \(J=\ell^4\), and \(A=J\log X\asymp\ell^6\), where \(X\) is the common size of the prime labels. The model gives \(\log d\asymp\ell^2\), \(b=(\log d)/3\), \(\log m\asymp\ell A\), and at least \(\exp(c\sqrt\ell)\) distinct binary marked vectors in a rank-\(\ell\) lattice \(\Lambda\subset\mathbb Z^\ell\). Their coordinate sum is \(h\), and \(s(z)=\sum z_j/h\) is integral throughout \(\Lambda\). Consequently \(s(v)=1\) makes each marked \(v\) indivisible. Its square-free denominator \(W_*(v)\mid m\) satisfies
\[
             A\le\log W_*(v)\le A+1,\qquad H(v)=A+b.
\]
The following two modifications preserve these denominator estimates.

* Give the real lattice the quadratic height
\[
 H'(z)=H(z)+\sum_{j=0}^{\ell-1}2^{j-\ell}z_j^2 .
\]
On binary vectors the added term is in \([0,1)\) and is injective by binary expansion. All the listed heights are now distinct, all satisfy \(|H'(v)-b-\log W_*(v)|\le1\), and the upper bound \(b+\log W_*(z)\le H'(z)+O(1)\) holds for every nonzero \(z\). The compatible CM perturbation on \(z+\omega w\) uses \(\sum_j2^{j-\ell}N(z_j+\omega w_j)\). It is positive and scales by \(N(\alpha)\) under multiplication by every \(\alpha\in\mathcal O\).
* In choosing the \(J\) uniform linear forms \(L_i\) on \(\Lambda/\ell\Lambda\), require in addition that for every two linearly independent residues the simultaneous zero count is \(\le2J/\ell^2\). For any such pair this count is binomial with mean \(\ell^2\). The upper tail is \(\exp(-c\ell^2)\), and fewer than \(\ell^{2\ell}\) pairs occur. This adds a failure probability tending to zero to the original construction, which already enforces the single-residue zero-count bound and the conditions on the individual forms.

For **every independent pair** \(z,w\in\Lambda\) the resulting data satisfy the quantitative estimate
\[
  \log\gcd(W_*(z),W_*(w))
      \ll \ell^{-1/2}\big(H'(z)+H'(w)\big).                            \tag{6}
\]
To see this, the first label in row \(i\) with symbol \(a\in\mathbb F_\ell\) is present when \(L_i(z)=a\,s(z)\bmod\ell\). If the two residues are independent and at least one of \(s(z),s(w)\) is nonzero modulo \(\ell\), common hits require \(L_i(s(w)z-s(z)w)=0\) and there is at most one common symbol per row. By the single-residue estimate the shared weight is \(O(A/\ell)\). If both sums vanish, all \(\ell\) symbols can occur jointly only in the simultaneous-zero rows. The strengthened choice again gives \(O(A/\ell)\). The minimum nonzero height is at least \(A+b\).

If one residue is zero in \(\Lambda/\ell\Lambda\), its height is at least \(\ell^2(A+b)\), while even the total first-level weight is \(O(\ell A)\). In the remaining case the residues are nonzero and proportional. Every two-by-two minor of the integer coordinate pair is divisible by \(\ell\), and some minor is nonzero because \(z,w\) are independent. Hence \(\|z\|_2\|w\|_2\ge\ell\), while the first-level weight of a nonzero residue is \(O(A)\). Since \(H'(z)\ge(A+b)\|z\|_2^2/h\), the weight ratio is \(O(h/\ell)\). Finally the deeper levels contribute at most \(2\ell\log\|z\|_2^2\) at each \(z\) by the original cyclotomic norm calculation. Their ratio to \(H'(z)\) is \(O(\ell h/A)\). Together these prove (6).

For any fixed \(\epsilon>0\), (6) gives the rational independent-pair bound with coefficient \(\epsilon\) for every sufficiently large \(\ell\). For each of the finitely many smaller parameters, first-level mass is bounded and deeper mass grows only logarithmically in the squared norm. A single additive \(C_\epsilon t\) covers them. The small-height consequence also holds in the model because the minimum \(H'/t\) tends to infinity. Despite both properties, the distinct heights at the single model multiplier exceed every fixed power of \(\log(2dm^3)\). Moreover the catalogue of tests on the marked points has only \(J\ell=\ell^5\) ordinary primes. Each tuple of \(k\) tests can have at most \(U\) marked owners with at most \(U\) marked survivors through their respective heights. Taking its highest such owner proves this directly. Thus at most \(U(1+\ell^5)^k\) marked points admit such tuples. For all sufficiently small fixed \(c'>0\), even \(k=\lfloor c'\sqrt\ell/\log\ell\rfloor\) and \(U=\lfloor\exp(c'\sqrt\ell)\rfloor\) leave an exponentially large family unaccounted for.

**Where the actual curve excludes this example.** In the model's CM extension the *same* Eisenstein prime \(\pi\mid\ell\), of norm \(\ell\), kills every first-level image. Take two distinct marks \(v,w\). They are linearly independent since their coordinate sums agree and their binary coordinates differ. The formal weights shared by \(\pi v,\pi w\) include **all** of \(\log m\asymp\ell A\). Their combined CM height is \(\ell(H'(v)+H'(w))\asymp\ell A\), and \(t=O(\ell^2)\). This contradicts (1) for a sufficiently small fixed \(\epsilon\) as \(\ell\) grows. It explains why the CM-pair inequality uses genuinely more arithmetic than the rational pair estimate (6). For an arbitrary actual multiplier, it remains open whether its representations admit a common \(M\), or a polynomial-size family of choices of \(M\), for which the individual conditions (4) hold with fixed \(B,\rho\).

At an inert auxiliary prime \(\ell\), a cyclic real image of order \(\ell\) generates all \(\ell^2\) CM torsion points. The corresponding construction satisfies the independent-pair gcd inequality on the whole CM lattice, realizes its maps in the actual local elliptic groups, and still requires exponentially many choices of \(M\). [Inert torsion and distinct heights](Inert%20torsion%20and%20distinct%20heights%20at%20one%20multiplier.md)

# Simultaneous and private primes of primitive chords

Let \(F_N\) be the elliptic curve \(a^3+b^3=N\) with origin \([1:-1:0]\). Its group inverse interchanges the coordinates. For two distinct unordered primitive positive representations \(P=(a,b)\) and \(P'=(a',b')\), put \(s=a+b, s'=a'+b'\), and \(g=\gcd(s,s')\). The positive integer

\[
 B(P,P')=\frac{s^2+ss'+(s')^2}{3g^2}
\]

is supported on primes \(p\equiv1\pmod3\). Call such a prime *external* if \(p\nmid N\). Every logarithm below is natural. [Primitive chord factorization](Split%20primes%20forced%20by%20a%20whole%20primitive%20fiber.md#what-do-the-pair-factors-measure)

## A bounded integer for simultaneous matches

**Theorem.** Let \(P+Q=T\) be a decomposition on \(F_N\) into oriented primitive positive points, with \(T\) of infinite order. There is a positive integer \(D_{P,T}\) with \(\log D_{P,T}\ll\log(2N)\), with an absolute constant, such that

\[
 \gcd\big(B(P,P'),B(Q,Q')\big)_{\mathrm{ext}}\mid D_{P,T}
 \qquad(P'+Q'=T).
\]

Here the subscript retains the full powers of primes outside \(3N\), and the two factors are evaluated when their unordered inputs are distinct. The same integer works for every ordering of \(P',Q'\). In particular the union of simultaneous external prime divisors for one fixed chord has size \(O(\log(2N)/\log\log(3N))\), independently of how many other chords have that sum. For the matches in which the two CM multipliers are equal, a single integer of the same size works for *every* chord of sum \(T\).

Take \(K=\mathbb Q(\omega)\), with \(\omega^2+\omega+1=0\), and \(U=\{\omega,\omega^2,-\omega,-\omega^2\}\). Choose the CM embedding in which \([\omega]\) acts by multiplying both affine coordinates by \(\omega\). At an external prime \(p\), fix one prime \(\mathfrak p\mid p\) in \(K\). The root-of-unity character is then unambiguous at every power of \(p\).

First suppose \(p^j\mid B(P,P')\). The residual chord factorization gives

\[
 B(P,P')=E(P,P')E(P,-P'),\qquad
 v_p(E(P,P'))=v_p(ab'-ba')-\min(v_p(a-a'),v_p(b-b')).
\]

At least one of these two nonnegative valuations is \(k\ge\lceil j/2\rceil\). For that orientation let \(m=v_p(ab'-ba')\ge k\). Since the common cube sum is a unit, each coordinate vector has a unit entry and the second vector is \(\lambda\) times the first modulo \(p^m\), for a unit \(\lambda\). Comparing cube sums gives \(\lambda^3\equiv1\bmod p^m\). If \(\lambda\equiv1\bmod p\), Hensel lifting gives \(\lambda\equiv1\bmod p^m\), contradicting the strict positivity of the residual valuation. Thus the scalar is \(\omega\) or \(\omega^2\) to depth \(m\). Undoing any interchange gives \(P'\equiv[u]P\bmod\mathfrak p^k\) for some \(u\in U\). This argument concerns group points on the smooth elliptic curve since \(p\nmid3N\).

Apply this to a common exponent \(j\) of the two factors, using depth \(k=\lceil j/2\rceil\). There are \(u,v\in U\) with \(P'\equiv[u]P, Q'\equiv[v]Q\pmod{\mathfrak p^k}\). Adding, and using both exact chord sums, gives

\[
  [u-v]P-[1-v]T\equiv O\pmod{\mathfrak p^k}.                     \tag{1}
\]

If \(u=v\), the norm of \(1-u\) is 1 or 3, hence \([3]T\equiv O\). If \(u\ne v\), denote the point on the left of (1) by \(Y_{u,v}\). All twelve such points are nonzero. Indeed, a vanishing \(Y_{u,v}\) and its conjugate, since \(P,T\) are rational, would give

\[
 [(1-v)(\bar u-\bar v)-(1-\bar v)(u-v)]T=O.
\]

The coefficient is nonzero since \(1,u,v\) are three distinct points on a circle and cannot be collinear. Every nonzero Eisenstein endomorphism has finite kernel.

Use the model \(E_N:y^2=x^3-432N^2\), with \(x(P)=12N/(a+b)\). For a nonzero point \(Z\in E_N(K)\), let \(d_x(Z)\) be the absolute norm of the denominator ideal of its \(x\)-coordinate and set \(d_x(Z)=1\) if \(x(Z)=0\). A suitable integer is

\[
 D_{P,T}=d_x([3]T)\prod_{u,v\in U,\ u\ne v} d_x(Y_{u,v}).          \tag{2}
\]

The model and the map from \(F_N\) have good reduction for the primes in question. On the formal group at \(O\), \(x=t^{-2}+…\) with unit leading coefficient. Thus reduction to \(O\) modulo \(\mathfrak p^k\) implies \(v_{\mathfrak p}(x)\le-2k\). Each required \(p^j\) divides (2), including its full exponent since \(2k\ge j\).

For completeness, scaling \(x\) by \(N^{-2/3}\) identifies \(E_N\) with the fixed curve \(E_1\) over an algebraic extension. Consequently \(h(x(Z))\le 2\widehat h(Z)+(2/3)\log N+O(1)\), and the reverse comparison gives \(\widehat h(P),\widehat h(Q)\ll\log(2N)\) from their displayed \(x\)-coordinates. The height pairing and \(\widehat h([\beta]Z)=|\beta|^2\widehat h(Z)\) bound all thirteen heights in (2) by \(O(\log(2N))\). Finally \(\log d_x(Z)\le[K:\mathbb Q]h(x(Z))\). The estimate for the number of prime factors follows since the product of \(j\) distinct primes exceeds \(j!\). [Silverman, *The Arithmetic of Elliptic Curves*, Chapters IV, VII and VIII](https://doi.org/10.1007/978-0-387-09494-6)

There is also a uniform bound on the number of possible endpoint classes. Unless \([3]T\equiv O\bmod\mathfrak p^k\), all simultaneous matches place \(P\bmod\mathfrak p^k\) in at most 32 prescribed classes on \(F_N\). Indeed (1) restricts it to one of twelve isogeny fibers. The degree of \([u-v]\) is \(|u-v|^2\le4\), prime to every split \(p\ge7\). Each solution modulo \(p\) therefore lifts in at most one way to a solution at level \(k\) with the prescribed right-hand side. The degrees sum to \(\sum_{u,v\in U}|u-v|^2=32\).

**Several chords.** Work at one level \(\mathfrak p^k\) and use two types of edges between reduced endpoints of decompositions with the same sum. An exact partner edge acts by \(Z\mapsto T-Z\). A residual congruence acts by \(Z\mapsto[u]Z\). A closed walk of length at most \(L\) acts at its starting point by \(Z\mapsto[\eta]Z+[\alpha]T\), with \(\eta\in\mu_6,\ \alpha\in\mathbb Z[\omega],\ |\alpha|\le L\), by composing the affine transformations. Whenever \(\eta=1,\ \alpha\ne0\), we get \([\alpha]T\equiv O\bmod\mathfrak p^k\). Thus every external prime power \(p^k\) witnessed by *any* such walk divides

\[
       D_{T,L}=\prod_{\substack{\alpha\in\mathbb Z[\omega]\\0<|\alpha|\le L}}d_x([\alpha]T),\qquad
       \log D_{T,L}\ll L^4\log(2N)\qquad (L\ge1).                 \tag{3}
\]

There are \(O(L^2)\) Eisenstein integers in the product and each endomorphism has degree at most \(L^2\). This counts cycles with nonzero translation. A single residual edge with no second match supplies no such cycle. Even for two complete chords the mixed matching equations have only finitely many geometric solutions with \(T\) fixed. In fact (1) over characteristic zero fixes \(P\) up to the finite kernel of \([u-v]\) if \(u\ne v\), while \(u=v\) would force \(T\) to be torsion. Thus a nonconstant scalar comparison \(f(x)=\omega f(y)\) on the one-dimensional chord-parameter space, which defines a curve in its square, cannot encode just these finite simultaneous matches.

## Three decompositions that match at both endpoints

**Theorem.** Suppose \(P_i+Q_i=T\) for \(1\le i\le3\), with infinite-order \(T\), and \(p^j\) is external and divides all six factors \(B(P_i,P_l), B(Q_i,Q_l)\) for \(i<l\). Then

\[
                         p^j\mid d_x([21]T).
\]

This single integer works for every triple at the same center, regardless of the chosen endpoints. If \([3]T\) has nonzero reduction at \(p\), then the three reductions as unordered chords are exactly

\[
             \{2T,-T\},\quad \{2T,-T\},\quad \{4T,4T\}.
\]

To prove it, the endpoint sums \(s(P_i)\) are units at \(p\). Their pairwise residual divisibilities force the three ratios to \(s(P_1)\) to be the three distinct cubic phases modulo \(p^j\). Write \(P=P_1, Q=Q_1,\ k=\lceil j/2\rceil\). By reordering and choosing the prime of \(K\) above \(p\),

\[
 P_2\equiv[u]P,\quad P_3\equiv[z]P,\quad
 Q_2\equiv[v]Q,\quad Q_3\equiv[y]Q\pmod{\mathfrak p^k},
\]

where \(u=\pm\omega,\ z=\pm\omega^2,\ v=\pm\omega^\epsilon,\ y=\pm\omega^{-\epsilon}\) and \(\epsilon\in\{1,2\}\). The signs act by coordinate interchange and therefore preserve the affine coordinate sum. The two relations have coefficient rows \((u-1,v-1)\) and \((z-1,y-1)\) on \((P,Q)\). If their determinant \(d\ne0\), the least positive integer \(m\) making both \(m(y-z)/d,\ m(u-v)/d\) Eisenstein integers satisfies \([m](P+Q)\equiv O\bmod\mathfrak p^k\). Indeed these are the coefficients expressing \(m(1,1)\) in the two rows.

Of the 32 choices of signs and \(\epsilon\), the numbers with \(m=1,3,7\) are \(9,13,6\), respectively. In all six cases with \(m=7\) the norm of \(d\) is seven. The remaining four choices have \(d=0,\ u=v,\ z=y\), giving \([3]T\equiv O\). These finite calculations need only arithmetic in \(\mathbb Z[t]/(t^2+t+1)\). Hence \([21]T\equiv O\bmod\mathfrak p^k\) always, giving the required full exponent \(j\) as in (2). [Exact sign enumeration and finite-field examples](../code/check_829_private_chord_primes.gp)

If \([3]T\) has nonzero reduction, the order of \(T\bmod p\) is seven and \(d\) has norm seven. The adjugate matrix kills \(P,Q\) by \([d]\). Its geometric kernel in characteristic \(p\) has at most seven distinct points. Since it contains the order-seven point \(T\), it equals \(\langle T\rangle\) on geometric points. Every endpoint is nonzero because it is affine. The three distinct endpoint phases on either side correspond to the three inverse-pairs of nonzero points in \(\langle T\rangle\). Each of those inverse-pairs occurs twice among the six endpoints. The possible unordered nonzero decompositions inside \(\mathbb Z/7\) of \(1=T\) are \(\{2,-1\},\{3,-2\},\{4,4\}\). Counting occurrences of the classes \(\{\pm1\}\) and \(\{\pm2\}\) forces their multiplicities to be \(2,0,1\), proving the second assertion. The factors 3 and 7 in the universal local multiplier can both occur. The checker gives centers of exact order three for \(a^3+b^3=2\) over \(\mathbb F_7\) and seven for \(a^3+b^3=4\) over \(\mathbb F_{13}\).

Equivalently, fix two orbits of multiplication by \(\mu_3\) on units modulo \(p^j\), one for the first endpoint sum and one for the second. Mark the occupied cells in their \(3\times3\) product. Whenever \(p^j\nmid d_x([21]T)\), these cells admit no matching of size three. By the bipartite matching theorem they lie in at most two rows or columns in total. This conclusion applies to every orbit pair and to any number of decompositions at once.

## The 24 nodes of the curve of paired values

Set \(h(P)=(a+b)^3\), extended to a morphism \(F_N\to\mathbb P^1\). The map

\[
 \Phi_T:P\longmapsto\big(h(P),h(T-P)\big)
\]

is birational onto an irreducible curve of bidegree \((6,6)\) with exactly 24 ordinary double points and no other geometric singularities. Exactly 16 double points correspond to a nontrivial cubic phase in both coordinates. This holds over \(\overline{\mathbb Q}\) for every infinite-order \(T\), and over \(\overline{\mathbb F}_p\) at each good split \(p\) where \(T\bmod p\) has order greater than 64.

Its defining polynomial is explicit. On \(E_N:y^2=x^3+c,\ c=-432N^2\), write \(t=x(T),\ X=x(P),\ Y=x(T-P)\). The Vieta relations on the secant through \(P,T-P,-T\) give

\[
 F_t(X,Y)=(XY+Xt+Yt)^2-4(X+Y+t)(XYt+c)=0.
\]

The coordinate pair \((X,Y)\) determines \(P\) generically since the only alternatives for the first coordinate are \(P,-P\), and simultaneous invariance of the second would require \(2T=O\) or \(2P=O\). Thus \(F_t\) defines the full irreducible bidegree-\((2,2)\) image. The nine phase translates \(F_t(\alpha X,\beta Y)\), with \(\alpha,\beta\in\mu_3\), define distinct curves by the finite-double-fiber argument below. Their product is invariant under multiplying either variable by \(\mu_3\), hence equals \(G_t(X^3,Y^3)\) for a rational bidegree-\((6,6)\) polynomial \(G_t\). This defines the desired image after the two coordinate inversions \(h=(12N)^3/X^3\) and \(h'=(12N)^3/Y^3\).

Indeed \(a+b\) has generic degree two on \(F_N\), and \(h\) is the degree-six quotient by the six CM units. A different preimage \(P'\) of \(\Phi_T(P)\) gives \(P'=[u]P,\ T-P'=[v](T-P)\) for \(u,v\in\mu_6\setminus\{1\}\). With \(u=v\) this would kill \(T\) by \(1-v\). Each \(u\ne v\) gives \(|u-v|^2\) solutions through (1). In characteristic zero all their endpoints have infinite order, because both \(1-u\) and \(1-v\) are nonzero. These solutions therefore have no stabilizers. A third preimage would give distinct \(u,z\) and distinct \(v,y\), all different from 1. If the two rows in the preceding proof are linearly independent then their determinant kills \(P,Q,T\). If they are dependent, the three points \((1,1),(u,v),(z,y)\) lie on a line \(v'=A u'+B\). Their first entries are three distinct points on the unit circle and all three images have modulus one. The two circles must coincide, forcing \(B=0,\ |A|=1\), and then \(A=1\). This would give \(u=v\).

Thus
\[
 \sum_{u,v\in\mu_6\setminus\{1\}}|u-v|^2=48
\]
counts ordered pairs above double points, each counted twice. Retaining \(u,v\in U\) gives 32 ordered pairs, hence 16 residual double points. Since there are only finitely many double fibers, the map is birational. Both coordinate maps have degree six. The derivative of \(h\) can vanish only at a point fixed by a nontrivial CM unit. If both component derivatives vanished at one point, \(P\) and \(T-P\) would both be torsion. At a double fiber both derivatives are nonzero, and its two tangent slopes differ by the ratio of the differential actions of \(u\) and \(v\). This ratio is different from one. The map is therefore immersive, and every double fiber is an ordinary node. Its 24 nodes also account for the difference between the arithmetic genus \((6-1)^2=25\) and the genus one of the normalization.

For the finite-field assertion, compute the same determinants first in \(\mathbb Z[\omega]\). Every nonzero determinant has complex modulus at most \(8\), so its norm kills \(T\) by an integer at most 64. A ramified endpoint in a double fiber would be killed by an integer at most \(4\), and (1) would then kill \(T\) by an integer at most 16. A double ramification similarly kills \(T\) by an integer at most 16. All these possibilities are excluded by the order hypothesis. At split \(p\ge7\), the six differential actions are distinct and each relevant isogeny of degree at most four is separable, which proves the same count. For fixed rational \(T\), the excluded external rational primes all divide the single integer \(\prod_{m=1}^{64}d_x([m]T)\), whose logarithm is \(O(\log(2N))\).

## A count using the unmatched parts alone

Take \(M\) decompositions \(P_i+Q_i=T\) whose \(2M\) endpoints are distinct up to coordinate interchange. For a general collection of \(m\) different unordered chords of the same sum, such a subcollection of size at least \(m/3-O(1)\) exists. Discard the at most four tangent chords \(2P=T\), for which the two endpoints coincide. Two chords sharing a signed endpoint have the same partner. Thus distinct chords can conflict only at inverse endpoints. Each chord conflicts with at most two others, and the greedy independent-set bound applies. An opposite pair inside one chord would force \(T=O\).

For each \(i\), define

\[
 U_i=\operatorname{lcm}_{j\ne i}\frac{B(P_i,P_j)_{\rm ext}}
          {\gcd(B(P_i,P_j),B(Q_i,Q_j))_{\rm ext}}.
\]

Put \(H=\log(4N)\) and let \(\omega_1(N)\) count the distinct prime divisors of \(N\) congruent to 1 modulo 3. Then uniformly

\[
  (1/2-o(1))M\log M
      \ \le\ \frac23\omega_1(N)H+O(H)+\frac1M\sum_i\log U_i.
\]

Indeed the lcm of all matched parts at \(i\) divides (2), and each prime-power part of any \(B(P_i,P_j)\) is at most \((4N)^{2/3}\). The full star lcm therefore has logarithm at most the right-hand summand for that \(i\). Sum and apply the [Cauchy product lower bound](Split%20primes%20forced%20by%20a%20whole%20primitive%20fiber.md#why-must-these-primes-accumulate-across-many-chords). In particular if all external factors are matched to their full depths, then \(M\ll(H/\log H)^2\), without restricting the total number of split primes that appear across the chords. More generally an average unmatched log lcm of size \(O(H^A)\) gives a fixed logarithmic power. The four-point construction below establishes that unmatched factors can have unbounded support on every edge.

## Six disjoint residual divisors on an actual family

**Theorem.** There is an infinite family of positive integers \(N\), each with four distinct primitive positive pairs and chord relation \(P_1+P_2=P_3+P_4\ne O\), with the following properties. Outside a fixed finite set of primes, any prime dividing one of the six \(B_{ij}\) divides neither \(N\) nor any of the five other \(B_{kl}\). On a congruence progression of parameters giving positive pairs, the logarithm of the part supported on these private external primes is

\[
 \begin{cases}
   (2/3)\log N+O(\sqrt{\log N}+1),&ij=12,34,\\
   (1/3)\log N+O(\sqrt{\log N}+1),&ij=13,14,23,24.
 \end{cases}                                                      \tag{4}
\]

The log of the lcm of all six residual factors is consequently \((8/3)\log N+O(\sqrt{\log N}+1)\). For every prescribed integer \(b\ge1\) and bound \(H_0\), at least \(c_{b,H_0}(\log X)^3\) distinct inputs \(N\le X\) have at least \(b\) private external primes exceeding \(H_0\) on *each* of the six edges, simultaneously, for all sufficiently large \(X\). Privacy here refers to the six distinguished edges. At the seed these exhaust all edges in the positive fiber.

Use the first pencil in [Four primitive sums of two positive cubes](../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md#the-elliptic-curve-of-parameters). Its directions \((s_h,t_h)\) are \((1303,756),(367,228)\), and \(F_h=s_h^3-t_h^3\). On its smooth genus-one curve \(C\subset\mathbb P^3\), given by

\[
 Z_h^2=q_h(X,Y)=9(Xs_h^2+Yt_h^2)^2-12F_h(X^2s_h-Y^2t_h),
\]

the coordinate sums of the four endpoints are the linear forms

\[
 S_{h,\pm}=X+Y+(s_h-t_h)\frac{-3(Xs_h^2+Yt_h^2)\pm Z_h}{2F_h}.
\]

Label them \(1,2,3,4\) in the order \(1+,1-,2+,2-\). Put \(r_{ij}=S_i/S_j\) as a morphism \(C\to\mathbb P^1\), canceling common base points, and \(\pi=[X:Y]\). Both computations take place over \(\overline{\mathbb Q}\).

1. The six effective divisors \(D_{ij}=r_{ij}^*\{\omega,\omega^2\}\) are pairwise disjoint. For any two different edges consider the two hyperplanes \(S_i-\omega^aS_j=0, S_k-\omega^bS_l=0\). They cut out a line over \(\mathbb Q(\omega)\). Restrict both equations of \(C\) to that line. In the thirty cases obtained by fixing \(a=1, b=1,2\), the resulting binary quadrics have no common geometric zero. Polynomial gcd on one affine chart and direct substitution at its point at infinity verify this exactly. Conjugation handles \(a=2\). A normalized residual zero necessarily belongs to the given hyperplane even at a common base point, so this computation suffices for disjointness.
2. All six divisors avoid \(D_0=\pi^*\{[X:Y]:X^3+Y^3=0\}\). The twelve points of \(D_0\) have \(X/Y=-r, r^3=1\) and values \(Z_h/Y=\pm(1+2\omega)r(s_h-t_hr)^2\). Both \(Z_h/Y\) are nonzero, so \(x=X/Y\) is a local parameter. Each \(S_i\) vanishes simply at four of the twelve points, exhausting its degree-four zero divisor. The numbers of common zeros for the edges \(12,13,14,23,24,34\) are \(0,2,2,2,2,0\). At every such common zero the value of \(r_{ij}\) is \(S_i'/S_j'\), computed with \((Z_h/Y)'=q_h'(x,1)/(2Z_h/Y)\). At all twelve points every normalized pair has \(u^2+uv+v^2\ne0\). The degrees of the six maps are consequently \(4,2,2,2,2,4\), respectively. [Standalone exact checker in PARI/GP](../code/check_829_private_chord_primes.gp)

Extend \(C,\pi,r_{ij}\) and the divisors to a proper model over \(\mathbb Z[1/S_0]\), enlarging the finite exceptional set \(S_0\) to include all bad primes and 3. The pairwise intersections are empty on the generic fiber, so their closed images under the proper structure morphism contain only finitely many primes, which can be added to \(S_0\). At \(p\notin S_0\) a normalized factor \(B_{ij}\) is divisible by \(p\) precisely when \(r_{ij}\) reduces to a root of \(z^2+z+1\). The coprime input \([X:Y]\) gives \(p\mid N=X^3+Y^3\) precisely on reduction into \(D_0\). This proves the claimed privacy for every admissible parameter. Moreover the gcd of any two different \(B_{ij}\), and each gcd of \(B_{ij}\) with \(N\), is uniformly bounded across all admissible parameters. At each \(p\in S_0\), unbounded simultaneous valuations would give, by compactness of \(C(\mathbb Q_p)\) and continuity of the two normalized projective maps, a common geometric zero in characteristic zero. [Stacks Project, proper morphisms](https://stacks.math.columbia.edu/tag/01W0)

Near the rational seed, the original family admits coprime integral endpoints on an open real arc subject to finitely many open local conditions. The arc can have compact closure avoiding \(X^3+Y^3=0\). Impose local neighborhoods of the seed also at all primes in \(S_0\), so every \(v_p(B_{ij})\) there stays fixed. These additional conditions are possible since \(r_{ij}\) at the seed yields a positive rational value. Rational points of arbitrarily large height still occur by the positive-rank progression and circle-density argument for the original pencil. At such points \(U\in C(\mathbb Q)\),

\[
 \log N=3h(\pi(U))+O(1),\qquad \log B_{ij}=2h(r_{ij}(U))+O(1).
\]

The second estimate uses \(B_{ij}=(u^2+uv+v^2)/3\) for positive coprime \(u,v\). For any fixed morphism \(f:C\to\mathbb P^1\) of degree \(d\), \(h(f(U))=d\widehat h_C(U)+O(\sqrt{\widehat h_C(U)}+1)\). Indeed \(f^*(\infty)\sim(d-1)(O)+(V)\) for a fixed \(V\in C(\mathbb Q)\), so the estimate follows from the height pairing and Cauchy–Schwarz. The degree of \(\pi\) is four. Subtracting the fixed contributions at \(S_0\) now gives (4).

To force arbitrarily many distinct prime divisors, enlarge the finite prime set to include all primes at most \(H_0\) and fix their valuations in the same manner. A sufficiently large admissible parameter must then give one fresh prime on each of the six edges by (4). The six are distinct. At this new rational parameter choose neighborhoods at the six primes that preserve the observed valuations. Retain the previous finite-prime and real conditions. A progression through the new parameter still gives arbitrarily large points on the same real arc. Repeat this finite procedure \(b\) times. Once all chosen prime divisibilities have been fixed, the progression continues to give infinitely many different integers \(N\) because its admissible values are unbounded. No uniformity in \(b,H_0\) is required.

For the quantitative count use the second, regrouped pencil with \((s_h,t_h)=(1153,2617),(313,769)\). Here the represented integer is \((X^3+Y^3)/1608^3\) after dividing all endpoint coordinates by 1608. This common factor cancels from every \(r_{ij}\) and changes \(\log N\) by a fixed constant. Include the primes of 1608 in \(S_0\). The same exact checker verifies all thirty disjoint hyperplane comparisons, all twelve zero-fiber points and the same six degrees separately for this second pencil. Its parameter curve contains six independent rational points. At the end of the finite prime-selection argument, take a finite-index subgroup generated by six common multiples so that its coset through the final parameter stays in all imposed local neighborhoods and avoids the finitely many nonzero differences between the twelve zero-fiber points. The existing box count on this subgroup applies with that fixed translate. A box of side \(\eta R\) at distance \(R\) has \(\gg_{b,H_0}R^6\) parameters in the real interval, all with \(\log N\asymp R^2\). The common-divisor height bound separates their integers when \(\eta>0\) is sufficiently small, since differences have height \(O(\eta^2R^2)\). Choosing \(R\asymp\sqrt{\log X}\) with a small fixed constant proves the stated count. The first pencil analogously gives \(\gg_{b,H_0}(\log X)^{3/2}\) such integers with an additional primitive pair of opposite signs. [Rank certificates and the distinct-value box count](counting%20the%20four-pair%20parameters.md#counting-on-the-mordellweil-lattice)

The exact seed input is \(N=2\,724\,248\,230\,569\,896\,697\,541\). The checker verifies that all six edges have at least one private external prime even across the entire positive fiber. It exhausts divisors \(s\mid N\) with \(N\le s^3\le4N\) and checks whether \((4N/s-s^2)/3\) is an integer square of the same parity as \(s\). Exactly four sums pass.

Thus even five of the six edge supports can miss arbitrarily many primes of the sixth on a genuine elliptic parallelogram. Bounds (2)–(3) control simultaneous matches and nonzero translation cycles. A pointwise polylogarithmic bound for all distinct primitive representations still requires control of the primes that occur on individual edges without these relations.

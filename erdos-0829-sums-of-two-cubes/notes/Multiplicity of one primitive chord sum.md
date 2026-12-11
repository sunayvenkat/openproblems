# Multiplicity of one primitive chord sum

Let \(N>2\), and let \(m(T)\) count unordered decompositions of a fixed nonzero elliptic sum \(T=P+Q\) into positive primitive points on \(F_N:x^3+y^3=N\). Interchanging the two coordinates is elliptic negation, so both orientations of an integer representation are allowed. A tangent counts once. Write \(-T=(u/D,v/D)\) in pairwise coprime coordinates with \(D>0\). Let \(h\) be the number of distinct split primes \(p\equiv1\bmod3\) dividing \(N\), and put

\[
       K(T)=\{p\mid N:\ p\equiv1\bmod3,\quad p\nmid u+v\},\qquad
       k=|K(T)|.
\]

Then \(m(T)\le2^k\). In particular \(K(T)=\varnothing\) implies uniqueness, and \(k=O(\log\log(3N))\) gives a fixed logarithmic power independently of the twist rank and of \(D\). There is also an absolute \(C\) with

\[
                              m(T)\le C\,2^{0.5753h}.
\]

The second bound follows because the chords form a binary \(B_2\) code in the ordinary integer cube. The prime three and the exponents in \(N\) cost no coordinates. Both bounds admit further reductions using the image of the elliptic group under the cubic-root character.

Every center with \(k\le2\) has at most one chord. Three chords require at least six distinct split prime divisors of \(N\), and their six unsigned endpoints span rational rank exactly four. These conditions hold at arbitrary prime powers and when \(3\mid N\).

## Which prime ideals determine a direction?

Write a chord direction as \((s,-t)\) with \(s,t>0,\ \gcd(s,t)=1\). The tangent has the same convention. Set \(F=s^3-t^3,\ g=s-t,\ \gamma=s-\omega t\), where \(\omega=e^{2\pi i/3}\). Then \(F=g\gamma\bar\gamma\). The slope \(t/s=1\) gives the sum \(O\). Every admissible line through one fixed third point has \(t/s\) on the same side of one. For a quick check write a chord \(tx+sy=b_0\). The leading coefficients in the equations for \(x\) and \(y\) are \(s^3-t^3\) and \(t^3-s^3\). If \(t<s\), the two positive intersections, with multiplicity, imply \(b_0>sN^{1/3}\): the strictly concave function \(tx+s(N-x^3)^{1/3}\) exceeds its value at zero throughout the interval between its two positive level crossings, and is increasing before the first crossing. Equivalently its values at both axis endpoints lie strictly below this level. The product formula for the three \(x\)-coordinates is \((Ns^3-b_0^3)/(s^3-t^3)<0\), so \(u<0<v\). Interchanging coordinates gives \(v<0<u\) for \(t>s\). Thus \(g\) has fixed sign, and \(\arg\gamma=-\arctan(\sqrt3 t/(2s+t))\) ranges over an open interval of length at most \(\pi/6\). [Secant direction on the positive real arc](secants.md#prescribed-chord-directions-and-the-genus-of-their-common-cover)

At each split prime \(p\mid N\), give a chord a binary digit \(b_p\) equal to one when the two endpoint ratios \(-a/b,-c/e\bmod p\) agree. Let \(n_p=v_p(N)\). The exact denominator formula, including tangents, is

\[
       |F|=D\,3^\eta\,\gcd(N,3(ae-bc)),\qquad
       \eta=\mathbf 1_{\{3\mid D,\ 3\nmid N\}} .
\]

For \(p\ne3\), the exponent added to \(v_p(D)\) is \(n_p b_p\) at a split factor of \(N\), \(n_p\) at an inert factor, and zero otherwise. The exponent at three is fixed at fixed \(N,T\). This is the [exact chord denominator from the modular roots](crt-lifts.md#the-exact-chord-denominator-from-the-modular-roots).

For any \(p\ne3\) dividing \(F\), the primitive \(s,t\) are both units at \(p\), and just one of the three linear factors \(s-\rho t\), \(\rho^3=1\), vanishes at each prime of \(\mathbb Q(\omega)\) above \(p\). The residue root is fixed by \(T\). In fact, on the normalized cubic with third point \((u,v)\), Vieta gives \(|F|\mid3(us^2+vt^2)\), since the two residual intersections have integer coordinates after scaling by \(D\). Putting \(r=s/t\bmod p\) gives \(r^3=1,\ ur^2+v=0\), hence \(r=-u/v\). Here \(u,v\) are units because \(p\mid ND^3=u^3+v^3\) and \(\gcd(u,v)=1\). In particular \(r=1\) exactly when \(p\mid u+v\). At three the \((1-\omega)\)-valuation of \(\gamma\) is one if \(3\mid F\), and zero otherwise, since \(s,t\) are coprime. [Vieta formulas and integrality criterion (6)](secants.md#prescribed-chord-directions-and-the-genus-of-their-common-cover)

Thus, up to fixed factors depending on \(N,T\), the variable part of \(g\) is \(\prod_{p\notin K(T)}p^{n_pb_p}\) over the split factors of \(N\). The variable part of the principal ideal \((\gamma)\) is \(\prod_{p\in K(T)}\mathfrak p_p^{n_pb_p}\), with one fixed prime ideal above each \(p\). The inert factors and primes of \(D\) outside \(N\) introduce no choices. Two chords with the same bits on \(K(T)\) give elements \(\gamma\) differing by an Eisenstein unit. The six units have arguments separated by \(\pi/3\), while the entire direction interval has width at most \(\pi/6\). Therefore \(\gamma\), and hence \(s,t\), coincide. A line through \(-T\) then determines the residual primitive pair with multiplicity. This proves \(m(T)\le2^k\).

## A binary Sidon code

Suppose two unordered pairs of chord words have the same sum coordinate by coordinate in \(\mathbb Z^h\), with repetitions allowed. Index the four words so the two sides are \(1,2\) and \(3,4\). The factor allocations above give \(g_1g_2=g_3g_4\) and \(\gamma_1\gamma_2/\gamma_3\gamma_4\) an Eisenstein unit. Each side's product has argument in the same open interval of width at most \(\pi/3\), so the unit is one. Since \(-\operatorname{Tr}(\omega\gamma_i)=g_i\), the four numbers \(z_i=-\omega\gamma_i/g_i\) have real part \(1/2\) and satisfy \(z_1z_2=z_3z_4\). Writing \(z_i=1/2+i y_i\) recovers \(y_1+y_2\) and \(y_1y_2\) from the product. The two unordered pairs of \(z_i\) coincide. Each \(z_i\) determines \(t/s\), and thus the chord. This proves the \(B_2\) property.

If \(B_2(h)\) is the largest size of such a code in \(\{0,1\}^h\), then \(m(T)\le B_2(h)\). Counting the possible pair sums already gives \(m(T)(m(T)+1)/2\le3^h\). The published binary-code bound gives \(B_2(h)\le2^{0.5753h}\) for all sufficiently large \(h\), with the finitely many smaller dimensions absorbed in \(C\). [Cohen, Litsyn and Zémor, *Binary \(B_2\)-Sequences: A New Upper Bound*](https://doi.org/10.1006/jcta.2000.3127)

For a refinement, let \(V\) be the ternary image of the group generated by the endpoints under the split coordinates of \(\chi_N\). For each \(p\mid N,\ p\equiv1\bmod3\), let \(\ell_p:V\to\mathbb F_3\) be the corresponding coordinate expressed using either nontrivial cube root as generator. The bit for \(\{P,Q\}\) is one exactly when \(\ell_p(\chi_N(P)-\chi_N(Q))=0\). Zero functionals give constant bits, and proportional nonzero functionals give duplicate bits. Thus \(h\) in the \(B_2\) bound may be replaced by the number of distinct nonzero projective functionals \([\ell_p]\). Likewise \(k\) may be replaced by the number of distinct \([\ell_p]\) with \(\ell_p(\chi_N(T))\ne0\). If those active functionals span a space of dimension \(j\), their common bit pattern depends only on the zero or projective class of the evaluation vector in their dual. For \(j\ge0\) this gives the further bound \(m(T)\le1+(3^j-1)/2\). These refinements apply even when the inactive coordinates span a large space. [The cubic-root character respects the elliptic group](crt-lifts.md#the-full-residue-map-respects-the-elliptic-group)

At the square-free example \(N=2724248230569896697541\), the third point is \((-41039550,41571781)\). The neutral split primes dividing \(u+v\) are \(7,139,547\); the other seven split factors are active. The two known positive directions are \((1303,756)\) and \((367,228)\). Their gaps are \(547,139\) and their Eisenstein norms factor as \(73\cdot109\cdot409,\ 409\cdot661\), respectively. Thus their active bits distinguish the two genuine decompositions. Large support and large projected dimension can still occur in the bound, which leaves the general logarithmic estimate for \(m(T)\) open. [Exact four-pair example](secants.md#infinitely-many-genuine-parallelograms-with-four-positive-coprime-pairs)

## What three or more concurrent chords force

Let \(m=m(T)\ge2\) and write the chords as \(\{P_i,Q_i\}\), \(P_i+Q_i=T\). Use the free abelian group \(\Gamma\) generated by their endpoints in the exact-denominator subgroup \(G_q\), where \(N=dq^3\), and let \(r=\operatorname{rank}\Gamma\). All \(2m\) endpoints are distinct even after identifying a point with its negative. Indeed a tangent sum \(2P\) is unique by the tall-sum theorem. An oriented common endpoint would determine its partner. If two chords instead use \(P\) and \(-P\), then \(P,T-P,T+P\) give three unsigned pairs in rank at most two. They are distinct: a collision gives \(T=O\), a tangent center \(T=\pm2P\), or a point of order two. The rank-two ternary cap bound rules them out. [Tall-sum uniqueness](parity%20cubes%20and%20primitive%20sums.md) · [Torsion and the rank-two cap](crt-lifts.md#rank-bounds-and-an-exact-independence-certificate)

Let \(V=\chi_N(\Gamma)\) include the ramified coordinate when \(9\mid N\), and put \(w=\chi_N(T)\). Then \(w\ne0\), since the direction injection proved above forces \(K(T)\ne\varnothing\). Each chord gives a projective line through \([w]\) containing its two distinct cap points \([\chi_N(P_i)],[\chi_N(Q_i)]\), neither equal to \([w]\). Different chords give different lines, since a line contains at most two cap points. Any three of these lines in one projective plane would give six cap points there, exceeding the plane maximum of four. Thus the \(m\) projective points obtained from the lines in \(\mathbb P(V/\langle w\rangle)\) themselves form a cap. Three concurrent chords require \(\dim V\ge4\), hence at least four distinct split primes of \(N\) if \(9\nmid N\), or three if \(9\mid N\). Since \(T,P_1,P_2,P_3\) generate their endpoints, any three chords span rational rank exactly four. [Cubic-root character and the projective plane bound](crt-lifts.md#the-full-residue-map-respects-the-elliptic-group)

There is a stronger binary statement in high rank. Put \(w_2=T\bmod2\Gamma\), which is nonzero by the distinctness of the two endpoint signatures in \(G_q/2G_q\). Let \(v_i\) be the image of \(P_i\) in \((\Gamma/2\Gamma)/\langle w_2\rangle\). Changing the endpoint gives the same \(v_i\). If \(j\le4\) of these vectors were dependent, the \(2j\) unsigned endpoint signatures would lie in a space of dimension at most \(j\) in \(G_q/2G_q\). For \(j=1,2,3,4\) the respective upper bounds are \(1,2,4,6\). Each is smaller than \(2j\). Hence every subset of at most four directions is independent, and the sums of zero, one or two different \(v_i\)'s are all distinct. In particular

\[
                    1+m+\binom m2\le 2^{r-1}.
\]

Every four concurrent chords span rational rank exactly five, by this inequality and generation by \(T,P_1,\ldots,P_4\). [Binary bounds valid in every ambient rank](parity%20cubes%20and%20primitive%20sums.md#why-seven-vertices-are-impossible)

When \(N\) is even or \(N\equiv\pm2\bmod9\), every five concurrent chords span rational rank exactly six. To prove this assume their rank is five. The vectors \(v_1,\ldots,v_5\) then form a circuit in a binary space of dimension four, so their sum is zero. Among the 32 ways of choosing one endpoint from each chord, exactly 16 give a binary sum of zero: switching one choice changes the sum by \(w_2\ne0\). Each of these 16 transversals is rationally dependent by the five-point saturation theorem in the stated congruence classes. Over \(\mathbb Q\), let \(Z_i=P_i-T/2\). Every four of the \(Z_i\) are independent modulo \(\mathbb QT\) by the four-chord rank just proved. Thus their five images have a unique dependence up to scaling, say \(\sum c_iZ_i=bT\), and each \(c_i\ne0\). A transversal consists of \(T/2+\epsilon_iZ_i\) with signs \(\epsilon_i=\pm1\). Dependence forces \(\sum c_i\epsilon_i=-2b\), by first projecting to the quotient by \(\mathbb QT\). Absorb the signs of the \(c_i\) into the \(\epsilon_i\). Subsets with equal sums of positive numbers form an antichain, so at most \(\binom52=10\) sign choices can work. This contradicts 16. Six generators again give the matching upper rank. [Five-point saturation](parity%20cubes%20and%20primitive%20sums.md#why-seven-vertices-are-impossible)

## Angle and norm restrictions on the prime choices

There is an exact identity for the endpoint sums. Put \(g=s-t,\ L=s^2+st+t^2,\ U=u/D,\ V=v/D\). On the chord write the coordinates as \((U+sz,V-tz)\). The restricted Fermat equation is \(Fz(z-z_1)(z-z_2)=0\); the residual roots correspond to the two endpoints. At \(z=-(U+V)/g\) the coordinates sum to zero, so the cubic evaluates to \(-N\). Substitution, including a double residual root, gives

\[
                (a+b)(c+e)=(U^2-UV+V^2)\frac{g^2}{L}.
\]

Every positive coordinate sum belongs to \((N^{1/3},(4N)^{1/3})\) since the diagonal pair is excluded. Thus the values \(L/g^2\) of all chords through the given center differ by a factor smaller than \(4^{2/3}<3\).

Complement every inactive split bit and keep every active bit as it is. Up to a fixed positive multiplier, \(L_i/g_i^2\) is then the product of \(p^{n_p}\) for its active one-bits and \(p^{2n_p}\) for its inactive one-bits. Any strict inclusion of supports would increase this product by at least seven. Consequently the transformed chord words form an antichain under inclusion. In particular, if only two active bits vary, three concurrent chords require that at least one inactive bit *also varies*. More generally, after fixing all inactive bits any subfamily with \(j\) active bits varying has at most \(\binom{j}{\lfloor j/2\rfloor}\) chords, by the antichain bound.

There is a weighted distance consequence. Let \(J_i\subseteq K(T)\) be the active one-bits. The unique primitive Eisenstein integer obtained from \(\gamma_i\bar\gamma_j\) by dividing its two coefficients by their positive gcd, up to a unit, has norm

\[
        \prod_{p\in J_i\triangle J_j}p^{n_p}.
\]

Indeed the common fixed prime ideals and common varying prime powers cancel as rational factors, including the ramified factor, and at a remaining split prime only one of the two conjugate ideals occurs. Its argument modulo \(\pi/3\) equals the angle between the directions. For distinct chords this is nonzero and has tangent smaller than \(\sqrt3/35\). As in the Eisenstein angle calculation, the norm is therefore at least \(343\), or \(381\) when \(N\) is cube-free. A center-sensitive lower bound follows by putting \(X=\max(|u|,|v|)\) and \(h_0=DN^{1/3}/X\). The real estimate \(L-\lambda\le2h_0/3\) for the admissible slope interval and the angle derivative bound \(\sqrt3/2\) give angular diameter at most \(h_0/\sqrt3\). After a unit rotation an Eisenstein integer off the real axis has imaginary part of magnitude at least \(\sqrt3/2\). It follows that

\[
  \prod_{p\in J_i\triangle J_j}p^{n_p}
   \ \ge\ \max\left\{343,\ \frac{9X^2}{4D^2N^{2/3}}\right\}.
\]

Any collection of active coordinates whose full product falls strictly below this threshold can be deleted while retaining an injective projection of the chord words. This gives \(m(T)\le2^a\) whenever all but \(a\) active prime powers have product below the threshold together, even if their number is large. If only two active bits vary and three chords occur, each of the two prime powers must exceed the threshold or equal it: any three vertices of a two-dimensional binary cube have a pair differing in just the first coordinate and another differing in just the second. [Angle estimates and the primitive Eisenstein norm](secants.md#a-direction-invariant-and-the-obstruction-to-positive-deformation)

## Three chords require six split primes

Let \(B(P)\) consist of the split prime factors dividing the coordinate sum of \(P=(a,b)\). At each \(p\in B(P)\) the whole prime power \(p^{n_p}\Vert N\) divides \(a+b\). At every inert prime dividing \(N\), all endpoint sums have valuation \(v_p(N)\). If \(3\mid N\), primitivity gives \(3\mid a+b\), \(v_3(N)\ge2\), and all sums have valuation \(v_3(N)-1\). Thus every coordinate sum equals one common positive factor times the product of its split prime powers. Different unsigned pairs have distinct sums because \(a+b\) and \(N\) determine \(ab=((a+b)^3-N)/(3(a+b))\). Their sets \(B(P)\) are incomparable, since any strict inclusion would give a ratio at least seven. Two cannot cover all split primes: this would imply \(N\mid (a+b)(c+e)<(4N)^{2/3}<N\) for \(N>16\), and the smaller inputs have at most one unsigned pair. More generally, whenever the supports of three endpoints cover all split primes, they are pairwise disjoint. Otherwise an overlapping split prime divides their coordinate-sum product divided by \(N\), an integer strictly between one and four. [Endpoint valuation calculation](primitive-meridians-and-units.md#an-exact-small-support-consequence)

At an inactive split prime both endpoint letters of a chord are zero or neither is zero, by \(\chi_N(P)+\chi_N(Q)=\chi_N(T)\). At an active split prime equal letters are both nonzero. Unequal letters consist of zero and the center letter. Therefore the number of times a column occurs in a paired row is either \(0,2\) for every chord at an inactive prime, or \(0,1\) for every chord at an active prime. The symmetric difference \(B(P)\triangle B(Q)\) is precisely the active disagreement mask \(K(T)\setminus J\). Distinct chords have different disagreement masks by the ideal-direction injection.

For a nontangent chord of nonzero sum its two unsigned endpoints are distinct. Their common factors cancel from the ratio of coordinate sums, leaving two coprime products \(A,B\) which partition the prime powers in its disagreement mask. Both products exceed one, and \(\max(A/B,B/A)<\kappa=4^{1/3}\). A product equal to one would either force identical sums or a ratio at least seven. In particular a disagreement mask uses at least two bits. When \(k\le2\) there is at most one such mask, while a tangent already has unique decomposition.

When \(k=3\), three chords force all three two-element masks to occur. Indeed, a balanced three-element mask makes its largest prime power at least the product of the other two divided by \(\kappa\). It then exceeds \(\kappa\) times either of those two, because \(7>\kappa^2\), and only one two-element mask can also be balanced. In the three-chord case the three active powers \(l_1,l_2,l_3\) are therefore pairwise within a factor \(\kappa\). Up to a common factor the six endpoint sums are \(b_i l_j\) for \(1\le i,j\le3,\ i\ne j\), with \(b_i\) products of inactive powers. The three \(b_i\) are distinct, and each pair is within a factor \(\kappa\) by comparison at its common \(l_j\). Their three supports form an antichain, requiring at least three *varying* inactive coordinates.

For arbitrary \(k\) there is a finite proof that \(h\ge6\). With at most five split prime factors, take six distinct unsigned endpoints as above. Encode their supports by \(h\)-bit integers. Enumerate six incomparable supports with no two covering the ground set, and partition them into three unordered pairs. Retain a matching if no column has a pair of count one and another of count two, and its three symmetric differences are distinct. A column containing count one must be active. Columns identically zero have no effect on the masks. For \(h=1,2,3,4,5\) the numbers retained are respectively \(0,0,0,0,125\). At \(h=5\), every matching has three rows covering the ground set with some overlap, contradicting the triple-product condition. The table gives the four possibilities up to relabeling the five prime coordinates. The six entries in each row are the binary supports written in decimal, paired consecutively. The last column points to an impossible triple of endpoint indices.

| Paired supports | Labeled matchings | Overlapping cover |
| --- | ---: | --- |
| \((3,5),(6,24),(9,17)\) | 15 | \(1,2,4\) |
| \((3,5),(9,17),(10,20)\) | 30 | \(2,4,5\) |
| \((3,12),(5,18),(6,24)\) | 60 | \(1,2,4\) |
| \((3,12),(5,18),(10,20)\) | 20 | \(1,2,4\) |

The dependency-free integer checker enumerates all matchings directly. It also checks the denominator formula, coordinate-sum identity, active bits, both genus-two square conditions and the common modulus below on 78 actual tangent and secant directions. These include 30 denominators divisible by three, 66 directions with a nontrivial common modulus and six nonzero repeated centers. [Runnable verifier](../code/check_829_concurrent_chords.mjs)

There is a specific further restriction at \(k=3,h=6\). Three incomparable supports on the three inactive primes must consist of all singletons or all two-element sets: a singleton and an incomparable two-element set are complementary and admit no third member. Choose a transversal from the three chords so its three active factors \(l_j\) are all distinct. If the inactive supports are the two-element sets, the three selected endpoint supports cover all six positions with overlap, already excluded. In the singleton case the three selected supports cover all six disjointly. The ratio of their coordinate-sum product to \(N\) is an integer in \((1,4)\). An inert divisor \(p^e\Vert N\) would contribute \(p^{2e}\ge4\). If \(3\nmid N\), the ratio is one. If \(3^e\Vert N\), its remaining factor is \(3^{2e-3}\), which forces \(e=2\). Thus \(N\) must be nine times a product of six distinct split prime powers. The endpoint sums have the form \(3b_i l_j\) for \(i\ne j\), with each of \(b_1,b_2,b_3,l_1,l_2,l_3\) one of these six full prime powers. In particular square-free \(N\) with only three active primes would need at least seven distinct split primes to support three chords.

## A genus-two reduction controlled by odd exponents

Let \(C=u^2-uv+v^2\), \(L(s,t)=s^2+st+t^2\), and define the binary quartic

\[
  Q(s,t)=9(us^2+vt^2)^2-12(s^3-t^3)(u^2s-v^2t).
\]

For every chord \(Q(s,t)\) is an integer square. Indeed the quadratic for the two residual parameter values in the normalization through \((u,v)\) has coefficients \(s^3-t^3,\ 3(us^2+vt^2),\ 3(u^2s-v^2t)\). The roots are rational. The square-free part \(\delta\) of \((a+b)(c+e)\) is exactly the product of the primes with odd \(n_p\) in the active disagreement mask: all contributions at inert, inactive and ramified primes have even valuation. The exact product formula above shows that \(\delta C L(s,t)\) is also a square. Therefore the slope \(x=s/t\) is the first coordinate of a rational point on

\[
             \mathcal C_{\delta,u,v}:\quad
             y^2=\delta C (x^2+x+1)Q(x,1).
\]

These are smooth genus-two curves after projective completion. Projection from \((u,v)\) on \(F_{ND^3}\) is the degree-two quotient by the involution exchanging the two residual intersections. The four distinct geometric halves of the center are its ramification points. Their directions are distinct, since a degree-two fiber containing a ramified point is already full. The residual discriminant \(Q\), a binary quartic, therefore has four simple zeros. At \(t=0\) its value is \(-3u^2s^4\ne0\). At either root \(s/t\) of \(x^2+x+1\), its value is \(9(us^2+vt^2)^2\ne0\), since \(u,v\) are real, rational and nonzero. The sextic is square-free. Each slope determines its unique chord.

Let \(k_{\rm odd}\) count active primes raised to an odd exponent in \(N\). Assuming uniform boundedness by \(B_2\) of the rational points on every smooth projective genus-two curve over \(\mathbb Q\), this proves \(m(T)\le B_2\,2^{k_{\rm odd}}\). In particular all active exponents may be even, with no restriction on their number or on the rank of the cubic twist. Unconditionally the same argument applies the uniform Mordell–Lang bound to the Jacobians of the displayed genus-two curves, giving a bound depending additionally on their ranks. For square-free \(N\), every active exponent is odd, so the number of twists in this reduction can still be \(2^k\). [Caporaso, Harris and Mazur, *Uniformity of rational points*](https://doi.org/10.1090/S0894-0347-97-00195-1) · [Dimitrov, Gao and Habegger, *Uniformity in Mordell–Lang for curves*](https://annals.math.princeton.edu/2021/194-1/p04)

## A residue test for dense active support

Define the common integer

\[
 G=\prod_{\substack{\ell\mid D,\ \ell\mid u+v\\\ell\ne3}}
       \ell^{v_\ell(D)}
       \prod_{\substack{\ell\mid N\\\ell\equiv2\bmod3}}\ell^{v_\ell(N)}.
\]

The two products may overlap. The exact direction formula and the allocation of its factors give \(G\mid g_i=s_i-t_i\) for every chord, including at an inert prime dividing both \(D\) and \(N\). Also \(G\mid u+v\): at each prime in \(G\), \(\ell\ne3\) and \(u^2-uv+v^2\) is a unit, so \(v_\ell(u+v)=v_\ell(N)+3v_\ell(D)\). In particular \(G\) is coprime to the active powers. In the Eisenstein ring \(\mathcal O=\mathbb Z[\omega]\),

\[
 \gamma_i\equiv(1-\omega)t_i\pmod{G\mathcal O},\qquad
 t_i\in(\mathbb Z/G)^\times .
\]

For \(p\in K(T)\), choose a generator \(\pi_p\) of its previously selected prime ideal. Every active agreement mask \(J_i\) has the same image under

\[
 J\longmapsto\prod_{p\in J}[\pi_p^{n_p}]
 \quad\text{in}\quad
 (\mathcal O/G\mathcal O)^\times/
 \bigl((\mathbb Z/G)^\times\,\operatorname{im}\mu_6\bigr).
\]

Indeed the ideal factorization writes \(\gamma_i\) as a fixed generator times this product times an Eisenstein unit. All factors are units modulo \(G\). When \(G=1\), read the group as trivial. If the subset-products on any \(k-b\) of the generators are distinct, then \(m(T)\le2^b\) by first fixing the other \(b\) bits. This gives an unconditional fixed logarithmic power on centers for which \(b=O(\log\log(3N))\), at arbitrary active support size.

A binary test uses the Legendre symbols \((p/\ell)\), with columns indexed by active primes \(p\) of odd exponent and rows by odd prime divisors \(\ell\mid G\). Write \(+1,-1\) as \(0,1\) and let the binary rank be \(\rho\). Then \(m(T)\le2^{k-\rho}\) unconditionally, and genus-two uniformity gives \(m(T)\le B_2\,2^{k_{\rm odd}-\rho}\). In fact \(C\equiv3v^2,\ L(s,t)\equiv3t^2\bmod\ell\), and these are units since \(\ell\ne3\). The square condition \(\delta C L(s,t)\in\mathbb Q^{\times2}\) forces \((\delta/\ell)=1\) on each row. The odd-exponent disagreement vector therefore lies in the kernel. There need be no rows when \(D=1\) and \(N\) has only split prime factors.

The same common divisor sharpens the weighted distance estimate. The element \(\gamma_i\bar\gamma_j\) is rational modulo \(G\mathcal O\) and is a unit there. Dividing its two integer coefficients by their gcd preserves this condition. The resulting element \(a+b\omega\) has \(G\mid b\) and \(b\ne0\) for two different directions. Its actual argument is the difference of the two directions, already in the narrow sector about the real axis, since the coefficient gcd is taken positive. Using \(\tan\Gamma<\sqrt3/35\) gives \(|2a-b|>35|b|\). Therefore the active symmetric-difference product \(((2a-b)^2+3b^2)/4\) is strictly larger than \(307G^2\); the center-sensitive bound likewise becomes \(9G^2X^2/(4D^2N^{2/3})\).

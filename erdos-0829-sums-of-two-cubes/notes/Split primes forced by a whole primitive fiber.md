# Split primes forced by a whole primitive fiber

Let \(s_i=a_i+b_i\) for any \(M\ge2\) distinct unordered positive primitive representations \(a_i^3+b_i^3=N\). For \(i\ne j\) put \(g_{ij}=(s_i,s_j)\), \(u=s_i/g_{ij}, v=s_j/g_{ij}\), and

\[
     B_{ij}=\frac{u^2+uv+v^2}{3},\qquad
     L_i=\operatorname{lcm}_{j\ne i}B_{ij}.
\]

Each \(B_{ij}\) is an integer supported entirely on split rational primes \(p\equiv1\bmod3\). Let \(\mathcal S\) be the set of their distinct prime divisors. The following bounds are unconditional and uniform as \(M\to\infty\):

\[
\begin{split}
 \frac1M\sum_i\log L_i&\ge(1/2-o(1))M\log M,\\
 M\log M&\le(4/3+o(1))|\mathcal S|\log N .
\end{split}                                                     \tag{1}
\]

If all these split primes already divide \(N\), then

\[
       M\le(2/3+o(1))
           \left(\frac{\log N}{\log\log N}\right)^2.
\]

This condition imposes no size or exponent restriction on any prime of \(N\). More generally, \(|\mathcal S\setminus\{p:p\mid N\}|\le(\log(2N))^A\) gives a fixed logarithmic power. If every \(B_{ij}\) divides \(N^A\), then \(M\le(2A+o(1))\log N/\log\log N\) for fixed \(A>0\). A superpolynomial fiber in \(\log N\) would therefore require superpolynomially many distinct split primes outside \(N\) in these pair factors. The argument leaves open how many such primes can actually appear.

For **all** unordered nonnegative representations of \(n\), including different coordinate gcds, a uniform polylogarithmic bound for the number of distinct external split primes in these chord intercepts is **equivalent to Erdős #829**. If all the chord primes divide \(n\), the full unordered count is at most \((4/3+o(1))(\log n/\log\log n)^2\). [Full-fiber argument](#all-coordinate-gcds-at-the-same-integer) · [Erdős #829](https://www.erdosproblems.com/829)

## What do the pair factors measure?

**Takeaway.** \(B_{ij}\) is exactly the product of the two residual factors of the primitive chord intercept, one for each orientation of the second pair.

For \(P=(a,b),Q=(c,d)\) let \(s=a+b,\ t=c+d,\ g=(s,t)\) and \(-Q=(d,c)\). Set

\[
 D(P,Q)=|ad-bc|,\quad d(P,Q)=(a-c,b-d),\quad
 A(P,Q)=(N,D(P,Q)),\quad E(P,Q)=\frac{D(P,Q)}{d(P,Q)A(P,Q)}.
\]

The primitive integral equation of the chord has constant term of absolute value \(D(P,Q)/d(P,Q)\). Then \(E(P,Q)\) is a positive integer, and

\[
\begin{split}
 d(P,Q)d(P,-Q)&=\frac{|s-t|}{g},\\
 E(P,Q)E(P,-Q)&=\frac{(s/g)^2+(s/g)(t/g)+(t/g)^2}{3}.             \tag{2}
\end{split}
\]

To prove integrality, \(d(P,Q)\) divides \(D(P,Q)\). For \(p^e\parallel N\), the two denominators \(b,d\) are units. Write \(x=a/b,\ y=c/d\) in \(\mathbb Z_p\). If \(p\mid d(P,Q)\), the units \(x,y\) agree modulo \(p\), as do \(b,d\). The identity \((x^3-y^3)=N(b^{-3}-d^{-3})\) gives \(v_p(x-y)=e+v_p(b-d)\). At \(p=3\) the two factors of 3 in lifting the respective cube differences cancel. Hence \(v_p(d(P,Q))=v_p(b-d)\) and \(v_p(D(P,Q))=e+v_p(d(P,Q))\). If \(p\nmid d(P,Q)\), the necessary divisibility follows directly from \(A(P,Q)\mid D(P,Q)\).

Every primitive sum satisfies \(N^{1/3}<s<(4N)^{1/3}\) for \(N>2\). A fixed \(s\) determines the unordered pair since \(ab=(s^3-N)/(3s)\), so the sums in (2) are distinct. We prove the first equality prime by prime. It suffices to consider \(p\mid s-t\). Put \(r=v_p(s-t)\), \(e_0=v_p(g)\). The two gcd valuations on the left are \(\min(r,v_p(a-c))\) and \(\min(r,v_p(a-d))\). One has

\[
 (a-c)(a-d)=(s-t)\left(a-\frac{s+t+N/(st)}{3}\right).                \tag{3}
\]

If \(e_0>0\), then \(v_p(s)=v_p(t)=e_0\). In fact the gcd of the two cube-sum factors \(s\) and \(a^2-ab+b^2=s^2-3ab\) divides 3. At \(p=3\mid s\) the latter factor has valuation exactly one. Thus \(v_p(N/(3st))=-e_0\), both at 3 and at every other \(p\mid g\). The other terms in the parentheses of (3) are integral, so the two gcd valuations sum to \(r-e_0\).

If \(e_0=0\), the parentheses in (3) are integral at \(p\). For \(p=3\), use \(N\equiv s\equiv t\not\equiv0\bmod3\) to see \(s+t+N/(st)\equiv0\bmod3\). When \(c\not\equiv d\bmod p\), at most one of \(a-c,a-d\) is divisible by \(p\); (3) makes its valuation at least \(r\). Otherwise \(p\) is odd since \(t\) is a unit. Write \(h=a-b,\ h'=c-d\). The exact identity

\[
 h^2-(h')^2=(t-s)\frac{s^2+st+t^2+3(h')^2}{3s}
\]

has a \(p\)-adic unit as its final factor. For \(p\ne3\) reduce using \(s\equiv t,\ h'\equiv0\bmod p\). For \(p=3\) use \(v_3(s^2+st+t^2)=1\) and \(3\mid h'\). Since 2 is a unit, the gcd valuations in question are \(\min(r,v_p(h-h'))\) and \(\min(r,v_p(h+h'))\), whose sum is \(r\). This completes the first identity.

The product of the two projective determinants is exactly \(N|s-t|(s^2+st+t^2)/(3st)\), by subtracting \(s^2(c-d)^2\) from \(t^2(a-b)^2\). The two branch gcds satisfy \(A(P,Q)A(P,-Q)=Ng^3/(st)\). Dividing these identities gives (2). [Branch gcds at every prime, equation (4)](Eisenstein%20product%20ideals%20and%20common%20determinant%20factors.md)

The normalized units \(u,v\) are equal modulo 3. For \(3\nmid N\) this follows from \(s\equiv t\equiv N\bmod3\). If \(3^e\parallel N\), then \(e\ge2\), \(v_3(s)=v_3(t)=e-1\), and \((a^2-ab+b^2)/3=s^2/3-ab\equiv1\bmod3\). Thus dividing the sums by \(3^{e-1}\) gives the same nonzero residue. It follows that \(u^2+uv+v^2\) has 3-adic valuation exactly one. Every other prime divisor has \(u/v\bmod p\) of exact order three, proving the split-prime assertion.

There is a direct three-point divisibility. Order three distinct vectors on the positive arc and write their primitive linear relation \(uP+vQ=wR\), where \(R\) has intermediate slope and \(u,v,w>0\). The coefficients are pairwise coprime, since any prime dividing two would divide both coordinates of the remaining primitive vector. Strict convexity of the cubic norm gives \(L=u+v-w>0\). The entire part of \(uvw\) supported on primes \(p\equiv2\bmod3\) divides \(L\), and its 3-part divides \(3L\). For \(p\nmid N\), reduce the cubic modulo any \(p^j\) dividing one coefficient. For example \(p^j\mid u\) gives \(v^3\equiv w^3\bmod p^j\). For an inert \(p^e\parallel N\), first replace \((a,b)\) by \((x,b)=((a+b)/p^e,b)\). The integer binary cubic \(x(3b^2-3p^e xb+p^{2e}x^2)\) then has the fixed unit value \(N/p^e\), and the same congruence follows. At \(3^e\parallel N\) use \(x=(a+b)/3^{e-1}\) and the integral cubic \(x(b^2-3^{e-1}xb+3^{2e-3}x^2)\). Cubing is an automorphism on the units modulo an inert prime power. At 3 the congruence loses at most one power by lifting the cube difference. The cases \(p^j\mid v,w\) follow in the same way, with \(u^3\equiv-v^3\) for the latter. Equivalently, the lcm of the inert parts of the three projective determinants divides the integral affine triangle determinant: the determinant coefficients are their common gcd times the pairwise coprime \(u,v,w\), while the affine determinant is their common gcd times \(L\).

## Why must these primes accumulate across many chords?

**Takeaway.** At a split prime, the total negative valuation of a product over all pairs grows only linearly with occupancy at each level. At the inert primes the positive contributions grow quadratically.

Consider the positive rational number

\[
          W=\prod_{i<j}\frac{(s_i-s_j)^2}{s_i^2+s_is_j+s_j^2}.
\]

Write \(K=4^{1/3}\) and \(\rho=(K-1)^2/(K^2+K+1)<1\). The interval for the sums gives \(W\le\rho^{\binom M2}\). At 3 each pair contributes at least one to \(v_3(W)\), by the equal-unit-residue calculation above.

Fix a split prime \(p\) and a primitive cubic root \(\zeta\in\mathbb Z_p\). A pair with distinct \(v_p(s_i),v_p(s_j)\) makes zero contribution to \(v_p(W)\). For each common valuation \(e\), divide the corresponding sums by \(p^e\). At each level \(p^k\), partition their unit residues into orbits of multiplication by \(\zeta\). If an orbit has occupancy \(n_0,n_1,n_2\), its contribution to \(v_p(W)\) at this level equals

\[
 2\sum_a\binom{n_a}2-\sum_{a<b}n_a n_b
   =\tfrac12\sum_{a<b}(n_a-n_b)^2-\sum_a n_a.
\]

This uses \(x^2+xy+y^2=(x-\zeta y)(x-\zeta^2y)\): equal residues contribute \(+2\), unequal residues in the same orbit contribute \(-1\). An orbit with only one occupied class contributes nonnegatively. If two or more classes are occupied, every participating vertex \(i\) has some \(j\) with \(p^k\mid B_{ij}\). Its lower-bound charge of one can therefore be charged to \(v_p(L_i)\) at this level. Summing gives

\[
                      v_p(W)\ge-\sum_i v_p(L_i).
\]

For an inert \(p\equiv2\bmod3\), every \(s_i\) has the same \(p\)-adic valuation. It is \(v_p(N)\) when \(p\mid N\), since \(T^2+T+1\) has no root modulo \(p\), and zero otherwise. The normalized sums are units. The denominator in each pair is a unit after normalization, whereas a pair of units in the same residue class contributes at least two to \(v_p(W)\). Cauchy–Schwarz on the \(p-1\) unit residues gives

\[
                    v_p(W)\ge M^2/(p-1)-M.
\]

All inert valuations are nonnegative. The product formula, with just the first inert levels up to \(M\), now yields the explicit inequality

\[
\sum_i\log L_i\ \ge\ \binom M2\log(3/\rho)
  +\sum_{\substack{p\le M\\p\equiv2\bmod3}}
          \left(\frac{M^2}{p-1}-M\right)\log p.                       \tag{4}
\]

The fixed-progression prime number theorem and partial summation give \(\sum_{p\le M,\ p\equiv2(3)}\log p/(p-1)=(1/2+o(1))\log M\), while \(\sum_{p\le M}\log p=O(M)\). This proves the first inequality in (1). Each prime power dividing an \(L_i\) is at most \((4N)^{2/3}\) since it divides some \(B_{ij}\). Hence \(\log L_i\le|\mathcal S|\tfrac23\log(4N)\), proving the second inequality. The bound when \(\mathcal S\) contains only primes of \(N\) uses \(\omega(N)\le(1+o(1))\log N/\log\log N\). The elementary latter estimate follows already from \(N\ge\prod_{j=1}^{\omega(N)}(j+1)\). [Koukoulopoulos, prime number theorem for arithmetic progressions](https://doi.org/10.1112/S0010437X12000802)

If \(L_{(1)}\le\cdots\le L_{(M)}\) are the ordered star lcms, (4) applied to the first \(j\) points gives \(\log L_{(j)}\ge(1/2-o(1))j\log j\). The same inequality works for every subcollection. Its use of the actual cubic is through the exact chord identity and the common inert valuations. An arbitrary collection of divisors in the real interval with the same inert valuations and normalized 3-residue also satisfies the product estimate. [Primitive chord interpretation above](#what-do-the-pair-factors-measure)

There is also a conclusion about the individual pairs which require a large new prime. Join \(i,j\) when \(B_{ij}\) has a prime divisor \(p>Y\) outside \(N\). Let \(q=\omega_+(N)+\#\{p\le Y:p\equiv1\bmod3\}\), \(H=\log(2N)\). Every independent set in this graph has size at most \(V=C(q+1)H/\log(2+(q+1)H)\) for an absolute \(C\), by (1) on that subset. Consequently at least \((M^2/V-M)/2\) edges carry such a prime. Indeed a uniformly random vertex ordering gives an independent set of expected size \(\sum_i(1+\deg i)^{-1}\ge M^2/(M+2\#\mathrm{edges})\) by selecting vertices preceding all their neighbors. For any fixed \(A>0\), a superpolynomial fiber would have at least \(M^2/(\log(2N))^{O_A(1)}\) pairs carrying an outside prime larger than \((\log(2N))^A\).

There are square-free inputs with no positive representations and \(\exp(c\sqrt{\log N})\) distinct candidate sums in the same real interval satisfying every prime-factor quadratic and cubic test in the cited construction. The inputs are supported on primes \(1\bmod72\), so all these divisors have the common inert valuations and normalized 3-residue used in (4). The inequality forces \(\exp(c'\sqrt{\log N})\) distinct external split primes among their \(B_{ij}\) for some \(c'>0\). Thus the existing local tests actually allow superpolynomial external-prime support on one input. An upper bound for the true fiber would need an additional fact about its integer points. [Construction of the simultaneously viable divisors](joint%20quadratic%20and%20cubic%20filters.md)

For the four-point input \(N=2724248230569896697541\), the six \(B_{ij}\) have 17 distinct split prime factors. Only \(7\) divides \(N\); the other 16 range from \(13\) to \(225337267\). The accompanying PARI/GP check verifies the exact chord identities and (4) on these four points, and independently checks the two chord identities at all 127 pairwise collisions among unordered coprime positive pairs with both coordinates at most 600. [Exact checker](../code/check_829_split_chord_primes.gp) · [Source of the four pairs](../reports/Four%20primitive%20sums%20of%20two%20positive%20cubes.md)

### All coordinate gcds at the same integer

Let \(X_i=A_i+B_i\) for any \(M\ge2\) distinct unordered nonnegative representations \(A_i^3+B_i^3=n>0\). Write \(u=X_i/(X_i,X_j),\ v=X_j/(X_i,X_j)\), and redefine

\[
  B_{ij}=\frac{u^2+uv+v^2}{3^{[u\equiv v\pmod3]}},
 \qquad L_i=\operatorname{lcm}_{j\ne i}B_{ij}.
\]

These are integers supported on split primes. At \(p=3\), coprime units \(u,v\) have \(v_3(u^2+uv+v^2)=1\) exactly when their residues agree. For \(p\ne3\), a root again gives a nonidentity cube root of unity. Each \(X_i\) divides \(n\), lies in \([n^{1/3},(4n)^{1/3}]\), and uniquely determines its unordered pair. The endpoints of this closed interval allow a zero coordinate and a diagonal pair. The bound \(B_{ij}\le(4n)^{2/3}\) still holds. Indeed \(X_i\equiv X_j\equiv n\bmod3\), so if the normalized unit residues fail to agree, the common gcd is divisible by 3, absorbing the factor of 3 in \(u^2+uv+v^2\le3(4n)^{2/3}/(X_i,X_j)^2\).

Let \(\mathcal S\) again collect all prime divisors of the \(B_{ij}\), and let \(H=\log(2n)\). The same product \(W\) with \(X_i\) in place of \(s_i\) satisfies \(W\le\rho^{\binom M2}\), \(v_3(W)\ge0\), and the same split-prime bound \(v_p(W)\ge-\sum_i v_p(L_i)\). The latter proof already stratified by \(v_p(X_i)\). All inert valuations of \(W\) are nonnegative. If \(p^3\nmid n\), every \(X_i\) has the same \(p\)-adic valuation for inert \(p\). For \(p\nmid n\) every \(X_i\) is a unit, and for \(p\parallel n\) or \(p^2\parallel n\), every pair is primitive at \(p\), so \(v_p(X_i)=v_p(n)\). Thus

\[
\binom M2\log(1/\rho)+
\sum_{\substack{p\le M,\ p\equiv2\bmod3\\p^3\nmid n}}
       \left(\frac{M^2}{p-1}-M\right)\log p
\ \le\sum_i\log L_i\
\le \frac23 M\,|\mathcal S|\log(4n).                                 \tag{6}
\]

In particular \(M\ll 1+|\mathcal S|H\), using only the real term. The fixed-progression Mertens estimate \(\sum_{p\le x,\ p\equiv2(3)}\log p/(p-1)=(1/2)\log x+O(1)\) follows by partial summation from the prime number theorem with its fixed-modulus error term. The omitted weight satisfies

\[
\sum_{\substack{p\equiv2\bmod3\\p^3\mid n}}\frac{\log p}{p-1}
 \le \sum_{\substack{p\le H\\p\equiv2\bmod3}}\frac{\log p}{p-1}
       +O\!\left(H^{-1}\sum_{p\mid n}\log p\right)
 \le \tfrac12\log H+O(1).
\]

Consequently

\[
        M\big(\log M-\log H-O(1)\big)
                    \le \frac43|\mathcal S|\log(4n).                  \tag{7}
\]

If \(\mathcal S\subseteq\{p:p\mid n\}\), then \(|\mathcal S|\le(1+o(1))H/\log H\). Along any sequence with \(M\gg (H/\log H)^2\) in the sense of a fixed positive lower multiple, \(\log M-\log H\ge(1-o(1))\log H\). Substitution gives \(M\le(4/3+o(1))(H/\log H)^2\), and smaller multiplicities satisfy the bound as well. If \(\sum_{p\equiv2(3),\ p^3\mid n}\log p/(p-1)=o(\log H)\), (6) gives the sharper coefficient \(2/3\), including for inputs supported entirely on split primes with arbitrary exponents. [Fixed-progression prime number theorem with error term](https://doi.org/10.1112/S0010437X12000802)

For every external prime \(p\nmid n\), the geometric interpretation is exact even for different coordinate gcds. Both endpoints are primitive at \(p\), \(X_i,X_j\) are units there, and the unit case of (3) gives

\[
 v_p(d(P_i,P_j)d(P_i,-P_j))=v_p(X_i-X_j).
\]

The projective determinant product formula used in (2) holds for arbitrary coordinate gcds. Its factor of 3 at \(p=3\nmid n\) cancels the prescribed factor in \(B_{ij}\). It follows at **every** external prime that

\[
  v_p(B_{ij})
    =v_p\!\left(\frac{D(P_i,P_j)}{d(P_i,P_j)}\right)
      +v_p\!\left(\frac{D(P_i,-P_j)}{d(P_i,-P_j)}\right).
\]

Here \(-P_j\) denotes interchange of the coordinates. Therefore \(\mathcal S_{\rm ext}=\{p\in\mathcal S:p\nmid n\}\) consists precisely of the external primes dividing the constant term of a primitive integral equation of at least one of these chords. In particular each such prime splits. For example \(4104=2^3+16^3=9^3+15^3\). The coordinate gcds are 2 and 3. The sums \(18,24\) reduce to \(3,4\), giving \(B_{12}=37\) and \(W=1/37\). The checker also verifies the external intercept identity on all 746 repeated unordered pairs in the box of coordinates up to 600, including 441 with different coordinate gcds. [Exact mixed-gcd computation](../code/check_829_split_chord_primes.gp)

The target \(M\ll H^C\) for some fixed \(C\) is equivalent to \(|\mathcal S_{\rm ext}|\ll H^A\) for some fixed \(A\). Indeed (6) gives \(M\ll1+(\omega(n)+|\mathcal S_{\rm ext}|)H\), whereas \(B_{ij}\le(4n)^{2/3}\) gives \(|\mathcal S_{\rm ext}|\ll M^2 H\). The same equivalence holds after disregarding all external primes up to \(H^{A_0}\) for any fixed \(A_0>0\), since their number is at most \(H^{A_0}\). The ordered nonnegative count is \(2M-\mathbf1_{\{n=2t^3,\ t\in\mathbb Z_{>0}\}}\), so the equivalence covers the original counting convention. The two-point case and the possibility \(M\le1\) cause no exceptions. These estimates leave the required upper bound for \(\mathcal S_{\rm ext}\) open.

## What can two anchors distinguish?

**Takeaway.** If all residual factors on the edges incident to two specific anchors use only \(r\) distinct primes, then \(M\le 2+\exp(18^9(2r+1))\). This yields a fixed logarithmic power for \(r=O(\log\log(3N))\) regardless of the primes on the other edges. The statement holds for the raw sums on the full nonnegative fiber as well, since the ramified 3-factor in the two-anchor ratios cancels.

Let \(a,b\) be two distinct anchor sums and \(\omega^2+\omega+1=0\). For any other sum \(t>0\) define

\[
 x=\frac{t-\omega a}{t-\omega^2a},\qquad
 y=\frac{t-\omega b}{t-\omega^2b}.
\]

At an anchor, dividing numerator and denominator by the ordinary gcd makes the two factors coprime away from the ramified prime. Conjugation preserves the valuation at that prime, so it cancels. Thus \(x,y\) belong to the norm-one group supported on the \(r\) split rational primes. The rank of this group is at most \(r\) because its two valuations over each split prime sum to zero and the ordinary Eisenstein unit group is finite.

Inverting the two fractional linear expressions gives

\[
 (a-b)\omega+(b\omega-a\omega^2)x
        +(b\omega^2-a\omega)y+(a-b)\omega^2xy=0.                       \tag{5}
\]

All coefficients are nonzero. With terms ordered as \(1,x,y,xy\), the coefficient determinant is nonzero because (5) gives a nonconstant invertible Möbius correspondence between \(x\) and \(y\). Consequently the subsums \(1,x\) and \(1,y\) cannot vanish together with their complements. Vanishing of the \(1,xy\) subsum would require \(xy=-\omega^2\). Substitution gives \(t^2+2(a+b)t+ab=0\), impossible for positive \(t,a,b\). Every solution supplied by the fiber is therefore nondegenerate. The triples \((x,y,xy)\) lie in a multiplicative group of rank at most \(2r\). The three-variable Evertse–Schlickewei–Schmidt bound gives the stated count, and \(x\) uniquely recovers \(t\). [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/abs/math/0409604)

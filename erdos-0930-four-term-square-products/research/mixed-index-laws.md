# Algebraic relations between the two indices and an explicit abc triple

Write \(B(x)=x(x+1)(x+2)(x+3)\) and \((3+\sqrt 8)^j=U_j+V_j\sqrt8\). Outside a fixed finite set, a pair \(n<m\) with \(B(n)B(m)\) square has \(n=(U_j-3)/2\) and \((2m+3)^2=4T_r(V_j)+5\), with \(j\) odd and \(r\ge3\) odd. Each \(j\) supplies at most one pair. The estimates used below are unconditional: \(P^-(r)\gg\sqrt{\log(2jr)/\log\log(3jr)}\), and \(\log m/\log n\to\infty\) on any sequence of distinct pairs. Here \(P^-(r)\) is the least prime factor of \(r\). [Prime-divisor bound](mixed-diophantine.md) · [Reduction and separation](evenindex.md) · [Uniqueness of the odd partner](odd-pairs.md)

## Zero density on every algebraic relation between the indices

**Theorem.** For each nonzero \(P\in\mathbb Q[X,Y]\), the number of indices \(j\le J\) supporting a pair with \(P(j,r)=0\) is
\[
 O_P\!\left(\frac{J}{\log\log(3J)}\right).
\]
Thus the number of such pairs with the earlier start at most \(X\) is \(O_P(\log(2X)/\log\log\log X)\) as \(X\to\infty\). This applies to every finite collection of algebraic relations by taking their product. In particular no algebraic index law can realize a positive upper density of even-block parameters.

**Polynomial sieve.** Suppose first that \(F\in\mathbb Z[X]\) has \(g\ge1\) distinct irreducible factors over \(\mathbb Q\). Fix \(d\ne0\) in \(\mathbb Z\). Count \(j\) for which every prime divisor of \(F(j)\) outside \(d\) divides \(r\). For \(\sqrt J\le j\le J\), the roughness bound gives \(P^-(r)>z=(\log J)^{1/3}\) for all sufficiently large \(J\). Ignore the finitely many primes dividing \(d\), the leading coefficients, the discriminant of the squarefree part of \(F\), and the index primes in the number fields of its roots. For any other \(p\le z\), every root class of \(F\) modulo \(p\) is forbidden. Let \(\rho(p)\) count these classes. Prime-ideal Mertens gives
\[
 \sum_{p\le z}\rho(p)/p=g\log\log z+O_F(1).
\]
Indeed the roots of each irreducible factor for good primes are the degree-one prime ideals of its root field above \(p\). The prime ideals of degree at least two have bounded reciprocal sum. For a nonmonic factor, multiply a root by its leading coefficient and omit the corresponding finite exceptional set of primes. Distinct factors have disjoint root sets at primes outside their pairwise resultants. [Garcia and Lee, number-field Mertens theorem (M2)](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/explicit-mertens-theorems-for-number-fields/969F21CD6A8BA66944D9CF1A99A8AC80)

By CRT the exact surviving fraction modulo the product \(M\) of those primes is \(\prod_{p\le z}(1-\rho(p)/p)\ll_{F,d}(\log z)^{-g}\). We have \(M\le\exp(O(z))=J^{o(1)}\), so completing the last period costs at most \(M\). Including \(j<\sqrt J\) proves the sharper bound \(O_{F,d}(J/(\log\log J)^g)\) for this divisibility condition.

**Proof of the theorem.** Factor \(P\) over \(\mathbb Q[X,Y]\). A factor depending only on \(X\) gives finitely many \(j\). An irreducible factor of \(Y\)-degree at least two stays irreducible in \(\mathbb Q(X)[Y]\) by Gauss's lemma. Outside finitely many degree drops, any integral root on specializing \(X=j\) makes that specialization reducible. Quantitative Hilbert irreducibility gives \(O_P(\sqrt J\log J)\) such \(j\). [Cohen, *The Distribution of Galois Groups and Hilbert's Irreducibility Theorem*](https://doi.org/10.1112/plms/s3-43.2.227) · [Zywina, Theorem 1.2](https://pi.math.cornell.edu/~zywina/papers/Quantitative-HIT.pdf#page=2)

An irreducible linear factor can be written \(A(X)Y+B(X)\) with relatively prime integer polynomials over \(\mathbb Q\). There exist integer polynomials \(L_1,L_2\) and a nonzero integer \(D\) such that \(L_1A+L_2B=D\). If \(A\) is nonconstant, then \(A(j)\mid D\) at every integral root with \(A(j)\ne0\), giving finitely many \(j\). Constant \(A\) and nonconstant \(B\) give the polynomial sieve above, taking \(F=B\) and \(d=A\). A constant value of \(r\) contributes finitely many pairs by the fixed-index hyperelliptic bound. Finally \(j\le\log X/\log(3+\sqrt8)+O(1)\) when the earlier start is at most \(X\). [Fixed-index finiteness](evenindex.md)

There is also a restriction with no assumed algebraic relation. For each fixed \(F\) as above and each fixed \(0<\delta<1\), all but \(o(J)\) indices \(j\le J\) have the following property: every possible \(r\) misses at least \((1-\delta)g\log\log\log J\) distinct prime divisors of \(F(j)\). To see this for \(j\ge\sqrt J\), count just the good primes through \(z\). In a complete period, their divisibility indicators are independent by CRT, with mean \(g\log\log\log J+O(1)\) for their sum and variance at most its mean. Chebyshev's inequality and the same \(J^{o(1)}\) incomplete-period error finish the proof. This is a statement about typical ambient indices; the actual set supporting pairs might itself be much smaller.

## A single abc family that suffices for global finiteness

**Theorem.** If infinitely many pairs exist, infinitely many coprime positive abc triples from the identity
\[
 m^3(m+2)+(2m+3)^3=(m+1)(m+3)^3
\]
have quality at least \(4/3-o(1)\). Consequently, for any fixed \(\kappa<4/3\), the upper bound \(C\ll\operatorname{rad}(ABC)^\kappa\) restricted to this one family of coprime triples \(A+B=C\) implies that only finitely many two-block pairs exist.

**Proof.** The identity follows by expansion, or by substituting \(x=m+1\) into \(x(x+2)^3-(x-1)^3(x+1)=(2x+1)^3\). The gcd of its first two terms divides 27. Indeed \(m+2\) is coprime to \(2m+3\), \(\gcd(m,2m+3)\mid3\), and \(\min(v_3(m),v_3(2m+3))\le1\). After dividing this gcd out, \(C\asymp m^4\) and
\[
 \operatorname{rad}(ABC)\le (2m+3)\operatorname{rad}(B(m)).
\]
If \(d\) is the common squarefree part, \(\operatorname{rad}(B(m))\le\sqrt{dB(m)}\ll \sqrt d\,m^2\). Always \(d\le B(n)\ll n^4\); outside the fixed exceptional set one even has \(d=\operatorname{sf}(V_j^2-1)\ll n^2\). Along any infinite sequence of distinct pairs, \(n=m^{o(1)}\), so \(\operatorname{rad}(ABC)\le m^{3+o(1)}\). Division of the two logarithms gives the stated quality. The normalized heights grow without bound, so infinitely many triples are distinct.

For full ordinary abc this identity gives \(\operatorname{rad}(B(m))\gg_\epsilon m^{3-\epsilon}\) and \(\operatorname{sf}(B(m))\gg_\epsilon m^{2-\epsilon}\) for all \(m\). Bauer and Bennett mention a private abc argument by P. G. Walsh supporting finiteness for two four-term blocks. They give neither the calculation nor a quality threshold in that paragraph. The ordinary-\(abc\) argument here gives finiteness with an unspecified cardinality. Under Baker's explicit inequality a separate bound for each pair gives the exact cardinality one. [Bauer and Bennett, final section](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=6) · [Conditional uniqueness and quantitative counterexample implication](explicit-abc.md)

## An elliptic-curve consequence with prescribed rational torsion

Every hypothetical infinite sequence of pairs produces elliptic curves with rational torsion containing \(\mathbb Z/2\mathbb Z\times\mathbb Z/6\mathbb Z\), ordinary Szpiro ratio at least \(22/3-o(1)\), and modified Szpiro ratio at least \(8-o(1)\). The latter ratio uses \(\max(|c_{4,\min}|^3,c_{6,\min}^2)\) in place of \(|\Delta_{\min}|\). [Barrios, definitions of the modified ratio and prescribed torsion families](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/208/1/115150/lower-bounds-for-the-modified-szpiro-ratio)

Take \(A_0=m^3(m+2)\), \(C_0=(m+1)(m+3)^3\), \(s=m(m+3)\), and \(w=2m+3\). The curve
\[
 E_m:\quad y^2=x(x+3A_0)(x+3C_0)
\]
has three rational nonzero points of order two. It also contains \(P=(s^2,s^2w^2)\). At this abscissa the last two factors in the equation are \(m^2w^2\) and \((m+3)^2w^2\). Its tangent slope is \(\tfrac12(w^2+m^2+(m+3)^2)=3(s+3)\). Since \(A_0+C_0=2s^2+18s+27\), the doubling formula gives \(x(2P)=9(s+3)^2-3(A_0+C_0)-2s^2=s^2\). Thus \(2P=-P\) and \(P\) has exact order three.

The integral-model invariants satisfy \(\Delta=16\cdot3^6(A_0C_0(C_0-A_0))^2\asymp m^{22}\) and \(c_4=144(A_0^2-A_0C_0+C_0^2)\asymp m^8\). At every bad prime \(p>3\), the three factors \(A_0,C_0,C_0-A_0\) share no prime, so \(c_4\) is a unit and the reduction is multiplicative. At 2 the valuation of \(c_4\) is 4. At 3 write \(A_0=gA, C_0=gC\) with \(g=1\) or 27 and \(\gcd(A,C)=1\). Then \(v_3(A^2-AC+C^2)\le1\): if the quadratic form vanishes modulo 3 then \(A+C\equiv0\) and \((A+C)^2-3AC\) has valuation 1. Hence \(v_3(c_4)\le9\). Each integral minimalization removes a fourth power from \(c_4\) and the corresponding twelfth power from \(\Delta\). These facts keep both invariants within absolute constant factors of the displayed orders of growth. The conductor \(N_m\) satisfies \(N_m\ll\operatorname{rad}(A_0C_0(C_0-A_0))\), since multiplicative reduction has conductor exponent one and the exponents at 2 and 3 are bounded absolutely. [Local conductor formula and references](https://www.lmfdb.org/knowledge/show/ec.conductor)

On pairs from an infinite family, the preceding radical estimate yields \(N_m\le m^{3+o(1)}\). Comparison with \(|\Delta_{\min}|\asymp m^{22}\) and \(|c_{4,\min}|^3\asymp m^{24}\) proves both ratio bounds. The unbounded minimal discriminants distinguish infinitely many isomorphism classes.

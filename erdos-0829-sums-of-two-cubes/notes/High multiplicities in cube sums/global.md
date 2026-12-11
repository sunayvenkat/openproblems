# Prime targets and the distribution of shared-coordinate multiplicities

Let \(U(n)\) be the number of unordered positive pairs of cubes summing to \(n\). For \(k>1\), let \(b(k)\) be the largest number of unordered positive triples representing \(k\) that all share the same strictly largest coordinate \(t\). Equivalently, for each integer \(t^3<k\), count the unordered solutions \(a^3+b^3=k-t^3\) with \(a,b<t\), and take the maximum. Put \(H=\log(3n)\).

## Can the targets be actual primes, even in prescribed progressions?

### Takeaway

Every fixed binary fiber occurs inside infinitely many prime ternary fibers, with a common strict maximum. For every fixed positive multiplicity \(j\), every modulus \(q\), and every reduced residue class \(c\bmod q\) consistent with sums of three cubes modulo 9, there are at least \(X^{2/3-o_{j,q}(1)}\) primes \(p\in[X/2,X]\) with \(p\equiv c\bmod q\) and \(b(p)\ge j\). Under Manin's conjectural upper bound on one fixed cubic surface, \(2/3\) is the exact exponent for every fixed \(j\ge2\).

### Cited Findings

- Heath-Brown and Moroz's Theorem 2 counts distinct prime values of an irreducible primitive binary cubic in a shrinking square in the positive quadrant, with any fixed simultaneous congruences if there is no fixed prime divisor. The count is asymptotic to a positive constant times \(Y^2(\log Y)^{-1-2c_F}\) for a suitable \(c_F>0\). Their coefficient and onset are allowed to depend on the fixed polynomial. [Original theorem and box, p. 2](https://ora.ox.ac.uk/objects/uuid%3Af9bbed32-c170-427e-b683-8fd72a426827/files/m98f5c889f0f41496bdbd5f3cfca2b711#page=2)
- Heath-Brown's Theorem 1 bounds off-line integer points of height \(B\) on \(x_1^3+x_2^3=x_3^3+x_4^3\) by \(O_\epsilon(B^{4/3+\epsilon})\). The predicted bound \(O_\epsilon(B^{1+\epsilon})\) is the exponent aspect of the Manin conjecture on this surface. [Heath-Brown, pp. 17–19](https://doi.org/10.4064/aa-79-1-17-30)
- We use Hasse's bound, the group law at local places, and the real uniformization of a cubic curve. [Silverman, Chapters V–VII](https://doi.org/10.1007/978-0-387-09494-6)

### Inferences

**Fixed original input.** If \(U(n)>0\), then \(n\) is a noncube by Fermat's theorem for exponent three. Suppose \(c\) is an invertible value of \(t^3+nu^3\bmod q\). Fix residue representatives for \(t,u\) giving \(c\). Change variables to \(t=x+Lu,\ u=y\), with integral \(L>n^{1/3}\). Apply the congruence version of Heath-Brown–Moroz to
\[
                  F(x,y)=(x+Ly)^3+ny^3.
\]
It is irreducible, and after substitution of the prescribed classes no prime divides all values. At primes dividing \(q\) the fixed value is a unit. At all others the invertible affine change of variables can attain \(t=1,u=0\). In the stipulated shrinking square all \(x,y\) are positive and \(t>un^{1/3}\). Thus every original pair \(A^3+B^3=n\) gives \((uA,uB,t)\), with \(t\) strictly largest. By choosing \(Y\) so the leading cubic at the box center is \(3X/4\), all the resulting prime values are in \([X/2,X]\) for sufficiently large \(X\). This proves the \(X^{2/3-o_{n,q}(1)}\) lower bound. In particular, a prime target forces all resulting triples to be primitive, including inputs with mixed binary gcds.

**Removal of the input-dependent progression restriction.** Given \(q\), choose \(T>1\) divisible by 3 and by every prime factor of \(q\) other than 7, with \(T\equiv1\bmod7\) when \(7\mid q\). Then \(N=1+T^3\) is coprime to \(q\), with \(N\equiv1\bmod9\) and \(N\equiv2\bmod7\) if needed. On \(F_N\), the integral point \(P=(1,T)\) is nontorsion. Indeed at good primes \(\ell\equiv2\bmod3\), the group order is \(\ell+1\), so rational torsion divides six by choosing such primes in fixed progressions. On \(Y^2=X^3-432N^2\) the rational 3-division abscissas would require \(X=0\) with negative square ordinate, or \(X^3=1728N^2\) with \(N\) a cube. Rational 2-torsion on the Fermat cubic requires equal coordinates, since negation swaps them.

For all \(\ell\mid q\), choose open finite-index subgroups of \(F_N(\mathbb Q_\ell)\) whose cosets at \(P\) have integral finite coordinates. Some \(DP\) belongs to all of them. The points \((1+Dk)P\) equidistribute on the connected real circle, so choose \(j\) on an open positive arc disjoint from its inverse. Their common denominator \(m\) is coprime to \(q\), and \(n=Nm^3\) has \(U(n)\ge j\). Modulo \(q\), the values of \(t^3+nu^3\) coincide with those of \(t^3+Nu^3\). Every admissible unit \(c\) occurs. For inert primes, cubing is an automorphism on the units of every prime power. For \(\ell\equiv1\bmod3,\ \ell\ge13\), the smooth curve \(t^3+Nu^3=c z^3\) modulo \(\ell\) has more than three points by Hasse's bound and at most three at infinity, so it has an affine solution which lifts. At 7 the sums of the residues \(0,\pm1\) and \(0,\pm2\) cover the field and each unit solution is smooth. At 3 the units in the cube subgroup of \(\mathbb Z_3^\times\) are exactly those congruent to \(\pm1\bmod9\). For \(9\mid q\), every admissible unit is \(\pm1\) or \(\pm2\bmod9\). The first two classes use \(u=0\), and in the latter two one can take \(u=\pm1\) so that \(c-Nu^3\equiv\pm1\bmod9\). Modulo 3 alone cubing is surjective. The excluded classes \(\pm4\bmod9\) cannot be sums of three cubes. CRT and the fixed-input theorem finish the claim.

For example \(87539319=167^3+436^3=228^3+423^3=255^3+414^3\). The prime \(127241889823=3988^3+9^3\cdot87539319\) is \(1\bmod9\), and the three triples are \((1503,3924,3988),(2052,3807,3988),(2295,3726,3988)\). These identities and primality were checked by trial division through the integer square root.

**Upper exponent.** For \(j\ge2\) and a prime with \(b(p)\ge j\), select a maximum \(t\). The residual \(v=p-t^3\) gives at least \(\binom j2\) nontrivial unordered pairs of binary representations. All are off the lines on the Fermat cubic surface: the rational lines there give coordinate swaps or opposite coordinates, and the coordinates here are positive with distinct unordered rows. There are \(O(X^{1/3})\) choices of \(t\). Counting pairs even without a prime restriction yields
\[
   \#\{p\in[X/2,X]:b(p)\ge j\}\ll_\epsilon
    \frac{X^{7/9+\epsilon}}{j(j-1)} .
\]
The conjectured \(B^{1+\epsilon}\) off-line bound gives \(X^{2/3+\epsilon}\) in the numerator. If the conjecture is formulated for primitive projective representatives, summing over common integer contents preserves the stated \(B^{1+\epsilon}\) order. With the lower bound this gives \(X^{2/3+o(1)}\) for each fixed \(j\ge2\), in every admissible fixed progression.

### Gaps

The prime-value theorem permits an input-dependent onset and shrinking-box exponent. For a moving binary \(n\), this proof gives no sufficiently small first prime witness, or uniform lower coefficient on the expected one-logarithm prime scale. Manin's size estimate on this fixed surface would identify the power \(2/3\) and still leave a large gap at a polylogarithmic moving threshold. [Heath-Brown–Moroz](https://doi.org/10.1112/S0024611503014497) · [Heath-Brown](https://doi.org/10.4064/aa-79-1-17-30)

## How large a limiting mass does one fixed binary fiber force?

### Takeaway

The underlying irreducible pure cubic has average one root per prime. Keeping this feature saves one logarithm in the earlier squarefree amplification and gives an explicit lower coefficient in the limit \(X\to\infty\). Under Dedekind GRH for the pure cubic field, the saving holds uniformly already at \(X\ge n^{2+\epsilon}\).

### Cited Findings

- The earlier unconditional transfer gives \(\gg_\epsilon X^{2/3}/(n^{1/3}\log^2 X)\) distinct squarefree targets, all rough and all with the same largest-coordinate multiplicity as the original binary input. Its lattice estimate for large square factors and its norm argument to remove repeated targets are uniform. [Previous proof, Theorem 3](<../../reports/Divisor classes of elliptic differences.md>)
- The lower-bound fundamental lemma of the sieve gives a fixed positive proportion of the product of local densities when level and sifting limit are sufficiently widely separated fixed powers. [Fundamental lemma](https://pub.math.leidenuniv.nl/~evertsejh/Fundamental%20Lemma.pdf#page=3)
- Garcia and Lee's Theorem 1 (C1) gives the prime-ideal product \(e^{-\gamma}/(\operatorname{Res}_{s=1}\zeta_K(s)\log z)\,(1+o_K(1))\); Louboutin's upper bound gives \(\operatorname{Res}\zeta_K\ll(\log|\Delta_K|)^2\) for cubic fields. On GRH Garcia and Lee provide a uniform error for the reciprocal prime-ideal sum of order \((\log|\Delta_K|+[K:\mathbb Q]\log z)/\sqrt z\). [Unconditional number-field Mertens theorem](https://arxiv.org/pdf/2007.10313#page=2) · [Louboutin, Theorem 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0008414X00028418#page=2) · [GRH bound, equation (12)](https://arxiv.org/abs/2006.03337)

### Inferences

Put \(\mathcal A_\eta(X)=\{X/8\le k\le X:k\text{ squarefree},\ P^-(k)>X^\eta\}\). For an absolute sufficiently small \(\eta>0\), all represented \(n\) satisfy
\[
 \liminf_{X\to\infty}\frac{\log X}{X^{2/3}}\#
    \{k\in\mathcal A_\eta(X):b(k)\ge U(n)\}
        \gg \frac{1}{n^{1/3}H^2(1+\log H)}.                    \tag{1}
\]

Use \(T=X^{1/3}, V=T/n^{1/3}\), \(T/2<t\le3T/4,\ V/8<u\le V/4\). Sieve the two variables in \(t^3+nu^3\) together. For \(p\nmid3n\), if \(\nu_p\) counts the roots of \(x^3=-n\bmod p\), the density of zeros is \(g(p)=[1+(p-1)\nu_p]/p^2\). For \(p\mid3n,\ g(p)=1/p\). On a squarefree modulus \(a\) the number of residue classes is \(\rho(a)=a^2\prod_{p\mid a}g(p)\le 3^{\omega(a)}a\). Counting the rectangular box gives remainder \(O(\rho(a)(T/a+1))\). Summed to \(T^{1/3}\) this is \(T^{4/3+o(1)}\), uniformly. Since \(g(p)\le3/p\) with all small local factors bounded away from one, the dimension-three fundamental lemma gives an absolute fraction of \(TV\prod_{p\le T^{3\eta}}(1-g(p))\), up to this remainder.

Let \(K=\mathbb Q(\sqrt[3]n)\). For \(p\nmid3n\), Dedekind factorization identifies \(\nu_p\) with the number of degree-one prime ideals over \(p\). Thus
\[
      (1-g(p))\,\zeta_{K,p}(1)=1+O(p^{-2})
\]
there, with an absolute constant and all factors positive. For \(p\mid3n\) the left side is at least \(1-1/p\). The prime-ideal Mertens theorem can truncate at underlying rational primes \(p\le z\) because the discrepancy from residue degrees \(\ge2\) is \(o(1)\). Consequently
\[
 \lim_{z\to\infty}(\log z)\prod_{p\le z}(1-g(p))
          \gg \frac{\varphi(3n)}{3n\operatorname{Res}\zeta_K}
          \gg \frac1{H^2(1+\log H)} .
\]
The last inequality uses \(|\Delta_K|\le27n^2\). The earlier removals of \(\gcd(t,u)>1\), of large common primes of \(t,n\), and of remaining large squared prime factors cost \(O(TV(1+\omega(n))/T^{3\eta}+T^{3/2})\). For example each primitive \(p^2\)-condition is a lattice in \((t,n^{1/3}u)\) of determinant \(n^{1/3}p^2\) and shortest length \(\gg p^{2/3}\), since all its nonzero integral norms are multiples of \(p^2\). Each surviving squarefree rough norm comes from \(O_\eta(1)\) pairs: it has at most \(3^{\omega(k)}\) ideals of norm \(k\), and the possible ratios of positive generators in the box are bounded-height cubic units. This proves (1).

**Conditional uniform version.** Assume GRH for \(\zeta_K\). Put \(y=(H+3)^8\). Between \(y\) and \(z\ge y\) the reciprocal prime-ideal sum is \(\log\log z-\log\log y+O(1)\) uniformly, by the cited GRH estimate. Terms of degree at least two have uniformly bounded reciprocal sum, and bad rational primes \(p>y\) contribute \(O(H/y)\) to the difference between the degree-one count and \(g(p)\). Hence \(\prod_{y<p\le z}(1-g(p))\gg\log y/\log z\). For \(p\le y\), the elementary bound with one possible root at inert primes and three at split primes gives \(\prod_{p\le y}(1-g(p))\gg(\log y)^{-2}\), uniformly. Together the full product is \(\gg1/[(\log z)(1+\log H)]\), also when \(z<y\) by the same elementary estimate. For \(X\ge n^{2+\epsilon}\) the preceding sieve and square-removal errors are smaller than this main term for sufficiently large \(X\) depending only on \(\epsilon\). Thus under this GRH,
\[
   \#\{k\in\mathcal A_\eta(X):b(k)\ge U(n)\}
          \gg_\epsilon \frac{X^{2/3}}{n^{1/3}\log X(1+\log H)}.          \tag{2}
\]

### Gaps

The fixed-input lower bound (1) uses no GRH and no uniform onset. Estimate (2) supplies a uniform lower counting result, not an upper bound on binary multiplicities. The residue argument does not imply the predicted distribution of prime values for growing coefficients. [Garcia–Lee](https://arxiv.org/abs/2006.03337) · [Heath-Brown–Moroz](https://doi.org/10.1112/plms/84.2.257)

## Which fixed-level statistic would settle the unrestricted problem?

### Takeaway

It suffices to control a limiting distribution at each fixed integer multiplicity, with no rate of convergence uniform in that multiplicity. An actual rank-eleven fiber puts a lower limit on how fast that distribution can decay.

### Cited Findings

- Elkies and Rogers give eleven independent rational points on a curve 3-isogenous to a cube-sum twist, enabling the fixed-twist denominator construction. [Eleven independent points](https://arxiv.org/pdf/math/0403116#page=10) · [Clearing denominators, Theorem 3 and following paragraph](<../../reports/Divisor classes of elliptic differences.md>)
- Wang's conditional optimal-scale sixth-moment upper bound counts all equal sums of three cubes in an expanding six-coordinate region. A second moment of order \(X\) bounds a threshold \(L\) by \(O(X/L^2)\). The conditional fixed-target log-K3 estimates concern a fixed surface as its coordinate box expands. [Wang](https://arxiv.org/abs/2108.03398) · [Browning–Wilsch](https://doi.org/10.1007/s00029-025-01074-1)

### Inferences

For integers \(j\ge2\) define
\[
 D_\eta(j)=\liminf_{X\to\infty}\frac{\log X}{X^{2/3}}
               \#\{k\in\mathcal A_\eta(X):b(k)\ge j\}.
\]
Even a lower limit suffices, so the required upper estimate could hold only along a separate unbounded subsequence of \(X\) for each \(j\). Suppose there exist constants \(C,a,\delta>0,\ j_0\) such that \(D_\eta(j)\le C\exp(-a j^\delta)\) for all \(j\ge j_0\). Take \(j=U(n)\) when that is at least \(j_0\). Taking logarithms in (1) gives
\[
              aU(n)^\delta\le\tfrac13\log n+2\log H+\log(1+\log H)+O(1).
\]
This proves the full Erdős bound \(U(n)\ll(\log(2n))^{1/\delta}\) without any rank hypothesis. The previous moving-threshold sufficient condition is analytically different: it asks about all positive ternary triples and a threshold changing with \(X\). Here only triples sharing a strict largest coordinate enter.

Conversely there is an absolute \(C_1>0\) with \(D_\eta(j)\gg\exp(-C_1 j^{13/11})\) for all sufficiently large \(j\). On the fixed rank-eleven twist, take a box of side \(O(j^{1/11})\) in the independent multiples. A fixed positive proportion lies on a positive real arc disjoint from its inverse; every canonical height is \(O(j^{2/11})\). Clearing their denominators gives an \(n\) with \(U(n)\ge j\) and \(\log n=O(j^{13/11})\). Apply (1). Therefore the proposed upper tail cannot have an exponent \(\delta>13/11\).

### Gaps

I found no published theorem or conjecture with the fixed-level critical-scale tail just given. The optimal conjectural mean square in Wang's framework does not reach \(X^{2/3}/\log X\) at fixed \(j\). Even the sharp exponent for a fixed \(j\) under Manin's conjecture leaves open the necessary dependence on \(j\). The unconditional all-input claim in [Erdős problem 829](https://www.erdosproblems.com/829) remains unresolved by this route.

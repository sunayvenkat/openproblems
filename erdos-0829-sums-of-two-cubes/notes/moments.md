# Moments of the number of representations by two cubes

## How far can the moment order grow in an unconditional estimate?

### Takeaway

Let \(U(n)\) count unordered nonnegative representations and let \(R(n)\) count ordered nonnegative representations. Put \(c=\Gamma(4/3)^2/(2\Gamma(5/3))\). The product bound for elliptic heights and local cubic roots gives \(\kappa=0.31345334711247\ldots\), with natural logarithms. For every fixed \(0<b<2/(3\kappa)=2.12684494457625\ldots\), there is \(\delta_b>0\) such that, uniformly in integers \(1\le k\le b\log\log X\),

\[
\sum_{n\le X}U(n)^k=cX^{2/3}+O_b(X^{2/3-\delta_b}),\qquad
\sum_{n\le X}\bigl(R(n)/2\bigr)^k=cX^{2/3}+O_b(X^{2/3-\delta_b}).
\]

The same result holds with both coordinates positive. In the Cauchy–Schwarz proof below, the divisor function gives \(b<1/\log4\), the ternary roots give \(b<1/(2\kappa_{\rm H})=1.174126619\ldots\), and the elliptic height gives \(b<1/(2\kappa)=1.595133708\ldots\). Here \(\kappa_{\rm H}=H(1/9)+(\log2)/9\) and \(H(t)=-t\log t-(1-t)\log(1-t)\). Counting primitive vectors in congruence lattices gives the stronger range in the theorem and a sharp distribution law for its multiplicative majorant. [Product bound and exact value of \(\kappa\)](height-root-spherical-code.md) · [Ternary Fourier bound](weighted-ternary-code.md) · [Heath-Brown, Theorem 1](https://doi.org/10.4064/aa-79-1-17-30) · [Brüdern and Vaughan on the area constant](https://doi.org/10.1007/s40879-021-00495-4)

### Cited Findings

- Heath-Brown bounds the nontrivial quadruples on \(x^3+y^3=z^3+w^3\) of height \(H\) by \(O_\eta(H^{4/3+\eta})\), with imprimitive quadruples included. Each pair of different unordered representations gives such a quadruple. Consequently, for \(E_X=\{n\le X:U(n)\ge2\}\), one has \(\sum_{E_X}U(n)^2\ll_\eta X^{4/9+\eta}\). [Primary article, Theorem 1, corollary and p. 19](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)
- De la Bretèche and Browning give upper bounds for submultiplicative functions on binary-form values. In their Theorem 1 the constants and threshold depend on the function-class parameters \(A,B\). For \(h=\tau^t\), even the required bound \(h(p)\le A\) forces \(A\ge2^t\). A fixed-function statement does not supply the growing-moment constants needed here. [Theorem 1 and Corollary 1](https://www.impan.pl/shop/en/publication/transaction/download/product/83099)

### Inferences

Write \(H=\lceil X^{1/3}\rceil\), \(L=1+\log(2H^2)\), and \(\tau\) for the divisor function. The sum \(s=x+y\) divides \(n\), and \(s,n\) determine the unordered pair. Hence \(U(n)\le\tau(n)\). Factoring \(n=sq\) with \(q=x^2-xy+y^2\) gives, for every integer \(t\ge0\),

\[
\sum_{n\le X}U(n)^{t+1}\le\sum_{\substack{0\le x,y\le H\\x+y>0}}\tau(x+y)^t\tau(x^2-xy+y^2)^t.
\]

For each \(s\le2H\) there are at most \(H+1\) ordered pairs in the box. For \(q\le H^2\) there are at most \(6\tau(q)\) pairs of all integers representing \(q\) by the Eisenstein norm. Indeed, its element factorizations allow at most \(v_p(q)+1\) allocations at each split prime and one allocation at other primes, up to the six units. Cauchy–Schwarz bounds the displayed sum by

\[
\left((H+1)\sum_{s\le2H}\tau(s)^{2t}\right)^{1/2}
\left(6\sum_{q\le H^2}\tau(q)^{2t+1}\right)^{1/2}.
\]

If \(d_m\) counts ordered factorizations into \(m\) positive integers, then \(\tau(n)^j\le d_{2^j}(n)\) for every integer \(j\ge0\). At a prime power \(p^e\), induction uses \(d_{2m}=d_m*d_m\) and \((a+1)(e-a+1)\ge e+1\) for each \(0\le a\le e\). Multiplicativity proves the claim. Summing over the first \(m-1\) variables of a factorization gives \(\sum_{v\le Y}d_m(v)\le Y(1+\log Y)^{m-1}\). It follows, without hidden constants depending on \(t\), that

\[
\sum_{n\le X}U(n)^{t+1}\le 5H^2 L^{(3/2)4^t}.
\]

Fix \(b<b'<1/\log4\) and put \(T=\lfloor b'\log\log X\rfloor\). The right side with \(t=T-1\) is \(X^{2/3+o(1)}\) since \(4^{T-1}\log L=o(\log X)\). For \(2\le k\le b\log\log X\), interpolate the \(2\)- and \(T\)-moments **over \(E_X\)** using Hölder with \(\lambda=(k-2)/(T-2)\). Uniformly, \(\lambda\le b/b'+o(1)<1\), so

\[
\sum_{E_X}U(n)^k\ll_{\eta} X^{(4/9+\eta)(1-\lambda)+(2/3+o(1))\lambda}\ll_b X^{2/3-\delta_b}
\]

for a small fixed \(\eta>0\). Outside \(E_X\), the first and all higher positive integral powers of \(U\) coincide. Counting unordered lattice points under the decreasing arc \(x^3+y^3\le X\) gives \(\sum U(n)=cX^{2/3}+O(X^{1/3})\) by unit-square comparison. The change from \(U\) to \(R/2\) on the singleton fibers concerns at most \(O(X^{1/3})\) diagonal inputs \(n=2a^3\), with discrepancy at most one per input. Requiring positive coordinates removes the endpoint inputs \(n=a^3\), and the same exceptional-set proof works directly for this convention.

#### The larger range from elliptic heights and local roots

Fix \(e^\kappa<B<2\). The ordered primitive count at \(m\) is at most \(C_B B^{\omega(m)}\), where \(\omega(m)\) counts the distinct prime divisors of \(m\). Extracting a common coordinate gcd \(g\) with \(g^3\mid n\) gives local factors \(1+uB\) for \(a=3u>0\) and \((u+1)B\) for \(a=3u+1,3u+2\), at \(p^a\parallel n\). Each is at most \(a+1\) since \(B<2\). Each is also at most \(B^a\) because \(B^3>1+B>2\), \(1+uB\le(1+B)^u\) and \(u+1\le2^u\). Consequently \(U(n)\le C'_B F_B(n)\) for the multiplicative function \(F_B(p^a)=\min(B^a,a+1)\). This includes the primitive zero-coordinate pairs at \(m=1\). The function \(x\mapsto\min(x\log B,\log(1+x))\) is concave and zero at zero, so it is subadditive. Thus \(F_B\) is submultiplicative. [Primitive estimate and common-factor sum](height-root-spherical-code.md)

For \(j\ge1\), \(z=0,1\) and \(Y\ge2\), positivity gives

\[
\sum_{m\le Y}F_B(m)^j\tau(m)^z
\le Y\prod_{p\le Y}\left(1+\sum_{a\ge1}\frac{F_B(p^a)^j(a+1)^z}{p^a}\right).
\]

Indeed sum \(YF_B(m)^j\tau(m)^z/m\) first over \(m\le Y\), then extend its Euler product. For \(p>4 B^j\), \(F_B(p^a)\le B^a\) and \((a+1)^z\le2^a\), so the logarithm of the local factor is at most \(4B^j/p\). The sum of \(1/p\) up to \(Y\) is \(O(\log\log(3Y))\), which also follows by using the Euler product for \(\zeta(1+1/\log Y)\). For \(p\le4B^j\), bound its local series by \(\sum_{a\ge0}(a+1)^{j+1}2^{-a}\) using \(F_B(p^a)\le a+1\). Comparison with a gamma integral gives the logarithmic bound \(O_B((j+1)\log(j+2))\) for each such prime. Therefore

\[
\sum_{m\le Y}F_B(m)^j\tau(m)^z
\le Y\exp\!\left(O_B\!\left(B^j\big((j+1)\log(j+2)+\log\log(3Y)\big)\right)\right).
\]

This is \(Y^{1+o(1)}\) uniformly when \(j\log B\le(1-\eta)\log\log Y\) for fixed \(\eta>0\). Given \(b<1/(2\kappa)\), first choose \(b'\) strictly between these two numbers, then choose \(e^\kappa<B<\min(2,\exp(1/(2b')))\). These choices are independent of \(X\) and \(k\). The former Cauchy–Schwarz computation applies with \((C'_B)^t F_B(s)^tF_B(q)^t\) in the summand. Its factors have \(j=2t\), \(z=0,1\) and \(Y=2H,H^2\) respectively. Since \(2b'\log B<1\) and \(\log\log Y=\log\log X+O(1)\), both meet the Euler-product hypothesis with fixed slack for all large \(X\) and \(t\le b'\log\log X\). Also \((C'_B)^t=X^{o(1)}\). Thus \(\sum U(n)^{t+1}\le X^{2/3+o(1)}\) uniformly in this range, and the preceding exceptional-set interpolation gives the stated power saving for \(k\le b\log\log X\).

This argument yields the tail bound, uniform over all \(V\ge2\) and \(2\le k\le b\log\log X\),

\[
\#\{n\le X:U(n)\ge V\}\ll_{b,\eta}
\min\left( X^{4/9+\eta}V^{-2},\;X^{2/3-\delta_b}V^{-k}\right).
\]

#### Counting primitive vectors extends the moment range by a factor of four thirds

Fix \(e^\kappa<B<4^{1/3}\), with \(F(p^a)=F_B(p^a)=\min(B^a,a+1)\) as above. The following raw estimate is uniform for all integers \(t\ge0\) with \(\frac32t\log B\le(1-\eta)\log\log X\), for any fixed \(\eta>0\):

\[
 \sum_{\substack{x,y\ge0\\0<x^3+y^3\le X}}F(x^3+y^3)^t
 \ \le\ X^{2/3+o_{B,\eta}(1)}.                                      \tag{1}
\]

Write \(x=g u,\ y=g v\) with \(\gcd(u,v)=1\), set \(H=X^{1/3}/g\ge1\) and \(N=u^3+v^3\le H^3\). There is a divisor \(q\mid N\) with \(q\le H^2\) and \(\log F(q)\ge\frac23\log F(N)-\log B\). To see this, for each \(p^a\parallel N\) give the \(j\)-th copy of \(p\) cost \(\log p\) and value \(\log F(p^j)-\log F(p^{j-1})\), \(1\le j\le a\). The values are nonincreasing and lie in \([0,\log B]\). Take copies in decreasing order of value per cost, breaking ties so earlier powers come first. With budget \((2/3)\log N\), a fractional final copy achieves at least two thirds of the total value, as taking two thirds of each copy is feasible. Drop that last fraction. The retained copies define the required divisor. The case \(N=1\) uses \(q=1\).

For any such \(q\), \(v\) is a unit modulo \(q\) and \(u/v\) is a cube root of \(-1\) modulo \(q\). At every prime power there are at most three roots, including at \(3\); at \(2\) cubing is an automorphism on the unit group. Thus at most \(3^{\omega(q)}\) lattices \(u\equiv a v\bmod q\) occur. Each contains \(O(1+H^2/q)\) primitive vectors in the nonnegative square of side \(H\). Indeed their rays are distinct and any two have determinant a nonzero multiple of \(q\). Their angular separation is at least \(q/(2H^2)\) whenever there are two rays, by the determinant formula. This proof also handles \(q=1\) and points on the axes.

Sum \(F(q)^{3t/2}B^{3t/2}\) over all eligible divisors and vectors. Since \(q\le H^2\), the primitive sum at this \(g\) is at most

\[
 C H^2 B^{3t/2}
 \prod_{p\le X}\left(1+3\sum_{a\ge1}\frac{F(p^a)^{3t/2}}{p^a}\right).
\]

This product is \(X^{o(1)}\) in the range of (1), by the same two-range Euler estimate above, valid also for real exponents. Submultiplicativity supplies the remaining factor \(\sum_{g\le X^{1/3}}F(g^3)^t/g^2\). Its full Euler product is \(X^{o(1)}\) as well. For \(p>2B^{3t/2}\) the logarithm of its local factor is \(O(B^{3t}/p^2)\), whose sum is \(O(B^{3t/2})\). For smaller \(p\) use \(F(p^{3a})\le3a+1\). The local logarithm is \(O((t+1)\log(t+2))\) by comparison with a gamma integral, and there are at most \(2B^{3t/2}\) such primes. These estimates prove (1), uniformly even when \(H\) is close to one.

Since \(U\le C_B F\), (1) bounds the \((t+1)\)-st moment of \(U\) by \(X^{2/3+o(1)}\). The factor \(C_B^t=X^{o(1)}\) is harmless. Given \(b<2/(3\kappa)\), take \(b<b'<2/(3\kappa)\), then \(B>e^\kappa\) sufficiently close that \(3b'\log B/2<1\). Interpolate as above between Heath-Brown's second moment on \(E_X\) and the moment of order \(\lfloor b'\log\log X\rfloor\). This gives the stated power-saving asymptotic for \(k\le b\log\log X\).

In particular, for fixed \(0<v\le\kappa\), the unrestricted count has the tail

\[
 \#\left\{n\le X:\log U(n)\ge v\,\frac{\log X}{\log\log X}\right\}
 \le X^{\min\{4/9,\ (2/3)(1-v/\kappa)\}+o(1)}.                  \tag{2}
\]

Use the collision estimate and Markov's inequality with \(k\sim b\log\log X\), then let \(b\uparrow2/(3\kappa)\). Thus even a threshold \(v=v(X)\to\kappa\) is met on at most \(X^{o(1)}\) integers. Terms with \(U(n)=0\) are omitted.

#### The same diagonal asymptotic in moving short intervals

Fix \(0<b<2/(3\kappa)\). There are positive \(\epsilon_b,\delta_b\) such that for **every** set of distinct integral shifts \(\mathcal A\subset[-X/2,X]\) with \(1\le|\mathcal A|\le\exp(\epsilon_b\log X/\log\log X)\), and all \(1\le k\le b\log\log X\),

\[
 \sum_{X<x\le2X}\left(\sum_{a\in\mathcal A}U(x+a)\right)^k
 =
 c\sum_{a\in\mathcal A}\big((2X+a)^{2/3}-(X+a)^{2/3}\big)
    +O_b(X^{2/3-\delta_b}).
\]

Consecutive shifts give the moving short-interval count. To prove the statement, expand the power. A tuple using two different shifts \(a,a'\) is supported on at most \(O_\epsilon(X^{11/18+\epsilon})\) centers: it supplies four signed cubes of size at most \((3X)^{1/3}\) whose sum is the nonzero integer \(a-a'\). This uses Parsell's uniform form of Hooley's estimate, with the harmless factor \(|a-a'|^\epsilon\) absorbed in \(X^\epsilon\). Choose \(b<b'<2/(3\kappa)\), \(T=\lfloor b'\log\log X\rfloor\). If the distinct shifts in a tuple have multiplicities \(m_i\), apply Hölder with factors \(U(x+a_i)^{m_i}\) of exponents \(T/m_i\), and the support indicator of exponent \(1/(1-k/T)\). The \(T\)-th moments on \([X/2,3X]\) are \(O(X^{2/3+o(1)})\) by (1). Thus each mixed tuple contributes at most \(X^{2/3-(1-k/T)/18+o(1)}\), with the \(o(1)\) understood after letting the arbitrary \(\epsilon\) decrease. The number of tuples is at most \(|\mathcal A|^k\), which preserves a fixed power saving on taking \(\epsilon_b\) small. The constant tuples give the displayed main term by the unshifted theorem, with a power saving still available uniformly at \(X/2\le X+a\le2X+a\le3X\). [Parsell, *The density of rational lines on cubic hypersurfaces*, Lemma 2.1](https://www.jstor.org/stable/221925) · [Author's proof of the signed estimate, Lemma 5.2.1](https://www.wcupa.edu/sciences-mathematics/mathematics/sParsell/documents/publications/thesis.pdf)

#### The distribution of the divisor majorant on represented integers is sharp

For every fixed \(1<B<4^{1/3}\) and \(0<v<\log B\), the number of **distinct represented integers** \(n\le X\) with \(\log F_B(n)\ge v\log X/\log\log X\) equals

\[
                   X^{(2/3)(1-v/\log B)+o(1)}.                     \tag{3}
\]

The proof of (1) for \(F_B\) only uses \(B>1\). Markov's inequality on its left side gives the upper estimate. For the lower estimate choose \(v/\log B<\theta<1\), and let \(g\) be the product of the primes up to \((\theta/3)\log X\). The prime number theorem gives \(g^3=X^{\theta+o(1)}\) and
\(\log F_B(g^3)=(\theta\log B+o(1))\log X/\log\log X\), since \(F_B(p^3)=B^3\). Every represented \(m\le X/g^3\) supplies a different represented \(n=g^3m\), and \(F_B(n)\ge F_B(g^3)\). The lattice-point main term and collision estimate above give \(\gg (X/g^3)^{2/3}\) choices, also using strictly positive unequal coordinates. Let \(\theta\downarrow v/\log B\).

More generally the left side of (1), for \(t=\lfloor b\log\log X\rfloor\) with any fixed \(b\ge0\), is \(X^{\max(2/3,b\log B)+o(1)}\). Below the transition this follows from (1) and the unweighted count. Above it, interpolate from just below the transition using the uniform bound \(\log F_B(n)\le(\log B+o(1))\log X/\log\log X\), proved by splitting prime factors at \(\log X/(\log\log X)^3\). For the other inequality take \(\theta\uparrow1\) in the construction for (3). The resulting obstruction applies to upper bounds using this majorant, even when the summation is confined to actual sums of two cubes. The construction makes no assertion that their true representation counts are large.

### Gaps

The upper range is \(O(\log\log X)\). Taking a \(k\)-th root in that range only gives an \(\exp(O(\log X/\log\log X))\) bound on the maximum, which the classical divisor bound also gives. No priority claim is made for the derived moment asymptotic.

## Would an all-orders estimate resolve the original question?

### Takeaway

A factorial-type bound \(\sum_{n\le X}U(n)^k\le X^A(Ck)^{Bk}\) with fixed parameters and all positive integers \(k\) is equivalent to a uniform polylogarithmic bound on \(U\), after allowing changes in the constants. [Original question](https://conjectures.io/problems/erdos829-erdos-829)

### Cited Findings

- Classical Hypothesis K at exponent three concerns three summands. Mahler exhibited infinitely many integers with a positive power of \(n\) representations by three positive cubes. Modern estimates for three cubes and moments of cubic Weyl sums study this different number of summands. [Maynard’s account and the explicit Mahler identity](https://doi.org/10.1112/jlms.70554)
- Brüdern and Vaughan’s Montgomery–Hooley theorem treats the variance of the distribution of two-cube sums across arithmetic progressions. [Theorem 1.1 and definitions](https://doi.org/10.1007/s40879-021-00495-4)

### Inferences

The forward implication uses \(k=\lceil\log X\rceil\), since \(X^{A/k}\le e^A\). Conversely, if \(U(n)\le C_0(\log(2n))^B\), then for \(X\ge2\), \(\sum_{n\le X}U(n)^k\le X C_0^k(\log(2X))^{Bk}\). The inequality \(z^{Bk}\le e^z(Bk/e)^{Bk}\), applied with \(z=\log(2X)\), gives the asserted form with \(X^2\) and an adjusted constant. This converse also explains why replacing \(U\) by the divisor function cannot prove a factorial-type all-orders estimate.

Let \(W_H(\alpha)=\sum_{1\le x\le H}e^{2\pi i\alpha x^3}\) and let \(r_H(n)\) count ordered representations with coordinates at most \(H\). Orthogonality gives the exact identity

\[
\sum_n r_H(n)^k=\int_{\mathbb T^{k-1}}\left(\prod_{j=1}^{k-1}W_H(\alpha_j)^2\right)W_H(-\alpha_1-\cdots-\alpha_{k-1})^2\,d\boldsymbol\alpha.
\]

A one-variable \(2k\)-th Weyl-sum moment counts equal sums of \(k\) cubes on each side. The identity above imposes \(k-1\) equalities between pairs, which is a different system for \(k>2\).

### Gaps

Even a first-term asymptotic with the diagonal value for every **fixed** \(k\) does not control the maximum. Pointwise control requires quantitative dependence on the growing order.

## Which parametrized collision results are available?

### Takeaway

The Fermat cubic surface admits a complete rational parametrization of two-pair coincidences. Three equal polynomial two-cube sums can occur in explicit sextic families. These constructions give specific fibers of the collision system. [Elkies’s parametrization](https://people.math.harvard.edu/~elkies/4cubes.html) · [Reznick, equations 1.3 and 1.4](https://arxiv.org/abs/2002.00888)

### Cited Findings

- Elkies gives a complete cubic parametrization of the Fermat cubic surface, up to projective scaling. [Author’s formulas](https://people.math.harvard.edu/~elkies/4cubes.html)
- Reznick classifies the equal-sum identities in binary quadratic forms over \(\mathbb C\). His equations 1.3 and 1.4 give three signed rational-form representations, and his example \(xy(x^4-y^4)\) has six representations over \(\mathbb C\). The domain and sign qualifications matter for the positive integer problem. [Primary paper](https://arxiv.org/abs/2002.00888)

### Inferences

On a fixed positive-rank Fermat twist, finitely many distinct positive rational representations have common denominators that can be cleared simultaneously. This accounts for arbitrarily large collision counts at isolated inputs, and any further cube multiple recovers all the same representations. Existing rank-eleven constructions therefore prohibit a uniformly bounded multiplicity. [Elkies and Rogers](https://arxiv.org/abs/math/0403116) · [Silverman’s positive-sector construction](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf)

### Gaps

Neither a parametrization of all positive fibers with three or more different pairs, nor an upper estimate with the factorial dependence on \(k\) required for the full conjecture, was found in the research surveyed.

## How large must a moment be to see one exceptional fiber?

A polynomial bound for a **single** growing moment suffices. The assertion \(U(n)\ll(\log(2n))^A\) for some fixed \(A\) is equivalent to the existence of \(a,C>0\) with

\[
 \sum_{n\le X} U(n)^{\lfloor a\log X/\log\log X\rfloor}\ll X^C.
\]

Taking a root gives \(U(n)\le(\log n)^{C/a+o(1)}\). Conversely, the asserted pointwise estimate bounds this moment by \(X^{1+aA+o(1)}\).

There is a sharp limitation on a deduction using only cube dilation and weighted counts in short intervals. Let \(K(X)\) be positive, nondecreasing and \(o(\log X/\log\log X)\). There exists a larger integer function \(\widetilde U\) with the same represented support and the same support of the primitive denominator counts as the **actual positive unordered** \(U\). It satisfies the exact cube-divisor convolution with nonnegative integer coefficients, and it exceeds every fixed power of the logarithm along a sequence. Yet for every interval \(I\subseteq[X,2X]\), weights \(|w_n|\le1\), and \(1\le k\le K(X)\),

\[
 \left|\sum_{n\in I}w_n\bigl(\widetilde U(n)^k-U(n)^k\bigr)\right|
 \ \le X^{o(1)}(1+|I|X^{-2/3}).                                    \tag{4}
\]

To construct this test function, use the actual rank-one twist \(F_7\). Let \(a(q)\) count its positive unordered rational pairs of exact reduced denominator \(q\), so \(U(7m^3)=\sum_{q\mid m}a(q)\). Infinitely many \(q\) occur, by the positivity of a real arc and the density of multiples of a nontorsion point on the real circle. The true count is \(O((\log(2m))^{1/3})\). Choose a nondecreasing \(L(X)\to\infty\) sufficiently slowly that \(L(X)K(X)\log\log X=o(\log X)\), for example the square root of the infimum of \(\log u/((1+K(u))\log\log u)\) over \(u\ge X\) for large \(X\). At each \(q\) with \(a(q)>0\), add \(\lceil(\log(7q^3))^{L(7q^3)}\rceil\) to \(a(q)\); keep every other primitive count. At \(m=q\) this gives the claimed spikes. The number of contributing \(q\mid m\) is at most \(U(7m^3)\). On the core \(7\) both perturbed and original counts raised to any indicated power are therefore \(X^{o(1)}\) in the dyadic interval. The spacing of consecutive \(7m^3\) there is \(\gg X^{2/3}\), which proves (4). This is a test of what distributional estimates can detect. The true rank-one elliptic height bound distinguishes the two functions immediately. [Rank-one theorem and the \(F_7\) specialization](rank-one-extremal-constant.md)

## Which rational maps can amplify a representation count?

For any nonzero rational \(n,n'\), let \(E_n\) be the smooth cubic \(x^3+y^3=n z^3\) with origin \(O=[1:-1:0]\). A nonconstant rational map \(E_n^k\dashrightarrow E_{n'}\) over \(\mathbb Q\) exists **if and only if** \(n'/n\) is a rational cube. After the corresponding coordinate scaling, every such map is

\[
      (P_1,\ldots,P_k)\longmapsto T+\sum_{i=1}^k[e_i]P_i,
      \qquad T\in E_n(\mathbb Q),\quad e_i\in\mathbb Z.             \tag{5}
\]

This holds separately at every pair of integer right-hand sides and permits the coefficients of the map to depend on them. For the generic equation over \(K=\mathbb Q(t)\) the translation is always \(O\). Thus a rational formula on any number of generic input representations can use the input points nontrivially only on the same cube-free twist. The assertion concerns a map on a dense open part of the product. Finite exceptional sets of inputs can have additional arithmetic identities.

**Proof.** A rational map from an abelian variety to an abelian variety is a homomorphism followed by a translation. A homomorphism from a product is the sum of its restrictions to the factors. Over the field containing \(\omega=e^{2\pi i/3}\), all geometric endomorphisms of the fixed Fermat cubic are defined: scalar multiplication of its affine coordinates by \(\omega\) fixes \(O\) and generates \(\mathbb Z[\omega]\), the maximal order in the quadratic field. In characteristic zero the geometric endomorphism algebra of an elliptic curve with this action is precisely that field. The isomorphism to the fixed cubic obtained by dividing affine coordinates by \(\sqrt[3]n\) is a cubic twist by this scalar action. For any Galois element fixing \(\omega\), descent on a homomorphism between the two twists multiplies its fixed-curve endomorphism by the quotient of their cubic characters. A nonzero endomorphism therefore forces the character of \(n'/n\) to be trivial. Cubeness over the quadratic cyclotomic extension implies cubeness over the base field: if \(\alpha^3=u\) in the quadratic extension, then \((u/\operatorname{Norm}\alpha)^3=u\). After scaling the target, complex conjugation fixes exactly \(\mathbb Z\) among the endomorphisms. This proves (5). [Milne, *Abelian Varieties*, Corollary 3.7](https://www.jmilne.org/math/CourseNotes/AVc.pdf#page=19) · [Silverman, *The Arithmetic of Elliptic Curves*, Chapter III, §9](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

Over \(\mathbb Q(t)\), pull a section back to \(z^3=t\) and scale to the fixed cubic. A map from the projective \(z\)-line to an elliptic curve is constant, by Riemann–Hurwitz. Descent requires this constant to be fixed by the scalar automorphism, whose three fixed points are the flexes at infinity. Only \(O\) is rational. This proves the assertion about translations. The same character argument allows an adaptive choice of the proposed right-hand side \(s\) as a rational function of any specified input points. Work over their function field. If a map genuinely depends on an additional free point of \(E_t\), the nonzero homomorphism in that variable forces \(s/t\) to be a cube in the field of the specified points.

### The degree cost of one denominator for many outputs

Work on the generic product \(E=E_t\) over \(\mathbb Q(t)\). Write \(H\subset E\) for the three geometric flexes at infinity, a subgroup. Suppose a polynomial \(D\) in the affine coordinate pairs of \(k\) inputs is nonzero on \(E^k\) and has degree at most \(\delta_i\) in the \(i\)-th pair. Suppose it simultaneously clears the affine coordinates of a collection of nonconstant maps (5), meaning both coordinates times \(D\) are regular on \((E\setminus H)^k\) for every map. Identify the two signs of a map, since inversion swaps its coordinates. Write each vector of coefficients as \(jv\), \(j>0\), with \(v\in\mathbb Z^k\) primitive up to sign. Let \(J_v\) be its set of multipliers, and put \(W_v=\sum_{a\mid j\text{ for some } j\in J_v}J_2(a)\), where \(J_2(a)=a^2\prod_{p\mid a}(1-p^{-2})\). Then

\[
 \operatorname{diag}(\delta_1,\ldots,\delta_k)
 -\sum_v\bigl(W_v-\mathbf1_{v\text{ is a coordinate direction}}\bigr)vv^\top
 \quad\text{is positive semidefinite}.                              \tag{6}
\]

Consequently the number of distinct unsigned maps is at most

\[
                          k+\left\lfloor\frac{\sum_i\delta_i}{2}\right\rfloor. \tag{7}
\]

To prove (6), let \(\pi:E\to E/H\). The union of the geometric sets \([j]^{-1}H\) over \(j\in J_v\) consists of \(3W_v\) points. On the quotient the points of exact order \(a\) number \(J_2(a)\), and \(\pi\) has degree three and is étale. For a direction \(v\) the inverse images of these points under \(\varphi_v(P)=\sum_i[v_i]P_i\) are distinct irreducible divisors: a primitive integer row can be completed to a matrix in \(\mathrm{GL}_k(\mathbb Z)\). Divisors belonging to different directions are distinct since the two rows give a surjective map to \(E^2\). If \(v\) is a coordinate direction, precisely the three points of \(H\) occur on the input boundary and can be discarded; otherwise none of the divisors is an input boundary component. At the generic point of each retained divisor an output has a pole, so \(D\) must vanish there.

Fix \(z\in\mathbb Z^k\) and restrict to the translated elliptic curve \(P_i=Q_i+[z_i]T\), with the \(Q_i\) generic. The restriction of \(D\) has pole degree at most \(3\sum_i\delta_i z_i^2\), since each input affine coordinate has a simple pole at each flex of \(H\). The generic translate avoids all pairwise intersections of the distinct divisors just counted and meets none of their intersections with the input boundary. Indeed each such intersection has codimension at least two, so its union of translates by this one-dimensional subgroup is still proper. A retained divisor for \(v\) contributes precisely \((v\cdot z)^2\) zeros when \(v\cdot z\ne0\), by separability of multiplication. The zero linear form contributes none on a generic translate. Comparing zeros with poles proves the quadratic inequality for integral \(z\), hence for real \(z\).

Take the trace. For noncoordinate directions \(\|v\|^2\ge2\) and \(W_v\ge|J_v|\). For a coordinate direction \(W_v-1\ge2(|J_v|-1)\), since \(J_2(a)\ge3\) whenever \(a\ge2\). At most \(k\) directions are coordinates. This gives (7).

The coefficient \(1/2\) is attained. For any simple graph on the \(k\) inputs take \(D=\prod_{ij\ \mathrm{edge}}(x_i y_i-x_j y_j)\). Its sum of separate degrees is four times the number of edges. For \(P=(a,b), Q=(c,d)\) on the same twist, the chord law gives

\[
       P+Q=\left(\frac{b^2c-ad^2}{cd-ab},\frac{a^2d-bc^2}{cd-ab}\right).
\]

For instance, putting \(A=b^2c-ad^2,\ B=a^2d-bc^2,\ C=cd-ab\), direct substitution of \(d^3=a^3+b^3-c^3\) gives \(A^3+B^3=(a^3+b^3)C^3\) and collinearity of \((a,b),(c,d),(B/C,A/C)\). The formula for \(P-Q\) exchanges \(c,d\). The common denominator therefore clears all \(k\) input projections and both unsigned maps per edge, including for integer inputs whenever the factors are nonzero. On \(1729=1^3+12^3=9^3+10^3\), the sum and difference are \((46/3,-37/3)\) and \((453/26,-397/26)\); the common denominator \(78\) clears both. Formula (6) also shows directly that the only maps regular into the affine cubic with \(D=1\) are single signed projections. The graph construction counts algebraic maps, whose values can have a negative coordinate. [Explicit three-isogeny](geometry.md)

On a fixed rational fiber \(E_n\) one may furthermore choose different rational translations \(T\) in (5). The number of nonconstant unsigned maps simultaneously cleared by \(D\) is still at most \(\zeta(2)(k+\sum_i\delta_i)\), uniformly in the rank and \(n\). For each primitive direction \(v\) replace the union of torsion sets on \(E/H\) by \(\mathcal T_v=\bigcup_{j,T}[j]^{-1}(-\pi T)\), and put \(W_v=|\mathcal T_v|\). At a given \(j\) there are at most \(W_v/j^2\) translations, since \(\pi\) is injective on rational points and different fibers of \([j]\) are disjoint. Here \(H(\mathbb Q)=\{O\}\). Summing over \(j\) gives at most \(\zeta(2)W_v\) maps in this direction. The same generic-translate comparison as in (6) applies, discounting one only for a coordinate direction with \(O\in\mathcal T_v\). Taking traces yields \(\sum_v W_v\le k+\sum_i\delta_i\). The theorem counts maps that genuinely vary with their inputs.

**Finite checks.** At \(B=\exp(0.31345334711247)\), the divisor-selection procedure satisfied the loss bound \(\log B\) in all 4,796 coprime pairs \(1\le b\le a\le125\). Across all 562 repeated values using \(1\le a<b\le500\), exact integer evaluation checked the cubic identity and the chord collinearity for all 1,132 sums and differences of distinct unordered pairs.

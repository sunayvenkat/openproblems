# Large prime factors in primitive cube sums

Let \(M(N)\) count unordered positive coprime pairs with \(a^3+b^3=N\). Write \(H=\log N\) and \(\delta_*=1-1/\sqrt3=0.42264973\ldots\). A full prime power means \(P=p^{v_p(N)}\) with \(p\mid N\).

1. If \(N\) has a full prime power \(P\ge\sqrt N\), then \(M(N)\le1\).
2. For any fixed \(\eta>0\), a full prime power \(P\ge N^{\delta_*+\eta}\) gives \(M(N)=O_\eta(1)\). Already \(P\ge N^{\delta_*}\) gives \(M(N)\le 2h-1\) for all sufficiently large represented \(N\), where \(h\) counts the distinct prime factors congruent to \(1\bmod3\). For every fixed \(A\ge0\), the weaker condition \(\log P\ge\delta_* H-A\sqrt{H\log H}\) gives \(M(N)\ll_A(\log(2N))^{C_A}\) for an exponent \(C_A\) independent of \(N\).
3. For \(1/3<\alpha<2/3\), the limiting fraction of positive primitive pairs with \(N\le X\) for which \(N\) has a prime \(p>N^\alpha\) is \(\log(2/(3\alpha))\). The same limit holds among the **distinct square-free integers represented** up to \(X\). In particular, the square-root test alone certifies uniqueness on a fraction \(\log(4/3)=0.287682\ldots\) of the represented square-free inputs. The threshold \(N^{\delta_*}\) certifies the logarithmic bound on a fraction \(\log(1+1/\sqrt3)=0.455746\ldots\).

The tests use only the factorization of \(N\). They cover integers with arbitrarily many other primes. The proof also bounds, on every integer, the part of its primitive fiber whose quadratic factor has enough mass on a bounded number of prime powers.

For every fixed \(c<\sqrt3/2\), the square-root uniqueness range extends to \(P\ge\sqrt N-cN^{5/12}\) for all sufficiently large \(N\). Both the exponent and the leading constant of the gap are sharp for a product of at most seven full split prime powers with common local orientations. For a single prime, the construction below gives a certified 649-digit example with two coprime positive pairs and \(1-P/\sqrt N<8\cdot10^{-55}\).

## Uniqueness at the square root

Put \(s=a+b,\ Q=a^2-ab+b^2=N/s\). Then \(N^{1/3}<s\le(4N)^{1/3}\). A fixed \(s\) determines the unordered pair since \(3sab=s^3-N\). At each \(p\ne3\) the prime divides at most one of \(s,Q\), because \(Q\equiv3b^2\bmod s\) and \(\gcd(a,b)=1\). Every \(p\equiv2\bmod3\) dividing \(N\) divides \(s\), and \(3\mid N\) implies \(v_3(s)=v_3(N)-1\).

Suppose \(P\ge\sqrt N\) and \(N>30\). An inert \(P\), or \(P/3\) when \(p=3\), is a common divisor of all possible \(s\)'s exceeding the width \((4^{1/3}-1)N^{1/3}\) of their interval. This gives at most one. For the ramified case use \(N^{1/6}>3(4^{1/3}-1)\) at \(N\ge31\). If \(p\equiv1\bmod3\), then \(P>(4N)^{1/3}\), so \(P\mid Q\) for every pair. Orient each pair so that \(-a/b\bmod p\) is one fixed nontrivial cube root of one. The two orientations exchange the two nontrivial roots, and each lifts uniquely modulo \(P\).

For two distinct oriented pairs \((a,b),(c,e)\), put \(s'=c+e\) and \(\Delta=ae-bc\). Their slopes differ by primitivity, and \(0<|\Delta|<N^{2/3}\). Both \(P\) and \(\gcd(s,s')\) divide \(\Delta\). They are coprime, and both \(s,s'\) divide \(N/P\), so
\[
       \gcd(s,s')\ge \frac{ss'P}{N}>\frac P{N^{1/3}}.
\]
This forces \(|\Delta|>P^2/N^{1/3}\ge N^{2/3}\), a contradiction. Up to \(30\) the positive primitive inputs are \(2,9,28\), each with one pair. The determinant proof also works when \(P\) is any product of coprime full split prime powers, all nonneutral and with fixed local orientations on the collection considered. More precisely, the fractions \(a/s\) in that collection are separated by at least \(P^2/N\), since \(|a/s-c/s'|=|\Delta|/(ss')\). They lie strictly between zero and one.

There is an extension to the **full** Erdős count. Write \(U(n)\) for all unordered positive pairs, allowing any common factor. For \(p^e\parallel n\) with \(e>0\), let \(U^{(p)}(n)\) count those pairs whose gcd is prime to \(p\). Then
\[
 U^{(p)}(n)\ll 1+\frac n{p^{2e}},\qquad
 p^e\ge\sqrt n\ \Longrightarrow\ U^{(p)}(n)\le1.                 \tag{A}
\]
The square-root proof above uses coprimality at \(p\) alone. At every other prime it needs only \(s,s'\mid n/P\) and \(\gcd(s,s')\mid\Delta\), which hold even when the coordinates share other primes. Proportional positive pairs of the same cube sum are equal. The small inputs through 30 now also include \(16=2^3+2^3\), with one pair. For the first inequality, \(P\le(4n)^{1/3}\) gives \(n^{1/3}\ll n/P^2\), so counting all possible \(s\) suffices. For larger split \(P\), use the spacing of the fractions \(a/s\). For inert or ramified \(P\), the spacing of the possible sums is at least \(P/3\), giving \(O(1+n^{1/3}/P)\), which is \(O(1+n/P^2)\) also when \(P>n^{2/3}\).

Consequently any \(p^e\parallel n\) with \(e\le2\) and \(p^e\ge\sqrt n\) certifies **at most one unordered positive representation of any kind**. More generally, write \(n=mp^e\), \(p\nmid m\), \(r=e\bmod3\). Removing the exact \(p\)-part of the two coordinates and summing (A) at the remaining exponents \(r,r+3,\ldots,e\) gives
\[
 \begin{aligned}
 r=1,2:\quad &U(n)\ll 1+e+m/p^r,\\
 r=0:\quad   &U(n)=U(m)+O(e+m/p^3).
 \end{aligned}                                                     \tag{B}
\]
In particular, \(m\le p^r(\log(2n))^A\) suffices for the full logarithmic bound with exponent \(\max(1,A)\) for fixed \(A\ge0\) and \(r=1,2\).

## The critical exponent with different coordinate gcds

Let \(U^{(p)}(n)\) count all unordered positive pairs at \(n\) whose gcd is prime to \(p\). Put \(H=\log n\) and \(P=p^{v_p(n)}\). Uniformly in all other prime factors and their exponents,
\[
\begin{array}{ll}
P\ge n^{\delta_*+\eta} &\Longrightarrow U^{(p)}(n)\ll_\eta1,\\
P\ge n^{\delta_*} &\Longrightarrow U^{(p)}(n)\ll1+\omega(n),\\
\log P\ge\delta_*H-A\sqrt{H\log H} &\Longrightarrow U^{(p)}(n)\ll_A H^{C_A}\qquad (n\ge3).
\end{array}                                                     \tag{D}
\]
Here \(\eta>0\) and \(A\ge0\) are fixed. If \(v_p(n)\le2\), these are bounds for the **entire** positive count. Multiplication by 8, for instance, can introduce nonprimitive pairs even when the specified prime occurs only once.

**Proof.** Index the pairs by \(i\) and write their reduced coordinates as \((a_i,b_i)\), their original gcd as \(g_i\), \(N_i=n/g_i^3\), and \(F_i=\log N_i/H\). For \(\ell^e\parallel n\) put \(w_\ell=e\log\ell/H\) and \(\beta_{i\ell}=v_\ell(N_i)/e\). When \(\beta_{i\ell}>0\), the letter \(r_{i\ell}\in\{0,+,-\}\) labels the cube root \(-a_i/b_i\bmod\ell\), with \(0\) labeling the root \(1\). At three always use \(0\). An absent prime can receive any letter because its coefficient is zero.

Equal letters at \(\ell\ne3\) imply that the two roots agree modulo \(\ell^{\min(v_\ell(N_i),v_\ell(N_j))}\) by unique lifting. At three the same divisor with one fewer power of three divides the cross-determinant, since \(v_3(a_i+b_i)=v_3(N_i)-1\) whenever \(3\mid N_i\). Different unordered pairs have different oriented reduced slopes. Their nonzero cross-determinant has absolute value less than \((N_iN_j)^{1/3}\). Since \(\beta_{i\ell}\beta_{j\ell}\le\min(\beta_{i\ell},\beta_{j\ell})\), this proves
\[
 \sum_{\ell:r_{i\ell}=r_{j\ell}} w_\ell\beta_{i\ell}\beta_{j\ell}
 \le (F_i+F_j)/3+\log(3)/H .                                      \tag{E}
\]
The neutral weight is
\[
 Z_i=\sum_{r_{i\ell}=0}w_\ell\beta_{i\ell}
    =\big(\log(a_i+b_i)+\mathbf1_{3\mid N_i}\log3\big)/H
    =F_i/3+O(1/H).
\]
This uses \(N_i^{1/3}<a_i+b_i\le (4N_i)^{1/3}\).

Take the three usual orthonormal vectors \(e_0,e_+,e_-\), write \(\mathbf1=e_0+e_++e_-\), and give \(z_i\) the \(\ell\)-block \(\sqrt{w_\ell}(\beta_{i\ell}e_{r_{i\ell}}-\mathbf1/3)\). Since \(\sum_\ell w_\ell\beta_{i\ell}=F_i\), (E) gives \(z_i\cdot z_j\le 1/3+\log(3)/H\) off the diagonal. Also \(\|z_i\|^2\le(1+F_i)/3\le2/3\). Each prime uses just three dimensions even when the exponents of its different \(N_i\)'s vary.

More generally, fix letters and require \(\beta_{i\ell}=1\) at a specified set of primes of total weight \(c\). Let \(a\) be the weight fixed at the neutral letter. Removing the fixed blocks subtracts \(2c/3\) from each dot product. If \(c\ge 11/20\), summing the resulting negative off-diagonal bound gives \(O(1)\) pairs for large \(n\). Otherwise project away the vector whose remaining blocks are \(\sqrt{w_\ell}(e_0-(e_++e_-)/2)\). Its squared norm is \(3(1-c)/2\), and its inner product with the \(i\)-th vector equals \((3Z_i-F_i+c-3a)/2\). The resulting vectors \(v_i\) satisfy
\[
 v_i\cdot v_j\le \frac{1-2\Phi}{3}+O(1/H),\qquad
 \Phi=c+\frac{(c-3a)^2}{4(1-c)}.                                  \tag{F}
\]
They retain a uniform positive squared norm. The residual direction with blocks \(\sqrt{w_\ell}\mathbf1\) contributes \((1-F_i)^2/(3(1-c))\). Independently, projection onto \(e_+-e_-\) separately in each remaining block contributes at least \((F_i-Z_i-c+a)^2/(2(1-c))\) by Cauchy–Schwarz. The latter numerator is the square of the remaining nonneutral weight. If \(F_i\le19/20\) the first bound suffices. Otherwise the remaining nonneutral weight is at least \(2F_i/3-11/20-O(1/H)\), which is bounded away from zero for large \(n\).

Thus \(\Phi\ge1/2+\epsilon\) gives \(O_\epsilon(1)\) points by summing (F). At \(\Phi\ge1/2\), normalize the \(v_i\) to unit length. Their off-diagonal products are at most \(t=O(1/H)\) in dimension \(D=3\omega(n)\ll H/\log H\), using \(\omega(n)!\le n\). The Gram sum of \((u+1)(u-t)\) is at least \(M^2(1/D-t)\), where \(M\) is the number of points. Off-diagonal terms are nonpositive, so \(M\ll D\). For \(\Phi\ge1/2-A\sqrt{\log H/H}\), the odd symmetric tensor power argument below in ambient dimension \(\lceil C H/\log H\rceil\) gives \(M\ll_A H^{C_A}\). [Tensor argument](#a-bound-after-specifying-some-prime-factors)

For (D), it suffices to consider large \(n\) and \(c=\log P/H>1/3\) by a fixed margin, as the stated hypotheses ensure. Since \(p\nmid g_i\), a neutral \(P\) would force \(a_i+b_i\ge P/3>(4n)^{1/3}\). Thus \(p\) is split and all pairs can be oriented to the same nonneutral letter. In (F) take \(a=0\). The function \(c+c^2/(4(1-c))\) crosses \(1/2\) at \(c=\delta_*\) with a positive finite derivative. This proves all three bounds.

There is a further restriction on the gcds themselves. For any nonempty collection of \(M\) pairs in one fixed class with \(c\le11/20\), project \(\sum_i v_i\) onto the remaining direction with blocks \(\sqrt{w_\ell}\mathbf1\). Squaring and summing (F) gives
\[
 \left(\frac{3}{MH}\sum_i\log g_i\right)^2
 \le (1-c)(1-2\Phi)+O(1/M+1/H).
\]
In particular, under the middle hypothesis in (D), the number of those pairs with \(g_i\ge n^\gamma\) is \(O(\min(1+\omega(n),\gamma^{-2}))\), uniformly for \(0<\gamma\le1/3\). Indeed \(\Phi\ge1/2\), and if \(\gamma^2\ll1/H\), the bound \(O(1+\omega(n))\) already suffices. When \(c>11/20\), the bound for the whole class is constant.

Two consequences apply directly to the original problem.

* If \(k\) full prime powers of exponents one or two have product at least \(n^{1/2}\), then \(U(n)\ll 3^k(1+\omega(n))\). Partition into at most \(3^k\) choices of letters and use \(\Phi\ge c\). Thus \(k=O(\log\log n)\) suffices even with arbitrary exponents at the other primes.
* Write \(n=mp^e\), \(p\nmid m\), \(r=e\bmod3\in\{1,2\}\). If \(m\le p^{r(1+\sqrt3)/2}\), then
  \[
       U(n)\ll 1+e+\omega(n)\ll\log(2n).
  \]
  Indeed \(p^r\ge(mp^r)^{\delta_*}\). Group by the common \(p\)-power in the two coordinates, leaving the inputs \(mp^t\) with \(t=r,r+3,\ldots,e\) and only \(p\)-primitive pairs at each. Apply (D) to \(t=r\). For \(t\ge r+3\), \(p^t\ge m\), so (A) gives at most one pair per input. If \(3\mid e\), apply the same proof starting at \(t=3\). It gives \(U(n)\le U(m)+O(1+e+\omega(n))\) when \(m\le p^{3(1+\sqrt3)/2}\).

For example \(24\,666\,560=4057\cdot6080=29^3+291^3=92^3+288^3\). The two gcds are one and four, and the prime \(4057\) has logarithmic weight \(0.4881158\ldots\). Through \(10^8\), 16 inputs with a qualifying active prime had pairs with different gcds prime to that prime. The verifier checks the neutral products and the integer divisors used in (E) on every repeated positive input in this range, in both orientations. [Exact enumeration](../code/check_829_large_prime_factors.mjs)

## How close a repeated input can come to the square root

Let \(P\) be a full split prime power or a product of full split powers. Suppose it divides the quadratic factors of two different pairs and that at every factor the two oriented pairs select the same prime ideal in the Eisenstein integers. Assume each pair is coprime at the primes making up \(P\). Write the pairs as \((a,b),(c,e)\), swapping the names of the two pairs to ensure \(x=a/(a+b)>y=c/(c+e)\). Then
\[
       1-\frac{P^2}{N}\ \ge\
            \frac{\sqrt{3P}}{2\,4^{1/3}N^{1/3}}.                     \tag{C}
\]
Indeed, \(x-y\ge P^2/N\) by the cross-determinant argument. Write \(R=N^{1/3}\). The two Eisenstein integers \(a+\omega b,c+\omega e\) are divisible by the same ideal of norm \(P\). Their difference after a rotation
\[
     w=(a+\omega b)-\omega^2(c+\omega e)=(a-e)+\omega b-\omega^2c
\]
is nonzero because its imaginary part is \(\sqrt3(b+c)/2>0\). It is also divisible by \(1-\omega\), since \(a+b\equiv a^3+b^3=c^3+e^3\equiv c+e\bmod3\) and \(\omega\equiv1\bmod(1-\omega)\). This extra prime has norm three and is coprime to the split prime ideals making up \(P\). Hence \(3P\mid |w|^2\). Both \(R-a\le b\) and \(R-e\le c\), and \(a,e<R\), so \(|a-e|\le b+c\). Also \(b+c\le4^{1/3}R(1-x+y)\). These inequalities give (C).

In particular, for \(P\ge\sqrt N/2\) two such pairs force \(\sqrt N-P\ge\sqrt3N^{5/12}/(4\sqrt2\,4^{1/3})\). For a single full prime power close to the square root, the split case automatically permits common orientation, while the inert and ramified cases give at most one pair by spacing the sums. This also applies when the coordinates share factors away from \(p\).

Along any sequence where \(P/\sqrt N\to1\), two pairs in this class in fact force
\[
              \sqrt N-P\ \ge\ (\sqrt3/2-o(1))N^{5/12}.
\]
Here \(1-x+y=o(1)\), so \(b,c=o(R)\), \(a,e\sim R\), and each coordinate sum is \(R(1+o(1))\). The identity \(|a-e|=|b^3-c^3|/(a^2+ae+e^2)\) gives \(|a-e|=o(b+c)\). Hence \(\sqrt{3P}\le |w|\le(1+o(1))(b+c)\le(1+o(1))R(1-P^2/N)\). Factoring \(1-P^2/N\) gives the claim. When \(P/\sqrt N\) is bounded away from one, the quotient \((\sqrt N-P)/N^{5/12}\) instead tends to infinity.

Both \(5/12\) and \(\sqrt3/2\) are attained when \(P\) is allowed to be a product of at most seven full split prime powers. In the Eisenstein integers put
\[
  v=(t-1)-(t+3)\omega,\quad u=\omega v+(1-\omega),\quad
  z=(6t^3+12t^2+28t+3)+(3t^3+12t^2+26t+31)\omega.
\]
Take the two pairs of coefficients of \(zu\) and \(zv\) in the basis \(1,\omega\). Their common sum of cubes is \(N=PM\) with \(P=\operatorname{Norm}(z)\), where
\[
 \begin{aligned}
 P(t)&=27t^6+108t^5+396t^4+675t^3+1140t^2+834t+877,\\
 M(t)&=(3t^2+3t+13)(3t^2+6t+7)(3t^2+6t+11).
 \end{aligned}
\]
For the identity, \(z=-(1-\omega)\overline{u\operatorname{Norm}(u)-v\operatorname{Norm}(v)}/3\). Multiplying the conjugated argument back by its unconjugated value produces a real number times \(1-\omega\), whose two coefficients sum to zero. Since the sum of cubes of two coefficients equals their sum times their Eisenstein norm, the two cube sums agree. Direct multiplication gives their common value above.

For all sufficiently large \(t=6510j\), the four coordinates are positive and give two different unordered pairs. Their respective smaller coordinates have leading terms \(9t^3\) and \(12t^2\), while each larger one has leading term \(9t^4\). Both pairs are primitive and \(\gcd(P,M)=1\) on this progression. To verify these last claims by integer polynomial arithmetic, the prime divisors of the resultants of the two coordinate polynomials for each pair are respectively \(\{3,5,7,31\}\) and \(\{2,3,5,31\}\). Those for \(P,M\) are \(\{3,5,31\}\). At \(t=0\) the pairs are \((-19,96),(90,53)\), \(P=877\) and \(M=1001\). The gcds there equal one, hence equal one throughout the progression. Since \(P\) is prime to three and divides both quadratic factors, each of its prime divisors is split. Each full power in \(P\) is a full power in \(N\). The common ideal \((z)\) fixes the local orientations.

The leading terms give \(M-P=27t^5+O(t^4)\), \(N\sim729t^{12}\). Consequently
\[
              \sqrt N-P=(\sqrt3/2+o(1))N^{5/12}.
\]
The sextic \(P\) is irreducible modulo two. The substitution \(t=6510j\) preserves irreducibility over the rationals, and the resulting integer polynomial has no fixed prime divisor. Such a divisor would divide \(P(0)=877\), whereas 877 is prime, \(877\nmid27\cdot6510\), and a sextic with nonzero leading coefficient cannot vanish on all residues modulo 877. Richert's theorem on integer arguments gives infinitely many positive \(j\) for which \(P(6510j)\) has at most seven prime factors counted with multiplicity. This proves the matching order and constant for a bounded product. [Richert, *Selberg’s sieve with weights*, Theorem 6](https://doi.org/10.1112/S0025579300004563) · [Irving's statement of the integer-argument theorem](https://arxiv.org/pdf/1410.3333#page=1)

There are also infinitely many **square-free** repeated inputs with such a common product \(P\) satisfying \(P/\sqrt N\to1\). Homogenize \(P,M\) to degree six in \(A,B\) and homogenize all four summands to degree four. Their identities persist. The degree-twelve form obtained from \(PM\) has distinct irreducible factors of degrees \(6,2,2,2\), and its value at \((0,1)\) is the square-free integer \(877\cdot1001\). For each sufficiently large fixed integer \(L\), make the unimodular substitution \((A,B)=(Lh+k,h)\). There is still no fixed prime-square divisor. Greaves's binary-form theorem gives infinitely many positive \(h,k\) with square-free value. Then \(A/B>L\), so all summands are positive and the ratio \(P/\sqrt N=\sqrt{P(A/B)/M(A/B)}\) is at least \(1-O(1/L)\). Squarefreeness forces both pairs to be primitive and the two factors coprime. A represented square-free \(N\) is coprime to three, since \(3\mid N\) on a primitive pair forces \(9\mid N\). Thus every prime in the homogenized \(P\) is split. Letting \(L\) grow gives the asserted sequence. The number of prime factors in this square-free sequence remains uncontrolled. [Greaves, *Power-free values of binary forms*](https://doi.org/10.1093/qmath/43.1.45)

For a single explicitly certified prime take \(t=6510(10^{50}+17)\). Here \(P(t)\) has 325 digits, \(N(t)\) has 649 digits, and \(0<1-P(t)/\sqrt{N(t)}<8\cdot10^{-55}\). At \(t=6510(10^{16}+519)\), the 241-digit \(N(t)\) is verified square-free, the 121-digit \(P(t)\) is prime, and \(0<1-P(t)/\sqrt{N(t)}<8\cdot10^{-21}\). Infinitely many prime values of this sextic remain unproved. [Exact PARI/GP checks](../code/check_829_square_root_gap.gp)

There is an exceptional-set bound for repeated inputs in the sharp gap. For fixed \(A>0\), at most \(O_A(X^{1/6})\) integers \(N\le X\) have two such pairs sharing any \(P\ge\sqrt N-A N^{5/12}\). To see this, ignore a bounded initial range so \(P>\sqrt{N/2}\). The quantity
\[
 \frac{N}{P^2}(x-y)
  =\frac{|\Delta|}{P\gcd(s,s')}\,
      \frac{N}{P\operatorname{lcm}(s,s')}
\]
is a positive integer strictly less than two, so it equals one. Choose a generator \(\pi\) of the common ideal and write \(z_1=\pi u,z_2=\pi v\). Then \(|v|\ll X^{1/12}\) and \(|u-\omega^2v|\ll_A1\), the latter by the upper bound for \(|w|\) used in (C). There are \(O_A(X^{1/6})\) choices for \(u,v\) in the Eisenstein lattice. To recover \(N\), put \(\eta=u\operatorname{Norm}(u)-v\operatorname{Norm}(v)\ne0\). Equality of the cube sums gives \(\pi=k(1-\omega)\bar\eta\) for a nonzero rational \(k\). For \(u=u_0+u_1\omega,\ v=v_0+v_1\omega\), put \(d=|u_0v_1-u_1v_0|\). Direct multiplication gives \(s'=3|k|d\operatorname{Norm}(u)\) and \(|\Delta|=P d\). Since \(N=sP\operatorname{Norm}(u)\), the integer in the display equals \(1/(3|k|)\). Thus \(|k|=1/3\), and the positive value of \(N\) is determined. This upper bound also holds with \(P\) restricted to a single full prime power, since in the critical range any nonsplit prime already gives uniqueness.

## A bound after specifying some prime factors

For \(p\mid N\), assign weight \(w_p=v_p(N)\log p/H\). Its three letters are the roots \(-a/b\bmod p\), indexed so that zero denotes the root one. Nonsplit primes, including three, use only this zero letter. The total weight is one. The neutral weight \(n_i\) of any pair satisfies
\[
 n_i=\frac{\log(a_i+b_i)+\mathbf1_{3\mid N}\log3}{H}
     =\frac13+O(1/H).                                                \tag{1}
\]
For two distinct unordered pairs with arbitrary orientations, let \(I_{ij}\) be the weight of the positions with the same letter. Every agreeing prime power divides the nonzero cross-determinant, with a possible factor three lost at \(3\). There \(3^{v_3(N)-1}\) divides both coordinate sums. Hence \(I_{ij}\le2/3+\log3/H\). [Prime-power determinant calculation](crt-lifts.md#the-exact-chord-denominator-from-the-modular-roots)

Consider a subset of pairs for which the letters have been fixed at some primes. Write \(c\) for their total weight and \(a_0\) for the weight fixed to the neutral letter. For \(c<1\), put
\[
                  \Phi=c+\frac{(c-3a_0)^2}{4(1-c)}.                 \tag{2}
\]
If \(c=1\) these letters determine \(s\), hence there is at most one pair. Otherwise the number \(m\) in this subset satisfies the following bounds.

* If \(\Phi\ge1/2+\epsilon\), then \(m=O_\epsilon(1)\).
* If \(\Phi\ge1/2\), then \(m\ll H/\log H\) for large \(N\).
* If \(\Phi\ge1/2-A\sqrt{\log H/H}\) with fixed \(A\), then \(m\ll_A H^{C_A}\).

For the proof take three unit vectors at mutual angles \(120^\circ\) in each of \(\omega(N)\) orthogonal real planes. Use \(e_0\) for the neutral vertex in each plane. Let \(x_i\) have component \(\sqrt{w_p}\) times the indicated vertex at \(p\). Thus \(\|x_i\|=1\) and
\[
                  x_i\cdot x_j=(3I_{ij}-1)/2\le1/2+O(1/H).
\]
Project away the fixed coordinates. Also project away the unit vector on the remaining coordinates proportional to \((\sqrt{w_p}e_0)_p\). The projection onto that vector is
\[
 z_i=\frac{3(n_i-a_0)-(1-c)}{2\sqrt{1-c}}
     =z_*+O\!\left(\frac1{H\sqrt{1-c}}\right),\qquad
 z_*=\frac{c-3a_0}{2\sqrt{1-c}} .
\]
Since \(|z_i|\le\sqrt{1-c}\) and \(1-c\ge\log2/H\), one has \(z_i z_j=z_*^2+O(1/H)\) uniformly even when \(c\) tends to one. The residual vectors \(v_i\) therefore satisfy
\[
 \|v_i\|^2=1-\Phi+O(1/H),\qquad
 v_i\cdot v_j\le1/2-\Phi+O(1/H)\quad(i\ne j).                     \tag{3}
\]
When \(\Phi>1/2+\epsilon\) the nonnegativity of \(\|\sum v_i\|^2\) gives the first bound. More precisely \(m\le(2\Phi-1-O(1/H))^{-1}\) when this denominator is positive, by summing (3) on and off the diagonal.

Use ambient dimension \(D=\lceil C H/\log H\rceil\), where an absolute \(C\) suffices to dominate \(2\omega(N)\) for all large \(N\), since \(\omega(N)!\le N\). For the remaining cases one may suppose \(\Phi\le3/5\), the larger values having already been treated. Normalize the \(v_i\) to length one. For \(\Phi\ge1/2\) their off-diagonal products are at most \(t=O(1/H)=o(1/D)\). The polynomial \((u+1)(u-t)\) is nonpositive on \([-1,t]\). Its sum over Gram entries is at least \(m^2(1/D-t)\), since \(\sum_{i,j}u_{ij}\ge0\) and \(\sum_{i,j}u_{ij}^2\ge m^2/D\) by the trace inequality. The diagonals contribute \(2m(1-t)\), proving \(m\ll D\).

For completeness, unit vectors in growing dimension \(D\) with off-diagonal inner products at most \(K/\sqrt D\) have cardinality \(D^{O_K(1)}\), with only a one-sided bound required. Choose a fixed odd \(j\) large enough that \(K^j/\sqrt{j!}<1/4\). Their \(j\)-th symmetric tensor powers have dimension at most \(d=\binom{D+j-1}{j}\), norm one and off-diagonal products at most \(t=(K/\sqrt D)^j\le1/(2\sqrt d)\) for large \(D\). Put \(b=1/\sqrt d\). The polynomial \((u-t)(u+b)^2\) is nonpositive off the diagonal. Its Gram sum is at least
\[
 m^2\big((2b-t)/d-tb^2\big)=2m^2(b-t)/d.
\]
Indeed the coefficients of \(u^3,u^2,u\) are nonnegative, \(\sum u_{ij}^3,\sum u_{ij}\ge0\) by tensor Gram positivity, and \(\sum u_{ij}^2\ge m^2/d\). The diagonal contribution is \(O(m)\), so \(m=O(d^{3/2})\). Applying this to (3) proves the third assertion.

For a single prime power of weight \(c=\log P/H\) in the range of assertion 2, \(c>1/3\) by a fixed margin for large \(N\). It must be split and nonneutral if any pair exists. Orient all pairs to the same letter. Then \(a_0=0\) and \(c+c^2/(4(1-c))=1/2\) first occurs at \(c=\delta_*\). Its derivative there is \(3/2\). This proves the asymptotic bounds in assertion 2, including the window below the threshold. For example \(8{,}872{,}487=13\cdot17\cdot19\cdot2113=14^3+207^3=140^3+183^3\) has two primitive pairs and \(\log(2113)/\log N=0.478537\ldots\).

Two more consequences apply to arbitrary prime sizes. If some \(k\) full prime powers have product at least \(N^{1/2+\eta}\), all of \(M(N)\) is \(O_\eta(3^k)\) by fixing their letters in at most \(3^k\) ways. The near-threshold polynomial bound also applies when \(k=O(\log H)\) and their log product is at least \(H/2-O(\sqrt{H\log H})\).

On **every** \(N\), count just the representations for which the split prime powers of their \(Q_i=a_i^2-a_i b_i+b_i^2\) include at most \(k\) with product at least \(N^{\delta_*+\eta}\). For fixed \(k,\eta\) there are \(O_{\eta,k}((1+\omega(N))^k)\) such pairs. Assign each pair one witnessing subset. Each subset has at most \(2^k\) sign patterns and these cells have \(a_0=0\) in (2). The witness can differ from pair to pair. Thus any sequence exceeding every logarithmic power must, apart from a polynomially bounded number of pairs, realize its quadratic factors without any such witness for each fixed \(k,\eta\).

The proportion of \(N\) supported on nonsplit primes lowers the necessary size of a split prime. Let \(I\) be the product of the full prime powers at all nonsplit primes, including three, and put \(x=\log I/H\). For fixed \(0\le x<1/3\) define
\[
            \beta(x)=1-2x-\sqrt{1/3-2x+4x^2}.
\]
More precisely, uniformly for \(0\le x\le1/3\), a split prime power of weight \(b=\log P/H\ge\beta(x)+\eta\) gives \(M(N)=O_\eta(1)\). For large \(N\) it must be nonneutral, since \(\beta(x)\ge1/3-x\) and the total neutral weight is \(1/3+O(1/H)\). The inequality for \(\beta\) follows by squaring and using \(1/9+2x/3-3x^2\ge0\). After orientation take \(c=x+b,\ a_0=x\) in (2). The first crossing of \(\Phi=1/2\) is precisely \(b=\beta(x)\), and the gap in \(\Phi\) above the crossing is bounded below in terms of \(\eta\). For instance an inert product of weight \(1/6\) lowers the critical split weight to \(1/3\). With no selected split prime at all, \(\Phi=x/(1-x)\). Thus \(\log I\ge H/3-A\sqrt{H\log H}\) already gives a fixed logarithmic power on its own.

## The exact endpoint bound

Continue with \(P\) split and nonneutral in every pair, and fix its orientation. Write \(\lambda=\mathbf1_{3\mid N}\log3\). Use weights \(v_p(N)\log p\) at each prime, subtracting \(\lambda\) at three. With these weights the total neutral mass of a pair is precisely \(S_i=\log s_i>H/3\), and the entire matching weight of two distinct pairs is at most \(\log|\Delta|\). The residual total after deleting \(P\) is \(W=(1-c)H-\lambda\).

In each remaining block use the standard three basis vectors \(e_j\). Set \(\mu=(m,u,u)\), where \(m=1/[3(1-c)]\) and \(u=(1-m)/2\). Here \(1/3<m\le1\) since \(P\le Q<N^{2/3}\). The vector for pair \(i\) has blocks \(\sqrt w(e_j-\mu)\) for its chosen letters, with \(w\) the adjusted prime weight. Its scalar product with the vector for \(i'\ne i\) is at most
\[
 \log|\Delta|-cH+(\|\mu\|^2-2u)W-(m-u)(S_i+S_{i'})
 \le \log|\Delta|-g(c)H-\lambda(3m^2-1)/2,
\]
where \(g(c)=c+(1-c)\|\mu\|^2=c+(1-c)/2-1/3+1/[6(1-c)]\). At \(c=\delta_*\), \(m=1/\sqrt3\), \(g(c)=2/3\) and \(g'(c)=1\). The function \(g\) is convex and increasing. Thus for \(c\ge\delta_*\) the displayed scalar product is strictly negative because \(|\Delta|<N^{2/3}\). Deleting the blocks at nonsplit primes subtracts a common squared norm and preserves this strict negativity. Each of the \(h-1\) remaining split positions contributes at most two dimensions, since each centered block has coordinate sum zero. Strictly pairwise negative vectors in dimension \(D\) number at most \(D+1\). Indeed, an affine dependence would give two disjoint convex combinations with the same value, whose scalar product would be both negative and a squared norm. This proves \(M(N)\le2h-1\).

The same calculation gives \(M(N)\ll(1+h)(1+N^{\delta_*}/P)\) when \(P\) is nonneutral for every representation. Partition the polar angles of the oriented pairs into intervals of width \(b\min(1,P/N^{\delta_*})\), with a sufficiently small absolute \(b>0\). Within any one interval, \(|\Delta|\le2bN^{2/3}\min(1,P/N^{\delta_*})\). Convexity gives \(g(c)\ge2/3+c-\delta_*\), while the correction from three is bounded. Every distinct scalar product in that interval is strictly negative. In particular, \(P\ge N^{\delta_*}/H^A\) gives \(M(N)\ll (1+h)(1+H^A)\) for fixed \(A\) and large \(N\).

## What the agreement inequality leaves open

Below \(\delta_*\), the preceding local inequalities by themselves permit exponentially many words, even with the same one-third neutral mass, the no-three-term-progression condition and nearly orthogonal height vectors. Here the objects constructed are abstract words and vectors. An arithmetic realization would require actual integer points on one cubic.

Fix a rational \(0<c<\delta_*\), give one fixed nonneutral position weight \(c\), and give \(h\) other positions equal weights \((1-c)/h\). Put \(m=1/[3(1-c)]\), and take \(h\) through multiples of its denominator. In each random word give a residual letter probabilities \(m,(1-m)/2,(1-m)/2\), independently across coordinates, then condition on exactly \(mh\) neutral positions. This conditioning has probability \(\gg_c h^{-1/2}\), by Stirling's formula. The neutral mass is now exactly one third.

Before conditioning, the expected agreement weight of two independent oriented words is \(g(c)<2/3\). Reversing one word gives mean \(g(c)-c\), since the heavy position changes sign. For either orientation, the probability of exceeding \(2/3-\epsilon_c\) decays exponentially in \(h\) for a sufficiently small fixed \(\epsilon_c>0\), by the elementary binomial tail bound. Conditioning both words loses only a polynomial factor. For three independent words the probability of coordinatewise sum zero has exponential decay as well, since already on each residual coordinate the probability is a fixed number strictly less than one. Sign choices that differ among the three also fail at the heavy position. A union bound therefore gives \(\exp(\kappa_c h)\) distinct words obeying all the pairwise and triple restrictions for some \(\kappa_c>0\).

To incorporate the necessary height inequality \(u_i\cdot u_j\le 1-\tfrac32 I_{ij}+O(1/H)\), take independent random unit vectors uniform on \(\{\pm h^{-1/2}\}^h\). The same binomial tail argument, decreasing \(\kappa_c\) if necessary, gives \(|u_i\cdot u_j|<\epsilon_c\) on all distinct pairs, which suffices in both orientations. This establishes an obstruction to deducing a uniform logarithmic power from just these constraints, including when the abstract normalization is \(H=h\log h\). [Arithmetic height inequality](height-root-spherical-code.md#local-roots-give-a-lower-bound-on-the-height-of-a-difference)

## Frequency of one large prime

Write \(T=X^{1/3}\). In the region \(0<a<b,\ a^3+b^3\le X\), one has \(Q\le T^2\) and \(s\le4^{1/3}T\). For \(\alpha>1/3\), a prime \(p>X^\alpha\) dividing \(N\) must, for large \(X\), divide \(Q\), and at most one such prime can do so. It splits in the Eisenstein integers. The element \(z=a+\omega b\) then lies in one of the two ideals of norm \(p\), and the two possibilities are disjoint since \(p>T\). In the complex plane each ideal is a rotated \(\sqrt p\)-dilate of the Eisenstein lattice.

The region for \(z\) is a \(T\)-dilate of a fixed bounded region with rectifiable boundary. Tiling by fundamental parallelograms therefore counts one ideal with a main term \(V T^2/p\) and error \(O(T/\sqrt p+1)\), where \(V T^2\) is the area in lattice units. The same estimate holds in any fixed set of residue classes modulo a fixed integer \(m_0\) coprime to \(p\), with the main term multiplied by the fraction of allowed residue classes and an \(m_0\)-dependent error constant. This follows by applying the tiling estimate to translates of \(m_0\) times the ideal, of covolume \(m_0^2p\). Summing the errors for \(p\le T^2\) costs \(O_{m_0}(T^2/\log T)=o_{m_0}(T^2)\), by the prime counting upper bound and partial summation. The two ideal choices and Mertens' theorem in the progression \(1\bmod3\) give the main-term multiplier
\[
          2\sum_{\substack{X^\alpha<p\le X^{2/3}\\p\equiv1\bmod3}}1/p
              \ \longrightarrow\ \log\frac{2}{3\alpha}.
\]

Impose primitivity first at the primes up to a fixed \(Y\). The omitted pairs with a common prime larger than \(Y\) number \(O(T^2/Y)\). For the square-free version, instead impose \(\ell^2\nmid N\) for all \(\ell\le Y\). Outside \(3\), a prime dividing both \(s,Q\) divides both coordinates. For \(\ell^2\mid s\) the count is \(O(T^2/\ell^2+T)\) per prime \(\ell\ll\sqrt T\). On primitive coordinates, \(\ell^2\mid Q\) puts \(z\) in one of two squared split prime ideals. They have scale \(\ell\), giving \(O(T^2/\ell^2+T/\ell+1)\) per prime \(\ell\le T\). The tail for squarefreeness is consequently \(O(T^2/Y+T^{3/2}+T\log T)\). The density of permitted pairs is positive in both cases: the forbidden local fractions are \(O(1/\ell^2)\), and the residue \((1,0)\) modulo \(\ell^2\) is permitted for every prime. Taking first \(X\to\infty\), then \(Y\to\infty\), gives the ratio with the fixed cutoff \(X^\alpha\). Replacing it by \(N^\alpha\) follows by discarding \(N<X^{1-\epsilon}\), which supplies \(O(T^{2(1-\epsilon)})\) pairs, and squeezing between exponents \(\alpha(1-\epsilon)\) and \(\alpha\) before letting \(\epsilon\) tend to zero.

Finally Heath-Brown's bound on nontrivial positive solutions of \(a^3+b^3=c^3+e^3\) implies that counting repeated inputs once changes these totals by \(O_\epsilon(X^{4/9+\epsilon})\). This gives the stated fraction among the represented square-free inputs. [Heath-Brown, *The density of rational points on cubic surfaces*, Theorem 1 and corollary](https://doi.org/10.4064/aa-79-1-17-30)

## How often several large factors suffice

Let \(P_1\ge P_2\ge\cdots\) be the full prime powers of \(N\), padded by ones. Fix \(1/2<c_0<2/3\) and a positive integer \(k\). Among distinct represented square-free integers \(N\le X\), the lower limiting fraction for which \(P_1\cdots P_k>N^{c_0}\) is at least
\[
    e^{-L}\sum_{j=0}^{k-1}\frac{L^j}{j!},\qquad
    L=-\log(1-3c_0/2).                                               \tag{4}
\]
On every sufficiently large input satisfying this factorization test the pointwise bound from (3) is \(M(N)\le \lfloor(2c_0-1)^{-1}\rfloor\,3^k\). Choose the qualifying primes, fix their letters, and use \(\Phi\ge c_0\) in each cell. The error tends to zero uniformly and the cell counts are integers. For example, \(c_0=8/15\) and \(k=8\) give a lower limiting fraction \(0.9997292481\ldots\) and a bound of \(98{,}415\) unordered pairs on each qualifying large input. Almost all represented square-free inputs already have one pair by Heath-Brown's theorem. Formula (4) concerns how often the factorization alone supplies a pointwise certificate.

To prove (4), choose uniformly from the square-free represented **pairs** in the region above, or from all primitive pairs there. For \(p\mid Q\), put \(t_p=\log p/\log(T^2)\). For any fixed \(j\ge1,\epsilon>0\), sum a bounded continuous test function over ordered \(j\)-tuples of distinct prime divisors with \(t_p\ge\epsilon\). In the limit the expected sum is its integral against
\[
          \mathbf1_{\sum_{\nu=1}^j t_\nu<1}
                   \prod_{\nu=1}^j\frac{dt_\nu}{t_\nu}.             \tag{5}
\]
Indeed, for distinct split primes \(p_1,\ldots,p_j>T^{2\epsilon}\) of product \(B\le T^2\), choose one ideal above each prime. The resulting \(2^j\) ideals have scale \(\sqrt B\). With any fixed small-prime congruences, summing their lattice counts gives the density multiplier \(2^j/B\) and error \(O_{j,m_0}(T/\sqrt B+1)\). Their overlaps require a common coordinate prime \(p>T^{2\epsilon}\), which accounts for \(O(T^{2-2\epsilon})\) points after summing over \(p\). Each point has at most \(O_{j,\epsilon}(1)\) such tuples or ideal choices, since \(Q\le T^2\). Inert primes of this size also require a common coordinate prime.

For \(u\le T^2\), the number of tuples with \(B\le u\) is \(O_{j,\epsilon}(u/\log T)\). Sum first over the last prime, applying the prime counting upper bound at \(u/(p_1\cdots p_{j-1})\ge T^{2\epsilon}\). The remaining reciprocal sums are bounded in terms of \(\epsilon,j\) by Mertens' theorem. Partial summation now bounds the total lattice errors by \(O_{j,\epsilon,m_0}(T^2/\log T)\). Products of the reciprocal prime measures converge on boxes to the product measure in (5), by Mertens' theorem for \(1\bmod3\). The constraint \(B\le T^2\) cuts out the displayed simplex, whose boundary has measure zero. Repeated primes in this main term have vanishing mass since \(\sum_{p>T^{2\epsilon}}p^{-2}=o(1)\). The bounded number of tuples per pair allows the same primitivity or square-free tail estimates as in the one-prime proof.

The following sampling argument turns (5) into a bound for the \(k\) largest factors. Sample prime factors of \(Q\) successively without replacement, treating multiplicities as copies and giving each remaining copy probability proportional to its logarithm. On primitive pairs the proportion with \(p^2\mid Q\) for some \(p>T^{2\epsilon}\) tends to zero by the squared-ideal estimate above. Also \(\log Q/\log(T^2)\to1\) in probability, since \(Q<T^{2(1-\epsilon)}\) confines the point to a disk with \(O(T^{2(1-\epsilon)})\) lattice points. On compact subsets of \(t_i>0,\ \sum t_i<1\), the size-biased sampling therefore multiplies (5) by the continuous factor
\[
      \prod_{i=1}^k\frac{t_i}{1-\sum_{j<i}t_j}.
\]
Using \(b_i=t_i/(1-\sum_{j<i}t_j)\), the triangular change of variables transforms this density to unit Lebesgue measure on \((0,1)^k\). This cube has volume one. Exhaustion by compact subsets accounts for all sample probability, including the possibility that a finite \(Q\) runs out of factors. Thus the log fraction of \(Q\) left after \(k\) draws converges in distribution to \(\prod_{i=1}^k U_i\) for independent uniform \(U_i\) on \((0,1)\). This is the size-biased description of the classical Poisson–Dirichlet law. [Donnelly and Grimmett, *On the asymptotic distribution of large prime factors*](https://doi.org/10.1112/jlms/s2-47.3.395)

For square-free \(N\), the \(k\) largest primes of \(N\) carry at least the log mass of these \(k\) draws. Since \(\log Q=(2/3)\log N+O(1)\), it suffices that the limiting fraction left be less than \(1-3c_0/2\). The negative logarithm of the product of the \(k\) uniforms has the gamma distribution with integer shape \(k\) and rate one. Its upper tail at \(L\) gives (4). The earlier collision estimate transfers the conclusion to distinct square-free inputs.

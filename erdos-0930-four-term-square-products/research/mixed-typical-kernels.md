# Large prime divisors of odd multiplicity in typical Pell kernels

Let \((3+\sqrt8)^j=U_j+V_j\sqrt8\). For \(N>0\), its squarefree part \(\operatorname{sf}(N)\) is the product of primes occurring to odd exponent. All logarithms are natural.

**Theorem.** Fix \(0<\alpha<1\) and \(\varepsilon>0\). For a set of relative natural density one among positive odd integers \(j\), **each** of \(\operatorname{sf}(V_j-1)\) and \(\operatorname{sf}(V_j+1)\) has at least
\[
 (\log\log j)^{1+\log 2-\varepsilon}
\]
distinct prime factors greater than \(\exp((\log j)^\alpha)\). In particular the possible mixed pairs with a bounded number of primes in their common squarefree part contribute \(o(\log X)\) when the earlier block start is at most \(X\) and the later block is unrestricted. More generally the same conclusion holds if the number of these large primes falls below the displayed threshold on either side. The density refers to the ambient Pell parameters. [Explanation of the map from pairs to parameters](evenindex.md) · [All-height result that applies to every individual second pair](mixed-obstructions.md)

## A primitive prime of odd valuation

Set \(\beta=3+\sqrt8\). For \(N>2\) define the monic integer polynomial \(\Psi_N\) by
\[
 \Phi_N(Z)=Z^{\varphi(N)/2}\Psi_N(Z+Z^{-1}),\qquad L_N=\Psi_N(6).
\]
Its roots are the distinct \(2\cos(2\pi a/N)\) with \(a\) running over the units modulo \(N\) up to sign. In particular \(1\le L_N\le8^{\varphi(N)/2}\). Say that a prime has order \(N\) here when the image of \(\beta\) has multiplicative order \(N\) modulo that prime in the split or nonsplit quadratic algebra. For an odd prime the two choices of conjugate have reciprocal eigenvalues and the same order.

**Lemma.** For every sufficiently large prime \(q\), and every integer \(A\) with \(\varphi(A)\ge6\) and \(A\le(\log q)^{1/6}\), the integer \(L_{Aq}\) has a prime divisor \(p\) of odd valuation with exact order \(Aq\). In particular \(p\ge Aq-1\). The lower bound on \(q\) is absolute and effective.

For such \(q\), one has \(q\nmid A\) and
\[
 \Psi_A(2U_q)=L_A L_{Aq}.
\]
This follows by substituting \(\beta\) into \(\Phi_A(Z^q)=\Phi_A(Z)\Phi_{Aq}(Z)\) and canceling the powers of \(\beta\). If all primes occurring to odd exponent in \(L_{Aq}\) were at most \(2A\), then \(c=\operatorname{sf}(L_A L_{Aq})\) would satisfy \(\log c=O(A)\), by the bound on \(L_A\) and the prime Chebyshev bound. The integer \(c\Psi_A(2U_q)\) would be a square. The polynomial \(f(X)=c\Psi_A(2X)\) has \(d=\varphi(A)/2\ge3\) simple roots. Its leading coefficient is \(2^dc\) and all its roots lie in \([-1,1]\), hence its coefficient height is at most \(4^dc\). With \(K=\mathbb Q\), \(S=\{\infty\}\), \(b=1\), the explicit hyperelliptic bound gives
\[
 \log U_q\le(16d^3)^{80d^4}H(f)^{50d^4},\qquad
 \log\log U_q\ll A^5.
\]
Since \(\log\log U_q=\log q+O(1)\), this contradicts \(A^5\le(\log q)^{5/6}\) for all sufficiently large \(q\). [Bérczes, Bugeaud, Győry, Mello, Ostafe and Sha, Theorem 2.1(i), equation (2.8)](https://arxiv.org/pdf/2310.09704#page=4)

Choose an odd-valuation prime \(p>2A\) in \(L_{Aq}\). It cannot equal \(q\). Indeed in characteristic \(q\), \(\Phi_{Aq}(Z)=\Phi_A(Z)^{q-1}\), so \(q\mid L_{Aq}\) would imply \(q\mid L_A\); the bound \(L_A\le8^{A/2}<q\) excludes this. Now \(p\nmid Aq\). The identity defining \(\Psi_{Aq}\) shows that \(\beta\) modulo \(p\) is a primitive \(Aq\)-th root, since \(Z^{Aq}-1\) is separable in characteristic \(p\). The order divides \(p-1\) in the split case and \(p+1\) in the nonsplit case, proving the lemma. For each qualifying \(N=Aq\), fix one such prime \(p_N\) once and for all. Distinct orders always give distinct primes. The classical primitive-divisor theorem for Lucas sequences does not impose odd valuation; the height argument above supplies that additional information in this family of orders. [Bilu, Hanrot and Voutier, *Existence of Primitive Divisors of Lucas and Lehmer Numbers*](https://oskar-bordeaux.fr/handle/20.500.12278/165491)

Granville proved an odd-multiplicity primitive-divisor theorem for all but four indices when the recurrence \(x_{n+2}=b x_{n+1}+c x_n\) has \((b,c)=1\), \(c\equiv2\pmod4\), and positive discriminant. Here \(V_{n+2}=6V_{n+1}-V_n\), so \(c=-1\). Granville also records an evaluation of Jacobi symbols of odd-index terms in this latter congruence class. The present lemma controls constituent cyclotomic factors of specified individual orders for a restricted family of indices. [Granville, Theorem 3 and discussion of Rotkiewicz](https://dms.umontreal.ca/~andrew/PDF/PrimitivePrimeFactors.pdf)

## Suitable divisors of a typical neighbor

Work on the odd integers \(J\le j\le2J\) and put \(t=j-1\). Write \(W=\log\log J\), \(w=\log W\), \(y=\exp(W/w)\), and \(Z=\exp((\log(2J))^\alpha)\). Define the squarefree integer
\[
 D=\prod_{7\le s\le y,\ s\text{ prime},\ s\mid t}s.
\]
With relative proportion tending to one, the following statements hold simultaneously:

1. \(\omega(D)=(1+o(1))\log W\) and \(D\le(\log J)^{\alpha/12}\).
2. At least \((1-\alpha+o(1))W\) distinct prime divisors \(q\) of \(t\) lie in \((Z,J^{1/4}]\).
3. If \(a=v_2(t)\), then \(2^{a+1}\le W^2\).

For the first two assertions a single-prime divisibility event for \(t\) has probability \(1/s+O(1/J)\) on the odd progression, and two distinct odd primes have joint probability \(1/(s_1s_2)+O(1/J)\). In either range the sum of the divisibility indicators has variance at most its mean plus \(O(1)\), because the number of possible primes is at most \(J^{1/4}\). Mertens' theorem gives means \(\log\log y+O(1)=\log W-\log\log W+O(1)\) and \((1-\alpha)W+O(1)\), respectively. Chebyshev's inequality proves the asserted concentrations. Moreover \(\mathbb E\log D\ll\log y\) by the weighted prime Mertens estimate, so Markov's inequality proves the bound on \(D\). The last assertion follows from the geometric tail of divisibility by powers of 2. These estimates, and the later removal of a further exceptional set, are uniform on every such dyadic interval as \(J\to\infty\).

For every large prime divisor \(q\) in the second assertion and every \(e>1\) dividing \(D\), apply the lemma twice, first with \(A=e\) and then with \(A=2^{a+1}e\). Both have \(\varphi(A)\ge6\) since every prime of \(e\) is at least 7. Both satisfy \(A\le W^2(\log J)^{\alpha/12}<(\log q)^{1/6}\). These choices produce orders
\[
 N_+=eq,\qquad N_-=2^{a+1}eq.
\]
For this \(j\), all the orders are distinct because \(q>y\) is their unique prime factor in the large-prime range, \(e\) is odd, and the two types have opposite parity. Their primes exceed \(Z\), since \(e\ge7\).

## Persistence of the odd valuations and the two signs

The elementary cyclotomic factorization is
\[
 V_t=\prod_{d\mid 2t,\ d>2} L_d.
\]
It follows by factoring \((\beta^{2t}-1)/(\beta^2-1)\) and canceling \(\beta^{t-1}\), using \(V_1=1\). For each selected \(N\), one has \(N\mid2t\). If \(p_N\nmid t\), then \(Z^{2t}-1\) is separable modulo \(p_N\); the order of \(\beta\) there is exactly \(N\). Hence \(p_N\) can divide only the factor \(L_N\) in the displayed product and its valuation in \(V_t\) is odd.

The troublesome simultaneous events \(N\mid2t\) and \(p_N\mid t\) have vanishing union density for \(N>Z\). They imply \(Np_N\mid2t\) since \(p_N\nmid N\). Among \(J\le j\le2J\) the number of such events is at most
\[
 4J\sum_{N>Z}\frac1{Np_N}\ll J\sum_{N>Z}\frac1{N(N-1)}=o(J).
\]
In the sum only orders with a chosen prime are used. Counting all positive multiples up to \(4J\) avoids an error depending on the number of possible orders.

Finally \(V_j^2-1=V_{j-1}V_{j+1}\) and \(\gcd(V_{j-1},V_{j+1})=V_2=6\) for odd \(j\). The gcd identity also follows locally at our large primes since a common prime divisor would force the order to divide \(\gcd(2(j-1),2(j+1))\le4\). Thus each selected odd valuation survives in \(V_j^2-1\). The recurrence gives \(V_j=U_t+3V_t\). At order \(eq\), \(\beta^t=1\), so \(U_t=1\) modulo the chosen prime and it divides \(V_j-1\). At order \(2^{a+1}eq\), \(t/(2^aeq)\) is odd and \(\beta^t=-1\), giving \(U_t=-1\) and hence a prime of \(V_j+1\). Since the two integers differ by 2, the odd valuation belongs to the asserted sign in each case.

For an exact check of both signs, take \(j=155\), so \(j-1=2\cdot7\cdot11\). The order-77 value is \(L_{77}=5{,}142{,}546{,}641\cdot14{,}914{,}856{,}997{,}041\); its two prime factors occur once in \(V_{155}-1\). The prime 617 occurs once in \(L_{308}\) and once in \(V_{155}+1\). Here \(308=4\cdot7\cdot11\), as required for the minus sign.

For each sign the number of selected primes is at least \(((1-\alpha)+o(1))W(2^{\omega(D)}-1)\ge W^{1+\log2-o(1)}\). A dyadic summation and replacement of \(J\) by \(j\) prove the theorem. For any actual nonexceptional pair the common kernel is \(\operatorname{sf}(V_j^2-1)\), and \(\log n=j\log(3+\sqrt8)+O(1)\). The exceptional set of \(j\) therefore gives \(o(\log X)\) pairs by the earlier start. This proves the density claim with restricted kernel complexity and leaves the density of the entire set of pairs undetermined.

## Polynomial and perfect-power subsequences

Let \(f\in\mathbb Z[X]\) be nonconstant with positive leading coefficient and suppose that it takes odd values in at least one parity class. If \(g\) is the number of distinct irreducible factors of \(F=f-1\) over \(\mathbb Q\), the theorem remains true on \(j=f(k)\), with exponent \(1+g\log2-\varepsilon\), for a density-one set among \(k\) producing odd values. For \(f(k)=k^b\), one has \(g=\tau(b)\), because \(X^b-1=\prod_{d\mid b}\Phi_d(X)\). Thus a density-zero statement with restricted kernel complexity applies even inside every perfect-power subsequence.

Take \(K\le k\le2K\) in one admissible parity class, write \(W=\log\log K\), and remove the finitely many odd primes dividing the content, leading coefficients or discriminant of the squarefree part of \(F\), together with any other fixed bad primes of its root fields. For each remaining prime \(s\), let \(\rho(s)\) be the number of roots of \(F\) modulo \(s\). Define \(y=\exp(W/\log W)\), take \(Z=\exp((\log f(2K))^\alpha)\) for sufficiently large \(K\), and restrict the large primes to \((Z,K^{1/4}]\). The single-prime divisibility probability becomes \(\rho(s)/s+O_f(1/K)\), and for distinct primes the pair probability is \(\rho(s)\rho(s')/(ss')+O_f(1/K)\) by CRT. The sum of \(\rho(s)/s\) through \(x\) is \(g\log\log x+O_f(1)\) by prime-ideal Mertens. Thus the small-prime count is \((g+o(1))\log W\), and the large-prime count is \((g(1-\alpha)+o(1))W\), apart from a zero-density set. The expectation of \(\log D\) is still \(O_f(\log y)\), so the small-part size bound is the same. For \(a=v_2(F(k))\), the probability of \(2^{a+1}>W^2\) tends to zero. Indeed for each fixed power \(2^v\) one has equidistribution in the parity class modulo \(2^v\), and the decreasing sets of roots of \(F\) modulo these powers have as intersection only the finitely many roots of the nonzero polynomial in \(\mathbb Z_2\), of Haar measure zero. [Number-field Mertens and its application to roots](mixed-index-laws.md)

It remains to control multiplicity persistence for these nonlinear arguments. All selected orders satisfy \(Z<N\le K^{1/4+o(1)}\). Write \(N=2^b e q\), where \(2^b\le W^2\) and \(e\le(\log K)^{O(1)}\) is squarefree with prime factors at least 7. If \(p_N\mid F(k)\) and \(N\mid2F(k)\), then \(N p_N\mid2F(k)\). The number of root classes of this last congruence is at most \(2^b(\deg F)^{\omega(e)+2}\ll_f(\log K)^{O_f(1)}\). For large \(K\), the chosen prime \(p_N\ge N-1\) avoids the fixed bad primes. Summing the number of root classes times \(K/(Np_N)+1\) over all selected orders in this range costs at most
\[
 (\log K)^{O_f(1)}\left(K\sum_{N>Z}\frac1{N(N-1)}+K^{1/4+o(1)}\right)=o(K).
\]
The sign assignment and odd multiplicities now follow exactly as above. Because \(\log\log f(k)=W+O_f(1)\) on this interval, the asserted exponent is \(1+g\log2-\varepsilon\).

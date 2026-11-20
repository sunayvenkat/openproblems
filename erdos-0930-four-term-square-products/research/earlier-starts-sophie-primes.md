# Earlier starts under a Sophie Germain prime hypothesis

**Conditional theorem.** Assume that, for some \(c_0>0\) and all sufficiently large \(L\), at least \(c_0L/(\log L)^2\) primes \(L<P\le2L\) satisfy \(P\equiv3\bmod4\) and \(2P+1\) prime. This is the lower bound predicted by the Hardy–Littlewood conjecture for the two linear forms \(4n+3,8n+7\). They are both odd and together exclude at most two classes at any odd prime, so the pair is admissible. The quantitative lower bound is the only conjectural input. [Green and Tao, formulation (1.6) for linear forms](https://arxiv.org/pdf/math/0405581#page=2)

Write \((3+\sqrt8)^j=U_j+\sqrt8V_j\), and let \(T_r\) denote the first-kind Chebyshev polynomial. Under this hypothesis there is an \(\eta>0\) such that
\[
 \#\{1\le j\le J:\ 5+4T_r(V_j)\text{ is an integer square for some positive odd }r\}
 \ll J\exp\!\bigl(-(\log J)^{1/2+\eta}\bigr).                       \tag{1}
\]
The exponent \(r\) is unrestricted. This gives zero relative density among prime \(j\) as well. For genuine pairs of positive disjoint four-term blocks with square joint product, the number with **earlier** start at most \(X\), allowing any later start, is consequently
\[
 \ll (\log X)\exp\!\bigl(-(\log\log X)^{1/2+\eta'}\bigr)
\]
for some \(\eta'>0\). Indeed, apart from finitely many pairs, the earlier start is \((U_j-3)/2\), and the number of partners per \(j\) is bounded. [Luca and Walsh, Theorem 1](https://hrcak.srce.hr/file/27924) · [Even-index reduction](evenindex.md)

## A local square test uniform in the exponent

Put \(\ell=2P+1\) for one of the hypothesized primes, large enough that \(\ell>7\). Then \(\ell\equiv7\bmod8\). In \(\mathbb F_\ell\), choose \(\sqrt2\), write \(\sqrt8=2\sqrt2\), and set \(\beta=(1+\sqrt2)^2\). Its order is \(P\), since it lies in the prime-order subgroup of squares and \(\beta-1=2(1+\sqrt2)\ne0\). Let \(\chi\) be the quadratic character, extended by zero. As \(j\) runs through a full period modulo \(P\), its values \(V_j=(w-w^{-1})/(2\sqrt8)\), where \(w=\beta^j\), run bijectively through
\[
 S=\{t:\chi(1+8t^2)=1\}.
\]
The equation for \(w\) has discriminant \(4(1+8t^2)\), which never vanishes since \(-1/8\) is a nonsquare. When it has roots they are \(w,-w^{-1}\), exactly one of which is a square. In particular \(|S|=P\) and \(S=-S\).

Let \(N=\{t:\chi(t^2-1)=-1\}\). Its elements are the half-traces \((z+z^{-1})/2\) of the norm-one group of order \(\ell+1\) in \(\mathbb F_{\ell^2}^\times\), omitting \(z=\pm1\) and identifying inverse pairs. Thus \(T_e\) permutes \(N\) for every unit \(e\bmod\ell+1\), and its action there depends only on this residue. The two complete-field counts are
\[
 |S\cap N|=\ell/4+O(\sqrt\ell),\qquad
 |\{u\in N:\chi(5+4u),\chi(5-4u)\in\{0,1\}\}|
       =\ell/8+O(\sqrt\ell).                                        \tag{2}
\]
For the first, expand \((1+\chi(1+8t^2))(1-\chi(t^2-1))/4\), allowing an error at \(t=\pm1\). For the second expand \((1-\chi(u^2-1))(1+\chi(5+4u))(1+\chi(5-4u))/8\), allowing an error at the four zeros. Every nonconstant character sum in either expansion has a polynomial with a simple geometric zero. The factors in each expansion have disjoint root sets for \(\ell>7\). Weil's bound therefore gives absolute error constants. [Weil, *On Some Exponential Sums*](https://doi.org/10.1073/pnas.34.5.204)

For any fixed unit \(e\), \(T_e(-t)=-T_e(t)\). Partition \(S\cap N\) into pairs \(t,-t\), allowing a singleton at zero. By the permutation on \(N\), the number of elements where both signs give a square or zero is at most the second count in (2). At least half the remaining elements give a nonsquare at their own sign. Consequently at least \(\ell/16-O(\sqrt\ell)\) of the **\(P\)** classes of \(j\) give a nonsquare, using only \(t\in N\). This exceeds \(P/10\) for all sufficiently large \(\ell\), uniformly in the unit \(e\). For example, \(\ell=167,\ P=83\) gives \(|S\cap N|=47\) and the second count in (2) equals 26. The minimum number of failures on \(S\cap N\) over all units \(e\bmod168\) is 16. Iterating \((U,V)\mapsto(3U+8V,U+3V)\) from \((1,0)\) for 83 steps and using the Chebyshev recurrence reproduces these counts.

## Keeping the modulus of the odd exponent small

There is a fixed \(0<\delta<1/4\) for which at least \(c_0L/(2\log^2L)\) of the hypothesized primes have every prime divisor of \(P+1\) at most \(L^{1-\delta}\). To see this, a larger prime divisor \(s\) gives \(P+1=as\) with \(a\le3L^\delta\). For this \(a\), the three numbers \(s,as-1,2as-1\) are prime and \(s\) lies in an interval of length \(O(Y)\), where \(Y=L/a\). The upper-bound sieve gives, uniformly in \(a\),
\[
 \#\{s\}\ll \frac{Y}{(\log Y)^3}
                \left(\frac a{\varphi(a)}\right)^2 .                 \tag{3}
\]
Here are the uniformity details. Sieve by primes \(5\le p\le z=Y^{1/100}\). The number \(\nu(p)\) of excluded classes is 3 for \(p\nmid a\) and 1 for \(p\mid a\). All prime values counted exceed \(z\). For squarefree \(d\) the counting remainder has absolute value at most \(\nu(d)=\prod_{p\mid d}\nu(p)\), by the Chinese remainder theorem. In Selberg's upper bound choose \(R=Y^{1/4}\). The total remainder is \(O(R^2(\log(2R))^8)\), since the squarefree terms are bounded by \(9^{\omega(d)}\le\tau_9(d)\) for \(d\le R^2\). The main term is \(O(Y\prod_{5\le p\le z}(1-\nu(p)/p))\). Indeed, in its denominator the full Euler sum has local weights \(\nu(p)/(p-\nu(p))\). Under their normalized product measure the expected \(\log d\) is \(\sum_{p\le z}\nu(p)\log p/p\le4\log z\) for large \(z\). Markov's inequality leaves at least half its mass at \(d\le R\). Prime Mertens and \(1-3/p\le(1-1/p)^3\) give (3). [Selberg upper bound with error weights, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

The sum of \((a/\varphi(a))^2/a\) through \(A\) is \(O(\log(2A))\). To verify it, expand \((a/\varphi(a))^2=\sum_{d\mid a}h(d)\), where \(h\) is multiplicative, squarefree-supported and \(h(p)=(1-1/p)^{-2}-1=O(1/p)\). Then \(\sum_d h(d)/d<\infty\). Summing (3) bounds the discarded number by \(O(\delta L/\log^2 L+L/\log^3L)\) with absolute constants. Choose \(\delta\) small in terms of \(c_0\).

## Counting indices for all possible partners

Let \(n\gg L/\log^2L\) be the number of retained primes, \(M\) the least common multiple of their \(\ell+1=2(P+1)\), and \(Q\) the product of their distinct \(P\). Then
\[
 \log M\ll L^{1-\delta}+\sqrt L\log L=o(n),\qquad \log Q\ll L .
\]
For \(M\), first powers contribute at most \(\sum_{p\le L^{1-\delta}}\log p\). All higher prime powers up to \(5L\) contribute \(O(\sqrt L\log L)\). The estimate for \(Q\) is Chebyshev's bound. For a fixed unit \(e\bmod M\), the \(n\) restrictions on \(j\) involve distinct prime periods. By the Chinese remainder theorem at most \(Q(9/10)^n\) classes of \(j\bmod Q\) survive. Taking the union over all units costs at most \(M\), so for large \(L\) the total surviving fraction is at most \(\exp(-c_1L/\log^2L)\) with \(c_1>0\).

For \(j\in[\sqrt J,J]\) and \(r>1\) with a mark, the unconditional height bound gives \(P^-(r)\gg\sqrt{\log J/\log\log J}\). In fact each prime \(p\mid r\) satisfies \(\log(2jr)\ll p^2\log(2p)\). The case \(r=1\) already gives a unit at every modulus. Choose \(1/2<\kappa<1/(2(1-\delta))\) and set \(L=(\log J)^\kappa\). Every possible \(r\) is then a unit modulo \(M\), and \(Q=J^{o(1)}\). Completing the last period gives at most \((J+Q)\exp(-c_1 L/\log^2L)\) surviving indices above \(\sqrt J\). Adding the smaller indices proves (1) for any fixed \(0<\eta<\kappa-1/2\). [Unconditional prime-divisor height bound](mixed-diophantine.md)

The conjectural lower bound for the two prime forms is essential to this argument. At a general split prime the powers of \(\beta\) may give a proper subset of \(S\). The permutation on \(N\) then provides no comparable lower bound for the number of failures in that subset. Even (1) permits an infinite set of isolated indices, so uniqueness of the known pair remains open. The unconditional bound when the later start is bounded uses a separate large sieve. [Unconditional later-start estimate](mixed-square-large-sieve.md)

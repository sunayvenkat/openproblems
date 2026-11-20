# Two odd indices in a common Pell sequence

Let \(B(n)=n(n+1)(n+2)(n+3)\) and \(H(n)=n^2+3n+1\), so \(B(n)=H(n)^2-1\). A positive start \(n\) in square class \(d\) has \(H(n)\) equal to the first coordinate of the \(i\)-th power of the fundamental positive norm-one unit in \(\mathbb Z[\sqrt d]\). Call \(i\) the index of \(n\).

## Normalization of a possible pair

Suppose \(n<m\) have the same square class and both indices are odd. Luca and Walsh prove that the corresponding system has at most two positive solutions. The case \(r=1\) in their proof, and the subcase in which 3 divides the first coordinate \(X\), already have at most one. In the remaining case put
\[
 x=2n+3,\qquad M=\frac{x^2-1}{8},\qquad N=8M,\qquad
 \alpha=\sqrt M+\sqrt{M-1},\qquad \beta=x+\sqrt{8M}.
\]
Here \(M\ge3\) is integral. Equations (4) and (8) in their proof give positive odd integers \(p,q,w\) and odd integers \(t>s>1\) satisfying
\[
 Mq^2-(M-1)p^2=1,\qquad (N+1)w^2-Nq^2=1,\qquad
 q=\frac{\alpha^t+\alpha^{-t}}{2\sqrt M}
   =\frac{\beta^s-\beta^{-s}}{2\sqrt{8M}}.
 \tag{1}
\]
Specifically \(q=Y_2/Y_1,\ p=Z_2/Z_1,\ w=X_2/X_1\) in their notation. The smaller simultaneous solution gives the smaller block because \(X=2n+3\), and conversely the positive solutions of (4) have odd \(X\) and recover a marked trace \(2rY^2-1=(X^2-5)/4\). In this case \(r>1\) precludes \(X=3\). There is consequently no smaller extraneous solution between the two normalizations. The congruence following their (8) gives \(M\mid t-s\) or \(M\mid t+s\), so \(t>M/2\). [Luca and Walsh, pp. 283–288](https://hrcak.srce.hr/file/27924#page=3)

**Independent check of the divisibility step.** Let \(a+u\sqrt d\) be the fundamental positive integral unit. An odd-index block forces \(a\) odd, since \(H(n)\) is odd and \(T_i(a)\equiv a\bmod 2\) for odd \(i\). Write \((a+1)/2=rA^2,\ (a-1)/2=cB^2\) with \(r,c\) squarefree. The two integers on the left are coprime and \(rc=d\). The positive number \(\tau=A\sqrt r+B\sqrt c\) satisfies \(\tau^2=a+u\sqrt d\) and \(\tau^{-1}=A\sqrt r-B\sqrt c\). If \(r=1\), then \(\tau\) would be a smaller positive norm-one unit in \(\mathbb Z[\sqrt d]\), contradicting fundamentality. For positive odd \(i\) write \(\tau^i=A_i\sqrt r+B_i\sqrt c\), with integral coefficients. A marked index gives \(X^2-8rA_i^2=1\), so \(A_i\) is the second coordinate \(V_k\) of a positive integral solution of \(X^2-8rV^2=1\). Conversely every intersection \(A_i=V_k\) gives a positive block because \(r>1\) rules out \(X=3\).

Both sequences have the requisite gcd property. For odd \(i,j\),
\[
 A_{i+2j}+A_i=A_j(\tau^{i+j}+\tau^{-i-j}),\qquad A_{-i}=A_i.
\]
The parenthesis is an integer since \(i+j\) is even. Reducing \(i\) modulo \(2j\) to an odd signed remainder of absolute value at most \(j\), and iterating, proves \(\gcd(A_i,A_j)=A_{\gcd(i,j)}\). For the ordinary Pell coordinates \(V_k\), the addition law modulo \(V_j\) gives \(V_{i+j}\equiv X_j V_i\bmod V_j\), where \(\gcd(X_j,V_j)=1\). The Euclidean algorithm gives \(\gcd(V_i,V_j)=V_{\gcd(i,j)}\).

Take the least intersection and any larger one. Their coordinate gcd is again an intersection and hence equals the smaller one. Both underlying exponents therefore divide the corresponding larger exponents, by strict increase. The ratio \(t\) on the \(\tau\) side is odd. The integers \(A_i/A\) are odd for all odd \(i\), as follows from the initial values \(1,4rA^2-3\) and the recurrence with even multiplier \(2a\). Thus \(q\) is odd. The ratio \(s\) on the \(V\) side is odd as well, since \(V_{2h}=2X_hV_h\) and \(V_h\mid V_{hk}\). Odd powers now give integral ratios \(B_{i_2}/B_{i_1}\) and \(X_{k_2}/X_{k_1}\), giving \(p,w\) in (1).

For \(t,s>1\) the first power quotient in (1) is less than \(\alpha^{t-1}\), whereas the second exceeds \(\beta^{s-1}\). As \(\beta>\alpha\), this forces \(t>s\). In their binomial expansions modulo \(M\), only the term linear in \(\sqrt M\) or \(\sqrt{8M}\), respectively, survives after the denominator cancels. The two residues are \((-1)^{(t-1)/2}t\) and \(s\). Hence \(M\mid t-s\) or \(M\mid t+s\), proving \(t>M/2\). This derivation also applies when \(3\mid X\).

## A bound independent of the second start

Suppose \(N>8^9=2^{27}\). Set \(Q=Nq\). With the three shifts \(a_i=-8,0,1\), use the numerators \((N-8)p,Q,(N+1)w\). At the negative shift the rational approximation equals
\[
 \frac{(N-8)p}{Q}=\sqrt{1-\frac8N}\sqrt{1-\frac8{Nq^2}} .
\]
At the positive shift it equals
\[
 \frac{(N+1)w}{Q}=\sqrt{1+\frac1N}\sqrt{1+\frac1{Nq^2}} .
\]
Taking differences of square roots shows that the maximum of the three approximation errors is less than \(8/(Nq^2)=8N/Q^2\). The middle error is zero.

Bennett's Theorem 3.2 gives the strict lower bound \((130 N\Upsilon)^{-1}Q^{-\lambda}\) for this maximum, with
\[
 \Upsilon=\frac{5184}{17},\qquad
 \lambda=1+\frac{\log(33N\Upsilon)}{\log(1.7N^2/5184)} .
\]
Indeed the three differences have product \(8\cdot 9\cdot1=72\), and the larger gap is the one from \(-8\) to 0. The theorem's strict hypothesis \(N>\max|a_i|^9\) is exactly the chosen range. [Bennett, Theorem 3.2](https://personal.math.ubc.ca/~bennett/paper10.pdf)

Write \(K=33\Upsilon\cdot5184/1.7<2^{25}\). Then
\[
 2-\lambda=\frac{\log(N/K)}{\log(1.7N^2/5184)}
 >\frac{1-25/27}{2}=\frac1{27}.
\]
The approximation inequalities force \(Q^{2-\lambda}<1040\Upsilon N^2<N^3\), hence \(Q<N^{81}\). On the other hand (1) gives \(q>M^{(t-1)/2}/2\). Since \(M=N/8>\sqrt N\) and \(t>M/2>330\), this gives \(Q>N^{81}\), a contradiction. It follows that a pair with both indices odd would have \(N\le2^{27}\) and in particular \(n<6000\). This height restriction applies regardless of \(m\).

## Absolute exponent bound in the remaining range

For \(1\le n\le6000\), \(M<2\cdot10^7\), \(\alpha<9000\), and \(\beta<25000\). Both units and \(\sqrt8\) belong to \(\mathbb Q(\sqrt M,\sqrt{M-1},\sqrt2)\), of degree at most 8. Every conjugate of either unit has absolute value at most its positive value, and the units are algebraic integers. Thus each logarithmic height is at most 11, including the one for \(\sqrt8\).

Equation (1) gives
\[
 0<\Omega=\frac{\beta^s}{\sqrt8\,\alpha^t}-1
   =\alpha^{-2t}+\frac{\beta^{-s}}{\sqrt8\,\alpha^t}
   <\frac98\alpha^{-2t}.
\]
The real multiplicative form of Matveev's theorem applies with \(B=t\), three factors and \(A_1=A_2=A_3=100\). Its coefficient \(1.4\cdot30^6\cdot3^{4.5}\cdot8^2(1+\log 8)\cdot100^3\) is less than \(10^{21}\). This yields \(2t\log\alpha<10^{21}(1+\log t)+1\). Since \(\log\alpha>1\) and \(u/(1+\log u)\) increases for \(u>1\), we have \(t<10^{40}\). [Explicit real form of Matveev's theorem, Theorem 3](https://doi.org/10.1007/s40590-021-00312-8)

## Checking all remaining exponents

Put \(\gamma=\log\beta/\log\alpha\), \(\eta=\log\sqrt8/\log\alpha\). Taking logs gives \(0<s\gamma-t-\eta<\alpha^{-t}\). For each \(n=1,\ldots,6000\), the certificate finds integers \(a,b\) with \(b>0\) and verifies
\[
 \|b\eta\|-10^{40}|b\gamma-a|>1/1000 ,
\]
where \(\|u\|\) denotes distance to the nearest integer. Since \(sa-bt\) is integral and \(s<t<10^{40}\), the triangle inequality gives \(b\alpha^{-t}>1/1000\). The logarithm intervals are certified with integer square roots and the positive power series for \(2\operatorname{atanh}z\), including its tail. Continued fractions propose witnesses, and the inequality for each witness is subsequently verified using rational endpoints. This remains valid when \(\gamma\) is rational.

The largest resulting bound is \(t\le71\). For each individual \(n\), the program compares both sides of (1) by integer recurrences. At odd exponents \(1,3\) their initial terms are \(1,4M-3\) and \(1,32M+3\), respectively. The two recurrence multipliers are \(4M-2\) and \(32M+2\), respectively, with previous term subtracted. The smallest certified separation exceeds \(0.001037\). All 32,427 noninitial terms tested in each sequence give zero matches with \(1<s<t\). [Executable exact certificate](odd-pairs-small.py)

It follows that a squarefree \(d>1\) supports **at most one positive four-term block at an odd Pell index**. With Luca and Walsh's theorem for even indices, a pair in the same square class must have opposite index parity, and each square class supports at most one such pair. This result concerns every positive start. It places no cutoff on the larger block.

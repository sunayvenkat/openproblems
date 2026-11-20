# The two Pell equations attached to an odd block

## How small can a Pell norm be at a balancing number?

### Takeaway

Write \((3+\sqrt8)^j=U_j+\sqrt8 V_j\). Fix \(m,b\in\mathbb Q\) with \(m>0\), \(C>0\), and \(\varepsilon>0\). For all sufficiently large odd \(j\), putting \(t=V_j\), one has
\[
 \left|P^2-(mt+b)Q^2\right|>t^{1/2-\varepsilon}
 \qquad(P\in\mathbb Z,\ 1\le Q\le t^C,\ Q\in\mathbb Z).       \tag{1}
\]
The threshold is ineffective. The exponent \(1/2\) is sharp on the power scale, since \(Q=1\) and the nearest integer to \(\sqrt{mt+b}\) give a norm of size \(O_{m,b}(\sqrt t)\). In particular (1) holds on every subsequence of odd prime balancing indices.

### Cited findings

The Subspace Theorem applies to a fixed finite set of independent algebraic linear forms at each chosen place. Corvaja and Zannier describe its normalized number-field use for powers of algebraic numbers. Bugeaud–Luca, Scremin and Fuchs–Heintze treat related approximation questions for square roots or algebraic functions of power sums with integer characteristic roots. Here the characteristic roots of \(V_j\) are the conjugate quadratic units \(3\pm\sqrt8\). The proof below uses their specific conjugacy, and establishes no historical priority claim. [Corvaja–Zannier, §§1–2](https://arxiv.org/pdf/math/0403522#page=3) · [Bugeaud–Luca, pp. 1–3](https://arxiv.org/pdf/math/0401341#page=2) · [Scremin, pp. 1–2](https://arxiv.org/pdf/math/0405390) · [Fuchs–Heintze](https://www.numdam.org/articles/10.5802/jtnb.1247/)

### Inferences

Let \(F=\mathbb Q(\sqrt2)\), \(M=(1+\sqrt2)^j\). Oddness gives \(\overline M=-M^{-1}\), and
\[
 t=\frac{M^2-M^{-2}}{4\sqrt2},\qquad
 \sqrt{mt+b}=a M(1+4\sqrt2(b/m)M^{-2}-M^{-4})^{1/2},
 \quad a=\sqrt{m/(4\sqrt2)}>0.
\]
The conjugate of \(a^2\) in \(F\) is negative, so \(a\notin F\). Fix \(0<\varepsilon<1/2\), which suffices by monotonicity. Suppose (1) fails infinitely often. Replace \(P\) by \(|P|\) and divide \(P,Q\) by their gcd. This preserves the upper inequalities for the norm and denominator, and \(P>0\) for all sufficiently large \(j\). Fix \(K>2C+1\), so \(Q\le M^K\). Truncating the displayed square root at order \(N>K+\varepsilon\) in \(M^{-2}\) gives coefficients \(c_d\in F,\ c_0=1\), and
\[
 S(M)=\sum_{d=0}^{N} c_d M^{1-2d},\qquad
 E=|P-QaS(M)|\ll_{m,b,C,\varepsilon} M^{-2\varepsilon}/Q.     \tag{2}
\]
Indeed the original norm bound, divided by \(P+Q\sqrt{mt+b}\gg QM\), contributes \(O(M^{-2\varepsilon}/Q)\). The truncation contributes \(O(Q M^{-2N-1})\), which is smaller.

Choose an integer \(L\ge1\) and symmetric sets of even and odd exponents
\[
 I=\{-2L,-2L+2,\ldots,2L\},\qquad
 J=\{-2L-2N+1,-2L-2N+3,\ldots,2L+2N-1\}.
\]
Thus \(|J|-|I|=2N-1\), both sets have sum zero, and \(i\pm(1-2d)\in J\) for \(i\in I,\ 0\le d\le N\). Use the \(n=|I|+|J|\) coordinates
\[
                X_i=PM^i\quad(i\in I),\qquad Z_k=QM^k\quad(k\in J).
\]
These coordinates lie in \(\mathcal O_F\) since \(M\) is a unit. At the positive embedding use the \(|I|\) forms \(X_i-a\sum_{d=0}^N c_d Z_{i+1-2d}\), and all the coordinate forms \(Z_k\). At the other real embedding the coordinates evaluate to \(PM^{-i}\) and \(-QM^{-k}\), respectively. At that embedding choose the forms with numerical coefficients \(X_i+a\sum_{d=0}^N c_d Z_{i-1+2d}\), again keeping all \(Z_k\). Each list is triangular with determinant one. The products of the **ordinary** absolute values at the two embeddings are both exactly \(E^{|I|}Q^{|J|}\).

For the normalized calculation, take a finite Galois field \(H\) containing \(a,F\). At each archimedean place of \(H\) choose the coefficients whose images in the chosen embedding are those just specified at its restriction to \(F\). These coefficients belong to \(H\). The archimedean exponents \([H_v:\mathbb R]/[H:\mathbb Q]\) above each of the real places of \(F\) sum to \(1/2\). Thus the normalized product of the two equal products is again \(E^{|I|}Q^{|J|}\). At finite places the maximum coordinate norm equals one because \((P,Q)=1\) and \(M\) is a unit. The projective height \(H(\mathbf X)\) is consequently the product of the archimedean maximum norms. It tends to infinity, and is \(O(M^{K+2L+2N+2})\), since \(P\ll QM\). By (2), the product of the normalized form values divided by the corresponding maxima is bounded by
\[
 H(\mathbf X)^{-n} \, O\!\left(M^{-2\varepsilon |I|+K(2N-1)}\right).
\]
Choose \(L\) so that \(2\varepsilon |I|>K(2N-1)+2\). The displayed bound is less than \(H(\mathbf X)^{-n-\delta}\) for a fixed \(\delta>0\) and all sufficiently large \(j\).

The Subspace Theorem places the vectors in finitely many proper linear subspaces. A relation over \(H\) on infinitely many of our vectors gives a nonzero relation over \(F\): expand its coefficients in a fixed \(F\)-basis of \(H\) and use that the vector coordinates lie in \(F\). Therefore fixed Laurent polynomials \(A,B\in F[X,X^{-1}]\), not both zero, satisfy
\[
                        P A(M)+Q B(M)=0
\]
infinitely often. Distinct powers within each coordinate block guarantee that a nonzero form cannot give two zero Laurent polynomials. Neither polynomial can vanish identically at this stage, since the other would then have infinitely many roots. Thus \(P/(QM)=-B(M)/(M A(M))\) tends to \(a\) by (2). A rational function over \(F\) with finite nonzero limit at positive infinity has that limit in \(F\). This contradicts \(a\notin F\) and proves (1).

### Gaps

This proof gives neither a numerical last exception nor an explicit rate of convergence in the consequences below. The exponent range \(Q\le t^C\) has \(C\) fixed before \(j\) varies.

## What does (1) tell us about the actual odd block?

### Takeaway

For positive integral nonsquare \(D\), let \(\eta(D)>1\) be the least totally positive norm-one unit in the order \(\mathbb Z[\sqrt D]\). For \(D=t+1\) or \(t-1\),
\[
                 \frac{\log\eta(D)}{\log t}\longrightarrow\infty
                 \quad(j\to\infty\text{ through odd integers}).       \tag{3}
\]
The same holds for \(D=(t-1)/9\) wherever this is an integer. In each case (1) implies that \(D\) is eventually nonsquare. Along every infinite sequence of mixed pairs on the fundamental even branch, the exponent of the odd block in the first of these orders is \(o(r)\). A corresponding exponent in the second order is also \(o(r)\). No relation between the indices \(j,r\) is assumed.

### Cited findings

For a mixed mark \(y^2=4T_r(t)+5\), \(r\) odd, \(y>0\), the odd block supplies integers \(A,B>0\) with
\[
                 y^2-1=4(t+1)A^2,\qquad y^2-9=4(t-1)B^2 .           \tag{4}
\]
For \(u=t+\sqrt{t^2-1},\ z=\sqrt u\), these are \(A=(z^r+z^{-r})/(z+z^{-1})\), \(B=(z^r-z^{-r})/(z-z^{-1})\). In the fundamental case \(t=V_j\) with \(j\) odd. [Mixed-unit identities and bounds](mixed-diophantine.md) · [Luca–Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2)

### Inferences

If \(\eta(D)=P+Q\sqrt D\le t^C\), then \(Q\le t^C\) and \(P^2-DQ^2=1\), contrary to (1) eventually. Taking \(Q=1\) excludes the square case eventually. This proves (3), including its rationally rescaled version \((m,b)=(1/9,-1/9)\). It also implies that the period lengths of the regular continued fractions of \(\sqrt D\) tend to infinity: all partial quotients are at most \(2\lfloor\sqrt D\rfloor\), and a norm-one solution occurs within two periods. In fact every convergent with denominator \(Q_n\le t^C\) has \(Q_{n+1}/Q_n<t^\varepsilon\) eventually, after shrinking the exponent in (1). This follows from the usual upper bound \(1/(Q_nQ_{n+1})\) on its approximation error. [Bugeaud–Luca on the Pell and continued-fraction relation](https://arxiv.org/pdf/math/0401341#page=2)

Equation (4) gives \(y+2A\sqrt{t+1}=\eta(t+1)^{k_+}\). Its logarithm is \(\tfrac r2\log u+O(1)\), uniformly in \(t,r\), and \(\log u=\log t+O(1)\). Thus \(k_+/r\to0\). If \(3\mid y\) and \(3\nmid r\), reduction of (4) modulo 3 first gives \(t\equiv1\bmod3\), since \(T_r(x)\equiv x\bmod3\) for odd \(r\). At such a residue \(B\equiv r\bmod3\) by its Laurent formula, equivalently by its polynomial \(S_{(r-1)/2}(t)+S_{(r-3)/2}(t)\) in the second-kind Chebyshev polynomials. Hence (4) gives \(9\mid t-1\). The unit
\[
                 y/3+2B\sqrt{(t-1)/9}
                       =\eta((t-1)/9)^{k_-}
\]
satisfies \(k_-/r\to0\). Actual mixed marks have \(3\nmid r\). For all \(y\), including \(3\nmid y\), one may instead write
\[
  y+2B\sqrt{t-1}=\gamma\,\eta(t-1)^{k},\quad
  3\le\gamma<3\eta(t-1),\quad N(\gamma)=9.
\]
Indeed take \(k=\lfloor\log((y+2B\sqrt{t-1})/3)/\log\eta(t-1)\rfloor\); division by the integral-order unit preserves the order and the norm. Again \(0\le k=o(r)\) by (3).

The distinction from the maximal order is essential. If \(D=d f^2\) with \(d\) squarefree, a maximal-order unit can have denominator \(2f\) in the basis \(1,\sqrt D\). There is a useful qualified consequence. If a fixed power of \(t\) bounds a nontrivial totally positive norm-one unit of \(\mathcal O_{\mathbb Q(\sqrt d)}\) on a subsequence, then \(d\le t^{1/2+o(1)}\) there. Indeed write the unit as \((P_0+Q_0\sqrt d)/2\), with integer \(P_0,Q_0>0\). The integers \(P=fP_0,Q=Q_0\) give \(P^2-DQ^2=4f^2\) with \(Q\) polynomially bounded. Equation (1) forces \(f^2\ge t^{1/2-o(1)}\), and \(D\asymp t\) gives the claim.

### Gaps

For a square mark the earlier weighted logarithm bound also gives \(s_+\ll\log(2t)\log\log(4t)\) for its exponent in the maximal order, and the same estimate for \(s_-\) when \(3\mid y\). Indeed \(s_\pm R_\pm=r\log z+O(1)\) and \(r/R_\pm\ll\log\log(4t)\). The integral-order exponents divide the corresponding maximal-order exponents. Equation (3) applies also to balancing bases without any square mark and gives the relative bound even when \(r\) is much smaller than \(\log t\). The actual odd block might already be the fundamental solution of its integral-order Pell equation, giving \(k_+=1\). A bound on \(r\) independent of \(t\) remains open. [Weighted logarithm bound](mixed-diophantine.md)

## Can the exponents have common prime divisors of unbounded size?

### Takeaway

There is a second statement for the **maximal quadratic orders**, valid for arbitrary integral \(t\ge2\) and odd \(r\ge3\) satisfying (4) and \(y^2=4T_r(t)+5\). Put \(Q_+=y+\sqrt{y^2-1}\) and, when \(3\mid y\), \(Q_-=(y+\sqrt{y^2-9})/3\). In their respective real quadratic fields write \(Q_\pm=\epsilon_\pm^{s_\pm}\) using the generator of the totally positive norm-one units. Every pairwise gcd among \(r,s_+\), and \(s_-\) when defined, is less than \(10^8\). Outside a finite set of triples \((t,r,y)\), these exponents are pairwise coprime.

### Cited findings

The argument uses Laurent's lower bound for two logarithms, the exact expressions in (4), and Siegel's integral-point theorem. [Hilgart–Ziegler, Theorem 2.2, citing Laurent](https://arxiv.org/html/2406.06191v1#S2) · [Alvanos–Bilu–Poulakis, statement of Siegel's theorem](https://arxiv.org/abs/0907.2097) · [Earlier archimedean comparison](mixed-diophantine.md)

### Inferences

Here \(y^2\ge4T_3(2)+5=109\), hence \(y\ge11\). Both \(y^2-1\) and \(y^2-9\) lie strictly between \((y-1)^2\) and \(y^2\), so the quadratic fields are real and nontrivial. With \(w=u^{-r}\) one has \(w y^2=2+5w+2w^2\). The expressions
\[
 \frac{Q_\pm}{c_\pm z^r}=
 \frac{\sqrt{1+(5/2)w+w^2}+1\pm w}{2},
 \qquad c_+=\sqrt8,\quad c_-=\sqrt8/3,
\]
lie strictly between 1 and \(1+2w\). Moreover \(Q_+/(3Q_-)>1\) differs from 1 by
\[
 \frac{8}{(\sqrt{y^2-1}+\sqrt{y^2-9})(y+\sqrt{y^2-9})}< 8/y^2 .
\]
For comparing \(Q_+\) with \(z^r\), comparing \(z^r\) with \(Q_-\), and comparing \(Q_+\) with \(Q_-\), let \(g\) be the gcd of the respective exponents. Divide the two exponents by \(g\) and form the quotient \(\delta\) of the resulting units in the stated order. Put \(c=\sqrt8,\ 3/\sqrt8,\ 3\), respectively. Then \(\delta>1\). In the second comparison this uses \(w\le(2+\sqrt3)^{-3}<1/50\). The logarithmic form \(\Lambda=g\log\delta-\log c\) satisfies \(0<|\Lambda|<20/y^2\).

The number \(z\) is an algebraic unit, since \(z^4-2tz^2+1=0\). Thus \(\delta\) is a unit, whereas each \(c\) has a nonzero valuation at 2 or 3. This proves multiplicative independence. The field degree \(D=[\mathbb Q(c,\delta):\mathbb Q]\) is between 2 and 8: all the bases lie in \(\mathbb Q(\sqrt2,\sqrt{t+1},\sqrt{t-1})\), and a positive rational unit cannot exceed one. Put \(L_y=\log y\). One has \(h(z)=\tfrac12\log z\) by its conjugates and \(h(Q_\pm)=\tfrac12\log Q_\pm\). Thus \(h(\delta)\le 2L_y/g\), using \(r\log z<L_y\) and \(\log Q_\pm<L_y+\log2\). If \(g\ge10^8\), then \(L_y/g>1/2\): in the first two comparisons use \(g\le r,\ \log z\ge\tfrac12\log(2+\sqrt3)>1/2\). In the third use \(g\le s_+\) and \(\epsilon_+\ge(3+\sqrt5)/2\), since its positive integral trace is at least 3.

In Laurent's theorem take \(\log A_1=2,\ \log A_2=2L_y/g,\ b_1=1,\ b_2=g\). They satisfy all height requirements, and \(b'=1/(D\log A_2)+g/(D\log A_1)<g\). The maximum in the theorem is at most \(\log g+0.38\) for \(g\ge10^8\). Comparing the lower bound with the upper bound for \(\Lambda\), and using \(2L_y-\log20>1.9 L_y\), gives
\[
 g<\frac{17.9\cdot8^4\cdot4}{1.9}(\log g+0.38)^2
   <155000(\log g+0.38)^2 .
\]
This fails at \(10^8\) and for larger \(g\) by monotonicity of \(x/(\log x+0.38)^2\).

For any prime \(p\mid r\), write \(v=T_{r/p}(t)\). At fixed \(p\ge3\), the curve \(y^2=4T_p(v)+5\) has positive genus because the degree is \(p\) and all roots are simple: the finite critical values of \(T_p\) are \(1,-1\). It has finitely many integral points, and each \(v\) bounds \(t,r/p\). Therefore only finitely many marked triples can have a nontrivial common divisor of \(r,s_+\), or of \(r,s_-\), since the shared prime belongs to the finite range \(p<10^8\).

If \(3\mid y\), then \(s_+\) is odd. Otherwise a unit square root gives \(y=T_2(x)=2x^2-1\) for some half-integer \(x\), impossible modulo 3. If an odd prime \(p\mid s_+,s_-\), take the half-traces \(x,x'\in\frac12\mathbb Z\) of the corresponding \(p\)-th roots of \(Q_+,Q_-\). Then \(T_p(x)=3T_p(x')\). Its defining polynomial is irreducible over \(\mathbb Q\) because its highest homogeneous part is a nonzero multiple of \(X^p-3Y^p\), irreducible by Eisenstein at 3. That part gives \(p\) distinct smooth points at infinity. If the curve is geometrically irreducible, Siegel therefore gives finitely many points with bounded denominator. If it is geometrically reducible, every rational point belongs to the finite intersection of distinct conjugate components. For each of the bounded primes \(p\) there are thus finitely many possible \(y\), and each \(y\) bounds \(t,r\). This proves the pairwise assertion. When \(3\nmid y\), the element \((y+\sqrt{y^2-9})/3\) itself has valuations \(1,-1\) at the two primes over 3: the two conjugate numerators multiply to 9 and reduce to \(0,2y\) at the split prime. Hence it cannot be a nontrivial power in its field.

### Gaps

Pairwise coprimality and the order-exponent estimates allow both \(j\) and \(r\) to be distinct arbitrarily large primes. These results do not decide the remaining global square equation.

## Which rational norms can the two quadratic fields represent?

### Takeaway

Let \(j\ge3\) be odd, \(\sigma\in\{1,-1\}\), \(n=j-\sigma\), and \(D_\sigma=\operatorname{sf}(V_j-\sigma)\). Write \(\omega_b(D)\) for the number of prime divisors congruent to \(b\bmod8\) and \(\Omega_b(n)\) for their number with multiplicity. Then, for \(b=5,7\),
\[
 \boxed{\quad\omega_b(D_\sigma)\ \ge\
 \Omega_3(n)+2\sum_{\substack{q\mid n,\ q\ {\rm prime}\\q\equiv b\bmod8}}
                     \left\lfloor v_q(n)/2\right\rfloor .\quad}       \tag{5}
\]
In particular, if \(j-\sigma\) has a prime divisor \(3\bmod8\), the field \(F_\sigma=\mathbb Q(\sqrt{D_\sigma})\) represents none of \(-1,2,-2\) as a rational norm. Every genuine balancing index is coprime to \(3\), so the neighbor divisible by \(3\) always supplies such a field. If \(V_j=T_h(t)\) for odd \(h\), then \(D_\sigma=\operatorname{sf}(t-\sigma)\). These restrictions apply also when both Pell-unit exponents are one.

### Cited findings

Luca and Walsh supply the simultaneous Pell parametrization. The standard Pell and associated Pell sequences below are \(B_m\) and \(2A_m\) in the notation of Ribenboim, who proves their divisibility relations and studies their square classes. We give the signed transfer, the odd-valuation argument and the norm conclusion explicitly. [Luca–Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2) · [Ribenboim, §§2–3](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf#page=3) · [The restriction \(3\nmid j\)](mixed-search.md)

### Inferences

Write \(\eta=1+\sqrt2,\ \beta=\eta^2=3+\sqrt8\), and \(\eta^m=A_m+B_m\sqrt2\). For \(m\) odd these are coprime odd positive integers, \(A_m^2-2B_m^2=-1\), and \(V_m=A_mB_m\). Odd primes dividing \(A_m\) satisfy \((2/p)=1\), whereas odd primes dividing \(B_m\) satisfy \((-1/p)=1\). The recurrence modulo 8 gives, in the order \(m\equiv1,3,5,7\bmod8\),
\[
       A_m\equiv 1,7,1,7,\qquad B_m\equiv 1,5,5,1\pmod 8.
\]
For an odd prime \(q\) and \(m=q^e,\ e\ge1\), both \(A_{m/q}\mid A_m\) and \(B_{m/q}\mid B_m\) follow by expanding an odd power. If \(q\equiv3,7\bmod8\), the quotient \(A_m/A_{m/q}\) is \(7\bmod8\). All its primes are \(1\) or \(7\bmod8\), hence it has a prime \(p\equiv7\bmod8\) of odd valuation. If \(q\equiv3,5\bmod8\), the quotient \(B_m/B_{m/q}\) is \(5\bmod8\). It gives a prime \(p\equiv5\bmod8\) of odd valuation in the same way.

Here are the order and valuation details for either construction. Frobenius gives \(\eta^{q^e}\equiv1+(2/q)^e\sqrt2\bmod q\), so \(p\ne q\). For \(p\mid V_m\), \(\beta^m\equiv1\bmod p\) in the \(A_m\) case and \(\beta^m\equiv-1\bmod p\) in the \(B_m\) case. Work in an unramified quadratic completion at \(p\), or in \(\mathbb Q_p\) at either split embedding. The identity \(V_k=(\beta^{2k}-1)/(2\sqrt8\,\beta^k)\) and ordinary lifting of a principal unit give
\[
                   v_p(V_{ak})=v_p(V_k)+v_p(a)\qquad(p\mid V_k).
\]
Indeed prime-to-\(p\) powers preserve the first nonzero \(p\)-adic digit of a principal unit up to a unit factor, and raising to \(p\) increases its valuation by one. Thus \(p\) cannot divide \(V_{m/q}\): otherwise the quotient from which \(p\) was selected would have valuation zero, since \(p\ne q\) and \(A_{m/q},B_{m/q}\) are coprime. The order of \(\beta\) in the residue field is exactly \(m\) in the first case and \(2m\) in the second. This includes \(e=1\), since \(V_1=1\) and \(\beta\not\equiv\pm1\bmod p\) for \(p\ge5\). Hence the primes chosen for different \((q,e)\) or different constructions are distinct. In the first case \(p\equiv1\bmod 2m\), since 2 splits and \(m\) is odd. In the second \(p\equiv-1\bmod 2m\), since \((2/p)=-1\) and \(\beta\) belongs to the norm-one subgroup of order \(p+1\). In particular \(p>q\).

Suppose \(m\mid n=j-\sigma\). Since \(n\) is even, \(\beta^n\equiv1\bmod p\) also in the second case. Factoring
\[
      2\sqrt8(V_j-\sigma)=(\beta^n-1)(\beta^\sigma+\beta^{-\sigma-n})
\]
shows \(v_p(V_j-\sigma)=v_p(V_n)\) because the second factor is \(6\bmod p\), and \(\beta^n+1\equiv2\bmod p\). The selected valuation \(v_p(V_m)\) is odd. Consequently it remains odd at \(V_j-\sigma\) unless \(v_p(n)\) is odd. In the \(b\)-construction there are \(\Omega_3(n)+\Omega_b(n)\) choices of \((q,e)\), with at most one lost for each \(p\equiv b\bmod8\) of odd valuation in \(n\). Subtraction gives (5). If \(q\) is the largest prime \(3\bmod4\) dividing \(n\), every \(q^e\mid n\) gives a surviving \(7\bmod8\) prime \(p\equiv1\bmod2q^e\), since \(p>q\). The corresponding maximal-prime assertion for \(b=5\) uses the largest prime \(q\equiv3,5\bmod8\) and \(p\equiv-1\bmod2q^e\).

At any odd \(p\mid D_\sigma\), a rational norm of \(p\)-adic valuation zero must be a square modulo \(p\). In the ramified quadratic completion an element with unit norm is a unit, and conjugation is the identity on the residue field. At \(p\equiv7\bmod8\) this excludes \(-1,-2\), and at \(p\equiv5\bmod8\) it excludes \(2,-2\). Finally, the odd-index Chebyshev identities give \(T_h(t)-\sigma=(t-\sigma)C_\sigma(t)^2\) for an integral \(C_\sigma(t)\), proving the transfer to \(t\).

For example the pair of witnesses \((p_7,p_5)\) for \(q^e=3,9,27,11\) can be taken to be \((7,5),(199,197),(7761799,53),(23,5741)\), respectively. The signed valuation law was checked for 3,812 combinations up to \(j=2501\), including 268 in which the initially odd valuation became even. The same computation checks the discriminant and period input to (7) for \(1\le a\le1000\). [Reproducible exact checks](signed-pell-norm-check.py)

A concrete consequence for an odd-index start \(o=(y-3)/2\) uses the rational norms
\[
 \begin{array}{c|c|c}
  \text{field}&\text{element}&\text{norm}\\ \hline
  \mathbb Q(\sqrt{t+1})& y-1+\sqrt{y^2-1}&-4(o+1)\\
                     & y+1+\sqrt{y^2-1}& 4(o+2)\\
  \mathbb Q(\sqrt{t-1})&y-3+\sqrt{y^2-9}&-12o\\
                     &y+3+\sqrt{y^2-9}&12(o+3).
 \end{array}                                                        \tag{6}
\]
Thus when \(j+1\) has a prime \(3\bmod8\), \(o+1\) is neither a square nor twice a square, and \(o+2\) cannot be twice a square. When \(j-1\) has such a prime, \(o\) is neither three nor six times a square, and \(o+3\) cannot be six times a square. In particular no odd block in an actual pair can start \(3b^2,a^2\): one of these two signed obstructions always applies.

### Gaps

The known pair already has both maximal-order exponents one. At \(j=5,t=1189,r=1,y=69\) its units are \(69+2\sqrt{1190}\) and \(23+4\sqrt{33}\). For the first, testing coefficient \(1\) rules out a smaller positive norm-one unit in the integral basis. For the second, \(33v^2+4\) is nonsquare for \(1\le v<8\), testing all possible smaller units in the maximal order. More generally, away from the balancing restriction both exponents equal one for all but \(O(\sqrt Y)\) positive odd multiples \(y\le Y\) of three. For a proper power of exponent \(s\ge2\), its root has integral trace \(m\ge3\), and \(m\le2(2Y)^{1/s}\), \(s\ll\log Y\). The number of possibilities summed over \(s\) is \(O(\sqrt Y+Y^{1/3}\log Y)\) for either half-trace \(y\) or \(y/3\). Each of these \(y>3\) gives an odd integral base \(t=(y^2-5)/4\) at \(r=1\). A theorem excluding simultaneous primitivity for a second pair would therefore need more of the balancing or odd-index hypotheses.

## Can a fixed square class occur in either of the first two odd-block entries?

### Takeaway

Put \(L=\log\log X\) and \(K=\lfloor L/(256\log L)\rfloor\). For all sufficiently large \(X\), outside at most \(O(X/L^3)\) odd integers \(X<j\le2X\), both signed fields \(F_\sigma=\mathbb Q(\sqrt{V_j-\sigma})\) exclude **every** rational norm square class
\[
                         -a,\qquad 1\le a\le K .                    \tag{7}
\]
Among prime indices the exceptional count is \(O(X/((\log X)L^3))\). In particular every odd-index partner at such a \(j\), with any odd \(h,r\) and \(V_j=T_h(t)\), has
\[
                \operatorname{sf}(o)>K/3,\qquad
                \operatorname{sf}(o+1)>K .                         \tag{8}
\]
This restricts the two individual entries, independently of any common divisor among the Pell-unit exponents. There is no divisibility condition on \(y\) at \(3\).

### Cited findings

The analytic input is the usual unconditional Bombieri–Vinogradov theorem in the prime-counting form. It bounds the sum of the absolute progression errors out to \(x^{1/2-\epsilon}\) by \(O_{A,\epsilon}(x/(\log x)^A)\). It also bounds an individual error at any modulus in this range. The earlier estimate in this dossier concerns the squarefree part of a **product** of two nearby terms, for each applicable pair. [Maynard, Theorem 13](https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/jm.pdf#page=12) · [Earlier two-term product result](term-square-classes.md)

### Inferences

Fix \(1\le a\le K\), let \(\Delta<0\) be the fundamental discriminant of \(\mathbb Q(\sqrt{-a})\), and let \(\chi_\Delta\) be its quadratic Dirichlet character. Then \(\chi_\Delta(-1)=-1\). Choose
\[
  M=\operatorname{lcm}\bigl(8,\operatorname{ord}_{|\Delta|}(\eta)\bigr)
       \quad\text{in the order calculation in }\mathbb Z[\sqrt2]/|\Delta|.
\]
In particular \(M\le8a\). Indeed the 2-part of \(|\Delta|\) divides 8, and \(\eta^8=577+408\sqrt2\equiv1\bmod8\). Its odd part is squarefree and divides \(a\). At each odd prime \(p\) in it, the order of \(\eta\) divides \(2(p-(2/p))\). In the inert case \(\eta^{p+1}=-1\), and in the split case Fermat's theorem applies to both factors. All the displayed bounds on odd-prime local orders are multiples of four. Their least common multiple with 8 is at most \(8\prod_{p\mid\Delta,\ p>2}\bigl((p-(2/p))/2\bigr)\). Each factor in the product is at most \(p\).

For every prime \(q\equiv-1\bmod M\), we have \(\eta^q\equiv\eta^{-1}=-1+\sqrt2\bmod|\Delta|\). Hence \(\chi_\Delta(A_q)=-1\), and some prime \(p=p_a(q)\) dividing \(A_q\) to odd exponent has \(\chi_\Delta(p)=-1\). Choose the least such \(p\). It splits in \(\mathbb Q(\sqrt2)\), has \(\operatorname{ord}_{p}(\beta)=q\), and satisfies \(p\ge2q+1\), by the order argument preceding (6). Whenever \(q\mid j-\sigma\) and \(p\nmid j-\sigma\), its valuation in \(V_j-\sigma\) is odd. Provided \(p\nmid a\), this excludes the norm square class \(-a\) from \(F_\sigma\). The primes chosen below all exceed \(K\). Thus the signed field cannot collapse to \(\mathbb Q\) at a surviving index.

Take the even integer \(H=2\lceil30\log L\rceil\), and put \(Y_0=\exp(\sqrt{\log X})\), \(Y=X^{1/(4H)}\). Uniformly in \(a\le K\), partial summation in the progression \(-1\bmod M\) gives
\[
   \sum_{\substack{Y_0<q\le Y\\q\equiv-1\bmod M\\q\ {\rm prime}}}
      \frac1q
   =\frac{\tfrac12 L-\log(4H)}{\varphi(M)}+o(1).
\]
For \(Y_0\le u\le Y\), the individual error in the stated Bombieri–Vinogradov theorem is \(O(u/(\log u)^4)\) as \(M\le8K<u^{1/4}\). Partial summation of this error gives \(o(1)\). Mertens' prime reciprocal estimate on \((Y_0,Y]\) gives the displayed main term. As \(\varphi(M)\le8K\), the available harmonic mass exceeds \(6\log L\) for sufficiently large \(X\). Take an initial segment of the eligible primes whose sum of reciprocals first reaches \(5\log L\). Both this sum and the sum with weights \(1/(q-1)\) are between \(5\log L\) and \(5\log L+1\), since \(q>Y_0\).

For prime \(j\) in the dyadic interval, use the even Bonferroni truncation at \(H\) on the events \(j\equiv\sigma\bmod q\) over that segment. A product \(d\) of up to \(H\) distinct selected primes has \(d\le X^{1/4}\) and occurs at most once. Bombieri–Vinogradov at \(X\) and \(2X\) therefore permits replacement of all progression counts at total cost \(O(X/(\log X)^4)\) by \((\pi(2X)-\pi(X))/\varphi(d)\). Those model densities are independent, with individual weights \(1/(q-1)\). Writing \(\mu\) for their sum, the even truncation exceeds the independent probability of no event by at most \(\mu^{H+1}/(H+1)!\), by the odd Bonferroni bound. Hence the fraction avoiding all \(q\) is
\[
       \ll e^{-\mu}+
             \left(\frac{e\mu}{H+1}\right)^{H+1}
                  +(\log X)^{-3} \ll L^{-5}.
\]
For odd integer \(j\) the same argument uses weights \(1/q\) and the exact count \(X/(2d)+O(1)\). Since there are at most \(X^{1/4}\) distinct moduli, the total counting error is \(O(X^{1/4})\).

It remains to check cancellations rather than assume that the first good \(q\) works. For a fixed \(a,\sigma\) the number of **all** integers in the interval divisible after shifting by one of \(q p_a(q)\) is
\[
 \ll \sum_{Y_0<q\le Y}\bigl(X/(q p_a(q))+1\bigr)
 \ll X/Y_0+Y .
\]
This is negligible even after summing over \(a\le K\) and both signs, and applies also to the prime-index count. A union bound over the \(2K\) possibilities proves (7) with the stated errors. Finally (6) gives the norm classes \(-\operatorname{sf}(o+1)\) and \(-3\operatorname{sf}(o)\) in the signed fields. Rational squares themselves are norms of rationals, so (7) implies (8).

There is also a count of ramified primes in each signed field. For a relative-density-one set of odd indices, and also of prime indices, each \(D_\sigma\) has at least \((1/2-o(1))\log\log j\) prime factors in each of the classes \(5,7\bmod8\). Its total number of prime factors is at least \((2-o(1))\log\log j\). Indeed, for \(q\) between \((\log X)^3\) and \(X^{1/10}\), the number from any fixed collection of reduced classes modulo 8 that divide \(j-\sigma\) has mean \((\delta+o(1))L\) and variance \(O(L)\), where \(\delta\) is the proportion of the four reduced classes used. For the prime-index population, expand the first and second moments over \(q\) and \(q_1q_2\le X^{1/5}\) and apply Bombieri–Vinogradov. The product weights \(1/(q-1)\) have total Bernoulli variance \(O(L)\), and every modulus has at most two occurrences in the uncentered second moment. For odd integers, use the same expansion with weights \(1/q\) and interval counting. Chebyshev's inequality gives the assertion for the eligible \(q\). The loss from \(q p(q)\mid j-\sigma\) is \(O(X/(\log X)^3+X^{1/10})\) integers per witness selection. Apply the \(A_q\) argument to classes \(3,7\), and the \(B_q\) argument to classes \(3,5\), to obtain the two specified residue counts. For the total count use every eligible prime \(q>7\) twice: \(A_q\) and \(B_q\) are both nonsquares by Ribenboim's (2.3), (2.7). Select an odd-valuation prime from each. The \(A_q\) witnesses have order \(q\), and the \(B_q\) witnesses have order \(2q\). Even when \(2\) splits at a \(B_q\) witness, this gives \(p\equiv1\bmod2q\), and in the inert case it gives \(p\equiv-1\bmod2q\). Thus all witnesses remain distinct and \(p>q\), as required. The two signs have disjoint sets of odd ramified primes since \(\gcd(V_j-1,V_j+1)=2\). [Ribenboim, (2.3), (2.7)](https://publi.math.unideb.hu/paper/1189/download/10_5486_PMD_1999_1987.pdf#page=5)

### Gaps

The density is taken over all odd indices or all prime indices. The possible mixed solutions themselves might all lie in the exceptional sets. A positive rational square class has an even discriminant character in the sense \(\chi_\Delta(-1)=1\), so the choice \(q\equiv-1\bmod M\) gives no general obstruction for such classes. In particular the argument for (8) does not establish the analogous unboundedness for the individual entries \(o+2,o+3\).

## How large can the odd index be when both units are fundamental?

### Takeaway

Let \(t\ge3,\ r\ge1\) be integers with \(r\) odd, \(y>3\) a positive multiple of 3 satisfying \(y^2=4T_r(t)+5\), and \(s_+,s_-\) the two totally positive maximal-order exponents defined above. With \(d=\operatorname{sf}(t^2-1)\), one has the effective bound
\[
              r<36\sqrt{s_+s_-}\,2^{-\omega(d)/2}d^{1/4}.          \tag{9}
\]
For \(s_+=s_-=1\) the right side depends only on \(d\) and its number of prime factors. For an actual pair on an odd balancing index, \(d=\operatorname{sf}(V_j^2-1)\). On either density-one set in the preceding section, the factor \(2^{-\omega(d)/2}\) is at most \((\log j)^{-2\log2+o(1)}\).

### Cited findings

Gauss genus theory gives narrow 2-rank \(\omega(\Delta)-1\) for a real quadratic field of discriminant \(\Delta\). Write \(h^+\) for the narrow class number and \(\epsilon>1\) for the generator of its totally positive units. The real quadratic class number formula gives \(h^+\log\epsilon=\sqrt\Delta L(1,\chi_\Delta)\). In ordinary conventions it reads \(hR=\sqrt\Delta L(1,\chi_\Delta)/2\). If a negative-norm unit exists, \(h^+=h\) and \(\log\epsilon=2R\), and otherwise \(h^+=2h\) and \(\log\epsilon=R\). [Louboutin–Yang–Kwon, §3.1, p. 541](https://dml.cz/bitstream/handle/10338.dmlcz/133206/MathSlov_54-2004-5_10.pdf#page=7) · [Real quadratic class number formula, equation (1)](https://link.springer.com/article/10.1007/s00605-026-02202-5)

### Inferences

Write \(D=\operatorname{sf}(t+1)\) or \(\operatorname{sf}(t-1)\) for the corresponding field, and \(s=s_+\) or \(s_-\). Both fields are nontrivial: \(y^2-1\) lies strictly between consecutive squares, as does \(y^2-9\) since \(y\ge6\). We have \(\Delta\le4D\) and \(\omega(\Delta)\ge\omega(D)\). Bounding the first \(\Delta\) terms of \(L(1,\chi_\Delta)\) by \(1+\log\Delta\), and its tail by 1 using partial summation and periodicity, gives
\[
            \log\epsilon
              \le4\,2^{-\omega(D)}\sqrt D\,(\log(4D)+2).
\]
Both exact unit formulas before (5) imply \(s\log\epsilon>(r/2)\log t-1/10\), because \(z>\sqrt t\) and \(\log(3/\sqrt8)<1/10\). Now \(D\le t+1\), \(t\ge3\), and \(\log(4D)+2<(22/5)\log t\). Also \(2^{-\omega(D)}\sqrt D\ge\sqrt6/4>3/5\), since only the prime factors 2 and 3 decrease this product. Thus \(r<36s\,2^{-\omega(D)}\sqrt D\) for each sign. Take the geometric mean. The two \(D\)'s are coprime away from 2. If both are even their product is \(4d\) and the sum of their prime counts is \(\omega(d)+2\). In all other cases their product is \(d\) with additive prime counts. This proves (9).

### Gaps

The squarefree parameter \(d\) can grow with \(j\). Even at \(s_+=s_-=1\), (9) does not yield an absolute last odd index over all \(d\).

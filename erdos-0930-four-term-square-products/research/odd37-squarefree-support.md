# Odd four-term Pell indices divisible by 37 force many common primes

Let \(B(a)=a(a+1)(a+2)(a+3)\). Suppose two distinct positive blocks have square joint product, let \(d\) be their common squarefree part, and suppose the odd Pell index \(r\) of the pair is divisible by 37. **At least 54,892 distinct primes divide both block products to odd exponents.** At least 31,644 exceed \(10^8\), at least 21,334 exceed \(10^9\), and at least 1,086 exceed \(10^{12}\). In fact \(d>2^{1,615,666}\). These bounds use the symmetric-unit estimate \(j+1<2^{92200}\) and allow every cofactor of 37 in \(r\) and every even half-index \(h\). The independent three-root estimate below yields 50,614 distinct primes on its own. [Symmetric-unit height bound](symmetric-unit-height.md) · [Exact finite calculation](odd37-squarefree-support.py) · [Pell normalization](odd-pairs.md) · [Luca and Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2)

Write \(\beta=3+\sqrt8\), \(\beta^j=U_j+V_j\sqrt8\). Put \(t\ge2\) for the fundamental positive integral Pell coordinate of \(d\). Then \(V_j=T_h(t)\), \(4T_r(t)+5=Y^2\) and
\[
 d=\operatorname{sf}(t^2-1)=\operatorname{sf}(V_j^2-1).
\]
Here \(\operatorname{sf}(m)\) is the product of primes to odd valuation in \(m\). The second equality follows from \(T_h(t)^2-1=(t^2-1)\mathcal U_{h-1}(t)^2\), with \(\mathcal U\) the second-kind Chebyshev polynomial. The established congruence for 37 gives a single sign \(\sigma\in\{1,-1\}\) such that \(N=j-\sigma>0\) is divisible by
\[
 M=32\,057\,588\,742\,379\,200=
 2^6 3^4 5^2\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31\cdot37 .
\]
The integrality and sign compatibility in this input hold for every cofactor of the odd index. [Signed balancing-index congruence](class37-local.md)

## One prime of odd valuation for each cyclotomic factor

For \(n\mid2M,\ n>3078\), define \(C_n=\beta^{-\varphi(n)/2}\Phi_n(\beta)\). It is an algebraic integer since \(\beta\) is an integral unit. Reciprocal symmetry of \(\Phi_n\) makes \(C_n\) invariant under the conjugation \(\beta\mapsto\beta^{-1}\). Its real value is positive, so it is a positive rational integer.

Every prime divisor \(\ell\) of \(C_n\) is coprime to \(n\). In fact, if \(q\mid n\) is odd and \(n=q^a m\), \(q\nmid m\), then \(\Phi_n\bmod q=\Phi_m^{\varphi(q^a)}\). Thus \(q\mid C_n\) would give \(\beta\) exact multiplicative order \(m\) in a residue field above \(q\). Its order divides \(q-1\) in the split case and \(q+1\) in the inert case, since \(\beta\) has norm one. For odd \(q\mid2M\) we have \(q^a\le81\), \(q+1\le38\), forcing \(n\le3078\). At 2 the residue of \(\beta\) is 1. A cyclotomic \(\Phi_n\) with \(n>1\) can vanish at 1 modulo 2 only for a power of 2, whereas \(2^7\) is the largest power of 2 dividing \(2M\). This also excludes 2 when \(n\) is odd.

For each of the 60,661 eligible \(n\) the accompanying verifier finds a prime \(q\) at which \(C_n\) is a quadratic nonresidue. All 16 test primes split in \(\mathbb Q(\sqrt2)\). At the chosen place write \(s^2=8\bmod q\) and \(b=3+s=(1+s/2)^2\). The check \(b^{2M}\ne1\) ensures that every \(b^e-1\) entering the Möbius product is a unit. One pass takes the Möbius transform of the quadratic characters of \(b^e-1\) on the divisor lattice of \(2M\). A separate pass evaluates the actual residue
\[
 b^{-\varphi(n)/2}\prod_{e\mid n}(b^e-1)^{\mu(n/e)}
\]
at the first successful prime, by forming the numerator and denominator explicitly, and applies Euler's criterion. In increasing order the test primes are
\[
 167,263,359,367,383,431,439,479,503,569,607,719,727,743,809,823.
\]
Their respective counts of first witnesses are \(30246,15272,7588,3815,1847,950,484,243,101,56,35,16,3,2,1,2\). The calculation uses ordinary integer arithmetic and the Python standard library. [Verification of every residue](odd37-squarefree-support.py)

Choose a prime \(\ell_n\) of odd valuation in \(C_n\). Since \(\ell_n\nmid n\), reduction of \(\Phi_n\) gives \(\operatorname{ord}_{\ell_n}\beta=n\). The order is independent of which place is chosen, since conjugation inverts \(\beta\). In particular \(\ell_n\ge n-1\), and different \(n\) give different rational primes. These primes are all greater than 3.

At a place over \(\ell_n\), only the factor \(\Phi_n(\beta)\) from \(\beta^n-1=\prod_{e\mid n}\Phi_e(\beta)\) can vanish. The quadratic field is unramified there, and \(n\mid 2N\). Applying the ordinary lifting-the-exponent identity in this unramified local ring to \((\beta^n)^{2N/n}-1\), and using \(V_N=\beta^{-N}(\beta^{2N}-1)/(2\sqrt8)\), gives
\[
 v_{\ell_n}(V_N)
       =v_{\ell_n}(C_n)+v_{\ell_n}(2N/n)
       =v_{\ell_n}(C_n)+v_{\ell_n}(N).
\]
For completeness, an integer power prime to \(\ell_n\) preserves the valuation of \(1-u\) when \(u\equiv1\) at the place. Raising to the power \(\ell_n\) increases it by one, by the binomial theorem and odd residue characteristic. This proves precisely the local identity used here.

Cassini's identity gives \(V_j^2-1=V_{j-1}V_{j+1}\). Consecutive \(V_i\) are coprime by the recurrence \(V_{i+2}=6V_{i+1}-V_i\) starting from \(0,1\); hence \(\gcd(V_{j-1},V_{j+1})\mid6\). Thus the prime from the single common neighbor \(N=j-\sigma\) obeys the exact alternative
\[
              \ell_n\mid d
          \quad\Longleftrightarrow\quad v_{\ell_n}(N)\text{ is even}.
          \tag{1}
\]
A prime lost from \(d\) must therefore divide \(N\) to odd valuation. Prime factors of \(h\) require no correction, even when one equals an \(\ell_n\), because the contribution of \(\mathcal U_{h-1}(t)^2\) has even valuation.

## Explicit height for every even half-index

Write \(v=T_{r/37}(t)\ge t\), so \(4T_{37}(v)+5\) is a square. This forces \(v\) odd by reduction modulo 8. Put \(\theta=2^{1/37}\), choose a primitive 37th root \(\zeta\), and put \(K=\mathbb Q(\theta)\), \(F=K(\zeta)\). Choose \(i=0,1,2\) and let \(g_i=2(\theta\zeta^i+\theta^{-1}\zeta^{-i})\), \(z_i^2=4v+g_i\). The radicands are nonzero algebraic integers. The established local descent for 37 proves that \(K(z_0)/K\) is unramified at all finite places. Its conjugates after extension to \(F\) are likewise unramified, as is their compositum. The cross-ratio
\[
 x=\frac{z_0-z_1}{z_0-z_2},\qquad
 1-x=\frac{z_1-z_2}{z_0-z_2}
\]
already lies in \(L=F(z_1/z_0,z_2/z_0)\), where \([L:F]\le4\). This is a multiquadratic, everywhere finitely unramified extension of \(F\). Local residue degrees in \(L/F\) are at most two, since its decomposition groups are cyclic of exponent at most two. [Local descent at all primes](class37-local.md) · [Three-root height argument](mixed-diophantine.md)

The degree of \(F\) is \(37\cdot36=1332\), by coprimality of its two constituent degrees. At 37 the two constituent local degrees are 37 and 36, both totally ramified. For \(K\) this follows from the Eisenstein shift \((X+2)^{37}-2\), since \(2^{36}\not\equiv1\bmod37^2\). Thus \(F/K\) there is totally tamely ramified of degree 36, with different exponent 35. Elsewhere \(F/K\) is unramified by cyclotomic ramification and base change. Since \(|D_K|\le2^{36}37^{37}\) from the polynomial discriminant,
\[
 \operatorname{rd}(L)=\operatorname{rd}(F)
 \le 2^{36/37}37^{1+35/1332}<100 .
\]
The field \(L\) is totally imaginary, and its degree \(D\) satisfies \(1332\le D\le5328\).

Take \(S\) to contain the infinite places and the finite places at which at least one difference \(g_i-g_k,\ 0\le i<k\le2\), can vanish, including all places over 2 and 37. Each \(z_i-z_k\) and \(z_i+z_k\) is an algebraic integer with product \(g_i-g_k\), so both are units outside the places over \(S\) in the full field \(F(z_0,z_1,z_2)\). The cross-ratios \(x,1-x\) are therefore \(S\)-units in \(L\). To count \(S\), factor
\[
        g_i-g_k=2\theta(\zeta^i-\zeta^k)
                        (1-\theta^{-2}\zeta^{-i-k}).
\]
The possible odd residue characteristics are 37 and 3. The last factor can vanish only if squaring the \(37\)th power gives \(4=1\) in the residue field. At 2 there is one prime of \(F\), of residue degree 36, since \(K\) is totally ramified and \(\operatorname{ord}_{37}(2)=36\). At 37 there is one, of residue degree one. There are exactly two cyclotomic primes above 3, both of residue degree 18 since \(\operatorname{ord}_{37}(3)=18\). Above each of these, \(X^{37}-2\) splits as the 37 distinct linear factors with roots \(-\zeta^a\). For a given unordered pair \(i,k\), vanishing of that last factor forces \(\theta=-\zeta^{-(i+k)/2}\) there, with division of the exponent by 2 modulo 37. This selects one place over each cyclotomic prime. There are three unordered pairs, hence at most six relevant places of \(F\) over 3. We obtain
\[
 |S_f|\le4(1+6+1)=32,\quad |S|\le2664+32=2696,\quad
 \log P_S\le\log\max(2^{72},3^{36},37^2)<50 ,
\]
where \(P_S\) is the largest finite prime-ideal norm in \(S\).

For the ordinary class number and regulator of \(L\), the analytic class number formula gives
\[
 h_L R_L=w_L|\Delta_L|^{1/2}(2\pi)^{-D/2}
                      \operatorname*{Res}_{s=1}\zeta_L(s).
\]
The number of roots of unity \(w_L\) satisfies \(w_L\le2D^2\), since \(\varphi(w_L)\le D\) and \(\varphi(u)^2/u\ge1/2\), as the prime power factors show. Louboutin's unconditional residue bound is \((e\log|\Delta_L|/[2(D-1)])^{D-1}\). Finally \(R_S\le h_LR_L\prod_{\mathfrak p\in S_f}\log N\mathfrak p\). Together these give
\[
 \log^*R_S <17500 .
\]
Indeed \(\log100<4.61\), \(\log(2\pi)>1.8\), \(1+\log(4.61\cdot1332/(2\cdot1331))<1.85\), \(\log(2\cdot5328^2)<18\), and \(\log50<4\). They give \(\log R_S<(2.305+1.85-0.9)5328+18+4\cdot32<17500\). Here \(\log^*x=\max(1,\log x)\). [Louboutin, Theorem 1(1)](https://doi.org/10.4153/CJM-2001-045-5) · [Győry, Lemma 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=9)

Győry–Yu's \(S\)-unit estimate for \(x+(1-x)=1\) gives
\[
 \mathrm h(x)<(16D|S|)^{2(|S|+3)}P_S
       \big(1+\log^*R_S/\log^* P_S\big)R_S .
\]
Here \(\mathrm h\) denotes the absolute logarithmic height. From \(\log(16\cdot5328\cdot2696)<19.3\) and \(\log(17501)<10\) it follows that \(\log\max(2,\mathrm h(x))<121750\). To recover \(v\), let \(b=z_0-z_2\), \(c_i=g_0-g_i\), \(i=1,2\). We have \((x-1)b^2=c_2-c_1/x\) and \(2z_0=b+c_2/b\). Heights satisfy \(\mathrm h(g_i)\le\log5,\ \mathrm h(c_i)\le\log10\), since all are integral and all conjugates have absolute value at most 5 or 10 respectively. The product and sum rules now give \(\mathrm h(b)\le\mathrm h(x)+\log20\), \(\mathrm h(z_0)\le2\mathrm h(b)+\log40\), and \(\log(4v)=\mathrm h(z_0^2-g_0)\le4\mathrm h(x)+30\). In particular \(\log\log(4v)<121754\). [Győry–Yu bound in Győry, Theorem A](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3) · [Elementary height inequalities](https://arxiv.org/pdf/2310.09704#page=9)

For arbitrary \(h\) the prior unconditional bound \(h<2.7\cdot10^{13}\) gives \(\log h<32\). Since \(\beta^j=\sqrt{8V_j^2+1}+\sqrt8V_j<7V_j\le7(2t)^h\) and \(\log\beta>1\), we have \(j+1<3h\log(4v)\). Consequently
\[
                   \log(j+1)<122000,\qquad N\le j+1<2^{177000}.
                   \tag{2}
\]
The last inequality uses \(\log2>0.69\). The bound on \(h\) is required here whenever the even index is imprimitive. [Absolute bound for the even half-index](common-pell-exponents.md)

## Counting the primes that can divide the neighbor

Suppose \(N<2^B\). For any threshold \(T\) take all eligible \(n\) with \(n-1\ge T\) and arrange their values \(n-1\) in increasing order. If the product of the smallest \(k+1\) is at least \(2^B\), at most \(k\) of the associated primes can divide \(N\). By (1) every other prime divides \(d\). The calculation uses integer products. For the positive even thresholds all selected primes are strictly larger than the displayed threshold.

| Prime threshold \(T\) | Eligible indices | \(B=130000\) | \(B=140000\) | \(B=150000\) | \(B=177000\) |
|---:|---:|---:|---:|---:|---:|
| 0 | 60661 | 52923 | 52420 | 51924 | 50614 |
| \(10^8\) | 35045 | 30286 | 29930 | 29576 | 28626 |
| \(10^9\) | 24368 | 20119 | 19800 | 19482 | 18629 |
| \(10^{10}\) | 14797 | 10975 | 10688 | 10403 | 9638 |
| \(10^{11}\) | 7680 | 4230 | 3974 | 3720 | 3041 |
| \(10^{12}\) | 3315 | 243 | 36 | 0 | 0 |

The last column follows from (2). Stronger height bounds can be read in the same way.

| Prime threshold \(T\) | \(B=92200\) | \(B=95000\) | \(B=100000\) |
|---:|---:|---:|---:|
| 0 | 54892 | 54742 | 54476 |
| \(10^8\) | 31644 | 31543 | 31362 |
| \(10^9\) | 21334 | 21244 | 21082 |
| \(10^{10}\) | 12067 | 11986 | 11841 |
| \(10^{11}\) | 5210 | 5137 | 5006 |
| \(10^{12}\) | 1086 | 1022 | 907 |

The symmetric-unit height theorem supplies \(N\le j+1<2^{92200}\) for every pair under consideration, so all columns apply. The product of all \(60\,661\) lower bounds \(n-1\) has \(1\,707\,867\) binary digits. By (1) their product is at most the product of the distinct chosen primes, which divides \(d\,\operatorname{sf}(N)\). Hence \(d>2^{1,707,866-B}\), giving \(d>2^{1,615,666}\) for \(B=92200\). The separate proof (2) gives \(d>2^{1,530,866}\). Global exclusion of the prime 37 in the odd index remains open in this argument. [Symmetric-unit height theorem](symmetric-unit-height.md) · [Full table verifier](odd37-squarefree-support.py)


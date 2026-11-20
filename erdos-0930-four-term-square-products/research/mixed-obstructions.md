# The primes in the known four-term square product

Put \(B(n)=n(n+1)(n+2)(n+3)\). If \(n,m\) are distinct positive starts and \(B(n)B(m)\) is a square, the two products have the same squarefree part \(d\). An integer is called 41-smooth when all its prime divisors are at most 41.

**Theorem.** If \(d\) is 41-smooth, the two starts are \(33,1680\). Every other pair would have a common prime \(p\ge43\) occurring to an odd exponent in each product. There is no bound on either start. The largest prime in either block of the known pair is 41, from \(1681=41^2\). Bauer and Bennett previously recorded the pair. [Original example](https://personal.math.ubc.ca/~bennett/Erdos-Graham.pdf) · [Integer certificate for all 8,191 kernels](smooth-kernels.py)

## Which kernels must be checked?

Let \(a+u\sqrt d\) be the least positive integral-coordinate unit of norm one, with \(u>0\). The half-traces of its powers are the Chebyshev values \(T_i(a)\). The block condition is \(4T_i(a)+5=(2n+3)^2\). Every pair has an odd index \(s\) and an even index \(2h\). Moreover \(h,s\) are coprime to 6 because a marked index cannot be divisible by 3 or 4. If \((3+\sqrt8)^j=U_j+V_j\sqrt8\), the even index gives \(T_h(a)=V_j\) with \(j\) odd and \(3\nmid j\). The positive integer \(a^2-1\) is a multiple of
\[
 K=B(33)=2^3 3^3\cdot5\cdot7\cdot11\cdot17=1\,413\,720.
\]
In particular \(K\) divides both block products. The smaller block in the known pair attains \(K\), so this is the greatest universal divisor. The proof transfers the fixed divisor of \(V_j^2-1=V_{j-1}V_{j+1}\) to \(a^2-1\) at its six primes. It also uses the established exclusion of indices divisible by 5. [Common-divisor proof](mixed-search.md) · [Odd and even indices](odd-pairs.md) · [Index exclusions](indices.md) · [Quintic descent](prime-indices.md)

There are 13 primes through 41, giving \(2^{13}-1=8191\) nontrivial squarefree products of them. The case \(d=1\) is impossible because \(B(n)=(n^2+3n+1)^2-1\) lies between consecutive squares. For each of the 8,191 remaining \(d\), compute \(a\bmod K\) by the continued fraction of \(\sqrt d\). If its period has length \(L\), the convergent immediately before the terminal partial quotient \(2\lfloor\sqrt d\rfloor\) has norm \((-1)^L\). For even \(L\) its numerator is \(a\). For odd \(L\) and numerator \(x\), squaring the negative-norm unit gives \(a=2x^2+1\). All the numerator operations can be done modulo \(K\). Exactly **387** kernels pass \(a^2\equiv1\pmod K\).

## A test with no bound on the exponents

At an odd prime \(p\), put \(t=a\bmod p\). The roots of \(z^2-2tz+1\) lie in the multiplicative group of \(\mathbb F_p\) or in the norm-one subgroup of \(\mathbb F_{p^2}\). Their orders divide \(L=p-1\) in the split case and \(L=p+1\) in the nonsplit case. For \(t=\pm1\), the order divides \(p-1\) as well. Thus \(T_i(t)\bmod p\) depends only on \(i\bmod L\). Every possible \(h\) or \(s\) belongs to a class \(i\) with \(\gcd(i,\gcd(6,L))=1\).

For an odd block, some such class must make \(4T_i(t)+5\) a quadratic residue, allowing zero. For an even block, some such class must give \(T_i(t)=V_j\bmod p\) for \(j\equiv1,5\pmod6\). Enumerate the latter values by the recurrence \((U,V)\mapsto(3U+8V,U+3V)\) modulo \(p\), retaining the index modulo 6 until the complete state returns to its initial value. This recurrence is invertible since its determinant is one. Separate exponent classes are allowed for the two tests, and the classes can change between primes. Failure of either necessary test at one prime rules out the kernel.

| Check | Surviving kernels |
|---|---:|
| All nontrivial squarefree products of primes through 41 | 8,191 |
| Universal divisor \(K\mid a^2-1\) | 387 |
| Both local conditions at every odd prime through 97 | 10 |
| Both local conditions at every odd prime through 239 | 1 |

The final kernel is \(d=39270\), with fundamental unit \(1189+6\sqrt{39270}\). The already proved one-odd-and-one-even bound gives precisely the starts at indices 1 and 2, respectively. Directly, \(B(33)=39270\cdot6^2\) and \(B(1680)=2378^2 B(33)\). [Uniqueness for the remaining kernel](../../meta/erdosgpt/reports/Four%20term%20square%20products.md)

An independent calculation formed the full integer convergents and checked the norm equation \(a^2-du^2=1\) for each of the 8,191 kernels. It counted to the first positive-norm period ending, traversing two periods when necessary. The longest traversal required 16,090 partial quotients. It enumerated the actual period of \((T_i(t),T_{i+1}(t))\) for each reduction, and independently computed the two \(V_j\) residue sets by the step-six recurrence with multiplier \(2U_6=39,202\). The initial pairs were \((V_1,V_7)=(1,40391)\) and \((V_{-1},V_5)=(-1,1189)\). This calculation reproduced all four counts and the final trace 1189. Finite prime support bounds the list of kernels. For unrestricted support that list is infinite.

## How many odd-exponent primes must a second pair share?

**Theorem.** Every second pair has at least thirteen distinct primes greater than 3 dividing its common squarefree part. In particular one is at least 47. For every fixed \(P\), all sufficiently large such pairs have at least thirteen distinct primes greater than \(P\) dividing that part. The known pair has only four prime factors greater than 3 in its squarefree part, namely \(5,7,11,17\).

Multiplying the thirteen smallest eligible primes gives the numerical consequence \(d\ge102\,481\,630\,431\,415\,235\). The separate 41-smooth classification above tests the odd and even Pell indices directly and provides an independent check on this exclusion of small prime supports.

Write \((1+\sqrt2)^l=C_l+P_l\sqrt2\), so that \(C_l^2-2P_l^2=(-1)^l\), \(U_l=C_{2l}\), and \(V_l=C_lP_l\). The even block has squarefree part \(\operatorname{sf}(V_j^2-1)\). Cassini's identity gives \(V_j^2-1=V_{j-1}V_{j+1}\), and \(\gcd(V_{j-1},V_{j+1})=V_2=6\) by strong divisibility and oddness of \(j\). Every second pair has \(j>5000\) by the earlier certificate. As \(j\) is coprime to 6, the two neighbors either include separate multiples of 4 and 6, or include a multiple of 12 and an even number. [Even-block classification](search.md)

The following factorizations follow from the doubling and tripling identities. Numerical factors 2 and 4 may be omitted when counting primes above 3.
\[
\begin{aligned}
V_{2l}&=2 C_lP_lU_l,\\
V_{4l}&=4 C_lP_lU_lU_{2l},\\
V_{6l}&=2 C_lP_lU_l(2U_l-1)(2U_l+1)(2U_{2l}-1),\\
V_{12l}&=2U_{6l}V_{6l}.
\end{aligned}
\]
Within each displayed product the nonconstant factors are pairwise coprime outside \(2,3\). For the tripling formula, put \(u=U_l\) and use \(u^2-8V_l^2=1\). The factors \(V_l,u,2u-1,2u+1,4u^2-3\) have pairwise gcds dividing powers of 2 and 3. For example, \(4u^2-3\equiv-2\pmod{2u\pm1}\) and \(4u^2-3\equiv1\pmod{V_l}\). Also \(\gcd(C_l,P_l)=1\). Duplication adds a factor coprime to \(V_l\) since \(\gcd(U_l,V_l)=1\). For \(V_{4l}\), \(U_{2l}=2U_l^2-1\) is coprime to both \(V_l\) and \(U_l\).

Each side gives one further factor. For even \(l\), split \(P_l=2C_{l/2}P_{l/2}\). For odd \(l\), split \(U_l=4P_l^2-1=(2P_l-1)(2P_l+1)\). The new factors have no common prime above 3. Thus, in the separate \(4,6\) case the two sides initially supply \(5+7=12\) factors. In the \(12,2\) case they initially supply \(8+4=12\).

The side containing \(V_{6l}\) always splits once more. If \(l\) is even, replace \(2U_l+1=4C_l^2-1\) by \((2C_l-1)(2C_l+1)\), whose factors are coprime and equal \(2U_{l/2}\pm1\). If \(l\) is odd, put \(P=P_l\) and use \(U_l=4P^2-1\). The factor \(2U_{2l}-1=4U_l^2-3\) becomes
\[
 (8P^2-4P-1)(8P^2+4P-1).
\]
The two factors are odd and coprime, since their difference is \(8P\) and each is \(-1\bmod P\). All subscripts exceed 7 since \(j>5000\). To count thirteen primes in the squarefree part it remains to find one prime of odd valuation above 3 in each of the thirteen factors.

### Integral points that control the Pell factors

If a positive integer has no prime above 3 of odd valuation it is \(c z^2\) with \(c\in\{1,2,3,6\}\). For odd integers only \(c=1,3\) occur. Write \(\eta=(-1)^l\). For \(P_l=c z^2\), the equation \(C_l^2=2c^2z^4+\eta\) yields an integral point on \(Y^2=X^3+2\eta c^2X\) with \(X=2c^2z^2\). For \(C_l=c z^2\), the equation \((2P_l)^2=2c^2z^4-2\eta\) similarly gives \(Y^2=X^3-4\eta c^2X\) with the same \(X\). Both are instances of the integral map from \(w^2=Az^4+Bz^2+D\) to \(Y^2=X^3+BX^2+AD X\) defined by \(X=Az^2,\ Y=Azw\).

For \(Y^2=X^3+bX\) the table gives the maximum integral abscissa and the Cremona label. These equations are precisely the listed minimal models. All maxima are at most 338, so \(P_l\) or \(C_l\) would be at most 169. In fact \(P_8=408\) and \(C_8=577\), and both sequences increase thereafter. This also deals with every \(U_l=C_{2l}\) in the factorizations. [Cremona's integral-point table](https://raw.githubusercontent.com/JohnCremona/ecdata/master/intpts/intpts.00000-09999) · [LMFDB verification of integral points](https://www.lmfdb.org/EllipticCurve/Q/Reliability)

| \(b_0\) | Label for \(b=-b_0\) | Maximum \(X\) | Label for \(b=b_0\) | Maximum \(X\) |
|---:|---|---:|---|---:|
| 2 | 256b1 | 338 | 256c1 | 0 |
| 4 | 64a1 | 2 | 32a1 | 2 |
| 8 | 256c2 | 0 | 256b2 | 8 |
| 18 | 2304h1 | 0 | 2304p1 | 72 |
| 36 | 576h2 | 294 | 288d4 | 0 |
| 72 | 2304p2 | 9 | 2304h2 | 0 |

For \(2U_l+s=c z^2\) with \(s=\pm1\), one obtains \((8V_l)^2=2c^2z^4-4scz^2-6\). For \(2P_l+s=c z^2\) with \(l\) odd, one obtains \((2C_l)^2=2c^2z^4-4scz^2-2\). Their integral-point models are \(Y^2=X^3-4scX^2-bc^2X\) with \(b=12,4\), respectively, again with \(X=2c^2z^2\). The translation \(x=X-r\), \(r\) the nearest integer to \(4sc/3\), gives the tabulated minimal model.

| \((c,s)\) | Label for \(b=12\) | Maximum \(x\) | Label for \(b=4\) | Maximum \(x\) |
|---|---|---:|---|---:|
| \((1,+1)\) | 192d2 | 5 | 128c2 | −1 |
| \((1,-1)\) | 192c2 | 3 | 128a2 | 19 |
| \((3,+1)\) | 576d2 | 14 | 1152s2 | 21 |
| \((3,-1)\) | 576i2 | 58 | 1152f2 | 4 |

Here \(X\le62\), since \(|r|\le4\). Consequently \(2U_l+s\) or \(2P_l+s\) would be at most 31, impossible at the indices used. [Primary elliptic-curve data](https://raw.githubusercontent.com/JohnCremona/ecdata/master/intpts/intpts.00000-09999)

For odd \(l\), both \(8P_l^2\pm4P_l-1\) are \(3\bmod8\). A squarefree part supported on \(2,3\) must therefore equal 3. Take the signed value \(x=\pm P_l\) and suppose \(8x^2+4x-1=3z^2\). Since \(C_l^2=2x^2-1\), the integer \(y=3C_l z\) gives a point on
\[
 y^2=3(2x^2-1)(8x^2+4x-1)=48x^4+24x^3-30x^2-12x+3.
\]
The quartic has distinct roots, and its binary quartic invariants are \(I=3492, J=-412560\). Its Jacobian \(Y^2=X^3-27IX-27J\) scales by \((X,Y)=(9X',27Y')\) to \(Y'^2=X'^3-1164X'+15280\). Cremona's entry 576b3 has rank zero and torsion order two. A smooth genus-one curve with a rational point is isomorphic to its Jacobian over \(\mathbb Q\) after choosing that point as origin. The two points \((-1,3),(-1,-3)\) thus exhaust the rational points. Since \(P_l>1\), the proposed value of \(x\) is impossible. This proves that each of the thirteen factors contributes a separate prime greater than 3 to odd exponent. [Fisher, equations (1)–(2)](https://doi.org/10.1007/s40993-022-00376-z) · [Cremona's rank and torsion data, row 576 b 3](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.00000-09999)

For a fixed threshold \(P\), a squarefree part supported on primes through \(P\) takes only finitely many values \(c\). Each associated cubic has distinct roots. For the last two factors use the squarefree quartic \(y^2=c(2x^2-1)(8x^2+4x-1)\), with \(x=\pm P_l\). Each fixed curve has only finitely many integral points by Siegel's theorem. The subscripts of all thirteen factors grow with \(j\), and each fixed \(j\) supports at most one pair. This proves the assertion for every \(P\). In fact the largest prime in each factor's squarefree part is \(\gg\log j\), with an effective absolute implied constant for sufficiently large \(j\). The cubic models before translation have coefficient height \(O(c^2)\), and the quartic has height \(O(c)\). The fixed-degree effective hyperelliptic bound gives \(\log |X|\ll (1+c)^{12800}\) for the corresponding abscissa, while \(\log |X|\gg j\) since every subscript is at least \((j-1)/24\). Finally \(\log c\le\sum_{q\le P^+(c)}\log q\ll P^+(c)\), as \(c\) is squarefree. [Bérczes et al., equation (2.8)](https://arxiv.org/pdf/2310.09704#page=4)

The two prime supports themselves always differ. For the odd-index block, \(T_s(a)\equiv0\pmod a\) and hence \(B(o)\equiv-1\pmod a\). An even-index trace is an even polynomial in \(a\) with constant term \(\pm1\), so \(a^2\mid B(e)\). Every prime of the fundamental coordinate \(a>1\) therefore occurs in the even-index block alone. This applies even when many other primes are shared.

Four of the thirteen shared primes can be chosen with \(({-6}/p)=1\). The three terms \(2U_l-1,2U_l+1,2U_{2l}-1\) on the tripling side include the term that splits once more, giving four factors with pairwise gcd supported on 2 and 3. A prime \(p>3\) in any of them divides \(2U_k\pm1\), whence \(32 V_k^2\equiv-3\pmod p\) by the Pell equation. Multiplication by 2 gives the nonzero square \((8V_k)^2\equiv-6\pmod p\).

As a check on both branching cases, direct integer calculations for the 270 indices \(193\le j\le1001\) coprime to 6 reconstructed \(V_j^2-1\) from its thirteen factors up to the displayed powers of two. All 21,060 pairwise gcds had prime support in \(\{2,3\}\). The all-height conclusion uses the factorizations and elliptic-curve results above. Bauer–Bennett give the known pair, Luca–Walsh study the Pell indices, and Tengely handles a bounded gap between starts. I found no assertion of the thirteen-prime conclusion in these sources. Priority beyond the literature checked remains unverified. [Bauer–Bennett](https://personal.math.ubc.ca/~bennett/Erdos-Graham.pdf) · [Luca–Walsh](https://hrcak.srce.hr/file/27924) · [Tengely](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf)

## A Jacobi test at divisors of an unknown index

Suppose \(t\ge3\) is odd, \(r>1\) is odd and \(4T_r(t)+5\) is a square. For every positive \(k\) such that \(r\equiv2k\pm1\pmod{4k}\), the Jacobi symbol satisfies
\[
                 \left(\frac{4t-5}{4^k+1}\right)\in\{0,1\}.
\]
Indeed \(T_{i+2k}(t)+T_i(t)=2T_k(t)T_{i+k}(t)\), with \(T_{-i}=T_i\). Modulo the positive odd integer \(D=T_k(t)\) the proposed square is therefore congruent to \(5-4t\). Set \(M=4t-5\equiv7\pmod8\). Quadratic reciprocity gives \(({-M}/D)=(D/M)\), including when the symbol vanishes. Modulo \(M\) one has \(t\equiv5/4\) and \(T_k(5/4)=(4^k+1)/2^{k+1}\). Since \((2/M)=1\) and \(4^k+1\equiv1\pmod4\), another use of reciprocity gives \((D/M)=(M/(4^k+1))\), as asserted.

For example, \(r\equiv7,9\pmod{16}\) allows \(k=4\) and gives a test modulo 257. On the branch \(t=V_j\), \(j\equiv5\pmod{64}\) gives \(t\equiv1189\equiv161\pmod{257}\). Here \(4t-5\equiv125\pmod{257}\) and \((125/257)=(5/257)=-1\). Thus these two classes of \(r\) are impossible for every such \(j\). The periodicity follows by three doublings from \(U_8=665857\equiv-30\pmod{257}\): equivalently, direct powering gives \((U_{32},V_{32})\equiv(-1,0)\) and \((U_{64},V_{64})\equiv(1,0)\). Each fixed test leaves other congruence classes admissible.

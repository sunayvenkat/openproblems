# Conditional uniqueness for two disjoint four-term blocks

**Theorem.** Assume Baker's explicit \(abc\) conjecture. For positive integers \(n,m\) with \(n+4\le m\), the product
\[
 B(n)B(m),\qquad B(x)=x(x+1)(x+2)(x+3),
\]
is a square exactly when \((n,m)=(33,1680)\). It suffices to assume Baker's inequality on the single family of coprime triples in (1) below. [Laishram and Shorey, Conjecture 1.2](https://arxiv.org/pdf/1112.2461#page=1)

### Two unconditional inputs

Write \(H(x)=x^2+3x+1\), so \(B(x)=H(x)^2-1\). A square product gives a common squarefree part \(d>1\) and positive indices for which \(H(n)\) and \(H(m)\) are the first coordinates in the Pell sequence for \(d\). Let \(t\ge2\) be its fundamental first coordinate and \(i\) the index at \(m\). The first coordinates \(T_i(t)\) strictly increase, so \(i\) is always the larger index.

* If the two indices are 1 and 2, the complete integral points on \(Y^2=X^3+X^2-25X+119\) give precisely \((33,1680)\). Indices divisible by 3, 4 or 5 are impossible at every base \(t\ge2\). Consequently every second pair has \(i\ge7\). [Doubling calculation and Pell reduction](../../meta/erdosgpt/reports/Four%20term%20square%20products.md) · [Small-index proofs](indices.md) · [Integral points on the doubling curve](https://www.lmfdb.org/EllipticCurve/Q/384h2/)
* Every pair has an even-index block. Its start is \(b_j=(\beta^j+\beta^{-j}-6)/4\), where \(\beta=3+\sqrt8\). The unrestricted-partner sieve leaves only the known pair at \(2\le j\le J=10^{10}\). Thus a second pair has \(m\ge b_j>b_J>9\beta^J/40\), including when the even-index block comes first. In particular \(\log m>10^{10}\), since \(\log\beta>3/2\). [Opposite parity proof](odd-pairs.md) · [Sieve, range and exact reproduction instructions](mixed-search.md)

### A coprime triple and its radical

At the larger start form the identity
\[
 A_0+B_0=C_0,\qquad
 A_0=m^3(m+2),\quad B_0=(2m+3)^3,\quad C_0=(m+1)(m+3)^3.                 \tag{1}
\]
Let \(g=\gcd(A_0,B_0)\). The factor \(m+2\) is coprime to \(2m+3\), and \(\gcd(m,2m+3)=\gcd(m,3)\), so \(g=\gcd(m,3)^3\). The three positive integers \(a=A_0/g,\ b=B_0/g,\ c=C_0/g\) are pairwise coprime and \(c>m^4/27\). Write \(N=\operatorname{rad}(abc)\), the product of its distinct prime divisors. Then \(N\le(2m+3)\operatorname{rad}(B(m))\).

Write \(B(m)=dz^2\). Every prime dividing \(B(m)\) divides \(dz\), giving \(\operatorname{rad}(B(m))\le dz=\sqrt{dB(m)}\). The Pell equation implies \(d\le t^2-1\). Also \(\sqrt{B(m)}<H(m)<(m+2)^2\), and \(t^i\le T_i(t)=H(m)\). The power bound follows, for example, by convexity applied to \((\alpha^i+\alpha^{-i})/2\) with \((\alpha+\alpha^{-1})/2=t\). For \(m\ge3\) and any \(2\le s\le i\) we obtain
\[
       N \ \le\ 24\,m^{3+2/s}=:X_s.                                      \tag{2}
\]
Indeed \(2m+3\le3m,\ m+2\le2m,\ t<(2m)^{2/i}\le2m^{2/s}\).

### A bound for Baker's right-hand side

For \(X\ge N\) with \(L=\log X\ge3\cdot10^{10}\), let \(w=\omega(N)\). The product of \(w\) distinct primes is at least \(w!\). If \(w>L/20\), then \(w>1.5\cdot10^9>e^{21}\), so \(\log(w!)\ge w(\log w-1)>20w>L\), contradicting \(w!\le X\). Thus \(w\le L/20\). Since \(u(1+\log(L/u))\) increases on \(0<u\le L\), we have
\[
 \log\frac{(\log N)^w}{w!}
 \ \le\ w(1+\log(L/w))
 \ \le\ \frac{1+\log20}{20}L
 \ <\ \frac L5.
\]
With \(\mathcal B=(6/5)N(\log N)^w/w!\), the quantity in Baker's conjecture, this proves \(\mathcal B<(6/5)X^{6/5}\). The cutoff concerns \(X\), so this inequality also covers triples with small actual radical.

For a hypothetical second pair, apply the bound to \(X=X_7\) in (2). Then
\[
 \frac{c}{\mathcal B}>
   \frac{5}{162\cdot24^{6/5}}\,m^{4-(3+2/7)6/5}
   >\frac{m^{2/35}}{2000}>1 .
\]
This contradicts Baker's \(c<\mathcal B\). Conversely the positive example has \(\sqrt{B(33)B(1680)}=3\,361\,826\,160\). This proves the theorem.

### Size of a counterexample and scope

There is a stronger unconditional implication if one uses the full index exclusions. The index \(i\) in any second pair is then at least 37. Taking \(s=37\) above gives
\[
 \frac{c}{\mathcal B}>\frac{m^{62/185}}{2000}>m^{1/3}.
\]
The last inequality follows from \(62/185-1/3=1/555\) and \(\log m>10^{10}\). Also \(c>N^{13/10}\), by (2), \(c>m^4/27\), and \(4-(3+2/37)(13/10)=11/370>0\). Thus one additional four-term pair, even in an exceptional Pell field, would individually violate Baker's explicit inequality by the stated factor. [Prime-index exclusions](prime-indices.md)

**A shorter independent range check.** The same classification follows using just the first 50,000 even-block parameters if the index exclusions through 31 are used. Of the 24,999 odd indices from 3 to 49,999, the modular periods 720, 2520 and 7920 leave 194, 7 and 1, respectively. The sole survivor is 5. The argument for every later parameter needs only \(\log m>74{,}998\), which follows from \(m>b_{50000}>9\beta^{50000}/40\). Thus \(L=\log X_{37}>220{,}000\).

The product of the first 20,000 primes has bit length 323,520, so its geometric mean exceeds \(2^{16}>e^{11}\). The geometric mean of the first \(w\) primes is nondecreasing in \(w\). If \(w\ge20{,}000\), then \(e^{11w}<N\le X_{37}\). For \(w<20{,}000\), already \(11w<L\). Repeating the factorial argument with \(w\le L/11\) gives \(\mathcal B<(6/5)X_{37}^{72/55}\), using \(\log11<12/5\). Now \(4-(3+2/37)(72/55)=4/2035\), and \(m^{4/2035}>5000>(162/5)24^{72/55}\). This contradicts Baker's inequality independently of the ten-billion-parameter run. [Exact primorial, constants and three modular passes](explicit-abc.py)

### Every even marked index under explicit abc

**Corollary.** Under Baker's explicit conjecture, every positive four-term block occurring at an even Pell index occurs at index exactly two, whether or not it has a partner. Equivalently, each balancing number \(V_j=(\beta^j-\beta^{-j})/(2\sqrt8)\), \(j\ge2\), is the fundamental positive integral Pell trace for the squarefree part of \(V_j^2-1\).

Indeed \(H(b_j)=2V_j^2-1\). If \(V_j\) is imprimitive it has the form \(T_p(c_0)\) with \(c_0\ge2\) integral and \(p\) prime. The square equation \(4T_{2p}(c_0)+5=(2b_j+3)^2\) and the prime-index exclusions force \(p\ge37\). Thus the actual fundamental index of \(b_j\) is at least 74. Conversely every even-indexed block arises in this way, by the complete positive solutions of \(U^2-8V^2=1\). [Pell setup](indices.md) · [Verified individual prime exclusions](prime-indices.md)

For \(j>25{,}000\) put \(m=b_j\). The estimate \(b_j>9\beta^j/40\) and \(\log\beta>7/4\) give \(\log m>43{,}748\) and \(L=\log X_{74}>126{,}000\). The product of the first 12,000 primes has bit length 184,260, so its geometric mean is greater than \(2^{61/4}>e^{21/2}\). As in the preceding range check, \(w\le 2L/21\). Since \(\log(21/2)<59/25\), this gives \(\mathcal B<(6/5)X_{74}^{33/25}\). The height exponent has gap \(4-(3+2/74)(33/25)=4/925\). Already \(m^{4/925}>5000>(162/5)24^{33/25}\), so (1) would violate Baker's conjecture. The reasoning used only the single even mark. [Exact constants](explicit-abc.py)

For \(2\le j\le25{,}000\) the following finite check is unconditional. If \(V_j=T_p(c_0)\), then \(3^p<2T_p(c_0)<2\cdot6^j<3^{2j}\), since \(c_0+\sqrt{c_0^2-1}>3\). Thus \(p<2j\). First take \(2\le c_0<256\) and compare all relevant Chebyshev traces with all \(V_j\) modulo \(2^{61}-1\). No match occurs. For \(c_0\ge256\), the inequalities \(2^{8p}\le T_p(c_0)=V_j<2^{3j}\) require \(8p<3j\). For each surviving prime exponent \(p\), use primes \(q=2kp+\epsilon\), \(\epsilon=\pm1\). At a nondegenerate trace \(v=V_j\bmod q\) with \((\frac{v^2-1}{q})=\epsilon\), the corresponding eigenvalue is in the split or norm-one torus of order \(q-\epsilon\). Its \(p\)-th root would be in that same torus, since its trace comes from \(c_0\) and its \(p\)-th power is nondegenerate. Thus \(T_{2k}(v)=1\bmod q\). Keep both degenerate traces and all traces in the other torus. Intersecting these necessary conditions eliminates every \(j\) in range for every eligible \(p\). [Finite verification](balancing-primes.py)

The finite check tests 254 small bases at 5,122 eligible prime exponents. On the large-base range there are 1,148 exponents, and at most 26 test primes suffice for each. The largest modulus is 1,568,969. Four small-prime checks compare the torus criterion against evaluation at every residue in the field.

### Comparison with prior work

Bauer and Bennett give the positive example and credit an unpublished argument of P. G. Walsh for evidence of finiteness under \(abc\). Tengely proves the exact classification for gaps up to \(10^6\). Luca and Walsh formulate the stronger conjecture about all individual Pell indices and prove at most one even mark per field. The two conditional results here give the exact cardinality for pairs and determine which even index can occur for a single block. Ordinary \(abc\) has an unspecified constant, and the ordinary-\(abc\) argument yields finiteness. The search of these papers and their indexed follow-up literature did not locate the conditional exact classification. Priority and unconditional uniqueness remain open. [Bauer and Bennett, §§4–5](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4) · [Tengely, Theorems 1–2](https://shrek.unideb.hu/~tengely/ErdosGraham-I.pdf#page=2) · [Luca and Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2) · [Ordinary-\(abc\) proof](mixed-index-laws.md)

# Balancing numbers that are values of \(T_{37}\)

Let \(T_m\) be the Chebyshev polynomial of the first kind, normalized by \(T_m((u+u^{-1})/2)=(u^m+u^{-m})/2\). Define the integers \(U_j,V_j\) for all \(j\in\mathbb Z\) by
\[
 (3+\sqrt8)^j=U_j+V_j\sqrt8 .
\]

**Theorem 1.** The integer solutions of \(V_j=T_{37}(z)\) are
\[
                       (j,z)=(-1,-1),(0,0),(1,1).
\]
Consequently, if \(t\ge2\), \(h\ge1\) and \(4T_{2h}(t)+5\) is a square, then \(37\nmid h\). This holds for an individual block. In fact the square is \(1+8T_h(t)^2\), so \(T_h(t)=V_j>1\) for some \(j>0\), by the positive solutions of \(u^2-8v^2=1\). If \(37\mid h\), composition gives \(V_j=T_{37}(T_{h/37}(t))\), contradicting the classification. The Pell reduction for four consecutive positive integers uses \(H(n)=n^2+3n+1\), \(n(n+1)(n+2)(n+3)=H(n)^2-1\) and \(4H(n)+5=(2n+3)^2\). [Luca and Walsh, §2](https://hrcak.srce.hr/file/27924#page=2)

**Theorem 2.** For every odd integer \(m\ge37\), a solution \(V_j=T_m(z)\) with \(j\ge1,\ z\ge2\) satisfies
\[
                         \log(2j)<42m\log(2m).
\]
For \(m=37\) we obtain \(\log j<4960\). Here and below logarithms are natural. The proof bounds the index by comparing two algebraic units and incorporates the special leading coefficient of \(T_m\).

## The number field and its discriminant

Write \(v=T_m(z)\), \(t'=2z^2-1\), and \(\beta=3+\sqrt8\). The identity \(T_m(t')=2v^2-1\) gives \(4T_m(t')+5=U_j^2\). Put
\[
 \theta=2^{1/m},\qquad K=\mathbb Q(\theta),\qquad
 \gamma=2(\theta+\theta^{-1}),\qquad L=K(\sqrt{4t'+\gamma}).
\]
Take the positive radicals at the distinguished real embedding. The polynomial \(X^m-2\) is Eisenstein at 2 and has one real root. The monic polynomial with roots the negatives of the \(m\) conjugates of \(\gamma\) is \(2^{m-1}(4T_m(W/4)+5)\), by the defining trace identity. In particular \(N_{K/\mathbb Q}(4t'+\gamma)=2^{m-1}U_j^2\) is a square.

Here is the discriminant estimate used below. The polynomial discriminant bounds \(|D_K|\le2^{m-1}m^m\). Outside primes dividing \(6m\), the splitting field of \(X^m-2\) is unramified and the conjugates of \(\gamma\) are pairwise distinct in every residue field of that splitting field. Indeed, with \(\zeta\) a primitive \(m\)-th root of unity, two conjugates differ by
\[
 2\theta(\zeta^i-\zeta^k)(1-\theta^{-2}\zeta^{-i-k}).
\]
The vanishing of the last factor implies \(4=1\) after taking \(m\)-th powers. At such an unramified prime, at most one conjugate in the product giving the square norm can have positive valuation. Its valuation must be even. Consequently \(L/K\) is unramified there. At an odd prime of \(K\) dividing \(3m\), the relative discriminant of this quadratic extension has exponent at most one. At a dyadic prime \(\mathfrak p\), choose a local representative of the square class of valuation zero or one. The discriminant of the corresponding quadratic order bounds the field discriminant exponent by \(2v_{\mathfrak p}(2)+1\). Together the odd part of the relative discriminant has norm at most \((3m)^m\) and the even part has norm at most \(2^{3m}\). The tower formula now gives \(\operatorname{rd}(L)\le\sqrt{96m^3}\), also when \(L=K\). Here \(\operatorname{rd}(E)=|D_E|^{1/[E:\mathbb Q]}\). [Discriminant and ramification formulas, Lemmas 3.5–3.7](https://arxiv.org/pdf/2310.09704#page=8)

Use the additional identity
\[
 4t'+\gamma=\theta^{m-1}\bigl(4\theta z^2+(\theta-1)^2\bigr).
\]
Write \(b=\sqrt{4\theta z^2+(\theta-1)^2}\) and \(F=L(\sqrt2)=K(b,\sqrt\theta)\), since \(\sqrt\theta=\sqrt2/\theta^{(m-1)/2}\). Its degree \(d\) is at most \(4m\). Its number of real places is at most four, as each restricts to the one real place of \(K\). Its unit rank \(\rho\) therefore satisfies \((m-1)/2\le\rho\le2m+1\). The lower bound follows already from the units of \(K\). The root discriminant inequality for composita gives
\[
                         \operatorname{rd}(F)\le\sqrt{768m^3}.
\]
[Compositum discriminant, Lemma 3.6(ii)](https://arxiv.org/pdf/2310.09704#page=9)

## Two units close at the real place

The algebraic integer \(w=b+2\sqrt\theta\,z\) is a unit because \(w(b-2\sqrt\theta\,z)=(\theta-1)^2\) and \(N_{K/\mathbb Q}(\theta-1)=1\). Thus \(\varepsilon=\beta^jw^{-m}\) is a unit of \(F\). Put \(\delta=2^{m-1}\). The absolute norm of \(\delta\varepsilon\) is \(\delta^d>1\), so the following approximation is nonzero.

Set \(D=z+\sqrt{z^2-1}\) and \(\kappa=(\theta-1)^2/(4\theta)<1\). Substituting \(v=(D^m+D^{-m})/2\) and \(\beta^j=\sqrt8\,v+\sqrt{8v^2+1}\) gives the exact identity
\[
 \delta\varepsilon=
 \left(\frac{1+\sqrt{1-z^{-2}}}{1+\sqrt{1+\kappa z^{-2}}}\right)^m
 (1+D^{-2m})\,\frac{1+\sqrt{1+1/(8v^2)}}2 .
\]
To bound the first logarithm, put \(u=z^{-2}\le1/4\). Its absolute value per factor is at most \(-\log(1-u/2)+\log(1+u/4)\le u/(2-u)+u/4<u\). The other two logarithms are nonnegative and at most \(D^{-2m}\) and \(1/(32v^2)\), respectively. Since \(D,v\ge z\),
\[
 |\log(\delta\varepsilon)|\le 3m/z^2,\qquad
 |1-\delta\varepsilon|\le6m/z^2\quad(z^2\ge6m).
 \tag{1}
\]

Use absolute logarithmic Weil height \(\mathrm h\). Under every embedding, \(|b|\le\sqrt{8z^2+9}<4z\) and \(|2\sqrt\theta\,z|<3z\), so \(\mathrm h(w)\le\log(7z)\). We have \(\mathrm h(\beta)=\tfrac12\log\beta<1\). From \(\beta^j\le1+2\sqrt8(2z)^m\) and \(\log\beta>1\) it follows that
\[
 j<m\log(2z)+3,\qquad
 \mathrm h(\varepsilon)\le4m\log(7z).
 \tag{2}
\]
With \(H=(m-1)\log 2=\mathrm h(\delta)>1\), these give \(2\mathrm h(\varepsilon)/H\le16\log(7z)\).

Choose fundamental units \(\varepsilon_1,\ldots,\varepsilon_\rho\) with \(\Theta=\prod_i\mathrm h(\varepsilon_i)\le(\rho!)^2 R_F\), by Győry's Lemma 2. At the chosen real place his corrected Proposition 5 gives
\[
 -\log|1-\delta\varepsilon|<
  c_{11}\frac{2}{\log2}\Theta H
  \log^*\!\left(\frac{2\mathrm h(\varepsilon)}H\right),
 \qquad \log^*x=\log\max(e,x).
 \tag{3}
\]
The printed sign was corrected by the author. The real absolute value has its ordinary normalization. For \(\rho\ge18\), the stated constant is bounded by \((16ed)^{4(\rho+1)}\). Indeed the prefactor of \((16ed)^{3\rho+5}\) is at most \(4d(\log d)^3\le4d^4<(16ed)^{\rho-1}\). The regulator satisfies \(R_F\le|D_F|^{1/2}(\log^*|D_F|)^{d-1}\). [Győry, Proposition 5 and Lemma 2](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=10) · [Author's corrigendum](https://publi.math.unideb.hu/paper/2418) · [Regulator bound, Lemma 3.1](https://arxiv.org/pdf/2310.09704#page=7)

For \(m=37\) use \(d\le148,\ \rho\le75\). The numerical bounds are
\[
 \log|D_F|<1300,\quad R_F<e^{1710},\quad
 (75!)^2<e^{505},\quad (16ed)^{304}<e^{2700},\quad 2H/\log2=72<e^5 .
\]
The attached checker verifies the exponential comparisons with rational arithmetic. Put \(X=\log z\). For \(z^2\ge6m\), (1)–(3) give
\[
 2X-\log(6m)< e^{4920}\log^*(16(X+\log7)).
\]
For \(X\ge10\) and \(2X>\log(6m)\), the ratio \((2X-\log(6m))/\log(16(X+2))\) is increasing by differentiation. At \(X=e^{4950}\) it already exceeds \(e^{4920}\), since the numerator exceeds \(X\) and \(\log(16(X+2))<4954<e^{30}\). Hence \(X<e^{4950}\), also when \(z^2<6m\). Inequality (2) gives \(\log j<4960\).

For general \(m\ge37\), set \(\lambda=\log(2m)>4\). We have \(\log |D_F|<10m\lambda\) and \(\log(10m\lambda)\le2\lambda\). Consequently \(\log R_F<13m\lambda\). Also \(2\log(\rho!)<5m\lambda\) and
\[
 4(\rho+1)\log(16ed)
 \le(8m+8)(\lambda+\log96)<19m\lambda.
\]
As \(2H/\log2=2(m-1)\), the coefficient multiplying \(\log^*(2\mathrm h(\varepsilon)/H)\) in (3) is less than \(e^{38m\lambda}\). At \(X=e^{40m\lambda}\) the numerator \(2X-\log(6m)>X\) and \(\log(16(X+2))<40m\lambda+4<e^{2m\lambda}\). The same monotonicity proves \(X<e^{40m\lambda}\), covering also \(z^2<6m\). Inequality (2) gives Theorem 2.

## The finite congruence certificate

For an odd prime \(\ell\ne37\) and \(v\not\equiv\pm1\bmod\ell\), let \(\chi\) be the Legendre symbol of \(v^2-1\) and \(G=\ell-\chi\). Then \(v\) is a \(T_{37}\)-value modulo \(\ell\) exactly when either \(37\nmid G\) or \(T_{G/37}(v)=1\). To see this, let \(\eta,\eta^{-1}\) be the roots of \(Z^2-2vZ+1\). They lie in the cyclic group of order \(G\), which is \(\mathbb F_\ell^\times\) in the split case and the norm-one group in \(\mathbb F_{\ell^2}^\times\) otherwise. A preimage corresponds to a 37th root in this group. The two groups intersect only in \(\{\pm1\}\), so a preimage in the other group is impossible for a regular value. In a cyclic group the criterion is exactly the one above. Both exceptional values are attained at themselves.

Let \(B=46620\). The 19 seed primes in the first row of the checker have Pell period dividing \(2B\). Testing the full period retains precisely the indices \(j\equiv0,1,-1\bmod B\). Subsequent rows test \(2Bq\) for \(q=3,5,11,13,17,19,23,29,31,41,43,47\), using the already proved condition modulo \(B\). Each row gives the same three residues modulo \(Bq\). The choices of residue agree across the rows because they agree modulo \(B>2\). There are 84 seed tests in total, and their combined modulus is \(M_0=55340080432964226900\).

Suppose \(j\equiv0,\pm1\bmod M\) with \(M_0\mid M\). By oddness of \(V_j\) in \(j\) and of \(T_{37}\) in its argument, we may replace \(j\) by \(n=j\) or \(-j\) so that \(n\equiv e\bmod M,\ e\in\{0,1\}\). To adjoin a factor \(q\), a row supplies \(A=q^{v_q(M)}\) and cofactors \(k\mid M_0,\ q\nmid k\), such that \(\ell=1+kAq\) is prime, \(\ell\equiv7\bmod8\) and \(\ell\equiv1\bmod37\). Put \(s=\sqrt8\bmod\ell,\ \alpha=3+s,\ g=\alpha^{kA}\). Then \(g^q=1\). The digit \(d_0=(n-e)/A\bmod q\) determines
\[
 W=\alpha^e(g^{\,k^{-1}\bmod q})^{d_0},\qquad V_n=(W-W^{-1})/(2s)\pmod\ell.
\]
Indeed \(kA\mid n-e\). If \(V_n^2-1\) is a nonzero square modulo \(\ell\), the condition just proved requires \((V_n+\sqrt{V_n^2-1})^{(\ell-1)/37}=1\). The choice of square root gives the same test. For each \(e=0,1\) and each \(1\le d_0<q\), some recorded prime violates the condition. Therefore \(Mq\mid n-e\), preserving the original residue choice.

The certificate contains **1,213 lifts and 9,271 distinct auxiliary primes**. Its final modulus \(M\) has **8,004 binary digits**. The integer verifier proves the primality of every auxiliary modulus using the full factorization of \(\ell-1\). For each prime divisor \(p\mid\ell-1\), it finds an integer \(a\) with \(a^{\ell-1}=1\bmod\ell\) and \(\gcd(a^{(\ell-1)/p}-1,\ell)=1\). For any prime divisor of \(\ell\), the multiplicative group modulo that divisor must therefore have order divisible by every full prime power dividing \(\ell-1\). This forces that divisor to be \(\ell\). [Certificate](balancing-degree37.jsonl.gz) · [Integer verifier and seed primes](balancing-degree37.py)

An independent PARI/GP audit enumerates the entire \(T_{37}\)-image at each seed prime using the Chebyshev polynomial. For each lift it tests the actual indices \(e+Mi\), proves primality with PARI, and tests the order of the companion matrix of \(Z^2-2V_nZ+1\). It recovers all three counts. Since \(M-1>2^{8000}-1>e^{4960}\), only the nonnegative indices 0 and 1 survive the height bound. The cases \(z=0,\pm1\) follow directly from \(T_{37}(0)=0,\ T_{37}(\pm1)=\pm1\) and the strict growth of \(V_j,T_{37}(z)\) on the relevant positive integers. Negating both entries gives the remaining solution. [Independent matrix audit](balancing-degree37-audit.gp)

For reproduction, run the integer verifier with Python 3 without its optimization flag. The PARI/GP audit takes two files of integer vectors. From the directory containing the verifier, the following Python lines write the two inputs to a temporary directory and print its path.

```python
import gzip, json, runpy, tempfile
from pathlib import Path
out = Path(tempfile.mkdtemp())
rows = runpy.run_path('balancing-degree37.py')['seed_tests']
(out / 'seeds').write_text(''.join(json.dumps([q, primes]) + '\n' for q, primes in rows.items()), encoding='ascii')
(out / 'lifts').write_bytes(gzip.decompress(Path('balancing-degree37.jsonl.gz').read_bytes()))
print(out.as_posix())
```

Read `balancing-degree37-audit.gp` in PARI/GP and call `balancing37audit` with the full paths of `seeds` and `lifts`, in that order. As a failure check, removing all the witnesses from the first lift made both implementations reject it at \(q=3\).

## Implications and prior work

Hilgart and Ziegler bound the inner Pell exponent of a solution for fixed outer coefficient. Combining their method with integral-point bounds already makes the exceptional even half-indices \(h>1\) effectively finite. For each prime \(p\mid h\), write \(z=T_{h/p}(t)\). Theorem 2 bounds the outer index \(j\) in terms of this individual prime. The previous exclusions through 31 and the bound \(h<2.7\cdot10^{13}\) now imply that every \(h>1\) has least prime divisor at least 41 and \(\log(2j)<3.7\cdot10^{16}\). [Hilgart and Ziegler](https://arxiv.org/abs/2406.06191) · [Previous prime-divisor exclusions and their scope](class37-local.md) · [Half-index bound](common-pell-exponents.md) · [Earlier effective finiteness proof](evenindex.md)

Luca and Walsh conjectured that the indices of an individual four-term block are always 1 or 2. Their published multiplicity bounds allow the possibility of a larger even index. Literature searches on polynomial values of balancing numbers, Chebyshev values in binary recurrences, and simultaneous Pell equations did not locate an earlier exact solution of \(V_j=T_{37}(z)\). This is a limited novelty check. The congruence-and-height method has precedents for perfect powers in binary sequences. The earlier result on simultaneous indices \(2h,37h\) remains distinct. For example an odd index divisible by 37 with an arbitrary cofactor and an even half-index coprime to 37 is still possible under the present theorem. [Luca and Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2) · [Bugeaud, Mignotte and Siksek](https://annals.math.princeton.edu/2006/163-3/p05) · [Earlier exact-ratio theorem](pell37-lifting.md)

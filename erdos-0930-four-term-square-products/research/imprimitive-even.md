# Can a balancing number be a nonfundamental Pell trace?

## Which prime exponents can occur at a specified base?

### Takeaway

Define \(X_j+\sqrt8 V_j=(3+\sqrt8)^j\). Suppose \(V_j=T_{p^e}(t)\) with \(t\ge2\), an odd prime \(p\), and \(e\ge1\). Either \(p\mid t\), or there is an ordered factorization \(t=ab\), with \(\gcd(a,b)=1\) and \(a\) odd, such that the **nonzero** integer
\[
                     a^2-2b^2-(-1)^t
\tag{1}
\]
is divisible by \(8p\). If \(t\) is odd it is divisible by \(16p\). Thus at prime exponent every base comes with an explicit finite list of possible primes, obtained by factoring integers of absolute value at most \(2t^2+1\). [Luca–Walsh, even-index uniqueness](https://hrcak.srce.hr/file/27924#page=3)

### Cited findings

- The identity \(T_m((\lambda+\lambda^{-1})/2)=(\lambda^m+\lambda^{-m})/2\) applies in odd characteristic. Its counterpart for normalized Dickson polynomials and their permutation properties over finite fields is recorded by Bluher. [Bluher, §2](https://arxiv.org/abs/1707.06877)
- Luca and Walsh allow at most one positive four-term block at even index per square class. Hilgart and Ziegler's Theorem 1.3 independently rules out two positive solutions of \(x^2-(t^2-1)y^2=1,\ z^2-8x^2=1\) whenever \(t^2-1\ge8\). [Luca and Walsh, p. 283](https://hrcak.srce.hr/file/27924#page=3) · [Hilgart and Ziegler, Theorem 1.3](https://arxiv.org/pdf/2406.06191#page=2)

### Inferences

Write \(m=p^e\) and \(C=T_m(t)/t\), an odd integer. For odd \(m\), the integral polynomial \(T_m(Z)/Z\) has constant term \((-1)^{(m-1)/2}m\), by \(T_m'(0)=m\sin(m\pi/2)\), and equals 1 modulo 2. Hence \(\gcd(C,t)=1\) if \(p\nmid t\). Also \(T_m(t)\equiv t\bmod p\) by iterating \(T_p(Z)\equiv Z^p\bmod p\), so \(p\nmid C\).

For any prime \(q\mid C\), take an eigenvalue \(\lambda\) with \(\lambda+\lambda^{-1}=2t\bmod q\). Since \(\lambda^{2m}=-1\) and \(m\) is odd, its order is \(4p^k\) with \(0\le k\le e\). Order 4 would force \(q\mid t\), which was excluded. The Frobenius acts as identity or inversion on \(\lambda\). Thus \(q\equiv\pm1\bmod 4p\).

Write \((1+\sqrt2)^j=A+B\sqrt2\). Squaring gives \(V_j=AB\), and \(A^2-2B^2=(-1)^j\) implies \(\gcd(A,B)=1\) and \(A\) odd. The recurrence of \(V_j\) gives \(j\equiv V_j\equiv t\bmod2\). Set \(a=\gcd(A,t)\), \(b=\gcd(B,t)\), so \(ab=t\). All primes in \(A/a\) and \(B/b\) are \(\pm1\bmod4p\). Their squares are \(1\bmod8p\), proving the congruence in (1). If \(t\) is odd, then \(A^2-2B^2=-1\), so every prime \(q\mid A/a\) has \((2/q)=1\). Combined with \(q\equiv\pm1\bmod4p\), this gives \(q\equiv\pm1\bmod8p\), with matching signs modulo 8 and \(p\). Consequently \(A^2-a^2\equiv0\bmod16p\); likewise \(2(B^2-b^2)\equiv0\bmod16p\). For example, when \(t\) is an odd prime power, the two possible unitary divisors force \(p\mid t(t^2-1)\).

If (1) vanished, \(a+b\sqrt2=(1+\sqrt2)^s\) for some \(s\ge1\), since \(1+\sqrt2\) generates the positive units greater than one of \(\mathbb Z[\sqrt2]\). Therefore \(t=ab=V_s\). Both \(t\) and \(T_m(t)>t\) would be balancing numbers. The traces \(T_2(t)\) and \(T_{2m}(t)\) then give two distinct positive four-term blocks of even index in the same square class, contradicting Luca–Walsh. Indeed \(4T_2(V_s)+5=8V_s^2+1=X_s^2\) with \(s\ge2\) because \(t\ge2\). This reasoning also excludes **all** \(t=T_k(V_s)\), \(k\ge1,\ s\ge2\), as bases of a further balancing number \(T_h(t)\) with \(kh>1\).

**Lifting the rank of apparition.** Suppose \(p\ge5\). Write \(z_p=\min\{n>0:p\mid V_n\}\) and \(w_p=v_p(V_{z_p})\). The eigenvalues of \(\beta=3+\sqrt8\) imply \(z_p\mid p-(2/p)\), \(p\nmid z_p\), and \(p\mid V_n\) exactly when \(z_p\mid n\). In the latter case,
\[
                    v_p(V_n)=w_p+v_p(n).
\tag{2}
\]
Indeed, expand \((X_i+\sqrt8 V_i)^k\) at a \(p\)-divisible \(V_i\). If \(p\nmid k\), its \(\sqrt8\)-coefficient divided by \(V_i\) is a unit modulo \(p\). If \(k=p\), the leading term \(pX_i^{p-1}V_i\) has valuation \(1+v_p(V_i)\), and every other odd binomial term has strictly larger valuation. Iteration proves (2).

If \(p\mid t^2-1\), let \(a_p=v_p(t^2-1)\) and \(h=p^e\). Chebyshev gives \(V_j^2-1=(t^2-1)U_{h-1}(t)^2\). The binomial expansion of \(U_{p-1}(t)\) has leading term \(pt^{p-1}\) and all other terms are divisible by \(p^2\), including the last \((t^2-1)^{(p-1)/2}\). Iterating gives \(v_p(U_{h-1}(t))=e\). Cassini's identity \(V_j^2-1=V_{j-1}V_{j+1}\), together with \(\gcd(V_{j-1},V_{j+1})\mid6\), now puts
\[
 z_p\,p^{\max(0,a_p+2e-w_p)}\mid j-1
                 \quad\hbox{or}\quad
 z_p\,p^{\max(0,a_p+2e-w_p)}\mid j+1 .
\tag{3}
\]
For the gcd statement, the recurrence \(V_{j+1}=6V_j-V_{j-1}\) gives \(\gcd(V_{j-1},V_{j+1})=\gcd(V_{j-1},6)\), since consecutive \(V_i\) are coprime. Because \(\beta^j<4(2t)^h\), (3) shows in particular that \(z_p p^e\ll\log(2t)\) when \(w_p=1\).

There is an unconditional exclusion for the diagonal family \(t=p^a,\ h=p^e\), \(a,e\ge1\), whenever \(a\ge w_p\). In fact \(v_p(T_{p^e}(t))=a+e\), by applying the constant-term expansion of \(T_p(t)/t\) repeatedly. Now \(j\ge z_p p^{a+e-w_p}\) by (2), while \(\beta^{z_p}>2\sqrt8\,p^{w_p}\). The upper bound \(\beta^j<4(2t)^h\) then forces
\[
 \bigl(\log(2\sqrt8)+w_p\log p\bigr)p^{a-w_p}
             <a\log p+\log2+p^{-e}\log4 .
\]
This is impossible since \(w_p p^{a-w_p}\ge a\) and \(\log(2\sqrt8)>\log2+(\log4)/5\). In particular all positive \(a,e\) are excluded when the explicitly computable valuation \(w_p\) equals 1. The identity \(\beta^j/\alpha^h<\sqrt8(1+(9/8)\alpha^{-2h})<4\), with \(\alpha=t+\sqrt{t^2-1}\), proves the upper bound used in both arguments. [Pell comparison](evenindex.md)

### Gaps

For \(m\) with two distinct prime divisors the prime factors of \(T_m(t)/t\) need not all be \(\pm1\) modulo the same \(4p\). Applying (1) at \(T_{h/p}(t)\) is valid, but that new base can grow with \(h\). The computation below deals directly with the original \(t\).

## How can a local test cover all composite as well as prime half-indices?

### Takeaway

The local order of the Chebyshev eigenvalue restricts \(t\) independently of the heights of \(h\) and \(j\). For the same parity as \(t\) it is enough to tabulate the fixed balancing sequence modulo the test prime. [Executable certificate](imprimitive-even.py)

### Cited findings

- Every \(V_j=T_h(t)\) gives the marked index \(2h\) by \(4T_{2h}(t)+5=X_j^2\). The cubic and quartic marked-index exclusions rule out \(3\mid 2h\) and \(4\mid 2h\), so \(\gcd(h,6)=1\). Both exclusions come from integral points on fixed elliptic curves. [Cubic and quartic integral points](indices.md) · [Cubic curve 216.a1](https://www.lmfdb.org/EllipticCurve/Q/216a1/) · [Quartic map to 768.f2, identified by its coefficients](https://www.lmfdb.org/EllipticCurve/Q/?jinv=-8000%2F81)
- The cyclic groups for finite-field Chebyshev traces have orders \(q-1\) and \(q+1\). Their generators are independently certified in the existing four-term-block code. [Finite-field generator verification](search_four_blocks.py)

### Inferences

At an odd test prime \(q\), choose a root \(\lambda\) of \(Z^2-2tZ+1\) in \(\mathbb F_{q^2}\). In the split or nonsplit group its order \(n\) divides \(q-1\) or \(q+1\), respectively. The trace at \(h\) is \((\lambda^h+\lambda^{-h})/2\). Its eigenvalue order \(d\) therefore divides \(n\) and the quotient \(n/d\) is coprime to 6. The code reconstructs traces as half sums and allows every such order. For each group it enumerates orders from the balancing numbers \(V_j\bmod q\) in that group with \(j\equiv t\bmod2\), keeping the initial trace \(t\bmod q\) when at least one such \(d\) is possible. The two sequences of even and odd \(j\) have recurrence \(v_{\nu+2}=34v_{\nu+1}-v_\nu\), with initial pairs \((0,6)\) and \((1,35)\). Exact modular periodicity lists all \(j\). Repeating independently for all primes only enlarges the possible global set.

For \(q\le31\), an independent direct recurrence test checks both output tables entry by entry, including the exceptional traces \(\pm1\). For the final interval the program enumerates all congruence survivors using the Chinese remainder theorem at a subset of primes. For an allowed residue \(r\bmod M\), further modular conditions on \(t=r+Mk\) become periodic conditions on \(k\). The program rotates and intersects exact bit masks to enumerate all remaining possible \(k\). Small-prime direct comparisons validate those masks. [Source](imprimitive-even.py)

### Gaps

Finite sets of primes always admit arithmetic progressions of compatible bases, including the progression of \(t=1\) modulo their product. This argument gives no absolute search bound.

## What finite range of original bases is now excluded?

### Takeaway

For every integer \(2\le t\le10^{12}\), the equation \(V_j=T_h(t)\) has no solutions with \(j\ge1\) and \(h>1\). Both indices are unrestricted. Over all bases, any exception has \(h<2\cdot10^{14}\) and \(\log\log t<10^{33}\). [Executable certificate](imprimitive-even.py) · [Weighted logarithm estimate](https://arxiv.org/html/2406.06191v1#S2)

### Cited findings

- The previous search proves that all \(V_j\) for \(2\le j\le5000\) are primitive traces, thereby bounding a different variable. [Earlier fixed-index certificate](search.md)
- Hilgart and Ziegler bound \(h\) for each individual intersection in terms of the fixed outer Pell coefficient. Their proof of (8) and the effective hyperelliptic theorem together give global effective finiteness of the exceptions. [Hilgart and Ziegler, p. 5](https://arxiv.org/pdf/2406.06191#page=5) · [Previous finiteness proof](evenindex.md)

### Inferences

The test primes through 997 leave 4,096 even and 22,183 odd bases up to \(10^{12}\). Extending to 4,663 for the even bases and to 8,297 for the odd bases leaves exactly eight and seven balancing bases, respectively. Together these are \(V_2,\ldots,V_{16}\), each excluded for \(h>1\) by the argument following (1). This computation involves no reduction from composite \(h\) to a base \(T_{h/p}(t)\) and no cutoff on either index. It uses only \(\gcd(h,6)=1\), so the higher-prime class-group computations play no part. [Exact output](imprimitive-even-output.txt)

**Explicit bound on every half-index.** Put \(\alpha=t+\sqrt{t^2-1}\), \(\beta=3+\sqrt8\). If \(\alpha\in\mathbb Q(\sqrt2)\), then \(\alpha=\beta^k\) for some \(k\ge1\). But \(V_m<X_m<V_{m+1}=X_m+3V_m\) at each \(m\ge1\), so \(T_h(t)=X_{kh}\) cannot be a balancing number. Otherwise \(\alpha,\beta,\sqrt8\) are multiplicatively independent and generate a degree-four field. Indeed conjugating \(\alpha\) while fixing \(\sqrt2\) first eliminates its exponent in any multiplicative relation. Taking absolute norms in \(\mathbb Q(\sqrt2)\) then eliminates the exponent of \(\sqrt8\), since \(\beta\) has norm one.

The exact identity for the two indices gives \(0<\Lambda=j\log\beta-h\log\alpha-\log\sqrt8<(9/8)\alpha^{-2h}\), as in the earlier proof. For \(h\ge2\), one has \(j\log\beta<(h+1)\log\alpha\) since \(\alpha\ge2+\sqrt3\). Use \(A_1=2\log\alpha,\ A_2=2\log\beta,\ A_3=4\log\sqrt8\). The weighted maximum in Hilgart–Ziegler's Theorem 2.1 is at most \(h+1\). Applying that theorem directly avoids its subsequent numerical simplification to \(h+0.52\), whose stated intermediate bound \(\log(c_1\sqrt b)/\log(2\sqrt b)<0.52\) fails at \(b=8\). In the theorem itself \(6e\log(6e)<46\) and, for \(D=4\),
\[
 256\log\beta\log\sqrt8\cdot
 \frac{45\cdot16^5}{4} e^4
  \bigl(26.25+\log(16\log(4e))\bigr)<10^{13}.
\]
Therefore \(2h<1+10^{13}\log(46(h+1))\). At \(h=2\cdot10^{14}\) the logarithm is below 37. The difference between the left and right sides increases for all larger \(h\). This proves the absolute exponent bound. [Hilgart–Ziegler, Theorem 2.1 and (7)–(8)](https://arxiv.org/html/2406.06191v1#S3) · [Direct upper bound for \(\Lambda\)](evenindex.md)

**Explicit bound on the remaining bases.** Choose any prime \(p\mid h\). Known even-half-index exclusion makes \(p\) odd, and \(v=T_{2h/p}(t)\) satisfies \(4T_p(v)+5=X_j^2\). Apply the three-root \(S\)-unit construction to this \(v\). Its number field has degree \(d\le8p(p-1)<4\cdot10^{29}\), and only \(2,3,p\) can ramify. The discriminant estimate in that construction gives \(\log|D_L|\le d(\log(6p)+3\log d)<10^{32}\). The number of places \(s\) is at most \(4d\), and \(\log P_S\le d\log p<1.4\cdot10^{31}\). Its regulator bound gives
\[
 \log\max(1,R_S)
 \le \tfrac12\log|D_L|+
 (d-1)\log\log^*|D_L|+3d\log(d\log p)
 <1.7\cdot10^{32}.
\]
Here \(\log\log^*|D_L|<74\), \(\log(d\log p)<74\), and \(\log(16ds)<143\). In Győry's Theorem A these inequalities give \(\log\max(2,h(x))<7\cdot10^{32}\) for the \(S\)-unit ratio \(x\) in that proof. For clarity, each algebraic integer \(g_i\) has all conjugates of absolute value at most 5; hence \(h(g_i)\le\log5\) and \(h(g_0-g_i)\le\log10\). The simple height estimates for \(b,z_0,W\) there give \(h(4v)\le4h(x)+30\). Thus \(\log\log t\le\log\log(4v)<10^{33}\). These bounds turn effective finiteness into an explicit finite region, still beyond present enumeration. [Three-root construction](mixed-diophantine.md) · [Győry, Theorem A and Lemma 1](https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf) · [Bérczes et al., Lemmas 3.1 and 3.5](https://arxiv.org/pdf/2310.09704#page=7)

### Gaps

An unconditional modular computation rules out each nonfundamental \(V_j\) for \(2\le j\le25{,}000\), allowing every original base and exponent. Baker's explicit \(abc\) conjecture rules out every higher parameter as well. Fixed-recurrence intersection results and the two-positive-solution theorem each allow one nonfundamental intersection in a given field. I found no unconditional classification of the full effective exception set. [Complete finite recurrence check](balancing-primes.py) · [Conditional proof for every even mark](explicit-abc.md) · [Alekseyev, recurrence intersections](https://arxiv.org/abs/1002.1679) · [Hilgart and Ziegler](https://doi.org/10.1016/j.jnt.2026.06.006)

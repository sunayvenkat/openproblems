# The common divisor of the two even-block exponents

Let \(\beta=3+\sqrt8\), \(\beta^j=U_j+V_j\sqrt8\), and \(T_h\) be the Chebyshev polynomial of the first kind. Suppose
\[
                    T_h(t)=V_j,\qquad t\ge2,\quad j,h\ge1                 \tag{1}
\]
with integral parameters. Every even block in the four-term square-product problem gives such an equation. There are three unconditional restrictions.

1. \(\gcd(j,h)<50{,}000\).
2. No prime \(q\ge5\) divides \(j,h\) and \(V_j^2-1\) simultaneously.
3. In particular, **if \(j=q^a\) for a prime \(q\ge5\) and \(a\ge1\), then \(q\nmid h\)**. This covers every power \(a\) and every base \(t\).

The first inequality comes from applying a two-logarithm bound after dividing both exponents by their common divisor. The second requires modular powering at 5,131 small primes. It also applies to mixed pairs whose balancing indices have several prime divisors. On the branch \(h=1\), coprimality holds automatically. [Even-block reduction](evenindex.md) · [Prime-power valuation laws](prime-balancing-indices.md) · [Finite verification](prime-index-checks.py)

## A two-logarithm bound independent of the base

Put \(\alpha=t+\sqrt{t^2-1}\). If \(\mathbb Q(\alpha)=\mathbb Q(\sqrt2)\), then \(\sqrt{t^2-1}=u\sqrt2\) for an integer \(u\), and the positive norm-one Pell unit \(\alpha\) equals \(\beta^k\) for some \(k\ge1\). This would give \(T_h(t)=U_{kh}\), which cannot equal any \(V_j\) because \(V_i<U_i<V_{i+1}=U_i+3V_i\) for all \(i\ge1\). We can therefore work in the real biquadratic field \(\mathbb Q(\alpha,\sqrt2)\).

The trace identity (1) gives
\[
0<\Lambda=j\log\beta-h\log\alpha-\log\sqrt8<\tfrac98\,\alpha^{-2h}.
\tag{2}
\]
Indeed \(\beta^j/\sqrt8=\alpha^h+\alpha^{-h}+\beta^{-j}/\sqrt8\), whence \(\beta^j>\sqrt8\,\alpha^h\). Divide by \(\alpha^h\) and use \(\log(1+x)<x\).

Set \(g=\gcd(j,h)\), \(A=j\log\beta/g\), \(B=h\log\alpha/g\), and
\[
                         \delta=\beta^{j/g}\alpha^{-h/g}.
\]
Then \(A>B>0\), \(\delta>1\), and \(\Lambda=g\log\delta-3\log\sqrt2\). The conjugation reversing \(\alpha\) while fixing \(\sqrt2\) proves that \(\delta,\sqrt2\) are multiplicatively independent. They generate the biquadratic field since adjoining \(\delta\) to \(\mathbb Q(\sqrt2)\) recovers \(\alpha^{h/g}\). The four logarithms of the real conjugates of the unit \(\delta\) are \(A-B,A+B,-A-B,-A+B\). Its absolute logarithmic Weil height is therefore exactly \(A/2\).

Use Laurent's theorem on two logarithms in the form of Hilgart and Ziegler, Theorem 2.2. In their notation take \(D=4\), \(\alpha_1=\sqrt2,\alpha_2=\delta\), \(b_1=3,b_2=g\), \(\log A_1=\log\sqrt2\), and \(\log A_2=A/2\). These choices bound the required heights, the divided logarithms, and \(1/D\). Indeed \(A\ge\log\beta\) and \(\log\delta=A-B<A\). For \(g\ge50{,}000\) the weighted coefficient
\[
 b'=\frac{3}{2A}+\frac{g}{4\log\sqrt2}<g .
\]
Thus the maximum in Laurent's theorem is at most \(\log g+0.38\), including the constant \(30/D=7.5\). Comparing its lower bound with (2) gives, with \(X=h\log\alpha\),
\[
 g<
 \frac{17.9\cdot4^4\log\sqrt2}{4}
 \frac{j\log\beta}{X-\tfrac12\log(9/8)}
              (\log g+0.38)^2 .
\]
Here \(X>50{,}000\) since \(\log(2+\sqrt3)>1\), and \(j\log\beta<X+2\) by (2). The coefficient including the ratio is less than 398, using \(\log\sqrt2<0.347\) and \(\log(9/8)<1\). But \(398(\log 50{,}000+0.38)^2<398(11.20)^2<50{,}000\), and \(x/(\log x+0.38)^2\) increases for \(x\ge50{,}000\). This contradiction proves the first assertion. [Laurent bound in Hilgart and Ziegler, Theorem 2.2](https://arxiv.org/html/2406.06191v1#S2)

## Removing common primes on the prime-power ray

Let \(q\ge5\) be a prime and set \(\epsilon=(2/q)\). Write \(z_q\) for the least positive \(z\) such that \(q\mid V_z\). In the quadratic ring modulo \(q\), \(z_q\) is the order of \(\beta^2\), since \(2\sqrt8\) is invertible. In particular, \(z_q\mid q-\epsilon\), and \(q\mid V_k\) exactly when \(z_q\mid k\). If \(q\nmid m\), then
\[
                  v_q(V_{mz_q})=v_q(V_{z_q})=w_q,
          \qquad w_q=v_q(V_{q-\epsilon}).                            \tag{3}
\]
For the first equality, expand \((U_z+V_z\sqrt8)^m\). After division by \(V_z\) its irrational coefficient is \(mU_z^{m-1}\bmod q\), a unit because \(U_z^2\equiv1\bmod q\). For the second use \(m=(q-\epsilon)/z_q\), prime to \(q\).

Assume \(q\mid j,h,V_j^2-1\). The identity \(V_{j-1}V_{j+1}=V_j^2-1\) follows by expanding the Pell powers. Just one factor on the left is divisible by \(q\), since otherwise \(z_q\mid 2\) while \(V_1=1,\ V_2=6\). As \(q\mid j\), neither \(j-1\) nor \(j+1\) is divisible by \(q\). Equation (3) now gives \(v_q(V_j^2-1)=w_q\).

On the other hand, \(V_j=T_q(c)\) for the positive integer \(c=T_{h/q}(t)\). In characteristic \(q\), the Laurent identity for \(T_q\) gives \(T_q(X)\equiv X^q\pmod q\). Thus \(c\equiv V_j\equiv E\bmod q\) for \(E=\pm1\). The integer polynomial identity
\[
        T_q(X)-1=(X-1)\big(S_{(q-1)/2}(X)+S_{(q-3)/2}(X)\big)^2
\]
uses the second-kind Chebyshev polynomials \(S_i\). It follows by substituting \(X=\cos u\) and using the half-angle identity. The bracket at 1 equals \(q\). Consequently \(q^3\mid T_q(c)-1\) if \(c\equiv1\bmod q\), and oddness of \(T_q\) gives \(q^3\mid T_q(c)+1\) if \(c\equiv-1\bmod q\). Thus \(w_q\ge3\).

The first part shows \(q<50{,}000\). Direct powering of \((3+\sqrt8)^{q-(2/q)}\bmod q^3\) at every prime \(5\le q<50{,}000\) gives valuation one except at \(13,31\), both of valuation two. The verifier also uses the integer Pell recurrence matrix, separately from powering the quadratic unit. This excludes the proposed common prime. Finally Frobenius gives \(V_{q^a}\equiv(2/q)^a\bmod q\), so \(q\mid V_{q^a}^2-1\) for every \(a\). The third assertion follows. [Reproducible arithmetic](prime-index-checks.py) · [Earlier Pell-quotient computations for the quadratic field of discriminant 8, §3](https://wwwuser.gwdguser.de/~jjahnel/Preprints/Fibams4.pdf#page=5)

For a four-term pair with \(j=q^a\), odd marked index \(r\), and odd block start \(o\), these conclusions also give \(v_q(B(o))=w_q+2v_q(r)\) for every half-index \(h\). To see why the sign at \(t\) is determined even when \(w_q\) is even, \(t\) divides \(T_h(t)=V_{q^a}\) as \(h\) is odd. Each prime factor of \(V_{q^a}\) is \(\pm1\bmod q\), by the order of \(\beta^2\) at that prime. Hence \(t\equiv\pm1\bmod q\), and \(T_h(t)\bmod q\) determines the sign. The valuation formula follows by the Chebyshev lifting calculation. [Full valuation and location of the divisible block term](prime-balancing-indices.md)

## Forbidden divisors beyond the direct range of the square search

Here \(j,h,r,t\) come from an actual proposed pair, so \(h,r\) are odd and \(3\nmid h\). Suppose \(\ell\) is an odd prime inert in \(\mathbb Q(\sqrt5)\) with \(\ell\mid V_j\). At \(\ell\) let \(\lambda+\lambda^{-1}=2t\). The relation \(T_h(t)=0\bmod\ell\) makes \(\lambda^h\) have order four. Its Frobenius action, fixing it or inverting it, determines the action on \(\lambda\) since \(\lambda^h\ne\lambda^{-h}\). Thus \(\lambda\) lies in a group of order \(G=\ell-(-1/\ell)\). If \(\gcd(h,G)=1\), then \(\lambda\) already has order four, \(t\equiv0\bmod\ell\), and \(4T_r(t)+5\equiv5\bmod\ell\) is a nonsquare. [Earlier inert-divisor argument](smooth-parameters.md)

In particular suppose \(q\ge50{,}000\) and \(\ell=8q+1\) are primes, \((5/\ell)=-1\), and \(V_q\equiv0\bmod\ell\). **Then \(q\) divides no balancing index of any pair.** Indeed \(q\mid j\) would give \(\ell\mid V_j\) and the common-divisor bound would give \(q\nmid h\). Since \(G=8q\) and \(h\) is odd, the preceding contradiction applies. Four explicit examples give an exclusion at prime indices exceeding \(10^{10}\) and at every multiple of each index.

| \(q\) | \(\ell\) | \(U_q\bmod\ell\) | \(V_q\bmod\ell\) |
|---:|---:|---:|---:|
| 10,000,000,319 | 80,000,002,553 | \(1\) | 0 |
| 10,000,000,589 | 80,000,004,713 | \(-1\) | 0 |
| 10,000,001,117 | 80,000,008,937 | \(1\) | 0 |
| 10,000,002,959 | 80,000,023,673 | \(1\) | 0 |

All eight integers are certified prime by direct trial division through their square roots. The check uses two recurrences modulo each \(\ell\). Infinitude of primes \(q\) meeting this particular linear condition is unnecessary for these exclusions. [Arithmetic checks](prime-index-checks.py)

There are also forbidden divisors whose *least* prime factor is arbitrarily large. Given \(Z\ge50{,}000\), take a prime \(\ell\equiv7\bmod16,\ \ell\equiv2\bmod9\) and \(\ell\equiv2\bmod s\) for every prime \(5\le s\le Z\). These conditions define a reduced progression, so Dirichlet's theorem supplies infinitely many choices. Set \(a=(\ell-1)/2,\ b=(\ell+1)/24\). Both are odd and prime to 3. For every prime \(5\le s\le Z\), neither numerator is divisible by \(s\). Hence \(ab=(\ell^2-1)/48\) has no prime factor at most \(Z\). Because \((2/\ell)=1\), the order of \(\beta^2\) divides \(a\), and \(\ell\mid V_a\). Now \(ab\mid j\) would imply \(\ell\mid V_j\), \(\gcd(b,h)=1\) by the common-divisor bound, and \(\gcd(24,h)=1\). But \(\ell\equiv7\bmod8\) gives \(G=\ell+1=24b\), and \(\ell\equiv2\bmod5\) is inert. This excludes every multiple of \(ab\). Such \(ab\) can be composite. This argument gives no infinitude assertion for the prime examples in the table.

## A smaller absolute bound on \(h\)

A related change of logarithms improves the earlier \(h<2\cdot10^{14}\) in (1) to
\[
                              h<2.7\cdot10^{13}.                     \tag{4}
\]
For \(h\ge2\), keep (2) and use the generators \(\alpha,\eta=1+\sqrt2,\sqrt2\) with coefficients \(-h,2j,-3\). Their logarithms are independent. Conjugating \(\alpha\) first eliminates its exponent in a relation, and then the absolute norm on \(\mathbb Q(\sqrt2)\) eliminates the exponent of \(\sqrt2\). Their degree is four. In Hilgart and Ziegler's Theorem 2.1 one can take \(A_1=2\log\alpha,\ A_2=2\log\eta,\ A_3=4\log\sqrt2\). The weighted coefficient is at most \(h+1\). For the second coefficient use \(j\log\beta<h\log\alpha+\log\sqrt8+(9/8)(2+\sqrt3)^{-4}<(h+1)\log\alpha\). For the third use \(6\log\sqrt2/\log(2+\sqrt3)<2\).

With \(c_{\rm Mat}=(45\cdot16^5/4)e^4(26.25+\log(16\log(4e)))\), the coefficient after dividing by \(\log\alpha\) is \(256c_{\rm Mat}\log\eta\log\sqrt2<1.52\cdot10^{12}\). For instance \(c_{\rm Mat}<1.93\cdot10^{10}\), \(\log\eta<0.882\), \(\log\sqrt2<0.347\). The logarithm's argument is at most \(46(h+1)\). Comparing the theorem with (2) yields \(2h<1+1.52\cdot10^{12}\log(46(h+1))\). At \(h=2.7\cdot10^{13}\) the logarithm is less than 35 and this inequality fails. Its left side grows faster thereafter. This proves (4). [Three-logarithm bound, Hilgart and Ziegler](https://arxiv.org/html/2406.06191v1#S2) · [Earlier absolute estimate](imprimitive-even.md)

The two-logarithm bound used here is Laurent's. Elsenhans and Jahnel already list the exceptional Pell primes through a much larger range. The deductions about the common exponents use the two results together. The argument leaves equations with coprime \(j,h\), including all of the fundamental branch. The known pair \((33,1680)\) has \(j=5,h=1\) and satisfies the three restrictions. [Four-term example, Bauer and Bennett](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf)

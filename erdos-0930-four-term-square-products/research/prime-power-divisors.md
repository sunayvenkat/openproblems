# A finite divisor test for prime-power block indices

Let \(t\ge2\) be an integer and \(T_n\) the Chebyshev polynomial of the first kind. The divisors of \(t-1\) and \(t+1\) give a finite list containing **every prime** \(p\ge5\) for which \(4T_{p^e}(t)+5\) is a square for any \(e\ge1\).

If \(4t+5\) is itself a square, its positive block and a second block at the odd multiplier \(p^e\) would have the same index parity. The even- and odd-index uniqueness theorems exclude this. Otherwise consider positive integers \(g_0,g_1,g_2,g_3\) satisfying
\[
   g_1g_2=t+1,\qquad g_0g_3=t-1,\qquad
   \gcd(g_1,g_2)=1,\quad \gcd(g_0,g_3)\mid3 .
\]
For each ordered choice form
\[
   G=\gcd\bigl(|g_1-g_0-1|,\ |g_2-g_0-2|,\ |g_3-g_0-3|\bigr).
\]
Retain the prime divisors \(p\ge5\) of \(G/8\) whenever \(8\mid G\). These integers \(G\) are nonzero, since \(G=0\) forces \(4t+5=(2g_0+3)^2\). There are \(O(\tau(t-1)\tau(t+1)\log(t+2))\) candidate primes, where \(\tau\) counts positive divisors. For a prime index itself, direct evaluation at the candidates decides the square question. The prime-power test covers arbitrary \(e\) as a necessary condition on \(p\). [Index parity and uniqueness](odd-pairs.md)

**Proof.** Suppose \(4T_r(t)+5=Y^2\) with \(r=p^e\) and \(Y>0\). Let \(\alpha=t+\sqrt{t^2-1}\) and put
\[
 A=\alpha^{-(r-1)/2}\frac{\alpha^r+1}{\alpha+1},\qquad
 B=\alpha^{-(r-1)/2}\frac{\alpha^r-1}{\alpha-1}.
\]
These are positive odd integers. Their Laurent expressions consist of a central \(1\) or \(-1\) and signed pairs \(\alpha^s+\alpha^{-s}=2T_s(t)\). The identities \(Y^2-1=4(t+1)A^2\) and \(Y^2-9=4(t-1)B^2\) follow by squaring. Thus the four positive terms \(x_i=(Y-3)/2+i\) satisfy \(x_1x_2=(t+1)A^2\), \(x_0x_3=(t-1)B^2\).

For an odd prime \(q\ne p\) dividing \(A\) or \(B\), reduce \(\alpha\) to a root of \(X^2-2tX+1\) in \(\mathbb F_{q^2}\). At \(\alpha=\pm1\) the two Laurent expressions take values \(\pm1\) or \(\pm r\), nonzero modulo \(q\). Otherwise \(\alpha^r=-1\) or \(1\) respectively. Its order is \(2p^s\) or \(p^s\) for some \(1\le s\le e\), and divides \(q-1\) or \(q+1\) since Frobenius fixes \(\alpha\) or inverts it. Hence \(q\equiv\pm1\bmod p\). This also shows \(3\nmid AB\). At \(q=p\), the characteristic-\(p\) identities in the Laurent polynomial ring instead give
\[
            A\equiv[2(t+1)]^{(r-1)/2},\qquad
            B\equiv[2(t-1)]^{(r-1)/2}\pmod p .
\]
For example \((X^r+1)/(X+1)=(X+1)^{r-1}\) in this characteristic. Thus \(p\mid A\) forces \(p\mid t+1\), and \(p\mid B\) forces \(p\mid t-1\).

Distribute each full prime power in \(A\) to the single term of \(x_1,x_2\) it divides, giving \(z_1z_2=A\). Do the same for \(B\) on \(x_0,x_3\), giving \(z_0z_3=B\). This is unambiguous since \(\gcd(x_1,x_2)=1\), \(\gcd(x_0,x_3)\mid3\), and \(3\nmid B\). Write \(x_i=g_i z_i^2\). These positive integer \(g_i\) satisfy the required products and gcd conditions.

All \(z_i\) are odd. If \(p\nmid z_i\), then every prime factor of \(z_i\) is \(\pm1\bmod p\), so \(z_i^2\equiv1\bmod 8p\). If \(p\mid z_i\), then \(p\) divides the relevant \(t+1\) or \(t-1\). Only \(x_i\) in its pair carries \(p\), so that entire additional \(p\)-power divides \(g_i\). In this case as well \(x_i\equiv g_i\bmod p\), and \(x_i\equiv g_i\bmod8\) by oddness. Thus \(g_i\equiv x_i\equiv g_0+i\bmod8p\) in every case, proving \(8p\mid G\). Each admissible \(G\) is \(O(t+2)\), giving the asserted candidate count.

At \(t=35\), the allowed outer factors of \(34\) and inner factors of \(36\) produce sixteen ordered quartets after the gcd tests, none with \(8\mid G\). At \(t=40391\), the analogous 256 quartets yield eight with \(8\mid G\) and only the candidate primes 5 and 7. Both have already been excluded at all bases. The test by itself does not bound \(t\) or decide the mixed problem as \(t\) varies. [Small prime-index exclusions](prime-indices.md)

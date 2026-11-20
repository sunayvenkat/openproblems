# An unconditional density bound for possible partners of a four-term block

Put \(B(n)=n(n+1)(n+2)(n+3)\). An integer \(j\ge1\) is counted if a pair of positive disjoint blocks with square joint product has an even-index block starting at \((U_j-3)/2\), where \((3+\sqrt8)^j=U_j+\sqrt8 V_j\). The other block can be arbitrarily far away.

**Theorem.** The upper density of these \(j\) is less than \(10^{-1119}\), both among all positive integers and relative to the primes. The all-integer bound is uniform over intervals as their lengths tend to infinity. If \(A(X)\) counts square-producing pairs with the earlier start at most \(X\) and with no upper bound on the later start, then
\[
  \limsup_{X\to\infty}\frac{A(X)}{\log X}
  \le \frac{M(8/9)^{23716}}{\log(3+\sqrt8)}
  <\frac{10^{-1119}}{\log(3+\sqrt8)} .
\]
Here \(M\) is the explicitly computed integer below. The proof uses a finite list of primes. [Exact integer verifier](earlier-density-certificate.py) · [Pell parametrization](https://hrcak.srce.hr/file/27924#page=2)

## The two group orders at one prime

The mixed Pell reduction gives integers \(r,h,t\) with \(V_j=T_h(t)\) and \(5+4T_r(t)\) a square, where \(T_i\) is the first-kind Chebyshev polynomial. The single-block exclusions give \(\gcd(rh,\prod_{p\le37}p)=1\), with the product over primes. One group order below controls the index \(j\). The other controls the exponent \(rh^{-1}\). [Opposite parity of the two indices](odd-pairs.md) · [Index exclusions](prime-indices.md) · [Degree 37](class37.md)

Take a prime \(\ell=2P+1\ge100000\) with \(P\) prime and \(P\equiv3\bmod4\). Write \(\chi\) for the quadratic character of \(\mathbb F_\ell\), with \(\chi(0)=0\). Choose \(\sqrt2\) in \(\mathbb F_\ell\). The element \(\beta=(1+\sqrt2)^2\) is a nonidentity square, hence generates the subgroup of order \(P\). As \(j\bmod P\) varies, the elements
\[
     v=V_j=(w-w^{-1})/(2\sqrt8),\qquad w=\beta^j,
\]
give each member of \(S=\{v:\chi(1+8v^2)=1\}\) exactly once. Indeed the two roots of the quadratic for \(w\) are \(w,-w^{-1}\). Their characters are opposite, and \(1+8v^2\) cannot vanish because \(-1/8\) is a nonsquare. In particular \(S=-S\).

Write \(N=\{v:\chi(v^2-1)=-1\}\). These \(v\) are the half-traces of the norm-one group of order \(\ell+1\) in \(\mathbb F_{\ell^2}^\times\), omitting \(\pm1\) and identifying inverse elements. Whenever \(v=T_h(t)\) belongs to \(N\), the eigenvalues at \(t\) also belong to that group, since a split eigenvalue has split powers. Provided \(h,r\) are units modulo \(\ell+1\), the square condition at this prime forces
\[
                \chi(5+4T_e(v))\ge0,\qquad e\equiv rh^{-1}\pmod{\ell+1}.
\]
For each such \(e\), \(T_e\) permutes \(N\) and \(T_e(-v)=-T_e(v)\). Every prime factor of the selected \(\ell+1\) will be at most 37.

## A numerical lower bound on the excluded residue classes

Let \(I=|S\cap N|\). Put \(D=\#\{u\in N:\chi(5+4u)\ge0,\ \chi(5-4u)\ge0\}\). Then
\[
 I\ge\frac{\ell-3\sqrt\ell}{4}-1,\qquad
 D\le\frac{\ell+7\sqrt\ell+2}{8}+1.
\]
For the first inequality, expand the sum of
\((1+\chi(1+8v^2))(1-\chi(v^2-1))/4\). The correction at \(v=\pm1\) subtracts 1 in total. Both quadratic sums equal \(-1\), and the quartic character sum has absolute value at most \(3\sqrt\ell\).

For the second, put \(F=u^2-1,\ C=5+4u,\ E=5-4u\) and expand \((1-\chi(F))(1+\chi(C))(1+\chi(E))/8\). The terms at the two linear roots require at most 1 of upward correction in total. Contributions at \(u=\pm1\) only increase the upper bound. The linear sums vanish, the terms \(-\sum\chi(F)\) and \(\sum\chi(CE)\) each contribute 1. The two cubic sums and the quartic sum have absolute values at most \(2\sqrt\ell,2\sqrt\ell,3\sqrt\ell\). The factors have distinct geometric roots in each expansion, so Weil's bound applies. [Weil's bound, Theorem 3.7](https://people.cs.uchicago.edu/~laci/papers/span1.pdf)

For fixed \(e\), at most \(D\) elements of \(S\cap N\) have square or zero at both signs. Pair the rest by sign. At least half of these give a nonsquare at their own sign. This also bounds the contribution of a singleton at zero. Thus at least \((I-D)/2\) of the \(P\) classes of \(j\) fail. Discarding \(j=0\bmod P\) costs at most one class. Even after this removal the number of failures is at least
\[
             (\ell-13\sqrt{\ell})/16-3 \ \ge\ (\ell-1)/18=P/9 .
\]
The last inequality follows from \(\sqrt\ell\ge316\). For any fixed unit \(e\), the surviving fraction is therefore at most \(8/9\), both on all residue classes and on the nonzero classes. Direct enumeration at the first selected field, \(\ell=101183\), gives \(I=25223,\ D=12620\). Among the nonzero classes with \(v\in N\), the counts of failures for \(e=1,41,97\) are \(12691,12645,12578\), respectively.

## An exact finite choice of primes

Enumerate the multiples of four \(50010\le d\le10^{11}\) with every prime factor at most 37. Keep \(d\) if \(P=d-1\) and \(\ell=2d-1\) are both prime. There are 23,716 such periods \(P\), ranging from \(50\,591\) to \(99\,997\,662\,239\). Set \(Q=\prod P\) and \(M=\operatorname{lcm}(2d)\) over this set. The verifier gives
\[
 \begin{split}
 M={}&4577707778965417256414703090411786199932223564648608732997109171488016621808726835200000000000,\\
 &10^{1119} M\,8^{23716}<9^{23716}<10^{1120} M\,8^{23716}.
 \end{split}
\]
The enumeration uses unique prime factorizations. Trial division up to \(\sqrt P\) certifies \(P\). For prime \(P\), \(2^P\equiv1\bmod(2P+1)\) certifies the other prime. Indeed every prime divisor of \(2P+1\) would then have order \(P\) for the element 2 and would be at least \(P+1>\sqrt{2P+1}\). Conversely, when \(2P+1\) is prime the test passes since \(2P+1\equiv7\bmod8\). Independent enumeration in reverse prime order using PARI/GP's proven primality test reproduced the exact count, both endpoints and \(M\). [Reproducible verifier](earlier-density-certificate.py)

There is a single unit \(e=rh^{-1}\bmod M\) for each pair. For a given \(e\), the restrictions on \(j\bmod P\) are independent under the Chinese remainder theorem since the \(P\)'s are distinct primes. The good fraction in a complete period \(Q\) is at most \((8/9)^{23716}\). Union over at most \(M\) exponent classes gives the stated bound \(\delta=M(8/9)^{23716}\). There are at most \(\delta(J+Q)\) admissible integers in any interval of \(J\) consecutive integers. The prime number theorem for progressions of the fixed modulus \(Q\) gives the same limiting upper bound among primes, using the estimate on nonzero classes. The finitely many primes dividing \(Q\) have no effect.

Outside finitely many pairs, the even block is the earlier one. Each such \(j\) contributes at most one pair and \(\log((U_j-3)/2)=j\log(3+\sqrt8)+O(1)\). This proves the bound for \(A(X)\). The density conclusion also has a route independent of individual small-degree computations. There are only finitely many triples \((t,h,j)\) with \(h>1\) and \(T_h(t)=V_j,\ t\ge2\). For \(h=1\) and any fixed odd prime \(p\le37\) dividing \(r\), the integer \(x=T_{r/p}(V_j)\) lies on \(y^2=5+4T_p(x)\). The polynomial has odd degree at least three and simple roots, since its critical values are 1 and 9. Siegel's theorem gives finitely many positive \(x\), hence finitely many \(j\), since \(x\ge V_j\). The unconditional exclusions through degree 37 additionally make the interval bound valid at every height for actual pairs. [Finiteness and chronological order](evenindex.md) · [Uniqueness within a square class](odd-pairs.md) · [Hyperelliptic integral-point bound](https://arxiv.org/pdf/2310.09704#page=4)

At \(j\equiv1\bmod Q\), all the local traces are \(1\) and the candidate square is \(9\) for every exponent. This supplies an infinite progression surviving every test in the certificate. Thus the explicit upper density is compatible with a second pair and with infinitely many isolated pairs. A quantitative assumption on the distribution of Sophie Germain primes gives a separate estimate tending to zero as the height grows. [Conditional density theorem](earlier-starts-sophie-primes.md) · [Original four-term square-product example](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4)

# Large cubic-residue nullity on integers that are sums of two positive cubes

There is an absolute \(c>0\) and an infinite sequence of square-free \(n\), all of whose prime factors are \(1\bmod3\), such that \(n=x^3+y^3\) for **exactly one unordered positive pair** and
\[
 \dim_{\mathbb F_3}\operatorname{Sel}^{\psi}(E_{-432n^2}/\mathbb Q)
 =\nu(n)\ge c\sqrt{\log n}.
\]
Here \(\psi:E_{-432n^2}\to E_{16n^2}\) is the isogeny with kernel of multiplicative type, and \(\nu(n)\) is the nullity of the rational cubic-character matrix defined in the [residue-matrix note](cubic-residue-matrix.md). The unique pair is primitive and has unequal coordinates, giving exactly two ordered representations. The construction works separately for \(n\equiv1,7\bmod9\). Thus an isogeny Selmer dimension of order \(\sqrt{\log n}\) can already occur at the minimum positive count for these integers.

More quantitatively, there are absolute \(c,C>0\) such that for every sufficiently large \(B\), every integer \(1\le r\le c\sqrt{\log B}\), and either of those residue classes, the number of such \(n\le B\) with \(\nu(n)\ge r\) is at least
\[
 \frac{B^{2/3}}{(\log B)^2}\exp\big(-C(r+1)^2\big). \tag{1}
\]
In particular, for any fixed \(\epsilon>0\), there are \(\gg_\epsilon B^{2/3-\epsilon}\) examples with \(\nu(n)\ge c_\epsilon\sqrt{\log B}\) for some \(c_\epsilon>0\). The number of all candidate ordered pairs with \(x^3+y^3\le B\) is \(O(B^{2/3})\).

## A core with small matrix rank

Take the primes at most \(X\) congruent to \(1\bmod9\) and fix an Eisenstein cubic character \(c_p\) at each prime. There are \(\gg X/\log X\) by the prime number theorem in this fixed progression. Give an ordered pair \(p<q\) one of nine colors \((c_p(q),c_q(p))\). The elementary multicolor Ramsey bound yields a monochromatic set of \(h\asymp\log X\) primes, where \(h\) can be chosen divisible by three. Indeed retain the largest color class of the neighbors of a chosen vertex, then repeat inside the retained set. Starting with \(N\) vertices gives at least \(c_0\log N\) chosen vertices before the set empties. At least one ninth of the chosen vertices have the same retained color and form a clique. Truncating to a multiple of three preserves the claim.

Let \(P=\prod_{i=1}^h p_i\) with these primes in increasing order. The row-Laplacian \(A(P)\) has off-diagonal value \(a\) above the diagonal and \(b\) below it. Each diagonal is minus the rest of its row sum. For \(v\in\mathbb F_3^h\), direct subtraction gives
\[
 (Av)_{i+1}-(Av)_i=(i(b-a)+ha)(v_i-v_{i+1}).
\]
If \(a=b\), then \(3\mid h\) makes the entire matrix constant, of rank at most one. If \(a\ne b\), consecutive rows with \(3\mid i\) agree. These are disjoint row equalities, giving \(\nu(P)\ge h/3-1\).

## Adding a positive primitive representation

Fix a sufficiently large absolute \(K\ge100\) and put \(Y=P^K\). Choose a prime \(\ell\in(Y,2Y]\) with \(\ell\equiv1\bmod 9P\). The count of such primes is established below. Put \(s=P\ell\), and for integers \(\ell/4\le z\le\ell/2\) write
\[
 x=3+Pz,\qquad y=s-x,\qquad q(z)=x^2-xy+y^2=s^2-3sx+3x^2.
\]
Both \(x,y\) are positive for sufficiently large \(P\). For every \(p\mid P\), \(q(z)\equiv27\bmod p\). At most one \(z\) gives \(\ell\mid x\). After discarding it, \(\gcd(x,s)=\gcd(x,y)=1\) and \(\gcd(s,q)=1\). Since \(s\) is odd and prime to three, so is \(q\). Every prime dividing \(q\) is \(1\bmod3\): a prime dividing this primitive quadratic norm has a nontrivial cube root of unity, using \((x+y)(x^2-xy+y^2)=x^3+y^3\) and \(\gcd(s,q)=1\). Restrict \(z\) to \(0\bmod3\) or \(2\bmod3\) to select \(n\equiv1\bmod9\) or \(7\bmod9\), respectively. Indeed \(s\equiv1\bmod9\) and \(q\equiv1+3x(x-1)\bmod9\). In either progression the next root counts for \(p\ge7\) are unchanged after parameterizing it by consecutive integers.

We show that some remaining \(q\) is square-free with only \(O(\log\log\ell)\) prime factors. Let \(J\asymp\ell\) count the \(z\)'s in the interval. At \(p\nmid 6s\), the quadratic in \(z\) has nonzero leading coefficient and discriminant \(-3s^2P^2\bmod p\). Thus it has at most two roots modulo \(p\) and, by simple-root lifting, modulo \(p^2\). The primes dividing \(6s\) have already been disposed of. Accordingly, the number of choices with \(p^2\mid q\) for some \(p\le\ell^{0.99}\) is at most
\[
 2J\sum_{j=7}^\infty j^{-2}+O(\ell^{0.99})<J/3+o(J).
\]
The strict elementary inequality follows from \(\sum_{j=7}^\infty j^{-2}<\int_6^\infty t^{-2}dt=1/6\).

For a square \(p^2\mid q\) with \(p>\ell^{0.99}\), write \(q=kp^2\). As \(q\le s^2\le\ell^{2.02}\), \(k\le\ell^{0.04}\). Put \(t=2x-s\), so \(4kp^2-3t^2=s^2\). When \(3k\) is a nonsquare, the algebraic integer
\[
 2kp+t\sqrt{3k}\ \in\mathbb Q(\sqrt{3k})
\]
has norm \(ks^2\). The number of integral ideals of that norm is at most the divisor count \(\operatorname{div}(ks^2)\), by prime factorization in a quadratic field. Generators of one such ideal differ by units. Both real conjugates are positive and each is bounded above and below by fixed powers of \(\ell\), since their product is \(ks^2\) and each has absolute value at most \(2kp+|t|\sqrt{3k}\). Any totally positive unit \(u>1\) in a real quadratic field has trace at least three, so \(u\ge(3+\sqrt5)/2\). The number of admissible generators is therefore \(O(\log\ell)\) per ideal, uniformly in \(k\). For square \(3k\), the same bound follows by factoring \((2kp-t\sqrt{3k})(2kp+t\sqrt{3k})=ks^2\) in the integers. Since \(ks^2\le\ell^{2.06}\), the elementary divisor bound \(\operatorname{div}(ks^2)=\ell^{o(1)}\) gives \(O(\ell^{0.04+o(1)})=o(J)\) choices over all \(k\). Each admissible \(t\) fixes \(z\).

Finally, prime divisors of \(q\) below \(\sqrt{\ell}\) contribute \(O(J\sum_{p\le\sqrt\ell}1/p+\sqrt\ell)=O(J\log\log\ell)\) to \(\sum_z\omega(q(z))\). Each \(q\le\ell^{2.02}\) has at most four prime divisors above \(\sqrt\ell\). Thus fewer than \(J/4\) of the choices have more than \(C_1\log\log\ell\) prime divisors for a suitable absolute \(C_1\). Positive-density choices survive all the exclusions.

For any surviving \(z\), take \(n=sq=x^3+y^3\). Relative to \(P\), its matrix has added \(1+\omega(q)=O(\log\log\ell)\) rows and columns. Its original principal submatrix is exactly \(A(P)\): each core diagonal changes by \(-c_{p_i}(\ell q)=0\) since \(\ell q\equiv27\bmod p_i\). Vectors of \(\ker A(P)\) extended by zeros are subject to at most one additional scalar condition per new row. Therefore
\[
 \nu(n)\ge h/3-O(\log\log\ell)\gg h.
\]
Since \(K\) is fixed, \(\log n\le3\log s\ll\log P\le h\log X\ll h^2\) and \(\log\log\ell=O(\log h)\). Thus every such \(n\) has \(\nu(n)\gg\sqrt{\log n}\). The square-free comparison in the residue-matrix note identifies this nullity with the indicated isogeny Selmer dimension.

## Removing all repeated representations

For \(Q=9P\) the dyadic interval \((Y,2Y]\) contains \(\gg Y/(P^{3/2}\log Y)\) primes \(1\bmod Q\), uniformly for all sufficiently large \(P\) with the indicated fixed \(K\). To see this, apply Thorner and Zaman's arithmetic-progression theorem with endpoint \(2Y\), interval length \(Y\), and \(\epsilon=1/100\). Their main term for the sum of \(\log\ell\) is \(\lambda Y/\varphi(Q)\). Without an exceptional zero, \(\lambda=1\). With one, their equations (1.2), (1.7) give \(1-\beta_1\gg Q^{-1/2}\) effectively and \(\lambda\gg\min(1,(1-\beta_1)\log(2Y))\gg Q^{-1/2}\). Thus the main term is \(\gg Y/Q^{3/2}\), greater than \((2Y)^{32/37+1/100}\) for sufficiently large \(P\). This verifies the size hypothesis in both zero cases. The theorem's relative error is bounded by \(O(\exp(-cK/2))\) for sufficiently large \(P\) at fixed \(K\): its denominator is \(\log Q+O(1)+O((\log Y)^{2/5}(\log\log Y)^{1/5})=(1+o(1))\log P\). Choose \(K\) large enough that the error is smaller than one half. Division by \(\log(2Y)\) gives the stated count. [Thorner and Zaman, Theorem 1.1 and equations (1.2), (1.7)](https://arxiv.org/pdf/2108.10878#page=1)

For each such \(\ell\), in either selected class of \(z\bmod3\) the preceding estimates leave \(\gg Y\) pairs. The parameters determine distinct unordered pairs. Indeed \(z\le(\ell-1)/2\) since \(\ell\) is odd, so \(x\le s/2-P/2+3<s/2\). One recovers \(\ell=s/P\) and \(z=(x-3)/P\) from the sum and the smaller coordinate. Thus in each class there are \(\gg Y^2/(P^{3/2}\log Y)\) distinct candidate pairs. Their coordinates are at most \(2PY\). For a second positive representation of any resulting \(n\), both new coordinates are at most \(n^{1/3}\le s\le2PY\). Heath-Brown's estimate for nontrivial quadruples \(a^3+b^3=c^3+d^3\) bounds their total by \(O_\epsilon((PY)^{4/3+\epsilon})\) in this box. His theorem counts integral quadruples, and for the Fermat surface any pair of distinct unordered positive representations lies off every rational line. Every candidate with a second representation occurs among the first pairs of these quadruples. For example take \(\epsilon=1/100\). Since \(Y=P^K\) and \(K\ge100\), this loss is \(o(Y^2/(P^{3/2}\log Y))\). The remaining points each have a unique unordered representation. Their common sum \(s\) is odd, so the coordinates differ. Distinct choices give infinitely many \(n\) as \(P\) grows, completing the proof. [Heath-Brown, Theorem 1 and its Fermat-surface corollary, pp. 17–19](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)

## Uniform count with a prescribed Selmer dimension

Bound the number of prime divisors of \(q(z)\) with multiplicity by one absolute constant. On either chosen progression \(z\bmod3\), let \(\rho(p)\) be the number of roots in its consecutive integer parameter modulo \(p\). At every sieving prime \(p<\ell\), \(0\le\rho(p)\le2\) and the primes \(2,3\) have no roots. For square-free \(b\) put \(\rho(b)=\prod_{p\mid b}\rho(p)\). Counting complete residue classes and the last partial block gives
\[
 \#\{z:b\mid q(z)\}=J\rho(b)/b+O(\rho(b)).
\]
This sieve has dimension at most one uniformly in \(P,\ell\). Indeed for \(p<\ell\) outside \(6P\), the discriminant criterion gives \(\rho(p)=2\) when \(p\equiv1\bmod3\) and \(\rho(p)=0\) otherwise. The primes of \(6P\) have no roots. For \(V(t)=\prod_{p<t}(1-\rho(p)/p)\), Mertens' estimate in the fixed progression \(1\bmod3\) therefore gives \(V(v)/V(t)\ll\log t/\log v\) for \(2\le v\le t<\ell\), since \(-\log(1-2/p)=2/p+O(p^{-2})\). In particular \(V(t)\gg1/\log t\). Take \(D=\ell^{1/2}\) and \(t=\ell^\delta\), where \(\delta=1/(2s_0)\) and \(s_0\) is a sufficiently large absolute constant. The fundamental lemma of the lower-bound sieve leaves at least \(JV(t)/2-O(\sum_{b\le D}\rho(b))\) values with no prime factor below \(t\). The remainder is \(O(D\log(2D))\) since \(\rho(b)\le 2^{\omega(b)}\le\operatorname{div}(b)\). Hence the lower bound is \(\gg\ell/\log\ell\). All constants are uniform because the dimension bound and its multiplicative constant are absolute. [Ford, Theorem 3.6](https://ford126.web.illinois.edu/sieve2023.pdf#page=38) · [Tao, Lemma 17 and Corollary 19](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) · [Languasco and Zaccagnini on Mertens’ formula in progressions](https://www.sciencedirect.com/science/article/pii/S0022314X07000443)

Any remaining square divisor at a prime \(t\le p\le\ell^{0.99}\) costs at most \(O(\ell/t+\ell^{0.99})=o(\ell/\log\ell)\) in total by the simple-root \(p^2\) count. The previously proved bound for \(p>\ell^{0.99}\) costs \(O(\ell^{0.04+o(1)})\), also negligible. The exceptional value with \(\ell\mid x\) costs at most one. Consequently \(\gg\ell/\log\ell\) choices in each progression give square-free \(q\) with \(\Omega(q)\le B_0:=\lceil2.02/\delta\rceil\), since \(q\le\ell^{2.02}\).

For prescribed \(r\), take \(h=3(r+B_0+3)\). The Ramsey argument with the prime pool at most \(\exp(C_2 h)\) supplies the required \(h\) primes for a sufficiently large absolute \(C_2\). Thus \(P\le\exp(C_3(r+1)^2)\). Adding \(\ell\) and the primes of \(q\) costs at most \(B_0+1\) dimensions, so every retained value satisfies \(\nu(n)\ge r\).

Now set \(Y=(B/8)^{1/3}/P\). The bound on \(r\), with a sufficiently small absolute \(c\), guarantees \(Y\ge P^{K_0}\) for any fixed absolute \(K_0\) required above. The lower bound on primes in \((Y,2Y]\) continues to hold uniformly throughout this range. Indeed the exponent in the relative error from Thorner–Zaman is bounded below by a constant times
\[
 \min\left\{\frac{\log Y}{\log(9P)},\ \frac{(\log Y)^{3/5}}{(\log\log Y)^{1/5}}\right\}.
\]
The first term is large by choosing \(K_0\), the second by taking \(B\) sufficiently large. The main-term hypothesis holds since \(P\le Y^{1/K_0}\). The bounds for \(q\) and its square factors above only use \(P^{100}\le\ell\), so their constants too are uniform. All constructed integers are at most \((2PY)^3=B\), and \(n\ge(PY)^3/4=B/32\) since \(q\ge s^2/4\).

There are accordingly \(\gg Y^2/(P^{3/2}\log^2Y)\) candidate pairs, with bounded \(\Omega(q)\). For \(Y\ge P^{K_0}\), the collision bound \(O((PY)^{4/3+1/100})\) is \(o(Y^2/(P^{3/2}\log^2Y))\), uniformly, as follows on using \(P\le Y^{1/K_0}\). Removing those pairs gives the same lower bound for distinct uniquely represented \(n\). Finally, \(Y^2/P^{3/2}=(B/8)^{2/3}P^{-7/2}\) and the bound on \(P\) gives (1). Taking \(r\) to be a sufficiently small \(\epsilon\)-dependent multiple of \(\sqrt{\log B}\) proves the last assertion.

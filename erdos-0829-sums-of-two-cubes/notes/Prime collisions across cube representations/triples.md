# Divisibility and repeated prime witnesses for triples

## The integer test

For three oriented, distinct unordered positive representations \(P_i=(A_i,B_i)\) at \(n\), put \(U=A_1A_2A_3+B_1B_2B_3\) and \(D=n-U\). Strict Hölder gives \(0<D<n\). Write \(D/n=e/f\) in lowest terms. An external split prime means \(p\equiv1\bmod3\), \(p\nmid6n\). With \(\omega\in\mathbb Z_p\) a primitive cube root, let \(T(A,B)=(\omega A,\omega^2B)\). When the three pairs occupy the three branches of a single \(T\)-orbit modulo \(p^k\), one has \(p^{2k}\mid e\). For all such primes at once the product of their maximum powers divides \(\sqrt e\) in the sense that its square divides the integer \(e\).

Multiply the three pairs by the inverse rotations to center them at a common \((A,B)\bmod p^k\). Every individual sum of cubes and both triple products are invariant under this recentering. For the three coordinates \(X_i\) in one position,
\[
 \sum_i X_i^3-3X_1X_2X_3=\tfrac12(\sum_i X_i)\sum_{i<j}(X_i-X_j)^2 .
\]
Adding this identity in both coordinates gives \(p^{2k}\mid 3D\). Removing \(\gcd(n,D)\) preserves the external power. The congruence holds as well when the three phases are identical. For a fixed primitive input \(n\), outside three the full prime power \(q^v\parallel n\) divides \(\gcd(n,D)\) exactly when the three local cube roots \(-A_i/B_i\bmod q^v\) multiply to one. Indeed every \(B_i\) then is a unit and distinct cube roots stay distinct modulo \(q\).

At \(p\nmid ABn\), take \((A,B)\) to be the first recentered pair in \(\mathbb Z_p^2\), and let \(u,v\) be the other two first-coordinate increments divided by \(p^k\). The second-coordinate increments divided by \(p^k\) are \(-A^2u/B^2,-A^2v/B^2\bmod p\), by the common cubic equation. The same identity therefore gives
\[
 D/p^{2k}\equiv (An/B^3)(u^2-uv+v^2)\pmod p .
\]
This local calculation also applies to rational points on \(F_d\) integral at \(p\), with \(n\) replaced by \(d\). Clearing their denominators with a \(p\)-unit leaves \(D/n\) unchanged.

There is an independent computation from the three signed minors. With \(x=\det(P_1,P_2)\), \(y=\det(P_2,P_3)\), \(z=\det(P_3,P_1)\), one has \(yP_1+zP_2+xP_3=0\). No minor vanishes since the positive rows have equal cubic norm and distinct slopes. In each coordinate use \(a+b+c=0\Rightarrow a^3+b^3+c^3=3abc\), then add the two cubic identities. Thus
\[
 \frac{U}{n}=\frac{x^3+y^3+z^3}{3xyz},\qquad
 \frac Dn=-\frac{(x+y+z)(x^2+y^2+z^2-xy-yz-zx)}{3xyz}.
\]
The minors can be divided by their common gcd. In particular the reduced denominator of the expression for \(U/n\) divides \(n\). The numerator of the second expression in lowest terms bounds all simultaneous prime powers, requiring no factorization of \(n\).

At \(n=641008324294275023784=19\cdot3231246^3\) use \((1077082,8616656),(4846869,8078115),(7568328,5920218)\). Modulo \(103\) these are \((11,88),(101,31),(94,87)\), where the rotation uses \(\omega=56\). Their primitive signed minors are \((-538541,-528447,958358)\). Both calculations give \(D/n=159135/538541=15\cdot103^2/538541\). The exponent two is sharp.

## A positive fraction of one entire fiber can reuse many prescribed primes

There exists a positive-density set \(\mathcal P\) of rational split primes with this property. Given a nonempty finite \(S\subset\mathcal P\), there are integers \(t_p\ge1\) such that for every choice \(h_p\ge t_p\) one can find a sequence \(n=9m^3\), all coprime to \(S\), and \(M\to\infty\) unordered positive representations at those integers. Here \(M\) denotes the *whole* positive unordered fiber. One can orient it so that \(\gg_{S,\boldsymbol h}M^3\) different triples occupy a complete three-branch orbit modulo \(p^{h_p}\) for every \(p\in S\) simultaneously and satisfy \(v_p(D/n)=2h_p\) at every such prime. The same sequence has \(M\gg_{S,\boldsymbol h}(\log(2n))^{1/3}\).

Take \(E=F_9\), \(G=(1,2)\). The isomorphism \(X=12d/(a+b),Y=36d(a-b)/(a+b)\), followed by dividing \(X,Y\) by \(9,27\), sends this point to \((4,-4)\) on \(y^2=x^3-48\). It generates the torsion-free group \(E(\mathbb Q)\). At \(p_0=7\), \(\#E(\mathbb F_7)=12\) by direct enumeration, and \(4G=(0,1)\) on the first short model modulo seven. This point has exact order three and is one of the two infinite flexes under the plane-cubic identification. Hence \(G\bmod7\) is not in \(3E(\mathbb F_7)\). [Curve and generators](https://www.lmfdb.org/EllipticCurve/Q/243/a/1)

Consider the finite Galois field \(L=\mathbb Q(E[9],[3]^{-1}G,\zeta_3)\). At seven the curve has good reduction and the two relevant division schemes are finite étale, so its Frobenius class is defined. Chebotarev gives this conjugacy class a positive density. Primes in the class, after removing the finitely many bad primes, split in \(\mathbb Q(\zeta_3)\), have \(\#E(\mathbb F_p)\equiv 12\bmod9\) by \(\det(1-\mathrm{Frob}_p\mid E[9])\), and have no fixed point on the three-division preimages of \(G\). Thus the order of the reduced \(G\) is divisible by three and the unique order-three subgroup of \(E(\mathbb F_p)\) consists of the three infinite flexes. [Division points and good reduction](https://doi.org/10.1007/978-0-387-09494-6)

Let \(b_0=\operatorname{lcm}_{p\in S}(\#E(\mathbb F_p)/3)\). At each selected prime \(b_0G\) reduces to a nonidentity flex \(J_p\) rational over \(\mathbb Q_p\). Let \(t_p\) be the formal depth of \(b_0G-J_p\), finite since \(G\) is nontorsion. Set \(b=b_0\prod_{p\in S}p^{h_p-t_p}\). The formal logarithm on the first depth subgroup is valuation preserving for \(p\ge7\), and the scalar added is \(1\bmod3\). Consequently \(bG=J_p+\eta_p\) with formal depth exactly \(h_p\) for \(\eta_p\).

For \(0\le j<J\) use \(Q_j=(1+bj)G\) and \(m_J=\operatorname{lcm}_{0\le j<J}W(Q_j)\), the reduced affine denominators. At all \(p\in S\) each \(Q_j\bmod p\) is a rotation of the finite integral \(G\), so \(p\nmid m_J\). On the real elliptic circle choose an open arc in the positive quadrant disjoint from its inverse. Each residue class of \(j\bmod 3\prod_{p\in S}p\) has \(\gg_S J\) points on this arc for sufficiently large \(J\), by equidistribution for the nontorsion rotation. Choose a point each from classes \(0,1,2\) for \(j\), giving \(\gg_S J^3\) triples. These triples have three distinct rotation phases at each selected prime. The same normalization as above replaces \(Q_j\) by \(G+j\eta_p\) over \(\mathbb Q_p\). At \(G=(1,2)\), its first affine coordinate is an étale parameter since \(3\cdot2^2\) is a unit. Modulo \(p\) the first-coordinate increments divided by \(p^{h_p}\) are therefore a common nonzero scalar times the two index differences \(1,2\bmod p\). Their quadratic form is \(1-2+4=3\bmod p\) times a square unit. The jet identity proves the simultaneous exact valuations.

Canonical heights on this fixed curve give \(\log W(kG)=O(k^2)\), so \(\log(2n_J)=O_b(J^3)\). For every \(k>1\), \(W(kG)\) has a prime absent from all earlier denominator terms. Thus \(|k|>1+b(J-1)\) cannot yield a point at \(n_J\). Since \(E(\mathbb Q)=\mathbb ZG\), the entire unordered fiber has \(M=O_b(J)\) and the real lower bound gives \(M\gg_S J\). The family is unbounded since its multiplicities tend to infinity. This proves all the claims, with constants depending on the prescribed finite choices. [Everest, Ingram and Stevens, Theorem 1.1](https://arxiv.org/abs/math/0703553)

This supplies a quantitative obstruction to bounding the total contribution of triples by limiting the number of triples a single external prime can witness. A bound on the aggregate occupied rank of the elementary pair certificates would still suffice for the unrestricted problem.

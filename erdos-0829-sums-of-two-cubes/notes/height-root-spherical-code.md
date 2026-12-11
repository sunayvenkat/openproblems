# A spherical code with local cubic roots

For an integer \(n\ge1\), let \(R(n)\) count ordered nonnegative representations \(a^3+b^3=n\). Write \(R_*(N)\) for the primitive count, \(N=dm^3\) with \(d\) cube-free, \(r_d=\operatorname{rank} F_d(\mathbb Q)\) for \(F_d:x^3+y^3=d\), and \(h\) for the number of distinct \(p\equiv1\bmod 3\) dividing \(N\). All logarithms are natural. The following bound is unconditional:

\[
 \limsup_{n\longrightarrow\infty}
 \frac{\log\max(1,R(n))\,\log\log n}{\log n}
 \ \le\ \kappa,\qquad \kappa=0.31345334711247\ldots .                 \tag{1}
\]

For the exact constant, put
\[
 \beta=1/26,\quad t=\frac12-\frac{\beta}{2}-\sqrt{2\beta(1-\beta)},
 \quad \tau=\frac{1/\sqrt{1-t^2}-1}{2},
\]
\[
 A=(1+\tau)\log(1+\tau)-\tau\log\tau,\qquad
 B=-\beta\log\beta-(1-\beta)\log(1-\beta)+\beta\log2.
\]
Then \(\kappa=2A+B\). In fact, for every \(\epsilon>0\),
\[
 R_*(N)\ll_\epsilon
  \exp\!\big((A+\epsilon)r_d+(B+\epsilon)h\big),\qquad
 A=0.06188510534\ldots,\quad B=0.18968313644\ldots .                  \tag{2}
\]
The proof combines one real unit vector in the Mordell–Weil height lattice with the local roots of the primitive representation. A single inequality controls the two kinds of agreement simultaneously. The resulting upper bound is still larger than every fixed logarithmic power.

## Local roots give a lower bound on the height of a difference

Choose one orientation for every unordered primitive positive pair. Distinct pairs have distinct \(s=a+b\), because \(ab=(s^3-N)/(3s)\). Put \(\gamma=\sqrt[3]N\), \(H=\log N\) and \(P=[a:b:\gamma]\) on the fixed curve \(F_1\) with identity \(O=[1:-1:0]\). The change from \(F_N\) to \(F_1\) is an elliptic-curve isomorphism over \(\mathbb Q(\gamma)\), so these points span a real height space of dimension at most \(r_d\). Since \(\gcd(a,b)=1\), the projective coordinates have unit maximum norm at every finite place. They have maximum norm \(N^{1/3}\) at every archimedean place. The hyperplane divisor is \(3(O)\), giving
\[
 \widehat h(P)=H/9+O(1).
\]
The canonical height is normalized for \((O)\), and all height-comparison constants are absolute because the curve is fixed. [Silverman, height functions and canonical heights, Chapter VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

For \(p^e\parallel N\), the coordinates \(a,b\) are units modulo \(p\). Label \(P\) by \(a/b\bmod p\), a root of \(z^3=-1\). The root \(-1\) is the only one at inert primes and at three. For two distinct points \(P,Q\), let \(a(P,Q)\) be the sum of \(e\log p/H\) over common labels. Then
\[
 \widehat h(P-Q)\ \ge\ \frac H3 a(P,Q)-O(1).                          \tag{3}
\]

Use the integral short model \(Y^2=X^3-432\), with \(X(P)=12\gamma/s\) and \(Y(P)=36(a-b)/s\). Fix a place over \(p\), with valuation \(v(p)=1\).

- At the common label \(-1\), \(v_p(s)=e\) for \(p\ne3\), since \(\gcd(s,a^2-ab+b^2)\mid3\). At three one has \(v_3(s)=e-1\) by the valuation of a sum of two unit cubes. Hence \(-v(X(P))=2e/3-v_p(12)-\mathbf1_{p=3}\), also for \(Q\). If this is positive, the formal group puts both points in its subgroup of depth \(-v(X(P))/2\), and their difference belongs to that subgroup. This uses only the formal expansion at the origin on the integral model, including at its bad primes. If the depth is nonpositive the lower bound for \(\log^+|X(P-Q)|_v\) holds automatically.
- At a common nonzero branch, meaning a root different from \(-1\), one has \(p\equiv1\bmod3\) and \(p\ge7\). Both \(X\)-coordinates have valuation \(e/3\). The two values \((a-b)/s\) have the same nonzero residue, so \(Y(P)+Y(Q)\) is a unit. The chord for \(P-Q\) has slope of valuation at most \(-e/3\). Its square dominates \(X(P)+X(Q)\), giving \(v(X(P-Q))\le-2e/3\).

Distinct \(s\)'s ensure that the chord denominator is nonzero. Each place over the same prime gives the same lower bound. The contributions at the unlisted places to \(h(X(P-Q))\) are nonnegative. The only losses in the sum are bounded multiples of \(\log2\) and \(\log3\). Now \(2\widehat h=h(X)+O(1)\) proves (3). [Formal group and its filtration, Silverman, Chapter IV](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

An independent finite audit used every primitive pair with \(1\le a<b\le1000\) in a repeated fiber in that box and the four-pair fibers \(1801049058342701083\) and \(2724248230569896697541\). For \(s=a+b\), \(s'=a'+b'\), \(v=(a-b)/s\) and \(v'=(a'-b')/s'\), the rational number
\[
 X(P-Q)^3=N^{-2}
 \left(9\frac{(v+v')^2}{(s^{-1}-{s'}^{-1})^2}-12N(s^{-1}+{s'}^{-1})\right)^3
\]
checks every asserted valuation using integers. The 263 fibers supplied 273 unordered point pairs. With all four orientations, the agreement tests passed 866 times on nonzero branches, 248 times on zero branches away from two and three, 132 times at two and 244 times at three.

Take \(H\) sufficiently large and let \(u_P=P/\sqrt{\widehat h(P)}\) in the real height space modulo torsion. Its scalar product is the canonical height pairing. Polarization of (3) gives
\[
 u_P\cdot u_Q\le 1-\tfrac32 a(P,Q)+O(1/H).
\]
Choose any bijection from the three local labels at each split prime to \(\mathbb F_3\). This gives \(c_P\in\mathbb F_3^h\). Write \(\theta=\sum_{p\ {\rm split}}e\log p/H\). If \(\theta>0\), put \(\nu_p=e\log p/(\theta H)\) and \(V(z)=\sum_p\nu_p\cos(2\pi z_p/3)\). The agreement fraction is \(1-\theta+\theta(1+2V(c_P-c_Q))/3\), so
\[
 u_P\cdot u_Q+\theta V(c_P-c_Q)
   \ \le\ \theta-\tfrac12+O(1/H).                                    \tag{4}
\]
For \(\theta=0\), the term containing \(V\) vanishes. This formula retains every nonsplit prime in the height inequality.

## A linear-programming bound on the product

Here are the details for arbitrary nonnegative weights \(\nu_p\) summing to one. Pad the real dimension \(l\) and the number \(k\) of ternary coordinates with unused dimensions when needed, so each exceeds any fixed threshold. Let \(\sigma\) denote the right side of (4), with a fixed upper choice of its error. Write \(y\) for the scalar product of two unit vectors and \(z\) for the difference of their ternary words. We use a function
\[
 {\cal K}(y,z)=(y+\theta V(z)-\sigma)\, f(y)^2g(z)^2.                 \tag{5}
\]
Choose \(f\) and \(g\) through two finite real symmetric matrices:

- In the orthonormal Gegenbauer basis \(p_j\), \(p_j(1)>0\), for the scalar product of a uniform sphere point with a fixed one in dimension \(l\ge3\), multiplication by \(y\) has zero diagonal. Its entry between \(j,j+1\) is \(\sqrt{(j+1)(j+l-2)/((2j+l)(2j+l-2))}\). Restrict to \(0\le j\le J=\lfloor\eta l\rfloor\); let the coefficients of \(f\) be a nonnegative top eigenvector with eigenvalue \(\lambda_s\). A trial vector with equal entries on the last \(\lfloor\sqrt l\rfloor\) indices gives
  \[
   \lambda_s\ge 2\sqrt{\eta(1+\eta)}/(1+2\eta)-o(1).
  \]
  Each \(p_j\) is a positive-definite zonal kernel by the addition formula. If \(d_j\) is the dimension of the degree \(j\) spherical harmonics, then \(p_j(1)^2=d_j\). Cauchy–Schwarz gives \(f(1)^2/\int f^2\le\sum_{j\le J}d_j\). This sum is \(\binom{l+J-1}{J}+\binom{l+J-2}{J-1}\). [Cohn and Zhao, spherical linear programming, §3](https://arxiv.org/pdf/1212.5966#page=6) · [Gegenbauer recurrence](https://dlmf.nist.gov/18.9)
- In the character basis of \(\mathbb F_3^k\), multiplication by \(V\) shifts by \(\pm e_i\) with coefficient \(\nu_i/2\). Restrict this matrix to the ordinary Hamming ball \({\cal B}\) of radius \(\lfloor\beta k\rfloor\). Let the Fourier coefficients of \(g\) be a nonnegative top eigenvector of eigenvalue \(\lambda_q\), symmetrized under \(z\mapsto-z\) so that \(g\) is real. For any trial vector constant on Hamming shells, its Rayleigh quotient is unchanged on replacing the weights by \(1/k\). The shell of weight \(j\) in the normalized shell basis has diagonal \(j/(2k)\) and upper off-diagonal \(\sqrt{2(j+1)(k-j)}/(2k)\). Using the last \(\lfloor\sqrt k\rfloor\) shells gives
  \[
   \lambda_q\ge \beta/2+\sqrt{2\beta(1-\beta)}-o(1).
  \]
  By Cauchy–Schwarz and Fourier orthogonality, \(g(0)^2/\int g^2\le |{\cal B}|=\sum_{j\le\beta k}\binom kj2^j\). All integrals in this argument are with probability measures. [Weighted Hamming-ball proof and finite certificates](weighted-ternary-code.md) · [Chailloux and Debris-Alazard, §4.1](https://arxiv.org/html/2405.07666v2#S4.SS1)

Inside the two index sets, the product expansion of \((y+\theta V-\sigma)fg\) has exactly \(\lambda_s+\theta\lambda_q-\sigma\) times the coefficients of \(fg\). Outside those sets its coefficients are nonnegative by the two recurrences. If \(\lambda_s+\theta\lambda_q>\sigma\), this gives a positive-definite kernel. Multiplying by the positive-definite kernel \(fg\) preserves positive definiteness. The mean of (5) is exactly \((\lambda_s+\theta\lambda_q-\sigma)(\int f^2)(\int g^2)\), by orthogonality and the two Rayleigh quotients. The sum of (5) on ordered pairs of code points is at least its mean times the square of the code size, because every nonconstant positive-definite basis kernel contributes a nonnegative total. On distinct pairs (5) is nonpositive by (4). Its diagonal value is \((1+\theta-\sigma) f(1)^2g(0)^2\). It follows that the cardinality is at most
\[
 \frac{1+\theta-\sigma}{\lambda_s+\theta\lambda_q-\sigma}
 \left(\sum_{j\le J}d_j\right)|{\cal B}|.                             \tag{6}
\]

At \(\eta=\tau\) the lower limiting eigenvalues add to \(1/2\). Take \(\eta>\tau\). The resulting fixed positive margin persists uniformly for \(0\le\theta\le1\), since \(\lambda_q\le1\) and \(\lambda_s+\theta\lambda_q-\theta+1/2\ge\lambda_s+\lambda_q-1/2\). Pad the dimensions to fixed minima depending on the margin, using ternary coordinates of weight zero. If \(\theta=0\), take arbitrary weights on the dummy coordinates. For large \(H\), (6) and Stirling's formula give exponents \(((1+\eta)\log(1+\eta)-\eta\log\eta+o(1))l\) and \((B+o(1))k\), respectively. Letting \(\eta\downarrow\tau\) proves (2), with the bounded-height cases and the orientation factor absorbed in the constant.

## Removing the rank and the common gcd

For completeness, \(r_d\le 2h_d+i_d+2\), where \(h_d,i_d\) count the split and inert prime divisors of \(d\), respectively. Over \(L=\mathbb Q(\zeta_3)\), use the isogenous curve \(E'_d:Y^2-dY=X^3\) and \(\lambda=1-\zeta_3\), where \(\zeta_3(X,Y)=(\zeta_3 X,Y)\). The kernel consists of \(O,(0,0),(0,d)\), a copy of \(\mu_3\) over \(L\). Kummer descent embeds \(E'_d(L)/\lambda E'_d(L)\) in \(L^\times/L^{\times3}\), with valuations multiples of three away from primes over \(3d\): there the curve has good reduction and \(\lambda\) is étale, so a division point can be lifted over an unramified extension. The Eisenstein integers have class number one and six units. Hence this supported class space has dimension at most the number of primes above \(3d\) plus one. The free part of \(E'_d(L)\) is a free Eisenstein module. Multiplication by \(1+2\zeta_3=\sqrt{-3}\) interchanges the two conjugation eigenspaces on \(E'_d(L)\otimes\mathbb Q\), and the plus space has dimension \(r_d\). Thus the module rank is \(r_d\) and reduction modulo \(\lambda\) supplies at least \(r_d\) dimensions. Counting primes gives the claimed bound. [Explicit degree-three descent, Cohen and Pazuki, §2](https://arxiv.org/html/0903.4963v3#S2) · [The isogeny and the rational twist](geometry.md)

It follows from (2) that \(R_*(N)\ll_\epsilon D^{\omega(N)}\) for \(D=\exp(\kappa+\epsilon)\), on first decreasing the auxiliary \(\epsilon\) in (2). For all \(n\), sum over \(g^3\mid n\) the primitive bound for \(n/g^3\). A prime with exponent \(e=3u>0\) gives the factor \(1+uD\); if \(e=3u+1\) or \(3u+2\) it gives \((u+1)D\). All are at most \(D^e\) because \(D^3\ge1+D>2\): use \(1+uD\le(1+D)^u\) and \(u+1\le2^u\). This numerical condition follows already from \(\exp(\kappa)>1.36\). Each local factor is also \(O_D(e+1)\). The primitive points with a zero coordinate enter only at \(N=1\) and are covered by the same prefactor.

Put \(H=\log n\) and split the primes at \(H/(\log H)^3\). The small-prime factors contribute \(o(H/\log H)\) to the logarithm by \(e\le H/\log2\) and the elementary bound on their number. At larger primes the sum of their exponents is at most \(H/(\log H-3\log\log H)\). This proves (1) by letting \(\epsilon\downarrow0\). A single spherical code in the sum of the two Euclidean spaces would have limiting cosine \(1/4\); keeping the sphere and the discrete words in separate factors is what yields the constant in (1).

The same constant extends the [growing-moment asymptotic](moments.md) to every fixed \(b<1/(2\kappa)\). For \(\exp(\kappa)<D<2\) close enough to \(\exp(\kappa)\), the local factors above are bounded by \(F_D(p^e)=\min(D^e,e+1)\). The function \(x\mapsto\min(x\log D,\log(1+x))\) is concave on \(x\ge0\) and vanishes at zero, hence is subadditive. Thus \(F_D\) extends multiplicatively to a submultiplicative majorant. In the two-range Euler-product estimate use \(F_D(p^e)\le D^e\) at \(p>4D^j\) and \(F_D(p^e)\le e+1\) at the other primes. The remaining Cauchy–Schwarz and exceptional-set interpolation estimates are unchanged.

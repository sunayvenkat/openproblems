# A sharp maximum and density tail for sums of two cubes on rank-one twists

Let \(R(N)\) count ordered representations \(N=a^3+b^3\) by nonnegative integers. Fix a positive cube-free \(d\) such that \(F_d:u^3+v^3=d\) has rational rank one. Equip \(F_d\) with origin \(O=(-1:1:0)\), choose a generator \(P\), and put

\[
 E_d:Y^2-dY=X^3,\qquad \phi(u,v)=(-uv,u^3),\qquad
 H=\widehat h_{E_d}(\phi(P)).
\]

Here the normalization is \(2\widehat h(Q)=\lim_{k\to\infty}4^{-k}h(X(2^kQ))\). There is a **single absolute constant \(b>0\)**, specified by (7)–(8) below, such that

\[
 \max_{1\le m\le X}R(dm^3)
       \sim 6(b/2)^{2/3}\left(\frac{\log X}{H}\right)^{1/3}.
                                                                    \tag{1}
\]

For \(k\ge1\), let \(m_k\) be the least positive multiplier \(m\) giving at least \(k\) **unordered** pairs. The set of such multipliers has a natural density \(\delta_k>0\), and

\[
 -\log\delta_k=\log m_k+O_d(k\log(2k)),\qquad
 \log m_k\sim\frac{4H}{27b^2}k^3.                                  \tag{2}
\]

The maximum is over multipliers \(m\), as is the density. On these twists the ordered count is twice the unordered count.

The density \(\epsilon_k\) of multipliers giving **exactly** \(k\) unordered pairs is positive for every \(k\). The consecutive thresholds and the consecutive tail densities have the same sharp pointwise gap:

\[
 \log(m_{k+1}/m_k)\ \sim\ \log(\delta_k/\delta_{k+1})
       \ \sim\ \frac{4H}{9b^2}\,k^2 . 
\]

In particular \(\epsilon_k/\delta_k\to1\). For \(d=7\), the coefficient in \(\max_{m\le X}R(7m^3)\sim c_7(\log X)^{1/3}\) lies between \(1.8457906\) and \(1.8468520\), as verified in the worked example below. [Numerical certificate for \(b\)](rank-one-constant-certificate.md)

## Denominators and the positive real arc

The rational points of \(F_d\) form the torsion-free group \(\mathbb Z P\). Inversion exchanges \(u\) and \(v\). The real projective curve is connected, as is also seen from its Weierstrass equation \(y^2=x^3-432d^2\), so there is a circle group isomorphism \(t:F_d(\mathbb R)\to\mathbb R/\mathbb Z\). The two axial points \((0,\sqrt[3]d)\) and \((\sqrt[3]d,0)\) are distinct flexes. Their images are \(1/3,2/3\), because their tangents meet the plane cubic with multiplicity three and each is the inverse of the other. The positive real arc between them avoids \(O\) and therefore maps to \(I=(1/3,2/3)\). Write \(\alpha=t(P)\), which is irrational. There are no rational axial or equal-coordinate points in positive rank, since those would be nonidentity torsion points. [Everest, Ingram and Stevens, §1 and (4)](https://arxiv.org/html/math/0703553)

Write \(jP=(U_j:V_j:W_j)\) in primitive integral coordinates with \(W_j>0\) for \(j\ge1\). A prime dividing \(W_j\) and one numerator divides both, contradicting primitivity. Thus \(X(\phi(jP))=-U_jV_j/W_j^2\) is reduced. The displayed map extends to a morphism of the smooth projective curves and sends \(O\) to infinity, since \(uv\) has a pole there. It is an isogeny of degree three, since generically \(u^3=Y\) and \(v=-X/u\). The model of \(E_d\) is integral minimal: its discriminant \(-27d^4\) has valuation less than 12 at each prime. The fixed-curve Siegel denominator limit gives

\[
                 \log W_j=Hj^2+o_d(j^2).                             \tag{3}
\]

In Kim's notation \(X([j]Q)=A_j/D_j^2\) in lowest terms, so \(D_j=W_j\) for \(Q=\phi(P)\). In particular (3) uses the height of the *isogeny image*. [Kim, Definition 1 and proof of Lemma 12, p. 5 of the preprint](https://arxiv.org/pdf/1708.08357) · [Journal of Number Theory version](https://doi.org/10.1016/j.jnt.2019.06.014)

Put \(v(j)=\mathbf 1_I(\{j\alpha\})\). The pair furnished by \(jP\) becomes integral after multiplying both coordinates by \(m\) exactly when \(W_j\mid m\). The point \(-jP\) gives the reverse ordering, hence

\[
        R(dm^3)/2=\sum_{\substack{j\ge1\\W_j\mid m}}v(j).            \tag{4}
\]

For every prime power \(p^e\), the indices \(j\in\mathbb Z\) for which \(p^e\mid W_{|j|}\), with zero included, form a subgroup. Indeed they are the pullback under \(j\mapsto j\phi(P)\) of the \(e\)-th formal subgroup, using the parameter \(-X/Y\) at infinity. Write \(r_{p,e}\) for its least positive index whenever one exists. This argument includes bad primes. Equivalently one can use strong divisibility of a minimal elliptic denominator sequence. [Kim, Definition 1 and Lemma 9](https://arxiv.org/pdf/1708.08357)

Set \(w_i=\sum_{r_{p,e}=i}\log p\). This is finite because each contributing \(p^e\) divides \(W_i\). For a finite set \(S\subset\mathbb N\) write \(\downarrow S=\{i:i\mid j\text{ for some }j\in S\}\). Counting prime-power levels gives the exact identities

\[
  \log W_j=\sum_{i\mid j}w_i,\qquad
  \log\operatorname{lcm}_{j\in S}W_j=\sum_{i\in\downarrow S}w_i .
                                                                    \tag{5}
\]

Let \(J_2(i)=i^2\prod_{p\mid i}(1-p^{-2})\). Möbius inversion of (3) and (5) yields \(w_i/H=J_2(i)+o_d(i^2)\). Indeed, writing the normalized error in (3) as \(j^2e_j\) with \(e_j\to0\), the normalized inverted error divided by \(i^2\) has absolute value at most \(\sum_{h\mid i}|e_{i/h}|/h^2\), which tends to zero by truncation of the convergent series \(\sum h^{-2}\). For any finite \(D\), write

\[
 C(D)=\sum_{j\in D}J_2(j),\qquad V(D)=\sum_{j\in D}v(j).
\]

Since \(J_2(j)\ge j^2/\zeta(2)\), for every \(\eta>0\) the difference between \(C(D)\) and \(H^{-1}\sum_{j\in D}w_j\) is at most \(\eta C(D)+O_{d,\eta}(1)\), uniformly in the choice of \(D\).

## Optimization over divisor-closed sets

For \(z>0\) define

\[
 B(z)=\max_{D=\downarrow D}\{V(D)-z^{-2}C(D)\},                    \tag{6}
\]

allowing the empty set. Write \(c=\sqrt{\zeta(2)}\). All terms \(j>cz\) have negative score, and deleting them preserves closure, hence the maximum exists and \(0\le B(z)\le cz\). It also has positive linear lower growth. For \(D=\{1,\ldots,\lfloor uz\rfloor\}\) with \(u>0\) fixed, irrational rotation gives \(V(D)/z\to u/3\), while Möbius summation gives \(\sum_{j\le y}J_2(j)=y^3/(3\zeta(3))+O(y^2)\). Thus \(\liminf B(z)/z\ge u/3-u^3/(3\zeta(3))>0\) for sufficiently small \(u\).

Fix \(K\ge2\). Define \(B_K(z)\) by imposing only the divisions \(n\mapsto n/p\) with prime \(p\le K\) dividing \(n\). The same support cutoff \(cz\) applies. Let \(p_+\) be the least prime exceeding \(K\). Any divisor newly added when restoring full closure to a maximizing set is at most \(cz/p_+\): otherwise the quotient between it and a selected multiple could involve only primes at most \(K\), so it would already belong. Consequently

\[
 0\le B_K(z)-B(z)\le z^{-2}\sum_{j\le cz/p_+}J_2(j)
      =\frac{c^3 z}{3\zeta(3)p_+^3}+O_K(1).
\]

Write \(\mathcal S_K\) for the positive integers supported on primes \(\le K\), including 1. For \(x>0\) and \(t\in\mathbb R/\mathbb Z\), put

\[
 g_K(x,t)=
  \max_{\substack{D\subset\mathcal S_K\\D=\downarrow D}}
      \sum_{s\in D}\big(\mathbf 1_I(\{st\})-x^2J_2(s)\big).
\]

Only \(s\le c/x\) can contribute to a maximizing set. In particular \(g_K\) vanishes for \(x>c\). On \(x\) bounded away from zero the maximum involves finitely many sets, is uniformly Lipschitz in \(x\) on compact intervals, and has only finitely many possible jump positions in \(t\). Counting possible exponent vectors gives \(g_K(x,t)\ll_K(1+\log^+(1/x))^{\pi(K)}\).

Every integer has a unique expression \(as\) with \(s\in\mathcal S_K\) and \(a\) coprime to \(Q_K=\prod_{p\le K}p\). These are independent blocks in the relaxed problem. Set \(\theta(a)=J_2(a)/a^2\). The argument of the local cost on the \(a\)-block is \(x=(a/z)\sqrt{\theta(a)}\), since \(J_2(as)=a^2\theta(a)J_2(s)\). Thus

\[
 B_K(z)=\sum_{(a,Q_K)=1}
       g_K\big((a/z)\sqrt{\theta(a)},\{a\alpha\}\big).
\]

The block sum has the following limit:

\[
\begin{split}
 b_K=\lim_{z\to\infty}\frac{B_K(z)}{z}
   ={}&\prod_{p\le K}(1-1/p)
       \prod_{p>K}\left(1+\frac{(1-p^{-2})^{-1/2}-1}{p}\right)\\
     &{}\times\int_0^\infty\int_0^1 g_K(x,t)\,dt\,dx .              \tag{7}
\end{split}
\]

To justify the limit, first discard \(a<\eta z\). Uniformly in \(z\), the discarded sum divided by \(z\) is at most a constant times \(\int_0^\eta(1+\log(1/u))^{\pi(K)}du\), since \(\theta(a)\ge 1/\zeta(2)\). The upper support is \(a\le c^2z\). For \(Y>K\), replace \(\theta(a)\) by its product over primes \(\le Y\). Its uniform error is \(O(\sum_{p>Y}p^{-2})\), and the Lipschitz estimate makes the error in the truncated average tend uniformly to zero as \(Y\to\infty\). For fixed \(Y\) the product is periodic in \(a\bmod Q_Y\). On each admissible residue class the pair \((a/z,\{a\alpha\})\) gives Lebesgue integration in the two variables, scaled by \(1/Q_Y\). Indeed Weyl equidistribution on that progression applies on every fixed subinterval for \(a/z\), and the integrand is Riemann integrable there. Restore \(a/z\) near zero using the preceding bound. Changing variables \(x=(a/z)\sqrt{\theta_Y}\) contributes \(\theta_Y^{-1/2}\) on each class. By the Chinese remainder theorem the average of this factor times the roughness indicator is the finite Euler product in (7) up to \(Y\). The infinite product converges since its factors are \(1+O(p^{-3})\). This proves (7).

The \(b_K\) decrease as more prime divisions are imposed. The restoration estimate now shows

\[
 b=\lim_{z\to\infty}B(z)/z=\lim_{K\to\infty}b_K,\qquad
 0\le b_K-b\le\frac{\zeta(2)^{3/2}}{3\zeta(3)p_+^3}.              \tag{8}
\]

In fact the limsup and liminf of \(B(z)/z\) both belong to the interval in (8) for every \(K\). The earlier interval construction proves \(b>0\). Formula (7) contains no twist parameter or irrational angle.

## Recovering the sharp maximum

Let \(D_z\) attain (6) and write \(C_z=C(D_z)\). For each \(y>0\),

\[
 B(y)\ge B(z)+C_z(z^{-2}-y^{-2}).
\]

Using \(y=(1+\epsilon)z\) gives \(\limsup C_z/z^3\le b\epsilon/(1-(1+\epsilon)^{-2})\). Using \(y=(1-\epsilon)z\) gives \(\liminf C_z/z^3\ge b\epsilon/((1-\epsilon)^{-2}-1)\). Letting \(\epsilon\downarrow0\) proves \(C_z\sim bz^3/2\) and hence \(V(D_z)\sim3bz/2\).

For \(F(T)=\max\{V(D):D=\downarrow D,\ C(D)\le T\}\), the upper bound \(F(T)\le B(z)+T/z^2\) at \(z=(2T/b)^{1/3}\) matches the lower bound furnished by \(D_{(1-\epsilon)z}\) as \(\epsilon\downarrow0\). Thus

\[
                    F(T)\sim3(b/2)^{2/3}T^{1/3}.                    \tag{9}
\]

The same asymptotic holds with \(C(D)\) replaced by \(H^{-1}\sum_{j\in D}w_j\), by the uniform relative error after (5) and then \(\eta\downarrow0\). For each \(m\), the set \(\{j:W_j\mid m\}\) is finite by (3), divisor-closed by (5), and its least common multiple divides \(m\). Conversely \(m=\operatorname{lcm}_{j\in D}W_j\) realizes every positive index counted by \(V(D)\). The empty least common multiple is 1. These two directions, (4), and (9) with \(T=(\log X)/H\) give (1). Inverting the monotone maximum of the unordered count gives the equivalent for \(\log m_k\) in (2).

## Density of multipliers with many representations

Fix \(k\). Truncating (4) to \(j\le J\) makes the event of at least \(k\) unordered pairs periodic in \(m\). The discrepancy up to any \(X\), divided by \(X\), is at most \(\sum_{j>J}\lfloor X/W_j\rfloor/X\le\sum_{j>J}1/W_j\), which tends to zero by (3). This proves existence of the natural density. All multiples of \(m_k\) qualify, giving \(\delta_k\ge1/m_k\).

For the other inequality let \(A\) range over \(k\)-element subsets of \(\{j\ge1:v(j)=1\}\), and put \(L_A=\operatorname{lcm}_{j\in A}W_j\). Qualifying multipliers are the union of the sets of multiples of \(L_A\). If \(h\le\log L_A<h+1\), each \(j\in A\) is at most \(C_d\sqrt{h+1}\) by (3), after increasing \(C_d\) for bounded \(j\). Thus there are at most \((C_d\sqrt{h+1})^k\) candidate sets in the shell. With \(h_0=\lfloor\log m_k\rfloor\) this gives

\[
 \delta_k\le\sum_A L_A^{-1}
     \le\sum_{h\ge h_0}\exp\!\left(-h+k\log(C_d\sqrt{h+1})\right).
\]

Here \(h_0\asymp_d k^3\). As \(k\to\infty\) the exponent decreases by at least \(1/2\) per shell, since \(k\log(1+1/(h+1))/2\le k/(2(h_0+1))\). The right side is at most \(\exp(-\log m_k+O_d(k\log(2k)))\). Together with the multiples of \(m_k\) this proves (2).

## Exact counts and consecutive thresholds

The least multiplier \(m_k\) has exactly \(k\) unordered pairs. Otherwise order its positive indices increasingly and take the least common multiple of the first \(k\) denominators. The next index \(j>1\) has a prime divisor of \(W_j\) absent from every earlier \(W_i\), by the Fermat primitive divisor theorem. Consequently this least common multiple is a proper divisor of \(m_k\) qualifying for the same threshold, a contradiction. [Everest, Ingram and Stevens, Theorem 1.1](https://arxiv.org/html/math/0703553)

To prove the consecutive gap, put \(D_k=\{j\ge1:W_j\mid m_k\}\) and \(z_k=2k/(3b)\). The least common multiple over \(D_k\) is \(m_k\) by its minimality. For divisor-closed \(D\) write

\[
 S_z(D)=V(D)-\frac{1}{Hz^2}\sum_{j\in D}w_j,\qquad
 B^*(z)=\max_{D=\downarrow D}S_z(D).
\]

The uniform cost comparison after (5) bounds \(B^*(z)\) between \(B(z/\sqrt{1+\eta})-O_{d,\eta}(z^{-2})\) and \(B(z/\sqrt{1-\eta})+O_{d,\eta}(z^{-2})\). By (8), \(B^*(z)=bz+o(z)\) upon letting \(\eta\downarrow0\). Also \(S_{z_k}(D_k)=k-(\log m_k)/(Hz_k^2)=bz_k+o(z_k)\) by (2). Therefore, at \(z=z_k\), **every change of the divisor-closed set \(D_k\) can increase its score by at most \(o(z)\)**.

Fix a sufficiently small \(\epsilon>0\) so that \(u=2(1-2\epsilon)>\sqrt{\zeta(2)}\). For fixed \(K\), an integer coprime to all primes \(\le K\) satisfies \(\theta(j)\ge1-\eta_K\), where \(\eta_K=\sum_{p>K}p^{-2}\to0\). Each of the two intervals

\[
 [(1-2\epsilon)z,(1-\epsilon)z],\qquad
 [(1+\epsilon)z,(1+2\epsilon)z]
\]

contains \((\epsilon\varphi(Q_K)/(3Q_K)+o(1))z\) such integers with \(v(j)=1\), by equidistribution in the admissible congruence classes. Call them lower and upper candidates respectively. All estimates below fix \(\epsilon,K\) while \(k\to\infty\).

All but \(o(z)\) lower candidates belong to \(D_k\). Indeed, take the union of \(D_k\) with the full divisor sets of all missing lower candidates. Each missing candidate adds one reward, and the total added cost divided by \(Hz^2\) is at most the sum of \(\log W_j/(Hz^2)\) over these candidates, by (5) and nonnegativity of \(w_i\). Each summand is at most \((1-\epsilon)^2+o(1)\) by (3). The score gain per missing candidate would thus be bounded below by a fixed positive constant, while the total gain is \(o(z)\).

Only \(o(z)\) lower candidates have a proper multiple in \(D_k\). Every such multiple \(n\) has \(n\ge uz\). For all \(n\ge uz\) and sufficiently large \(z\), the bound \(w_n/H\ge(\zeta(2)^{-1}-o(1))n^2\) gives

\[
 \frac{w_n}{Hz^2}-v(n)\ \ge\ c_\epsilon(n/z)^2
\]

for some \(c_\epsilon>0\), since \(u>\sqrt{\zeta(2)}\). Deleting from \(D_k\) all \(n\ge uz\) preserves divisor closure, so near-optimality implies \(\sum_{n\in D_k,\ n\ge uz}(n/z)^2=o(z)\). A given \(n\) is a multiple of at most \(n/[(1-2\epsilon)z]\) lower candidates, by counting the integer quotients. Summing gives the assertion. Hence some lower candidate \(j\in D_k\) is maximal in \(D_k\) for divisibility. Removing it leaves \(k-1\) rewards and saves the entire weight \(w_j\) from the logarithm of the least common multiple, by (5). We obtain

\[
 \log(m_k/m_{k-1})
     \ge w_j\ge H(1-\eta_K-o(1))(1-2\epsilon)^2z_k^2 .
\]

Choose \(K\) sufficiently large that \((1-\eta_K)(1+\epsilon)^2>1\). In the upper interval every candidate has \(w_j/(Hz^2)-v(j)\) bounded below by a positive constant, using the Möbius estimate after (5). Every proper multiple of an upper candidate has positive deficit as well by the estimate for \(n\ge uz\). Deleting the selected upper candidates and all their multiples preserves closure, and would gain at least a fixed positive amount for each selected candidate. Thus only \(o(z)\) upper candidates were selected. For an absent candidate \(i\) the multiplier \(\operatorname{lcm}(m_k,W_i)\) realizes at least \(k+1\) pairs and incurs a logarithmic increase of at most

\[
 \log W_i\le H((1+2\epsilon)^2+o(1))z_k^2 .
\]

Use the removal inequality at \(k+1\) and the addition inequality at \(k\), observing that \(z_{k+1}/z_k\to1\). Let \(K\to\infty\) for fixed \(\epsilon\), then \(\epsilon\downarrow0\). This proves the sharp consecutive threshold gap

\[
 G_k=\log(m_{k+1}/m_k)\sim H z_k^2=\frac{4H}{9b^2}\,k^2.            \tag{10}
\]

By (2), \(\log(\delta_k/\delta_{k+1})=G_k+O_d(k\log(2k))\). Consequently the same equivalent holds for the consecutive log density ratio, and

\[
 \epsilon_k=\delta_k\left[1-
     \exp\left(-\left(\frac{4H}{9b^2}+o_d(1)\right)k^2\right)\right].
\]

Positivity for every \(k\), even when \(m_k=1\), follows directly. Write \(M=m_k\) and take \(J=\lceil C_d\sqrt{\log(2M)}\rceil\) with a sufficiently large fixed \(C_d\). For each positive \(j\le J\) with \(W_j\nmid M\), choose a prime dividing \(W_j/\gcd(W_j,M)\). An auxiliary multiplier \(t\) coprime to every chosen prime introduces no such index at \(Mt\). At most \(J\) primes were chosen. Their complement has natural density at least \(1/(J+1)\), because the \(i\)th smallest distinct prime is at least \(i+1\). The upper density of \(t\) introducing a new \(j>J\) is at most \(M\sum_{j>J}W_j^{-1}\), by a union bound on divisibility. By (3) this can be made at most \(1/[2(J+1)]\), simultaneously for all \(M\ge1\), upon increasing \(C_d\). Therefore \(\epsilon_k\ge1/[2M(J+1)]>0\).

## A worked example on \(u^3+v^3=7\)

Take \(P=(2,-1)\). Under the isomorphism \(x=21/(u+v)\), \(y=(63(u-v)/(u+v)-1)/2\), it maps to \((21,94)\) on \(y^2+y=x^3-331\), the generator recorded for the rank-one curve 441.d1. Its isogeny image is \(Q=\phi(P)=(2,8)\) on \(Y^2-7Y=X^3\). We obtain

\[
 0.4471270321<H=\widehat h(Q)<0.4471382967,\qquad
 1.8457906<c_7=(54b^2/H)^{1/3}<1.8468520 .
\]

The value \(c_7\) is for ordered representations. [LMFDB, curve 441.d1](https://www.lmfdb.org/EllipticCurve/Q/441.d1/) · [Certificate for the bounds on \(b\)](rank-one-constant-certificate.md)

Here is a reproducible height enclosure. Start with the reduced abscissa \(A/B=2/1\). At each doubling take

\[
 F=A^4-98AB^3,\qquad G=4A^3B+49B^4,\qquad
 (A,B)\longleftarrow(F/g,G/g),\quad g=\gcd(441,F,G).
\]

The duplication formula gives \(F/G\). Its full gcd divides 441, since \(4BF-AG=-441AB^4\), no prime dividing \(B\) divides \(F\), and a common prime dividing \(A\) must be 7 with \(v_7(G)=2\). The denominators \(G\) are positive along this orbit because \(G/B^4=(2Y-7)^2\). Write \(M=\max(|A|,B)\). Before division the maximum of \(|F|,|G|\) is at most \(99M^4\). If both \(|A|\) and \(B\) exceed \(M/10\), the identity for \(4BF-AG\) bounds this maximum below by \(441M^4/500000\). If \(B\le M/10\), then \(|F|\ge0.902M^4\). If \(|A|\le M/10\), then \(G\ge48.996M^4\). Thus the change in logarithmic height under doubling satisfies

\[
 -\log500000\le h(X(2Q'))-4h(X(Q'))\le\log99
\]

for every point \(Q'\) in the orbit. At stage \(s\), writing \(h_s=\log\max(|A_s|,B_s)\), telescoping puts \(H\) between \(h_s/(2\cdot4^s)-\log500000/(6\cdot4^s)\) and \(h_s/(2\cdot4^s)+\log99/(6\cdot4^s)\).

At \(s=9\) the successive gcds are \(9,1,1,1,1,1,1,1,1\). The maximum equals \(B_9\), has 101811 digits, and begins with \(p=4587044778441260655876772\). Hence \(p\,10^{101786}\le B_9<(p+1)10^{101786}\). For an integer-arithmetic check on rounding, write each logarithm as a multiple of \(\log 10\) plus the log of a number \(1\le x\le10\). At \(a=(x-1)/(x+1)\) the 100-term sum \(2\sum_{j=0}^{99}a^{2j+1}/(2j+1)\) is a lower bound on \(\log x\) with remainder at most \(2a^{201}/[201(1-a^2)]\). Substituting the two leading-digit bounds into the telescoping enclosure gives the displayed outward bounds on \(H\). Cubing the claimed endpoints for \(c_7\) and using the certified \(0.228190589688712\le b\le0.228384533659428\) gives the stated bounds.

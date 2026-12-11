# Moments of distinct occupied denominators

For positive cube-free \(d\), write \(\mathcal Q_d\) for the reduced common denominators of positive rational points on \(F_d:x^3+y^3=d\). Put \(D_d(m)=|\{q\in\mathcal Q_d:q\mid m\}|\) and \(D(n)=D_d(m)\) for \(n=dm^3\). All counts of denominators in this note count each integer \(q\) once.

A subsequent argument improves the coefficients \(0.193,\ 3.4121651,\ 0.223929\) below to \(0.1877,\ 3.55,\ 20/97\), respectively. It uses the height and divisor coordinates together and selects a short tuple of occupied denominators to count possible multipliers. [Improved bounds and certificate](Heights%20and%20denominator%20masks.md)

Three unconditional conclusions follow from the original argument.

1. The pointwise growth satisfies
   \[
   \limsup_{n\to\infty}\frac{\log\max(1,D(n))\,\log\log n}{\log n}
        \le 0.193.
   \]
   The unrestricted divisor majorant \(D(n)\le\tau(m)\) has coefficient \((\log 2)/3=0.231049\ldots\). The proof couples the canonical-height variance of points in a spherical cap to the common prime-power levels of their denominators.
2. For each fixed \(b<3.4121651\), some \(\delta_b>0\) gives, uniformly for integers \(1\le k\le b\log\log X\),
   \[
    \sum_{n\le X}D(n)^k
       =\frac{\Gamma(4/3)^2}{2\Gamma(5/3)}X^{2/3}
          +O_b(X^{2/3-\delta_b}).
   \]
   A weighted version charges simultaneously for many twist primes and for many occupied denominators. It applies to all ranks.
3. Estimate B with any fixed exponent \(B\ge0\) is equivalent, with **the same exponent**, to \(\mathcal M_k^{1/k}\ll(1+k)^B\) for the explicit squared-lcm sum below. A rank-eleven twist gives \(\mathcal M_k^{1/k}\gg k^{11/13}\) at every order. The last theorem gives the all-order upper bound \(\log\log\max(e^e,\mathcal M_k^{1/k})\le(0.223929+o(1))k\). The polynomial upper bound remains open.

## An exact moment test for Estimate B

Allow repetitions and define
\[
 \mathcal M_k=\sum_{d\ {\rm cube\text{-}free}}d^{-2}
   \sum_{(q_1,\dots,q_k)\in\mathcal Q_d^k}
                [q_1,\dots,q_k]^{-2}.                                      \tag{1}
\]
Here brackets denote the least common multiple. Choose independent positive integer random variables \(J,G\) with probabilities proportional to \(d^{-2}\) on cube-free integers and \(m^{-2}\) on all integers, respectively. Since \(\Pr(l\mid G)=l^{-2}\), Tonelli gives \(\mathbb E D_J(G)^k=c_*\mathcal M_k\) with a fixed \(c_*>0\). Finiteness follows already from \(D_J(G)\le\tau(G)\) and the Euler product for \(\sum_m \tau(m)^k/m^2\) at fixed \(k\).

If \(D_d(m)\le C(\log(2dm^3))^B\), then \(Z=\log(2JG^3)\) has a finite exponential moment at \(1/6\), since both resulting Dirichlet series converge. Integration of its exponential tail gives \((\mathbb E Z^{Bk})^{1/k}\ll_B(1+k)^B\). Conversely all \(D_d(m)^k\) ordered tuples in one fiber contribute at least \(d^{-2}m^{-2}\) each to (1). Take \(k=\lceil\log(2d^2m^2)\rceil\). Then \(D_d(m)\le e\mathcal M_k^{1/k}\). This proves the exponent-preserving equivalence. The lcm sum over *distinct rational points* in the project's earlier moment test includes multiplicities at a fixed denominator. At \(n=1729\), for example, the two unordered positive representations give only \(q=1\). [Earlier point moment, equation (6)](../../notes/A%20single%20moment%20problem%20for%20all%20high%20representations.md)

For the lower bound fix a twist with \(r\) independent rational points. The box of their first \(T\) positive multiples in each coordinate has \(T^r\) points of height \(O_d(T^2)\). A positive proportion land on the positive real arc, by equidistribution on the connected real elliptic curve (the circle-character sum factors into geometric sums). Their denominators have lcm \(m_T\) with \(\log m_T\ll_d T^{r+2}\). On this fixed twist each \(q\) occurs \(O_d(1)\) times among positive points. Indeed their squared norms are at most \(\log q+(\log d)/3+O(1)\), while their pairwise squared distances are at least \(\log q+(\log d)/3-O(1)\) by the common-denominator subgroup property. Packing in the fixed Mordell–Weil rank bounds their number uniformly in all sufficiently large \(q\), and bounded \(q\) give finitely many positive points. Thus \(D_d(m_T)\gg_d T^r\). Set \(T=\lfloor k^{1/(r+2)}\rfloor\) and use the term from this fiber in (1). This gives \(\mathcal M_k^{1/k}\gg_d k^{r/(r+2)}\) for all sufficiently large \(k\); bounded orders are absorbed in the constant. Elkies and Rogers supply \(r=11\). [Elkies and Rogers, *Elliptic curves \(x^3+y^3=k\) of high rank*](https://arxiv.org/abs/math/0403116) · [Real-arc argument and height comparison](../../notes/geometry.md)

## A cap bound using occupied prime-power levels

Use the height \(h(P)=3\widehat h_{F_d}(P)\), which is the squared Euclidean norm on the rational height lattice. Put \(a=(\log d)/3,\ w=\log m\). For a positive point \(h(P)=a+\log q(P)+O(1)\); for every affine rational point \(h(P)\ge a+\log q(P)-O(1)\). At each prime-power level \(p^e\), the points with \(p^e\mid q(P)\), together with the origin, form a subgroup. Positive-rank twists have trivial rational torsion, and \(r_d\le2\omega(d)+2\). All height errors here are absolute. [Height comparison](../../notes/geometry.md) · [Subgroup property and descent bound](../../notes/Occupied%20denominators%20in%20growing%20rank.md#the-facts-used)

Select one positive rational point for each distinct occupied \(q\). In any subset of \(M\) selected points let \(f_{p,e}\) be the fraction divisible by \(p^e\) in the denominator and \(\bar s\) their mean \(\log q\). Cauchy–Schwarz gives
\[
 \sum_{p^e\mid m}(\log p) f_{p,e}^2
       \ \ge\ \frac{(\sum_{p^e\mid m}(\log p) f_{p,e})^2}{w}
       =\frac{\bar s^2}{w}.                                               \tag{2}
\]
For two independent draws the left side is precisely the expected log-gcd, including equal draws. Subgroup divisibility and the height lower bound therefore give
\[
 \frac1{M^2}\sum_{i,j}\|P_i-P_j\|^2
     \ge a+\bar s^2/w-O(1)-(a+w)/M.                                       \tag{3}
\]
The case \(w=0\) has at most one denominator. Inequality (3) also follows from the project's coincidence estimate by keeping only the zero residue class. [Pair-coincidence estimate](../../notes/Counting%20heights%20by%20coincidences%20of%20three%20reductions.md#pair-coincidences-and-the-unconditional-endpoint)

Let \(L=\log X,\ x=(\log d)/L\) for \(n\le X\). First suppose \(x\) stays in a compact subinterval of \((0,1)\). Partition \(0\le(\log q)/w\le1\) into fixed intervals of width \(\epsilon\), and let \(y\) be the left endpoint of one. Its points lie in the ball of squared radius \(R^2=a+(y+\epsilon)w+O(1)\). Lift to the sphere of radius \(R\) in dimension \(r_d+1\) by appending coordinate \((R^2-\|P\|^2)^{1/2}\). A spherical cap of angular radius \(\theta\le\pi/2\) lies in a Euclidean ball of squared radius \(R^2\sin^2\theta\). The pairwise mean squared distance of any set in that ball is at most \(2R^2\sin^2\theta\), by the variance identity. Orthogonal projection back to the original space only reduces distances. Take
\[
 \sin^2\theta=\frac{(1-\epsilon)(a+y^2w)}{2R^2}.
\]
Equation (3) shows that every such cap contains \(O_{x,\epsilon}(1)\) of the lifts. The cap mass on the uniform unit \(r_d\)-sphere is at least \((\sin\theta)^{r_d}/(\pi r_d)\) for \(r_d\ge1\). Indeed the integral of \(\sin^{r_d-1}t\) from \(0\) to \(\theta\) is at least \(\sin^{r_d}\theta/r_d\), and the normalizing integral is at most \(\pi\). Averaging the center of the cap bounds the shell count by \(O_{x,\epsilon}(r_d)(\sin\theta)^{-r_d}\).

Since \(3w\le(1-x)L\), the squared-radius ratio is largest when equality holds. Letting \(\epsilon\) tend to zero, the logarithmic coefficient per \(\omega(d)\) on a shell is at most
\[
 A(x,y)=\log\frac{2(x+(1-x)y)}{x+(1-x)y^2}.
\]
Its maximum in \(y\) occurs at \(\sqrt x/(1+\sqrt x)\) and equals \(A(x)=\log(1+x^{-1/2})\). More precisely, uniformly on each fixed compact \(x\)-interval, for any \(\eta>0\),
\[
 \log\max(1,D(n))\le (A(x)+\eta)\,\omega(d)+o_\eta(L/\log L).            \tag{4}
\]
The rank-zero and bounded-rank cases are included. As \(x\to0\), the elementary packing estimate \(O((\omega(d)+1)\log(2+L/\log(2d)))\) gives \(\log\max(1,D)=o(L/\log L)\). To see this, split at \(\log(2d)=\sqrt L\); above that threshold use \(\omega(d)\ll\log(2d)/\log L\) and \(x\log(2+1/x)\to0\). As \(x\to1\), the same cap proof is uniform up to \(x=1\), and \(D\le\tau(m)\) gives \(o(L/\log L)\).

The elementary bounds \(\omega(d)\le(x+o(1))L/\log L\) and \(\log\tau(m)\le((1-x)\log 2/3+o(1))L/\log L\) now give the uniform coefficient
\[
 C_0=\max_{0\le x\le1}\min\{x A(x),(1-x)\log 2/3\}.                     \tag{5}
\]
Here \(xA(x)\) is strictly increasing. Let \(x_0\) be its unique intersection with \((1-x)\log 2/3\). Direct substitution brackets \(x_0\) between \(0.1543814\) and \(0.1543815\), giving \(C_0=0.1953793682\ldots\). The same statement applies to the minimal lcm of a chosen collection by taking \(m\) equal to this lcm.

A further refinement uses the binary entropy \(H(y)=-y\log y-(1-y)\log(1-y)\). In a shell with \((\log q)/\log m\to y\), the divisor count has coefficient at most \((1-x)H(y)/3\). To verify this, let \(J=\log m\to\infty\). Primes \(p\le J/(\log J)^2\) afford \(\exp(o(J/\log J))\) choices for all valuations: there are \(O(J/(\log J)^3)\) such primes and each has \(O(J)\) exponent choices. For the remaining primes, regard the individual powers of each \(p\) as separately labeled copies, taking an initial segment for each divisor. There are at most \(N=\lfloor J/(\log J-2\log\log J)\rfloor\) copies. A divisor of log size at most \(zJ,\ z\le1/2\), uses at most \(z(N+1)\) copies. The partial binomial sum up to that cutoff has log at most \(NH(z)+o(N)\), including rounding. Use \(m/q\) on the upper half. Taking thin shells and limits proves the refinement, and gives the exact upper bound
\[
 C_{\rm ent}=\max_{x,y\in[0,1]}
     \min\{(1-x)H(y)/3,\ xA(x,y)\}\le C_0 .
\]
Here is a short certificate for \(C_{\rm ent}\le0.193\). For \(x\le0.151\), use \(xA(x)\le0.192303\). For \(x\ge0.165\), use \((1-x)\log2/3\le0.19293\). The remaining intervals are in the table. In each row the first inequality covers \(y\le y_0\). On \(y\ge y_0\), \(A(x,y)\) decreases in \(y\), since \(y_0>\sqrt{x_2}/(1+\sqrt{x_2})\), and decreases in \(x\). Thus the second inequality covers the whole remaining interval.

| \(x_1\) | \(x_2\) | \(y_0\) | \((1-x_1)H(y_0)/3\), upper bound | \(x_2 A(x_1,y_0)\), upper bound |
|---:|---:|---:|---:|---:|
| 0.151 | 0.158 | 0.425 | 0.192965 | 0.191647 |
| 0.158 | 0.162 | 0.447 | 0.192964 | 0.192232 |
| 0.162 | 0.165 | 0.466 | 0.192973 | 0.192562 |

For example, all table roundings can be checked using the first 40 terms of the series for \(\log z=2\sum_{j\ge0}[(z-1)/(z+1)]^{2j+1}/(2j+1)\), bounding the remaining absolute tail by the corresponding geometric series. Numerically optimizing the two-variable expression gives \(0.19223314\) near \((x,y)=(0.166216,0.472786)\); the certificate above suffices for the stated rigorous coefficient.

## A primitive-pair sieve with two weights

Write \(L=\log X,\ \lambda=\log L\) and \(T=c\lambda\). For fixed \(0\le c<2/\log 2\) and \(0\le\sigma<2/3\),
\[
 \sum_{n\le X} D(n)^{\,1+T} L^{\sigma\omega(d)}
          \le X^{2/3+o_{c,\sigma}(1)}.                                   \tag{6}
\]
In particular, for fixed nonnegative \(s,v\) the count of represented \(n\le X\) satisfying both \(\omega(d)\ge sL/\lambda\) and \(\log D(n)\ge vL/\lambda\) is
\[
       \ll_\epsilon X^{\,2/3-(2/3)s-(2/\log 2)v+\epsilon}.               \tag{7}
\]

Each positive representation has the form \(g(u,v)\), \(\gcd(u,v)=1\), with \(N=u^3+v^3=dq^3\) and \(m=gq\). Hence \(D(n)\le\tau(g)\tau(q)\), and the number of such representations is at least \(D(n)\). It suffices to sum \(\tau(g)^T\tau(q)^T L^{\sigma\omega(d)}\) over one anchor representation. For fixed \(g\le X^{1/3}\) put \(K=X^{1/3}/g\), so \(N\le K^3\).

For \(p^\alpha\parallel N\) define
\[
 W(p^\alpha)=(1+\lfloor\alpha/3\rfloor)^T
                 L^{\sigma{\bf1}_{3\nmid\alpha}},
\]
and extend multiplicatively. Thus \(W(N)=\tau(q)^T L^{\sigma\omega(d)}\). Treat the prime powers \(p^\alpha\parallel N\) as items of cost \(\alpha\log p\) and value \(\log W(p^\alpha)\). Taking fraction \(2/3\) of every item costs at most \(2\log K\). Sort by value/cost and fill this budget greedily. The fractional optimum is at least \((2/3)\log W(N)\), and dropping its last fractional item loses at most \(O_{c,\sigma}(\lambda^2)\), since \(\alpha=O(L)\). Consequently there is a divisor \(j\mid N,\ j\le K^2\), formed from whole items, with
\[
                         W(N)\le e^{O(\lambda^2)}W(j)^{3/2}.             \tag{8}
\]

If \(j\mid u^3+v^3\) with \((u,v)=1\), then \(v\) is invertible modulo \(j\) and \(u/v\) is a cube root of \(-1\). There are at most \(3^{\omega(j)}\) such roots, including at 3. For one root, the congruence \(u\equiv zv\bmod j\) is a lattice of determinant \(j\). Two distinct positive primitive vectors in \([1,K]^2\) have determinant of magnitude at least \(j\) if they lie in that lattice; proportional primitive vectors coincide. Their directions have angular separation at least \(j/(2K^2)\). Thus each root contributes \(O(1+K^2/j)=O(K^2/j)\) primitive vectors whenever \(j\le K^2\).

Sum (8) over all possible \(j\), then over \(g\). The resulting upper bound for (6) is
\[
 X^{2/3}e^{O(\lambda^2)}
 \prod_p\sum_{a\ge0}\frac{(a+1)^T}{p^{2a}}
 \prod_{p\le X}\left(1+3\sum_{\alpha\ge1}
                     \frac{W(p^\alpha)^{3/2}}{p^\alpha}\right).           \tag{9}
\]
Both products have logarithm \(o(L)\). In the second one, \(c\log2<2,\ \sigma<2/3\) imply \(W(p^\alpha)^{3/2}\le L^{(1-\eta)\alpha}\) for some \(\eta>0\). Indeed, at \(\alpha=3j+e\) use \(\log(j+1)\le j\log2\) and \({\bf1}_{e>0}\le e\). For \(p>2L^{1-\eta}\), the total logarithm is \(O(L^{1-\eta}\sum_{p\le X}p^{-1})=o(L)\). At smaller primes the individual logarithms are \(O(\lambda\log(2+\lambda))\), by comparing \(\sum_\alpha(\alpha+1)^{3T/2}2^{-\alpha}\) with a gamma integral and including \(L^{3\sigma/2}\). Their total is also \(o(L)\). For the first product split at \(p=2\cdot2^{T/2}=O(L^{1-\eta'})\). The upper tail has log \(O(2^T\sum_{p>2\cdot2^{T/2}}p^{-2})=O(2^{T/2})\); the lower tail uses the same gamma bound. This proves (6), and Markov's inequality with \(c,\sigma\) tending to their respective endpoints gives (7).

## From the two weights to growing moments

Define \(c_0=2/\log 2,\ a_0=A(x_0)\), and
\[
                  b_* = c_0+\frac{2}{3a_0}=3.4121651265\ldots .           \tag{10}
\]
For each fixed \(b<b_*\) we first show \(\sum_{n\le X}D(n)^{b\lambda}\le X^{2/3+o(1)}\) (terms with \(D=0\) are omitted). By monotonicity it suffices to take \(b\) sufficiently close to \(b_*\) from below.

For \(x=\log d/L\ge x_0\), the cap bound (4) has coefficient at most \(a_0+\eta\). Choose \(c<c_0,\ \sigma<2/3\) close enough to the endpoints and \(\eta>0\) small enough that \((b-c)(a_0+\eta)<\sigma\). Then
\[
  D(n)^{b\lambda}\le X^{o(1)}D(n)^{1+c\lambda}L^{\sigma\omega(d)}.
\]
This range follows from (6).

For \(0<x\le x_0\), use the unrestricted integer count in \(d,m\). For any \(h<1/\log 2\), uniformly in \(1\le Y\le X\),
\[
 \sum_{m\le Y}\tau(m)^{h\lambda}\le Y X^{o(1)}.
\]
This follows by the Euler product with factors \(\sum_{j\ge0}(j+1)^{h\lambda}/p^j\) truncated to \(p\le X\); split at \(2\cdot 2^{h\lambda}\) exactly as in (9). For every fixed \(z\ge0\) and \(Y=X^{x+o(1)}\) with \(x\) bounded away from zero,
\[
 \sum_{d\le Y} L^{z\omega(d)}\le X^{x\max(1,z)+o(1)}.
\]
Indeed at any exponent \(1-\eta\) the Euler product has log \(O(L^{1-\eta}\log\log X)=o(L)\). Above that exponent use \(\omega(d)\le (x+o(1))L/\lambda\), then let \(\eta\downarrow0\).

Apply the two estimates to \(D^{b\lambda}\le\tau(m)^{h\lambda}D^{(b-h)\lambda}\) and (4), partitioning \(x\) into intervals of arbitrarily small fixed width. The upper exponent of \(X\) in a slice at \(x\), on letting \(h\uparrow1/\log2\), is
\[
 E_b(x)=\frac{1-x}{3}+x\max\{1,(b-1/\log2)A(x)\}.
\]
For \(b\) near \(b_*\) the maximum is the second entry throughout \(0<x\le x_0\). The function \(E_b(x)\) increases there: \((xA(x))'=A(x)-1/(2(1+\sqrt x))\ge a_0-1/2\). Using \(x_0a_0=(1-x_0)\log2/3\) gives \(E_{b_*}(x_0)=2/3\). Hence \(E_b(x_0)<2/3\) when \(b<b_*\). The portion \(x\to0\) has \(\log D=o(L/\lambda)\) by the small-core packing above and at most \(X^{1/3+o(1)}\) integer pairs. These slice statements can equivalently be justified by finitely many fixed intervals outside an arbitrarily small interval at zero, then sending the mesh to zero. This proves the raw moment bound.

Finally let \(U(n)\) count unordered positive integral representations and set \(E_X=\{n\le X:U(n)\ge2\}\). Heath-Brown's bound for the Fermat cubic surface off its rational lines gives \(\sum_{n\in E_X} U(n)^2\ll_\epsilon X^{4/9+\epsilon}\). Every pair of distinct unordered positive representations gives a nondiagonal point. On the exceptional set interpolate this second moment with the raw \(b'\lambda\)-moment of \(D\), choosing \(b<b'<b_*\) and using \(D\le U\). The power savings space \(2/3-4/9\) remains positive uniformly for \(2\le k\le b\lambda\). For \(k=1\) use the same second moment directly. Outside \(E_X\), \(D=U\) is either zero or one. Counting unordered lattice points beneath \(u^3+v^3\le X\) gives the stated area main term and \(O(X^{1/3})\) boundary error. [Heath-Brown, *The density of rational points on cubic surfaces*, Theorem 1](https://doi.org/10.4064/aa-79-1-17-30) · [Earlier growing moments for \(U(n)\)](../../notes/moments.md)

As an integer check, direct enumeration through \(8{,}500{,}000\) gives \(18{,}236\) represented integers, \(140\) with two or more unordered positive representations, and \(84\) with two or more distinct denominators. The first of the latter is \(4104=19\cdot6^3=2^3+16^3=9^3+15^3\), with denominators \(3\) and \(2\). The incidence inequality (2) held on each of the repeated fibers. These checks illustrate the difference in the two counts; the moment and coefficient bounds above follow from the proofs.

## An all-order upper bound for the squared-lcm moments

With \(x_0,a_0,c_0\) as in (5) and (10), put \(b_{\mathrm w}=c_0+2/a_0=4.4657152160\ldots\). Then
\[
 \limsup_{k\to\infty}\frac{\log\log\max(e^e,\mathcal M_k^{1/k})}{k}
        \le \frac1{b_{\mathrm w}}=0.22392829627\ldots .                   \tag{11}
\]
The unrestricted divisor moment gives coefficient \((\log2)/2=0.34657359027\ldots\). Indeed the Euler product for \(\sum_m\tau(m)^k/m^2\) splits at \(2\cdot 2^{k/2}\) as in (9), giving log at most \(O(2^{k/2}(k+1)\log(k+2))\). For the reverse rate, each prime \(p\le 2^{k/2}\) contributes a local factor at least two, and there are \(\gg 2^{k/2}/k\) such primes.

For \(0<b<b_{\mathrm w}\), the dyadic weighted sum satisfies
\[
 \sum_{X\le dm^3<2X}d^{-2}m^{-2}D_d(m)^k\ll_b X^{-\delta_b},
 \qquad 1\le k\le b\log\log X,                                          \tag{12}
\]
with some \(\delta_b>0\) and \(d\) cube-free. By monotonicity one may take \(b\) close to \(b_{\mathrm w}\) from below. On this interval \(d^{-2}m^{-2}=n^{-2/3}d^{-4/3}\). Write \(L=\log(2X),\ \lambda=\log L,\ x=\log d/L\), and subdivide \(x\) into intervals of arbitrarily small fixed width as above.

For \(x\ge x_0\) apply (6) at \(c<c_0,\ \sigma<2/3\). Use (4) to pay for the remaining factor \(D^{(b-c)\lambda}\), extracting \(L^{\sigma\omega(d)}\) already covered by the sieve. Since \(\omega(d)\le(x+o(1))L/\lambda\), the resulting upper exponent of \(X\) on a slice is
\[
          -4x/3+x\max\{0,(b-c)A(x)-\sigma\}.
\]
It is uniformly negative after taking \(c,\sigma\) sufficiently close to their endpoints: \(A(x)\le a_0\) and \((b-c_0)a_0<2\). The strict margin also absorbs the arbitrarily small fixed errors in (4) and in the partition.

For \(0<x\le x_0\), use the preceding integer-pair estimate \(E_b(x)\), which holds at each fixed \(b\) before optimization. After multiplying by the dyadic weight, its exponent is \(E_b(x)-2/3-4x/3\). The branch with the first entry of the maximum is negative. The second branch is negative whenever
\[
                b<\frac1{\log2}+\frac{1+5x}{3xA(x)} .
\]
The right side decreases on \((0,x_0]\): the derivative of \((1+5x)/(xA(x))\) has the sign of \(-A(x)+(1+5x)/(2(1+\sqrt x))\), which is negative since \(A(x)\ge a_0>1.26\) and \(x_0<0.155\). The right side at \(x_0\) equals \(b_{\mathrm w}\) by (5). The exponent tends to \(-1/3\) at zero, also directly from the small-core packing and integer-pair count. Thus the bound is uniformly negative here as well. This proves (12).

Expanding the ordinary moment and summing \(m^{-2}\) over multiples of each tuple lcm yields exactly
\[
                 \zeta(2)\mathcal M_k=\sum_{d,m}d^{-2}m^{-2}D_d(m)^k .
\]
For fixed \(b<b_{\mathrm w}\) cut the sum at \(Y_k=\exp(\exp(k/b))\). On \(n\ge Y_k\), (12) sums to \(O_b(Y_k^{-\delta_b})\) over the intervals starting at \(2^jY_k,\ j\ge0\). On \(n<Y_k\), \(D_d(m)\le m\le Y_k^{1/3}\), and the unweighted mass \(\sum_{d,m}d^{-2}m^{-2}\) is finite. Taking the \(k\)-th root and two logarithms gives an upper bound \(k/b+O_b(1)\) for the numerator in (11). Let \(b\uparrow b_{\mathrm w}\).

Equation (11) controls the exact sequence at every order. Its upper bound on \(\mathcal M_k^{1/k}\) is double exponential in \(k\). Bounding that root by a fixed power of \(k\), as required by (1), remains open for unbounded rank and diffuse denominators.

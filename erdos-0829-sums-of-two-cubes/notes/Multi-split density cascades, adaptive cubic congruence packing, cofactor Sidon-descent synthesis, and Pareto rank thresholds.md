# Multi-split density cascades, adaptive cubic congruence packing, cofactor Sidon-descent synthesis, and Pareto rank thresholds

This note establishes four unconditional, cross-disciplinary tightenings of existing bottlenecks in the Erdős 829 program, combining Poisson–Dirichlet joint prime-factor statistics, exact quadratic convexity of the symmetric-tensor barrier, an algebraic sum-of-squares cubic congruence packing lemma, generating-function saddle optimization, parity-split \(3\)-descent coupled with \(\mathbb F_2^s\) Sidon quotients, Pareto optimization on the Schur–Ternary–Spherical frontier, and exact discrete residue extremization.

All analytical identities, rational witnesses, finite-fiber verifications, and high-precision quadrature checks are independently certified by [check_density_packing_runge_pareto.mjs](../code/check_density_packing_runge_pareto.mjs).

---

## 1. Crossing two-thirds certified square-free density via multi-split and mixed-\(s\) cascades

In [Large prime factors in primitive cube sums](Large%20prime%20factors%20in%20primitive%20cube%20sums.md) and [Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#13-pushing-certified-square-free-density-past-50), the single-prime threshold \(p\ge N^{\delta_*}\) (\(\delta_*=1-1/\sqrt3=0.42264973\ldots\)) together with one inert prime \(p\equiv 2\bmod 3\) in \(s=a+b\) and one split prime \(q\equiv 1\bmod 3\) in \(Q=a^2-ab+b^2\) above \(N^{1/3}\) certified the logarithmic Erdős bound on a limiting fraction
\[
\log\!\left(1+\frac1{\sqrt3}\right)+0.06545356\ldots = 0.52119995\ldots \quad (52.12\%)
\]
of distinct represented square-free integers \(N\le X\).

We lift this certified limiting fraction past \(\mathbf{2/3}\) to \(\mathbf{67.50\%}\) using two pointwise disjoint mechanisms:
1. **\(k\)-split \(\Phi\)-cascades inside \(Q\) (\(k=2,3,4,5\)) with all primes \(\le N^{1/3}\):** We push multi-prime split splitting in \(Q\) up to \(k=5\) split primes, all constrained to \(\le N^{1/3}\).
2. **All-residue primes dividing \(s=a+b\) (`p \equiv 1` or `2 \bmod 3`):** In the complement where \(Q\) contains a split prime \(q\in(N^{1/3},N^{\delta_*}]\), a prime \(p\equiv 1\bmod 3\) dividing \(s=a+b\) is just as effective as an inert prime \(p\equiv 2\bmod 3\): across any other representation \((a',b')\) of the same \(N\), either \(p\mid s'\) (putting \(p\) into neutral weight \(a_0\)) or \(p\mid Q'\) (raising total nonneutral weight above \(1/2\), where \(\Phi(c,a_0)\ge c>1/2\) unconditionally for all \(a_0\)). Including both residue classes mod \(3\) doubles the one-prime \(s\)-stratum and quadruples the two-prime \(s\)-stratum, while adding a disjoint three-prime \(s\)-stratum.

### 1.1 Exact \(\Phi\)-minimum lemma across neutrality partitions

For weights \(v_1,\ldots,v_k>0\) with sum \(c_0=\sum_{i=1}^k v_i\le 2/3\) and a background neutral weight \(a_{\mathrm{ex}}\ge 0\), recall from [Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#11-multi-prime-forced-nonneutral-bound-and-exact-joint-endpoint) the symmetric-tensor barrier
\[
\Phi(c,a_0) = c + \frac{(c-3a_0)^2}{4(1-c)}\qquad (0\le c<1,\ a_0\in[0,1/3]).
\]

**Lemma 1 (Clipping and monotonicity).**
1. For fixed \(c\in[0,1)\) and \(a_0\in[a_{\min},a_{\max}]\), \(\Phi(c,a_0)\) is convex quadratic in \(a_0\) with unique unconstrained minimum at \(a_0=c/3\) (where \(\Phi(c,c/3)=c\)). Hence \(\min_{a_0\in[a_{\min},a_{\max}]}\Phi(c,a_0)\) is attained at \(\operatorname{clip}(c/3,a_{\min},a_{\max})\).
2. Whenever \(c\ge\frac12+\eta\), we have \(\Phi(c,a_0)\ge c\ge\frac12+\eta\) for every \(a_0\in\mathbb R\).
3. On \(0\le x\le 1/3\), \(\beta(x)=1-2x-\sqrt{\tfrac13-2x+4x^2}\) is strictly decreasing from \(\beta(0)=\delta_*\) through \(\beta(1/6)=1/3\), \(\beta(2/9)=(5-\sqrt7)/9=0.261583\ldots\), \(\beta(v_{\min,2})=v_{\min,2}\), down to \(\beta(1/3)=0\), where
\[
v_{\min,2}=\frac{2-\sqrt{2/3}}{5}=0.23670068\ldots
\]

*Proof.* Part (1) follows from \(\partial_{a_0}\Phi(c,a_0)=-3(c-3a_0)/(2(1-c))\) and \(1-c>0\). Part (2) holds because \((c-3a_0)^2/(4(1-c))\ge 0\). For part (3),
\[
\beta'(x)=-2+\frac{1-4x}{\sqrt{\frac13-2x+4x^2}}<0\iff (1-4x)^2<4\!\left(\tfrac13-2x+4x^2\right)\iff 1<\tfrac43,
\]
and direct substitution checks \(\beta(1/6)=\frac23-\frac13=\frac13\) and \(\Phi(2v,v)=2v+\frac{v^2}{4(1-2v)}=\frac12\iff 15v^2-12v+2=0\). \(\square\)

**Lemma 2 (Multi-split thresholds for \(k\le 5\)).** Set
\[
v_{\min,2}=\frac{2-\sqrt{2/3}}{5},\qquad v_{\min,3}=\frac16,\qquad v_4=\frac2{15},\qquad v_5=\frac19.
\]
Suppose \(N>2\) has \(k\in\{2,3,4,5\}\) distinct split primes \(q_1,\ldots,q_k\) with normalized weights \(v_i=\log q_i/\log N\ge v_k^*+\eta\) (where \(v_2^*=v_{\min,2}, v_3^*=1/6, v_4^*=2/15, v_5^*=1/9\)). Then in every representation \((a',b')\) of \(N\) having neutral weight \(a_0\le 1/3\) (and total neutral weight from \(\{q_i\}\) plus any background inert/ramified weight \(a_{\mathrm{ex}}\ge 0\)), one has \(\Phi(c,a_0)\ge\frac12+c_k\eta\) for a constant \(c_k>0\), and consequently \(M(N)=O_{\eta,k}(1)\) (and \(P_d(q)=O_{\eta,k}(1)\)).

*Proof.* In any orientation/neutrality cell of \((a',b')\), partition \(\{q_1,\ldots,q_k\}\) into \(k_s\) primes dividing \(s'\) and \(k-k_s\) primes dividing \(Q'\). Necessarily \(k_s v_k^*\le a_0\le 1/3\), and if \(a_{\mathrm{ex}}>1/3-k_s v_k^*\), wait: if total \(M_0'>(N/27)^{1/3}\), Theorem 1 of [Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#11-multi-prime-forced-nonneutral-bound-and-exact-joint-endpoint) already gives \(M(N)=O(1)\); otherwise \(a_0\in[k_s v_k^*,1/3]\). Set \(w_0=\sum_{i=1}^k v_i\ge k(v_k^*+\eta)\) and \(c=w_0+a_{\mathrm{ex}}\). If \(c\ge 1/2+\eta/2\), Lemma 1(2) gives \(\Phi\ge 1/2+\eta/2\). For \(c\le 1/2+\eta/2\), each \(k_s\) satisfies \(k_s v_k^*\le 1/3\):
- For \(k=2\) (`k_s\in\{0,1\}`): at \(k_s=0\), \(c\ge 2v_{\min,2}=0.473401>\delta_*\) (`\Phi>1/2+0.038`); at \(k_s=1\), \(a_0\ge v_i\ge v_{\min,2}+\eta\) and \(c\ge v_i+v_{3-i}\). Since \(\partial_c\Phi\ge 3/4\) and \(\partial_{a_0}\Phi(2v_{\min,2},v_{\min,2})=\frac{3v_{\min,2}}{2(1-2v_{\min,2})}>0\), we have \(\Phi(c,a_0)\ge \Phi(2v_{\min,2}+2\eta, v_{\min,2}+\eta)=\frac12+\Omega(\eta)\).
- For \(k=3\) (`k_s\in\{0,1,2\}`): at \(k_s=0\), \(c\ge 3/6=1/2\); at \(k_s=1\), \(c\ge 1/2+3\eta\) and \(a_0\ge 1/6\), giving \(\Phi\ge c\ge 1/2+3\eta\); at \(k_s=2\), \(a_0\ge 1/3+2\eta\) is impossible unless \(a_0>1/3\).
- For \(k=4\) (`k_s\in\{0,1,2\}`): \(c\ge 4(2/15)=8/15=0.533333>1/2\) already at \(\eta=0\), so \(\Phi\ge c\ge 8/15\) unconditionally across all \(k_s\)! (The sharpest value \(\Phi(8/15,2/15)=\frac8{15}+\frac{(2/15)^2}{4(7/15)}=\frac{19}{35}=0.542857\ldots\))
- For \(k=5\) (`k_s\in\{0,1,2,3\}`): \(c\ge 5(1/9)=5/9=0.555556>1/2\), so \(\Phi\ge c\ge 5/9\) unconditionally across all \(k_s\)!

Summing over the at most \(3^k\) neutrality/orientation cells gives \(M(N)=O_{\eta,k}(1)\). \(\square\)

### 1.2 Eight pointwise disjoint strata above \(67.5\%\)

Fix \(\eta\in(0,10^{-3})\) small, write \(H=\log N\) for \(N=a^3+b^3\le X\), \(s=a+b\le(4N)^{1/3}\), \(Q=a^2-ab+b^2\le N^{2/3}\), and define the following **eight** measurable events on primitive pairs \((a,b)\) (`\gcd(a,b)=1`, \(1\le a<b\)) with \(N\le X\):

1. **`S_0` (Large single prime):** \(N\) has a prime factor \(p>N^{\delta_*+\eta}\). Limiting density: \(R_0=\log(2/(3\delta_*))+O(\eta)=0.45574639\ldots\)
2. **`S_{2,\le}` (Two large split primes in \(Q\) below \(N^{1/3}\)):** \(Q\) has two distinct split primes \(N^{v_{\min,2}+\eta}<q_1<q_2\le N^{1/3}\) with \(q_1q_2\le N^{2/3-\eta}\).
   - *Disjoint from `S_0`:* \(q_1,q_2\le N^{1/3}<N^{\delta_*}\), \(Q/(q_1q_2)<N^{2/3-2v_{\min,2}}=N^{0.193265\ldots}<N^{\delta_*}\), and \(s<2N^{1/3}<N^{\delta_*}\).
3. **`S_3` (Three split primes in \(Q\)):** \(Q\) has three distinct split primes \(N^{1/6+\eta}<q_1<q_2<q_3\le N^{\delta_*}\) with \(q_2\le N^{v_{\min,2}}\) and \(q_1q_2q_3\le N^{2/3-\eta}\).
   - *Pointwise disjoint from `S_0,S_{2,\le}`:* \(q_1+q_2>1/3\) in log-weight forces \(q_3<N^{1/3}\) (and \(Q/(q_1q_2q_3)<N^{1/6}\)), while \(q_2\le N^{v_{\min,2}}\) guarantees at most one prime of \(Q\) exceeds \(N^{v_{\min,2}}\).
4. **`S_4` (Four split primes in \(Q\)):** \(Q\) has four distinct split primes \(N^{2/15+\eta}<q_1<q_2<q_3<q_4\le N^{\delta_*}\) with \(q_2\le N^{1/6}\), \(q_3\le N^{v_{\min,2}}\), and \(\prod_{i=1}^4 q_i\le N^{2/3-\eta}\).
   - *Pointwise disjoint from `S_0,S_{2,\le},S_3`:* \(q_1q_2q_3>N^{2/5}\) forces \(q_4<N^{4/15}<N^{1/3}\); \(q_2\le N^{1/6}\) leaves at most two primes \(>N^{1/6}\); \(q_3\le N^{v_{\min,2}}\) leaves at most one prime \(>N^{v_{\min,2}}\).
5. **`S_5` (Five split primes in \(Q\)):** \(Q\) has five distinct split primes \(N^{1/9+\eta}<q_1<\cdots<q_5\le N^{\delta_*}\) with \(q_2\le N^{2/15}\), \(q_3\le N^{1/6}\), \(q_4\le N^{v_{\min,2}}\), and \(\prod_{i=1}^5 q_i\le N^{2/3-\eta}\).
   - *Pointwise disjoint from `S_0,S_{2,\le},S_3,S_4`:* \(q_1q_2q_3q_4>N^{4/9}\) forces \(q_5<N^{2/9}<N^{1/3}\); \(q_2\le N^{2/15},q_3\le N^{1/6},q_4\le N^{v_{\min,2}}\) rule out `S_4,S_3,S_{2,\le}`.
6. **`S_{1,s}` (One large non-3 prime in \(s\) and one split prime above \(N^{1/3}\) in \(Q\)):** \(s\) has a prime \(p_1\ne 3\) (either \(p_1\equiv 1\) or \(p_1\equiv 2\bmod 3\)) with \((4N)^{1/6}<p_1\le N^{1/3}\), and \(Q\) has a split prime \(q\in(N^{1/3+\eta},N^{\delta_*}]\) with \(p_1q\le N^{2/3-\eta}\) and \(\log q/H\ge\beta(\log p_1/H)+\eta\).
7. **`S_{2,s}` (Two medium non-3 primes in \(s\) and one split prime above \(N^{1/3}\) in \(Q\)):** \(s\) has two distinct primes \(p_1,p_2\ne 3\) with \(N^{1/9+\eta}<p_1<p_2\le N^{1/6}\), \(p_1p_2\le N^{1/3}\), and \(Q\) has a split prime \(q\in(N^{1/3+\eta},N^{\delta_*}]\) with \(p_1p_2q\le N^{2/3-\eta}\) and \(\log q/H\ge\beta(\log(p_1p_2)/H)+\eta\).
8. **`S_{3,s}` (Three primes in \(s\) and one split prime above \(N^{1/3}\) in \(Q\)):** \(s\) has three distinct primes \(p_1<p_2<p_3\) (`\ne 3`) with \(p_1>N^{1/12+\eta}\), \(p_2\le N^{1/9}\), \(p_3\le N^{1/6}\), \(p_1p_2p_3\le N^{1/3}\), and \(Q\) has a split prime \(q\in(N^{1/3+\eta},N^{\delta_*}]\) with \(p_1p_2p_3q\le N^{2/3-\eta}\) and \(\log q/H\ge\beta(\log(p_1p_2p_3)/H)+\eta\).

**Theorem 1 (Certified density above \(67.5\%\)).** Every integer \(N\) realized by a pair in \(\bigcup_{\alpha} S_\alpha\) satisfies \(P_d(q_N)=O_\eta(1)\). All eight strata \(S_0, S_{2,\le}, S_3, S_4, S_5, S_{1,s}, S_{2,s}, S_{3,s}\) are pointwise disjoint (on distinct pairs, and after Heath-Brown's \(O_\epsilon(X^{4/9+\epsilon})\) coincidence transfer, on distinct square-free represented integers \(N\le X\)). Letting \(\eta\to 0^+\), the certified limiting fraction of distinct represented square-free integers \(N\le X\) is at least
\[
R_0 + R_{2,\le} + R_3 + R_4 + R_5 + R_{1,s} + R_{2,s} + R_{3,s} = \mathbf{0.675018\ldots} > \frac23,
\]
with individual certified stratum contributions:
- \(R_0 = \log(1+1/\sqrt3) = 0.455746\ldots\),
- \(R_{2,\le} = 0.058601\ldots\), \(R_3 = 0.014733\ldots\), \(R_4 = 0.000863\ldots\), \(R_5 = 0.000033\ldots\),
- \(R_{1,s} = 0.130907\ldots\), \(R_{2,s} = 0.013172\ldots\), \(R_{3,s} = 0.000962\ldots\)

*Proof.* We already verified disjointness among \(S_0, S_{2,\le}, S_3, S_4, S_5\), and all three strata \(S_{1,s}, S_{2,s}, S_{3,s}\) have a split prime \(q>N^{1/3}\) dividing \(Q\), making them pointwise disjoint from \(S_{2,\le}, S_3, S_4, S_5\) (whose primes in \(Q\) all lie below \(N^{1/3}\)) and from \(S_0\) (since \(Q/q<N^{1/3}<N^{\delta_*}\) and \(s<2N^{1/3}<N^{\delta_*}\)). Among the \(s\)-strata: in \(S_{1,s}\), \(s/p_1<(4N)^{1/6}\), forbidding any second prime \(> (4N)^{1/6}\) and forcing \(s/p_1<N^{2/9}\), so \(s\) cannot contain two primes \(>N^{1/9}\) (`\notin S_{2,s}`) nor three primes \(>N^{1/12}\) (`\notin S_{3,s}`); in \(S_{2,s}\), \(s/(p_1p_2)<4^{1/3}N^{1/9-2\eta}<N^{1/9}\) (for large \(N\)), leaving zero third prime \(>N^{1/9}\) and (by \(p_2\le N^{1/6}\)) zero prime \(>N^{1/6}\), while \(S_{3,s}\) has \(p_2\le N^{1/9}\) and hence at most one prime \(>N^{1/9}\) (`\notin S_{2,s}`).

To verify \(M(N)=O_\eta(1)\) on \(S_{k,s}\) (`k\in\{1,2,3\}`) even when one or more of the \(p_i\in s\) satisfy \(p_i\equiv 1\bmod 3\): in any other representation \((a',b')\) of \(N\), since \(q>N^{1/3}\), \(q\) must divide \(Q'\) (`2` orientation classes), while each split prime among \(p_1,\ldots,p_k\) either divides \(s'\) or \(Q'\) (at most \(3^k\) orientation/neutrality cells total). Let \(S'\subseteq\{1,\ldots,k\}\) index the primes of \(\{p_1,\ldots,p_k\}\) remaining in \(s'\), and \(a_0=a_{\mathrm{ex}}+\sum_{i\in S'} u_i\) (where \(u_i=\log p_i/H\)), with total weight \(c=a_{\mathrm{ex}}+\sum_{i=1}^k u_i+v\).
- If \(S'=\{1,\ldots,k\}\), then \(a_0\ge\sum_{i=1}^k u_i\), and since \(\beta\) is decreasing (Lemma 1(3)), \(v\ge\beta(\sum u_i)+\eta\ge\beta(a_0)+\eta\), giving \(\Phi(c,a_0)\ge\frac12+\frac34\eta\).
- If \(S'\ne\{1,\ldots,k\}\) (which can occur only when at least one \(p_i\equiv 1\bmod 3\) moves to \(Q'\)):
  - At \(k=1\), \(S'=\emptyset\), so \(c\ge u_1+v>1/6+1/3+\eta=1/2+\eta\).
  - At \(k=2\), \(c\ge u_1+u_2+v>1/9+1/9+1/3+\eta=5/9+\eta>1/2+\eta\).
  - At \(k=3\), \(c\ge u_1+u_2+u_3+v>3/12+1/3+\eta=7/12+\eta>1/2+\eta\).
In every moved case, Lemma 1(2) immediately gives \(\Phi(c,a_0)\ge c>\frac12+\eta\), yielding \(M(N)=O_\eta(1)\).

For the asymptotic density count in each stratum, each choice of primes \(p_1,\ldots,p_r\mid s\) (each \(p_i\ne 3\), weight \(\frac1p\)) and split ideals \(\mathfrak q_1,\ldots,\mathfrak q_m\) above \(q_1,\ldots,q_m\equiv 1\bmod 3\) dividing \(Q\) (weight \(2\cdot\frac{1}{2q}=\frac1q\) after summing both conjugate ideals) constrains \((a,b)\in[1,T]^2\) (\(T=X^{1/3}\)) to a sublattice of covolume \(D=\prod p_i\prod q_j\le X^{2/3-\eta}=T^{2-3\eta}\). Hence the tiling error is \(\sum_{D\le T^{2-3\eta}}(T/\sqrt D+1)=O(T^{2-3\eta/2}(\log T)^{r+m})=o(T^2)\). By Mertens' theorem (full density \(1\) across non-\(3\) primes dividing \(s\), since all \(2^r\) mod-\(3\) combinations of \(\{1,2\}^r\) contribute \((1/2)^r\cdot 2^r=1\), and density \(2\cdot\frac12=1\) for each split prime dividing \(Q\)), the Poisson–Dirichlet integrals match the stated values. Transferring via square-free sieving and Heath-Brown's \(O_\epsilon(X^{4/9+\epsilon})\) bound for pairs with \(M(N)\ge 2\) completes the proof. \(\square\)

---

## 2. Adaptive-shell cubic congruence packing and saddle optimization

We substantially tighten both the universal short-interval congruence bound (Eq. (9)) and the prescribed-support exponential bound (Eqs. (1) & (5)) of [Prime divisors and multiplicative rank of the summands](Prime%20divisors%20and%20multiplicative%20rank%20of%20the%20summands.md).

### 2.1 Slashing Eq. (9) by \(13.6\times\): from \(272/\delta\) down to \(20/\delta\)

Recall from [Prime divisors, eq. (11)](Prime%20divisors%20and%20multiplicative%20rank%20of%20the%20summands.md#a-lower-bound-for-the-least-common-multiple-of-any-chosen-summands) that for any collection of \(M\) oriented primitive pairs \(x_i^3+y_i^3=N\) (`H=N^{1/3}`), setting \(L=\operatorname{lcm}_i(x_i)=L_b L_u\), \(\Lambda=\log(L_b L_u^{1/3})\), \(\lambda=\Lambda/\log H\in(0,1)\), and \(\delta=1-\lambda\in(0,1)\), at most one pair can satisfy \(x_i\le H^{2/3}\), while any nonempty subcollection lying in \(H^\alpha\le x_i\le H^\beta\) (`2/3\le\alpha\le\beta\le 1`) has cardinality \(M'\) satisfying
\[
M'\left(\frac{\alpha^2}{1-\delta}-(3\beta-2)\right)\le 2. \tag{1}
\]

**Theorem 2 (Exact sum-of-squares cubic congruence packing).**
For every collection of \(M\ge 2\) distinct oriented positive primitive pairs \(x_i^3+y_i^3=N\), with \(L=\operatorname{lcm}_i(x_i)=L_b L_u\) (`L_b` supported on \(3\) and primes \(\equiv 1\bmod 3\), `L_u` on primes \(\equiv 2\bmod 3\)),
\[
L_b^3 L_u > N^{\,1 - \frac{20}{M-1}}.\tag{2}
\]
Equivalently, if \(L_b^3 L_u\le N^{1-\delta}\) with \(0<\delta\le 1\), then strictly \(M<1+20/\delta\), cutting the constant \(272\) in [Prime divisors, eq. (9)](Prime%20divisors%20and%20multiplicative%20rank%20of%20the%20summands.md#a-lower-bound-for-the-least-common-multiple-of-any-chosen-summands) by a factor of \(13.6\). (Optimizing the geometric step ratio numerically to \(c=11/50\) pushes the bound slightly further to \(M\le 1+19.75/\delta\).)

*Proof.* If \(\delta=1\), then \(L_b L_u^{1/3}=1\), forcing \(x_i=1\) for all \(i\), so \(M\le 1\), contradicting \(M\ge 2\). Assume therefore \(\delta\in(0,1)\) and set \(\lambda=1-\delta>0\). Put aside the at most one pair with \(x_i\le H^{2/3}\), and map the remaining pairs to \(w=1-(\log x_i)/\log H\in[0,1/3)\).

Choose the geometric shell step \(c=1/5\): define \(u_0=0\) and recursively
\[
u_{k+1}=\min\!\left(\frac13,\, u_k+\frac{u_k+\delta}{5}\right) \qquad (k=0,1,2,\ldots,K).
\]
Notice \(u_k+\delta=(6/5)^k\delta\) on every step prior to truncation, and because \(u_k+\delta\) grows strictly exponentially, \([0,1/3)\) is covered by finitely many shells \([u_k,u_{k+1})\). On the \(k\)-th shell, put \(\beta_k=1-u_k\) and \(\alpha_k=1-u_{k+1}\ge 2/3\). The denominator in (1), scaled by \(1-\delta\), is
\[
D_k := \alpha_k^2 - (1-\delta)(3\beta_k - 2) = (1-u_{k+1})^2 - (1-\delta)(1-3u_k).
\]
Since \(u_{k+1}\le u_k+\frac{u_k+\delta}{5}\le 1\), we have \((1-u_{k+1})^2\ge\left(1-u_k-\frac{u_k+\delta}{5}\right)^2\). Expanding directly yields the exact algebraic identity:
\[
\left(1 - u_k - \frac{u_k+\delta}{5}\right)^2 - (1-\delta)(1-3u_k)
= \frac{3}{5}(1-\delta)(u_k+\delta) + \left(\frac{4\delta-6u_k}{5}\right)^2.
\]
(Indeed, expanding both sides in \(u_k\) and \(\delta\) gives \(\frac35(u_k+\delta)+\frac{36}{25}u_k^2-\frac{63}{25}u_k\delta+\frac{1}{25}\delta^2\).) Because \(\left(\frac{4\delta-6u_k}{5}\right)^2\ge 0\) for all real \(u_k,\delta\)—requiring zero separate handling of the truncated final step!—we obtain unconditionally for every \(k\ge 0\):
\[
D_k \ge \frac{3}{5}(1-\delta)(u_k+\delta) > 0.
\]
By (1), the \(k\)-th shell \([u_k,u_{k+1})\) therefore contains at most
\[
M_k \le \frac{2(1-\delta)}{D_k} \le \frac{10}{3(u_k+\delta)} = \frac{10}{3\delta}\left(\frac56\right)^k
\]
pairs. Summing over all finite shells \(0\le k\le K\) (which strictly omits the infinite positive tail \(k>K\)),
\[
M \le 1 + \sum_{k=0}^K M_k < 1 + \sum_{k=0}^\infty \frac{10}{3\delta}\left(\frac56\right)^k = 1 + \frac{10}{3\delta}\cdot 6 = 1 + \frac{20}{\delta}.
\]
Setting \(\delta = 20/(M-1)\) (or noting that \(\delta\le 20/(M-1)\) is impossible) yields \(L_b^3 L_u = H^{3(1-\delta)} = N^{1-\delta} > N^{1-20/(M-1)}\). \(\square\)

### 2.2 Saddle-point generating function optimization for Eqs. (1) and (5)

In [Prime divisors, eqs. (1) & (5)](Prime%20divisors%20and%20multiplicative%20rank%20of%20the%20summands.md#a-covering-by-divisors), choosing \(t=1/4\) in the generating function \(t^{-m}(1-t)^{-s}(1+2t)^{c(S)}\) gave \(M\le 2(8/3)^s(3/2)^{c(S)}\le 2\cdot 4^s\).

**Proposition 3 (Optimal saddle bound for prescribed summand support).**
For any set \(S\) of \(s\ge 1\) rational primes with \(\alpha:=c(S)/s\in[0,1]\) (`c(S)=\#\{p\in S:p\equiv 1\bmod 3\}+\mathbf 1_{3\in S}`), and more generally for the combined bound [Prime divisors, eq. (5)](Prime%20divisors%20and%20multiplicative%20rank%20of%20the%20summands.md#a-polynomial-bound-in-the-rank-of-one-coordinate) with \(w:=m/s\in(0,\infty)\) (`m=\lceil s/(9\epsilon)\rceil`), the unique minimizer \(t_*=t_*(\alpha,w)\in(0,1)\) of \(g(t)=t^{-w}(1-t)^{-1}(1+2t)^\alpha\) satisfies the quadratic equation
\[
2(1+w-\alpha)\,t^2 + (1+2\alpha-w)\,t - w = 0.
\]
In particular, for [Prime divisors, eq. (1)](Prime%20divisors%20and%20multiplicative%20rank%20of%20the%20summands.md#one-summand-with-prescribed-prime-support) (`w=1/2`, \(m=\lceil s/2\rceil\le (s+1)/2\)):
1. At \(\alpha=1/2\) (`c(S)=s/2`), the saddle equation is \(4t^2+3t-1=0\), recovering \(t_*=1/4\) and confirming sharpness of \(C_*=\log(4\sqrt6/3)=1.18356\ldots\) in Eq. (2).
2. At \(\alpha=1\) (worst-case all split/\(3\) support, replacing \(2\cdot 4^s\)): \(2t^2+5t-1=0\), giving
   \[
   t_*(1)=\frac{\sqrt{33}-5}{4}=0.18614066\ldots,\qquad
   M\le t_*(1)^{-1/2}\,\big(3.9081674\ldots\big)^s < 2.3178\,(3.90817)^s,
   \]
   strictly improving \(2\cdot 4^s\) for all \(s\ge 7\) (`55754 < 65536` at \(s=8\)).
3. At \(\alpha=0\) (all-inert support, replacing \(2(8/3)^s\)): \(6t^2+t-1=0\), giving
   \[
   t_*(0)=\frac13,\qquad M\le \sqrt3\,\left(\frac{3\sqrt3}{2}\right)^s = \sqrt3\,(2.5980762\ldots)^s,
   \]
   strictly improving \(2(8/3)^s\) for **every** \(s\ge 1\).

*Proof.* Differentiating \(\log g(t) = -w\log t - \log(1-t) + \alpha\log(1+2t)\) gives
\[
\frac{g'(t)}{g(t)} = -\frac{w}{t} + \frac{1}{1-t} + \frac{2\alpha}{1+2t}
= \frac{2(1+w-\alpha)t^2 + (1+2\alpha-w)t - w}{t(1-t)(1+2t)}.
\]
Since \(t(1-t)(1+2t)>0\) on \((0,1)\) and the numerator takes value \(-w<0\) at \(t=0\) and \(3>0\) at \(t=1\), it has a unique root \(t_*\in(0,1)\), minimizing \(g(t)\). Since \(m=\lceil s/2\rceil\le s/2+1/2\) and \(t_*<1\), \(t_*^{-m}(1-t_*)^{-s}(1+2t_*)^{c(S)}\le t_*^{-1/2} g(t_*)^s\). Direct evaluation at \(\alpha=1,1/2,0\) gives all three claims. \(\square\)

---

## 3. Runge + parity-split 3-descent + Sidon-quotient synthesis

In [Tame critical values and clustered cube multipliers, line 55](Tame%20critical%20values%20and%20clustered%20cube%20multipliers.md), for clustered cube multipliers \(N=M\prod_{i=1}^{3k}(t+c_i)^3\) (`M\ge 1` cube-free, \(M\ne 2\), \(0\le c_1<\cdots<c_{3k}\le B\), \(t+c_i\) positive prime powers coprime to \(3M\), and \(t>(6000ekBC^4)^{12k}\) with \(C=M^2+4M\)), the small-cofactor regime (all primes dividing \(M\) satisfying \(p\le 2k\)) was bounded using \(r_M\le 2\omega(M)+2\) and modulo-doubling injection by \(O(2^{2\pi(2k)+2})=O(4^{\pi(2k)})=\exp(1.38629\,\pi(2k))\).

By synthesizing Runge's polynomial exclusion, exact parity-split \(3\)-descent rank from [Completing dense split cores, eq. (1)](completing%20dense%20split%20cores.md), and the universal \(\mathbb F_2^s\) Sidon-quotient bound of [Sidon-quotient rank bounds, Theorem 1](Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md#1-universal-23s4-rank-bounds-via-sidon-quotients-and-gowers-u3-norms), we cut the small-cofactor exponent by **\(43.75\%\)** unconditionally:

**Theorem 4 (Clustered cube-cofactor Sidon–descent bound).**
Let \(N=M\prod_{i=1}^{3k}(t+c_i)^3\) with \(M\ge 1\) cube-free, \(M\ne 2\), \(k\ge 1\), \(0\le c_1<\cdots<c_{3k}\le B\), \(t+c_i\) positive prime powers coprime to \(3M\), and \(t>(6000kBC^4)^{12k}\) (`C=M^2+4M`). Let \(\omega_+(M)\) and \(\omega_-(M)\) count the distinct prime factors of \(M\) congruent to \(1\) and \(2\bmod 3\), respectively.
1. If some prime \(p>2k\) divides \(M\), then \(P(N)\le 2^{\omega(M)}\) by [Tame critical values, Theorem 1](Tame%20critical%20values%20and%20clustered%20cube%20multipliers.md).
2. If every prime \(p\mid M\) satisfies \(p\le 2k\), then \(P(N)\) satisfies
   \[
   P(N)\le \frac32\cdot 2^{\frac34\big(2\omega_+(M)+\omega_-(M)+\mathbf 1_{3\mid M}\big)}
   \le \frac{3\cdot 2^{3/4}}{2}\,2^{\frac34\big(2\pi(2k;3,1)+\pi(2k;3,2)\big)},
   \]
   and by the Prime Number Theorem in arithmetic progressions modulo \(3\),
   \[
   P(N) \le 2^{\big(\frac{9}{8}+o(1)\big)\pi(2k)} = O\!\left((2.18102+\epsilon)^{\pi(2k)}\right) = \exp\!\left((0.77979+o(1))\,\pi(2k)\right).
   \]
   Furthermore, if \(2\mid M\) or \(M\equiv\pm 2\pmod 9\), the leading constant improves from \(\frac32\cdot 2^{3/4}\) to \(0.8409\cdot 2^{3/4}\).

*Proof.* Put \(q=\prod_{i=1}^{3k}(t+c_i)\). Because each \(t+c_i\) is coprime to \(3M\) and \(M\) is cube-free, \(N=Mq^3\) has exact cube-free part \(d=M\). If \(M=1\), then \(N=q^3>2\) is a perfect cube and \(P_1(q)=0\) by Fermat's Last Theorem; assume henceforth \(M\ge 3\).

By [Completing dense split cores, eq. (1)](completing%20dense%20split%20cores.md) (applied with \(P=1\) and cube-free \(u=M\)), the Mordell–Weil rank \(r_M\) of \(F_M: x^3+y^3=Mz^3\) satisfies
\[
r_M \le 2\omega_+(M)+\omega_-(M)+\mathbf 1_{3\mid M}.
\]
Let \(\Gamma=\langle A\rangle\subset G_q\subset F_M(\mathbb Q)\) be the subgroup of rank \(s\le r_M\) generated by the \(P_M(q)\) primitive positive representations of \(N=Mq^3\). If \(s=0\), then \(G_q\) is trivial (`\Gamma=\{O\}`), since \(F_M(\mathbb Q)_{\mathrm{tors}}\) yields at most one primitive positive representation for \(M\ge 3\) (and zero for \(M=1,2\)) as noted in [Secants](secants.md#distinct-primitive-representations-modulo-doubling). If \(s\ge 1\), [Sidon-quotient rank bounds, Theorem 1](Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md#1-universal-23s4-rank-bounds-via-sidon-quotients-and-gowers-u3-norms) gives
\[
P(N)=P_M(q)\le \frac32\,2^{3s/4}\le \frac32\,2^{\frac34(2\omega_+(M)+\omega_-(M)+\mathbf 1_{3\mid M})}.
\]
When every prime \(p\mid M\) satisfies \(p\le 2k\), we have \(\omega_+(M)\le\pi(2k;3,1)\) and \(\omega_-(M)\le\pi(2k;3,2)\), while \(\mathbf 1_{3\mid M}\le 1\). By PNT in progressions modulo \(3\), \(\pi(2k;3,1)\sim\pi(2k;3,2)\sim\frac12\pi(2k)\), so
\[
\frac34\big(2\pi(2k;3,1)+\pi(2k;3,2)+1\big) = \left(\frac34\cdot\frac32 + o(1)\right)\pi(2k) = \left(\frac{9}{8}+o(1)\right)\pi(2k),
\]
with \(2^{9/8}=2.18101546\ldots\) and \(\frac{9}{8}\log 2=0.7797936\ldots\) Finally, if \(2\mid M\) then \(2\mid N\), and if \(M\equiv\pm 2\pmod 9\) then \((t+c_i,3)=1\implies q^3\equiv\pm 1\pmod 9\implies N=Mq^3\equiv\pm 2\pmod 9\), so Theorem 1(3) of [Sidon-quotient rank bounds](Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md#1-universal-23s4-rank-bounds-via-sidon-quotients-and-gowers-u3-norms) applies directly to cut the leading coefficient to \(0.8409\cdot 2^{3/4}\). \(\square\)

---

## 4. Schur–Ternary–Spherical Pareto thresholds and exact \(4/27\) rank offset

### 4.1 Optimizing Eq. (2) and the \(\sigma\ge 0.30\) Pareto frontier in `Rank and prime factors of large fibers`

In [Rank and prime factors of large fibers](rank%20and%20prime%20factors%20of%20large%20fibers.md) and [Explicit binary barrier closure](Explicit%20binary%20barrier%20closure%2C%20determinant-Aaltonen%20smooth%20bounds%2C%20and%20threshold-double%20splitting.md), any pair \((a,b)\) (`0\le b<a`) and ternary triple \((\beta,\tau,\gamma)\) (`\tau+\gamma<\beta<1/2`) obeying the Schur–Ternary–Spherical condition
\[
\Lambda_s(a,b)+\Lambda_q(\beta,\tau,\gamma) > \frac12,
\]
where
\[
\Lambda_s(a,b)=\frac{2(a-b)(1+a+b)}{(1+2a)\sqrt{a(1+a)}},\qquad
\Lambda_q(\beta,\tau,\gamma)=\frac{(\beta-2\tau)^2}{2\beta}+\frac{\sqrt2(\beta-\tau-\gamma)(1-\beta-\gamma)}{\sqrt{\beta(1-\beta)}},
\]
yields the binary-capacity pair \((A,B)\) via
\[
A = F_{\mathrm{sph}}(a)-F_{\mathrm{sph}}(b),\qquad B = H(\beta)+\beta\log 2-H(\tau,\gamma,1-\tau-\gamma)
\]
(`F_{\mathrm{sph}}(a)=(1+a)\log(1+a)-a\log a`, `H(x)=-x\log x-(1-x)\log(1-x)`), with top multiplicity exponent \(\kappa = 2A+B\), \(\lambda = \frac13\log(1+e^B)\), and forced lower thresholds at growth exponent \(\sigma\ge 0.30\):
\[
\alpha_{\min} = \frac{\sigma-\lambda}{\kappa-\lambda},\qquad
\frac{r_d}{X}\ge \frac{\sigma-\lambda+(\lambda-B)\alpha_{\min}}{A}.
\]

Evaluating along the exact constraint manifold \(\Lambda_s+\Lambda_q > 1/2\) sharpens both the universal constant \(\kappa\) and the Pareto trade-off at \(\sigma\ge 0.30\):

**Proposition 5 (Improved \(\kappa\) and \(\sigma\ge 0.30\) forced-twist / forced-rank thresholds).**
1. *(Minimum \(\kappa = 2A+B\))* At the rational witness \((a,b,\beta,\tau,\gamma)=(0.0112,\, 0.000089,\, 0.041,\, 0.0002,\, 0.0008)\), one has
   \[
   \Lambda_s + \Lambda_q = 0.5000016 > \frac12,\qquad A=0.0606520\ldots,\quad B=0.1911207\ldots,
   \]
   tightening \(\kappa = 2A+B\) in [Rank and prime factors, eq. (2)](rank%20and%20prime%20factors%20of%20large%20fibers.md) from \(0.313453\) to **`0.3124247`** (`< 0.312425`).
2. *(Pareto frontier at \(\sigma\ge 0.30\))* At the rational Pareto witness \((a,b,\beta,\tau,\gamma)=(0.013,\, 0.00017,\, 0.037,\, 0.0001,\, 0.0007)\), one has
   \[
   \Lambda_s+\Lambda_q = 0.5000965 > \frac12,\qquad A=0.0678950\ldots,\quad B=0.1771305\ldots,\quad \kappa=0.3129206\ldots,\quad \lambda=0.2618764\ldots,
   \]
   raising the forced cube-free divisor threshold and forced Mordell–Weil rank threshold for every large fiber \(R(n)\ge (\log 2n)^{\sigma}\) (`\sigma=0.30`) from \(d\ge n^{0.727077-o(1)}\), \(r_d\ge 1.45415 X\) up to
   \[
   d \ge n^{\mathbf{0.746874}-o(1)},\qquad r_d \ge \mathbf{1.493748}\,X.
   \]

### 4.2 Exact \(4/27\) additive rank offset in `Estimate B mixed-scale closure` Theorem 3(1)

In [Estimate B mixed-scale closure, Theorem 3(1)](Estimate%20B%20mixed-scale%20closure%2C%20prime-support%20decoupling%2C%20and%20lattice-subgroup%20barriers.md), the weighted degree-elevation exponent
\[
E(r,k) = \frac{r^2(r+2)}{4(r+2k)(r+1-k)} \qquad (r\ge 4,\ 1\le k<r/2)
\]
was bounded only by \(E(r,k)\le \frac29 r + \frac13\), leaving an additive rank offset of \(1/3\) in \(D_d(m)\le C^{r_d+1}(1+\ell/t)^{\frac29 r_d+\frac13}\).

**Theorem 6 (Sharp `4/27` algebraic supremum for \(E(r,k)\)).**
For **every** integer \(r\ge 4\), setting \(k=\lceil r/4\rceil\) (explicitly, \(k=m\) if \(r=4m\), and \(k=m+1\) if \(r=4m+j\) with \(j\in\{1,2,3\}\)) satisfies \(1\le k<r/2\) and obeys the exact residue-class identities:
\[
\left(\frac29 r + \frac4{27}\right) - E(r,k) =
\begin{cases}
\dfrac{4}{27(3m+1)} & (r=4m,\ k=m),\\[1.1ex]
\dfrac{132m+39}{108(6m+3)(3m+1)} & (r=4m+1,\ k=m+1),\\[1.1ex]
\dfrac{144m+80}{108(6m+4)(3m+2)} & (r=4m+2,\ k=m+1),\\[1.1ex]
\dfrac{132m+105}{108(6m+5)(3m+3)} & (r=4m+3,\ k=m+1).
\end{cases}
\]
Consequently,
\[
E(r,k) \le \frac{2}{9}r + \frac{4}{27}\qquad (\forall r\ge 4),
\]
cutting the uniform additive rank offset from \(1/3=0.33333\ldots\) down to the **exact sharp supremum** \(4/27=0.148148\ldots\) (since \(E(4m,m)-\frac29(4m)=\frac4{27}-\frac4{27(3m+1)}\to\frac4{27}\) as \(m\to\infty\)), so Theorem 3(1) of [Estimate B mixed-scale closure](Estimate%20B%20mixed-scale%20closure%2C%20prime-support%20decoupling%2C%20and%20lattice-subgroup%20barriers.md) sharpens directly to
\[
D_d(m)\le C^{r_d+1}\!\left(1+\frac{\ell}{t}\right)^{\frac29 r_d + \frac4{27}}.
\]

*Proof.* For \(r=4m\) (`m\ge 1`), \(k=m\) gives \(1\le m<2m\). For \(r=4m+j\) (`j\in\{1,2,3\},m\ge 1`), \(k=m+1\) satisfies \(2k=2m+2<4m+j\) because \(2m+j-2\ge 2+1-2=1>0\). Writing \(\frac29 r+\frac4{27}=\frac{6r+4}{27}\), clearing denominators over \(108(r+2k)(r+1-k)\) reduces to expanding
\[
P_j(m) := 4(6r+4)(r+2k)(r+1-k) - 27r^2(r+2),
\]
in which all \(m^3\) and \(m^2\) terms cancel identically in each residue class:
- \(j=0\) (`r=4m,k=m`): \(P_0(m) = 96m\) and \((r+2k)(r+1-k)=6m(3m+1)\), leaving \(\frac{96m}{108\cdot 6m(3m+1)}=\frac{4}{27(3m+1)}>0\).
- \(j=1\) (`r=4m+1,k=m+1`): \((r+2k)(r+1-k)=(6m+3)(3m+1)\) and \(P_1(m)=132m+39>0\).
- \(j=2\) (`r=4m+2,k=m+1`): \((r+2k)(r+1-k)=(6m+4)(3m+2)\) and \(P_2(m)=144m+80>0\).
- \(j=3\) (`r=4m+3,k=m+1`): \((r+2k)(r+1-k)=(6m+5)(3m+3)\) and \(P_3(m)=132m+105>0\).

Every numerator is strictly positive for all \(m\ge 1\). \(\square\)

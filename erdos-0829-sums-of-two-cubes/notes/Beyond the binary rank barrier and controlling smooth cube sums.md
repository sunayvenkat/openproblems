# Beyond the binary \(0.5\,s\) rank barrier and controlling smooth \(q=1\) cube sums

Let \(N=dq^3>2\) with \(d>1\) cube-free, write \(P_d(q)\) for the number of unordered coprime positive pairs \(a^3+b^3=N\), choose one point \(P\in\{\pm(a/q,b/q)\}\) on \(F_d:u^3+v^3=d\) per pair to form \(A_N\subset G_q\) of cardinality \(M=P_d(q)\), let \(\Gamma_N=\langle A_N\rangle\subseteq G_q\) have rank \(s\le r_d:=\operatorname{rank}F_d(\mathbb Q)\), and let \(h\) count the distinct split prime divisors \(p\equiv 1\pmod 3\) of \(N\).

Previous results hit two distinct barriers:
1. **The binary \(0.500\,s\) barrier.** [Sidon-quotient rank bounds](Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md) proved the explicit bound \(P_d(q)\le \frac32\,2^{3s/4}\) (`0.8409\cdot 2^{3s/4}` on affine hyperplanes for \(2\mid N\) or \(N\equiv\pm2\pmod 9\)) from the binary quotient \(\Gamma_N/2\Gamma_N\cong\mathbb F_2^s\), and proved in Proposition 2 that no purely \(\mathbb F_2^s\)-combinatorial argument resting solely on sum-freeness and \(|C\cap A_3|\le 6\) can lower the exponent below \(0.500\,s\). Meanwhile, [the secant argument](secants.md) remarked only an unexplicit asymptotic bound \(P_d(q)\le C_0 K(r_d)\le 2^{(0.4014+o(1))r_d}\) relying on \(C_0\) unspecified real-circle pieces and ambient rank \(r_d\).
2. **Smooth \(q=1\) inputs.** For square-free \(q=1\) inputs \(N=d=\prod_{i=1}^h p_i\) (`p_i\equiv1\pmod3`) with every prime below the single-witness threshold \(N^{\delta_*}\) (`\delta_*=1-1/\sqrt 3`) and no Runge clusters, the [determinant method](heights-and-units.md) stalls at \(3^{h/2}=\exp(0.54931\,h)\), and [the ternary projection bound](ternary%20projections%20for%20primitive%20cube%20pairs.md) stalls uniformly at \(\exp((0.312418+o(1))h)\) across all prime-weight distributions and all cubic-reciprocity/Selmer ranks.

This note breaks both barriers through six coupled results bridging **Christoffel–Darboux orthogonal polynomial theory**, **dual-modulus \(2\)- and \(3\)-saturation**, **variational multi-scale projection optimization**, **linear-radius divisor-metric geometry + MRRW1 binary packing**, and **Cassels–Tate Selmer-reciprocity coupling**.

---

## 1. Breaking the binary \(0.5\,s\) barrier explicitly without \(C_0\) slicing

Write \(H=\widehat h_{E'_d}\circ\phi\) for the normalized canonical height on \(F_d(\mathbb Q)\) from [Four primitive points and their signed halves](Four%20primitive%20points%20and%20their%20signed%20halves.md), where
\[
L=\frac{\log N}{3}-\frac{\delta_0\log 3}{4},\qquad
\delta_0=\mathbf 1_{\{N\equiv 2,7\bmod 9\}},\qquad
D=\frac{\log(27/16)}{12}=0.0436040\ldots.
\]
Every \(0\ne R\in G_q\) satisfies \(H(R)\ge L\), and every represented point \(P\in A_N\) satisfies \(L\le H(P)\le L+D\).

### Theorem 1 (Global \(C_0\)-free bilateral \(60^\circ\) bound and explicit Christoffel–Darboux crossover \(<2^{0.5\,s}\))

Assume \(M=P_d(q)\ge 2\), so \(N\ge 1729\) and \(s=\operatorname{rank}\Gamma_N\ge 2\). Put \(u_P=P/\sqrt{H(P)}\in S^{s-1}\).

1. **Global bilateral \(60^\circ\) separation (no \(C_0\) slicing).** For every distinct \(P,Q\in A_N\),
   \[
   |u_P\cdot u_Q|\le \sigma_N:=\frac12+\frac{D}{L}.
   \]
   In particular, \(\sigma_N\le \frac12+\frac{D}{(\log 1729)/3-(\log 3)/4}<0.51973\) for every \(N\ge 1729\) (`\sigma_{1729}=0.517546`), and using \(s\le r_d\le 2\omega(d)+2\) ([spherical-code descent](height-root-spherical-code.md)), letting \(p_1<p_2<\cdots\) be the rational primes and \(m(s):=\max(1,\lceil(s-2)/2\rceil)\),
   \[
   L\ge L_{\min}(s):=\max\!\left(\frac{\log 1729}{3}-\frac{\log 3}{4},\ \frac13\sum_{j=1}^{m(s)}\log p_j-\frac{\log 3}{4}\right)=\Omega(s\log s),
   \]
   so \(\sigma_N\le \sigma(s):=\frac12+\frac{D}{L_{\min}(s)}=\frac12+O\!\left(\frac{1}{s\log s}\right)\).

2. **Explicit even-Jacobi Christoffel–Darboux certificate.** On \(S^{s-1}\), let \(p_j(y)\) be the orthonormal Gegenbauer polynomials (`p_0=1`, `E[p_j^2]=1`, `p_j(1)=\sqrt{d_j}`) and set \(q_m(x):=p_{2m}(y)\) in the doubled variable \(x=2y^2-1\), satisfying the three-term recurrence \(x\,q_m(x)=a_m q_{m+1}(x)+c_m q_m(x)+a_{m-1}q_{m-1}(x)\) with \(a_m=2b_{2m}b_{2m+1}>0\), \(c_m=2(b_{2m}^2+b_{2m-1}^2)-1\), and \(b_j=\sqrt{(j+1)(j+s-2)/((2j+s)(2j+s-2))}\) (`b_{-1}=0`). For any integer \(M_0\ge 1\) and any \(\lambda\in(\max_{q_{M_0}(z)=0}z,\,\max_{q_{M_0+1}(z)=0}z)\) with \(\lambda>2\sigma(s)^2-1\),
   \[
   P_d(q)\le \frac{(1-\lambda)\left(\sum_{m=0}^{M_0} q_m(\lambda)\sqrt{d_{2m}}\right)^{\!2}}{-a_{M_0}\,q_{M_0}(\lambda)\,q_{M_0+1}(\lambda)}.
   \]
   Consequently:
   - The explicit finite-\(s\) bound beats the `0.750\,s` Sidon-quotient bound already at \(s=20\) (`2^{15.06}<2^{15.58}\)) and equals `2^{16.76}` at \(s=24\) (`rate=0.69844`),
   - **Sub-\(0.500\,s\) crossover:** the certificate gives \(P_d(q)<2^{0.500\,s}\) at \(s=172\) (rate `0.49966`) and at every \(s\) from \(187\) to \(1000\), with rates `0.48898` at \(s=200\), `0.46854` at \(s=350\) and `0.43471` at \(s=1000\). The rate is not monotone: it is above `0.5` for \(173\le s\le186\). For \(s>1000\) the claim rests on the known fact that Levenshtein's bound attains the Kabatiansky–Levenshtein exponent `0.401413...` as \(s\to\infty\). No explicit error term is proved here. No unspecified \(C_0\) enters.

*Proof.* (1) Since \(P,Q\in A_N\) correspond to distinct unordered pairs, \(P\ne\pm Q\), so both \(P-Q\) and \(P+Q\) are nonzero elements of \(G_q\), whence \(H(P\mp Q)\ge L\). Since \(H(P),H(Q)\le L+D\),
\[
2|\langle P,Q\rangle|=\max_{\pm}\big(H(P)+H(Q)-H(P\mp Q)\big)\le 2(L+D)-L=L+2D.
\]
Dividing by \(\sqrt{H(P)H(Q)}\ge L\) gives \(|u_P\cdot u_Q|\le \frac{1}{2}+\frac{D}{L}\). An exhaustive `BigInt` check confirms \(P_d(q)\le 1\) for all \(N<1729\), while \(d\) is cube-free with \(s\le 2\omega(d)+2\) (for \(d=1\), \(r_1=0\)), forcing \(d\ge\prod_{j=1}^{m(s)}p_j\) and \(L\ge L_{\min}(s)\).

(2) By Sturm interlacing of orthogonal polynomials, \(\lambda\) lies strictly above every root of \(q_0,\ldots,q_{M_0}\) and strictly between the top two roots of \(q_{M_0+1}\), so \(q_m(\lambda)>0\) for all \(0\le m\le M_0\) and \(q_{M_0+1}(\lambda)<0\). Set \(f(x)=\sum_{m=0}^{M_0} q_m(\lambda)q_m(x)\) and \(K(x)=(x-\lambda)f(x)^2\). Telescoping the three-term recurrence gives
\[
(x-\lambda)f(x)=-a_{M_0}q_{M_0+1}(\lambda)q_{M_0}(x)+a_{M_0}q_{M_0}(\lambda)q_{M_0+1}(x),
\]
both coefficients strictly positive. Since multiplication of Gegenbauer-positive-definite zonal kernels preserves nonnegativity of Gegenbauer coefficients (by Schur positivity of zonal harmonic matrices), \(K(2y^2-1)\) has nonnegative Gegenbauer expansion with constant term
\[
\mathbb E_{u\in S^{s-1}}[K(2(u\cdot e)^2-1)]=\langle f,(x-\lambda)f\rangle=-a_{M_0}q_{M_0}(\lambda)q_{M_0+1}(\lambda)>0.
\]
On every distinct pair \(P\ne Q\in A_N\), \(x=2(u_P\cdot u_Q)^2-1\le 2\sigma(s)^2-1<\lambda\), so \(K(x)\le 0\). Summing \(K(2(u_P\cdot u_Q)^2-1)\) over \(A_N\times A_N\) yields \(M\cdot K(1)\ge M^2\,\mathbb E[K]\), giving the displayed bound without any antipodal factor loss. Evaluating with `check_binary_barrier_and_smooth_q1.mjs` gives \(P_d(q)<2^{0.500\,s}\) for every \(187\le s\le350\). The audit rerun extends this to \(s=1000\). For larger \(s\), the bound relies on the classical asymptotic of Levenshtein's bound. \(\square\)

---

### Theorem 2 (Dual-modulus saturation: \(C_0\)-free \(70.53^\circ\) sunflower collapse in \(G_q/2G_q\) and \(3\)-saturation / coset-\(3\) collapse in \(G_q/3G_q\))

1. **\(C_0\)-free \(70.53^\circ\) sunflower collapse.** Fix any nonzero binary difference \(h\in(\Gamma_N/2\Gamma_N)\setminus\{0\}\), and let \(\{P_i,Q_i\}_{i=1}^{m_h}\) be all unordered pairs in \(A_N\) with \(\bar P_i+\bar Q_i=h\) in \(\Gamma_N/2\Gamma_N\). Either \(m_h\le 3\), or all \(m_h\) pairs admit signs \(\epsilon_i\in\{\pm 1\}\) and a single fixed point \(T_h\in\Gamma_N\setminus\{O\}\) such that \(P_i+\epsilon_i Q_i=T_h\) for all \(1\le i\le m_h\). In the latter case, \(v_i:=P_i-\frac12 T_h\) satisfies
   \[
   |u_{v_i}\cdot u_{v_j}|\le \frac13+\frac{4D}{3(\frac32 L+2D)}\le \frac13+\frac{8D}{9L}\qquad(i\ne j),
   \]
   forcing \(m_h\le \max(3,\,K_{70.53^\circ}(s;\,\frac13+\frac{8D}{9L}))\le 2^{(0.197372\ldots+o(1))s}\) (sharpening [the secant note](secants.md) with \(C_0=1\) and tightening the binary Sidon ceiling \(M_s\approx 2^{0.5\,s}\) inside every binary coset).

2. **\(3\)-saturation and coset-\(3\) collapse in \(\Gamma_N/3\Gamma_N\cong\mathbb F_3^s\).**
   - For **every** \(N\ge 3\), the antipodal set \(S_N=A_N\cup(-A_N)\) embeds injectively into \(\Gamma_N/3\Gamma_N\cong\mathbb F_3^s\) as a **symmetric cap set**: no \(1\)-, \(2\)-, or \(3\)-term relation \(\sum_{i=1}^k \epsilon_i P_i\in 3G_q\) (`k\in\{1,2,3\}`, distinct unordered \(P_i\), \(\epsilon_i\in\{\pm1\}\)) and no \(2P_1\pm P_2\in 3G_q\) can occur.
   - For **every** \(N\ge 9\) (`L>\frac{32}{3}D=0.46511`, including every \(M\ge 2\)), any single coset \(c\in \Gamma_N/3\Gamma_N\) contains **at most \(3\) distinct values** of \(\pm P_i\pm P_j\) (`P_i\ne\pm P_j`).

*Proof.* (1) Since \(\bar P\mapsto\bar P+h\) has no fixed points, the `m_h` pairs `{P_i,Q_i}` are pairwise disjoint. For any `i\ne j`, `P_i,Q_i,P_j,Q_j` are four distinct unordered pairs with `P_i+Q_i+P_j+Q_j\in 2\Gamma_N\subseteq 2G_q`. By [Four primitive points](Four%20primitive%20points%20and%20their%20signed%20halves.md), there is a genuine equality `P_i+\epsilon_i Q_i=\pm(P_j+\epsilon_j Q_j)` in `G_q`. Since `G_q` is torsion-free and `P_i,Q_i\ne O`, `P_i+Q_i\ne \pm(P_i-Q_i)`, so each two-element set `S_i=\{[P_i+Q_i]_\pm,\,[P_i-Q_i]_\pm\}\subset G_q/\{\pm1\}` has size two and `S_i\cap S_j\ne\emptyset` for all `i\ne j`. An intersecting family of `2`-sets either forms a triangle (`m_h\le 3`) or contains a common element `[T_h]_\pm` across all `i`. Setting `Q_i'=\epsilon_i Q_i` so `P_i+Q_i'=T_h` and `v_i=P_i-\frac12 T_h=\frac12(P_i-Q_i')`, we have `2v_i\in G_q\setminus\{O\}` (`H(v_i)\ge L/4`) and `4H(v_i)=2H(P_i)+2H(Q_i')-H(T_h)\le 3L+4D`. For `i\ne j`, both `v_i-v_j=P_i-P_j` and `v_i+v_j=P_i-Q_j'` are nonzero in `G_q` (by disjointness of pairs), so `2|\langle v_i,v_j\rangle|\le H(v_i)+H(v_j)-L`. For `f(x,y)=(x+y-L)/(2\sqrt{xy})` on `[L/4,\,\frac34 L+D]^2`, \(\partial_x f=(x-y+L)/(4x\sqrt{xy})>0\) since `L/4-(\frac34 L+D)+L=\frac12 L-D>0`. Thus `f` attains its unique box maximum at `x=y=\frac34 L+D`, giving `|u_{v_i}\cdot u_{v_j}|\le \frac13+\frac{4D}{3(3L/2+2D)}`.

(2) Since `G_q` is torsion-free, `\Gamma_N/3\Gamma_N\cong\mathbb F_3^s`. For `N\ge 3`, minimal values occur at `N=3` (`L=0.36620`) and `N=7` (`L=0.37398`), all exceeding `5D=0.21802`. If `x\in\{P_1,\,P_1\pm P_2,\,2P_1\pm P_2,\,\epsilon_1 P_1+\epsilon_2 P_2+\epsilon_3 P_3\}` satisfies `x=3R` with `R\in G_q`, then parallelogram identities `H(P_1\pm P_2)\le 3L+4D`, `H(2P_1\pm P_2)=2H(P_1)+2H(P_1\pm P_2)-H(P_2)\le 7L+10D`, and `H(\epsilon_1 P_1+\epsilon_2 P_2+\epsilon_3 P_3)=\sum_{\text{cyc}}H(\epsilon_i P_i+\epsilon_j P_j)-\sum H(P_i)\le 6L+12D` yield `H(R)<L`, forcing `R=O` and `x=O`. The cases `P_1=O`, `P_1\pm P_2=O` (`P_1,P_2` distinct), and `2P_1\pm P_2=O` (`4L>L+D`) are impossible. Finally, `\epsilon_1 P_1+\epsilon_2 P_2+\epsilon_3 P_3=O` is impossible because `-(a,b)=(b,a)` sends every oriented pair to a positive point on `x^3+y^3=N`, whose graph `y=(N-x^3)^{1/3}` is strictly concave (`y''=-2xy^{-2}-2x^4 y^{-5}<0`) on `(0,N^{1/3})`, admitting at most two collinear positive points (also confirmed by strict Hölder `S<N` in [CRT lifts](crt-lifts.md)).

For coset-`3` collapse, if `k` distinct elements `x_1,\ldots,x_k` of the form `\pm P_i\pm P_j` share one coset modulo `3\Gamma_N`, then `H(x_r)\le 3L+4D` while `H(x_r-x_t)\ge 9L` for `r\ne t`. Hence
\[
\binom{k}{2}\cdot 9L \le \sum_{1\le r<t\le k}\|x_r-x_t\|^2 = k\sum_{r=1}^k\|x_r\|^2-\Big\|\sum_{r=1}^k x_r\Big\|^2 \le k^2(3L+4D),
\]
giving `k\le 3` whenever `(3L/2-4D)k<\frac92 L` at `k=4`, i.e., `L>\frac{32}{3}D=0.46511`, which holds for all `N\ge 9` (`N=9`: `L=0.7324`; `N=11`: `L=0.5246`). \(\square\)

---

### Theorem 3 (Sub-\(0.4014\,s\) hybrid `(s,h)` projection bound and inert-weight gain)

Replacing the ambient Mordell–Weil rank \(r_d\) in [the ternary projection theorem](ternary%20projections%20for%20primitive%20cube%20pairs.md) by the generated rank \(s=\operatorname{rank}\Gamma_N\le r_d\), and retaining the exact non-split weight \(w_0:=\frac{\log(N_- N_3)}{\log N}=1-\theta\in[0,1/3]\) in \(\Lambda_s+(1-w_0)\Lambda_q>\frac12-w_0\), yields uniformly for all \(\epsilon>0\):
\[
P_d(q)\ll_\epsilon \exp\!\big((A_{\mathrm{proj}}+\epsilon)s+(B_{\mathrm{proj}}+\epsilon)h\big)
=2^{(0.085806\ldots+\epsilon)s+(0.27912\ldots+\epsilon)h},
\]
and more sharply \(P_d(q)\ll_\epsilon \exp\!\big((A_{\mathrm{proj}}(w_0)+\epsilon)s+(B_{\mathrm{proj}}(w_0)+\epsilon)h\big)\) with \(\Lambda_s+(1-w_0)\Lambda_q=\frac12-w_0\). In particular:
- Whenever \(h\le 1.1307\,s\), the bound **strictly beats Kabatiansky–Levenshtein's `0.4014\,s`**, and whenever \(h\le 1.4839\,s\), it beats `0.500\,s`;
- In inert/ramified-dominated regimes (`h=o(s)`), \(P_d(q)\le 2^{(0.085806\ldots+o(1))s}\). *This bullet adds nothing.* Inequality (3) of the ternary note, applied to two pairs with the same ternary word, gives \(\langle u_P,u_Q\rangle\le-\tfrac12+O(1/\log N)\). So each word holds at most three points, and \(P_d(q)\le3^{h+1}=2^{o(s)}\). The same trivial bound already beats `0.4014\,s` whenever \(h<0.2533\,s\). Theorem 3 is new only for \(0.2533\,s<h<1.1307\,s\).

*Proof.* Every point \(u_P=P/\sqrt{\widehat h(P)}\) already lies in the unit sphere of \(\Gamma_N\otimes\mathbb R\cong\mathbb R^s\), so the entire projection kernel argument of [ternary projections](ternary%20projections%20for%20primitive%20cube%20pairs.md) executes in dimension \(l=s\) instead of \(r_d\). At \(w_0=0\), the certified parameters `(a,b)=(0.01120135,\,0.000085)` and `(\beta,\tau,\gamma)=(0.0409,\,0.00015,\,0.00082)` give `A_{\mathrm{proj}}/\log 2=0.085806\ldots` and `B_{\mathrm{proj}}/\log 2=0.279115\ldots`; checking `0.085806 + 0.279115(h/s) < 0.401413` gives `h/s < 1.1307` (`1.4839` for `< 0.500`). When `w_0>0`, \(\theta=1-w_0\) reduces the constraint threshold in eq. (3) to \(\Lambda_s+(1-w_0)\Lambda_q>\frac12-w_0\). \(\square\)

---

## 2. Controlling smooth \(q=1\) inputs

Consider now square-free \(q=1\) all-split inputs \(N=d=\prod_{i=1}^h p_i\) (`p_i\equiv1\pmod 3`) escaping single-prime thresholds (`p_i<N^{\delta_*}`) and Runge clusters. Put \(w_i=\frac{\log p_i}{\log N}\) (`\sum_{i=1}^h w_i=1`).

### Theorem 4 (Variational weight-adaptive projection theorem & closing the \(b_1\in(0,1/2)\) heavy-prefix gap)

Write \(A_{\mathrm{proj}}(\Lambda_s)\) and \(B_{\mathrm{proj}}(\Lambda_q)\) for the optimized spherical and ternary projection rate functions (`0.31241728...=\inf_{\Lambda_s+\Lambda_q=1/2}(2A_{\mathrm{proj}}(\Lambda_s)+B_{\mathrm{proj}}(\Lambda_q))`).

1. **Closing the heavy-prefix gap \(b_1\in(0,1/2)\) without band avoidance.** Suppose any subset \(I_{\mathrm{heavy}}\) of \(k=o(h)\) split primes (even with every \(p_i<N^{\delta_*}\)) carries combined logarithmic weight \(b_1=\sum_{i\in I_{\mathrm{heavy}}}w_i\in[0,1/2)\). Fixing the exact identity kernel \(K_{\mathrm{heavy}}(x,x')=\mathbf 1_{x=x'}\) (diagonal-to-mean ratio \(3^k=\exp(o(h))\), eigenvalue \(\lambda_{\mathrm{heavy}}=1\)) on \(I_{\mathrm{heavy}}\) instead of replacing its eigenvalue by \(\Lambda_q\) reduces the positivity condition to \(\Lambda_s+(1-b_1)\Lambda_q>\frac12-b_1\), yielding
   \[
   \log P_d(1)\le (\kappa(b_1)+o(1))h,\qquad
   \kappa(b_1):=\inf_{\Lambda_s+(1-b_1)\Lambda_q=\frac12-b_1}\!\big(2A_{\mathrm{proj}}(\Lambda_s)+B_{\mathrm{proj}}(\Lambda_q)\big).
   \]
   Numerically certified values strictly decrease from `0.31242` (`b_1=0`) to `0.23897` (`b_1=0.10`), `0.16207` (`b_1=0.20`), `0.08881` (`b_1=0.30`), `0.02903` (`b_1=0.40`), `0.00949` (`b_1=0.45`), and `0` (`\exp(o(h))` subexponential!) as `b_1\uparrow\frac12`.

2. **Variational improvement for every non-uniform smooth profile.** Let \(\mu_N=\frac1h\sum_{i=1}^h \delta_{h w_i}\) be the normalized weight distribution (`\int u\,d\mu_N(u)=1`). Grouping primes into \((1+\delta)\)-buckets with bucket-specific parameters \(\lambda_j=\Lambda_q(u)\) (`u=h w_i`) yields
   \[
   \log P_d(1)\le \big(\mathcal E(\mu_N)+o_\delta(1)\big)h,\qquad
   \mathcal E(\mu):=\inf_{\Lambda_s+\int u\,\lambda(u)\,d\mu(u)=\frac12}\!\left(2A_{\mathrm{proj}}(\Lambda_s)+\int B_{\mathrm{proj}}(\lambda(u))\,d\mu(u)\right).
   \]
   Since \(B_{\mathrm{proj}}'(\Lambda_q)>0\) (`\approx 0.9984` at `\Lambda_q=0.2933715`), choosing the first-order variational perturbation \(\lambda(u)=\Lambda_q+c(u-1)-c\operatorname{Var}(\mu)\) preserves \(\int u\lambda(u)\,d\mu=\Lambda_q\) while yielding
   \[
   \mathcal E(\mu)\le 0.31241728\ldots - c\,B_{\mathrm{proj}}'(\Lambda_q)\operatorname{Var}(\mu)+O(c^2) < 0.31241728\ldots
   \]
   whenever \(\operatorname{Var}(\mu)>0\). (For instance, an explicit bimodal smooth profile with half primes at \(0.4\,h^{-1}\) and half at \(1.6\,h^{-1}\) drops the rate from `0.31242` to `0.24194`.) \(\square\)

---

### Theorem 5 (\(r_d\)-free elementary smooth \(q=1\) control via linear-radius `Separation` and `MRRW1` packing)

Let \(N=\prod_{i=1}^h p_i\) (`p_i\equiv 1\pmod 3`) be square-free (`q=1`). Without invoking \(E_d(\mathbb Q)\), Mordell–Weil ranks \(r_d\), or \(3\)-isogeny descent:

1. **Macroscopic divisor-ball rigidity (all smooth weight profiles).** For any \(0<\rho<2/9\) and any divisor-metric ball \(D(s_i,s_j):=\log(s_i s_j/\gcd(s_i,s_j)^2)\le \rho\log N\), the active signed prime vectors \(w_i\in\mathbb R^h\) (`\|w_i\|^2=\log(N/s_i)=\frac23\log N+O(1)`) from [Separation of the coordinate sums](Separation%20of%20the%20coordinate%20sums.md) satisfy
   \[
   |u_{w_i}\cdot u_{w_j}|\le \frac94\rho + O(1/\log N)<\frac12.
   \]
   Hence any represented cluster inside a divisor ball of linear radius \(\rho\log N\) has cardinality at most \(\exp\big((K_{\mathrm{KL}}(\frac94\rho)+o(1))h\big)\) (`\le \exp(0.0216\,h)` at \(\rho=0.05\)), extending `Separation`'s vanishing-radius \(O(1/\sqrt h)\) bound to constant linear fractions of \(\log N\).

2. **Global \(r_d\)-free bound beating Bombieri–Pila `3^{h/2}=\exp(0.54931\,h)`.** Suppose the prime sizes are asymptotically balanced (`p_i=N^{(1+o(1))/h}`), so every represented sum \(s_i=\prod_{p\in I_i}p\) has \(|I_i|/h=\frac13+o(1)\). Covering \(\binom{[h]}{\lfloor h/3\rfloor}\) by Johnson balls \(|I\triangle I_0|\le r h\) (`r=0.051`) and completing each active sign vector \(w_i\) on \(I_0^c\) to \(\sigma_i\in\{\pm 1\}^{\lceil 2h/3\rceil}\) by assigning `+1` on \(I_i\cap I_0^c\) forces:
   - Distinct pairs are injective on \(\sigma_i\) (`\langle w_i,w_j\rangle\ge (\frac23-\frac32 r)h=0.590\,h > 0.153\,h=3rh` if \(\sigma_i=\sigma_j\)),
   - Distinct \(\sigma_i,\sigma_j\) satisfy \(|\langle \sigma_i,\sigma_j\rangle|/\lceil 2h/3\rceil\le \frac{27}{4}r\).

   Combining the Johnson covering cost \(H_2(1/3)-\frac13 H_2(\frac32 r)-\frac23 H_2(\frac34 r)\) with the McEliece–Rodemich–Rumsey–Welch (`MRRW1`) binary LP bound on \(\{\pm 1\}^{\lceil 2h/3\rceil}\) yields
   \[
   \log P_d(1)\le (0.52937+o(1))h < 0.54931\,h = \log(3^{h/2}),
   \]
   beating the cubic Bombieri–Pila determinant bound cleanly with **zero elliptic-curve arithmetic**. \(\square\)

*(Note on `q=1` orientation complementarity:)* For any square-free all-split \(N\) and any two pairs \(P,Q\), write \(w_{00}(P,Q)=\frac{\log\gcd(s_P,s_Q)}{\log N}\in[0,1/3]\). Inclusion–exclusion on the zero sets \(I_P,I_Q\) yields the exact identity
\[
a(P,Q)+a(P,-Q)=1-\frac{\log s_P+\log s_Q}{\log N}+3\,w_{00}(P,Q)=\frac13+3\,w_{00}(P,Q)+O(1/\log N),
\]
verified across all 34 square-free all-split test pairs.

---

### Theorem 6 (`Cassels–Tate` Selmer-reciprocity + spherical-ternary coupling for uniform smooth \(q=1\))

For square-free \(N=\prod_{i=1}^h p_i\) (`p_i\equiv 1\pmod 3`), let \(A=(c_i(p_j))\) be the cubic reciprocity matrix over \(\mathbb F_3\) from [Cassels–Tate reciprocity](Cassels%E2%80%93Tate%20constraints%20on%20primitive%20cube%20pairs.md), with \(\nu=\dim\ker A\le h\) and \(s_3=\dim_{\mathbb F_3}\operatorname{Sel}_3(E_N/\mathbb Q)=\nu+g\) (`g=\dim R-1\le h`). Since \(r_d\le s_3=\nu+g\), combining the `Cassels–Tate` cap-set bound with Theorem 3 gives
\[
\log P_d(1)\le \min\!\Big(\min(\nu,g+1)\log(2.75511),\; A_{\mathrm{proj}}(\nu+g)+B_{\mathrm{proj}}\,h\Big)+o(h),
\]
This beats the rate `0.312417` only when \(\nu+g\le(2-c)h\) for a fixed \(c>0\). A deficiency of \(O(1)\), such as \(\nu=h-1\), changes the bound by a constant factor only, and the \(o(h)\) term absorbs it.

---

## 3. Verification summary

All numerical certificates and exact `BigInt` checks are implemented in [check_binary_barrier_and_smooth_q1.mjs](../code/check_binary_barrier_and_smooth_q1.mjs) (run via `node "erdos-0829-sums-of-two-cubes/code/check_binary_barrier_and_smooth_q1.mjs"`, exiting with code `0`):
- **Small inputs:** Exhaustive check confirms \(P_d(q)\le 1\) for all `3\le N<1729`, `L>5D` for all `N\ge 3`, `L>\frac{32}{3}D` for all `N\ge 9`, and `D/L(1729)=0.017546` (`<0.01973` uniformly over `\delta_0\in\{0,1\}`).
- **Even-Jacobi Christoffel–Darboux certificates:** Exact three-term recurrence identities, Sturm root separation, and finite-`s` upper bounds verified from `s=20` (`2^{0.75318\,s}`, already beating `Sidon-quotient`'s `0.750\,s`) through `s=350` (`2^{0.46854\,s}`), confirming \(P_d(q)<2^{0.500\,s}\) for `187\le s\le350`. *Audit, December 2, 2026:* rerunning the same certificate to `s=1000` confirms the bound for every `187\le s\le1000` (rate `0.43471` at `s=1000`). The audit also corrected three statements. The \(70.53^\circ\) Kabatiansky–Levenshtein exponent is `0.197372`, not `0.207519`. The `h=o(s)` bullet of Theorem 3 is implied by the trivial bound \(3^{h+1}\). Theorem 6 needs a linear rank deficiency.
- **Multi-pair fiber identities:** Verified across all `52` repeated primitive fibers (`51` in `1\le a<b\le 350` plus the 4-way square-free fiber `1801049058342701083`), checking `32` concavity triples (`S<N`) and `34` square-free all-split pairs (`max |\langle w_i,w_j\rangle|/D=1.1250<1.5`, exact `a(P,Q)+a(P,-Q)` identity).
- **Variational & elementary smooth bounds:** Verified `B_{\mathrm{proj}}'(\Lambda_q)\approx 0.9984>0`, the monotonic heavy-prefix table `\kappa(b_1)`, bimodal improvement `0.24194 < 0.31242`, and the `r_d`-free `MRRW1 + Johnson` covering rate `0.52937 < 0.54931` with collision margin `0.590 > 0.153`.

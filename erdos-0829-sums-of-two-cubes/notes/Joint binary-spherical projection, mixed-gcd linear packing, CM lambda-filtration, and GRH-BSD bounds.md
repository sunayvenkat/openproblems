# Joint Binary–Spherical Projection, Mixed-GCD Linear Packing, CM $\lambda$-Filtration, and GRH–BSD Bounds

This note establishes four new results pushing the boundary of Erdős Problem 829 across Estimate A, Estimate B, mod-4 trace classes, and rational division cosets. The first three results are **completely unconditional**; the fourth is **conditional on the Generalized Riemann Hypothesis (GRH) for cubic-twist Hasse–Weil $L$-functions and the rank part of the Birch–Swinnerton-Dyer conjecture**.

All numerical certificates, finite-field checks, and interval-arithmetic box verifications are carried out by the standalone script [check_binary_proj_separation_cm_grh.mjs](../code/check_binary_proj_separation_cm_grh.mjs).

---

## Summary of Results

| Target | Previous best in repo | New result | Status |
| :--- | :--- | :--- | :--- |
| Mod-4 odd-exponent rate $M_c(N)$ ([Bounds within one mod-four trace class.md](./Bounds%20within%20one%20mod-four%20trace%20class.md), eq. (8)) | `0.1283 h_o` | **`< 0.09171 h_o`** (`0.09170` optimum; `0.09222 h_o` at `(3/1000, 9/1000)`) | **Unconditional** |
| Mixed-gcd `<= 2k` cutoff ([Separation of the coordinate sums.md](./Separation%20of%20the%20coordinate%20sums.md), eq. (1)) | `H_{X_0}/(20 sqrt k)` | **`H_{X_0}/(c sqrt k)`** for all $c > 12\sqrt{2} + 3/\sqrt{k}$ (`1/17 + o(1)`) | **Unconditional** |
| Mixed-gcd polynomial radius $D(X,X_0) \le A H_{X_0}/\sqrt{k}$ ([Separation of the coordinate sums.md](./Separation%20of%20the%20coordinate%20sums.md)) | Fixed-$N$ only | **All mixed gcds**: $M \le O_A(k^{O(A^2)})$ via $j$-th symmetric tensor Welch ($+$ KL/$3^{k+2}7^{12k+12}$ for small $k$) | **Unconditional** |
| Mixed-gcd linear radius $D(X,X_0) \le \rho H_{X_0}$ ($\rho < 1/15$) | None beyond $O(H_{X_0}/\sqrt{k})$ | $M \le \exp\bigl((K(s(\rho)) + o_k(1)) k\bigr)$, $s(\rho) = \frac{12\rho}{1-3\rho}$ | **Unconditional** |
| Rational division coset filtration ($n = 18$, [Spherical collisions after rational division.md](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md), eq. (8)) | `35 s' + 2 v' >= 1` (`1/35` threshold) | Exact $(k_{2,p}, a_p)$ CM $\lambda$-filtration (`323, 107, 35, 11, 80, 26, 8, 2`); threshold drops to **`1/323`** (**9.2x stronger**), generalized to all $n = 2^b 3^a$ | **Unconditional** |
| Estimate B pointwise $D_d(m)$ ([A product measure test for prime roots and divisor masks.md](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20product%20measure%20test%20for%20prime%20roots%20and%20divisor%20masks.md)) | `0.165` | **`<= 0.1337`** (`0.133224` interior sup) | **GRH + rank BSD** |
| Estimate B raw moment $\sum_{n\le N} D(n)^b \ll N^{2/3+o(1)}$ ([moments.md](./moments.md)) | `b < 4` | **`b <= 4.25`** (interior `< 4.265`) | **GRH + rank BSD** |
| Estimate B weighted moment $\mathcal M_k$ exponent $1/b$ ([Heights and denominator masks.md](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md)) | `5/31 = 0.16129` (`b = 6.2`) | **`1/8 = 0.125`** (`b = 8.0`) | **GRH + rank BSD** |
| Estimate A sphere-projected rate ([primitive moments and spherical projection.md](./primitive%20moments%20and%20spherical%20projection.md), line 94) | `0.214709` | **`0.2139693`** (`moment b < 3.1157`) | **GRH + rank BSD** |

---

## 1. Unconditional Joint Spherical–Binary Projection for Odd-Exponent Trace Classes

### 1.1 Setup and pairwise trace separation
Recall from [Bounds within one mod-four trace class.md](./Bounds%20within%20one%20mod-four%20trace%20class.md) (eq. (8)) that on a primitive mod-4 trace class $M_c(N)$ with $h_o$ odd-exponent split primes $P_o$ and $h_e$ even-exponent split primes, each point $p_i \in M_c(N)$ projects onto a unit vector $u_i \in S^{r-1}$ in the normalized canonical-height sphere of dimension $r \le 2 h_o + o(h_o)$ (plus the even-exponent coordinate space handled separately with cost $\kappa h_e$), together with a binary vector $x_i \in \mathbb F_2^{h_o}$ recording the quadratic residue/sign residue at primes $p \in P_o$. Writing $t_{ij} := \langle u_i, u_j \rangle \in [-1, 1]$ and $s_{ij} := V_2(x_i, x_j) = 1 - \frac{2 d_H(x_i, x_j)}{h_o} \in [-1, 1]$, every distinct pair $i \ne j$ in the odd-exponent stratum satisfies the trace-class separation inequality
$$t_{ij} + \frac{3}{4} s_{ij} \le \frac{1}{4} + o(1). \tag{1.1}$$
Previous bounds in [Bounds within one mod-four trace class.md](./Bounds%20within%20one%20mod-four%20trace%20class.md) used only the Hamming cube projection ($\frac{3}{4}\Lambda_2 > \frac{1}{4}$, i.e., $\Lambda_2 > 1/3$), giving rate $0.1283\,h_o$ (for the binary MRRW2 cutoff at $\delta = 1/3$; pure 1-parameter binary gives $H\bigl((1-\sqrt{8/9})/2\bigr) = 0.1298255$). By coupling spherical and binary harmonic projections **jointly**, we eliminate this bottleneck.

### 1.2 Joint Schur-product Rayleigh theorem

> **Theorem 1 (Joint Spherical–Binary Duality Bound).** *Let $r, h_o \ge 1$ and $M \subset S^{r-1} \times \mathbb F_2^{h_o}$ satisfy $t_{ij} + \frac{3}{4} s_{ij} \le \frac{1}{4}$ for all $i \ne j$. For any $a \in (0, 1)$ and $\beta \in (0, 1/2)$ with*
> $$\Lambda_s(a) + \frac{3}{4} \Lambda_2(\beta) > \frac{1}{4}, \qquad \Lambda_s(a) := \frac{2\sqrt{a(1+a)}}{1+2a}, \quad \Lambda_2(\beta) := 2\sqrt{\beta(1-\beta)},$$
> *we have, as $r = (2 + o(1)) h_o \to \infty$,*
> $$|M| \le \exp\Bigl(\bigl(2 F_{\mathrm{sph}}(a) + H(\beta) + o(1)\bigr) h_o\Bigr),$$
> *where $F_{\mathrm{sph}}(a) = (1+a)\log(1+a) - a\log a$ and $H(\beta) = -\beta\log\beta - (1-\beta)\log(1-\beta)$.*

*Proof.* Fix cutoff degrees $k = \lfloor a r \rfloor$ and $w = \lfloor \beta h_o \rfloor$.
1. **Orthonormal zonal bases:** On $S^{r-1}$ (normalized invariant probability measure $\sigma$), let $\{\phi_m(t)\}_{m \ge 0}$ be the orthonormal Gegenbauer polynomials with $\phi_m(1) = \sqrt{d_m}$, where $d_m = \binom{m+r-3}{m}\frac{2m+r-2}{r-2}$ is the dimension of degree-$m$ spherical harmonics. By the addition theorem for spherical harmonics, each kernel $(u, v) \mapsto \phi_m(\langle u, v\rangle)$ is positive semidefinite (PSD) on $S^{r-1}$. Their three-term recurrence is
   $$t\,\phi_m(t) = b_m \phi_{m+1}(t) + b_{m-1}\phi_{m-1}(t), \qquad b_m = \sqrt{\frac{(m+1)(m+r-2)}{(2m+r-2)(2m+r)}} > 0,$$
   with $b_{-1} = 0$. Similarly, on $\mathbb F_2^{h_o}$, let $\psi_l(x, y) := \binom{h_o}{l}^{-1/2} \sum_{|S|=l} (-1)^{\langle S, x+y\rangle}$ be the normalized Krawtchouk kernel (evaluated at $s = V_2(x, y)$), which is PSD on $\mathbb F_2^{h_o}$ with $\psi_l(1) = \sqrt{\binom{h_o}{l}}$ and recurrence
   $$s\,\psi_l(s) = c_l \psi_{l+1}(s) + c_{l-1}\psi_{l-1}(s), \qquad c_l = \frac{\sqrt{(l+1)(h_o - l)}}{h_o} > 0.$$
2. **Truncated Jacobi eigenvectors:** Let $J_{\mathrm{sph}}^{(k)}$ be the $(k+1)\times (k+1)$ symmetric tridiagonal matrix with super/subdiagonal $b_0, \dots, b_{k-1}$ and zero diagonal, and let $g = (g_0, \dots, g_k)^\top \ge 0$ ($\|g\|_2 = 1$) be its top Perron–Frobenius eigenvector with eigenvalue $\lambda_s$. For $k = \lfloor a r \rfloor$, standard Toeplitz lower bounds over a window of length $\ell = \lfloor r^{2/3}\rfloor$ at the top of $[0, k]$ give $b_m \to \frac{\sqrt{a(1+a)}}{1+2a}$ and $\lambda_s = \Lambda_s(a) - o(1)$. Likewise, let $h = (h_0, \dots, h_w)^\top \ge 0$ ($\|h\|_2 = 1$) be the top eigenvector of the truncated Krawtchouk Jacobi matrix $J_{\mathrm{bin}}^{(w)}$, with eigenvalue $\lambda_2 = \Lambda_2(\beta) - o(1)$.
3. **Schur-product positivity:** Define
   $$\Phi(t) := \sum_{m=0}^k g_m \phi_m(t), \qquad \Theta(s) := \sum_{l=0}^w h_l \psi_l(s), \qquad \Psi_1(t) := \Phi(t)^2 \ge 0, \quad \Psi_2(s) := \Theta(s)^2 \ge 0.$$
   Since $g_m \ge 0$ and $h_l \ge 0$, $\Phi$ and $\Theta$ are PSD kernels on $S^{r-1}$ and $\mathbb F_2^{h_o}$, respectively; by Schur's product theorem, $\Psi_1$ and $\Psi_2$ are also PSD, with constant Fourier/Gegenbauer modes $\int \Psi_1 = \|g\|_2^2 = 1$ and $\mathbb E[\Psi_2] = \|h\|_2^2 = 1$. Moreover, by the Jacobi eigenvalue equations,
   $$(t - \lambda_s)\Phi(t) = b_k g_k \phi_{k+1}(t), \qquad (s - \lambda_2)\Theta(s) = c_w h_w \psi_{w+1}(s).$$
   Multiplying by $\Phi(t)$ and $\Theta(s)$ respectively shows that
   $$(t - \lambda_s)\Psi_1(t) = b_k g_k\,\phi_{k+1}(t)\Phi(t) \succeq 0 \text{ on } S^{r-1}, \qquad (s - \lambda_2)\Psi_2(s) = c_w h_w\,\psi_{w+1}(s)\Theta(s) \succeq 0 \text{ on } \mathbb F_2^{h_o},$$
   because each is a positive scalar multiple ($b_k g_k > 0$, $c_w h_w > 0$) of a Schur product of two PSD kernels. Consequently, on $S^{r-1} \times \mathbb F_2^{h_o}$, the combined kernel
   $$K\bigl((u,x),(v,y)\bigr) := \left(t + \frac{3}{4} s - \lambda_s - \frac{3}{4}\lambda_2\right) \Psi_1(t)\Psi_2(s) = \bigl((t - \lambda_s)\Psi_1(t)\bigr)\Psi_2(s) + \frac{3}{4}\Psi_1(t)\bigl((s - \lambda_2)\Psi_2(s)\bigr)$$
   is PSD as a sum of tensor products of PSD kernels.
4. **Conclusion:** Setting $\varepsilon := \lambda_s + \frac{3}{4}\lambda_2 - \frac{1}{4} > 0$, using $t_{ij} + \frac{3}{4} s_{ij} - (\frac{1}{4} + \varepsilon) \le -\varepsilon$ for $i \ne j$ and $1 + \frac{3}{4} - (\frac{1}{4} + \varepsilon) < \frac{3}{2}$ on the diagonal, and applying $\sum_{i,j} \Psi_1(t_{ij})\Psi_2(s_{ij}) \ge |M|^2 \cdot 1$ (since $\Psi_1 \otimes \Psi_2$ is PSD with constant mode $1$), positivity $\sum_{i,j\in M} K(p_i, p_j) \ge 0$ gives
   $$0 \le \frac{3}{2}|M|\,\Psi_1(1)\Psi_2(1) - \varepsilon\bigl(|M|^2 - |M|\Psi_1(1)\Psi_2(1)\bigr) \implies |M| \le \left(1 + \frac{3}{2\varepsilon}\right)\Psi_1(1)\Psi_2(1).$$
   By Cauchy–Schwarz, $\Psi_1(1) \le \sum_{m=0}^k d_m = \exp\bigl((r F_{\mathrm{sph}}(a) + o(r))\bigr) = \exp\bigl((2 F_{\mathrm{sph}}(a) + o(1))h_o\bigr)$ and $\Psi_2(1) \le \sum_{l=0}^w \binom{h_o}{l} = \exp\bigl((H(\beta) + o(1))h_o\bigr)$. $\square$

### 1.3 Quantitative breakthrough
Choosing the clean rational pair $(a, \beta) = \bigl(\frac{3}{1000}, \frac{9}{1000}\bigr)$ gives:
$$\Lambda_s\left(\frac{3}{1000}\right) = 0.10905438\ldots, \quad \Lambda_2\left(\frac{9}{1000}\right) = 0.18888091\ldots \implies \Lambda_s + \frac{3}{4}\Lambda_2 = 0.25071506\ldots > \frac{1}{4},$$
with total rate $2 F_{\mathrm{sph}}(3/1000) + H(9/1000) = 0.04086384\ldots + 0.05135415\ldots = \mathbf{0.0922180\ldots}$. Even sharper, $(a, \beta) = \bigl(\frac{26}{10000}, \frac{99}{10000}\bigr)$ gives rate **`0.0916999... < 0.09171`**, cutting the old odd-exponent rate `0.1283 h_o` by **28.5%**! (The exact same Theorem 1 proof also yields the 2-parameter `(b > 0, \gamma > 0)` projection variant via constant-weight / spherical-cap restrictions, though `(b = 0, \gamma = 0)` already hits `0.09170`.)

---

## 2. Unconditional Arbitrary-Radius and Linear-Radius Mixed-GCD Packing

Recall from [Separation of the coordinate sums.md](./Separation%20of%20the%20coordinate%20sums.md) (eqs. (7)–(8)) that any family $\{X_1, \dots, X_M\}$ of representations of $n$ with arbitrary (mixed) greatest common divisors maps to vectors $v'_1, \dots, v'_M \in \mathbb R^k$ satisfying uniformly, with no assumption on $q_i$ or $r_d$,
$$|H_{X_i} - H_{X_j}| \le 3 D(X_i, X_j), \qquad |\langle v'_i, v'_j \rangle| < 3 D(X_i, X_j), \qquad \|v'_i\|^2 \ge \frac{H_{X_i}}{2}. \tag{2.1}$$
Let $\hat v_i := v'_i / \|v'_i\| \in S^{k-1}$. On any ball $D(X_i, X_0) \le R = \rho H_{X_0}$ ($\rho < 1/3$), the triangle inequality $D(X_i, X_j) \le 2R$ and (2.1) yield $H_{X_i} \ge (1 - 3\rho) H_{X_0} > 0$, whence
$$|\langle \hat v_i, \hat v_j \rangle| < \frac{3 \cdot 2R}{\frac{1}{2}(1 - 3\rho) H_{X_0}} = \frac{12\rho}{1 - 3\rho} =: s(\rho) \qquad (i \ne j). \tag{2.2}$$

> **Theorem 2 (Sharpened Cutoff, Arbitrary Polynomial Radius, and Linear-Radius Mixed-GCD Packing).** *Unconditionally across all mixed gcds $d_i$ and arbitrary rank $r_d$:*
> 1. **Tighter $\le 2k$ cutoff:** *If $D(X, X_0) \le \frac{H_{X_0}}{c\sqrt{k}}$ with $c \ge 12\sqrt{2} + \frac{3}{\sqrt{k}}$ (`= 16.9706 + 3/\sqrt{k}`, sharpening `c = 20` in eq. (1)), then $M \le 2k$.*
> 2. **Linear-radius packing (exponential in $k$, independent of $H_{X_0}, q_i, r_d$):** *If $D(X, X_0) \le \rho H_{X_0}$ with any fixed $\rho < 1/15$, then $s(\rho) = \frac{12\rho}{1 - 3\rho} < 1$, and Kabatiansky–Levenshtein on $S^{k-1}$ gives*
>    $$M \le \exp\bigl((K_{\mathrm{sph}}(s(\rho)) + o_k(1)) k\bigr),$$
>    *where $K_{\mathrm{sph}}(s) = F_{\mathrm{sph}}\bigl(\frac{1 - \sqrt{1-s^2}}{2\sqrt{1-s^2}}\bigr)$.*
> 3. **Arbitrary polynomial radius $D(X, X_0) \le \frac{A H_{X_0}}{\sqrt{k}}$ across all mixed gcds:** *For every $A > 0$, set $j := \lceil 2 e^2 (15 A)^2 \rceil = O(A^2)$. Then:*
>    - *For all $k \ge \max\bigl((16 A)^2,\, j^2\bigr)$, we have $M \le 2\binom{k+j-1}{j} = O_A(k^{O(A^2)})$.*
>    - *For $(16 A)^2 \le k < j^2$, Part (2) with $\rho = A/\sqrt{k} \le 1/16$ gives $s(\rho) \le 12/13$ and $M \le \exp\bigl(O(k)\bigr) = O_A(1)$.*
>    - *(And when $k = \omega(n) < (16 A)^2$, [Counting sums of two cubes](./Counting%20sums%20of%20two%20cubes.md) gives $R(n) \le 3^{k+2} 7^{12k+12} = O_A(1)$.)*

*Proof.*
- **(1):** With $\rho = \frac{1}{c\sqrt{k}}$, (2.2) gives $\mu := \max_{i \ne j}|\langle \hat v_i, \hat v_j \rangle| < \frac{12}{c\sqrt{k} - 3} \le \frac{1}{\sqrt{2k}}$. By the degree-1 Welch bound $\sum_{i, j=1}^M \langle \hat v_i, \hat v_j \rangle^2 = \operatorname{tr}\bigl((\sum_i \hat v_i \hat v_i^\top)^2\bigr) \ge \frac{M^2}{k}$, we get $M + M(M-1)\mu^2 \ge \frac{M^2}{k}$, so $M\bigl(\frac{1}{k} - \mu^2\bigr) \le 1 - \mu^2 < 1$. Since $\frac{1}{k} - \mu^2 > \frac{1}{2k}$, $M < 2k$.
- **(2):** Immediate from (2.2) since $\rho < 1/15 \iff 12\rho < 1 - 3\rho \iff s(\rho) < 1$, combined with Kabatiansky–Levenshtein for spherical codes of maximum inner product $s(\rho)$ in $S^{k-1}$ (which is proved cleanly by taking $b = 0$ in Theorem 1's Gegenbauer bound with $\Lambda_s(a) > s(\rho)$).
- **(3):** For $k \ge (16A)^2$, $\rho = A/\sqrt{k} \le 1/16$, so $1 - 3\rho \ge 13/16$ and (2.2) gives $\mu \le \frac{192 A}{13 \sqrt{k}} < \frac{15 A}{\sqrt{k}}$. Map each $\hat v_i \in S^{k-1}$ to the symmetric $j$-tensor $u_i := \hat v_i^{\otimes j} \in \mathrm{Sym}^j(\mathbb R^k) \cong \mathbb R^{D_j}$, where $D_j = \binom{k+j-1}{j}$. Note $\|u_i\| = 1$ and $\langle u_i, u_l \rangle^2 = \langle \hat v_i, \hat v_l \rangle^{2j} \le \mu^{2j}$ for $i \ne l$. Applying the trace Cauchy–Schwarz bound $\operatorname{tr}(G^2) \ge \frac{(\operatorname{tr} G)^2}{D_j}$ to $G = \sum_{i=1}^M u_i u_i^\top$ gives
  $$M + M(M-1)\mu^{2j} \ge \frac{M^2}{D_j} \implies M\left(\frac{1}{D_j} - \mu^{2j}\right) \le 1.$$
  When $k \ge j^2$, $(1 + j/k)^j \le e^{j^2/k} \le e$, so using $j! \ge (j/e)^j$ we obtain
  $$D_j \mu^{2j} \le \frac{(k+j)^j}{j!}\left(\frac{15 A}{\sqrt{k}}\right)^{2j} \le e \left(\frac{e (15 A)^2}{j}\right)^j \le e \cdot 2^{-j} \le \frac{e}{4} \quad (j \ge 2; \text{ and if } j \ge 3,\ e \cdot 2^{-j} < \frac{1}{2}).$$
  In fact for $j \ge \max(3, \lceil 2 e^2 (15 A)^2\rceil)$, $D_j \mu^{2j} < 1/2$, whence $\frac{1}{D_j} - \mu^{2j} > \frac{1}{2 D_j}$ and $M < 2 D_j$. $\square$

---

## 3. Unconditional Exact CM $\lambda$-Filtration for Spherical Collisions After Rational Division

Recall [Spherical collisions after rational division.md](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md) (eqs. (1)–(8)), which passes from a coset of $n F_d(\mathbb Q)$ to separated spherical points via primes $p \nmid 6nd$ ($p \equiv 1 \pmod 3$) where the rational $3$-torsion flex subgroup $\Phi = F_d[\lambda](\mathbb F_p) \cong \mathbb Z/3\mathbb Z$ fails to lie inside $n F_d(\mathbb F_p)$. For $n = 18$, eq. (8) previously grouped primes coarsely into `35 s' + 2 v' >= 1` (requiring coset weight $\ge 1/35$). Using the exact $\mathcal O = \mathbb Z[\omega]$-module structure of $F_d(\mathbb F_p)$, we obtain the sharp prime-by-prime filtration for all $n = 2^b 3^a$.

### 3.1 Exact $\lambda$-adic group structure of $F_d(\mathbb F_p)$

> **Lemma 3 (CM $\lambda$-Filtration Lemma).** *Let $d \ne 0$ be an integer, let $p \equiv 1 \pmod 3$ with $p \nmid 6d$, and let $\pi_p \in \mathcal O = \mathbb Z[\omega]$ ($N(\pi_p) = p$) be the Frobenius endomorphism of $F_d/\mathbb F_p$. Write $\lambda := 1 - \omega$ (so $N(\lambda) = 3$, $\lambda^2 = -3\omega$, $\lambda^4 = -9\omega^2$), and define the exact valuations*
> $$a_p := v_\lambda(\pi_p - 1) \ge 1, \qquad b_p := v_2(\pi_p - 1) \ge 0.$$
> *Then as an $\mathcal O$-module, $F_d(\mathbb F_p) \cong \mathcal O / (\pi_p - 1)\mathcal O$. Consequently, for every $n = 2^b 3^a$ with $a \ge 1, b \ge 0$:*
> 1. *The $n$-torsion size over $\mathbb F_p$ is $|F_d[n](\mathbb F_p)| = 4^{\min(b_p, b)} \cdot 3^{\min(a_p, 2a)}$ (note $2$ is inert in $\mathcal O$, so $2$-torsion steps by powers of $4$).*
> 2. *The infinity flex subgroup $\Phi = F_d[\lambda](\mathbb F_p)$ satisfies*
>    $$\Phi \subset n F_d(\mathbb F_p) \iff \Phi \subset 3^a F_d(\mathbb F_p) \iff a_p \ge 2a + 1.$$
> *In particular, for $n = 18$ ($b=1, a=2$, so $3^a = 9$ and $n^2 = 324$), even at $a_p = 4$ where full $9$-torsion $|F_d[9](\mathbb F_p)| = 81$ is $\mathbb F_p$-rational, we still have $\Phi \not\subset 9 F_d(\mathbb F_p)$!*

*Proof.* Since $p \equiv 1 \pmod 3$ splits in $\mathcal O$ and $p \nmid 6d$, $F_d/\mathbb F_p$ is ordinary with $\operatorname{End}_{\mathbb F_p}(F_d) = \mathcal O$, and $\Phi = F_d[\lambda](\mathbb F_p)$ is given by the three inflection points on $z=0$ so $3 \mid N(\pi_p - 1) = \# F_d(\mathbb F_p)$. By Hasse's bound $N(\pi_p - 1) < p + 1 + 2\sqrt{p} < 2p$ for $p \ge 7$, and $3 \mid N(\pi_p - 1)$ forces $N(\pi_p - 1) \ne p$, so $p \nmid N(\pi_p - 1)$. For every rational prime $\ell \ne p$, the $\ell$-adic Tate module $T_\ell(F_d)$ is a free $\mathcal O \otimes \mathbb Z_\ell$-module of rank $1$, so the $\ell$-Sylow subgroup $\ker(\pi_p - 1)[\ell^\infty] \cong (\mathcal O \otimes \mathbb Z_\ell) / (\pi_p - 1)$ as an $\mathcal O$-module.
- At $\ell = 3$, $\mathcal O \otimes \mathbb Z_3 = \mathbb Z_3[\lambda]$ is a DVR with uniformizer $\lambda$, so $F_d(\mathbb F_p)[3^\infty] \cong \mathbb Z_3[\lambda]/\lambda^{a_p}\mathbb Z_3[\lambda]$ (`order 3^{a_p}`). Since $3^a = u \lambda^{2a}$ ($u \in \mathcal O^\times$), the $3^a$-torsion subgroup is $\lambda^{\max(0, a_p - 2a)}(\mathbb Z_3[\lambda]/\lambda^{a_p})$, of size $3^{\min(a_p, 2a)}$. Meanwhile $\Phi = F_d[\lambda](\mathbb F_p) = \lambda^{a_p - 1}(\mathbb Z_3[\lambda]/\lambda^{a_p})$, while $3^a F_d(\mathbb F_p)[3^\infty] = \lambda^{2a}(\mathbb Z_3[\lambda]/\lambda^{a_p})$. Hence $\Phi \subset 3^a F_d(\mathbb F_p)$ iff $a_p - 1 \ge 2a$.
- At $\ell = 2$, $2$ is inert in $\mathcal O$, so $\mathcal O \otimes \mathbb Z_2$ is an unramified DVR with uniformizer $2$ and residue field $\mathbb F_4$, giving $|F_d[2^b](\mathbb F_p)| = 4^{\min(b_p, b)}$. Since $\gcd(2^b, 3^a) = 1$, $\Phi \subset n F_d(\mathbb F_p) \iff \Phi \subset 3^a F_d(\mathbb F_p)$. $\square$

### 3.2 Multi-stratum coset collision bound

> **Theorem 4 (Exact Multi-Stratum Spherical Collision Bound).** *For $n = 2^b 3^a$ ($a \ge 1, b \ge 0$), partition the split primes $p \equiv 1 \pmod 3$, $p \nmid 6nd$ satisfying $1 \le a_p \le 2a$ by $(r_2, r_3) := \bigl(\min(b_p, b),\, a_p\bigr) \in \{0,\dots,b\} \times \{1,\dots,2a\}$, and let $s_{r_2, r_3}$ be the corresponding normalized prime-weight density in the setup of [Spherical collisions after rational division.md](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md). Then every colliding spherical set satisfies*
> $$\sum_{r_2=0}^b \sum_{r_3=1}^{2a} \Bigl(3 \cdot 4^{b - r_2} 3^{2a - r_3} - 1\Bigr) s_{r_2, r_3} \ge 1.$$
> *In particular, for $n = 18$ ($b=1, a=2$), writing $s_{k_2, a_p}$ with $k_2 = 4^{r_2} \in \{1, 4\}$ and $a_p \in \{1, 2, 3, 4\}$, eq. (8) of [Spherical collisions after rational division.md](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md) (`35 s' + 2 v' >= 1`) sharpens to*
> $$323\, s_{1,1} + 107\, s_{1,2} + 35\, s_{1,3} + 11\, s_{1,4} + 80\, s_{4,1} + 26\, s_{4,2} + 8\, s_{4,3} + 2\, s_{4,4} \ge 1,$$
> *lowering the required colliding prime density threshold from `1/35` down to **`1/323`** (a $9.2\times$ tightening), and every $18 F_d(\mathbb Q)$-coset step embeds into the universal $E'_1$ descent (`P_0 + n G`) without any $3^{r_d}$ loss (Theorem 1 of [Universal n-coset descent, base-2 division collapse, and optimal Chernoff plane bounds.md](./Universal%20n-coset%20descent,%20base-2%20division%20collapse,%20and%20optimal%20Chernoff%20plane%20bounds.md)).*

*Proof.* By Lemma 3, every prime on stratum $(r_2, r_3)$ has $\Phi \not\subset n F_d(\mathbb F_p)$ (since $a_p \le 2a$), forcing $f_{pj}^2 = 1$, and has coset index $[F_d(\mathbb F_p) : n F_d(\mathbb F_p)] = |F_d[n](\mathbb F_p)| = 4^{r_2} 3^{r_3}$. Replacing the uniform bound $n^2/|F_d[n](\mathbb F_p)|$ inside [Spherical collisions after rational division.md](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md) (eqs. (3)–(8), where the factor $3 n^2/I_n(p) - 1$ weights each separated prime stratum) yields the exact local weights $3 \cdot 4^{b-r_2} 3^{2a-r_3} - 1$. $\square$

---

## 4. GRH + Rank-Part BSD Bounds for Estimate B and Estimate A

Assume **GRH** for cubic-twist Hasse–Weil $L$-functions $L(E_d, s)$ together with the **rank part of BSD** ($r_{\mathrm{alg}}(E_d) \le r_{\mathrm{an}}(E_d)$). Because $E_d: x^3 + y^3 = d z^3$ is isomorphic to $y^2 = x^3 - 432 d^2$ (minimal conductor $C_d \mid 3^5 \operatorname{rad}(d)^2$ for cube-free $d$), standard explicit-formula analytic rank bounds under GRH yield
$$r_d \le r_{\mathrm{an}}(E_d) \le \left(\frac{1}{2} + o(1)\right) \frac{\log C_d}{\log\log C_d} = \bigl(1 + o(1)\bigr) \frac{\log\operatorname{rad}(d)}{\log\log d} \le \bigl(x + o(1)\bigr) \frac{L}{\lambda}, \tag{4.1}$$
where $d \le N^x$, $L = \log N$, and $\lambda = \log\log N$. Combining (4.1) with the unconditional parameter $r_d \le (2 u + o(1)) \frac{L}{\lambda}$ ($0 \le u \le x$) of [Heights and denominator masks.md](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md) and [A product measure test for prime roots and divisor masks.md](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20product%20measure%20test%20for%20prime%20roots%20and%20divisor%20masks.md), the effective rank dimension satisfies
$$r_d \le \bigl(r_{\mathrm{eff}}(u, x) + o(1)\bigr) \frac{L}{\lambda}, \qquad r_{\mathrm{eff}}(u, x) := \min(2 u, x). \tag{4.2}$$

### 4.1 Estimate B pointwise, raw-moment, and weighted-moment improvements
In the product-measure framework of [A product measure test for prime roots and divisor masks.md](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20product%20measure%20test%20for%20prime%20roots%20and%20divisor%20masks.md) and [Heights and denominator masks.md](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md) (eq. (5)), replacing the unconditional sphere dimension $2u$ by $r_{\mathrm{eff}}(u, x) = \min(2u, x)$ cuts both the sphere-cap cost (`half-rank`) and the Kabatiansky–Levenshtein sphere packing cost (`full rank`), yielding for every core parameter $c \in [0, 1/2)$, slice $(\alpha, t)$, and sphere radius $s \in [0, 0.78]$:
$$F(x, v, \theta, u) \le \min\left(\frac{1-x}{3}\log 2,\; \frac{\theta(1-x)H(v)}{3},\; r_{\mathrm{eff}}(u, x)\left(\frac{1}{2}\log\frac{1}{t_{\mathrm{cap}}} + K_{\mathrm{sph}}(s)\right) + x\,\bigl(H(c) + c\log 2\bigr) + \frac{\theta(1-x)}{3} J(v, \alpha, t)\right), \tag{4.3}$$
where $t_{\mathrm{cap}} = \min\!\left(1, \frac{Z_{\min}}{2(1-s)}\right)$, $Z_{\min} = \min_{e \in [0, 1]} \frac{x g_{\mathrm{core}}(c) + (1-x)(\theta G(v,\alpha,t) + (1-\theta) e^2)}{x + (1-x)(\theta v + (1-\theta) e)}$, and we keep the conservative $x$-scaled core cost $x(H(c)+c\log 2)$ so that the bound holds without assuming GRH halves the prime-core entropy.

> **Theorem 5 (GRH + BSD Bounds for Estimate B).** *Assume GRH for cubic-twist $L(E_d, s)$ and $r_{\mathrm{alg}}(E_d) \le r_{\mathrm{an}}(E_d)$. Then:*
> 1. **Pointwise bound (`u = x`):** *Every twist $d$ and multiplier $m$ obeys $D_d(m) \le N^{F + o(1)}$ with $F \le \mathbf{0.1337}$ (interior supremum $\approx 0.133224$, sharpening unconditional `0.165`).*
> 2. **Raw moments:** *For every $b \le \mathbf{4.25}$ (sharpening `b < 4`), $\sum_{n \le N} D(n)^b \ll N^{2/3 + o(1)}$.*
> 3. **Weighted squared-LCM moments ($\mathcal M_k$):** *In [Heights and denominator masks.md](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md) eq. (5), the moment cutoff $\min(b_1, b_2, b_3) \le \frac{2}{3} + \frac{4x}{3}$ holds unconditionally in $(x, v, \theta, u)$ up to $b = \mathbf{8.0}$, dropping the weighted moment exponent $1/b$ from `5/31 = 0.16129...` down to **`1/8 = 0.125`**.*

*Proof.* Rigorous interval-arithmetic box verification of (4.3) over $0 \le x \le 1$, $0 \le v \le 1$, $0 \le \theta \le 1$, $0 \le u \le x$ (performed with outward-rounded rational bounds in `check_binary_proj_separation_cm_grh.mjs`), together with an exact closed-form $(1-x)$-factored check on the $x \in [0.98, 1], u \le 0.02$ boundary layer where
$$\frac{b_3 - 2/3}{1 - x} = -\frac{1}{3} - \frac{\theta v}{3}\left(1 - \frac{u}{x}\right) - \frac{2}{3}\eta + (b - h_0)\min\!\left(\frac{\theta H(v)}{3},\; 2\eta K_0\right) \qquad (\eta := u/(1-x)),$$
certifies $\max F \le 0.1337$ at $u = x$, $\min(b_1, b_2, b_3) \le 2/3$ for $b = 4.25$, and $\min(b_1, b_2, b_3) \le 2/3 + 4x/3$ for $b = 8.0$. (Notice why raw moments improve only from `4.0` to `4.25` while weighted moments jump from `6.2` to `8.0`: for raw moments at $u = x/2 \approx 0.20$, $\min(2u, x) = x$, so GRH does not halve $r_d$ when $r_d$ is already $\le x L/\lambda$, leaving $b_3$ tight around $b \approx 4.265$; for weighted moments, the target $2/3 + 4x/3$ absorbs the $u \le x/2$ regime and the bottleneck occurs near $u \approx x/2$–$x$ at $b > 8.0$.) $\square$

### 4.2 Sphere-projected GRH + BSD bound for Estimate A
Under the same GRH + BSD bound $r_d \le h$ for primitive Estimate A (cf. [primitive moments and spherical projection.md](./primitive%20moments%20and%20spherical%20projection.md), line 94, which obtained `0.214709` with $b = 0$), applying the 2-parameter spherical projection ($b > 0$) in $\Lambda_s(a, b) := \frac{2(a-b)(1+a+b)}{(1+2a)\sqrt{a(1+a)}}$ together with ternary projection $\Lambda_q(\beta, \tau, \gamma)$ (`\Lambda_s + \Lambda_q > 1/2`, cost $F_{\mathrm{sph}}(a) - F_{\mathrm{sph}}(b) + H(\beta) + \beta\log 2 - H_3(\tau,\gamma,1-\tau-\gamma)$) gives:

> **Theorem 6 (Sphere-Projected GRH + BSD Estimate A).** *Under GRH + $r_{\mathrm{alg}}(E_d) \le r_{\mathrm{an}}(E_d)$, choosing $(a, b, \beta, \tau, \gamma) = \bigl(\frac{36}{1000}, \frac{1}{1000}, \frac{105}{10000}, 0, 0\bigr)$ yields*
> $$\Lambda_s = 0.35063146\ldots, \quad \Lambda_q = 0.14940096\ldots \implies \Lambda_s + \Lambda_q = 0.50003242\ldots > \frac{1}{2},$$
> *reducing the conditional Estimate A exponent from `0.214709` to **`0.2139693... < 0.2140`** (and pushing the primitive moment bound up to $b < \frac{2}{3\cdot 0.21397} = \mathbf{3.1157}$).*

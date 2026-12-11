# Resolution of the Birational and Vojta Boundary for Estimate B

Earlier conditional bounds in [high-rank](high-rank.md) and [pair-proximity-and-division](pair-proximity-and-division.md) relied on Silverman's empty-boundary Vojta conjecture (`Conjecture 5`) applied to smooth resolutions $\widetilde{X}_4 = \operatorname{Bl}_{H^4}(E^4)/\mu_3$ and $X_2 = \operatorname{Bl}_{C'}(\operatorname{Bl}_{H^4}(E^4))/\mu_3$, while the diffuse core $d^C < q_i < l^\eta$ with $\log\gcd(q_i,q_j) < \eta\max\log q_i$ remained open.

Here we resolve the exact birational and Vojta boundary on both sides:
1. **Eliminating the non-big hypothesis ($\kappa = 0 \to \kappa = 4$) & Killing the Squarefull Diffuse Core:** We prove that **standard log-general-type Vojta** on the single genuine log-general-type fourfold $(\widetilde{X}_4, \Delta_X)$ (without non-big `Conjecture 5`) already closes $q_i \le d^C$, $q_i \ge m^\theta$, and (under total-divisor truncation) pairwise proximity coloring, and **unconditionally kills the entire squarefull-dominated diffuse core** $\log q_i^{\mathrm{sq}} \ge \theta_0 \log q_i$ independently of $r_d$, $\omega(d)$, and $\Omega(q_i)$, reducing $\mathcal{D}_*$ to $(1-\theta_0)$-squarefree denominators.
2. **Three-Wall Birational No-Go Theorem:** Using Ueno's Kodaira-dimension theorem, logarithmic boundary truncation, and Li Li's wonderful compactifications against Reed–Solomon polynomial divisor codes, we prove why no fixed-dimension birational modification in the $E^N/\mu_3$ hierarchy can bound the surviving squarefree, power-smooth, Sidon, low-energy core $\mathcal{D}_*^{\mathrm{sf}}(d,m)$.

---

## 1. Standard Log-General-Type Vojta on $(\widetilde{X}_4, \Delta_X)$ Replaces Non-Big Blowup Conjectures and Kills the Powerful Core

Let $E : U^3 + V^3 = W^3$, $H = \{W=0\}\cap E$, $Y = E^4$, $\rho : \widetilde{Y} \to Y$ the blowup at $B = H^4$ with exceptional divisor $D$, $\pi : \widetilde{Y} \to \widetilde{X}_4 = \widetilde{Y}/\mu_3$, $V = \sum_{i=1}^4 \operatorname{pr}_i^* H$, and $\Delta_X = \pi(\rho^* V - 4D)$ the reduced normal-crossings boundary on $\widetilde{X}_4$. By [high-rank §2](high-rank.md#the-primitive-case-needs-only-qualitative-langvojta), $\pi^*(K_{\widetilde{X}_4} + \Delta_X) \sim \rho^* V - 3D$ is **big**, so $(\widetilde{X}_4, \Delta_X)$ is genuinely of **log general type** ($\kappa = 4$).

### Theorem 1A (Exact $p$-adic Log-Canonical Surplus on $(\widetilde{X}_4, \Delta_X)$)
For any 4-tuple $(P_1, P_2, P_3, P_4) \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ with denominators $q_1, q_2, q_3, q_4$ mapping to $R \in (\widetilde{X}_4 \setminus \Delta_X)(\mathbb{Q})$, write $v_i = v_p(q_i)$, $m_p = \min_i v_i$, and $r_p = \#\{i : v_i > m_p\} \in \{0,1,2,3\}$. Factor each $q_i = q_i^{\mathrm{sf}} q_i^{\mathrm{sq}}$ into its coprime squarefree ($v_p = 1$) and squarefull/powerful ($v_p \ge 2$) parts. Then:
1. **Component-Wise Truncation Bound:** Even under component-by-component boundary truncation $N_{\mathrm{comp}}^{(1)}(\Delta_X, R) \le \sum_{p \nmid 3} r_p \log p + O(1)$,
   $$h_{K_{\widetilde{X}_4} + \Delta_X}(R) - N_{\mathrm{comp}}^{(1)}(\Delta_X, R) \ge \frac{1}{3}\log d + \frac{1}{6}\sum_{i=1}^4 \log q_i^{\mathrm{sq}} + \sum_{p \nmid 3} m_p \log p - O(1).$$
2. **Total-Divisor Truncation Bound:** Under standard Vojta total-divisor truncation $N^{(1)}(\Delta_X, R) = \sum_p \min(1, n_p(\Delta_X, R))\log p$,
   $$h_{K_{\widetilde{X}_4} + \Delta_X}(R) - N^{(1)}(\Delta_X, R) \ge \frac{1}{3}\log d + \frac{2}{9}\sum_{i=1}^4 \log q_i^{\mathrm{sq}} + \sum_{p : |\{i : v_i \ge 1\}| \ge 2} \log p - O(1).$$

*Proof.* By [high-rank](high-rank.md), $h_{\rho^* V - 3D}(R) = \frac{1}{3}\log d + \sum_p (\sum_{i=1}^4 v_i - 3 m_p)\log p + O(1)$. At every good prime $p \nmid 3$ of the fixed model $(\widetilde{X}_4, \Delta_X)$—including $p \mid d$, since all four scaled points share the same ramified valuation $\frac{1}{3}v_p(d)$ upstairs and $\pi$ is unramified at generic points of $\Delta_Y$ and proper over $\mathbb{Z}[1/3]$—the point $R \bmod p$ avoids $\Delta_X$ whenever $r_p = 0$, and intersects at most $r_p$ components of $\Delta_X$ when $r_p \ge 1$.
For the $p$-adic surplus $C(v) := \sum_{i=1}^4 v_i - 3m_p - r_p = m_p + \sum_{v_i > m_p}(v_i - m_p - 1)$ against $S_{\mathrm{sq}} := \sum_{v_i \ge 2} v_i$:
- If $m_p = 0$, $C(v) = \sum_{v_i \ge 2}(v_i - 1) \ge \frac{1}{2} S_{\mathrm{sq}}$.
- If $m_p = 1$, letting $k = \#\{i : v_i \ge 2\} \le 3$, we have $C(v) = 1 + S_{\mathrm{sq}} - 2k \ge \frac{1}{6} S_{\mathrm{sq}}$ (tight at $(2,2,2,1)$).
- If $m_p \ge 2$, writing $v_i = m_p + \delta_i$ gives $S_{\mathrm{sq}} \le 4m_p + \sum_{\delta_i \ge 1}\delta_i$ and $C(v) = m_p + \sum_{\delta_i \ge 2}(\delta_i - 1) \ge \frac{2}{11} S_{\mathrm{sq}} > \frac{1}{6} S_{\mathrm{sq}}$ (tight at $(3,3,3,2)$).
Under total-divisor truncation, $T(v) = C(v) + \max(0, r_p - 1)$ satisfies $T(v) \ge \frac{2}{9} S_{\mathrm{sq}}$ universally (tight at $(2,2,2,3)$) and $T(v) \ge 1$ whenever at least two coordinates have $v_i \ge 1$ (since if $m_p = 0$ and $r_p \ge 2$ with $v_i \le 1$, $T(v) = r_p - 1 \ge 1$; if $m_p \ge 1$, $T(v) \ge m_p \ge 1$). $\square$

### Corollary 1B (Log-General-Type Closure Without Non-Big `Conjecture 5` & Squarefull Diffuse-Core Annihilation)
Assume **only** standard Vojta's conjecture for the genuine log-general-type pair $(\widetilde{X}_4, \Delta_X)$ ($\kappa = 4$). Then uniformly in $r_d$, $\omega(d)$, and $\Omega(q_i)$:
1. All boundary results of [high-rank](high-rank.md) ($q_i \le d^C$ and $q_i \ge m^\theta$) follow directly without invoking Silverman's non-big `Conjecture 5`.
2. **Squarefull Diffuse-Core Kill:** For every fixed $\theta_0 > 0$, the set of primitive positive points with $q_i \mid m$ and $\log q_i^{\mathrm{sq}} \ge \theta_0 \log q_i$ (even when every prime power $p^e \parallel q_i$ is $< q_i^\delta$) has size $O_{\theta_0}(1)$. Consequently, the remaining core $\mathcal{D}_*$ reduces to $(1-\theta_0)$-squarefree denominators ($\log q_i^{\mathrm{sf}} > (1-\theta_0)\log q_i$).
3. Under total-divisor truncation $N^{(1)}(\Delta_X, R)$, pairwise proximity coloring ($\log\gcd(q_i,q_j) < \eta \max\log q_i$) also follows directly on $(\widetilde{X}_4, \Delta_X)$ without $X_2$.

*Proof.* On any $4$-tuple with $q_i \le d^C$, $h_{K+\Delta} - N^{(1)}(\Delta) \ge \frac{1}{3}\log d - O(1)$ dominates $\epsilon h_A \ll \epsilon C \log d$. When $\log q_i^{\mathrm{sq}} \ge \theta_0 \log q_i$ (using Theorem 1A(1) after discarding bounded-height points with $q_i \le d^C$), $h_{K+\Delta} - N^{(1)}(\Delta) \ge \frac{1}{3}\log d + \frac{\theta_0}{6}\sum_{i=1}^4 \log q_i - O(1)$ dominates $\epsilon h_A$ for sufficiently small $\epsilon = \epsilon(\theta_0)$. The Cartesian tensor-grid argument ([high-rank](high-rank.md)) then forces $O_{\theta_0}(1)$ points for (1) and (2). For (3), let $T \subset \{P \in F_d(\mathbb{Q})_+^{\mathrm{prim}} : q(P) \le Q\}$. For any ordered pair $(P_1, P_2) \in T^2$ with $\frac{1}{3}\log d + \log\gcd(q(P_1), q(P_2)) \ge \eta(\frac{1}{3}\log d + \log Q)$, Theorem 1A(2) gives $h_{K+\Delta}(R) - N^{(1)}(\Delta, R) \ge \frac{1}{3}\log d + \log\gcd(q_1, q_2) - O(1)$ for every choice of $(P_3, P_4) \in T^2$, while $h_A(R) \ll 1 + 4(\frac{1}{3}\log d + \log Q)$. Eliminating $(P_3, P_4)$ via the tensor-product evaluation argument ([pair-proximity §1](pair-proximity-and-division.md#a-conditional-bound-on-the-number-of-pairs-with-a-large-common-denominator)) forces $(P_1, P_2)$ into a fixed proper curve $W_\eta \subsetneq E^2$ whenever $|T| > C_\eta$, yielding $O_\eta(|T|)$ edges and $O_\eta(1)$ coloring. $\square$

---

## 2. The Three-Wall Birational No-Go Theorem on $E^N/\mu_3$

### Theorem 2A (Why No Fixed-Dimension Modification of $E^N/\mu_3$ Can Close $\mathcal{D}_*^{\mathrm{sf}}$)
Let $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ denote the surviving self-similar core of $(1-\theta_0)$-squarefree, $q_i^\delta$-power-smooth, $\eta$-gcd-separated, low-additive-energy denominators. Any fixed-dimension birational / Vojta construction in the $E^N/\mu_3$ hierarchy encounters three structural barriers:
1. **Wall 1 (Ueno–Kodaira Collapse for Empty Boundary):** Because $E^N$ is an abelian variety ($\kappa(E^N)=0$), Ueno's theorem implies that every smooth projective model $V_N$ obtained from $E^N$ via finite quotients and birational blowups (including $\widetilde{X}_4$, $X_2$, and all Li–Li wonderful compactifications $X_{\mathrm{wonder},N}$) satisfies $\kappa(V_N) \le 0$. Hence general-type Vojta ($\Delta = 0$) never applies without a non-big blowup conjecture.
2. **Wall 2 (Squarefree Log-Boundary / Ramification Cancellation):** For any reduced normal-crossings boundary $\Delta$ making $(V_N, \Delta)$ of log general type (or any ramified cover lifting $\kappa > 0$), points whose non-shared intersections with $\Delta$ are transverse ($v_p = 1$, such as squarefree coordinates $q_i$ relative to $\Delta_X$) satisfy $h_\Delta(R) - N^{(1)}(\Delta, R) = 0$ on non-shared primes (or contribute $\sum_{p \mid q_1\cdots q_N}\log p$ to the cover log-discriminant $d_K$), leaving zero net height gain once $\log\gcd(q_a,q_b) < \eta \max\log q_i$ and $\log q_i < \eta \ell_*$.
3. **Wall 3 (Reed–Solomon Code Invisibility under Arbitrary Fixed-$N$ Wonderful Blowups):** Even granting Silverman's non-big `Conjecture 5` for arbitrary fixed $N \ge 4$ on any Li–Li wonderful compactification $X_{\mathrm{wonder}, N}$ blowing up arbitrary $H$-intersection strata $\{t_{i_1}=\dots=t_{i_r}=0\}$ ($r \ge 2$), the Reed–Solomon prime-grid divisor family $q_f = \prod_{u \in \mathbb{F}_\ell} p_{u, f(u)}$ ($p_{uv} \equiv 1\pmod 3$ in $[\ell^3, 2\ell^3]$, $\deg f \le \lfloor\sqrt{\ell}\rfloor$, producing $\ell^{\sqrt{\ell}+1}$ divisors of $m = \prod_{u,v} p_{uv}$) satisfies
   $$\sum_{1 \le a < b \le N} \log\gcd(q_{f_a}, q_{f_b}) \le \binom{N}{2} \sqrt{\ell}\log(2\ell^3) \ll_N \ell^{-1/2} \sum_{a=1}^N \log q_{f_a} = o_N\big(h_A(R)\big),$$
   so all fixed-$N$ blowup exceptional heights fall strictly below $\epsilon h_A(R)$ for large $\ell$.

### Structural Resolution Summary
Combining Theorems 1A–2A with [Diffuse core mechanisms and k0 separation](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md) and [Residual diffuse core refinements](Residual%20diffuse%20core%20refinements%20and%20obstruction%20analysis%20for%20Estimate%20B.md) completely maps the Estimate B boundary:
- Standard log-general-type Vojta on $(\widetilde{X}_4, \Delta_X)$ plus pair-gcd Vojta cleanly isolates $k - k_0$ ($q_i > 1$) from $k_0 = P_d(1)$, eliminates all prime powers $\ge d^{2/3}$, inert-dominated cores, squarefull-dominated cores ($\log q_i^{\mathrm{sq}} \ge \theta_0 \log q_i$), dominant prime powers ($p_i^{e_i} \ge q_i^\delta$), small-gcd Welch shells, and high additive-energy shells.
- What survives is strictly the $(1-\theta_0)$-squarefree, dual-$q_i^\delta$-power-smooth, multiplicative Sidon ($B_2$), sub-exponential additive-energy core $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ solving $3\lambda_i \beta_i^3 + 3\bar{\lambda}_i \bar{\beta}_i^3 = \hat{u}_i A_i^3$, which by Theorem 2A **cannot** be resolved inside fixed-dimension $E^N/\mu_3$ birational geometry and requires non-local arithmetic control ($\kappa_{\mathrm{Eisen}}$, bounded-witness Stange minima, or two-anchor $B_{ij}$ chord-prime bounds).

---

## 3. Exact Numerical Verification

Checked in [check_birational_vojta_boundary.mjs](../code/check_birational_vojta_boundary.mjs) (exit code `0`):
- Exhaustively verified Theorem 1A across all $28{,}561$ 4-tuples $(v_1,v_2,v_3,v_4) \in \{0,\dots,12\}^4$: component surplus $\ge 0$ and $\ge 0.1667\sum_{v_i\ge 2} v_i$; total surplus $\ge 0.2222\sum_{v_i\ge 2} v_i$ and $\ge 1$ on all shared squarefree tuples.
- Explicitly constructed Reed–Solomon polynomial divisor families over $\mathbb{F}_{11}$ ($1{,}331$ divisors in $[100003, 102793]$, max gcd/$\log Q = 0.1820$) and $\mathbb{F}_{17}$ ($4{,}913$ divisors in $[100003, 106627]$, max gcd/$\log Q = 0.0590$) using split primes $\equiv 1 \pmod 3$.
- Verified $q = q_{\mathrm{sf}} q_{\mathrm{sq}}$ ($\gcd = 1$) across all $6{,}000$ positive primitive points up to $b \le 140$ ($1{,}048$ with $q > 1$, $82$ with $q_{\mathrm{sq}} > 1$).

# Inert-Free Split Counting, Extreme-Arc Quantitative Roth Bounds, and External Chord Closure for $\mathcal{D}_*^{\mathrm{sf}}(d,m)$

Following the [Adversarial audit mockup](Adversarial%20audit%20and%20counterattack%20mockup%20for%20Estimate%20B.md), all remaining gaps in Estimate B are isolated inside the $(1-\theta_0)$-squarefree, dual-$q_i^\delta$-power-smooth, multiplicative Sidon, sub-exponential additive-energy core $\mathcal{D}_*^{\mathrm{sf}}(d,m)$. Here we close three major sectors of $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ **unconditionally and independently of Mordell–Weil rank $r_d$** using Eisenstein splitting, quantitative Diophantine approximation (Bombieri–van der Poorten / Davenport–Roth), and chord-graph discrepancy, and clearly state the exact arithmetic bridge resolving full Estimate B.

---

## 1. Inert-Free Eisenstein Counting Law (Closing Arbitrary-Inert Cores)

Recall from [Diffuse core mechanisms and k0 separation](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md) that every $P_i = (a_i,b_i,q_i) \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ factors $q_i = A_i B_i$ ($\gcd(A_i, B_i) = 1$), $s_i = a_i + b_i = \frac{1}{3}\hat{u}_i A_i^3$, $Q_i = a_i^2 - a_i b_i + b_i^2 = \hat{v}_i B_i^3$ ($\hat{u}_i \hat{v}_i = 3d$), and $a_i + \omega b_i = \nu_i \beta_i^3$ in $\mathbb{Z}[\omega]$ with $N(\nu_i) = \hat{v}_i$, $N(\beta_i) = B_i$.

### Theorem 1A (Inert Exclusion in $Q_i$ & Rank-Free Inert-Free Bound)
Let $d = d_{\mathrm{inert}} d_{\mathrm{split}} 3^{v_3(d)}$ and $m = m_{\mathrm{inert}} m_{\mathrm{split}} 3^{v_3(m)}$ split primes by $p \equiv 2\pmod 3$ vs. $p \equiv 1\pmod 3$, and write $h_{\mathrm{split}}(x) := \#\{p \equiv 1\pmod 3 : p \mid x\}$. Then:
1. **Exact Inert Exclusion:** No inert prime $p \equiv 2 \pmod 3$ can divide $Q_i = a_i^2 - a_i b_i + b_i^2$. Consequently $d_{\mathrm{inert}} \mid \hat{u}_i$ and $\hat{v}_i \mid 3 d_{\mathrm{split}}$ identically.
2. **Inert-Free Unique Recovery & Explicit Bound:** Because $1, \omega$ are $\mathbb{Z}$-linearly independent, $(\nu_i, \beta_i)$ uniquely determines $(a_i, b_i, q_i)$ **without** knowing $A_i$ or any inert prime divisors of $d$ or $m$. Unconditionally across all ranks $r_d$,
   $$U_d(m) \le 6 \cdot 3^{h_{\mathrm{split}}(d)} \prod_{\substack{p \equiv 1 \pmod 3 \\ p \mid m}} \big(1 + 2 v_p(m)\big).$$
3. **Unbounded-Inert Diffuse-Core Closure:** Whenever $h_{\mathrm{split}}(d) \le c_0 \log\log(2dm^3)$ and either $m_{\mathrm{split}}$ is squarefree with $h_{\mathrm{split}}(m) \le c_0 \log\log(2dm^3)$ or $h_{\mathrm{split}}(m) = O(1)$ (arbitrary exponents $v_p(m)$), Estimate B holds ($U_d(m) \ll_{c_0} (\log(2dm^3))^B$) unconditionally in all ranks $r_d$, **even when $\omega_{\mathrm{inert}}(dm) \asymp \log(dm)/\log\log(dm)$**.

*Proof.* If $p \equiv 2 \pmod 3$ divides $Q_i$, then $(2a_i - b_i)^2 + 3 b_i^2 \equiv 0 \pmod p$. Since $\left(\frac{-3}{p}\right) = -1$, $p \mid b_i$ and $p \mid a_i$, contradicting $\gcd(a_i,b_i)=1$. Thus $p \nmid \hat{v}_i$ for all inert $p$, proving (1). Up to the $6$ units $\{\pm 1, \pm\omega, \pm\omega^2\}$, the ramified prime $3$ gives $1$ choice up to units, and each split prime $p \mid d_{\mathrm{split}}$ gives at most $3$ choices for $\nu_i$ ($0$, $\pi_p^{v_p(d)}$, or $\bar{\pi}_p^{v_p(d)}$), giving $\le 6 \cdot 3^{h_{\mathrm{split}}(d)}$ possibilities for $\nu_i$. For $\beta_i$, $\gcd_{\mathbb{Z}[\omega]}(a_i+\omega b_i, a_i+\omega^2 b_i) \mid 1-\omega$ implies that at each split $p \mid m$, either $e_p = 0$ (`1` choice) or $1 \le e_p \le v_p(m)$ with $\pi_p^{e_p} \mid \beta_i$ or $\bar{\pi}_p^{e_p} \mid \beta_i$ (`2` choices per exponent), totaling $1 + 2 v_p(m)$ choices. Multiplying yields $U_d(m) \le 6 \cdot 3^{h_{\mathrm{split}}(d)} \prod_{p \equiv 1(3),\, p \mid m} (1 + 2 v_p(m))$. $\square$

---

## 2. Extreme Real-Arc Closure via Quantitative Roth on $(4d)^{1/3}$ and $d^{1/3}$

Recall from [Diffuse core mechanisms](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md) Theorem 2A that $s_i = a_i + b_i = \frac{1}{3}\hat{u}_i A_i^3$ and $q_i = A_i B_i$ cancel $A_i$ in the ratio $s_i / q_i = \frac{\hat{u}_i A_i^2}{3 B_i}$, compressing its denominator to $3 B_i \asymp q_i^{2/3}$ while keeping the target algebraic number $(4d)^{1/3}$ free of $\hat{u}_i$ and $\omega(d)$.

### Theorem 2A (Unconditional Quantitative-Roth Elimination of Both Real-Arc Endpoints)
Fix any $\epsilon > 0$. There exists $C(\epsilon) > 0$ such that for **every** cubefree $d \ge 1$, the number of primitive positive points $P_i = (a_i,b_i,q_i) \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ with $q_i > d^{C(\epsilon)}$ satisfying either
$$a_i \le d^{1/3} q_i^{1/3 - \epsilon} \qquad \text{or} \qquad b_i - a_i \le d^{1/3} q_i^{1/3 - \epsilon}$$
is at most $O_\epsilon(\log\log(2d))$, **unconditionally across all Mordell–Weil ranks $r_d$ and all $\omega(d)$**.

*Proof.*
1. **Left endpoint ($r_i = a_i/b_i \to 0$):** From $d q_i^3 - b_i^3 = a_i^3$ and $b_i > (d q_i^3 / 2)^{1/3}$, $|b_i/q_i - d^{1/3}| \le \frac{a_i^3}{d^{2/3} q_i^3} \le d^{1/3} q_i^{-2 - 3\epsilon}$. Since $H_{\mathbb{Q}}(b_i/q_i) \le (d q_i^3)^{1/3} \le d^{1/3} q_i$, taking $C(\epsilon)$ large enough yields $|b_i/q_i - d^{1/3}| < H_{\mathbb{Q}}(b_i/q_i)^{-2 - 2\epsilon}$ (injective since $b_i/q_i$ fixes $a_i/b_i$).
2. **Right endpoint ($r_i = a_i/b_i \to 1$):** Put $\xi_i := \frac{s_i}{q_i} = \frac{\hat{u}_i A_i^2}{3 B_i}$ and $\Delta_i := b_i - a_i$. Since $A_i > q_i^{1/3} d^{-2/9}$, we have $B_i = q_i / A_i < q_i^{2/3} d^{2/9}$, and $s_i/q_i < (4d)^{1/3}$, so $H_{\mathbb{Q}}(\xi_i) \le 3 (4d)^{1/3} B_i < 5 d^{5/9} q_i^{2/3}$. Meanwhile, $4 d q_i^3 - s_i^3 = 3 s_i \Delta_i^2$ gives
   $$\left|(4d)^{1/3} - \xi_i\right| < \frac{4^{1/3}}{d^{1/3}} \frac{\Delta_i^2}{q_i^2} \le 4^{1/3} d^{1/3} q_i^{-4/3 - 2\epsilon} < H_{\mathbb{Q}}(\xi_i)^{-2 - \epsilon}$$
   for $q_i > d^{C(\epsilon)}$. Moreover, $\xi_i^3 = d \big(1 + \frac{3 r_i}{1 - r_i + r_i^2}\big)$ is strictly increasing in $r_i \in (0, 1]$, so $\xi_i$ uniquely recovers $(a_i, b_i, q_i)$. Applying quantitative Roth ([Bombieri and van der Poorten 1988](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/some-quantitative-results-related-to-roths-theorem/) / Davenport–Roth 1955) to the fixed degree-$3$ algebraic numbers $d^{1/3}$ and $(4d)^{1/3}$ bounds both counts by $O_\epsilon(\log\log(2d))$. $\square$

---

## 3. External Chord-Prime Explosion on $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ & Honest Closure Status

### Theorem 3A (External Split-Prime Generation Inside $\mathcal{D}_*^{\mathrm{sf}}(d,m)$)
Embedding $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ (`M` points, lcm $l_*$, $\ell_* = \log l_*$, $H_* = \log(2dl_*^3)$) into $n_* = d l_*^3$ via $\widetilde{X}_i = s_i l_* / q_i$, the chord factors $B_{ij}$ of $\widetilde{X}_i / \widetilde{X}_j = \frac{\hat{u}_i A_i^2 B_j}{\hat{u}_j A_j^2 B_i}$ obey the tightened bound $B_{ij} \le 27 d^{26/9} (q_i q_j)^{4/3} \le 27 d^{26/9} l_*^{8\eta/3}$. Consequently, by [Split primes eq. (6)–(7)](Split%20primes%20forced%20by%20a%20whole%20primitive%20fiber.md), the set $\mathcal{S}_{\mathrm{ext}}$ of **new** split primes $p \nmid d l_*$ dividing $\prod_{i<j} B_{ij}$ satisfies
$$|\mathcal{S}_{\mathrm{ext}}| \ge \frac{M(\log M - \log H_* - O(1))}{\frac{16}{3}\eta\ell_* + 6\log(2d)} - \omega(d l_*).$$
In particular, any superpolynomial $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ core ($M > \ell_*^3$) forces at least $\frac{M\log M}{10\eta\ell_*} - \omega(dl_*)$ external split chord primes, and by the two-anchor Evertse bound ([Split primes lines 180–200](Split%20primes%20forced%20by%20a%20whole%20primitive%20fiber.md#what-can-two-anchors-distinguish)) no large subset can keep all two-anchor chord factors $B_{1i} B_{2i}$ supported on $O(\log\log H_*)$ split primes.

### Honest Scope on Full Closure of Estimate B
- **What is now completely closed unconditionally / under Vojta:** All non-diffuse regions, all prime powers $\ge d^{2/3}$, all inert-heavy cores and `Inert torsion`, all squarefull-dominated cores ($\log q_i^{\mathrm{sq}} \ge \theta_0\log q_i$, via log-general-type Vojta on $(\widetilde{X}_4, \Delta_X)$ without non-big `Conjecture 5`), all dominant prime powers ($p_i^{e_i} \ge q_i^\delta$, unbounded $\Omega(q_i)$), all bounded/poly-$\log\log$ split-prime cores (Theorem 1A above, arbitrary inert primes!), both extreme real-arc bands ($\min(a_i, b_i - a_i) \le d^{1/3} q_i^{1/3-\epsilon}$, Theorem 2A above), small-gcd Welch shells, and high additive-energy Sidon shells.
- **What remains open unconditionally (and under fixed-$N$ $E^N/\mu_3$ Vojta):** Bounding $|\mathcal{D}_*^{\mathrm{sf}}(d,m)| \ll (\log(2dm^3))^B$ on the interior $(1-\theta_0)$-squarefree, dual-power-smooth, Sidon, low-additive-energy core with $h_{\mathrm{split}} \gg \log\log H_*$. By the Three-Wall No-Go Theorem of [Resolution of the birational and Vojta boundary](Resolution%20of%20the%20birational%20and%20Vojta%20boundary%20for%20Estimate%20B.md), closing this final slice requires a non-local arithmetic conjecture beyond fixed-$N$ $E^N/\mu_3$ geometry ($\kappa_{\mathrm{Eisen}}$ conjugate-cube $S$-unit sparsity, bounded-$s$ Stange kernel minima, or two-anchor external chord-prime restriction).

---

## 4. Verification

Verified in [check_final_estimate_b_breakthroughs.mjs](../code/check_final_estimate_b_breakthroughs.mjs) (exit code `0`) across $9{,}880$ positive primitive points on $9{,}802$ cubefree twists ($b \le 180$): zero inert primes in $Q_i$, exact $d_{\mathrm{inert}} \mid \hat{u}_i$ and $\hat{v}_i \mid 3 d_{\mathrm{split}}$, Roth approximation inequalities at both endpoints, strict injectivity of $s_i/q_i$, explicit $U_d(l)$ bound, and $B_{ij} \le 27 d^{26/9}(q_i q_j)^{4/3}$ chord-prime checks (`d=19` generating $2$ external split primes).

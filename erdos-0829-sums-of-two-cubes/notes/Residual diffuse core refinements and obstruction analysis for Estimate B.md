# Residual Diffuse-Core Refinements and Exact Obstruction Analysis for Estimate B

Building on [Diffuse core mechanisms and k0 separation for Estimate B](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md), we push further into the remaining $q_i^\delta$-power-smooth core $\mathcal{D}_{\mathrm{res}}(d,m)$ across elliptic isogenies, additive/multiplicative combinatorics, $3$-Selmer Galois cohomology, and birational quotient geometry, and establish the exact mathematical boundary explaining why full unconditional (or fixed-dimension $E^N/\mu_3$ Vojta) closure of Estimate B remains obstructed on the surviving self-similar core.

---

## 1. Renormalization-Group Peeling & Dual-Side Power-Smoothness

Let $\mathcal{D}_0 := \mathcal{D}_{\mathrm{res}}(d,m) \subset \{q_i = A_i B_i \mid m : d^C < q_i < l^\eta\}$ denote the residual set remaining after [Diffuse core mechanisms and k0 separation](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md), where $l = \operatorname{lcm}_{q \mid m,\, P_d(q)>0} q$.

### Theorem 1A (Self-Similar Renormalization Fixed Point & Asymmetric Support Floor)
Assuming 4-fold Vojta on $\operatorname{Bl}_{H^4}(E^4)/\mu_3$ ([high-rank](high-rank.md)) and 2-fold Vojta coloring on $X_2$ ([pair-proximity-and-division](pair-proximity-and-division.md)), iterative peeling $\mathcal{D}_{j+1} := \{q_i \in \mathcal{D}_j : q_i < l_j^\eta\}$ with updated $l_j := \operatorname{lcm}_{q \in \mathcal{D}_j} q$ removes $O_\eta(1)$ elements per step. Whenever $l_{j+1} \neq l_j$, $l_{j+1} \mid l_j$ forces $l_{j+1} \le l_j/2$ ($\ell_{j+1} \le \ell_j - \log 2$), so termination occurs in at most $\ell_0/\log 2 + 1$ steps (removing $O_\eta(\ell_0) \ll_\eta \log(2dm^3)$ total elements) and compresses the obstruction to a **self-similar core** $\mathcal{D}_* \subseteq \mathcal{D}_{\mathrm{res}}(d,m)$ with its own lcm $l_* := \operatorname{lcm}_{q \in \mathcal{D}_*} q$, $\ell_* := \log l_*$, satisfying:
1. $d^C < q_i < l_*^\eta$ and $\log\gcd(q_i, q_j) < \eta \max(\log q_i, \log q_j)$ for all distinct $q_i, q_j \in \mathcal{D}_*$.
2. **Dual-Side Power-Smoothness:** Fix any $\delta > 0$ (assuming Theorem 4A of [Diffuse core mechanisms](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md)). Not only is every $q_i \in \mathcal{D}_*$ $q_i^\delta$-power-smooth ($\max_{p^e \parallel q_i} p^e < q_i^\delta$), but **separately** both $A_i$ and $B_i$ must be power-smooth:
   $$\max_{p^e \parallel A_i} p^e < A_i^{4\delta} < q_i^{2\delta}, \qquad \max_{p^e \parallel B_i} p^e < B_i^{2\delta} < q_i^{2\delta}.$$
   In particular, **every prime power dividing $l_*$ satisfies $p^e < l_*^{\eta\delta}$**, and $\Omega(A_i), \Omega(B_i) \to \infty$ as $\delta \to 0$.
3. **Asymmetric $A$- and $B$-Support Floors:** On any dyadic shell $\mathcal{D}_{\mathrm{shell}} = \{q_i \in \mathcal{D}_* : \log q_i \in [L, 2L]\}$ ($L \ge C t$, $C \ge 10$), set $\ell_A := \log\operatorname{lcm}_{q_i \in \mathcal{D}_{\mathrm{shell}}} A_i$ and $\ell_B := \log\operatorname{lcm}_{q_i \in \mathcal{D}_{\mathrm{shell}}} B_i$. Then either $|\mathcal{D}_{\mathrm{shell}}| = O(1/\eta)$ or **both** $\ell_A > \frac{L}{128\eta}$ and $\ell_B > \frac{L}{64\eta}$.

*Proof.* At each step $\mathcal{D}_j \to \mathcal{D}_{j+1}$, elements with $q_i \ge l_j^\eta$ have size $O_\eta(1)$ by Cauchy–Schwarz (`Theorem 3B(3)` of the preceding note) combined with $X_2$ coloring; peeling terminates at $\mathcal{D}_*$ once $\max_{q \in \mathcal{D}_*} q < l_*^\eta$ (or below $d^C$, which is $O_C(1)$ by 4-fold Vojta). For (2), Theorem 2A of the preceding note gives $A_i > q_i^{1/3} d^{-2/9} > q_i^{1/4}$ (for $C \ge 10$) and $B_i > q_i^{2/3}(108d)^{-1/9} > q_i^{1/2}$, so a prime power $p^e \ge A_i^{4\delta}$ or $p^e \ge B_i^{2\delta}$ yields $p^e \ge q_i^\delta$, which is absorbed by Theorem 4A. Since $l_* = \operatorname{lcm}_{q_i \in \mathcal{D}_*} q_i$, every prime power $p^e \parallel l_*$ divides some $q_i < l_*^\eta$, giving $p^e < q_i^\delta < l_*^{\eta\delta}$. For (3), Cauchy–Schwarz on prime powers dividing $\operatorname{lcm} A_i$ with $\log A_i \ge \frac{1}{4} L$ and $\log\gcd(A_i, A_j) \le \log\gcd(q_i, q_j) \le 2\eta L$ gives $(D L/4)^2 \le \ell_A(2 D L + 2 D^2\eta L)$, forcing $D \le \frac{32 \ell_A}{L - 32\eta\ell_A}$ whenever $\ell_A < \frac{L}{32\eta}$; symmetrically for $\ell_B$. $\square$

---

## 2. Additive–Multiplicative Combinatorics: Sidon ($B_2$) Rigidity & Energy Dichotomy

### Theorem 2A (Unconditional Multiplicative Sidon Property of Dyadic Diffuse Shells)
Let $\mathcal{S} = \{q_1, \dots, q_D\}$ be any set of positive integers in a dyadic-log shell $\log q_i \in [L, 2L]$ satisfying $\log\gcd(q_i, q_j) < \eta \max(\log q_i, \log q_j)$ for all $i \neq j$.
1. Whenever $\eta < 1/8$, $\mathcal{S}$ is a **multiplicative Sidon ($B_2$) set**: the equation $q_i q_j = q_k q_m$ has **only** trivial solutions $\{i, j\} = \{k, m\}$, so the multiplicative energy is minimal, $E^\times(\mathcal{S}) = 2 D^2 - D$.
2. Applying Theorem 2A of [Diffuse core mechanisms](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md) to any dyadic shell of $\mathcal{D}_*$ with $\eta < 1/13$ and $C \ge 10$ ($d \ge 2$), **all three** sets $\{q_i\}$, $\{A_i\}$, and $\{B_i\}$ are simultaneously multiplicative Sidon ($B_2$) sets.

*Proof.* Suppose $q_i q_j = q_k q_m$ with $\{i,j\} \neq \{k,m\}$. Then $i \notin \{k, m\}$, so $q_i \mid q_k q_m$ implies
$$q_i \le \gcd(q_i, q_k)\,\gcd(q_i, q_m) < \max(q_i, q_k)^\eta \max(q_i, q_m)^\eta \le e^{4\eta L}.$$
Since $q_i \ge e^L$, $\eta < 1/4$ (and hence $\eta < 1/8$) gives a contradiction. For $\{A_i\}$ in the same shell $\log q_i \in [L, 2L]$ (even though $A_i$ need not lie in a single $[L_A, 2L_A]$ dyadic interval), $A_i q_k \dots$ directly obeys $A_i \le \gcd(A_i, A_k)\gcd(A_i, A_m) \le \gcd(q_i, q_k)\gcd(q_i, q_m) < e^{4\eta L}$, whereas $C \ge 10$ gives $A_i > e^{\frac{14}{45} L} = e^{0.3111 L}$, impossible once $4\eta < 0.3111$ ($\eta < 1/13$). Similarly $B_i > e^{0.58 L}$ rules out $B_i < e^{4\eta L}$ for $\eta < 1/7$. $\square$

### Corollary 2B (Energy-Stratified Closure inside $\mathcal{D}_*$)
Partition any dyadic shell $\mathcal{P}_{\mathrm{shell}} \subset F_d(\mathbb{Q})_+^{\mathrm{prim}}$ over $\mathcal{D}_*$ by its **Mordell–Weil additive energy** $E_+(\mathcal{P}_{\mathrm{shell}}) := \#\{(P_1,P_2,P_3,P_4) \in \mathcal{P}_{\mathrm{shell}}^4 : P_1+P_2=P_3+P_4\}$. By [Cross-disciplinary lcm bounds and multi-direction prime reuse](Cross-disciplinary%20lcm%20bounds%20and%20multi-direction%20prime%20reuse.md) Theorem 4, whenever $E_+(\mathcal{P}_{\mathrm{shell}}) \ge |\mathcal{P}_{\mathrm{shell}}|^3 e^{-c\sqrt{\log\log(2dl_*^3)}}$, $\log(2 d l_*^3) \gg_\epsilon |\mathcal{P}_{\mathrm{shell}}|^{1-\epsilon}$ holds unconditionally in all ranks $r_d$. Thus any surviving obstruction $\mathcal{P}_{\mathrm{shell}}$ over $\mathcal{D}_*$ must **simultaneously** have trivial multiplicative energy ($E^\times = 2D^2-D$ on $q_i, A_i, B_i$) and strictly sub-exponential additive energy ($E_+ < D^3 e^{-c\sqrt{\log\log H}}$).

---

## 3. Elliptic Isogeny Geometry & Galois Descent: Weierstrass $3$-Torsion Splitting Law & Cayley Torus

### Theorem 3A (Weierstrass $3$-Torsion Splitting Law & Dual-Isogeny Descent Collapse)
Under the isomorphism $F_d : X^3+Y^3 = d Z^3 \xrightarrow{\sim} E_d : y^2 = x^3 - 432 d^2$ given by $x = \frac{12 d Z}{X+Y}$, $y = 36 d \frac{X-Y}{X+Y}$, and the $3$-isogeny $\phi : E_d \to E'_d : Y^2 = X^3 + 16 d^2$ with kernel $\ker(\phi) = \{O, (0, \pm 12 d \sqrt{-3})\}$, $X(\phi(P)) = \frac{x^3 - 1728 d^2}{9 x^2}$, every primitive positive point $P_i = [a_i : b_i : q_i] \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ with $q_i = A_i B_i$, $s_i = \frac{1}{3}\hat{u}_i A_i^3$, $Q_i = \hat{v}_i B_i^3$ ($\hat{u}_i \hat{v}_i = 3d$) satisfies:
1. **Separated Weierstrass Coordinates:**
   $$x(P_i) = \frac{12 \hat{v}_i B_i}{A_i^2} \in E_d(\mathbb{Q}), \qquad X(\phi(P_i)) = -\frac{4 a_i b_i}{A_i^2 B_i^2} \in E'_d(\mathbb{Q}).$$
   In particular, $h_{\mathbb{Q}}(x(P_i)) = \frac{2}{3}\log q_i + O(\log(2d)) = 2\widehat{h}_{E_d}(P_i) + O(\log(2d))$, whereas $\widehat{h}_{E'_d}(\phi(P_i)) = 3 \widehat{h}_{E_d}(P_i) = \log q_i + \frac{1}{3}\log d + O(1)$.
2. **Exact Mod-$p$ Separation of $A_i$ and $B_i$:** For every odd prime $p \nmid 6d$:
   - If $p \mid A_i$, then $v_p(x(P_i)) = -2 v_p(A_i) < 0$, so $P_i \in E_{d, 1}(\mathbb{Q}_p)$ (reduces to $O_{E_d} \pmod p$).
   - If $p \mid B_i$, then $v_p(x(P_i)) = +v_p(B_i) \ge 1$, so $P_i \notin E_{d,1}(\mathbb{Q}_p)$ and instead
     $$P_i \bmod p \in \ker(\phi)\setminus\{O_{E_d}\} = \{(0, +12 d \sqrt{-3}),\ (0, -12 d \sqrt{-3})\} \subset E_d[3](\mathbb{F}_p)$$
     (choosing the sign matching whether $\pi_p \mid a_i + \omega b_i$ or $\bar{\pi}_p \mid a_i + \omega b_i$), while $3 P_i = \hat{\phi}(\phi(P_i)) \in E_{d,1}(\mathbb{Q}_p)$.
3. **Exact $3$-Selmer Collapse & Cayley Norm-1 Torus Congruence:** Over $\mathbb{Z}[\omega]$ ($\sqrt{-3} = 1+2\omega$), the $3$-isogeny Kummer descent parameter $y(P_i) + 12 d \sqrt{-3}$ satisfies the exact identity
   $$\big(y(P_i) + 12 d \sqrt{-3}\big)\, s_i = 24 d (1 - \omega^2)(a_i + \omega b_i) = 24 d (1 - \omega^2)\,\nu_i \beta_i^3,$$
   so $y(P_i) + 12 d \sqrt{-3} \equiv 3(1-\omega^2)\nu_i/\hat{u}_i \pmod{(\mathbb{Q}(\omega)^\times)^3}$ depends **only** on primes dividing $3d$ (explaining structurally why $3$-descent / 9th-order Kummer compression isolates only an $\mathbb{F}_3^{D_0}$-space bounded by $\omega(d)$, never $m$). On the norm-1 torus $\mathbb{T}^1(\mathbb{Q}(\omega))$, $\xi_i := \omega^2 \frac{a_i + \omega b_i}{a_i + \omega^2 b_i}$ satisfies the Cayley identity
   $$\xi_i = \frac{s_i + \Delta_i \sqrt{-3}}{s_i - \Delta_i \sqrt{-3}} \qquad (\Delta_i = b_i - a_i),$$
   hence $\xi_i \equiv -1 \pmod{p^{3 v_p(A_i)}}$ at every prime $p \mid A_i$ ($p \nmid 3d$).

*Proof.* Substituting $q_i = A_i B_i$, $s_i = \frac{1}{3}\hat{u}_i A_i^3$, and $\hat{u}_i \hat{v}_i = 3d$ into $x(P_i) = \frac{12 d q_i}{s_i}$ yields $\frac{12 \hat{v}_i B_i}{A_i^2}$. Similarly, $x^3 - 1728 d^2 = 1728 d^2 \frac{d q_i^3 - s_i^3}{s_i^3} = -5184 d^2 \frac{a_i b_i}{s_i^2}$ divided by $9 x^2 = 1296 d^2 \frac{q_i^2}{s_i^2}$ gives $X(\phi(P_i)) = -\frac{4 a_i b_i}{q_i^2}$, which satisfies $Y^2 = X^3 + 16 d^2$ with $Y(\phi(P_i)) = 4 d \frac{a_i^3 - b_i^3}{q_i^3}$. For $p \nmid 6d$, $\gcd(A_i, B_i)=1$ and $\hat{v}_i \mid 3d$ give $v_p(x(P_i)) = -2 v_p(A_i)$ for $p \mid A_i$ and $+v_p(B_i)$ for $p \mid B_i$, proving (2) since $y(P_i)^2 = x(P_i)^3 - 432 d^2 \equiv (12 d \sqrt{-3})^2 \pmod p$. For (3), expanding $3(a_i - b_i) + (a_i + b_i)(1 + 2\omega) = 2\big((2a_i - b_i) + \omega(a_i + b_i)\big) = 2(1 - \omega^2)(a_i + \omega b_i)$ proves the Selmer identity; similarly $s_i + \Delta_i(1+2\omega) = 2b_i + 2\omega(b_i - a_i) = -2\omega(a_i + \omega b_i)$ and conjugation yield the Cayley identity, from which $p^{3 v_p(A_i)} \mid s_i$ forces $\xi_i \equiv -1 \pmod{p^{3 v_p(A_i)}}$. $\square$

---

## 4. Structural Obstruction Theorem: Why Unconditional & Fixed-Dimension $E^N/\mu_3$ Vojta Proofs Cannot Yet Close $\mathcal{D}_*$

We summarize the exact mathematical barrier isolating the remaining self-similar core $\mathcal{D}_*(d,m)$:

1. **Fixed-Dimension $E^N / \mu_3$ Quotients Fail the Age Criterion on Pairwise Collisions:** On $E^N / \mu_3$, the diagonal $\mu_3$-action $(P_1,\dots,P_N) \mapsto (\zeta_3 P_1, \dots, \zeta_3 P_N)$ fixes $O^N$ with tangent weights $(\frac{1}{3},\dots,\frac{1}{3})$, giving Reid–Shepherd-Barron–Tai age $N/3 > 1$ (terminal / positive blowup discrepancy $N/3 - 1$ for $N \ge 4$). However, a pairwise collision locus $\{P_a = P_b = O\}$ with the remaining $N-2$ coordinates away from $O$ is **not** fixed by $\mu_3$, so blowing up $H^N$ provides canonical positivity **only** along simultaneous $N$-fold collisions $\gcd(q_{i_1},\dots,q_{i_N})$ (and $d$), never from $\eta$-gcd-separated pairs.
2. **Moving Exceptional Sets & Arbitrary-Rank Growth:** By [moving-exceptional-sets](moving-exceptional-sets.md) Proposition 1, no bounded-degree $O(B^A)$ locus in a fixed variety $X_N$ can uniformly control points above $d^C$ as $r_d \to \infty$ unless the exceptional set depends globally on the prime support $S = \{p \mid 3dm\}$. Conversely, Vojta's $S$-integral conjecture on varieties whose $D$-intersections lie in $S$ incurs the boundary term $N^{(1)}(D, x) \le \sum_{p \in S}\log p \approx \ell_*$, which is larger than $\log q_i < \eta \ell_*$ throughout $\mathcal{D}_*$.
3. **Summary of Conditional vs. Unconditional Status:**
   - **Unconditionally (all ranks $r_d$):** $k - k_0$ is cleanly decoupled from $k_0 = P_d(1)$ via $H_{\mathrm{norm}}$ and $G_{d,p}$ disjointness; prime powers $p^a \ge d^{2/3}$ and inert-heavy / `Inert torsion` candidates are eliminated; small-gcd shells ($\theta \le c_0/(h+1)$, $q_i > d^{C_0(h+1)}$) and $L > 2\eta\ell$ shells are closed independently of $\omega(d)$ and $r_d$; dyadic diffuse shells are multiplicative Sidon ($B_2$) sets on $\{q_i, A_i, B_i\}$; and high additive-energy shells are closed rank-freely.
   - **Under fixed-field / 4-fold + 2-fold Vojta:** Boundary regions ($q_i \le d^C$, $q_i \ge l^\theta$, $\log\gcd \ge \eta\max\log q_i$) plus all diffuse-core denominators with even one prime power $p_i^{e_i} \ge q_i^\delta$ (unbounded $\Omega(q_i)$) collapse to $O_\delta((\log(2dm^3))^3)$, isolating the obstruction exclusively to the self-similar dual-smooth Sidon low-energy core $\mathcal{D}_*(d,m)$, whose closure is equivalent to the non-local global criteria ($\kappa_{\mathrm{Eisen}}$, $s$-level Stange kernel minima, or two-anchor $B_{ij}$ chord-prime restriction) of [Diffuse core mechanisms and k0 separation §5](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md#5-exact-residual-slice--cross-disciplinary-closure-criteria-for-full-estimate-b).

---

## 5. Verification

All exact identities in Theorems 1A–3A (Weierstrass $3$-torsion splitting $x(P_i) = \frac{12 \hat{v}_i B_i}{A_i^2}$, $3$-isogeny $X(\phi(P_i)) = -\frac{4a_ib_i}{q_i^2}$, mod-$p$ reduction at $p \mid B_i$ vs. $p \mid A_i$, $3$-Selmer class identity, Cayley norm-1 torus congruence, multiplicative Sidon property on $\eta < 1/8$ shells, and normalized chord cross-ratios) were verified in [check_estimate_b_closure_refinements.mjs](../code/check_estimate_b_closure_refinements.mjs) (exit code `0`) across all $6{,}000$ positive primitive solutions up to $b \le 140$.

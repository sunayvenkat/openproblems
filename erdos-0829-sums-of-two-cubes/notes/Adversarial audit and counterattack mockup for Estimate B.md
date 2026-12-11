# Adversarial Counterattack, Disproof Audit, and Pass/Fail Mockup (Estimate B)

This audit stress-tests every claim, constant, local $p$-adic calculation, and Vojta/birational deduction across our three recent Estimate B notes:
1. [Diffuse core mechanisms and k0 separation for Estimate B](Diffuse%20core%20mechanisms%20and%20k0%20separation%20for%20Estimate%20B.md)
2. [Residual diffuse core refinements and obstruction analysis for Estimate B](Residual%20diffuse%20core%20refinements%20and%20obstruction%20analysis%20for%20Estimate%20B.md)
3. [Resolution of the birational and Vojta boundary for Estimate B](Resolution%20of%20the%20birational%20and%20Vojta%20boundary%20for%20Estimate%20B.md)

---

## 1. Counterattack & Disproof Log (Defects Caught and Fixed)

| Target Claim | Counterattack / Disproof Test | Outcome | Patch Applied |
| :--- | :--- | :--- | :--- |
| **Note 1 Cor. 2B(3):** `3.1\eta` and `1.6\eta` at $C=10, d\ge 2$ | Check extremal small $d=2, q_i > 2^{10}=1024$: $\frac{1}{1/3 - 2/90} = \frac{45}{14} = 3.214 > 3.1$, and $\frac{\log(216)}{90\log 2} = 0.086 \implies \frac{1}{2/3 - 0.086} = 1.723 > 1.6$. | **FAILS** at $d=2, C=10$ | Tightened constants to **`3.3\eta`** and **`1.8\eta`** (verified $\forall d\ge 2, C\ge 10$). |
| **Note 2 Thm. 2A(2):** $\{A_i\},\{B_i\}$ Sidon via $[L_A, 2L_A]$ | Check $\max\log A_i / \min\log A_i$ over $\log q_i \in [L,2L]$ at $d=2, C=10$: ratio reaches $\approx 2.42 > 2$, breaking the implicit $[L_A, 2L_A]$ premise. | **PROOF FLAW** (result survives) | Replaced proof with direct bound $\gcd(A_i,A_k) \le \gcd(q_i,q_k) < e^{2\eta L}$ vs. $A_i > e^{0.3111 L}$, improving range to $\eta < 1/13$. |
| **Note 2 Thm. 1A:** Peeling step count to $\mathcal{D}_*$ | Could peeling $\mathcal{D}_{j+1} = \{q_i \in \mathcal{D}_j : q_i < l_j^\eta\}$ remove $O_\eta(1)$ points exponentially many times before stabilizing? | **GAP IN PROOF** | Proved $l_{j+1} \mid l_j$ forces $l_{j+1} \le l_j/2$ whenever $l_{j+1} \neq l_j$, capping steps at $\le \ell_0/\log 2 + 1$ and total peeled points at $O_\eta(\ell_0)$. |
| **Note 3 Cor. 1B(3):** Pairwise coloring proof ending in "$O_{\theta_0}(1)$ points" | For pairs $\log\gcd \ge \eta\max\log q$, only $(P_1,P_2)\times T^2 \subset Z_\eta$, **not** $T^4 \subset Z_\eta$; yields a curve $W_\eta \subsetneq E^2$ ($O_\eta(1)$ coloring), not $O(1)$ points. | **PROOF OVERCLAIM** | Replaced with explicit two-auxiliary-point elimination on $T \subset \{q \le Q\}$ giving $W_\eta \subsetneq E^2$ and $O_\eta(1)$ coloring. |
| **Note 3 Thm. 2A (Wall 2):** General $\Delta$ cancellation | Non-reduced $\Delta$ or non-transverse intersections do not cancel in $h_\Delta - N^{(1)}(\Delta)$. | **UNDERSPECIFIED** | Restricted explicitly to reduced normal-crossings $\Delta$ and transverse ($v_p=1$) non-shared intersections. |

---

## 2. Adversarial Audit Mockup: What Passes vs. What Fails Closure

```
+========================================================================================+
|                        ADVERSARIAL AUDIT MOCKUP FOR ESTIMATE B                         |
+========================================================================================+
|                                                                                        |
|  [PASSED AUDIT — UNCONDITIONAL & RANK-FREE (ALL r_d, w(d))]                           |
|   ├── k - k_0 Separation: H_norm(P) in log(dq^3) + [-log 12, +log 3], strict gap q>=4  |
|   ├── Kernel Disjointness: P_{>1} in union G_{d,p}, cleanly disjoint from k_0 = P_d(1) |
|   ├── 1/3 : 2/3 Rigidity: q_i = A_i B_i, uHat*vHat = 3d, exact cubic/Weierstrass split |
|   ├── Prime-Power Kill: P_d(p^a) = 0 identically for ALL p^a >= d^{2/3}                |
|   ├── Inert & Torsion Kill: inert part <= (108d)^{1/9} q^{1/3}; Inert torsion killed   |
|   ├── Eisenstein S-Unit Cube: 3*lam*beta^3 + conj = uHat*A^3 (no external primes!)      |
|   ├── Poly-loglog Support: w(dm) <= c_0 loglog(2dm^3) closed rank-freely via Evertse   |
|   ├── Welch Compression: Small-gcd shells theta <= c_0/(h+1) closed independently of w(d)|
|   ├── Sidon (B_2) Property: {q_i}, {A_i}, {B_i} have trivial E^x = 2D^2-D (eta < 1/13) |
|   └── 3-Torsion & Cayley Law: x(P) = 12*vHat*B/A^2, xi = -1 mod A^3, 3-Selmer collapse |
|                                                                                        |
|  [PASSED AUDIT — LOG-GENERAL-TYPE VOJTA ON (X~_4, Delta_X) (k=4, NO CONJ. 5!)]        |
|   ├── Small & Large Boundaries: q_i <= d^C and q_i >= m^theta -> O(1)                  |
|   ├── Squarefull Diffuse Kill: log(q_i^{sq}) >= theta_0 log(q_i) -> O_{theta_0}(1)     |
|   ├── Pairwise Proximity (Total N^{(1)}): log gcd(q_i,q_j) < eta max log q coloring    |
|   └── Renormalization Peeling: <= l_0/log 2 + 1 steps -> self-similar core D_*^{sf}    |
|                                                                                        |
|  [PASSED AUDIT — PAIR-GCD VOJTA + HEIGHT LEVELS]                                       |
|   └── Dominant Prime Power (Unbounded Omega): any p^e || q_i >= q_i^delta -> O((log)^3)|
|                                                                                        |
|  [STILL FAILS CLOSURE — SURVIVING OBSTRUCTION D_*^{sf}(d, m) & THREE-WALL NO-GO]       |
|   ├── Surviving Target: (1 - theta_0)-squarefree, dual q_i^delta-power-smooth,         |
|   │   Sidon (E^x = 2D^2-D), sub-exponential E_+, eta-gcd-separated self-similar core   |
|   ├── Disproved Unconditional Escape: All fixed-N birational/Vojta models on E^N/mu_3  |
|   │   hit Ueno kappa<=0 (Wall 1), squarefree cancellation (Wall 2), & RS invisibility  |
|   │   (Wall 3: sum log gcd <<_N l^{-1/2} h_A on q_f = prod p_{u, f(u)})                |
|   └── Required Non-Local Closure Bridge: \kappa_{Eisen} on 3*lam*beta^3+conj=uHat*A^3, |
|       bounded-s Stange kernel minima, or two-anchor B_{ij} chord-prime restriction     |
+========================================================================================+
```

---

## 3. Re-Verification After Patches

All three JavaScript verifiers (`check_diffuse_core_k0_separation.mjs`, `check_estimate_b_closure_refinements.mjs`, and the updated `check_birational_vojta_boundary.mjs`, including the exhaustive check of `T(v) >= min(v1, v2)` over all $28{,}561$ tuples in $\{0,\dots,12\}^4$) exit `0` after the patches above.

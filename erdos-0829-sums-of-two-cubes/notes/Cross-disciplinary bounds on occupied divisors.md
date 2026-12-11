# Cross-Disciplinary Bounds on Occupied Divisors \(D_d(m) = \#\{q \mid m : P_d(q) > 0\}\)

*Companion verifier:* [check_occupied_divisors_breakthroughs.mjs](../code/check_occupied_divisors_breakthroughs.mjs)

## Overview

Let \(d > 2\) be cube-free, let \(m \ge 1\) be a positive integer, and define the **occupied-divisor count**
\[
D_d(m) \;:=\; \#\{q \mid m : P_d(q) > 0\},
\]
where \(P_d(q)\) counts unordered positive primitive solutions \(a^3 + b^3 = d q^3\) with \(0 < a \le b\) and \(\gcd(a, b, q) = 1\) (equivalently \(\gcd(a, b) = 1\) since \(d\) is cube-free). Let \(l := \operatorname{lcm}\{q \mid m : P_d(q) > 0\}\), \(t := \log(2d)\), \(\ell := \log l \le \log m\), \(H := t + 3\ell\), and let \(r_d = \operatorname{rank} F_d(\mathbb{Q})\).

Existing Estimate B bounds in [Occupied denominators in growing rank](./Occupied%20denominators%20in%20growing%20rank.md) and [Estimate B mixed-scale closure, prime-support decoupling, and lattice-subgroup barriers](./Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md) operate exclusively within the height-lattice/subgroup axiom system `(F1)–(F5)+CM`, where they inevitably suffer exponential losses in the full rank \(r_d\), fail when \(\omega(d) \gg \log\log H\) (Barnes–Wall barrier), fail on large prime-power exponents \(m = p^E\) at growing rank, and remain blocked in the diffuse intermediate-gcd core even under 4-fold Vojta + GRH + BSD + ABC (Craig-lattice / inert-torsion barrier). Meanwhile, single-multiplier bounds in [Cubic residue matrix](./cubic-residue-matrix.md) and [Ninth-order ideal classes](./Ninth-order%20ideal%20classes%20and%20primitive%20sums%20of%20two%20cubes.md) lose linear factors \(\prod (1 + 2 v_p(m))\) across varying divisors \(q \mid m\), and [Products of denominators at one integer](./Products%20of%20denominators%20at%20one%20integer.md) needed both 4-fold Vojta and rational \(abc\) to compress prime exponents down to \(2^{\epsilon \omega(m_+)}\).

Here we synthesize **five distinct mathematical disciplines** invisible to `(F1)–(F5)`—algebraic number theory (9th-order Kummer descent), Banach \(\ell_1\)-polytope geometry with \(p\)-adic formal groups, additive combinatorics (rank-explicit PFR–BSG vs low-energy shells), spectral/bipartite \(\mathbb{F}_2\)-graph theory (Legendre reciprocity + neutral Thue–Mahler), and Shannon/binary-bit coding theory—to establish five new breakthrough theorems directly bounding \(D_d(m)\).

---

## 1. Algebraic Number Theory & Kummer Theory: 9th-Order Class-Group Compression and Cross-Determinant Shell Collapse

Partition the prime factors of \(m\) coprime to \(3d\) into four arithmetic types:
- \(\mathcal{I}(m) := \{p \mid m : p \nmid 3d,\; p \equiv 2 \pmod 3\}\) (inert primes),
- \(\mathcal{N}_d(m) := \{p \mid m : p \nmid 3d,\; p \equiv 1 \pmod 3,\; d \notin \mathbb{F}_p^{\times 3}\}\) (noncube split primes),
- \(\mathcal{P}_d(m) := \{p \mid m : p \nmid 3d,\; p \equiv 4, 7 \pmod 9,\; d \in \mathbb{F}_p^{\times 3}\}\) (\(4,7\bmod 9\) cube-for-\(d\) split primes),
- \(\mathcal{B}_d(m) := \{p \mid m : p \nmid 3d,\; p \equiv 1 \pmod 9,\; d \in \mathbb{F}_p^{\times 3}\}\) (\(1\bmod 9\) cube-for-\(d\) split primes).

Let \(K_d = \mathbb{Q}(\theta)\) (\(\theta^3 = d\)), \(\rho_9 = \operatorname{rk}_9 \mathrm{Cl}(K_d)\), \(w_d = \#\{p \mid d : p \equiv 1 \pmod 3\}\), \(h_d = \#\{p \mid d : p \equiv 1 \pmod 9\}\), and let \(e(d) = \dim_{\mathbb{F}_3}(V/D) \le \rho_3(K_d) - \omega(d) + 2\) be the pure-cubic Selmer quotient dimension from [Removing ramified prime classes](./Ramified%20primes%20in%20the%20pure%20cubic%20descent.md). For any positive primitive representation \((a, b, q)\) with \(q \mid m\), let \(w_p(P) \in \{0, 1, -1\} \subset \mathbb{F}_3\) denote the branch digit at \(p \mid q\) (\(p \nmid 3d\)), namely \(w_p = 0\) if \(p \mid a+b\) (automatic for \(p \in \mathcal{I}(m)\)) and \(-a/b \equiv \omega_p^{w_p} \pmod{p^{3v_p(q)}}\) otherwise.

### Theorem 1 (9th-Order Simultaneous Compression & Cross-Determinant Shell Collapse)

Let \(G_D\) and \(H_{\mathcal{P}_d}\) be the \(\mathbb{F}_3\)-cubic-character matrices on primes dividing \(3d\) for split \(p_j \mid d\) and \(p \in \mathcal{P}_d(m)\), respectively, as in [Ninth-order ideal classes](./Ninth-order%20ideal%20classes%20and%20primitive%20sums%20of%20two%20cubes.md), and set
\[
D_0 \;:=\; \min\bigl\{e(d),\, \rho_9(K_d) + 4 + t_d\bigr\} + \kappa, \qquad t_d \le w_d - h_d, \qquad \kappa := \operatorname{rank}\binom{G_D}{H_{\mathcal{P}_d}} - \operatorname{rank} G_D.
\]
1. **Simultaneous \(\mathbb{F}_3^{D_0}\)-branch locking across all \(q \mid m\):** Every positive primitive point \(P = (a : b : q)\) with \(q \mid m\) maps via \(U(P) = \frac{\theta q - a}{\theta q - b} \in V(d) \subset K_d^\times/K_d^{\times 3}\) into a single \(\mathbb{F}_3\)-subspace of dimension \(\le D_0\), **completely independent of \(h_d\) and of the Mordell–Weil rank \(r_d\)**, such that fixing the \(\mathbb{F}_3^{D_0}\)-coset determines \(w_p(P) \in \{0,1,-1\}\) at **every** prime \(p \in \mathcal{I}(m) \cup \mathcal{N}_d(m) \cup \mathcal{P}_d(m)\) dividing \(q\).
2. **Cubic Cross-Determinant Lemma:** For any two distinct occupied divisors \(q_i \neq q_j \mid m\) with witnesses \((a_i,b_i,q_i), (a_j,b_j,q_j)\), let \(G_{\mathrm{agree}}(i, j) := \prod_{p \mid \gcd(q_i, q_j),\, p\nmid 3d,\, w_p(P_i)=w_p(P_j)} p^{\min(v_p(q_i), v_p(q_j))}\). Then
   \[
   3\log G_{\mathrm{agree}}(i, j) \;<\; \log q_i + \log q_j + \frac{2}{3}\log d - \frac{1}{3}\log 2.
   \]
   In particular, factoring \(q_i = q_i^* q_{\mathcal{B},i}\) where \(q_{\mathcal{B},i}\) is supported on \(3d \cup \mathcal{B}_d(m)\) and \(q_i^*\) on \(\mathcal{I}(m)\cup\mathcal{N}_d(m)\cup\mathcal{P}_d(m)\), any two distinct divisors sharing their \(\mathbb{F}_3^{D_0}\)-coset and \((q_{\mathcal{B}}, \vec{b}_{\mathcal{B}})\)-data satisfy
   \[
   3\log\gcd(q_i^*, q_j^*) \;<\; \log q_i^* + \log q_j^* + \frac{2}{3}\log d + 2\log q_{\mathcal{B}} - \frac{1}{3}\log 2.
   \]
3. **Rank-free and \(\omega(m)\)-free concentrated-shell collapse:** For every \(\epsilon \in (0, 1/8)\), every narrow shell \(T \le \log q_i^* < (1+\epsilon)T\) with \(T \ge \frac{2}{\epsilon}\log(2d q_{\mathcal{B}}^3)\) and shell lcm \(\ell_{\mathrm{shell}}^* \le (\frac{3}{2} - 4\epsilon)T\) contains at most \(\frac{1}{\epsilon} = O_\epsilon(1)\) occupied divisors per \((\mathbb{F}_3^{D_0}, q_{\mathcal{B}}, \vec{b}_{\mathcal{B}})\)-class, **with no dependence on \(r_d\) or \(\omega(m)\)**. Moreover, inside the trivial dual-isogeny class \([f(P)] = [1]\), every \(p \in \mathcal{I}(m) \cup \mathcal{N}_d(m)\) dividing \(q_i\) is forced into \(a_i + b_i\), yielding \(\log q_{i,\,\mathcal{I}\cup\mathcal{N}_d} \le \frac{1}{3}\log q_i + \frac{1}{9}\log(4d)\).

*Proof.*
(1) Since \(d\) is cube-free, \(\gcd(a,b) = 1\), so \(\gcd(a,q) = \gcd(b,q) = 1\). At every prime \(p \mid q\) with \(p \nmid 3d\), both \(\theta q - a\) and \(\theta q - b\) are units at all primes of \(K_d\) lying above \(p\), so \(U(P) \in V(d)\) holds uniformly across all \(q \mid m\). At every \(p_j \mid d\) with \(p_j \equiv 1 \pmod 9\), even if \(p_j \mid q\), \(a^3 + b^3 = dq^3 \equiv 0 \pmod{p_j}\) and \(p_j \nmid ab\) force \((-a/b)^3 \equiv 1 \pmod{p_j}\), which is a cube mod \(p_j\), so the genus character vanishes: \(G_j(U(P)) = C_j(b/a) = 0\). Similarly, at \(p \in \mathcal{P}_d(m)\) dividing \(q\), \(p\) splits completely in \(K_d\); at \(\mathfrak{p} = (p, \theta - \theta_0)\), \(\theta q \equiv 0 \pmod{\mathfrak{p}}\) yields \(U(P) \equiv a/b \equiv -\omega_p^{w_p(P)} \pmod{\mathfrak{p}}\), and \(p \equiv 4, 7 \pmod 9\) makes \(c_p(\omega_p) \neq 0 \pmod 3\), reading \(w_p(P)\) linearly from the \((s_d + \kappa)\)-dimensional image. At \(p \in \mathcal{N}_d(m)\) dividing \(q\), the local equation \(c_p(d) w_p(P) = L_p(w, k)\) (valid even when \(p_j \mid d\) divide \(q\), as \(v_{p_j}(dq^3) \equiv v_{p_j}(d) \pmod 3\)) determines \(w_p(P)\) from \([f(P)]\).

(2) For each \(p^e \parallel G_{\mathrm{agree}}(i,j)\), \(w_p(P_i) = w_p(P_j)\) places \(-a_i/b_i\) and \(-a_j/b_j\) in the same Hensel-lifted cube root of \(1\) modulo \(p^{3e}\), so \(G_{\mathrm{agree}}(i,j)^3 \mid (a_i b_j - a_j b_i)\). Since \(q_i \neq q_j\), \(a_i b_j - a_j b_i \neq 0\) by coprimality. Positivity and \(a_r \le (d/2)^{1/3} q_r < b_r < d^{1/3} q_r\) give \(0 < |a_i b_j - a_j b_i| < 2^{-1/3} d^{2/3} q_i q_j\). Taking logarithms yields both bounds.

(3) Suppose \(M\) divisors \(q_1,\dots,q_M\) in one \((\mathbb{F}_3^{D_0}, q_{\mathcal{B}}, \vec{b}_{\mathcal{B}})\)-class lie in \(T \le \log q_i^* < (1+\epsilon)T\) with \(T \ge \frac{2}{\epsilon}\log(2d q_{\mathcal{B}}^3)\) and \(\ell_{\mathrm{shell}}^* \le (\frac{3}{2} - 4\epsilon)T\). By (2), every pair \(i \neq j\) satisfies \(\log\gcd(q_i^*, q_j^*) < (\frac{2}{3} + \epsilon)T\). Setting \(c_{p^e} = \sum_{i=1}^M \mathbf{1}_{p^e \mid q_i^*}\), Cauchy–Schwarz gives
\[
\frac{M^2 T^2}{\ell_{\mathrm{shell}}^*} \;\le\; \frac{(\sum \log q_i^*)^2}{\ell_{\mathrm{shell}}^*} \;\le\; \sum_{i=1}^M \log q_i^* + 2\sum_{i<j}\log\gcd(q_i^*, q_j^*) \;\le\; M(1+\epsilon)T + M(M-1)\left(\frac{2}{3}+\epsilon\right)T.
\]
Dividing by \(M T\) yields \(M\left(\frac{T}{\ell_{\mathrm{shell}}^*} - \frac{2}{3} - \epsilon\right) \le \frac{1}{3}\), and \(\ell_{\mathrm{shell}}^* \le (\frac{3}{2} - 4\epsilon)T\) gives \(\frac{T}{\ell_{\mathrm{shell}}^*} - \frac{2}{3} - \epsilon \ge \frac{7}{9}\epsilon\) for \(\epsilon < \frac{1}{8}\), so \(M \le \frac{1}{\epsilon}\). Finally, in class \([f(P)] = [1]\), \((w, k) = (0, 0)\) forces \(L_p(0,0) = 0\) and hence \(w_p = 0\) at all \(p \in \mathcal{I}(m) \cup \mathcal{N}_d(m)\), so \(q_{i,\,\mathcal{I}\cup\mathcal{N}_d}^3 \mid (a_i + b_i) \le 4^{1/3} d^{1/3} q_i\). \(\square\)

---

## 2. Banach Valuation Geometry & \(p\)-Adic Formal Groups: \(\ell_1\)-Simplex Packing and Exponential Exponent Lacunarity

Rewriting greatest common divisors in prime-valuation coordinates \(x^{(i)} = (v_p(q_i)\log p)_{p \mid m}\) via the tropical identity \(2\min(a,b) = a + b - |a - b|\) converts Theorem 1(2) into an \(\ell_1\)-metric packing bound in \(\mathbb{R}^{\omega(m)}_{\ge 0}\).

### Theorem 2 (\(\ell_1\)-Simplex Packing, Exponent Lacunarity, and \(p\)-Adic Formal-Logarithm Cyclicity)

1. **Exact \(\ell_1\)-packing separation:** On any subset of divisors \(q_i \mid m\) sharing a fixed branch class and \((q_{\mathcal{B}}, \vec{b}_{\mathcal{B}})\)-part, writing \(x^{(i)} = (v_p(q_i^*)\log p)\),
   \[
   \|x^{(i)} - x^{(j)}\|_1 \;=\; \log\!\left(\frac{\operatorname{lcm}(q_i^*, q_j^*)}{\gcd(q_i^*, q_j^*)}\right) \;>\; \frac{1}{3}\bigl(\log q_i^* + \log q_j^*\bigr) - \frac{4}{9}\log d - \frac{4}{3}\log q_{\mathcal{B}}.
   \]
2. **Rank-free arbitrary-exponent closure for bounded prime support:** Fix any cofactor \(q_0 \mid m\) and \(k \ge 1\) distinct primes \(p_1,\dots,p_k \nmid 3d q_0\), and set \(m_0 = q_0 \prod_{j=1}^k p_j^{E_j}\) with **arbitrary exponents \(E_j \ge 1\)**. Then **unconditionally and with zero dependence on the rank \(r_d\)**:
   \[
   \#\{q \mid m_0 : q_0 \mid q,\; P_d(q) > 0\} \;\le\; \tau_{\le (2d q_0^3)^3}(m_0/q_0) + C^k \log\!\left(2 + \frac{\log m_0}{\log(2d)}\right),
   \]
   where \(C^k\) tightens to \(3^{D_0}\cdot 9^k\) whenever \(p_1,\dots,p_k \notin \mathcal{B}_d(m_0)\), and the small-divisor term vanishes whenever every \(p_j > (2d q_0^3)^3\).
3. **Exponential single-prime exponent lacunarity & \(p\)-adic cyclicity:** For any fixed cofactor \(q_0 \mid m\) and prime \(p \nmid 3d q_0\), consecutive exponents \(e_1 < e_2\) in the same branch class satisfy \(e_2 > 2 e_1 - \frac{2}{3}\log_p(d q_0^3)\). Consequently, in arbitrary rank \(r_d\),
   \[
   \#\{e \ge 0 : P_d(q_0 p^e) > 0\} \;\le\; \frac{2}{3}\log_p(d q_0^3) + 3\log_2(2 + E) + 5 \qquad (p^E \parallel m),
   \]
   which closes \(D_d(p^E) \ll \log(2d) + \log\log(3 p^E)\) unconditionally in all ranks. Moreover, at every good prime \(p \ge 5, p \nmid 6d\), the \(p\)-adic formal group logarithm \(\log_{E_d, p} : E_{d,1}(\mathbb{Q}_p) \xrightarrow{\sim} (p\mathbb{Z}_p, +)\) is an isometric group isomorphism satisfying \(v_p(\log_{E_d,p}(P)) = v_p(q(P))\), making every valuation quotient \(\Gamma_p / (\Gamma_p \cap K_{p^{e_0 + a}}) \cong \mathbb{Z}/p^a\mathbb{Z}\) cyclic.

*Proof.*
(1) Substituting \(3\sum_p \min(x^{(i)}_p, x^{(j)}_p) = \frac{3}{2}(\|x^{(i)}\|_1 + \|x^{(j)}\|_1 - \|x^{(i)} - x^{(j)}\|_1)\) into Theorem 1(2) and multiplying by \(2/3\) gives the \(\ell_1\)-separation inequality.

(2) Fix one of the \(3^k\) branch tuples on \(\{p_1,\dots,p_k\}\) (or one \(\mathbb{F}_3^{D_0}\)-coset when \(p_j \notin \mathcal{B}_d(m_0)\)). In any dyadic shell \(T \le \|x^{(i)}\|_1 < 2T\) with \(T \ge 3\log(2d q_0^3)\), (1) gives \(\|x^{(i)} - x^{(j)}\|_1 > \frac{2}{3}T - \frac{4}{9}\log d - \frac{4}{3}\log q_0 \ge \frac{14}{27}T > \frac{1}{2}T\). Thus the open \(\ell_1\)-balls \(B_{\ell_1}(x^{(i)}, \frac{1}{4}T) \subset \mathbb{R}^k\) are pairwise disjoint inside \(B_{\ell_1}(0, \frac{9}{4}T)\). Since \(\operatorname{Vol}_{\mathbb{R}^k}(B_{\ell_1}(z, R)) = \frac{(2R)^k}{k!}\), comparing volumes yields at most \((9/4 / (1/4))^k = 9^k\) points per shell per branch. There are \(O(\log(2 + \frac{\log m_0}{\log(2d)}))\) shells above \(3\log(2d q_0^3)\); divisors below \(3\log(2d q_0^3)\) contribute at most \(\tau_{\le (2d q_0^3)^3}(m_0/q_0)\).

(3) At \(k = 1\), the inequality \(3 e_1 < e_1 + e_2 + \frac{2}{3}\log_p(d q_0^3)\) inside each of the at most 3 branches at \(p\) gives \(e_2 - B > 2(e_1 - B)\) for \(B := \frac{2}{3}\log_p(d q_0^3)\). At most \(\lfloor B + 1 \rfloor + 1\) integers \(e \ge 0\) satisfy \(e \le B + 1\); above \(B + 1\), each branch contains at most \(1 + \lfloor\log_2(2 + E)\rfloor\) exponents. For the \(p\)-adic logarithm statement, \(E_d\) has good reduction at \(p \ge 5, p \nmid 6d\), and on the formal parameter \(t = -x/y\) we have \(v_p(t(P)) = v_p(q(P)) \ge 1\); the formal logarithm \(\log_{E_d,p}(t) = t + \sum_{n \ge 2} c_n t^n\) satisfies \(v_p(c_n) \ge -\lfloor\log_p n\rfloor\) so \(v_p(c_n t^n) > v_p(t)\) for all \(n \ge 2\), giving an isometry onto a discrete subgroup of \((p\mathbb{Z}_p, +)\), hence cyclic quotients. \(\square\)

---

## 3. Additive Combinatorics & Harmonic Analysis: Explicit Rank-Uniform PFR–BSG vs Low-Energy Shell Dichotomy

In [Additive structure and the common denominator](./additive-structure.md), Balog–Szemerédi–Gowers and PFR gave \(|A| \le L \exp(C\log^2(2J))\) in arbitrary rank and a fixed-rank low-energy bound \(\ll_s L_+^{s(s+2)/(4(s+1))} J^{-(s+2)/(2(s+1))}\) with an implicit \(s\)-dependent constant. Using uniform minimum height spacing \(\sqrt{c_{\min}}\) and explicit second-moment ball covering from [Direct lcm bounds and prime reuse across directions](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md) makes the low-energy bound completely explicit in the spanned rank \(s \le r_d\).

### Theorem 3 (Explicit Rank-Uniform Additive-Energy Dichotomy for \(D_d(m)\))

Choose one positive primitive witness \(P_i \in F_d(\mathbb{Q})\) for each occupied divisor \(q_i \mid m\) (\(1 \le i \le D = D_d(m)\)), let \(A = \{P_1,\dots,P_D\}\) span an affine flat of dimension \(s \le r_d\), write \(E(A) = \#\{(P_1,P_2,P_3,P_4) \in A^4 : P_1 + P_2 = P_3 + P_4\} = D^3 / J\) (\(1 \le J \le D\)), and put \(L := 1 + \frac{\log m}{\log(2d)}\), \(L_+ := 1 + \frac{\log m_+}{\log(2d)}\). There is an absolute constant \(C > 0\) such that
\[
D_d(m) \;\le\; \min\!\left\{ L \exp\!\bigl(C\log^2(2J)\bigr),\;\; C^{s+1} L_+^{\frac{s(s+2)}{4(s+1)}} J^{-\frac{s+2}{2(s+1)}} \right\}.
\]
In particular:
1. Whenever \(J \le \exp(c\sqrt{\log L})\) (high elliptic energy), \(D_d(m) \le L^{1+o(1)}\) unconditionally in **all** ranks \(r_d\).
2. Whenever \(E(A) \le D^{3 - \beta}\) for any fixed \(\beta > \frac{1}{4}\) (low-to-moderate energy), the second branch yields
   \[
   D_d(m) \;\le\; C^{s+1} L_+^{\frac{s(s+2)}{4(s+1) + 2\beta(s+2)}} \;\le\; C^{s+1} L_+^{\frac{s+1}{4 + 2\beta}}.
   \]
   To compare exponents, put \(B=4+2\beta\) and \(d_s=4(s+1)+2\beta(s+2)\). The differences \(B s(s+2)-s d_s=4s\) and \((s+1)d_s-B s(s+2)=4+2\beta(s+2)\) are positive. Thus the exact exponent lies strictly between \(s/B\) and \((s+1)/B\). For \(\beta>1/4\) the upper endpoint is below \(2(s+1)/9<2s/9+1/3\). At Sidon energy \(E(A)\ll D^2\), we have \(J\gg D\), so the same calculation gives the \(\beta=1\) exponent \(s/6+s/(9s+12)\), with the energy constant absorbed into the prefactor. This gives \(2/5\) at \(s=2\).

*Proof.* The first branch is eq. (4) of [Additive structure and the common denominator](./additive-structure.md). For the second branch at \(s \ge 1\) (noting \(s = 0\) gives \(D_d(m) \le 3\)), normalize \(\|P\| = \sqrt{H(P)/t}\); by Hindry–Silverman, non-torsion differences satisfy \(\|P - Q\| \ge \sqrt{c_{\min}}\) for an absolute \(c_{\min} > 0\). Let \(T\) be the median of \(\{\|P\| : P \in A\}\).
- The lower half \(A_\le\) (\(|A_\le| \ge D/2\)) has sumset \(A_\le + A_\le\) contained in a ball of radius \(2T\) inside an \(s\)-dimensional flat at spacing \(\sqrt{c_{\min}}\), hence \(|A_\le + A_\le| \le (1 + 4T/\sqrt{c_{\min}})^s \le C_1^s (1+T)^s\). Cauchy–Schwarz gives \((D/2)^4 / |A_\le + A_\le| \le E(A) = D^3 / J\), so \(D J \le 16 C_1^s (1+T)^s\).
- If \(T \le C_0 L_+^{1/4}\), this immediately gives \(D \le C_2^s L_+^{s/4} J^{-1} \le C_2^s L_+^{\frac{s(s+2)}{4(s+1)}} J^{-\frac{s+2}{2(s+1)}}\).
- If \(T > C_0 L_+^{1/4}\), every dyadic shell \(U \le \|P\| < 2U\) (\(U = 2^i T \ge C_0 L_+^{1/4}\)) satisfies \(t U^2 \ge 8\sqrt{(2t + c_0)\ell_+}\) for an absolute \(C_0\). Applying the split-prime Cauchy–Schwarz ball bound of [Direct lcm bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md) Theorem 3(b) with \(\theta = \frac{U^2}{32 L_+}\) inside the \(s\)-dimensional affine flat gives at most \((C/\sqrt{\theta})^s \le C_3^s (L_+^{1/2}/U)^s\) balls and at most \(11 L_+ / U^2\) points per ball. Summing \(\sum_{i \ge 0} C_4^{s+1} L_+^{(s+2)/2} (2^i T)^{-s-2}\) gives \(D \le 2 C_4^{s+1} L_+^{(s+2)/2} T^{-s-2}\). Eliminating \(T \ge \frac{1}{2}(D J / (16 C_1^s))^{1/s}\) yields \(D^{(2s+2)/s} \le C_5^{s+1} L_+^{(s+2)/2} J^{-(s+2)/s}\); raising to \(\frac{s}{2(s+1)}\) gives the stated bound. Substituting \(J \ge D^\beta\) proves (2). \(\square\)

---

## 4. Spectral Graph Theory & Binary Cubic Forms: 9th-Order Neutral Thue–Mahler and the \(\mathbb{F}_2\)-Legendre Bipartite System

Combine [Neutral prime divisors](./neutral-thue-mahler.md) with Theorem 1's 9th-order Kummer space \(\operatorname{im}(f) \subset \mathbb{Q}(\omega)^\times/\mathbb{Q}(\omega)^{\times 3}\) of dimension \(s_d \le \min\{e(d),\, \rho_9(K_d) + 4 + w_d - h_d\}\) and the quadratic Legendre matrix between neutral and nonneutral prime factors.

### Theorem 4 (9th-Order Neutral Thue–Mahler & \(\mathbb{F}_2\)-Legendre Subspace Restriction)

For each realized dual-isogeny class \(h = (w, k) \in \operatorname{im}(f)\) (at most \(3^{s_d}\) classes), let \(S_0(h) \subset \{p \mid 3dm : p \mid s_i \text{ allowed by } L_p(h)=0\}\) and \(S_1(h) \subset \{p \mid 3dm : p \mid Q_i \text{ allowed by } M(d)\}\) be the allowed neutral and norm-side prime supports of [Neutral prime divisors](./neutral-thue-mahler.md). For every occupied divisor \(q_i \mid m\) with witness \((a_i, b_i, q_i)\), factor \(s_i = a_i + b_i = 3^{\alpha_i} d_{s,i} u_i^3\) and \(Q_i = a_i^2 - a_i b_i + b_i^2 = 3^{\beta_i} d_{Q,i} v_i^3\) with \(d_{Q,i} = \prod_{p \mid Q_i,\, p\neq 3} p^{v_p(Q_i)\bmod 3}\) and \(v_i = \prod_{p \mid Q_i,\, p\neq 3} p^{\lfloor v_p(Q_i)/3\rfloor} \mid m\). Let \(T_i^{\mathrm{odd}} = \{r \mid v_i : v_r(v_i) \equiv 1 \pmod 2\}\) and \(S_i = \{p \mid u_i : p \nmid 6d\}\). Then:
1. Across **all** divisors \(q_i \mid m\) simultaneously,
   \[
   D_d(m) \;\le\; \sum_{h \in \operatorname{im}(f)} C^{1 + \min(|S_0(h)|,\, |S_1(h)|)} \;\le\; 3^{s_d} \max_{h \in \operatorname{im}(f)} C^{1 + \min(|S_0(h)|,\, |S_1(h)|)},
   \]
   replacing the \(3^{\nu(d)}\) prefactor by \(3^{s_d}\) independently of \(h_d\), \(r_d\), and all primes/exponents on the opposite factor.
2. **\(\mathbb{F}_2\)-Legendre bipartite constraint:** For every odd prime \(p \in S_i\),
   \[
   \prod_{r \in T_i^{\mathrm{odd}}} \left(\frac{r}{p}\right) \;=\; \left(\frac{3^{\beta_i + 1} d_{Q,i}}{p}\right).
   \]
   Equivalently, in the \(\mathbb{F}_2\)-Legendre matrix \(A_{p, r} = \mathbf{1}_{(r/p) = -1}\) over primes dividing \(dm\), each realized pair \((S_i, T_i^{\mathrm{odd}})\) places the square-free vector \(y^{(i)} = \mathbf{1}_{T_i^{\mathrm{odd}}}\) inside an affine subspace of codimension \(\operatorname{rank}_{\mathbb{F}_2}(A_{S_i})\), while fixing \(y^{(i)}\) prunes the admissible neutral support \(S_0(h)\) down to \(S_0(h) \cap \{p : (A y^{(i)})_p = \beta_{h, p}\}\).

*Proof.*
(1) By Theorem 1(1), all points \((a_i, b_i, q_i)\) across all \(q_i \mid m\) map into the \(3^{s_d}\) classes of \(\operatorname{im}(f)\). Within each class \(h\), [Neutral prime divisors](./neutral-thue-mahler.md) bounds the total number of primitive positive pairs across all \(q \mid m\) by \(C^{1 + \min(|S_0(h)|, |S_1(h)|)}\). Summing over \(h \in \operatorname{im}(f)\) gives (1).

(2) For any \(p \in S_i\) (\(p \mid u_i, p \nmid 6d\)), \(p \mid (a_i + b_i)\) implies \(a_i \equiv -b_i \pmod p\) with \(p \nmid a_i b_i Q_i\), so
\[
Q_i = a_i^2 - a_i b_i + b_i^2 \equiv 3 b_i^2 \pmod p \implies \left(\frac{3 Q_i}{p}\right) = +1.
\]
Since \(3 Q_i = 3^{\beta_i + 1} d_{Q,i} v_i^3\), factoring out squares leaves \(\bigl(\frac{3^{\beta_i+1} d_{Q,i} \prod_{r \in T_i^{\mathrm{odd}}} r}{p}\bigr) = +1\), which is the stated \(\mathbb{F}_2\)-linear equation. \(\square\)

---

## 5. Information Theory & Binary-Bit Coding: Unconditional Entropy Compression and Eliminating \(abc\) from 4-Fold Vojta

Finally, coding-theoretic tools sharpen both unconditional divisor counting and the conditional 4-fold Vojta estimate of [Products of denominators at one integer](./Products%20of%20denominators%20at%20one%20integer.md).

### Theorem 5 (Shannon Entropy Compression, Dyadic-Bucket Uniqueness, and 4-Fold Vojta Without \(abc\))

1. **Unconditional rank-free Shannon compression:** Let \(Q \sim \mathrm{Unif}(\{q_1,\dots,q_D\})\) over all occupied divisors \(q_i \mid m\), let \(f_{p,e} := \Pr(p^e \mid Q)\), and let \(h_2(x) = -x\log_2 x - (1-x)\log_2(1-x)\). Then completely independently of \(r_d\):
   \[
   \log_2 D_d(m) \;\le\; \sum_{p^e \mid l} h_2(f_{p,e}).
   \]
2. **Unconditional dyadic-bucket uniqueness:** Let \(\mathcal{G} = \{1, 2, 3\} \cup \{j 2^i : i \ge 0,\; j \in \{4, 5, 6, 7\}\}\). Map each \(q_i^*\) (from Theorem 1) to its rounded valuation tuple \(\tilde{q}_i^* = \prod_{p \mid q_i^*} p^{\max\{a \in \mathcal{G} : a \le v_p(q_i^*)\}}\). Above \(q_i^* > (2d q_{\mathcal{B}}^3)^2\), **at most one occupied divisor per \((\mathbb{F}_3^{D_0}, q_{\mathcal{B}}, \vec{b}_{\mathcal{B}})\)-class can share any rounded tuple \(\tilde{q}_i^*\)**.
3. **Conditional 4-fold Vojta bound without \(abc\):** Assume ordinary Vojta with empty boundary on the pair-proximity fourfold \(X_2\) of [Pair proximity and division](./pair-proximity-and-division.md). Put
   \[
   s(m_+) \;:=\; \sum_{\substack{p^e \parallel m \\ p \equiv 1 \pmod 3}} (1 + \lfloor\log_2 e\rfloor) \;\ll\; \frac{\log(2 m_+)}{\log\log(3 m_+)}.
   \]
   Then for every \(\epsilon > 0\), **with no \(abc\) assumption**, uniformly in \(d, m\):
   \[
   D_d(m) \;\ll_\epsilon\; 2^{\epsilon\, s(m_+)},
   \]
   and the same bound holds for \(R(dm^3)\). In particular, \(s(m_+) = O(\log\log(3n))\) implies \(D_d(m) \ll_\delta (\log(3n))^\delta\) for every \(\delta > 0\) from 4-fold Vojta alone.

*Proof.*
(1) Identifying \(Q\) with the indicator vector \((\mathbf{1}_{p^e \mid Q})_{p^e \mid l} \in \{0,1\}^{\Omega(l)}\), subadditivity of Shannon entropy gives \(\log_2 D = H(Q) \le \sum_{p^e \mid l} H(\mathbf{1}_{p^e \mid Q}) = \sum_{p^e \mid l} h_2(f_{p,e})\).

(2) Because consecutive elements of \(\mathcal{G}\) satisfy \(g_{r+1} - 1 \le \frac{5}{4} g_r\), any two divisors \(q_i^* \neq q_j^*\) with the same \(\tilde{q}_i^* = \tilde{q}_j^* = \tilde{q}\) satisfy \(\log\tilde{q} \le \log\gcd(q_i^*, q_j^*)\) while \(\log q_i^*, \log q_j^* \le \frac{5}{4}\log\tilde{q}\). If both lie in the same \((\mathbb{F}_3^{D_0}, q_{\mathcal{B}}, \vec{b}_{\mathcal{B}})\)-class with \(q_i^*, q_j^* > (2d q_{\mathcal{B}}^3)^2\), Theorem 1(2) requires
\[
\log\tilde{q} \;\le\; \log\gcd(q_i^*, q_j^*) \;<\; \frac{1}{3}\left(\frac{5}{4} + \frac{5}{4}\right)\log\tilde{q} + \frac{2}{9}\log d + \frac{2}{3}\log q_{\mathcal{B}} \;=\; \frac{5}{6}\log\tilde{q} + \frac{2}{9}\log d + \frac{2}{3}\log q_{\mathcal{B}},
\]
forcing \(\log\tilde{q} < \frac{4}{3}\log d + 4\log q_{\mathcal{B}}\) and hence \(\log\min(q_i^*, q_j^*) \le \frac{5}{4}\log\tilde{q} < \frac{5}{3}\log d + 5\log q_{\mathcal{B}} < 2\log(2d q_{\mathcal{B}}^3)\), a contradiction.

(3) Fix \(\epsilon > 0\), set \(k = \lceil 1/\epsilon \rceil\), and apply [Pair proximity and division](./pair-proximity-and-division.md) at threshold \(\eta = \frac{1}{8k}\) (leaving \(O_\epsilon(1)\) points below \(q \le (2d)^K\) and coloring the remainder with \(C_\eta = O_\epsilon(1)\) colors). In one color, suppose two distinct \(k\)-element subsets \(A \neq B\) of occupied divisors \(q_1,\dots,q_M\) have identical binary-bit XOR sums \(\bigoplus_{q \in A} b_{p,j}(q) = \bigoplus_{q \in B} b_{p,j}(q)\) in \(\mathbb{F}_2^{s(m_+)}\), where \(v_p(q_+) = \sum_{j \ge 0} b_{p,j}(q) 2^j\) (\(p \equiv 1 \pmod 3\)). Cancel \(A \cap B\) and let \(q_* \in A \triangle B\) be maximal. For each prime \(p \mid (q_*)_+\), let \(2^{j_*(p)}\) be the highest bit of \(v_p(q_*)\), so \(2^{j_*(p)} > \frac{1}{2} v_p(q_*)\). Because \(\bigoplus_{q \in A \triangle B} b_{p, j_*(p)}(q) = 0\), at least one \(q' \in (A \triangle B) \setminus \{q_*\}\) has \(b_{p, j_*(p)}(q') = 1\), forcing \(v_p(q') \ge 2^{j_*(p)} > \frac{1}{2} v_p(q_*)\). Summing over all \(p \mid (q_*)_+\) and using \(\log(q_*)_+ \ge \frac{1}{2}(\frac{1}{3}\log d + \log q_*)\) for \(q_* > (2d)^K\) gives
\[
\sum_{q' \in (A \triangle B) \setminus \{q_*\}} \log\gcd(q_*, q') \;>\; \frac{1}{2}\log(q_*)_+ \;\ge\; \frac{1}{4}\left(\frac{1}{3}\log d + \log q_*\right).
\]
As \(|(A \triangle B)\setminus\{q_*\}| \le 2k - 1 < 2k\), some \(q'\) satisfies \(\frac{1}{3}\log d + \log\gcd(q_*, q') > \frac{1}{8k}(\frac{1}{3}\log d + \log q_*)\), contradicting the coloring. Hence all \(\binom{M}{k}\) XOR vectors are distinct in \(\mathbb{F}_2^{s(m_+)}\), so \(\binom{M}{k} \le 2^{s(m_+)}\) and \(M \le k\, 2^{s(m_+)/k}\). Summing over \(C_\eta\) colors yields \(D_d(m) \ll_\epsilon 2^{\epsilon s(m_+)}\), and the exact same binary-bit uniqueness applied per point (noting [Direct lcm bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md) and [Products of denominators](./Products%20of%20denominators%20at%20one%20integer.md)) holds for \(R(dm^3)\). \(\square\)

---

## 6. Computational Verification Summary

The Node.js `BigInt` verifier [check_occupied_divisors_breakthroughs.mjs](../code/check_occupied_divisors_breakthroughs.mjs) verifies:
- Exact Theorem 1 Cross-Determinant Lemma and neutral inert bound on all distinct occupied denominators generated in \(|i|, |j| \le 4\) on \(F_{1729}\) (`13` factored denominators, max cross-ratio `0.2788`), \(F_{37}\) (`11` factored, max cross-ratio `0.4813`), \(F_{19}\) (`11` factored, max cross-ratio `0.3121`), and positive multiples up to \(16P\) on \(F_7\).
- Exact Theorem 2 \(\ell_1\)-metric separation on all `78 + 55 + 55 = 188` denominator pairs and exact \(p\)-adic formal-group cyclicity at \(p = 5\) across all three rank-2 twists.
- Both bounds on the Theorem 3 exponent and its improvement over \(2s/9+1/3\), by exact cross multiplication for \(1\le s\le200\) and \(\beta\in\{13/50,1/2,1\}\), including the rank-two Sidon value \(2/5\).
- Theorem 4 quadratic Legendre bipartite identity \(\prod_{r \in T_i^{\mathrm{odd}}} (r/p) = (3^{\beta_i + 1} d_{Q,i}/p)\) across all `23 + 16 + 13 = 52` odd-prime neutral incidences on \(F_{1729}, F_{37}, F_{19}\).
- Theorem 5 Shannon entropy compression, dyadic-bucket max ratio `1.2495 <= 1.25` (`(2/3)*ratio = 0.8330 < 1`), and explicit highest-bit XOR-parity forcing.

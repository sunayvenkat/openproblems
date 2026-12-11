# Cross-disciplinary LCM bounds and prime reuse across independent directions

*Rigorous multi-discipline breakthroughs extending [Direct LCM Bounds and Prime Reuse Across Directions](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md), verified with exact arithmetic in [check_prime_reuse_lcm_breakthroughs.mjs](../code/check_prime_reuse_lcm_breakthroughs.mjs).*

Let \(d \ge 1\) be cube-free and let \(P_1,\dots,P_k \in F_d(\mathbb Q)\) be primitive positive points (\(a_r^3 + b_r^3 = d q_r^3\) with \(0 < a_r \le b_r\), \(\gcd(a_r, b_r, q_r) = 1\), hence \(\gcd(a_r,b_r) = 1\) automatically) having **$k\) distinct canonical heights** \(H(P_1) < \dots < H(P_k)\), where \(H(P) := 3\widehat h_{\mathrm{Silv}}(P) = \widehat h_{E'_d}(\phi P)\) and \(\|z(P)\| = \sqrt{H(P)}\). Put
\[
l := \operatorname{lcm}(q_1,\dots,q_k), \qquad t := \log(2d), \qquad \ell := \log l, \qquad H := \log(2 d l^3) = t + 3\ell,
\]
and let \(\Gamma := \langle P_1,\dots,P_k\rangle_{\mathrm{sat}}/\mathrm{tors}\) have rank \(s \le r_d\), with \(s_{\mathrm{aff}} := \dim \operatorname{span}_{\mathbb R}(z(P_i) - z(P_1)) \le s\). Recall from [Direct LCM Bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md) that the unrestricted bound \(\log(2d l^3) \gg k^\delta\) is equivalent to Estimate A at \(q = 1\) plus full Erdős 829 and remains obstructed inside abstract `(F1)–(F5)+CM` and 4-fold Vojta models by Barnes–Wall (`BW_{2^m}`) and Craig-lattice barriers.

To push past `(F1)–(F5)` and master **prime reuse across independent directions**, we synthesize **five distinct mathematical disciplines**: homogeneous projective Bombieri–Pila interpolation with 9th-order Kummer cohomology; spectral frame geometry (Welch's trace inequality) in dyadic prime-power space; Minkowski's Second Theorem combined with the \(\mathcal O\)-module CM structure of \(E'_d(\mathbb F_p)\); affine-flat additive combinatorics (PFR–BSG and split-ball covering); and Shannon incidence entropy paired with fixed-field ordinary Vojta extremal hypergraph theory.

---

## 1. Algebraic Geometry & Kummer Cohomology: Homogeneous Cubic Bombieri–Pila Collapse

In [Cross-disciplinary bounds on occupied divisors](./Cross-disciplinary%20bounds%20on%20occupied%20divisors.md), the \(2\times 2\) cross-determinant \(a_i b_j - a_j b_i\) only reached threshold \(3/2\) across a single narrow shell and still required \(C^k\) factors when extending a common divisor \(q_0 \mid q\) by \(k\) variable primes \(p_1,\dots,p_k\). Working homogeneously in degree \(b\) on \(\mathbb P^2\) modulo \(x^3 + y^3 - d z^3\) increases the \(p\)-adic determinant divisibility exponent by \(3/2\) per point while keeping Hadamard growth at \(3b^2\), eliminating all dependence on \(\omega(q_i / G^*)\) and on the Mordell–Weil rank \(r_d\).

### Theorem 1 (Homogeneous Bombieri–Pila Prime-Reuse Inequality & Infinite-Support Collapse)

1. **(Universal Homogeneous Determinant Reuse Bound)** For any integer \(b \ge 1\) and any \(3b\) primitive positive distinct-height points \(P_1,\dots,P_{3b}\) whose evaluation determinant \(\Delta_b = \det(a_r^i b_r^j q_r^{b-i-j})\) in \(V_b = H^0(\mathbb P^2, \mathcal O(b))/(x^3+y^3-d z^3)\) (`0 \le i \le 2,\, i+j \le b`) is nonzero,
   \[
   \sum_{p^e \mid l,\, p \nmid 3d} (\log p) \sum_{c \in \mathbb F_3} \frac{m_{p^e, c}(m_{p^e, c} - 1)}{2} \;\le\; 3b \sum_{r=1}^{3b} \log q_r + \frac{b(b+1)}{2}\log d + \frac{3b}{2}\log(3b),
   \]
   where \(m_{p^e, c}\) counts the points among \(P_1,\dots,P_{3b}\) with \(p^e \mid q_r\) and ternary branch digit \(w_p(P_r) = c\) (forcing \(c = 0\) automatically whenever \(p \equiv 2 \pmod 3\)).
2. **(Infinite-Support Common-Reuse Collapse)** Fix any divisor \(G^* \mid l\) with \(\gcd(G^*, 3d) = 1\) and any \(\eta > 0\). Let \(D_0 \le \min\{e(d),\, \rho_9(K_d) + 4 + w_d - h_d\} + \kappa\) be the 9th-order Kummer locking dimension from [Cross-disciplinary bounds on occupied divisors](./Cross-disciplinary%20bounds%20on%20occupied%20divisors.md). Inside each \(\mathbb F_3^{D_0}\)-coset when \(G^*\) is supported on \(\mathcal I(l) \cup \mathcal N_d(l) \cup \mathcal P_d(l)\) (or in general across at most \(3^{\omega(G^*)}\) branch classes of \(G^*\)), every collection \(\mathcal U\) of distinct-height positive points satisfying \(G^* \mid q_i\) and
   \[
   \log G^* \;\ge\; \Bigl(\frac{2}{3} + \eta\Bigr)\max_{P_i \in \mathcal U} \log q_i + \frac{1}{9}\log d + \eta\log(2d)
   \]
   lies on a single algebraic curve of degree \(b := \lfloor \frac{1}{3\eta} \rfloor + 1\) not containing \(F_d\) once \(H \ge C_\eta\), and therefore satisfies
   \[
   |\mathcal U| \;\le\; C_\eta \qquad \Bigl(\le 3b \le \frac{1}{\eta} + 3 \text{ once } N_{\min} \ge (3b)^{9b/2}\Bigr),
   \]
   **completely independent of the Mordell–Weil rank \(r_d\), independent of the number of directions spanned by \(\mathcal U\), and with zero dependence on \(\omega(q_i / G^*)\)**.

*Proof.*
**(1)** In \(V_b = H^0(\mathbb P^2, \mathcal O(b))/(x^3+y^3-d z^3)\), the standard basis \(B_1 = \{x^i y^j z^{b-i-j} : 0 \le i \le 2,\, i+j \le b\}\) has size \((b+1)+b+(b-1) = 3b\) and \((x,y)\)-degree sum \(\sum_{i,j}(i+j) = 0\cdot 1 + 1\cdot 2 + \sum_{r=2}^b 3r = \frac{3}{2}b(b+1)-1\). Since \(0 < a_r \le b_r \le d^{1/3} q_r\), Hadamard's inequality gives
\[
|\Delta_b| \;\le\; (3b)^{3b/2} d^{\frac{b(b+1)}{2}-\frac{1}{3}} \prod_{r=1}^{3b} q_r^b.
\]
Now fix any prime \(p \nmid 3d\) and ternary branch \(c \in \mathbb F_3\). Over \(\mathbb Z_p\), Hensel's lemma gives a \(p\)-adic integer root \(\lambda_p \in \mathbb Z_p^\times\) of \(\lambda_p^3 + 1 = 0\) corresponding to branch \(c\) (`\lambda_p = -1` automatically if \(p \equiv 2 \pmod 3\), where \(c = 0\) is the sole branch), so every point \(P_r\) with \(p^{e_r} \parallel q_r\) and \(w_p(P_r) = c\) satisfies \(u_r := a_r - \lambda_p b_r \in p^{3 e_r}\mathbb Z_p\) and \(q_r \in p^{e_r}\mathbb Z_p\). Substituting \(u = x - \lambda_p y\) gives \(x^3 + y^3 - d z^3 = u(u^2 + 3\lambda_p u y + 3\lambda_p^2 y^2) - d z^3\), and because \(d \in \mathbb Z_p^\times\), reducing \(z^3\) expresses \(B_1\) and the triangular basis \(B_2 = \{u^i y^{b-i-k} z^k : 0 \le k \le 2,\, 0 \le i \le b-k\}\) in terms of one another with change-of-basis determinant \(\det(M) = \pm d^{\binom{b-1}{2}} \in \mathbb Z_p^\times\).

Order the \(3b\) columns of \(B_2\) by their weights \(w_c = 3i + k\), which occupy the exact set \(\{0, 1, \dots, 3b-4\} \cup \{3b-3, 3b-2, 3b\}\) (`\sum w_c = \frac{9}{2}b^2 - \frac{3}{2}b + 1`). In any column of weight \(w_c\) and row \(r\) with \(w_p(P_r) = c\) and \(p^{e_{p,r}} \parallel q_r\), entry \((r,c)\) has \(p\)-adic valuation \(\ge e_{p,r} w_c\). By the rearrangement inequality over permutations \(\sigma \in S_{3b}\) and decomposing \(e_{p,r} = \sum_{e \ge 1} \mathbf 1_{e \le e_{p,r}}\), summing the \(m_{p^e, c}\) smallest column weights at each level \(p^e\) gives
\[
v_p(\Delta_b) \;\ge\; \sum_{c \in \mathbb F_3} \sum_{e \ge 1} \frac{m_{p^e,c}(m_{p^e,c}-1)}{2}.
\]
Multiplying across all \(p \nmid 3d\) and taking logarithms of \(\prod_p p^{v_p(\Delta_b)} \le |\Delta_b|\) proves (1).

**(2)** Fix one \(\mathbb F_3^{D_0}\)-coset (so every prime \(p \mid G^*\) in \(\mathcal I \cup \mathcal N_d \cup \mathcal P_d\) has locked branch \(w_p\); or fix one branch assignment on \(G^*\) in general). If \(|\mathcal U| > 3b\) and every \(3b\)-subset \(S \subset \mathcal U\) had \(\Delta_b(S) \neq 0\), then applying (1) to any \(3b\)-subset \(S\) with \(m_{p^e, c} = 3b\) for every \(p^e \parallel G^*\) gives \(\sum_{c} w_c = \frac{9}{2}b^2 - \frac{3}{2}b + 1\), so
\[
\Bigl(\frac{9}{2}b^2 - \frac{3}{2}b + 1\Bigr)\log G^* \;\le\; 3 b^2 \max_{P_i \in \mathcal U}\log q_i + \frac{b(b+1)}{2}\log d + \frac{3b}{2}\log(3b).
\]
Substituting \(\log G^* \ge (\frac{2}{3} + \eta)Q_{\max} + \frac{1}{9}\log d + \eta\log(2d)\) with \(b = \lfloor \frac{1}{3\eta} \rfloor + 1 > \frac{1}{3\eta}\) produces a left-hand minus right-hand margin exceeding
\[
\Bigl(\frac{9}{2}\eta b^2 - b\Bigr)Q_{\max} + \Bigl(\frac{9}{2}\eta b^2 - \frac{b}{2}\Bigr)\log(2d) - \frac{3b}{2}\log(3b) \;>\; \frac{b}{2}\bigl(Q_{\max} + \log(2d)\bigr) - \frac{3b}{2}\log(3b) \;>\; 0
\]
for all \(\max_{P_i \in \mathcal U} \log(2 d q_i^3) \ge C_\eta\). Hence every \(3b \times 3b\) evaluation minor vanishes, so one nonzero polynomial \(F \in V_b\) vanishes on all of \(\mathcal U\). By Bézout's theorem in \(\mathbb P^2\), \(|\mathcal U| \le 3b\). Small inputs \(dq_i^3 < C_\eta'\) contribute \(O_\eta(1)\). \(\square\)

---

## 2. Spectral Frame Geometry: The Dyadic Welch Uncertainty Bound

In [Direct LCM Bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md) Theorem 1, Cauchy–Schwarz ball packing on split primes gave \(k \le C^{s+1} + C\log(2 + \ell/t)\,(C\sqrt{s_+ + 1})^{s+1}\), losing exponent \(\frac{s+1}{2}\) in the prime support size. Embedding high points into the unit sphere of the **dyadic prime-power space** and applying Welch's trace bound halves the rank exponent from \(s/2\) to \(s/4\) even with arbitrary prime exponents.

### Theorem 2 (Dyadic-Power Welch Trace Bound Across All Ranks)

Define the **dyadic prime-power dimension** of \(l = \operatorname{lcm}(q_1,\dots,q_k)\) by
\[
N_{\mathrm{dyad}}(l) \;:=\; \sum_{p \mid l} \bigl(1 + \lfloor \log_2 v_p(l) \rfloor\bigr) \;\ll\; \min\!\left(\omega(l)(1 + \log_2 H),\;\; \frac{\ell}{\log(2 + \ell)}\right).
\]
Then unconditionally across all ranks \(s = \operatorname{rank}(\Gamma) \le r_d\) and all denominator exponents,
\[
k \;\le\; \bigl(C_1 N_{\mathrm{dyad}}(l)^{1/4}\bigr)^{s+1} + C_2 \log\!\left(2 + \frac{\ell}{t}\right) N_{\mathrm{dyad}}(l) \bigl(C_2 N_{\mathrm{dyad}}(l)^{1/4}\bigr)^s \;\le\; \log(2 + H)\,\bigl(C\, N_{\mathrm{dyad}}(l)^{1/4}\bigr)^{s+4}.
\]
Equivalently, whenever \(k \ge C_0\) (with \(N_{\mathrm{dyad}}(l) \ll H/\log(2+H)\)),
\[
\log(2 d l^3) \;\gg\; \left(\frac{k}{\log(2+H)}\right)^{\frac{4}{s+4}} \log\log(3 + H),
\]
closing Estimate B (`k \le H^{O(1)}`) unconditionally whenever \(s \log(2 + N_{\mathrm{dyad}}(l)) \ll \log H\) (strictly doubling the growing-rank threshold of `Direct LCM` Theorem 1).

*Proof.* Points with \(H(P_i) < C_0 t\) number at most \(C^{s+1}\) by `(F3)` and Euclidean ball packing. Above \(C_0 t\), every point satisfies \(\frac{1}{2} H(P_i) \le \log q_i \le 2.1 H(P_i)\) and \(H(P_i) \le 2\ell\) (`Lemma` of [Direct LCM Bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md)), giving at most \(O(\log(2+\ell/t))\) dyadic height shells \([T, 2T)\). Set \(\theta := \frac{1}{10\sqrt{N_{\mathrm{dyad}}}}\) and \(T_1 := \frac{40(2t + c_0)}{\theta} = 400(2t+c_0)\sqrt{N_{\mathrm{dyad}}}\). All shells below \(T_1\) lie in \(B(0, \sqrt{T_1}) \subset \mathbb R^s\) and hold at most \((1 + 2\sqrt{T_1/(c_{\min} t)})^s \le (C_1 N_{\mathrm{dyad}}^{1/4})^s\) points.

For each shell \([T, 2T)\) with \(T \ge T_1\), cover \(B(0, \sqrt{2T}) \subset \mathbb R^s\) by at most \((1 + 4\sqrt{2/\theta})^s \le (C_2 N_{\mathrm{dyad}}^{1/4})^s\) balls \(B\) of radius \(\rho\sqrt{T}\) with \(\rho = \frac{1}{2}\sqrt{\theta}\). Index the dyadic levels \(\mathcal D = \{(p, 2^a) : p \mid l,\, 1 \le 2^a \le v_p(l)\}\) (`|\mathcal D| = N_{\mathrm{dyad}}`). Since \(\sum_{2^a \le e} 2^a = 2^{\lfloor \log_2 e\rfloor + 1} - 1 \in [e, 2e]\) for every integer \(e \ge 1\), associating to each \(P_i \in B\) the unit vector \(u_i \in S^{N_{\mathrm{dyad}}-1}\) with coordinates
\[
u_{i,(p,a)} \;:=\; \mathbf 1_{v_p(q_i) \ge 2^a} \sqrt{\frac{2^a \log p}{W_i}}, \qquad W_i := \sum_{2^b \le v_p(q_i)} 2^b \log p \in [\log q_i,\, 2\log q_i],
\]
satisfies \(\|u_i\|_2 = 1\) and, for all \(i \neq j\) in \(B\),
\[
\langle u_i, u_j \rangle \;\le\; \frac{2 \log\gcd(q_i, q_j)}{\sqrt{\log q_i \log q_j}} \;\le\; \frac{2(\theta T + 2t + c_0)}{\frac{1}{2} T} \;\le\; \frac{41}{10}\theta \;=\; \frac{41}{100\sqrt{N_{\mathrm{dyad}}}},
\]
using \(\|z(P_i)-z(P_j)\|^2 \le 4\rho^2 T = \theta T\) and \(2t + c_0 \le \frac{1}{40}\theta T\). Letting \(G_u = (\langle u_i, u_j \rangle)_{i,j \in B}\) (`m_B = |B|`, \(\operatorname{rank}(G_u) \le N_{\mathrm{dyad}}\), \(\operatorname{Tr}(G_u) = m_B\)), Welch's inequality gives
\[
\frac{m_B^2}{N_{\mathrm{dyad}}} \;\le\; \operatorname{Tr}(G_u^2) \;=\; m_B + \sum_{i \neq j} \langle u_i, u_j \rangle^2 \;\le\; m_B + m_B(m_B-1)\frac{1681}{10000\, N_{\mathrm{dyad}}},
\]
whence \(\frac{4}{5}\frac{m_B}{N_{\mathrm{dyad}}} \le 1\) and \(m_B \le \frac{5}{4} N_{\mathrm{dyad}}\). Multiplying across covering balls and shells completes the proof; the upper bound \(N_{\mathrm{dyad}}(l) \ll \ell/\log(2+\ell)\) follows from Chebyshev's bound by splitting primes at \(\sqrt{2+\ell}\) (as in [Primes first occurring](./Primes%20first%20occurring%20on%20several%20rational%20lines.md) eq. (36)). \(\square\)

---

## 3. Lattice Geometry & CM Modules: \(\mathcal O\)-Annihilator Structure and Joint Index–Minkowski Collapse

For each good prime \(p \nmid 6d\), let \(K_{p^e} = \{R \in F_d(\mathbb Q) : p^e \mid q(R)\}\) and \(I_{p^e}(\Gamma) := [\Gamma : \Gamma \cap K_{p^e}]\). Combining the CM \(\mathbb Z[\omega]\)-module structure of \(E'_d(\mathbb F_p)\) with Minkowski's Second Theorem on multi-prime intersection sublattices \(\Gamma_{\mathcal Q} = \bigcap_{p^e \in \mathcal Q}(\Gamma \cap K_{p^e})\) constrains simultaneous prime reuse across independent directions.

### Theorem 3 (CM Reduction Structure, Full-Basis Reuse Cap, and Joint Index–Minkowski Collapse)

1. **(Rank-\(\le 2\) CM Quotient Law)** For every prime \(p \ge 5\), \(p \nmid d\), we have \(3 \mid |E'_d(\mathbb F_p)|\) and \(p \nmid |E'_d(\mathbb F_p)|\). Consequently:
   - if \(p \equiv 2 \pmod 3\), then \(E'_d(\mathbb F_p) \cong \mathbb Z/(p+1)\mathbb Z\) and \(\Gamma / (\Gamma \cap K_{p^e}) \hookrightarrow \mathbb Z/((p+1)p^{e-1})\mathbb Z\) is **cyclic**;
   - if \(p \equiv 1 \pmod 3\), writing \(\pi_p \in \mathcal O = \mathbb Z[\omega]\) for the Frobenius endomorphism of norm \(p\) and \(c_p = \operatorname{cont}(\pi_p - 1) \le \sqrt{p} + 1\), we have \(E'_d(\mathbb F_p) \cong \mathcal O/(\pi_p - 1)\mathcal O \cong \mathbb Z/c_p\mathbb Z \oplus \mathbb Z/(n_p/c_p)\mathbb Z\) (`n_p = p+1-a_p`), so \(\Gamma/(\Gamma \cap K_{p^e})\) is at most \(2\)-generated of invariant structure dividing \(\mathbb Z/c_p\mathbb Z \oplus \mathbb Z/(p^{e-1}n_p/c_p)\mathbb Z\).
2. **(Universal Rank-Free Cap on Full-Rank Reused Primes)** Let \(\lambda_1(\Gamma) \le \dots \le \lambda_s(\Gamma)\) be the successive minima of \(\Gamma\) in \(\|z\| = \sqrt{H(\cdot)}\), and put \(Y_{\min} := \min_{1 \le i \le k} H(P_i)\). Every prime power \(p^e \mid l\) (`p \nmid 6d`) reused by a spanning set of \(\Gamma\) (so \(\Gamma \subseteq K_{p^e}\), i.e. \(I_{p^e}(\Gamma) = 1\)) divides \(q(w)\) for the shortest nonzero vector \(w \in \Gamma \setminus \{O\}\), forcing unconditionally in **all ranks**:
   \[
   \sum_{\substack{p^e \mid l,\, p \nmid 6d \\ \Gamma \subseteq K_{p^e}}} \log p \;\le\; \lambda_1(\Gamma)^2 - \frac{1}{3}\log d + c_0 \;\le\; Y_{\min} - \frac{1}{3}\log d + c_0.
   \]
3. **(Joint Multi-Prime Index–Minkowski Collapse)** For any collection of prime powers \(\mathcal Q = \{p_1^{e_1},\dots,p_m^{e_m}\}\) (`p_j \nmid 6d`), write \(\Gamma_{\mathcal Q} := \bigcap_{j=1}^m (\Gamma \cap K_{p_j^{e_j}})\), \(I_{\mathcal Q}(\Gamma) := [\Gamma : \Gamma_{\mathcal Q}]\), and \(W_{\mathcal Q} := \sum_{p^e \in \mathcal Q^{\max}} e \log p\). Then:
   - every subset \(S \subseteq \Gamma_{\mathcal Q} \cap B(0, \sqrt{2T})\) spanning rank \(r \le s\) is separated by \(\lambda_1(\langle S\rangle)^2 \ge W_{\mathcal Q} + \frac{1}{3}\log d - c_0\);
   - in \(\Gamma\) itself (`\sqrt{\operatorname{Reg}(\Gamma)} \ge (c' \sqrt{t/s})^s` by Minkowski's Second Theorem and `(F3)`), any subset \(S \subseteq \Gamma_{\mathcal Q} \cap [T, 2T)\) spanning finite index in \(\Gamma\) satisfies
     \[
     |S| \;\le\; \frac{C^s (s T / t)^{s/2}}{I_{\mathcal Q}(\Gamma)};
     \]
     in particular, any prime pool \(\mathcal Q\) whose joint reduction index satisfies \(I_{\mathcal Q}(\Gamma) \ge (C s T / t)^{s/2}\) can hold at most \(O(1)\) points of height \(\le 2T\) spanning finite index in \(\Gamma\).

*Proof.*
**(1)** On \(E'_d : y^2 - dy = x^3\), the points \(O, (0,0), (0,d)\) form a rational \(3\)-torsion subgroup, so \(3 \mid |E'_d(\mathbb F_p)|\) for all \(p \nmid 3d\). By Hasse's bound \(||E'_d(\mathbb F_p)| - (p+1)| < 2\sqrt{p}\), the only multiple of \(p \ge 5\) in the Hasse interval is \(p\) itself; since \(3 \mid |E'_d(\mathbb F_p)|\), \(p \nmid |E'_d(\mathbb F_p)|\) always. When \(p \equiv 2 \pmod 3\), \(E'_d\) is supersingular (`a_p = 0`), so \(|E'_d(\mathbb F_p)| = p + 1\); cubing is a bijection on \(\mathbb F_p\), so \(4x^3 + d^2 = 0\) has a unique root \(x \in \mathbb F_p\) (`|E'_d(\mathbb F_p)[2]| = 2`), while for any odd prime \(\ell \mid (p+1)\), \(\gcd(p-1, p+1) \mid 2\) gives \(\ell \nmid p - 1\), so the Weil pairing prevents full \(\ell\)-torsion in \(E'_d(\mathbb F_p)\). Thus \(E'_d(\mathbb F_p) \cong \mathbb Z/(p+1)\mathbb Z\) is strictly cyclic. Since \(p \nmid (p+1)\) and the formal-group filtration \(E'_{d,1}(\mathbb Q_p)/E'_{d,e}(\mathbb Q_p) \cong \mathbb Z/p^{e-1}\mathbb Z\) is cyclic, the quotient is cyclic. For \(p \equiv 1 \pmod 3\), Frobenius acts on the \(\mathcal O\)-module \(E'_d(\overline{\mathbb F}_p)\) via \(\pi_p \in \mathcal O\) of norm \(p\), so \(E'_d(\mathbb F_p) = \ker(\pi_p - 1) \cong \mathcal O / (\pi_p - 1)\mathcal O\) with rational content \(c_p \le \sqrt{N(\pi_p - 1)} \le \sqrt{p} + 1\); again \(p \nmid n_p\) preserves the 2-generator structure modulo \(E'_{d,e}(\mathbb Q_p)\).

**(2)** If \(\Gamma \subseteq K_{p^e}\) for all \(p^e\) in a set \(\mathcal R\) of good primes, then every nonzero \(w \in \Gamma\)—and in particular a shortest nonzero vector \(w\) of height \(\lambda_1(\Gamma)^2 \le \min_i H(P_i) = Y_{\min}\)—has \(\prod_{p^e \in \mathcal R^{\max}} p^e \mid q(w)\). Applying `(F1)` yields \(\sum_{\mathcal R^{\max}} e\log p \le H(w) - \frac{1}{3}\log d + c_0\).

**(3)** By `(F1)` and `(F4)`, every nonzero \(w \in \Gamma_{\mathcal Q}\) satisfies \(\log q(w) \ge W_{\mathcal Q}\), giving \(\lambda_1^2 \ge W_{\mathcal Q} + \frac{1}{3}\log d - c_0\). Applying Gaussian Poisson lattice counting ([Estimate B](./Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md) Theorem 3(2)) to the sublattice \(\Lambda_S = \langle S \rangle \subseteq \Gamma_{\mathcal Q}\) (whose covolume is divisible by \(I_{\mathcal Q}(\Gamma)\sqrt{\operatorname{Reg}(\Gamma)}\)) and substituting Minkowski's Second Theorem \(\sqrt{\operatorname{Reg}(\Gamma)} \ge \frac{\omega_s}{2^s}\prod_{j=1}^s \lambda_j(\Gamma) \ge (c'\sqrt{t/s})^s\) gives \(|S| \le \frac{C^s (s T / t)^{s/2}}{I_{\mathcal Q}(\Gamma)}\). \(\square\)

---

## 4. Additive Combinatorics & Affine Geometry: Elliptic-Energy Trichotomy in the Affine Flat \(s_{\mathrm{aff}}\)

In [Additive structure](./additive-structure.md) and [Cross-disciplinary bounds on occupied divisors](./Cross-disciplinary%20bounds%20on%20occupied%20divisors.md), elliptic energy bounds were cast either at a fixed \(q\) or in the full Mordell–Weil dimension \(s\). Working in the **affine-difference dimension** \(s_{\mathrm{aff}} := \dim\operatorname{span}_{\mathbb R}(z(P_i) - z(P_1)) \le s \le r_d\) and applying the rank-uniform second-moment covering bound directly to \(k\) distinct heights \(A = \{P_1,\dots,P_k\}\) yields both an all-rank LCM closure at high energy and strict power-law LCM lower bounds on any low-dimensional affine flat regardless of ambient rank.

### Theorem 4 (Rank-Uniform Elliptic-Energy & Affine-Flat LCM Bounds for Distinct Heights)

Let \(A = \{P_1,\dots,P_k\} \subset F_d(\mathbb Q)\) be \(k\) distinct-height primitive positive points with affine difference dimension \(s_{\mathrm{aff}} \ge 1\), elliptic additive energy \(E(A) = \#\{(P_a,P_b,P_c,P_d) \in A^4 : P_a + P_b = P_c + P_d\}\), and \(J := k^3 / E(A) \in [1, k]\). Set \(L := 1 + \frac{\ell}{t}\) and \(L_+ := 1 + \frac{\ell_+}{t}\) (with \(l_+\) the \(1\bmod 3\) part of \(l\)). Then for an absolute constant \(C > 0\):
1. **(High-Energy All-Rank Closure of the Direct LCM Bound)** Unconditionally in **all ranks** \(r_d\),
   \[
   k \;\le\; L \exp\!\bigl(C\log^2(2J)\bigr).
   \]
   Whenever \(E(A) \ge k^3 \exp(-c\sqrt{\log\log(2dl^3)})\) (sufficiently small \(c > 0\)), the direct LCM bound holds unconditionally in arbitrary rank with near-optimal exponent \(1 - o(1)\):
   \[
   \log(2 d l^3) \;\gg_\epsilon\; k^{1 - \epsilon} \qquad (\text{every } \epsilon > 0).
   \]
2. **(Affine-Flat Power-Law LCM Bounds in Arbitrary Ambient Rank)** Unconditionally for every \(s_{\mathrm{aff}} \ge 1\),
   \[
   k \;\le\; C^{s_{\mathrm{aff}}+1} + C^{s_{\mathrm{aff}}+1} L_+^{\frac{s_{\mathrm{aff}}(s_{\mathrm{aff}}+2)}{4(s_{\mathrm{aff}}+1)}} J^{-\frac{s_{\mathrm{aff}}+2}{2(s_{\mathrm{aff}}+1)}}.
   \]
   Consequently, since \(J \ge 1\) always, **every** collection of distinct-height points spanning an affine flat of dimension \(s_{\mathrm{aff}}\) (even inside a twist of rank \(r_d \to \infty\)) satisfies
   \[
   \log(2 d l_+^3) \;\gg_{s_{\mathrm{aff}}}\; t\, k^{\frac{4(s_{\mathrm{aff}}+1)}{s_{\mathrm{aff}}(s_{\mathrm{aff}}+2)}}
   \qquad \Bigl(\gg t k^{8/3} \text{ for } s_{\mathrm{aff}} = 1,\;\; \gg t k^{3/2} \text{ for } s_{\mathrm{aff}} = 2,\;\; \gg t k^{16/15} \text{ for } s_{\mathrm{aff}} = 3\Bigr),
   \]
   and whenever \(E(A) \le k^{3-\beta}\) (`J \ge k^\beta`, \(\beta > \frac{1}{4}\)), the exponent improves to \(\log(2d l_+^3) \gg_{s_{\mathrm{aff}}} t\, k^{\frac{4(s_{\mathrm{aff}}+1) + 2\beta(s_{\mathrm{aff}}+2)}{s_{\mathrm{aff}}(s_{\mathrm{aff}}+2)}}\) (reaching \(k^{\frac{6s_{\mathrm{aff}}+8}{s_{\mathrm{aff}}(s_{\mathrm{aff}}+2)}} > k^{6/s_{\mathrm{aff}}}\) at Sidon energy \(\beta = 1\)).

*Proof.*
**(1)** This is eq. (4) of [Additive structure](./additive-structure.md), applied directly to the set \(A\) of \(k\) distinct-height points (since all \(q(P_i) \mid l\)). For \(\log(2J) \le c\sqrt{\log\log H}\) with \(c < (2C)^{-1/2}\), \(\exp(C\log^2(2J)) \le H^{o(1)}\), while \(L \le H\), yielding \(k \le H^{1+o(1)}\) and \(\log(2 d l^3) \gg_\epsilon k^{1-\epsilon}\).

**(2)** Since all points \(P_i \in A\) lie in the \(s_{\mathrm{aff}}\)-dimensional affine flat \(P_1 + \operatorname{span}_{\mathbb R}(A - A)\), every pairwise difference \(P_a - P_b\), lower-half sum \(A_\le + A_\le - 2P_1\), and covering ball of radius \(\sigma\) lives inside an \(s_{\mathrm{aff}}\)-dimensional flat with minimum spacing \(\sqrt{c_{\min} t}\). Running the median-ball Cauchy–Schwarz covering proof of [Cross-disciplinary bounds on occupied divisors](./Cross-disciplinary%20bounds%20on%20occupied%20divisors.md) Theorem 3 inside this \(s_{\mathrm{aff}}\)-dimensional flat (noting that for any shell \(U \le \|P_i\| < 2U\) with \(U \ge C_0 L_+^{1/4}\), the second-moment ball bound \(\sum_{P\in V} \log q_+(P) \le \log l_+ + \sum_{Q \in (V-V)\setminus\{0\}} \log q_+(Q)\) of `additive-structure.md` eq. (2) holds verbatim for distinct-height points) yields the stated bound in \(s_{\mathrm{aff}}\) and \(L_+\). Using \(J \ge 1\) (or \(J \ge k^\beta\)) and rearranging gives the power-law lower bounds on \(\log(2 d l_+^3)\). \(\square\)

---

## 5. Information Theory & Extremal Arakelov / Vojta Hypergraphs: Shannon Entropy, Index–Reuse Coupling, and Ordinary-Vojta Direction Collapse

Finally, combining **Shannon subadditive entropy** on prime-level incidence vectors with the **rank-free local-image weight bound** (`Theorem 3(a)` of [Direct LCM Bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md)) and **fixed-field ordinary Vojta** resolves the low-index/high-reuse transition unconditionally and closes bounded-prime-count and top-strip families under a single fixed-field Vojta hypothesis.

### Theorem 5 (Shannon Incidence Entropy, Low-Index Reuse Coupling, and Ordinary-Vojta Collapse)

1. **(Shannon Prime-Incidence Entropy)** Put \(M_{\max} := \max_q \#\{1 \le i \le k : q_i = q\} \le \max_{q \mid l} P_d(q)\). Writing \(h_2(x) := -x\log_2 x - (1-x)\log_2(1-x)\), unconditionally in all ranks:
   \[
   \log_2\!\left(\frac{k}{M_{\max}}\right) \;\le\; \sum_{\substack{p^e \mid l \\ 0 < m_{p^e} < k}} h_2\!\left(\frac{m_{p^e}}{k}\right).
   \]
2. **(Rank-Free Low-Index Reuse Forcing)** For any cutoff \(K \ge 1\), partition \(\mathcal L_g = \{p^e \mid l : p \nmid 6d\}\) into low-index levels \(\mathcal L_{\le K} := \{p^e \in \mathcal L_g : I_{p^e}(\Gamma) \le K\}\) and \(\mathcal L_{> K} := \mathcal L_g \setminus \mathcal L_{\le K}\). If at least \(\frac{k}{2}\) of the points have \(H(P_i) \ge C_0 t\) and draw at least \(\frac{1}{2}\log q_i\) of their denominator weight from \(\mathcal L_{\le K}\) (up to \(O(t)\) at primes dividing \(6d\)), then unconditionally in **all ranks** \(r_d\):
   \[
   M_{\mathrm{lvl}}(\mathcal L_{\le K}) \;\ge\; \frac{c\, k \, t}{K \exp\!\bigl(O(\sqrt{\log(2K)})\bigr) (H + 1)}.
   \]
   In particular, taking \(K = k^\eta\) (`0 < \eta < 1`), no such family can have \(H \ll k^{1-\eta-\delta}\) (`\delta > 0`) unless low-index prime powers are reused by at least \(M_{\mathrm{lvl}}(\mathcal L_{\le k^\eta}) \ge k^{\delta - o(1)} t\) points.
3. **(Fixed-Field Ordinary Vojta Top-Strip & Bounded-Factor Closure)** Assume **only** ordinary empty-boundary Vojta over fixed number fields (with no 4-fold Vojta, GRH, BSD, or ABC assumption). Then:
   - *(Top-strip direction collapse)* For every fixed \(\theta \in (0, 2]\), the set of distinct-height points with \(H(P_i) \ge \theta \ell\) lies on at most \(O_\theta(1)\) saturated rational lines (hence contributes at most \(O_\theta(1 + \omega_{1\bmod 3}(l))\) distinct heights unconditionally in all ranks).
   - *(Bounded-prime-power linear LCM bound)* For every fixed \(K \ge 1\), the subset of distinct-height points having \(\Omega(q_i) \le K\) has size at most \(\Omega(l) + O_K(1)\); hence for any \(k\) distinct-height points with \(\Omega(q_i) \le K\),
     \[
     \log(2 d l^3) \;\gg_K\; k \qquad (\text{linear exponent } \delta = 1 \text{ in arbitrary rank!}).
     \]

*Proof.*
**(1)** Choosing an index \(I \in \{1,\dots,k\}\) uniformly at random, the random denominator \(q_I\) has Shannon entropy \(H_{\mathrm{Sh}}(q_I) \ge \log_2(k / M_{\max})\). Since \(q_I\) is uniquely determined by its level-indicator vector \(X = (\mathbf 1_{p^e \mid q_I})_{p^e \mid l}\) and coordinates with \(m_{p^e} \in \{0, k\}\) are deterministic (`h_2 = 0`), subadditivity of Shannon entropy yields \(\log_2(k/M_{\max}) \le H_{\mathrm{Sh}}(X) \le \sum_{0 < m_{p^e} < k} h_2(m_{p^e}/k)\).

**(2)** Each qualifying point satisfies \(\log q_i \ge \frac{1}{2}H(P_i) \ge \frac{C_0}{2} t\) (`Lemma` of [Direct LCM Bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md)), and summing the \(\mathcal L_{\le K}\) weights across \(\ge \frac{k}{2}\) qualifying points gives
\[
c_1 k t \;\le\; \sum_{p^e \in \mathcal L_{\le K}} m_{p^e} \log p \;\le\; M_{\mathrm{lvl}}(\mathcal L_{\le K}) \sum_{p^e \in \mathcal L_{\le K}} \log p.
\]
Applying the uniform rank-free local-image weight bound ([Direct LCM Bounds](./Direct%20lcm%20bounds%20and%20prime%20reuse%20across%20directions.md) Theorem 3(a), \(\sum_{\mathcal L_{\le K}} \log p \le K \exp(O(\sqrt{\log(2K)}))(Y + 1)\)) together with \(Y \le 2\ell + C_0 t \ll H\) gives the claimed lower bound on \(M_{\mathrm{lvl}}(\mathcal L_{\le K})\).

**(3)** By [Which shorter points can cover a denominator](./Which%20shorter%20points%20can%20cover%20a%20denominator.md) eq. (3) and the fixed-fourfold small-height bound, fixed-field ordinary Vojta implies: (i) for every \(\epsilon > 0\) and every independent pair \(P_a, P_b\), \(\log\gcd(q_a, q_b) \le \epsilon(H(P_a) + H(P_b)) + C_\epsilon t\); (ii) at most \(O_\epsilon(1)\) positive points satisfy \(H(P_i) \le C_\epsilon t\). For the top strip \(H(P_i) \ge \theta \ell\), choose \(R := \lceil 8/\theta \rceil\) and \(\epsilon := \theta/(40 R)\). After discarding the \(O_\theta(1)\) points below \(\max(C_\epsilon t,\, \frac{C_\epsilon t}{\epsilon})\), pick one point \(P^{(u)}\) per occupied rational line in the top strip (`\log q_u \ge \frac{\theta}{2}\ell`, `H(P^{(u)}) \le 2\ell + C_0 t`). If \(m \ge R\) distinct lines occur, Bonferroni on any \(R\) of them yields
\[
\ell \;\ge\; \sum_{u=1}^R \log q_u - \sum_{1 \le u < v \le R} \log\gcd(q_u, q_v) \;\ge\; R\frac{\theta}{2}\ell - \binom{R}{2}\cdot 5\epsilon \ell \;\ge\; \frac{R\theta}{4}\ell \;\ge\; 2\ell,
\]
contradiction. Thus at most \(R - 1 = O_\theta(1)\) lines occur; by [The size of primes new on a rational line](./The%20size%20of%20primes%20new%20on%20a%20rational%20line.md) line 95 (`1 + \omega_{1\bmod 3}(q_j)`), every index \(j \ge 3\) on a saturated line supplies a new split prime dividing \(q\), so each line holds at most \(2 + \omega_{1\bmod 3}(l)\) points. Finally, for \(\Omega(q_i) \le K\), [Which shorter points](./Which%20shorter%20points%20can%20cover%20a%20denominator.md) line 92 assigns each point with \(H(P_i) > C_K t\) a prime power \(p^e \parallel q_i\) (`p \equiv 1(3)`, \(p \nmid d\)) at which \(P_i\) is the **unique unsigned minimum** of height \(\le H(P_i)\) in the full rational group \(F_d(\mathbb Q)\). Since no two distinct-height points can both be the global minimum at the same \(p^e\), this injection sends distinct heights above \(C_K t\) to distinct prime-power levels dividing \(l\), yielding \(k \le \Omega(l) + O_K(1) \le \frac{\ell}{\log 2} + O_K(1) \ll_K \log(2dl^3)\). \(\square\)

---

## Summary of New Advances on Prime Reuse & the Distinct-Height LCM Bound

| Discipline | Core Invariant / Method | Breakthrough Advance Over Prior Bounds |
| :--- | :--- | :--- |
| **Algebraic Geometry + Kummer Theory** | Degree-\(b\) homogeneous determinant (`m_hom = \frac{9}{2}b^2-\frac{3}{2}b+1`), \(\mathbb F_3^{D_0}\) cosets | Eliminates \(C^{\omega(q_i/G^*)}\) and \(r_d\) whenever \(\log G^* \ge (\frac{2}{3}+\eta)\max\log q_i + \frac{1}{9}\log d + \eta t\) |
| **Spectral Frame Geometry** | Dyadic-level sphere \(S^{N_{\mathrm{dyad}}-1}\) + Welch trace bound | Halves rank exponent from \(\frac{s+1}{2}\) to \(\frac{s}{4}+1\) (`\log(2+H)(C N_{\mathrm{dyad}}^{1/4})^{s+4}`) for arbitrary exponents |
| **Lattice Geometry + CM Modules** | \(E'_d(\mathbb F_p) \cong \mathcal O/(\pi_p-1)\mathcal O\) + Minkowski \(\Gamma_{\mathcal Q}\) | Proves \(\le 2\)-gen quotient (cyclic at \(2\bmod 3\)), \(Y_{\min}\) cap for \(I_{p^e}=1\), and \(C^s(sT/t)^{s/2}/I_{\mathcal Q}\) collapse |
| **Additive Combinatorics** | PFR–BSG + affine-flat \(s_{\mathrm{aff}}\) ball covering | Closes \(\log(2dl^3)\gg_\epsilon k^{1-\epsilon}\) in all ranks for high energy; gives \(k^{8/3}, k^{3/2}, k^{16/15}\) for \(s_{\mathrm{aff}}=1,2,3\) |
| **Information Theory & Ordinary Vojta** | Shannon \(h_2(m_{p^e}/k)\) + \(I_{p^e}\le k^\eta\) + min-level injection | Rules out low-reuse low-index gaps in all ranks; gives \(O_\theta(1)\) top-strip lines & \(\log(2dl^3)\gg_K k\) under ordinary Vojta alone |

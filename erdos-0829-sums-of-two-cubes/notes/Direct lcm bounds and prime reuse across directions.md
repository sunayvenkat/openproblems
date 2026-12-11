# Direct LCM Bounds and Prime Reuse Across Directions

*Companion verifier:* [check_direct_lcm_reuse.mjs](../code/check_direct_lcm_reuse.mjs)

## 1. Setup, Equivalence to Erdős Problem 829, and Barrier Diagnosis

Let \(d \ge 1\) be an integer, and let \(F_d : u^3 + v^3 = d\) be the corresponding cubic twist, with Jacobian \(E_d : y^2 = x^3 - 432 d^2\). Write \(H(P) := 3\widehat{h}_{\mathrm{Silv}}(P) = \widehat{h}_{E_d}(\phi(P))\) for the normalized canonical height and \(\|z(P)\| := \sqrt{H(P)}\) for the associated Euclidean norm on \(\Gamma_{\mathbb{R}} = (F_d(\mathbb{Q})/\mathrm{tors}) \otimes \mathbb{R}\).

For any nonzero rational point \(P = (u : v : q) \in F_d(\mathbb{Q}) \setminus \{\mathcal{O}\}\) with \(u, v, q \in \mathbb{Z}\), \(q > 0\), and \(\gcd(u,v,q) = 1\), the canonical-versus-naive height comparison gives an absolute constant \(c_0 > 0\) (in fact \(c_0 \le \frac{1}{3}\log 3 + O(1)\)) such that
\[\log q(P) + \frac{1}{3}\log d \;\le\; \log \max(|u|, |v|, d^{1/3} q) \;\le\; H(P) + c_0,\]
and whenever \(P\) is positive (\(u, v > 0\)), since \(u^3 + v^3 = d q^3\) implies \(\max(u,v) \in [2^{-1/3} d^{1/3} q,\, d^{1/3} q]\), we also have the reverse bound
\[\left| H(P) - \left(\frac{1}{3}\log d + \log q(P)\right) \right| \;\le\; c_0.\]
For fixed \(d\), suppose \(P_1,\dots,P_k \in F_d(\mathbb{Q})\) are primitive positive points with **\(k\) distinct canonical heights** \(H(P_1),\dots,H(P_k)\). Let
\[l := \operatorname{lcm}(q_1,\dots,q_k), \qquad t := \log(2d), \qquad \ell := \log l, \qquad H := t + 3\ell = \log(2 d \cdot l^3),\]
where \(q_i = q(P_i)\), and let \(\Gamma := \langle P_1,\dots,P_k \rangle_{\mathrm{sat}} / \mathrm{tors}\) with rank \(s := \operatorname{rank}(\Gamma) \le r_d\).

### Equivalence of the Unrestricted Direct LCM Bound to Full Erdős 829

Notice why the **unrestricted** unconditional bound
\[\log(2 d \cdot l^3) \;\gg\; k^\delta \qquad (\text{some absolute } \delta > 0)\]
for \(k\) distinct heights on one twist \(F_d\) is strictly harder than all open fixed-\(j\) denominator conjectures and is in fact **equivalent to the full Erdős Problem 829 conjecture**:

1. **Specializing to \(q_1 = \dots = q_k = 1\) (Estimate A at \(q = 1\)):** Taking \(q_1 = \dots = q_k = 1\) gives \(l = 1\), \(\ell = 0\), and \(\log(2 d \cdot l^3) = \log(2d)\). Thus \(\log(2 d \cdot l^3) \gg k^\delta\) forces \(P_d(1) \le k \ll (\log(2d))^{1/\delta}\), which is Estimate A at \(q = 1\) uniformly across all ranks.
2. **Global consequence for \(R(n)\):** For any \(n = d m^3\) with \(d\) cube-free, every representation \(n = u^3 + v^3\) has \(q \mid m\), so \(l \mid m\) and \(2 d l^3 \le 2 d m^3 = 2n\). By [Real periods and distinct heights](./Real%20periods%20and%20distinct%20heights.md), each exact canonical height contributes at most \(O(\log(2n))\) points unconditionally. Hence \(\log(2 d \cdot l^3) \gg k^\delta\) implies \(k \ll (\log(2n))^{1/\delta}\) distinct heights and therefore \(R(n) \ll (\log(2n))^{1 + 1/\delta}\) for all \(n \ge 1\).
3. **Formal barriers from `(F1)–(F5)+CM` and local torsion:** In [Estimate B mixed-scale closure, prime-support decoupling, and lattice-subgroup barriers](./Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md) (Theorem 4) and [Inert torsion and distinct heights at one multiplier](./Inert%20torsion%20and%20distinct%20heights%20at%20one%20multiplier.md), abstract models satisfying all height, Euclidean ball-packing, subgroup, rank, and CM axioms `(F1)–(F5)+CM`—and even 4-fold Vojta + GRH + BSD + ABC—admit the Barnes–Wall mod-\(1009\) hyperplane barrier unconditionally at \(\ell \asymp t\) and the Craig-lattice / inert-\(E'_d[\ell](\mathbb{Q}_p)\) barrier conditionally, with \(k \ge \exp(c H^{1/14})\) distinct heights.

### Audit Note on Estimate B Theorem 4(2b) for \(r \ge 40\)

Before turning to positive results, we record an arithmetic correction to Theorem 4(2b) of [Estimate B mixed-scale closure, prime-support decoupling, and lattice-subgroup barriers](./Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md). Theorem 3(1) of that note establishes unconditionally from `(F1)–(F4)` that
\[D_d(m) \;\le\; C^{r_d + 1}\left(1 + \frac{\ell}{t}\right)^{\frac{2}{9}r_d + \frac{1}{3}}.\]
However, Theorem 4(2b) asserts a fixed-rank thick-ball hyperplane `(F1)–(F5)` model giving \(k = L^{(r-3)/4 - o(1)}\) for \(r \ge 8\). Since
\[\frac{r-3}{4} - \left(\frac{2}{9}r + \frac{1}{3}\right) \;=\; \frac{r - 39}{36} \;>\; 0 \qquad \text{for all } r \ge 40,\]
that claimed exponent would exceed Theorem 3(1) for \(r \ge 40\). The reason is that in Theorem 4(2b), the subgroup hyperplanes take the form \(L_j - a z_1 = 0\) with \(q\) primes assigned to row \(j\): any nonzero integer vector \(w \in \ker(z_1) \cong \mathbb{Z}^{r-1}\) satisfying one row equation \(L_j(w) = 0\) automatically lies in \(\ker(L_j - a z_1)\) for **all** \(q\) primes of row \(j\), picking up total subgroup weight \(q \log P\) at norm \(\|w\|^2\) and violating `(F1)` inside \(\ker(z_1)\) unless the construction avoids low-norm vectors in \(\ker(z_1)\) at norm \(\|w\|^2 \sim L^{1/2}\), which forces \(q \gg J L^{(r-1)/4}\) and hence \(\ell \ge J q \log P \gg L^{(r+1)/4}\), making \(k \le \ell^{(r-3)/(r+1)} < \ell\) (verified numerically at \(r = 50\) in [check_direct_lcm_reuse.mjs](../code/check_direct_lcm_reuse.mjs)).

---

## 2. Main Positive Theorems

To push past fixed-rank barriers and make **prime reuse across directions** work in our favor, we prove three unconditional (and conditional-strengthening) theorems that hold even as the full curve rank \(r_d\) grows, depending only on the spanned rank \(s \le r_d\) or completely independent of rank.

### Lemma (Split-Prime Dominance for High Positive Points)

For every positive primitive point \(P = (u : v : q) \in F_d(\mathbb{Q})\) with \(u^3 + v^3 = d q^3\), write \(q_+ := \prod_{p \equiv 1 \pmod 3} p^{v_p(q)}\). Then
\[\log q_+ \;\ge\; \frac{2}{3}\log q - \frac{1}{9}\log d - \frac{1}{3}\log 6,\]
and for any two distinct-height positive points \(P_a \neq P_b\),
\[\log\gcd(q_{a,+}, q_{b,+}) \;\le\; \log q(P_a - P_b) + \log(6d) \;\le\; H(P_a - P_b) + c_0 + 2t.\]
In particular, there is an absolute constant \(C_0 \ge \max(10,\, 4 + 2 c_0 / \log 2)\) such that whenever \(H(P) \ge C_0 t\) (recall \(t = \log(2d) \ge \log 2\)), we have \(\ell \ge \frac{1}{2} H(P) > t\),
\[\log q \;\ge\; \frac{1}{2} H(P), \qquad \log q_+ \;\ge\; \frac{1}{5} H(P), \qquad \text{and}\qquad H(P) \;\le\; 2\ell.\]

*Proof.* Since \(u, v > 0\), \(4(u^2 - uv + v^2) - (u+v)^2 = 3(u-v)^2 \ge 0\), so \(u+v \le 2(u^2 - uv + v^2)^{1/2}\), whence
\[d q^3 \;=\; (u+v)(u^2 - uv + v^2) \;\le\; 2(u^2 - uv + v^2)^{3/2} \implies u^2 - uv + v^2 \;\ge\; 2^{-2/3} d^{2/3} q^2.\]
Factor \(u^2 - uv + v^2 = M_0 M_+\) where \(M_+\) is composed solely of primes \(p \equiv 1 \pmod 3\) and \(M_0\) is composed of \(p=3\) and primes \(p \equiv 2 \pmod 3\). Every prime \(p \equiv 2 \pmod 3\) is inert in \(\mathbb{Z}[\omega]\), so \(p \mid N_{\mathbb{Z}[\omega]/\mathbb{Z}}(u + v\omega) = u^2 - uv + v^2\) forces \(p \mid u\) and \(p \mid v\); as \(\gcd(u,v,q) = 1\), we have \(p \nmid q\) and \(p^{3 v_p(u,v)} \mid d\). Moreover \(9 \mid (u^2-uv+v^2)\) implies \(3 \mid \gcd(u,v)\) (since \(3 \mid (u+v)\) gives \(u^2 - uv + v^2 \equiv 3u^2 \pmod 9\)). Hence \(M_0 \mid 3 d^{2/3} \le 3 d\) and \(M_+ \mid d q_+^3\), giving
\[3\log q_+ + \log d \;\ge\; \log M_+ \;\ge\; \frac{2}{3}\log d + 2\log q - \log(3\cdot 2^{2/3}) \;\ge\; 2\log q + \frac{2}{3}\log d - \log 6.\]
Handling bad reduction: for every prime \(p \nmid 6d\), \(K_{p^e} = \{R \in F_d(\mathbb{Q}) : p^e \mid q(R)\}\) is a subgroup of \(F_d(\mathbb{Q})\), while for \(p \mid 6d\) the \(p\)-adic formal group adds at most \(v_p(6d)\) loss, i.e. \(v_p(q(P_a - P_b)) \ge \min(v_p(q_a), v_p(q_b)) - v_p(6d)\), giving \(\log\gcd(q_{a,+}, q_{b,+}) \le \log\gcd(q_a, q_b) \le \log q(P_a - P_b) + \log(6d) \le H(P_a - P_b) + c_0 + 2t\). Finally, since \(H(P) \le \frac{1}{3}\log d + \log q + c_0\), choosing \(C_0 \ge \max(10, 4 + 2c_0/\log 2)\) gives \(\frac{1}{3}t + c_0 \le \frac{1}{2} H(P)\) when \(H(P) \ge C_0 t\), so \(\ell \ge \log q \ge \frac{1}{2} H(P)\) and \(H(P) \le 2\ell\). \(\square\)

---

### Theorem 1 (Rank-Reduced Split-Pool Decoupling for Distinct Heights)

Let \(P_1,\dots,P_k \in F_d(\mathbb{Q})\) be primitive positive points with distinct canonical heights, spanning a saturated subgroup \(\Gamma\) of rank \(s \le r_d\). Let \(s_+ := \omega_{1\bmod 3}(l)\) be the number of distinct primes \(p \equiv 1 \pmod 3\) dividing \(l = \operatorname{lcm}(q_1,\dots,q_k)\). There is an absolute constant \(C > 0\) such that
\[k \;\le\; C^{s+1} + C \log\!\left(2 + \frac{\ell}{t}\right) \cdot \min\!\Bigl(e^{C(s + s_+ + 1)},\; (C\sqrt{s_+ + 1})^{s+1}\Bigr).\]
More generally, if a subset of distinct-height points has at least \(c_1 H(P_i)\) of each denominator weight \(\log q_i\) carried by a fixed prime pool \(\mathcal{P}\) of size \(W = |\mathcal{P}|\) (with \(c_1 \in (0, 1]\)), then the same bound holds with \(s_+\) replaced by \(W\) and \(C = C(c_1)\).

*Corollary.* Estimate B holds unconditionally for distinct heights whenever \(s \ll \log H\) and \(s_+ = O(s)\), or whenever \(s \ll \frac{\log H}{\log\log H}\) and \(s_+ \le (\log H)^{O(1)}\), regardless of how large \(r_d\) or \(\ell/t\) may be. Moreover, replacing \(r_d\) by \(s\) in eq. (4) of [Split primes of the multiplier and division by three](./Split%20primes%20of%20the%20multiplier%20and%20division%20by%20three.md) improves the min factor in the crossover window \(s+1 < s_+ < (s+1)^2\) to \(\exp\!\bigl(C(s+1)\log(2 + s_+/(s+1))\bigr)\).

*Proof.*
1. **Low-height regime \(H(P_i) \le Y_0 := C_0 t\) (no \(H^A\) term):** Since \(E_d\) has constant \(j\)-invariant \(j = 0\), Hindry–Silverman's theorem gives an absolute constant \(c_{\min} > 0\) such that \(H(R) \ge c_{\min} t\) for every non-torsion point \(R \in F_d(\mathbb{Q})\) (since \(H(P_i)\) are strictly distinct, \(P_i - P_j\) is non-torsion for all \(i \neq j\), so \(\|z(P_i) - z(P_j)\|^2 = H(P_i - P_j) \ge c_{\min} t\) uniformly for all \(d \ge 1\)). Euclidean ball packing in \(\mathbb{R}^s\) inside \(B(0, \sqrt{Y_0})\) at pairwise separation \(\sqrt{c_{\min} t}\) gives at most \((1 + 2\sqrt{C_0 / c_{\min}})^s \le C^{s+1}\) points with \(H(P_i) \le Y_0\). (Notice that if \(\ell = 0\), i.e., \(q_i = 1\) for all \(i\), then \(H(P_i) \le \frac{1}{3}\log d + c_0 \le C_0 t\), so there are zero points above \(Y_0\).)
2. **Dyadic shells above \(Y_0\):** Every point with \(H(P_i) > Y_0\) satisfies \(H(P_i) \le Y_0 + \ell\), so \([Y_0, Y_0 + \ell]\) is covered by at most \(1 + \log_2(1 + \ell/Y_0) \ll \log(2 + \ell/t)\) dyadic shells \([T, 2T)\) with \(T \ge Y_0\). By the Lemma, each point in \([T, 2T)\) has split denominator weight \(\sum_{p \in \mathcal{P}_+} v_p(q_i)\log p \ge \frac{1}{5} T\), where \(\mathcal{P}_+ = \{p \equiv 1 \pmod 3 : p \mid l\}\), \(|\mathcal{P}_+| = s_+\).
3. **Simplex-grid branch \(\exp(C(s+s_+ + 1))\):** Fix \(\theta = \frac{1}{20}\) and cover \([T, 2T) \subset \mathbb{R}^s\) by at most \(C_1^s\) balls of radius \(\rho\sqrt{T}\) with \(\rho = \frac{1}{4}\sqrt{\theta}\). Choose \(M = \lceil 20(s_+ + 1) \rceil\). Map each \(P_i\) in a ball \(B\) to the normalized vector \(u_{i,p} = \frac{v_p(q_i)\log p}{\log q_{i,+}} \in \Delta^{s_+ - 1}\) and integer rounded tuple \(n_{i,p} = \lfloor M u_{i,p} \rfloor\), which has \(\sum_p n_{i,p} \in [M - s_+, M]\). There are at most \(\binom{s_+ + M}{s_+} \le 2^{s_+ + M} \le e^{C(s_+ + 1)}\) buckets. Choosing \(C_0 \ge 100\) so that \(2t + c_0 \le \frac{1}{40} T\), any two points \(P_a, P_b \in B\) in the same bucket satisfy
   \[\log\gcd(q_{a,+}, q_{b,+}) \;\ge\; \frac{1}{5} T \cdot \frac{M - s_+}{M} \;\ge\; \frac{3}{20} T \;>\; 4\rho^2 T + 2t + c_0 \;\ge\; H(P_a - P_b) + 2t + c_0,\]
   contradicting the Lemma. Hence each ball contains at most \(e^{C(s_+ + 1)}\) points, giving \(e^{C'(s+s_++1)}\) points per shell.
4. **Ball–Cauchy–Schwarz branch \((C\sqrt{s_+ + 1})^{s+1}\):** Instead choose \(\theta = \frac{1}{100\sqrt{s_+ + 1}}\) and consider the cutoff \(T_1 := 4(2t + c_0)/\theta = O(t\sqrt{s_+ + 1})\).
   - For shells \([T, 2T)\) with \(T \ge T_1\), cover by at most \((C(s_+ + 1)^{1/4})^s\) balls \(B\) of radius \(\rho\sqrt{T}\) with \(\rho = \frac{1}{4}\sqrt{\theta}\), so \(4\rho^2 T + 2t + c_0 \le \frac{3}{4}\theta T < \theta T\).
     Inside \(B\), at most \(s_+\) points can have \(\max_{p \in \mathcal{P}_+} v_p(q_a)\log p \ge \theta T\) (since two such points at the same \(p\) would give \(\log\gcd(q_{a,+}, q_{b,+}) \ge \theta T\), impossible).
     On the remaining \(m'\) points \(B' \subset B\), sort \(x_1(p) \ge x_2(p) \ge \dots \ge x_{m'}(p)\) for each \(p \in \mathcal{P}_+\), where \(x_1(p) < \theta T\). Whenever \(m' > \sqrt{s_+ + 1}\), setting \(L = \lceil 10 \theta m' \rceil \in [1, m']\) gives
     \[\frac{1}{5} m' T \;\le\; \sum_{p \in \mathcal{P}_+} \sum_{j=1}^{m'} x_j(p) \;\le\; L s_+ \theta T + \frac{1}{L} \binom{m'}{2} \theta T \;\le\; (10\theta m' + 1) s_+ \theta T + \frac{m'}{20} T,\]
     since \(\sum_{a<b} \min(v_p(q_a), v_p(q_b))\log p = \sum_{j=2}^{m'}(j-1)x_j(p)\). Since \(10 s_+ \theta^2 = \frac{s_+}{1000(s_++1)} < \frac{1}{100}\), this implies \(\frac{1}{10} m' \le s_+ \theta = \frac{s_+}{100\sqrt{s_++1}}\), contradicting \(m' > \sqrt{s_+ + 1}\). Thus \(|B| \le s_+ + \sqrt{s_+ + 1} \le 2(s_+ + 1)\), giving at most \(2(s_+ + 1)(C(s_+ + 1)^{1/4})^s \le (C'\sqrt{s_+ + 1})^{s+1}\) points in shell \([T, 2T)\).
   - All points below \(T_1 = O(t\sqrt{s_+ + 1})\) are directly covered by Euclidean ball packing at separation \(\sqrt{c_{\min} t}\) in at most \((1 + 2\sqrt{T_1/(c_{\min} t)})^s \le (C'\sqrt{s_+ + 1})^{s+1}\) points.
   The same proof applies verbatim to any prime pool \(\mathcal{P}\) covering \(\ge c_1 H(P_i)\) of \(\log q_i\). \(\square\)

---

### Theorem 2 (Two-Sided Prime-Reuse Dichotomy Across Directions)

Let \(P_1,\dots,P_k \in F_d(\mathbb{Q})\) be primitive positive points with distinct canonical heights, \(l = \operatorname{lcm}(q_1,\dots,q_k)\), \(t = \log(2d)\), \(\ell = \log l\), \(H = t + 3\ell\), and \(l_g := \prod_{p \nmid 6d} p^{v_p(l)}\).

#### (2a) Low-Reuse Rank-Free Direct LCM Bound
For each prime power \(p^e \mid l\) (\(e \ge 1\)), let
\[m_{p^e} := \#\{1 \le i \le k : p^e \mid q_i\}, \qquad M_{\mathrm{lvl}} := \max_{p^e \mid l} m_{p^e}, \qquad k_0 := \#\{1 \le i \le k : q_i = 1\} \le P_d(1).\]
Then **unconditionally and completely independent of the rank \(r_d\)**:
\[\sum_{i=1}^k \log q_i \;=\; \sum_{p^e \mid l} m_{p^e} \log p \;\le\; M_{\mathrm{lvl}} \ell,\]
and consequently:
1. For arbitrary distinct-height points, \(\ell \ge \frac{(k - k_0)\log 2}{M_{\mathrm{lvl}}}\). In particular, if \(M_{\mathrm{lvl}} \le k^{1-\delta}\) and \(k \ge 2 k_0\), then \(\ell \ge \frac{\log 2}{2} k^\delta\).
2. If at most \(M_0\) points share any single denominator \(q\), then for \(k \ge 2 M_0\), \(\ell \ge \frac{k \log(k/(2 M_0))}{4 M_{\mathrm{lvl}}}\) (giving \(\ell \ge \frac{k \log(k/2)}{2 M_{\mathrm{lvl}}}\) when \(q_1,\dots,q_k\) are distinct denominators).

*Proof.* Summing \(\log q_i = \sum_{p^e \mid q_i} \log p\) over \(i = 1,\dots,k\) interchanges with \(\sum_{p^e \mid l} \log p = \ell\), giving the exact identity \(\sum_{i=1}^k \log q_i = \sum_{p^e \mid l} m_{p^e} \log p \le M_{\mathrm{lvl}} \ell\). Each point with \(q_i > 1\) contributes \(\log q_i \ge \log 2\). When at most \(M_0\) points share a denominator, summing \(\log q_i\) down from the \(M_0\)-fold multiset \(\{1,\dots,\lfloor k/M_0 \rfloor\}\) gives \(\sum \log q_i \ge M_0 \sum_{j=1}^{\lfloor k/M_0 \rfloor} \log j \ge \frac{k}{4}\log(k/(2M_0))\) for \(k \ge 2M_0\) (and for \(M_0 = 1\), \(\sum_{j=1}^k \log j \ge \frac{k}{2}\log(k/2)\) for all \(k \ge 1\)). \(\square\)

#### (2b) First-Occurrence Line-Reuse Stratification
Suppose \(s \ge 1\) (after removing cubes from \(d\), \(F_d(\mathbb{Q})_{\mathrm{tors}} = \{\mathcal{O}\}\)). Group the points \(P_i\) along saturated rational lines \(\mathbb{Z} G \subset \Gamma\). For each split prime \(p \equiv 1 \pmod 3\), \(p \nmid 6d\), let \(f_p\) be the number of distinct saturated rational lines \(\mathbb{Z} G\) on which \(p\) first occurs (i.e. \(p \mid q([j]G)\) and \(p \nmid q([a]G)\) for \(1 \le a < j\)) at some point \(P_i = [j]G\) in our collection, and set \(s_m := \#\{p : f_p \ge m\}\) for any integer threshold \(m \ge 1\). Then
\[k \;\le\; C^{s+1} + C \frac{(m-1)\ell}{t} + C\log\!\left(2 + \frac{\ell}{t}\right) \cdot \min\!\Bigl(e^{C(s + s_m + 1)},\; (C\sqrt{s_m + 1})^{s+1}\Bigr).\]
If at most \(M_0\) points share a denominator, the middle term tightens to \(2 M_0 + C \frac{(m-1)\ell}{\log(2 + (m-1)\ell/M_0)}\). In particular, setting \(m = 2\) shows that **non-reused first-occurrence primes (\(f_p = 1\)) contribute at most \(O(\ell/t) \le O(H)\) points unconditionally in arbitrary rank**.

*Proof.* Points with \(H(P_i) \le C_0 t\) number at most \(C^{s+1}\) by Theorem 1. By [Which shorter points can cover a denominator](./Which%20shorter%20points%20can%20cover%20a%20denominator.md) (first-occurring split-prime power weight on a rational line, eqs. on lines 63–72), every point \(P_i = [j]G\) with \(H(P_i) > C_0 t\) receives weight \(\ge c_0 H(P_i)\) from primes \(p \equiv 1 \pmod 3\), \(p \nmid 6d\) that first occur on line \(\mathbb{Z}G\) at index \(j\). Split the high points into:
- \(\mathcal{K}_{\mathrm{priv}}(m)\): those receiving at least \(\frac{c_0}{2} H(P_i)\) weight from first-occurring primes with \(f_p \le m - 1\). Since a prime \(p\) can first occur at most **once** per line, each \(p\) with \(f_p \le m-1\) appears at most \(m-1\) times in \(\sum_{P_i \in \mathcal{K}_{\mathrm{priv}}(m)}\), each time with weight \(v_p(q_i)\log p \le v_p(l)\log p\). Summing gives \(\frac{c_0}{2}\sum_{P_i \in \mathcal{K}_{\mathrm{priv}}(m)} H(P_i) \le (m-1)\ell\), yielding both \(|\mathcal{K}_{\mathrm{priv}}(m)| \le \frac{2(m-1)\ell}{c_0 C_0 t}\) and the denominator-multiplicity refinement via (2a).
- \(\mathcal{K}_{\mathrm{shared}}(m)\): the remainder, which receive weight \(\ge \frac{c_0}{2} H(P_i)\) from the pool \(\mathcal{P}_{\ge m} = \{p : f_p \ge m\}\) of size \(s_m\), bounded directly by the pool form of Theorem 1. \(\square\)

#### (2c) High-Reuse Coincidence Collapse (Rank-Free & Conditional 2-Point Vojta)
For each \(p^e \mid l_g\), let \(I_{p^e}(\Gamma) = [\Gamma : \Gamma \cap K_{p^e}]\) and \(f_{p,e,0} = m_{p^e}/k\). Let \(\bar{H} = \frac{1}{k}\sum_{i=1}^k H(P_i)\) and \(\bar{z} = \frac{1}{k}\sum_{i=1}^k z(P_i) \in \Gamma_{\mathbb{R}}\). Then **unconditionally and rank-freely**:
\[\log k \;\le\; 2(\bar{H} - \|\bar{z}\|^2) - \frac{1}{3}\log d - \sum_{p^e \mid l_g} (\log p)\!\left(f_{p,e,0}^2 + \frac{(1 - f_{p,e,0})^2}{I_{p^e}(\Gamma) - 1}\mathbf{1}_{I_{p^e}(\Gamma) \ge 2}\right) + \log\log(6dl) + O(1) + \frac{\ell + t}{k}.\]
Hence whenever high prime reuse (or centroid clustering) satisfies \(\sum_{p^e \mid l_g} (\log p) f_{p,e,0}^2 \ge 2(\bar{H} - \|\bar{z}\|^2) - \frac{1}{3}\log d - A\log H\), we obtain \(k \ll H^{1+A}\) **uniformly in all ranks**. Conditionally under the 2-point blowup Vojta triple-coincidence bound of [Counting heights by coincidences of three reductions](./Counting%20heights%20by%20coincidences%20of%20three%20reductions.md) (eqs. (1)–(3)), if
\[I_3 \;\ge\; \sum_{p^e \mid l_g} (\log p) f_{p,e,0}^3 \;\ge\; \delta Y \qquad (Y = \max_i H(P_i)),\]
then \(k = O_\delta(1)\); in particular, by Hölder's inequality \(\sum (\log p) f_{p,e,0}^3 \ge (\sum (\log p) f_{p,e,0})^3 / \ell_g^2\), having average reuse fraction \(\bar{\ell}_g \ge \theta \ell\) with \(\ell \le C Y\) forces \(k = O_{\theta,C}(1)\).

*Proof.* By the parallelogram/variance identity in \(\Gamma_{\mathbb{R}}\), \(\frac{1}{k^2}\sum_{i,j=1}^k H(P_i - P_j) = 2(\bar{H} - \|\bar{z}\|^2)\). For every off-diagonal pair \(i \neq j\), \(P_i - P_j \neq \mathcal{O}\) has
\[H(P_i - P_j) \;\ge\; \frac{1}{3}\log d - c_0 + \sum_{p^e \mid l_g} (\log p)\mathbf{1}_{P_i \equiv P_j \pmod{K_{p^e}}} + \sum_{\substack{p \le k \\ p \nmid 6dl}} (\log p)\mathbf{1}_{P_i \equiv P_j \pmod{K_p}},\]
since the moduli \(p^e \mid l_g\) and \(p \nmid 6dl\) are disjoint. Averaging over all \((i,j) \in \{1,\dots,k\}^2\):
- Each \(p^e \mid l_g\) has identity coset density \(f_{p,e,0}\) and total mass \(1 - f_{p,e,0}\) across the remaining \(I_{p^e} - 1\) cosets, so Cauchy–Schwarz gives pair-coincidence probability \(\ge f_{p,e,0}^2 + \frac{(1 - f_{p,e,0})^2}{I_{p^e}-1}\mathbf{1}_{I_{p^e}\ge 2}\).
- Each auxiliary prime \(p \le k\) with \(p \nmid 6dl\) has \(I_p(\Gamma) \le |E_d(\mathbb{F}_p)| \le p + 1 + 2\sqrt{p}\) (Hasse bound), so Cauchy–Schwarz across all cosets gives coincidence probability \(\ge (p + 1 + 2\sqrt{p})^{-1}\). By Mertens' theorem and \(\omega(6dl) \ll \log(6dl)\), summing \(\frac{\log p}{p+1+2\sqrt{p}}\) over \(p \le k\), \(p \nmid 6dl\) yields \(\log k - \log\log(6dl) - O(1)\).
- Subtracting the \(k\) diagonal pairs \((i,i)\) contributes at most \(\frac{1}{k}\bigl(\frac{1}{3}\log d + \ell + \sum_{p\le k}\log p\bigr) \le \frac{\ell + t}{k} + O(1)\). Rearranging completes the proof. \(\square\)

---

### Theorem 3 (Uniform Rank-Free Local-Image Weight Bound & High-Shell Cauchy–Schwarz Closure)

Let \(P_1,\dots,P_k \in F_d(\mathbb{Q})\) be primitive positive points with distinct canonical heights, \(Y := \max_i H(P_i)\), and \(s = \operatorname{rank}(\Gamma) \le r_d\).

#### (3a) Uniform Rank-Free Local-Image Weight Bound
For every threshold \(K \ge 1\) (with \(s \ge 1\)), setting \(s_0 := \min\!\bigl(s,\, \max(1, \lceil\sqrt{\log_2(2K)}\rceil)\bigr)\),
\[\sum_{\substack{p^e,\, p \nmid 6d \\ I_{p^e}(\Gamma) \le K}} \log p \;\le\; \begin{cases} K \exp\!\bigl(O(\sqrt{\log(2K)})\bigr)(Y + 1) & \text{if } s \ge \lceil \sqrt{\log_2(2K)} \rceil, \\[6pt] C^{s+1} K^{1 + 2/s} (Y + 1) & \text{if } 1 \le s < \lceil \sqrt{\log_2(2K)} \rceil, \end{cases}\]
with absolute constants independent of \(d\) and of the Mordell–Weil regulator \(\operatorname{Reg}(\Gamma)\).

*Proof.* Choose \(s_0\) \(\mathbb{Z}\)-linearly independent points \(Q_1,\dots,Q_{s_0} \in \{P_1,\dots,P_k\}\), so \(H(Q_j) \le Y\), and let \(B := \lfloor K^{1/s_0} \rfloor + 1 > K^{1/s_0}\). Since the box \(\mathcal{B} = \{\sum_{j=1}^{s_0} b_j Q_j : 0 \le b_j \le B - 1\}\) has \(|\mathcal{B}| = B^{s_0} > K\), every prime power \(p^e\) (\(p \nmid 6d\)) with \(I_{p^e}(\Gamma) \le K\) forces two distinct points \(R_1, R_2 \in \mathcal{B}\) into the same coset of \(\Gamma \cap K_{p^e}\). Thus \(p^e \mid q(W)\) for \(W = R_1 - R_2 = \sum_{j=1}^{s_0} a_j Q_j \neq \mathcal{O}\) with \(|a_j| \le B - 1\). Counting up to sign gives at most \(\frac{1}{2}(2B-1)^{s_0}\) nonzero points \(W\), each having \(\log q(W) \le H(W) + c_0 \le s_0^2 (B-1)^2 Y + c_0\) by the triangle inequality for \(\|\cdot\| = \sqrt{H(\cdot)}\). Substituting \(B - 1 \le K^{1/s_0}\) yields \((2B-1)^{s_0} s_0^2 (B-1)^2 \le K \exp(O(\sqrt{\log(2K)}))\) when \(s_0 = \lceil\sqrt{\log_2(2K)}\rceil\) (since \(K^{1/s_0} \le 2^{\sqrt{\log_2(2K)}}\) and \((1 + \frac{1}{2 K^{1/s_0}})^{s_0} \le e^{O(\sqrt{\log(2K)})}\)), and \(\le C^{s+1} K^{1 + 2/s}\) when \(s_0 = s\). \(\square\)

#### (3b) High-Shell Cauchy–Schwarz Closure Without \(\chi_{\mathrm{ball}}\) or \(F_A(l)\)
For **every** cutoff \(K \ge 1\), the number of distinct-height positive points above height \(T_0(K) := \max(C_0 t,\, \ell / K)\) satisfies
\[\#\left\{1 \le i \le k : H(P_i) \ge \max\!\left(C_0 t,\, \frac{\ell}{K}\right)\right\} \;\le\; C K \log(2K) \left(C\sqrt{K}\right)^s,\]
with **no** ball-covering factor \(\chi_{\mathrm{ball}}\) and **no** \(F_A(l)\) factor. In particular, whenever \(s \log(2 + K) \ll \log H\) (for example \(K = (\log H)^c\) and \(s \ll \frac{\log H}{\log\log H}\), with arbitrarily large \(\omega(l)\)), the upper strip \(H(P_i) \ge \max(C_0 t, \ell/K)\) contains at most \(H^{O(1)}\) distinct-height points.

*Proof.* Because every point with \(H(P_i) \ge C_0 t\) satisfies \(H(P_i) \le 2\ell\) (Lemma), the region \([T_0(K), 2\ell]\) is covered by \(O(\log(2K))\) dyadic shells \([T, 2T)\) with \(T \le 2\ell\).
- **Case A (\(T \ge 8\sqrt{(2t + c_0) \ell}\)):** Put \(\theta := \frac{T}{32\ell} \in [\frac{1}{32 K}, \frac{1}{16}]\) and cover \([T, 2T) \subset \mathbb{R}^s\) by at most \((C/\sqrt{\theta})^s \le (C\sqrt{K})^s\) balls \(B\) of radius \(\rho\sqrt{T}\), \(\rho = \frac{1}{4}\sqrt{\theta}\). Inside any ball \(B\) of \(m_B\) points \(P_a\), every pair \(a \neq b\) satisfies \(\log\gcd(q_a, q_b) \le H(P_a - P_b) + 2t + c_0 \le 4\rho^2 T + 2t + c_0 \le \frac{1}{4}\theta T + \frac{1}{2}\theta T < \theta T\) (using \(2t + c_0 \le \frac{T^2}{64\ell} = \frac{1}{2}\theta T\)). Meanwhile, for \(T \ge C_0 t\), \(\frac{1}{2} T \le \log q_a \le 2.1 T\). Applying Cauchy–Schwarz to \(c_{p^e} = \sum_{a \in B} \mathbf{1}_{p^e \mid q_a}\) gives
  \[\frac{1}{4} m_B^2 T^2 \;\le\; \left(\sum_{a \in B} \log q_a\right)^2 \;\le\; \ell \left(\sum_{a \in B} \log q_a + 2 \sum_{a < b} \log\gcd(q_a, q_b)\right) \;\le\; \ell\left(2.1 m_B T + m_B(m_B - 1)\theta T\right).\]
  Since \(\ell \theta = \frac{T}{32}\), we obtain \(\frac{7}{32} m_B^2 T^2 \le 2.1 m_B \ell T\), hence
  \[m_B \;\le\; \frac{32 \ell}{3 T} \;\le\; 11 K.\]
  Multiplying by \((C\sqrt{K})^s\) per shell across \(O(\log(2K))\) shells yields \(O(K\log(2K)(C\sqrt{K})^s)\).
- **Case B (\(T < 8\sqrt{(2t + c_0) \ell}\)):** This range is nonempty only if \(8\sqrt{(2t + c_0) \ell} > \ell/K\), which forces \(\ell < 64 (2t + c_0) K^2\) and \(T < 64 (2t + c_0) K\). Because \(t = \log(2d) \ge \log 2\) for all \(d \ge 1\), \(2t + c_0 \le C_1 t\), so Euclidean ball packing at pairwise separation \(\sqrt{c_{\min} t}\) bounds ALL distinct-height points with \(H(P_i) \le 64 (2t + c_0) K\) by \((1 + 2\sqrt{64 C_1 K/c_{\min}})^s \le (C\sqrt{K})^s\). \(\square\)

---

## 3. Verification Summary

The Node.js `BigInt` script [check_direct_lcm_reuse.mjs](../code/check_direct_lcm_reuse.mjs) verifies:
- Exact arithmetic on \(F_{1729}\) (15 certified distinct heights in \(|i|,|j|\le 4\), 11 rational directions), \(F_{37}\) (12 distinct heights, 9 directions), and \(F_{19}\) (13 distinct heights, 12 directions).
- Exact level-reuse identity \(\sum \log q_i = \sum m_{p^e} \log p\), Theorem 2(a) lower bound \(\ell_{\mathrm{sub}} \ge \sum \log q / M_{\mathrm{lvl}}\), and first-occurrence line-reuse multiplicity \(f_p\).
- Theorem 3(a) independent-pair difference-box bound (`B = 3, s0 = 2, K = 8`) on all three twists.
- Theorem 3(b) high-shell Cauchy–Schwarz inequality on \(F_{1729}\) in \([49.25, 98.51)\).
- The `Estimate B` Theorem 4(2b) audit showing \((r-3)/4 > 2r/9 + 1/3\) for \(r \ge 40\) and the corrected `q_req` scaling keeping \(k < \ell\) at \(r = 50\).

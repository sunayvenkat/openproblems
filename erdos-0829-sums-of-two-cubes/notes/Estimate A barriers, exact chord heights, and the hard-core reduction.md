# Estimate A barriers, exact chord heights, and the hard-core reduction

This note records a rigorous structural audit of **Estimate A** of Erdős #829 (`P_d(q) \le C(\log 2N)^A` uniformly in cube-free `d` and `q \ge 1`) on its unresolved balanced square-free all-split `q=1` hard core (`h \gg \log\log N` split primes all below `N^{0.42265}`, nearly full Selmer and reciprocity rank `r_d \approx 2h`, no Runge clusters, best current bound `\exp(0.312417 h)` in [ternary projections](ternary%20projections%20for%20primitive%20cube%20pairs.md)).

Rather than claiming an unproved resolution of Estimate A (which unconditionally remains open: even GRH + BSD only reaches `\exp(0.214709 h)` when `h \asymp \log N / \log\log N` and is vacuous at `h \asymp (\log\log N)^2`, while disproving Estimate A would refute Lang–Vojta in [high-rank.md](high-rank.md)), we prove **two sharp invariant no-go theorems** explaining why every existing lattice, spherical, ternary, and binary-Sidon invariant stops short of `\exp(O(\log h))`, establish an **exact universal cubic-height & chord-denominator law**, and audit the **exact symmetrized 2-variable Delsarte LP** on `S^{2h-1} \times \mathbb{F}_3^h`.

---

## 1. The Barnes–Wall Lattice Height-Shell Barrier

In the canonical-height embedding `P \mapsto v_P \in \Lambda \otimes \mathbb{R} \cong \mathbb{R}^{r_d}` (`H(P) := 3\hat{h}_{\mathrm{Silv}}(P) = \|v_P\|^2`), every pure Mordell–Weil height-shell criterion in [Four primitive points](Four%20primitive%20points%20and%20their%20signed%20halves.md), [height-root-spherical-code](height-root-spherical-code.md), and [Rank-two projections](Rank-two%20projections%20and%20division%20indices%20of%20primitive%20pairs.md) (which already constructs a `\Delta_{2u}` saturation counterexample on `s^{1/2-\varepsilon}`-subsets) enforces:

1. **Thin height shell:** `L \le \|v_P\|^2 \le L + D`, where `D = \frac{1}{12}\log(27/16)` and `L = \frac{1}{3}\log N - O(1)`.
2. **Global non-torsion height gap:** `\|w\|^2 \ge L` for every `w \in \Lambda \setminus \{0\}`.

Notice that (1) and (2) automatically enforce bilateral `60^\circ` separation (`|\langle v_P, v_Q\rangle| \le \frac{1}{2} L` at `\|v_P\|^2 = L`), `4`-point `2`-saturation (`H((P_1+P_2-P_3-P_4)/2) \ge L` whenever non-torsion), `3`-point `3`-saturation, and `k`-division saturation for all `k \ge 2`.

**Theorem 1 (Barnes–Wall lattice barrier).** *For every `h \ge 4`, let `m = \lfloor \log_2(2h) \rfloor \ge 3`. Scaling the Barnes–Wall lattice `\mathrm{BW}_{2^m} \subset \mathbb{R}^{2^m}` so its minimum nonzero squared norm is `L` and embedding it isometrically into `\mathbb{R}^{2h}` produces a discrete rank-`2h` lattice `\Lambda` satisfying (1) and (2) (with equality `\|v_P\|^2 = L`) whose set of distinct projective minimal vectors `\pm v_P` has cardinality*
$$M_{\mathrm{BW}}(h) = \frac{1}{2}\prod_{j=1}^m (2^j + 2) > 2^{\frac{m(m+1)}{2} - 1} > \frac{1}{2} h^{1/2} \exp\!\Big(\frac{\log 2}{2}(\log_2 h)^2\Big).$$
*In particular, when `h \ge \exp(\sqrt{\log\log N})` (and notably at `h \asymp \log N / \log\log N`), `M_{\mathrm{BW}}(h)` grows super-polylogarithmically in `\log N`, violating `(\log N)^A` for every absolute constant `A > 0`.*

*Proof.* By the Conway–Sloane kissing formula for the Barnes–Wall family (`\mathrm{BW}_4 \cong D_4` gives `24`, `\mathrm{BW}_8 \cong E_8` gives `240`, `\mathrm{BW}_{16} = \Lambda_{16}` gives `4320`, `\mathrm{BW}_{32}` gives `146880`), `|\min(\mathrm{BW}_{2^m})| = \prod_{j=1}^m (2^j + 2)`. Projective equivalence `v \sim -v` divides by `2`. For every pair `v_i \ne \pm v_j` of minimal vectors, `v_i \pm v_j \in \Lambda \setminus \{0\}` implies `\|v_i \pm v_j\|^2 \ge L`, hence `|\langle v_i, v_j \rangle| \le L/2`. Likewise any integral combination `\sum c_a v_{i_a} \in k\Lambda` that is nonzero gives `w = k^{-1}\sum c_a v_{i_a} \in \Lambda \setminus \{0\}`, hence `\|w\|^2 \ge L`. Since `m = \lfloor \log_2(2h) \rfloor > \log_2 h`, `\prod_{j=1}^m (2^j + 2) > 2^{m(m+1)/2}` yields the stated lower bound. `\square`

*(Scope remark: `\mathrm{BW}_{2^m}` carries large additive energy `E \sim M^3 / 2^m`, which is separately excluded only when `E \approx M^3` by [additive-structure.md](additive-structure.md), and does not encode the ternary `c_P` residue vectors. Both are addressed together in Theorem 2.)*

---

## 2. The Joint Spherical–Ternary–Sidon Gilbert–Varshamov Barrier

To test whether combining all currently used pairwise and tuple invariants can avoid an exponential blowup in `h`, fix `h \equiv 0 \pmod 3` and consider the product invariant space
$$\mathcal{X}_h := S^{2h-1} \times \mathcal{T}_h' \times \mathbb{F}_2^{2h},$$
where `\mathcal{T}_h' \subset \{0, \pm 1\}^h` is the constant-composition ternary shell consisting of vectors with `h/3` entries equal to `0`, `h/3 + 1` equal to `+1`, and `h/3 - 1` equal to `-1` (so exact Hamming weight `w(c) = 2h/3` and `\sum c_j \equiv 2 \not\equiv 0 \pmod 3`, ensuring `\mathbb{F}_3\text{-span}(\mathcal{T}_h') = \mathbb{F}_3^h`), and `V(z) = 1 - \frac{3}{2h} w(z)`.

Define the exact ternary Kullback–Leibler rate function for `v \in (0, 1)`:
$$I_V(v) := D_{\mathrm{KL}}\!\Big(\frac{1 + 2v}{3} \,\Big\|\, \frac{1}{3}\Big) = \sup_{t \ge 0}\Big(t v - \log\Big(\frac{1}{3} e^t + \frac{2}{3} e^{-t/2}\Big)\Big),$$
and define the joint Gilbert–Varshamov exponent
$$c_{\mathrm{GV}} := \min\!\Big(\log(4/3),\; \inf_{y \in [0, 1/2]} \big(-\log(1 - y^2) + I_V(\tfrac{1}{2} - y)\big)\Big).$$

Solving the exact stationarity equation `\frac{3y}{1 - y^2} = \log\!\big(\frac{4(1-y)}{1+2y}\big)` gives
$$y_* = 0.2328971416\ldots, \qquad v_* = \tfrac{1}{2} - y_* = 0.2671028584\ldots, \qquad c_{\mathrm{GV}} = 0.1228223283\ldots$$

**Theorem 2 (Exponential Gilbert–Varshamov barrier).** *For every `\varepsilon > 0` and all sufficiently large `h \equiv 0 \pmod 3`, there exists a subset `A \subset \mathcal{X}_h` of exponential size `|A| \ge \exp((c_{\mathrm{GV}} - \varepsilon) h)` satisfying simultaneously:*
1. *(Bilateral `60^\circ` packing)* `|\langle u_P, u_Q \rangle| \le \frac{1}{2}` for all `P \ne Q \in A`;
2. *(Signed height-root–ternary inequalities)* `\langle u_P, u_Q \rangle + V(c_P - c_Q) \le \frac{1}{2}` and `-\langle u_P, u_Q \rangle + V(c_P + c_Q) \le \frac{1}{2}` for all `P \ne Q \in A`;
3. *(Full ranks and balanced ternary weight)* `w(c_P) = 2h/3` for all `P \in A`, `\operatorname{rank}_{\mathbb{F}_3}\{c_P\} = h`, and `\operatorname{rank}_{\mathbb{F}_2}\{b_P\} = 2h`;
4. *(Cap-set / `3`-saturation avoidance)* no distinct triple satisfies `c_1 \pm c_2 \pm c_3 = 0` in `\mathbb{F}_3^h`;
5. *(Binary `4`-Sidon / trivial energy)* no `4`-tuple with `\{b_1, b_2\} \ne \{b_3, b_4\}` satisfies `b_1 + b_2 + b_3 + b_4 = 0` in `\mathbb{F}_2^{2h}`.

*Proof.* Set `M = \lfloor \exp((c_{\mathrm{GV}} - \varepsilon)h)\rfloor` and draw `N_0 = 2M` elements i.i.d. uniformly from `\mathcal{X}_h`.
- On `S^{2h-1}`, `\mathbb{P}(|\langle u_1, u_2\rangle| > y) \le C h (1 - y^2)^h` for `y \in (0, 1)`. Taking `y = 1/2` gives `\le C h (3/4)^h` (`-\log(3/4) = \log(4/3) = 0.287682\ldots > c_{\mathrm{GV}}`).
- For `(c_1, c_2)` uniform on `\mathcal{T}_h'`, the joint empirical matrix `(n_{ab})_{a,b \in \mathbb{F}_3}` of coordinate pairs has fixed row and column marginals `(1/3 + O(1/h), 1/3 + O(1/h), 1/3 + O(1/h))`. By Sanov's theorem / Stirling approximation, the probability that `V(c_1 - c_2) \ge v` (`\sum_a p_{aa} \ge \alpha = \frac{1+2v}{3}`) is governed by `\min D_{\mathrm{KL}}(P \,\|\, U_3 \otimes U_3)` subject to those marginals, attained at the doubly-stochastic matrix `p_{aa} = \alpha/3`, `p_{ab} = (1-\alpha)/6` (`a \ne b`), which equals `D_{\mathrm{KL}}(\alpha \,\|\, 1/3) = I_V(v)`. The same bound holds for `V(c_1 + c_2)` by symmetry of `\mathcal{T}_h'` up to `O(1/h)` marginal shift. Integrating against `\mathbb{P}(Y > 1/2 - v)` over the `h+1` discrete levels of `V` gives `\mathbb{P}(\pm Y + V(c_1 \mp c_2) > 1/2) \le \mathrm{poly}(h) \exp(-c_{\mathrm{GV}} h)`.
- For `3`-sums in `\mathcal{T}_h'`, fixing `c_1, c_2` and a sign choice `\pm` uniquely specifies `c_3`, so `\mathbb{P}(c_1 \pm c_2 \pm c_3 = 0) \le 4 / |\mathcal{T}_h'| = O(h \cdot 3^{-h})`. Since `2(c_{\mathrm{GV}} - \varepsilon) < \log 3 = 1.098612\ldots` (`c_{\mathrm{GV}} < \frac{1}{2}\log 3 = 0.549306\ldots`), the expected number of bad triples is `o(M)`.
- For `4`-sums in `\mathbb{F}_2^{2h}`, any `4`-tuple with `\{1,2\} \ne \{3,4\}` has three or four distinct indices and probability `2^{-2h}`, giving `O(N_0^4 2^{-2h}) = o(M)` since `3 c_{\mathrm{GV}} < 2 \log 2` (`c_{\mathrm{GV}} < \frac{2}{3}\log 2 = 0.462098\ldots`).

Deleting one vertex from each bad pair, bad triple, and bad quadruple leaves at least `M` survivors. Finally, `N_0` uniform draws miss any fixed proper subspace of `\mathbb{F}_2^{2h}` or `\mathbb{F}_3^h` with probability `\le 2^{2h} 2^{-N_0} + 3^h (2/3)^{N_0} = o(1)` (since no proper hyperplane of `\mathbb{F}_3^h` contains more than `2/3` of `\mathcal{T}_h'`), and deleting `o(M)` elements preserves full ranks for large `h`. `\square`

**Consequence:** No refinement of `(u_P, c_P, b_P)` height-root, ternary, cap-set, or binary-`4`-Sidon bounds can beat `\exp(0.122822\, h)` without incorporating genuinely global arithmetic structure beyond `\mathcal{X}_h`.

---

## 3. Exact Cubic Duplication GCD, Uniform Height Identity, and Chord Duality

Turning to the arithmetic geometry of `E_N: X^3 + Y^3 = N Z^3` for cube-free `N`, we refine the `\mathbb{P}^1` slope estimate in [primitive pairs and the height regulator](primitive%20pairs%20and%20the%20height%20regulator.md) (`\gcd \in \{1, 3\}` with error `\frac{\log 6}{3\cdot 4^k}` in `3\hat{h}`) to an exact `3`-coordinate projective cubic height `h_{\mathbb{P}^2}([A:B:C]) := \log\max(|A|, |B|, N^{1/3} C)` (`\gcd(A,B,C)=1`, `C > 0`) without local Néron height decompositions.

Recall the projective duplication map `[2][A:B:C] = [X : Y : Z]`:
$$X = -B(2A^3 + B^3), \qquad Y = A(A^3 + 2B^3), \qquad Z = (A^3 - B^3) C.$$

**Theorem 3 (Universal duplication gcd and projective height identity).** *Let `N \ge 1` be cube-free and `[A : B : C] \in E_N(\mathbb{Q})` be primitive (`\gcd(A,B,C)=1, C>0`) with `[2][A:B:C] \ne O`. Then:*
1. `\gcd(X, Y, Z) \in \{1, 3\}`.
2. *Writing `X = -B(N C^3 + A^3)` and `Y = A(N C^3 + B^3)`, one has `X + Y = (A - B)^3(A + B)` and*
   $$1 \le \frac{\max(|X|, |Y|, N^{1/3}|Z|)}{\max(|A|, |B|, N^{1/3} C)^4} \le 3.$$
3. *Consequently, globally and uniformly in `N` and `R \in E_N(\mathbb{Q})`,*
   $$\big| 3\,\hat{h}_{\mathrm{Silv}}(R) - \log \max(|A|, |B|, N^{1/3} C) \big| \le \frac{\log 3}{3} = 0.366204\ldots$$

*Proof.* (1) Any prime `p \mid \gcd(A, B)` satisfies `p^3 \mid N C^3`, forcing `p \mid C` since `N` is cube-free, contradicting `\gcd(A, B, C) = 1`; thus `\gcd(A, B) = 1`. Suppose `p \mid \gcd(X, Y, Z)`. If `p \mid A`, then `p \nmid B` and `p \mid X = -B(N C^3 + A^3)` yields `p \mid N C^3 = A^3 + B^3`, forcing `p \mid B`, contradiction. Hence `p \nmid AB`. Then `p \mid X` and `p \mid Y` force `p \mid N C^3 + A^3` and `p \mid N C^3 + B^3`. Adding gives `p \mid 2 N C^3 + A^3 + B^3 = 3 N C^3`. If `p \ne 3`, `p \mid N C^3` and `p \mid N C^3 + A^3` imply `p \mid A`, contradiction. If `p = 3` and `9 \mid \gcd(X, Y, Z)`, adding gives `9 \mid 3 N C^3 \implies 3 \mid N C^3`, hence `3 \mid A`, contradiction. Thus `\gcd(X, Y, Z) \in \{1, 3\}`.

(2) Normalize by `M_0 = \max(|A|, |B|, N^{1/3} C)` (`u = A/M_0`, `v = B/M_0`, `w = N^{1/3} C/M_0`, `u^3 + v^3 = w^3 \ge 0`). Clearly `|X|, |Y|, N^{1/3}|Z| \le 3 M_0^4`. For the lower bound `\ge 1`:
- If `w = 1`, then `u, v \in [0, 1]` and assuming `u^3 = t \in [0, 1/2]` by symmetry gives `v(2u^3 + v^3) = (1 - t)^{1/3}(1 + t) \ge 1`, since `(1 - t)(1 + t)^3 - 1 = t(2 - 2t^2 - t^3) \ge 0` on `[0, 1/2]`.
- If `|v| = 1` (by symmetry `v = 1`, `u \in [-1, 0]`, writing `s = -u^3 \in [0, 1]`): for `s \in [0, 4/5]`, `N^{1/3}|Z|/M_0^4 = (1+s)(1-s)^{1/3} \ge 1` since `(1+s)^3(1-s) - 1 = s(2 - 2s^2 - s^3) > 0`; for `s \in [4/5, 1]`, `|Y|/M_0^4 = s^{1/3}(2 - s) \ge 1` since `g(s) = s(2-s)^3` decreases on `[1/2, 1]` to `g(1) = 1`.

(3) Dividing by `\gcd(X, Y, Z) \in \{1, 3\}` gives `|4^{-1} h_{\mathbb{P}^2}([2]R) - h_{\mathbb{P}^2}(R)| \le \frac{\log 3}{4}`. Telescoping `4^{-k} h_{\mathbb{P}^2}([2^k]R)` yields `|h_D(R) - h_{\mathbb{P}^2}(R)| \le \frac{\log 3}{3}`, where `h_D(R) = \lim_{k\to\infty} 4^{-k} h_{\mathbb{P}^2}([2^k]R)`. Since `\mathcal{O}_{\mathbb{P}^2}(1)|_{E_N} \sim 3[O]` while the Weierstrass `x`-map `x = 12 N C / (A + B)` has degree `2`, `h_D(R) = \frac{3}{2} \hat{h}_W(x(R)) = 3\hat{h}_{\mathrm{Silv}}(R)`. `\square`

**Corollary 3.1 (Chord-denominator and short-arc duality, and its scale barrier).** *For balanced primitive pairs `P = (a_1, b_1)`, `Q = (a_2, b_2)` (`q=1`, `N` square-free) with `\epsilon N^{1/3} \le a_i \le b_i - \epsilon N^{1/3}`, writing `P + Q = [A_+ : B_+ : C_+]` in lowest terms, `F_+(P, Q) = s^3 - t^3` (`s = (a_2 - a_1)/g_+`, `t = -(b_2 - b_1)/g_+`, `g_+ = \gcd(a_2 - a_1, b_2 - b_1)`), one has `|F_+(P, Q)| = C_+ \cdot 3^\eta \gcd(N, \Delta_{P,Q})` (`\eta \in \{0, 1\}`), and `|A_+|, |B_+| \le C_\epsilon N^{1/3} C_+`. Whenever `|a_1 - a_2| \le N^{1/3 - \delta}` or `g_+ \ge N^\gamma`, this tightens the height-root coupling (for balanced prime sizes where `V_N = V`) to*
$$y_{PQ} + V_N(c_P - c_Q) \le \frac{1}{2} - \frac{9}{2}(\delta + \gamma) + O_\epsilon\!\Big(\frac{1}{\log N}\Big).$$
*Proof & Obstruction.* Because `a_1, a_2 \le b_i - \epsilon N^{1/3}`, `s/t = (b_1^2 + b_1 b_2 + b_2^2)/(a_1^2 + a_1 a_2 + a_2^2) \ge 1 + c\epsilon`, so Vieta's third intersection `[A_3 : B_3 : F_+]` has `|A_3 / F_+|, |B_3 / F_+| \le C_\epsilon N^{1/3}` uniformly. Applying Theorem 3 gives `3\hat{h}_{\mathrm{Silv}}(P+Q) = \frac{2}{3}\log N (1 + y_{PQ}) + O(1) \le \frac{1}{3}\log N + \log C_+ + O_\epsilon(1)`. Substituting `C_+ \le |F_+| / \gcd(N, \Delta_{P,Q}) \ll N^{1 - 3(\delta+\gamma)} / \gcd(N, \Delta_{P,Q})` and `\log\gcd(N,\Delta_{P,Q})/\log N = \frac{1}{3} + \frac{2}{3} V_N(c_P - c_Q)` gives `y_{PQ} + V_N(c_P - c_Q) \le \frac{1}{2} - \frac{9}{2}(\delta + \gamma) + O_\epsilon(1/\log N)`. However, covering `[0, N^{1/3}]` by short arcs of width `N^{1/3 - \delta}` requires `N^\delta = \exp(\delta \log N)` intervals, which stays `\exp(o(h))` only for `\delta = o(h/\log N) = o(1)` when `h \le \log N / \log\log N`, and `g_+ = O(1)` suffices outside isolated pairs (even `1801049058342701083` has `g_- = 6353 = N^{0.208}` on one pair while half its pairs have `g \le 11`). `\square`

---

## 4. Exact 2-Variable Delsarte LP Audit & Minimal Hard-Core Reduction

By symmetrizing any configuration `A = \{(u_P, c_P)\} \subset S^{2h-1} \times \mathbb{F}_3^h` to `A^\pm = \{(\pm u_P, \pm c_P)\}` of size `2|A|`, the two signed constraints `y + V(c_P - c_Q) \le 1/2` and `-y + V(c_P + c_Q) \le 1/2` (together with `(-u_P, -c_P)` vs `(u_P, c_P)`, where `y = -1`, `V(2c_P) \le 1`, so `y + V \le 0`) collapse into the **single 2-variable packing domain**
$$\Omega := \big\{ (y, d) \in [-1, 1/2] \times \{0, \dots, h\} : y + \big(1 - \tfrac{3d}{2h}\big) \le \tfrac{1}{2} \big\}.$$
Every polynomial `F(y, d) = \sum_{k,m \ge 0} f_{k,m} P_k^{(2h)}(y) Q_m^{(h)}(d)` with normalized Gegenbauer `P_k^{(2h)}(1)=1`, ternary Krawtchouk `Q_m^{(h)}(0)=1`, `f_{k,m} \ge 0`, `f_{0,0}=1`, and `F \le 0` on `\Omega` gives an unconditional upper bound `|A| \le \frac{1}{2}\sum_{k,m} f_{k,m}`.

Evaluating this exact 2-variable Delsarte LP via simplex optimization in [check_estimate_a_barriers.mjs](../code/check_estimate_a_barriers.mjs) (comparing against the 1-variable `S^{2h-1}` cap bound `S(0.5)` whose asymptotic limit is `2\mathrm{kl}(1/2) = 0.556477\ldots`) gives:
- `h = 6`: `2`-var rate `0.9831` vs `S(0.5)` rate `1.0936` (excess above `S(0.5)` finite-size overhead `0.4460`);
- `h = 9`: `2`-var rate `0.8600` vs `S(0.5)` rate `1.0107` (excess `0.4058`);
- `h = 12`: `2`-var rate `0.7819` vs `S(0.5)` rate `0.9580` (excess `0.3804`);
- `h = 18` (`K = 14`): `2`-var rate `0.6852` vs `S(0.5)` rate `0.8761` (excess `0.3656`).

While the joint LP strictly beats both `S(0.5)` and the product `LP_S \cdot LP_Q` at every tested finite `h`, the finite-`h` excess sequence tracks `~ 0.312 + c/h`, and Kabatiansky–Levenshtein's second bound `KL2` coincides with `KL1` (`r = 0`) at `y_0 \le 0.454` (hence cannot improve the `y_0 \approx 0.209` spherical slice). Theorem 2 proves no Delsarte LP over `\mathcal{X}_h` can ever beat `c_{\mathrm{GV}} = 0.122822\ldots`

---

## 5. Thin-Shell Lattice Kissing Duality (Discrete Geometry Obstruction)

Because `\mathrm{BW}_{2^m}` in Theorem 1 only reaches `2^{\frac{1}{2}(\log_2 h)^2 + O(\log h)}`, it lies below `(\log N)^A` when `\log\log N \ll h \ll \exp(\sqrt{\log\log N})`. Conversely, on the **arithmetic** side, Theorem 3 forces a striking duality between super-quasipolynomial primitive fibers and a central open problem in discrete geometry:

**Theorem 4 (Thin-shell lattice kissing obstruction to counterexamples).** *Let `N > 2` be square-free and all-split (`h = \omega_+(N)`, `\gcd(N, 6) = 1`), and equip `\Lambda_N := E_N(\mathbb{Q})/\mathrm{tors} \subset \mathbb{R}^{r_d}` (`r_d \le 2h + 2`) with `\|w\|^2 := 3\hat{h}_{\mathrm{Silv}}(w)`. Then:*
1. *(Global non-torsion gap)* Every `w \in \Lambda_N \setminus \{0\}` satisfies `\|w\|^2 \ge \lambda_1(\Lambda_N)^2 \ge L - \frac{\log 6}{3}`, where `L := \frac{1}{3}\log N` (improving `\frac{1}{3}\log(N/12)` by `\frac{\log 2}{3}`).
2. *(Vanishing relative shell thickness)* All `P(N)` unordered primitive positive pairs map to distinct projective vectors `\pm v_i \in \Lambda_N` satisfying
   $$\|v_i\|^2 \le L + \frac{\log 3}{3} = \Big(1 + O\Big(\frac{1}{\log N}\Big)\Big)\lambda_1(\Lambda_N)^2, \qquad \Big(\frac{\max \|v_i\|^2}{\lambda_1(\Lambda_N)^2}\Big)^{r_d / 2} = 1 + O\!\Big(\frac{1}{\log\log N}\Big).$$

*Proof.* For any `R = [A:B:C] \in E_N(\mathbb{Q}) \setminus \{O\}` in primitive form (`C \ge 1`), `A^3 + B^3 = N C^3` gives `2\max(|A|,|B|)^3 \ge N C^3 \ge N`, so `h_{\mathbb{P}^2}(R) \ge \frac{1}{3}\log(N/2)`. Applying Theorem 3 gives `3\hat{h}_{\mathrm{Silv}}(R) \ge \frac{1}{3}\log(N/2) - \frac{\log 3}{3} = L - \frac{\log 6}{3}`. Conversely, every primitive pair `[a_i : b_i : 1]` (`0 < a_i < b_i`) has `\max(a_i, b_i, N^{1/3}) = b_i \le N^{1/3}`, so Theorem 3 yields `\|v_i\|^2 \le L + \frac{\log 3}{3}`. Finally `r_d \le 2h + 2 \ll \log N / \log\log N` gives `r_d / \log N = O(1 / \log\log N)`. `\square`

**Consequence:** In discrete geometry (especially after the September 2024 withdrawal of Vlăduț's 2019 AG-lattice claim), no known lattice family breaks the Barnes–Wall quasipolynomial kissing bound `e^{\Theta((\log r)^2)}` in `\mathbb{R}^r`, and by Siegel's Mean Value Theorem a random Minkowski–Hlawka lattice has expected count `(1 + \delta)^{r/2} - 1 = O(1/\log\log N) \to 0` in a shell of fractional thickness `\delta = O(1/\log N)`. Thus **any** sequence `N_j` violating `P(N_j) \le \exp(O((\log h_j)^2))` (in particular, any exponential fiber `\exp(c h_j)` or any Estimate A counterexample with `h_j \asymp \log N_j / \log\log N_j`) would produce an explicit sequence of rank-`r_j` Eisenstein lattices `\Lambda_{N_j}` shattering the all-time Barnes–Wall record for `(1 + o(1/r_j))`-thin-shell lattice packing.

---

## 6. Kernel Coset-Norm Law, `2`-Adic Supersingular Filtration, and Modular Obstruction

Finally, we record three structural refinements of the local-global framework on square-free all-split `q=1` inputs (`\gcd(N, 6) = 1`):

**Proposition 5 (Kernel coset-norm law on `\ker \Phi`).** *Let `\Phi : \Lambda_N \to \prod_{p \mid N} E_N(\mathbb{Q}_p)/E_N^0(\mathbb{Q}_p) \cong \mathbb{F}_3^h` be the Néron component homomorphism (`P \mapsto c_P`). Every nonzero `R = [A:B:C] \in \ker(\Phi) \setminus \{0\}` satisfies `N \mid (A + B)` and*
$$3\,\hat{h}_{\mathrm{Silv}}(R) \ge 3 L - \log(2 \cdot 3^{1/3}) = \log N - \log 2 - \frac{\log 3}{3}.$$
*More generally, any `w \in \Lambda_N \setminus \{0\}` satisfies `\|w\|^2 \ge L \cdot \max(1,\; 1 + 2 V_N(\Phi(w))) - O(1)`.*

*Proof.* On `y^2 = x^3 - 432 N^2` (`x = 12 N C / (A + B)`), at every `p \mid N` (`p \ge 5`), the unique singular point mod `p` is `(0, 0)`. Thus `R \in E_N^0(\mathbb{Q}_p)` implies `v_p(x(R)) \le 0`, forcing `1 + v_p(C) \le v_p(A + B)` for every `p \mid N`. Since `N` is square-free and coprime to `6`, `N \mid (A + B)`. As `R \ne O`, `A + B \ne 0`, so `2\max(|A|,|B|) \ge |A + B| \ge N` and Theorem 3 gives `3\hat{h}_{\mathrm{Silv}}(R) \ge \log(N/2) - \frac{\log 3}{3}`. `\square`

**Proposition 6 (`2`-adic supersingular filtration and Frey level-lowering obstruction).** *For odd square-free `N` (`N^2 \equiv 1 \pmod 8`), the curve `E_N` has good supersingular reduction at `2` with minimal integral Weierstrass equation*
$$v^2 + v = u^3 - \frac{27 N^2 + 1}{4} \equiv u^3 + 1 \pmod 2, \qquad \#\widetilde{E}_N(\mathbb{F}_2) = 3,$$
*under `x = 4u, y = 8v + 4`, and every primitive pair `P = (a, b)` reduces into the two non-identity points `u(P) = 3N/(a+b) \equiv 1 \pmod 2` (`[\Gamma : \Gamma \cap E_N^1(\mathbb{Q}_2)] = 3`). On the Frey side ([Frey curves on one cubic twist](Frey%20curves%20on%20one%20cubic%20twist.md)), `E_{a,b}: Y^2 = X^3 + 3ab X + a^3 - b^3` has nodal singularity `X_0 \equiv -a^2/b \pmod N`, giving Atkin–Lehner signs `a_p(E_{a,b}) = \left(\frac{-b}{p}\right)` (`p \mid N`); because `v_p(\Delta_{\min}) = 2` is constant rather than divisible by a growing prime `\ell`, Ribet level lowering cannot strip primes `p \mid N` modulo any `\ell \ge 3`.*

**Hard-Core Reduction Summary.** Combining [Beyond the binary rank barrier and controlling smooth cube sums](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md) with Theorems 1–4 and Propositions 5–6, **Estimate A remains open**, and settling it on the balanced square-free all-split `q=1` hard core (`h \gg \log\log N`, `p \le N^{0.42265}`, `r_d \approx 2h`) **must** use a global arithmetic invariant strictly outside Mordell–Weil height-shell lattice packing (Theorems 1 & 4) and spherical–ternary–binary–Sidon packing (Theorem 2): specifically, bounding the relative rank/regulator of the quartic elliptic lifts `W_s` ([Saturation of the quartic elliptic points](Saturation%20of%20the%20quartic%20elliptic%20points.md)), controlling the global localized Hecke ideals of the Frey curves ([Frey curves on one cubic twist](Frey%20curves%20on%20one%20cubic%20twist.md)), or pushing unconditional moments `U(n)^k` from `k \asymp \log\log X` to `k \asymp \log X / \log\log X` ([moments.md](moments.md)).

---

## Verification

All numerical and exact algebraic checks pass in [check_estimate_a_barriers.mjs](../code/check_estimate_a_barriers.mjs):
- `D_4` (`M_{\mathrm{proj}}=12`) and `E_8` (`M_{\mathrm{proj}}=120`) explicit lattice checks and `M_{\mathrm{proj}}(\mathrm{BW}_{2^m}) > 2^{(m^2+m)/2 - 1}` for `m = 3 \dots 20`;
- Exact bisection and Legendre cross-check for `y_* = 0.2328971416`, `v_* = 0.2671028584`, `c_{\mathrm{GV}} = 0.1228223283`, and `\mathcal{T}_h'` span checks;
- Exact `BigInt` verification on `1729` and Hollerbach's `1801049058342701083` (`\gcd(X,Y,Z) \in \{1,3\}`, `|F|/(C \cdot g_N) \in \{1,3\}`, `c_{\min} = 1`, `\max |3\hat{h}_{\mathrm{Silv}} - h_{\mathbb{P}^2}| = 0.06927 \le \frac{\log 3}{3} + O(4^{-5})`, global gap `3\hat{h}_{\mathrm{Silv}} \ge L - \frac{\log 6}{3}`, `N \mid (A+B)` and `3L` bound on `3P \in \ker \Phi`, `2`-adic minimal model congruences, and Frey nodal identity);
- Exact Simplex LP evaluations for `h = 6, 9, 12, 18` and `KL2 = KL1` check at `c \le 0.454`.

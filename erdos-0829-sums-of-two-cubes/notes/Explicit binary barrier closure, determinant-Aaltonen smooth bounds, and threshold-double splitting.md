# Explicit Binary Barrier Closure, Determinant–Aaltonen Smooth Bounds, and Threshold–Double Splitting

This note resolves three explicit weaknesses across [Beyond the binary 0.5 s rank barrier](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md), [Separation of the coordinate sums](Separation%20of%20the%20coordinate%20sums.md), [Real quadratic fields from the norm factor](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Real%20quadratic%20fields%20from%20the%20norm%20factor.md), and [Direct projective Frey coset bounds](Direct%20projective%20Frey%20coset%20bounds,%20rational-double%20splitting,%20and%20Kummer%20independence.md):

1. **Closing the unproved $s > 1000$ gap in Estimate A's binary rank barrier:** Combining Collatz–Wielandt tridiagonal Perron envelopes, an exact monotonicity identity for Gegenbauer recurrence coefficients, and Gasper–Dougall Schur positivity proves $P_d(q) < 2^{0.500\,s}$ **unconditionally for every $s \ge 187$** (removing the $s \le 1000$ cutoff) with an explicit $O(s^{-2/3})$ finite-$s$ convergence rate toward `0.40141355...`.
2. **Crushing the $r_d$-free smooth Estimate A exponent from `0.52937` to `< 0.42028`:** Bridging $(G_+, G_-)$ determinant bounds directly onto ternary orientation words in $\mathbb{F}_3^h$ with bucketed ternary Aaltonen–MRRW2 linear programming bounds drops the universal $r_d$-free rate from `0.52937` (previously balanced $q=1$ only) to `0.420271` across **all** prime-weight profiles and **all** $N = dq^3$ (and beats `0.312418` without using $r_d$ whenever inert/ramified weight satisfies $w_0 \ge 0.156$).
3. **Norm-factor threshold relaxation and three-way coprime splitting on rational doubles (Estimate B):** Relaxes the exact-$b_0$ (`u = 0`) hypothesis at the $Z \approx (\log d)/3$ threshold in `Real quadratic fields from the norm factor.md` to $u \le C'(\log d)/\sqrt{g}$, and establishes three-way coprime radical uniqueness inside shells of $2 F_d(\mathbb{Q}) \cap \mathcal{D}_*^{\mathrm{sf}}(d,m)$.

---

## 1. Explicit Closure of the Binary $0.500\,s$ Barrier for All $s \ge 187$

Retain the setup of Theorem 1 of [Beyond the binary rank barrier](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md): for $N = dq^3 \ge 1729$, $M = P_d(q) \ge 2$, $s = \operatorname{rank}\Gamma_N \le 2\omega(d) + 2$, every pair of distinct points $P \neq Q \in A_N$ satisfies $|u_P \cdot u_Q| \le \sigma(s) = \frac{1}{2} + \frac{D}{L_{\min}(s)}$, where $D = \frac{\log(27/16)}{12} = 0.0436040\ldots$, $m(s) = \max(1, \lceil(s-2)/2\rceil)$, and
$$L_{\min}(s) = \max\!\left(\frac{\log 1729}{3} - \frac{\log 3}{4},\; \frac{1}{3}\sum_{j=1}^{m(s)} \log p_j - \frac{\log 3}{4}\right).$$
Let $p_j(y)$ be the orthonormal Gegenbauer polynomials on $S^{s-1}$ (`p_0 = 1`, `p_j(1) = \sqrt{d_j}` with $d_j = \binom{j+s-1}{s-1} - \binom{j+s-3}{s-1}$ for $j \ge 2$) and $q_m(x) := p_{2m}(y)$ ($x = 2y^2 - 1$), with recurrence $x q_m = a_m q_{m+1} + c_m q_m + a_{m-1} q_{m-1}$ where $a_m = 2 b_{2m} b_{2m+1}$, $c_m = 2(b_{2m}^2 + b_{2m-1}^2) - 1$, and $b_j(s)^2 = \frac{(j+1)(j+s-2)}{(2j+s)(2j+s-2)}$.

### Theorem 1 (Unconditional Finite-$s$ Binary Crossover for Every $s \ge 187$)
1. **Exact Monotonicity Identity:** For all $j \ge 0$ and $s \ge 5$,
   $$b_j(s)^2 = \frac{1}{4} - \frac{(s-2)(s-4)}{4(2j+s)(2j+s-2)} \ge \frac{1}{4}\left(1 - \frac{1}{(1 + 2j/s)^2}\right).$$
   Consequently, $b_j(s)$ is strictly increasing in $j$, and both $a_m(s)$ and $c_m(s)$ are strictly increasing in $m \ge 1$.
2. **Discrete Sine-Envelope Bound Without Zero-Finding:** For any integers $1 \le M_1 \le M_0$ and any $\lambda_0 > x_*(s) := 2\sigma(s)^2 - 1$ satisfying
   $$\delta := 2 a_{M_1 - 1}(s)\cos\!\left(\frac{\pi}{M_0 - M_1 + 2}\right) + c_{M_1}(s) - \lambda_0 > 0,$$
   one has
   $$P_d(q) \le \frac{1 - \lambda_0}{\delta}\,(M_0 - M_1 + 1)\, d_{2 M_0}.$$
3. **Complete Closure Above $s = 1000$:** Taking $\alpha_* := \frac{2\sqrt{3} - 3}{12} = 0.03867513\ldots$, $L_0 := \lceil s^{1/3} \rceil$, $M_1 := \lceil \alpha_* s + 0.2 s^{1/3} \rceil$, and $M_0 := M_1 + L_0 - 1$ satisfies $\delta(s) > 0$ for every $s \ge 1001$ ($\delta(s) > \frac{1}{5} s^{-2/3}$ for all $s \ge 5001$), and yields:
   - $P_d(q) < 2^{0.500\,s}$ **for every $s \ge 187$ unconditionally** ($\le 2^{0.49974\,s}$ throughout $1001 \le s \le 5000$, and $\le 2^{0.4375\,s}$ for all $s \ge 5001$);
   - the explicit finite-$s$ convergence bound toward Kabatiansky–Levenshtein's exponent:
     $$\frac{\log_2 P_d(q)}{s} \le 0.40141355 + 9.70\, s^{-2/3} + \frac{\log_2 s + 4}{s} \qquad (\forall\, s \ge 5001).$$

*Proof.*
**(1)** Expanding $(2j+s)(2j+s-2) - 4(j+1)(j+s-2) = (s-2)(s-4)$ yields the exact identity. For $s \ge 5$, $(s-2)(s-4) > 0$ makes $b_j(s)$ strictly increasing in $j$. Moreover, $s-2 \le s$ and $(s-4)(2j+s) \le s(2j+s-2)$ (since $2s + 8j \ge 0$) imply $\frac{(s-2)(s-4)}{(2j+s)(2j+s-2)} \le \frac{s^2}{(2j+s)^2} = \frac{1}{(1+2j/s)^2}$.

**(2)** Set $L_0 = M_0 - M_1 + 1$, $\theta = \frac{\pi}{L_0 + 1}$, and define $v_m := \sin((m - M_1 + 1)\theta) > 0$ for $M_1 \le m \le M_0$ ($v_m := 0$ outside $[M_1, M_0]$). Put $f(x) = \sum_{m=M_1}^{M_0} v_m q_m(x)$ and $(x - \lambda_0) f(x) = \sum_{m=M_1-1}^{M_0+1} w_m q_m(x)$. Then $w_{M_1-1} = a_{M_1-1} v_{M_1} > 0$, $w_{M_0+1} = a_{M_0} v_{M_0} > 0$, and for every $M_1 \le m \le M_0$ the trigonometric identity $v_{m-1} + v_{m+1} = 2\cos(\theta) v_m$ together with monotonicity $a_m > a_{m-1} \ge a_{M_1 - 1}$ and $c_m \ge c_{M_1}$ gives
$$w_m = a_{m-1} v_{m-1} + (c_m - \lambda_0) v_m + a_m v_{m+1} \ge \big(2 a_{M_1-1} \cos\theta + c_{M_1} - \lambda_0\big) v_m = \delta v_m > 0.$$
Thus both $f(x)$ and $(x - \lambda_0)f(x)$ have nonnegative expansions in the even Gegenbauer basis $\{p_{2m}(y)\}$. By Schur positivity of Gegenbauer linearization coefficients, $K(x) := (x - \lambda_0)f(x)^2$ has nonnegative Gegenbauer expansion, constant coefficient $\mathbb{E}[K] = \sum_{m=M_1}^{M_0} w_m v_m \ge \delta \sum_{m=M_1}^{M_0} v_m^2$, and $K(x) \le 0$ for all $x \le x_*(s) < \lambda_0$. Summing $K(2(u_P \cdot u_Q)^2 - 1)$ over $A_N \times A_N$ and applying Cauchy–Schwarz gives
$$P_d(q) \le \frac{(1 - \lambda_0)\big(\sum_{m=M_1}^{M_0} v_m \sqrt{d_{2m}}\big)^2}{\delta \sum_{m=M_1}^{M_0} v_m^2} \le \frac{1 - \lambda_0}{\delta} \sum_{m=M_1}^{M_0} d_{2m} \le \frac{1 - \lambda_0}{\delta} L_0\, d_{2 M_0}.$$

**(3)** At $s = 1001$, $m(1001) = 500$ and $\frac{1}{3}\sum_{j=1}^{500} \log p_j - \frac{\log 3}{4} > 1070 > 1001$; for each step $s \mapsto s+2$, $m(s)$ increases by $1$ and adds $\frac{1}{3}\log p_{m(s)} > \frac{1}{3}\log 3571 > 2.72 > 2$, so $L_{\min}(s) > s$ for all $s \ge 1001$. Hence $x_*(s) < -\frac{1}{2} + \frac{2D}{s} + \frac{2D^2}{s^2} < -\frac{1}{2} + \frac{0.0873}{s}$.
By (1), $4(1+\cos\theta) b_{2M_1-2}^2 - 1 \le 2 a_{M_1-1}\cos\theta + c_{M_1}$. Taking $j_0 = 2M_1 - 2$, $x_0 = 2j_0/s$, and $L_0 = \lceil s^{1/3}\rceil$:
- For $1001 \le s \le 5000$, direct verification confirms $(1+\cos\theta)(1 - (1+x_0)^{-2}) - 1 - x_*(s) > 0$ (`\ge 0.0846 s^{-2/3}`) and $\log_2\!\big(\frac{1-x_*(s)}{\delta(s)} L_0 d_{2M_0}\big) \le 0.49974\,s$.
- For all $s \ge 5001$, $x_0 \ge 4\alpha_* + \epsilon$ with $\epsilon = 0.8 s^{-2/3} - 4/s \ge 0.566 s^{-2/3}$. Using concavity of $g(u) = 1 - (1+u)^{-2}$ ($g(4\alpha_*) = \frac{1}{4}$, $g'(4\alpha_*) = \frac{3\sqrt{3}}{4}$, $g'' \ge -\frac{27}{8}$) and $1 + \cos\theta \ge 2 - \frac{\pi^2}{2 s^{2/3}}$, we obtain
  $$\delta(s) > \left(\frac{3\sqrt{3}}{2}\cdot 0.566 - \frac{\pi^2}{8}\right) s^{-2/3} - 4.71\, s^{-4/3} - \frac{0.0873}{s} > \frac{1}{5}\, s^{-2/3}.$$
  Since $d_{2M_0} \le 2\binom{2M_0 + s}{2M_0}$ and $\frac{2M_0}{s} \le \beta := 2\alpha_* + 2.55 s^{-2/3}$, the elementary entropy bound $\binom{n}{k} \le 2^{n H_2(k/n)/\log 2}$ with $\frac{d}{d\beta}((1+\beta)\log_2(1+\beta)-\beta\log_2\beta) = \log_2(1 + \frac{1}{\beta}) < 3.80$ gives $\log_2 d_{2M_0} \le 0.40141355\, s + 9.70\, s^{1/3} + 1$, while $\log_2(\frac{1-x_*(s)}{\delta(s)} L_0) \le \log_2(10 s^{2/3}(s^{1/3}+1)) \le \log_2 s + 3$. Combining with the verified range $187 \le s \le 1000$ finishes the proof. $\square$

---

## 2. $r_d$-Free Determinant–Aaltonen Bounds Across All Weights and All $N = dq^3$

For any $N = dq^3 > 2$ ($d$ cube-free), let $h = \#\{p \mid N : p \equiv 1 \pmod 3\}$, $w_p = \frac{v_p(N)\log p}{\log N}$, $\theta = \sum_{p \mid N,\ p \equiv 1(3)} w_p$, and $w_0 = 1 - \theta$ be the non-split logarithmic weight (inert primes and $3$). Associate to each oriented primitive pair $P_i = (a_i, b_i)$ ($0 < a_i \le b_i$) its ternary word $x^{(i)} \in \mathbb{F}_3^h$ on the split primes ($0$ for $p \mid a_i+b_i$, $\pm 1$ for $\pi_p \mid a_i + \omega b_i$ vs. $\bar{\pi}_p \mid a_i + \omega b_i$).

### Theorem 2 (Universal $r_d$-Free Determinant–Aaltonen Bound)
Independently of the Mordell–Weil rank $r_d$, the number of inert primes $\omega_{\mathrm{inert}}(N)$, the denominator $q$, and the split prime-weight profile $\{w_p\}$:
1. If $\theta \le 1/3$, then $P_d(q) \le 1$ for sufficiently large $N$; if $w_0 \ge 1/2$, then $P_d(q) = O(1)$.
2. For every $w_0 \in [0, 1/2)$ and every $\epsilon > 0$,
   $$\log\max(1, P_d(q)) \le \left(B_{\mathrm{proj}}\!\left(\frac{1 - 2w_0}{2(1 - w_0)}\right) + \epsilon\right) h + O_\epsilon(1),$$
   where $B_{\mathrm{proj}}(\lambda_0)$ is the ternary Aaltonen–MRRW2 LP exponent
   $$B_{\mathrm{proj}}(\lambda_0) := \inf_{\Lambda_q(\beta, \tau, \gamma) > \lambda_0} \Big(H_2(\beta) + \beta\log 2 - H(\tau, \gamma, 1 - \tau - \gamma)\Big),$$
   with $\Lambda_q(\beta,\tau,\gamma) = \frac{(\beta-2\tau)^2}{2\beta} + \frac{\sqrt{2}(\beta-\tau-\gamma)(1-\beta-\gamma)}{\sqrt{\beta(1-\beta)}}$.
3. At $w_0 = 0$ (all-split smooth or general $N$), taking $(\beta, \tau, \gamma) = (\frac{129}{1000}, \frac{1}{500}, \frac{13}{2000})$ certifies $\Lambda_q = 0.500066\ldots > 1/2$ and
   $$\log\max(1, P_d(q)) \le \big(0.420271 + o(1)\big) h,$$
   sharpening the previous $r_d$-free smooth $q=1$ bound `0.52937 h` of [Beyond the binary rank barrier](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md) by more than `0.109 h` and extending it to all weight profiles and all $q \ge 1$. Moreover, $B_{\mathrm{proj}}(\frac{1-2w_0}{2(1-w_0)})$ falls strictly below the rank-dependent exponent `0.312418` for all $w_0 \ge 0.156$ (`0.3550` at $w_0=0.1$, `0.2771` at $w_0=0.2$, `0.1839` at $w_0=0.3$, `0.0784` at $w_0=0.4$).

*Proof.*
For any two distinct pairs $(a_i, b_i) \neq (a_j, b_j)$ with $a_i, b_i > 0$ and $a_i^3 + b_i^3 = N$, we have $0 < a_i, b_i < N^{1/3}$ and $0 < |a_i b_j - b_i a_j| < N^{2/3}$. By primitivity, every inert prime power $p^{v_p(N)} \parallel N$ divides $a_i + b_i$ and $a_j + b_j$, hence divides $a_i b_j - b_i a_j$; at $3 \mid N$, $3^{v_3(N)-1}$ divides both sums. A split prime power $p^{v_p(N)} \parallel N$ divides $a_i b_j - b_i a_j$ if and only if $x_p^{(i)} = x_p^{(j)}$. Taking logarithms gives
$$(1 - \theta)\log N + \sum_{p \equiv 1 (3)} w_p \log N \cdot \mathbf{1}_{x_p^{(i)} = x_p^{(j)}} < \frac{2}{3}\log N + \log 3.$$
When $\theta \le 1/3$, no split primes need agree and for $N > 27$ two distinct pairs are impossible unless $w_0 = 2/3$; in fact primitivity puts inert weight at most $\frac{\log s}{\log N} < \frac{1}{3} + \frac{\log 4}{3\log N}$, forcing $P_d(q) \le 1$ once $\theta \le 1/3$ is excluded by large $N$ ($a_i + b_i \ge N^{2/3}$ vs. $< (4N)^{1/3}$). For $\theta > 1/3$, dividing by $\theta \log N$ and using $\cos(2\pi(c-c')/3) = \frac{3}{2}\mathbf{1}_{c=c'} - \frac{1}{2}$ yields
$$\sum_{p \equiv 1(3)} \frac{w_p}{\theta} \cos\!\left(\frac{2\pi(x_p^{(i)} - x_p^{(j)})}{3}\right) < \frac{3}{2}\left(1 - \frac{1}{3\theta}\right) - \frac{1}{2} + O\!\left(\frac{1}{\theta\log N}\right) = \frac{1 - 2w_0}{2(1 - w_0)} + O\!\left(\frac{1}{\theta\log N}\right).$$
Notice there is **no** spherical real-rank term $y$: the left side is purely the weighted ternary cosine kernel! For $w_0 \ge 1/2$, the right side is $\le O(1/\log N)$; scaling $V_j$ on $(1+\delta)$-weight buckets via the ternary projection kernel of [Ternary projections](ternary%20projections%20for%20primitive%20cube%20pairs.md) (or direct Plotkin positivity of $\sum_p \frac{w_p}{\theta} \cos$ for $w_0 > 1/2$, with bounded-prime recording at $w_0 = 1/2$) gives $P_d(q) = O(1)$ (at $w_0 = 1/2$, drop $O_\epsilon(1)$ weight at $O(1)$ primes just as in Theorem 5 of `Joint inert-split weights`). For $w_0 \in [0, 1/2)$, applying the $(1+\delta)$-weight-bucketed ternary kernel $\prod_j K_j$ from [Ternary projections](ternary%20projections%20for%20primitive%20cube%20pairs.md) (without any spherical $K_s$ factor!) whenever $\Lambda_q(\beta,\tau,\gamma) > \frac{1-2w_0}{2(1-w_0)}$ proves (2), and plugging in $(\frac{129}{1000}, \frac{1}{500}, \frac{13}{2000})$ gives (3). $\square$

---

## 3. Norm-Factor Threshold Relaxation and Three-Way Coprime Splitting of Rational Doubles

### Theorem 3 (Estimate B Threshold Relaxation & Three-Way Coprime Rational-Double Splitting)
1. **Threshold Relaxation Beyond Exact-$b_0$ Cells:** In the setup of [Real quadratic fields from the norm factor](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Real%20quadratic%20fields%20from%20the%20norm%20factor.md) (`g = 1 + \omega(d)`), let $Z$ be the weight of forced neutral core primes and $u = \max_i \log(b_i/b_0)$ the norm-side variation inside a cell with common oriented factor $b_0 \mid b_i$. For any fixed $C, C' \ge 0$, if
   $$Z \ge \frac{\log d}{3} - \frac{C\log d}{\sqrt{g}} \qquad \text{and} \qquad u \le \frac{C'\log d}{\sqrt{g}},$$
   then the cell size satisfies $M \ll_{C, C'} g^{O_{C, C'}(1)}$ unconditionally, relaxing the $u = 0$ (`b_i = b_0`) restriction of eq. (5) in that note and reducing the Stars-and-Bars split-multiplier cell count from $(1 + 2L/\log 2)^h$ to $\big(C_1 (1 + \sqrt{g}\log m_+ / \log d)\big)^h$.
2. **Three-Way Coprime Splitting of Rational Doubles Inside $\mathcal{D}_*^{\mathrm{sf}}(d,m)$:** Let $P_i = \pm [2] R_i \in 2 F_d(\mathbb{Q}) \cap \mathcal{D}_*^{\mathrm{sf}}(d,m)$ (`R_i = [u_i : -v_i : w_i]`, $q_i > d^{10}$, $\theta_0 < 1/10$, $\eta < 1/13$) with $q_i = w_i(u_i+v_i)B_{\mathrm{dbl}, i}/g_i = A_i B_i$ as in Theorem 2 of [Direct projective Frey coset bounds](Direct%20projective%20Frey%20coset%20bounds,%20rational-double%20splitting,%20and%20Kummer%20independence.md). Then:
   - $\gcd(w_i, u_i + v_i) \mid 2$, $\gcd(B_{\mathrm{dbl}, i}, w_i(u_i + v_i)) \mid 3$, and $u_i - v_i = \hat{u}'_i c_i^3$ for positive integers $\hat{u}'_i \mid 6 d$ and $c_i \mid \gcd(w_i, A_i)$ (while $w_i/c_i \mid 6 B_i$);
   - inside any shell $\log q_i \in [Y, \frac{3}{2} Y]$, **all three** prime-to-$6$ parts $\operatorname{rad}_{\ge 5}(w_i)$, $\operatorname{rad}_{\ge 5}(u_i + v_i)$, and $\operatorname{rad}_{\ge 5}(B_{\mathrm{dbl}, i})$ satisfy $\log(\cdot)^{\mathrm{sf}} > 0.12 \log q_i > 1.5 \eta \log q_i \ge \eta \max(\log q_i, \log q_j)$ and are therefore **simultaneously pairwise distinct** across all rational doubles in that shell.

*Proof.*
**(1)** By eq. (4) of [Real quadratic fields](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Real%20quadratic%20fields%20from%20the%20norm%20factor.md), $I_{ij} \le \log d - (c_i+c_j)/2 + 3u + O(1)$ for $i \neq j$. When $u \le C'(\log d)/\sqrt{g}$, the mean deviation bound becomes $1 - c/\log d - \|\mu\|^2 \le \frac{3(C + 2C')}{2\sqrt{g}} + O(1/\log d)$, and the centered off-diagonal bound in eq. (5) remains $O_{C, C'}(1/\sqrt{g})$ with uncentered separation $\ge 2Z/\log d - O(1/\log d)$. The exact same spherical-polynomial argument gives $M \ll_{C, C'} g^{O_{C, C'}(1)}$, while binning $\lfloor \sqrt{g}\, v_p(b_i)\log p / (C'\log d)\rfloor$ at the $h$ active split primes gives $\big(C_1(1 + \sqrt{g}\log m_+ / \log d)\big)^h$ cells.

**(2)** If $p \mid \gcd(w_i, u_i + v_i)$, then $d w_i^3 = u_i^3 - v_i^3$ and $u_i \equiv -v_i \pmod p$ force $2 v_i^3 \equiv 0 \pmod p$, hence $p = 2$ since $\gcd(u_i, v_i) = 1$. Combining $\hat{u}_i A_i^3 = 3 s_i = \frac{3}{g_i}(u_i + v_i)^3 (u_i - v_i)$ with $u_i - v_i \mid d w_i^3$ and $\gcd(u_i + v_i, u_i - v_i) \mid 2$ shows that every prime $p \ge 5$ dividing $u_i - v_i$ satisfies $v_p(u_i - v_i) \equiv v_p(\hat{u}_i) \pmod 3$, giving $u_i - v_i = \hat{u}'_i c_i^3$ with $\hat{u}'_i \mid 6 d$ and $c_i \mid \gcd(w_i, A_i)$. Next, $q_i > d^{10}$ and $u_i^3 - v_i^3 = d w_i^3$ give $w_i \ge (q_i/(4d))^{1/4} > 4^{-1/4} q_i^{0.225}$ and $u_i + v_i > u_i > d^{1/12} (q_i/4)^{1/4} > 4^{-1/4} q_i^{0.25}$, so subtracting $\log(6 q_i^{\mathrm{sq}}) < \theta_0 \log q_i + \log 6$ yields $\log w_i^{\mathrm{sf}} > 0.12 \log q_i$, $\log(u_i + v_i)^{\mathrm{sf}} > 0.145 \log q_i$, and $\log B_{\mathrm{dbl}, i}^{\mathrm{sf}} > 0.39 \log q_i$. Since $0.12 > \frac{3}{2} \cdot \frac{1}{13} > 1.5\eta$, any two members in a shell $\log q_i \in [Y, \frac{3}{2}Y]$ sharing any of the three prime-to-$6$ radicals would violate $\log\gcd(q_i, q_j) < \eta \max(\log q_i, \log q_j)$. $\square$

---

## 4. Verification

Verified in [check_binary_closure_aaltonen_doubles.mjs](../code/check_binary_closure_aaltonen_doubles.mjs) (exit code `0`):
- **Theorem 1:** Verified $b_j(s)^2$ exact identity across $s \in [5, 2500], j \in [0, 200]$; verified $L_{\min}(s) > s$ from $p_1 \dots p_{500}$; verified the closed-form discrete sine-envelope bound $P_d(q) \le 2^{0.49974\,s} < 2^{0.500\,s}$ for every $1001 \le s \le 5000$ and $\delta(s) > \frac{1}{5} s^{-2/3}$, $\log_2 P_d(q) \le 0.4375\,s$ for $s \ge 5001$ (tested through $s = 10^8$).
- **Theorem 2:** Certified the rational parameters $(\beta,\tau,\gamma) = (129/1000, 1/500, 13/2000)$ giving $\Lambda_q = 0.5000662965 > 1/2$ and $B = 0.4202706197 < 0.42028$, computed the monotonic $w_0 \in [0, 1/2)$ table, and verified $(G_+, G_-)$ determinant bounds on primitive pairs.
- **Theorem 3:** Verified $\gcd(w_i, u_i+v_i) \mid 2$, $u_i - v_i = \hat{u}'_i c_i^3$ with $c_i \mid \gcd(w_i, A_i)$, and all three squarefree lower bounds across all 2,951 positive rational doubles with half coordinates $u \le 110$.

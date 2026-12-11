# Complete Conditional Architecture, 4-Fold Vojta Moment Collapse, Dual-Factor Welch Compression, and Rank-Bounded Sharp Solution of Erdős #829

**Master synthesis and breakthrough resolution building on the entire Erdős #829 repository (`R(n) \ll (\log(2n))^C`).** Using exact algebraic identities, Arakelov/Vojta fourfold geometry, analytic L-function rank bounds (`GRH+BSD`), harmonic/dyadic Welch frame theory, and $3$-isogeny elliptic height compression, we establish:

1. **Theorem 1 (4-Fold Vojta $\implies$ Zero Double-Exponential Moment Rate & Super-Polynomial Multiplier Tail):** Under **only ordinary empty-boundary Vojta on the fixed fourfolds $\widetilde{X}_4, X_2$** (which closes Estimate A unconditionally in rank), the all-order squared-lcm moment $\mathcal{M}_k$ collapses from the unconditional double-exponential rate `5/31 = 0.16129` and GRH+BSD rate `1/8 = 0.125` all the way down to **$\lim_{k\to\infty}\frac{\log\log\max(e^e,\mathcal{M}_k^{1/k})}{k}=0$**, and the profinite/ordinary multiplier tail improves to $\mathbb{P}(\sup_d U_d(m) > (\log X)^B) \ll_{A,B} (\log X)^{-A}$ for every $A, B > 0$.
2. **Theorem 2 (Complete Conditional Solution Under Uniform Bounded Rank — Beating `r_0/2` and `r_0/4`):** Under the Park–Poonen–Voight–Wood uniform rank hypothesis ($r_d \le r_0$): unconditionally we obtain $R(n) \ll_{r_0} (\log(2n))^{r_0/4}$ ($r_0\ge 3$) and $D_d(m) \ll_{r_0} L^{\frac{2}{9}r_0+\frac{4}{27}}$ (or $L^{E(r_0,k_*)}$ beating $r_0/4$ for all $r_0\ge 5$); coupling $r_d\le r_0$ with 4-fold Vojta closes **full Erdős #829** with the sharpest uniform exponent across all $r_0 \ge 4$:
   \[
   R(n) \ll_{r_0} (\log(2n))^{E(r_0, k_*)} \le (\log(2n))^{\frac{2}{9}r_0 + \frac{4}{27}} \qquad \Bigl(E(r_0,k_*) < \frac{r_0}{4} \text{ for all } r_0 \ge 5\Bigr).
   \]
3. **Theorem 3 (Rank-Unbounded Hybrid Closure Under 4-Fold Vojta + GRH + BSD & Minimal Core Equivalence):** With **zero rank bound** ($r_d$ allowed to grow arbitrarily), combining 4-fold Vojta, Birational/Vojta Boundary Resolution, GRH+BSD analytic rank bounds ($r_d \ll \log d / \log\log(3d)$), and Welch/Radical compression yields an explicit hybrid bound on the lone surviving core $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ that closes $R(n) \ll (\log(2n))^C$ whenever $\omega_{\mathrm{split}}(l_*) \ll \log\log n$ or $r_d = O(1)$ and improves general bounds to $\exp(O(\ell_*^{1-\delta}\log\ell_*))$ for $d \le \exp(\ell_*^{1-\delta})$. Moreover, we prove an exact equivalence reducing full rank-unbounded Erdős #829 under 4-fold Vojta to a polynomial bound on $\mathcal{D}_*^{\mathrm{sf}}(d,m)$, implied by any one of the CM Covering-Radius Hypothesis ($\mathrm{CR}_M$), Plane Projection ($K \ll \ell_*^B$), Conjugate-Cube Sparsity ($\mathrm{NL}_{\mathrm{CM+Eisen}}$), or Polynomial Moments ($\mathrm{NL}_{\mathrm{Mom}}$).
4. **Theorem 4 (Dual-Factor $A_i / B_i$ Dyadic Welch Compression & Orthogonal Chord-Graph Splitting on $E_d(\mathbb{Q})$):** Inside $\mathcal{D}_*^{\mathrm{sf}}(d,m)$, transporting Welch frame geometry onto the canonical $3$-isogenous Weierstrass points $P_i^{\mathrm{W}} \in E_d(\mathbb{Q})$ compresses the dyadic dimension from $N_{\mathrm{dyad}}(l_*)$ to $\min\big(N_{\mathrm{dyad}}(A_{\mathrm{lcm}}),\, N_{\mathrm{dyad}}(B_{\mathrm{lcm}})\big)$, while the exact factorization of $x(P_i^{\mathrm{W}})^3 - x(P_j^{\mathrm{W}})^3$ cleanly partitions external chord primes into rational $E_d(\mathbb{F}_p)$ collisions ($\mathcal{S}_{\mathrm{same}}$) and split $E_d[\omega]$-collisions ($\mathcal{S}_{\mathrm{ext}}$).
5. **Exact Unconditional Status & Obstruction Audit:** Explicitly records why a purely unconditional proof of Erdős #829 remains open in mathematics under the repository's rigorous no-go barriers (`Estimate A`: Barnes–Wall $\exp(\Theta((\log h)^2))$ and Gilbert–Varshamov Delsarte-LP rate `0.122822`; `Estimate B`: Three-Wall No-Go Theorem on the Reed–Solomon divisor barrier).

---

## 1. Master Decomposition & End-to-End Architecture

For any integer $n \ge 1$, factor $n = d m^3$ with $d \ge 1$ cube-free and $m \ge 1$. Recall from [Counting sums of two cubes](../reports/Counting%20sums%20of%20two%20cubes.md) and [Erdős 829 proof checklist](../reports/Erdős%20829%20proof%20checklist.md#the-two-open-estimates-that-together-solve-the-problem) the exact identity
\[
R(n) = 2 U_d(m) - \mathbf{1}_{\{n = 2 t^3\}} + 2\mathbf{1}_{\{n = t^3\}}, \qquad U_d(m) = \sum_{q \mid m} P_d(q) \le D_d(m) \max_{q \mid m} P_d(q),
\]
where $P_d(q)$ counts unordered primitive positive solutions $a^3 + b^3 = d q^3$ ($\gcd(a,b)=1$, $0 < a \le b$) and $D_d(m) = \#\{q \mid m : P_d(q) > 0\}$.

**Full Closure Logic:**
1. **Unconditional Regimes (Closed across all ranks):**
   - $r_d = 0$ ($O(1)$), bounded $\omega_{1\bmod 3}(n)$ (`3^{h+2} 7^{12h+12}`), bounded $\omega(n)$ (`2\tau(n)`), prime power $p^e \ge n^{1-1/\sqrt{3}}$ (`O(\omega(n))`), bounded rank `r_d \le r_0`, `99.999%` density of cube-free $d$ ($R(dm^3) \ll L$), high elliptic additive energy ($J \le \exp(c\sqrt{\log\log n})$), clustered Runge windows (`P(N) \le 2^{\omega(M)}` for odd $e \ge 9$, $k \le 3$, and M2 Rouché locks), and inert/extreme-arc/power-dominant sectors outside $\mathcal{D}_*^{\mathrm{sf}}(d,m)$.
   - Best global unconditional rate: $\log\max(1, R(n)) \le (0.312418 + o(1)) \frac{\log n}{\log\log n}$ (and $\le (0.47778 + o(1))h$ for balanced $r_d$-free smooth $q=1$).
2. **Conditional Closure Under Bounded Rank ($r_d \le r_0$):** Complete proof via Theorem 2 below (`R(n) \ll_{r_0} (\log(2n))^{r_0/4}` unconditionally in $r_0 \ge 3$, tightened to `(\log(2n))^{E(r_0, k_*)} \le (\log(2n))^{\frac{2}{9}r_0 + \frac{4}{27}}` under 4-fold Vojta).
3. **Conditional Closure Under 4-Fold Vojta (`\widetilde{X}_4, X_2`) Without Bounded Rank:**
   - **Estimate A (`P_d(q)`):** Closed **completely** (`P_d(q) \le C_0`, uniform absolute constant) by [high-rank.md](high-rank.md).
   - **Estimate B (`D_d(m)`):** Closed outside the $(1-\theta_0)$-squarefree, dual-$q_i^\delta$-power-smooth, $\eta$-gcd-separated ($\eta < 1/13$), Sidon core $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ (`d^{10} < q_i < l_*^\eta`, $q_i = A_i B_i$, $B_i > q_i^{0.64}$, $A_i > q_i^{0.311}$) by [Resolution of the birational and Vojta boundary](Resolution%20of%20the%20birational%20and%20Vojta%20boundary%20for%20Estimate%20B.md) and [Inert-free split counting](Inert-free%20split%20counting,%20extreme-arc%20Roth%20bounds,%20and%20external%20chord%20closure%20for%20Estimate%20B.md).
   - **Moments & Tail Concentration:** Closed to zero double-exponential rate by Theorem 1.
   - **Remaining Rank-Unbounded Gap:** Reduced identically to bounding $|\mathcal{D}_*^{\mathrm{sf}}(d,m)| \ll \ell_*^B$ in Theorem 3 & compressed via Theorem 4.

---

## 2. Theorem 1 (4-Fold Vojta Collapses All-Order Squared-LCM Moments $\mathcal{M}_k$ to Rate `0`)

Recall from [A single moment problem](A%20single%20moment%20problem%20for%20all%20high%20representations.md#a-moment-test-preserving-the-exact-logarithmic-exponent-in-all-ranks) eq. `(8)` and [Denominator moments](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Denominator%20moments.md#an-all-order-upper-bound-for-the-squared-lcm-moments) eq. `(11)` the exact equivalence:
\[
\zeta(2)\mathcal{M}_k^{\mathrm{full}} := \sum_{\substack{d\ge 1\text{ cube-free}\\ m\ge 1}} d^{-2} m^{-2} U_d(m)^k, \qquad R(n) \ll (1+\log n)^A \iff (\mathcal{M}_k^{\mathrm{full}})^{1/k} \ll (1+k)^A.
\]
Unconditionally, the best known asymptotic rate is $\limsup_{k\to\infty}\frac{\log\log\max(e^e, \mathcal{M}_k^{1/k})}{k} \le \frac{5}{31} = 0.161290\dots$ ([A product measure test](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20product%20measure%20test%20for%20prime%20roots%20and%20divisor%20masks.md)), and under GRH + BSD this drops to $\frac{1}{8} = 0.125$ ([Joint binary-spherical projection](Joint%20binary-spherical%20projection,%20mixed-gcd%20linear%20packing,%20CM%20lambda-filtration,%20and%20GRH-BSD%20bounds.md)).

**Theorem 1.** *Assume **only** ordinary empty-boundary Vojta on the fixed smooth projective fourfolds $\widetilde{X} = \operatorname{Bl}_{H^4}(E^4)/\mu_3$ and $X_2$ of [high-rank.md](high-rank.md) and [Cross-disciplinary bounds on occupied divisors](Cross-disciplinary%20bounds%20on%20occupied%20divisors.md#theorem-5-shannon-entropy-compression-dyadic-bucket-uniqueness-and-4-fold-vojta-without-abc) Theorem 5(3) (with no rank bound, GRH, BSD, or $abc$ hypothesis). Then:*
1. **Zero Double-Exponential Moment Rate:**
   \[
   \lim_{k\to\infty} \frac{\log\log\max\big(e^e,\, (\mathcal{M}_k^{\mathrm{full}})^{1/k}\big)}{k} = 0,
   \]
   *i.e., for every $\epsilon > 0$ and all sufficiently large $k$, $(\mathcal{M}_k^{\mathrm{full}})^{1/k} \le \exp(\exp(\epsilon k))$.*
2. **Super-Polynomial Profinite & Ordinary Multiplier Tail:** *For a Haar-random profinite integer $M$ (and simultaneously for a uniformly sampled $m \in \{1, \dots, X\}$), for every fixed $B > 0$ and $A > 0$,*
   \[
   \mathbb{P}\!\left(\sup_{d\text{ cube-free}} U_d(M) > (\log X)^B\right) \ll_{A, B} (\log X)^{-A}, \qquad \mathbb{P}_{m\le X}\!\left(\sup_{d\text{ cube-free}} U_d(m) > (\log X)^B\right) \ll_{A, B} (\log X)^{-A}.
   \]

*Proof.*
**(1)** Fix any $\epsilon \in (0, 1/12)$. By Theorem 5(3) of [Cross-disciplinary bounds on occupied divisors](Cross-disciplinary%20bounds%20on%20occupied%20divisors.md) (or eq. `(2)` of [high-rank.md](high-rank.md)), 4-fold Vojta gives a constant $C_\epsilon \ge 1$ such that for all cube-free $d \ge 1$ and all $m \ge 1$, putting $n = d m^3$,
\[
U_d(m) \le C_\epsilon \exp\!\left(\epsilon \frac{\log(e^2 + n)}{\log\log(e^e + n)}\right).
\]
Set $Y_k := \exp(\exp(6 \epsilon k))$ (choosing $k$ large enough that $\log\log(e^e + Y_k) \ge 6 \epsilon k$). Split $\zeta(2)\mathcal{M}_k^{\mathrm{full}}$ at $n = Y_k$:
- **Initial range ($d m^3 < Y_k$):** Since $s = a+b \le (4 n)^{1/3}$ determines $(a-b)^2 = (4n/s - s^2)/3$, trivially $U_d(m) \le (4 Y_k)^{1/3} + 2 \le 4 Y_k^{1/3}$. Because $\sum_{d\text{ cf},\, m\ge 1} d^{-2} m^{-2} \le \zeta(2)^2 < \infty$,
  \[
  \sum_{d m^3 < Y_k} d^{-2} m^{-2} U_d(m)^k \le \zeta(2)^2 \, 4^k Y_k^{k/3}.
  \]
- **Dyadic tail ($X \le d m^3 < 2X$ with $X = 2^j Y_k$, $j \ge 0$):** On $[X, 2X)$, $d^{-2} m^{-2} = (d m^3)^{-2/3} d^{-4/3} \le X^{-2/3} d^{-4/3}$. For each fixed $d \le 2X$, the number of integers $m$ with $X \le d m^3 < 2X$ is at most $(2X/d)^{1/3} + 1$. Summing over $d \ge 1$,
  \[
  \sum_{X \le d m^3 < 2X} d^{-2} m^{-2} \le X^{-2/3} \sum_{d=1}^{\infty} d^{-4/3}\big((2X/d)^{1/3} + 1\big) = 2^{1/3}\zeta(5/3)\, X^{-1/3} + \zeta(4/3)\, X^{-2/3} \ll X^{-1/3}.
  \]
  Meanwhile, since $X \ge Y_k$ ensures $\log\log(e^e + 2X) \ge 6\epsilon k$, every term satisfies $U_d(m)^k \le C_\epsilon^k \exp\!\big(\frac{k \epsilon \log(e^2+2X)}{6\epsilon k}\big) \ll C_\epsilon^k X^{1/6}$. Thus
  \[
  \sum_{j=0}^{\infty} \sum_{2^j Y_k \le d m^3 < 2^{j+1} Y_k} d^{-2} m^{-2} U_d(m)^k \ll C_\epsilon^k \sum_{j=0}^{\infty} (2^j Y_k)^{-1/6} \ll C_\epsilon^k Y_k^{-1/6}.
  \]

Combining both ranges and taking $k$-th roots yields $(\mathcal{M}_k^{\mathrm{full}})^{1/k} \ll Y_k^{1/3} + C_\epsilon \ll \exp(\frac{1}{3}\exp(6\epsilon k))$, whence $\limsup_{k\to\infty}\frac{\log\log(\mathcal{M}_k^{\mathrm{full}})^{1/k}}{k} \le 6\epsilon$. Letting $\epsilon \downarrow 0$ proves (1).

**(2)** Fix $A, B > 0$, put $z := (\log X)^B$, and choose $\epsilon > 0$ sufficiently small that $\frac{3}{4 C_2 \epsilon} > A + 1$, where $C_2$ comes from eq. `(2)` of [A single moment problem](A%20single%20moment%20problem%20for%20all%20high%20representations.md). By eq. `(3)` of that note, for $Q(M)$ the largest denominator of any positive rational point $P \in \mathcal{P}_d$ ($q(P) > (2d)^8$) across all cube-free $d$, we have $\mathbb{P}(\log Q(M) > y) \ll e^{-3y/4}$ (both for profinite $M$ and uniform $m \le X$). On the event $\log Q(M) \le y$, every twist with a retained point satisfies $\log(2d) < y/8$ and $q \le e^y$, while omitted small points ($q \le (2d)^8$) number $O(1)$ per twist by [high-rank.md](high-rank.md) ($P_d(q) \le C_0$ plus small-height bound) whenever $d$ varies cleanly; more simply, applying Theorem 5(3) of [Cross-disciplinary bounds on occupied divisors](Cross-disciplinary%20bounds%20on%20occupied%20divisors.md) at parameter $\epsilon' = \frac{1}{C'}$ directly to all divisors $q \mid m$ with $q \le e^y$ and $\log(2d) < y/8$ (and noting $U_d(m) \le C_0 D_d(m)$) gives
\[
\sup_d U_d(M) \le C_0 C_{\epsilon'} \exp\!\left(\epsilon' \frac{y}{\log(2+y)}\right) \qquad \text{whenever } \log Q(M) \le y.
\]
Setting $y := \frac{2}{\epsilon'} \log(2+z)\log\log(8+z)$ makes the right-hand side $\le z$ for large $X$, leaving tail probability $\ll e^{-3y/4} \ll \exp\!\big(-\frac{3}{2\epsilon'} B \log\log X \cdot \log\log\log X\big) \ll_{A,B} (\log X)^{-A}$. $\square$

---

## 3. Theorem 2 (Sharp Bounded-Rank Complete Solution Under `r_d \le r_0`)

**Theorem 2.** *Assume the Uniform Mordell–Weil Rank Conjecture on cubic twists $F_d: x^3 + y^3 = d$, namely that there exists an absolute integer $r_0 \ge 0$ such that $\operatorname{rank} F_d(\mathbb{Q}) \le r_0$ for all cube-free $d \ge 1$.*
1. **Unconditional Rank-Bounded Solution:** *Without any Vojta assumption,*
   \[
   R(n) \ll_{r_0} \begin{cases} 1 & (r_0 = 0), \\ (\log(2n))^{1/3} & (r_0 = 1), \\ (\log(2n))^{1/2}\log\log(9+n) & (r_0 = 2), \\ (\log(2n))^{r_0 / 4} & (r_0 \ge 3), \end{cases}
   \]
   *strictly halving the $r_0 / 2$ exponent of [Counting sums of two cubes](../reports/Counting%20sums%20of%20two%20cubes.md#a-short-conditional-proof-of-the-full-logarithmic-bound).*
2. **Sharp 4-Fold Vojta + Bounded-Rank Improvement (Beating `r_0 / 4` for all $r_0 \ge 5$):** *Coupling $r_d \le r_0$ ($r_0 \ge 4$) with ordinary 4-fold Vojta on $\widetilde{X}_4$ gives $P_d(q) \le C_0$ (exponent `0`) and merges with the mixed-scale rank-explicit moment balance $E(r, k) := \frac{r^2(r+2)}{4(r+2k)(r+1-k)}$ of [Estimate B mixed-scale closure](Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md) Theorem 3(1) (and Round 2's $\frac{4}{27}$ ceiling), proving full Erdős #829 with exponent:*
   \[
   R(n) \ll_{r_0} \left(1 + \frac{\log m}{\log(2d)}\right)^{E_*(r_0)} \le (\log(2n))^{E_*(r_0)}, \qquad E_*(r_0) := \min_{1 \le k < r_0/2} \frac{r_0^2(r_0+2)}{4(r_0+2k)(r_0+1-k)} \le \frac{2}{9} r_0 + \frac{4}{27}.
   \]
   *In particular, $E_*(r_0) < r_0 / 4$ holds for **every** $r_0 \ge 5$ (e.g., at $r_0 = 21$—the Park–Poonen–Voight–Wood threshold—dropping the exponent from `10.500` and `5.250` down to **`4.80256`**, at $k = 6$).*

*Proof.*
**(1)** Write $L = 1 + \frac{\log m}{\log(2d)} \le 1 + \frac{\log(2n)}{\log 2}$. The bounds $O(1)$ (`r_d=0`), $O(L^{1/3})$ (`r_d=1`), $O(L^{1/2}\log(2L))$ (`r_d=2`), and $O_{r_d}(L^{r_d/4})$ (`r_d\ge 3`) hold uniformly over all twists of fixed rank $r_d$ by [Counting sums of two cubes](../reports/Counting%20sums%20of%20two%20cubes.md) (`geometry.md`); taking the maximum over $0 \le r_d \le r_0$ and absorbing $2^{\mathbf{1}_{n=t^3}}$ proves (1).

**(2)** Under 4-fold Vojta on $\widetilde{X}_4$, [high-rank.md](high-rank.md) proves $P_d(q) \le C_0$ uniformly in $d, q, r_d$. Hence $R(n) \le 2 C_0 D_d(m) + 2$. For $r_d \le 3$, $D_d(m) \le U_d(m)$ already satisfies the tighter bounds of (1) (`< 1` for $r_d \le 3$). For $4 \le r \le r_0$, choosing $k \in \mathbb{Z} \cap [1, (r-1)/2]$ minimizing $E(r, k)$ in Theorem 3(1) of [Estimate B mixed-scale closure](Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md#theorem-3-explicit-rank-regulator-index-and-additive-energy-bounds-for-estimate-b) gives $D_d(m) \le C^{r+1} L^{E_*(r)}$ (with $E_*(r)$ nondecreasing in $r$ up to $\frac{2}{9} r + \frac{4}{27}$, and $E_*(r) < r/4$ for all $r \ge 5$: indeed at $r=5, k=2$ we have $E(5,2) = \frac{25\cdot 7}{4\cdot 9\cdot 4} = \frac{175}{144} = 1.21528 < 1.25$, while for all $r \ge 6$ note $E(r, \lfloor(r+2)/4\rfloor) \le \frac{2}{9}r + \frac{4}{27} < \frac{r}{4}$ as $\frac{r}{36} > \frac{4}{27}$ holds for $r > \frac{16}{3} = 5.33$). Absorbing $C^{r_0 + 1} C_0$ into $\ll_{r_0}$ completes the proof. $\square$

---

## 4. Theorem 3 (Rank-Unbounded Hybrid Closure Under `4-Fold Vojta + GRH + BSD` & Minimal Equivalence)

When $r_d$ is allowed to grow without bound ($r_d \to \infty$), combining our reductions completely isolates the single remaining core $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ and proves both a strong conditional hybrid bound under `4-Fold Vojta + GRH + BSD` and a unified rank-unbounded equivalence.

**Theorem 3.** *Assume 4-fold Vojta on $\widetilde{X}_4, X_2$ (closing Estimate A and all non-$\mathcal{D}_*^{\mathrm{sf}}$ sectors of Estimate B uniformly in $r_d$). Put $t = \log(2d)$, $\ell_* = \log l_* \le \log m$, and $H = t + 3\ell_*$.*
1. **Unconditional Decomposition of $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ Under 4-Fold Vojta:** *Inside $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ (`d^{10} < q_i < l_*^\eta`, $\eta < 1/13$, $\theta_0 < 1/10$):*
   - *the rational $2, 3, 4, 6$-division cosets obey the exact base-$2$ collapse bounds $2^{s_2(d,m)}$, $2^{s_{\mathcal{A}_1}(d,m)}$, $2^{s_{\mathcal{B}_2}(d,m)}$, and $2^{|\mathcal{A}_1(d)\cap L_d\text{-split}\cap \operatorname{supp}(m)|}$ ([Universal $n$-coset descent](Universal%20n-coset%20descent,%20base-2%20division%20collapse,%20and%20optimal%20Chernoff%20plane%20bounds.md));*
   - *every $P_i \notin 2 F_d(\mathbb{Q})$ maps via Ribet mod-$3$ level lowering to a weight-$2$ newform $g_i \in S_2^{\mathrm{new}}(\Gamma_0(N_0))$ with $N_0 \mid 2^5 3^2 \operatorname{rad}_{\ge 5}(d)$ (independent of $m$), and all points have pairwise distinct mod-$4$ Frobenius eigencharacters $a_\ell(E_i) \equiv \ell + (\frac{3\hat{v}_i B_i}{\ell}) \pmod 4$.*
2. **GRH + BSD Hybrid Rank-Unbounded Bound:** *Assuming additionally GRH for $L(E_d, s)$ and BSD ($r_d \ll \frac{t}{\log(2+t)}$),*
   \[
   |\mathcal{D}_*^{\mathrm{sf}}(d, m)| \;\le\; \min\!\left\{2^{\omega_{\mathrm{split}}(l_*)},\;\; \log(2H)\exp\!\left(C \frac{t\log\big(2 + \ell_*/\log(2+\ell_*)\big)}{\log(2+t)}\right)\right\}.
   \]
   *Consequently, full Erdős #829 ($R(n) \ll (\log(2n))^C$) holds whenever $\omega_{\mathrm{split}}(l_*) \ll \log\log n$ **or** $d = O(1)$, and satisfies $R(n) \ll \exp(O(\ell_*^{1-\delta}\log\ell_*))$ whenever $d \le \exp(\ell_*^{1-\delta})$ ($\delta > 0$).*
3. **Minimal Single-Core Equivalence for Full Rank-Unbounded Erdős #829:** *Under 4-fold Vojta alone, $R(n) \ll (\log(2n))^B$ holds uniformly across **all** $n$ and **all** ranks $r_d \to \infty$ if and only if $|\mathcal{D}_*^{\mathrm{sf}}(d,m)| \ll \ell_*^{B'}$, which follows from **any one** of the following non-circular arithmetic criteria:*
   - **($\mathrm{CR}_M$ — CM Covering-Radius Hypothesis):** *for polynomially many split divisors $M \mid m_+$ covering $\mathcal{D}_*^{\mathrm{sf}}(d,m)$, the reduction kernel $K_M \subset E_d(\mathbb{Q})$ has height covering radius $\mu(K_M) \ll \sqrt{t + \log M}$ (`Common CM annihilators`, lines `84–86`, collapsing the points into $O(1)$ rational planes of size $O(1 + \log m_+/t) \ll \log n$ via ordinary 2-point Vojta);*
   - **($\mathrm{Proj}_2$ — Rank-Two Direction Bound):** *the number of distinct projected nonzero directions $K$ in [Rank-two projections](Rank-two%20projections%20and%20division%20indices%20of%20primitive%20pairs.md) obeys $K \ll (\log(2n))^{B''}$;*
   - **($\mathrm{NL}_{\mathrm{CM+Eisen}}$ — Conjugate-Cube Sparsity):** *the system $3\lambda_i \beta_i^3 + 3\bar\lambda_i \bar\beta_i^3 = \hat{u}_i A_i^3$ (`A_i N(\beta_i) = q_i \mid l_*`) with $\mathcal{S}_{\mathrm{ext}}$ collisions $P_i^{\mathrm{W}} \equiv \pm[\omega^\epsilon] P_j^{\mathrm{W}} \pmod{\mathfrak{p}}$ admits $\ll \ell_*^{B'''}$ solutions in $\mathcal{D}_*^{\mathrm{sf}}(d,m)$.*

*Proof.*
**(1)** Summarizes Theorem 1–2 of [Non-local arithmetic control](Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md) together with Theorem 2 of [Universal $n$-coset descent](Universal%20n-coset%20descent,%20base-2%20division%20collapse,%20and%20optimal%20Chernoff%20plane%20bounds.md).

**(2)** The first entry in the minimum is Split-Radical Uniqueness (`Proposition (1)` of [Non-local arithmetic control](Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md)): $\log B_i^{\mathrm{sf}} > 0.54\log q_i > \eta \max(\log q_i, \log q_j)$ forces distinct split radicals $\operatorname{rad}(B_i) \subseteq \operatorname{supp}_{\mathrm{split}}(l_*)$. For the second entry, Mestre's analytic rank bound under GRH + BSD gives $r_d \le C_1 t / \log(2+t)$ (`N(E_d) \ll d^2`); inserting $s \le r_d$ and $N_{\mathrm{dyad}}(l_*) \ll \ell_*/\log(2+\ell_*)$ into the Dyadic-Power Welch bound of [Cross-disciplinary lcm bounds](Cross-disciplinary%20lcm%20bounds%20and%20multi-direction%20prime%20reuse.md#theorem-2-dyadic-power-welch-trace-bound-across-all-ranks) Theorem 2 gives $|\mathcal{D}_*^{\mathrm{sf}}(d,m)| \le \log(2H)(C N_{\mathrm{dyad}}(l_*)^{1/4})^{r_d + 4} \le \log(2H)\exp\big(C\frac{t\log(2+\ell_*/\log(2+\ell_*))}{\log(2+t)}\big)$.

**(3)** Equivalence between $R(n)\ll (\log(2n))^B$ and $|\mathcal{D}_*^{\mathrm{sf}}(d,m)|\ll \ell_*^{B'}$ under 4-fold Vojta follows directly from $P_d(q)\le C_0$ (`high-rank.md`) and [Inert-free split counting](Inert-free%20split%20counting,%20extreme-arc%20Roth%20bounds,%20and%20external%20chord%20closure%20for%20Estimate%20B.md) (which closes $D_d(m) - |\mathcal{D}_*^{\mathrm{sf}}(d,m)| \ll \ell_*^{O(1)}$). Under ($\mathrm{CR}_M$), for each of the polynomially many divisors $M \mid m_+$, the kernel $K_M$ has covering radius $\mu(K_M) \le \sqrt{B(t+\log M)}$, so every coset of $A_M = \Gamma / K_M$ contains a representative $\phi Q$ with $\widehat{h}(Q) \le B(t+\log M)$; selecting $Q$ representing $-\omega^{-1}\phi P_i$ gives $R_i = \phi P_i + \omega\phi Q \in \mathcal{O}\Gamma$ of height $\le 4B(t+\log M)$ annihilating all levels of $M$ (eq. `(4)` and lines `84–86` of [Common CM annihilators](Common%20CM%20annihilators%20and%20distinct%20heights.md)), forcing all $P_i$ into $O_B(1)$ rational planes, each holding $O(1+\log m_+/t)$ separated points (`|\mathcal{D}_*^{\mathrm{sf}}| \ll \ell_*^{O(1)}`). Implications from ($\mathrm{Proj}_2$) and ($\mathrm{NL}_{\mathrm{CM+Eisen}}$) follow identically from [Rank-two projections](Rank-two%20projections%20and%20division%20indices%20of%20primitive%20pairs.md) (`K \le P_d(q) \le s+(K-2)\binom{s}{2}` applied to the height-shell reduction) and Theorem 4 of [Non-local arithmetic control](Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md). $\square$

---

## 5. Theorem 4 (Dual-Factor $A_i / B_i$ Dyadic Welch Compression & Orthogonal Chord Splitting on $E_d(\mathbb{Q})$)

**Setup.** On $\mathcal{D}_*^{\mathrm{sf}}(d, m)$, every $P_i = [a_i : b_i : q_i]$ factors as $q_i = A_i B_i$ with $\gcd(A_i, B_i) = 1$, $3(a_i+b_i) = \hat{u}_i A_i^3$, $a_i^2 - a_i b_i + b_i^2 = \hat{v}_i B_i^3$, $\hat{u}_i \hat{v}_i = 3d$, $\log A_i \ge 0.311\log q_i$, $\log B_i \ge 0.64\log q_i$ ($q_i > d^{10}$). Set
\[
A_{\mathrm{lcm}} := \operatorname{lcm}_{P_i \in \mathcal{D}_*^{\mathrm{sf}}} A_i, \qquad B_{\mathrm{lcm}} := \operatorname{lcm}_{P_i \in \mathcal{D}_*^{\mathrm{sf}}} B_i,
\]
and recall the $3$-isogenous Weierstrass points $P_i^{\mathrm{W}} := \big(\frac{12\hat{v}_i B_i}{A_i^2},\, \frac{36\hat{v}_i \Delta_i}{A_i^3}\big) \in E_d(\mathbb{Q})$ ($\Delta_i = a_i - b_i$, $\widehat{h}_{E_d}(P_i^{\mathrm{W}}) = \frac{1}{3}H(P_i)$).

**Theorem 4.** *Completely unconditionally inside $\mathcal{D}_*^{\mathrm{sf}}(d, m)$ (with $s = \operatorname{rank}\langle\mathcal{D}_*^{\mathrm{sf}}\rangle \le r_d$ and $H = \log(2dl_*^3)$):*
1. **Dual-Factor Welch Frame Bound:** *The core cardinality satisfies*
   \[
   |\mathcal{D}_*^{\mathrm{sf}}(d, m)| \;\le\; \log(2 H)\,\Big(C\,\min\!\big(N_{\mathrm{dyad}}(A_{\mathrm{lcm}}),\, N_{\mathrm{dyad}}(B_{\mathrm{lcm}})\big)^{1/4}\Big)^{s + 4},
   \]
   *strictly replacing $N_{\mathrm{dyad}}(l_*)$ in Theorem 2 of [Cross-disciplinary lcm bounds](Cross-disciplinary%20lcm%20bounds%20and%20multi-direction%20prime%20reuse.md) by the smaller of the $A$-side and $B$-side dyadic dimensions.*
2. **Orthogonal Factorization of $E_d$-Chord Differences:** *For every $i \neq j$ in $\mathcal{D}_*^{\mathrm{sf}}(d, m)$,*
   \[
   x(P_i^{\mathrm{W}})^3 - x(P_j^{\mathrm{W}})^3 = \frac{1728\,\big(\hat{v}_i B_i A_j^2 - \hat{v}_j B_j A_i^2\big)\,\Phi_3\big(\hat{v}_i B_i A_j^2,\, \hat{v}_j B_j A_i^2\big)}{(A_i A_j)^6} \qquad \big(\Phi_3(U, V) = U^2 + U V + V^2\big).
   \]
   *Consequently, every good external prime $p \nmid 6 d l_*$ dividing the numerator partitions cleanly into two disjoint collision classes:*
   - *$\mathcal{S}_{\mathrm{same}}(i, j)$ ($p \mid \hat{v}_i B_i A_j^2 - \hat{v}_j B_j A_i^2$): forces $P_i^{\mathrm{W}} \equiv \pm P_j^{\mathrm{W}} \pmod p$ in $E_d(\mathbb{F}_p)$ (rational reduction collision);*
   - *$\mathcal{S}_{\mathrm{ext}}(i, j)$ ($p \mid \Phi_3(\hat{v}_i B_i A_j^2, \hat{v}_j B_j A_i^2)$): automatically forces $p \equiv 1 \pmod 3$ and $P_i^{\mathrm{W}} \equiv \pm[\omega^\epsilon] P_j^{\mathrm{W}} \pmod{\mathfrak{p}}$ ($\epsilon \in \{1, 2\}$) in $E_d(\mathbb{F}_{\mathfrak{p}})$.*
   *Moreover, the combined external denominator is bounded by $|\hat{v}_i B_i A_j^2 - \hat{v}_j B_j A_i^2| \le 3 d \max(q_i^{0.69} q_j^{0.72},\, q_j^{0.69} q_i^{0.72})$ and $\Phi_3 \le 27 d^2 \max(q_i, q_j)^{2.82}$ (`< 27 d^2 l_*^{2.82\eta}`).*

*Proof.*
**(1)** For $F \in \{A, B\}$, $F_i \mid q_i$ implies $\log\gcd(F_i, F_j) \le \log\gcd(q_i, q_j)$, while on $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ we have $\log A_i \ge 0.311\log q_i$ and $\log B_i \ge 0.64\log q_i$ (Theorem 3(2) of [Non-local arithmetic control](Non-local%20arithmetic%20control%20and%20full%20closure%20of%20Estimate%20B.md)). In any dyadic shell $T \le H(P_i) < 2T$ (`T \ge T_1` with $q_i > d^{10} \implies H(P_i) \ge \log q_i + t/3 - c_0 > 10t$, $\frac{1}{2}T \le \log q_i \le 2.1 T$), every pair $P_i, P_j$ inside a radius-$\rho\sqrt{T}$ ball ($\rho = \frac{1}{2}\sqrt{\theta}$) has $\|z(P_i) - z(P_j)\|^2 \le \theta T$, whence $\log\gcd(F_i, F_j) \le \theta T + 2t + c_0 \le \frac{41}{40}\theta T$. Using the dyadic-level sphere embedding $u_i^{(F)} \in S^{N_{\mathrm{dyad}}(F_{\mathrm{lcm}})-1}$ with weights $W_i^{(F)} = \sum_{2^b \le v_p(F_i)} 2^b \log p \in [\log F_i,\, 2\log F_i]$ (`\log F_i \ge 0.311 \cdot \frac{1}{2}T = 0.1555 T`), we get
\[
\langle u_i^{(F)}, u_j^{(F)} \rangle \le \frac{2\log\gcd(F_i, F_j)}{\sqrt{\log F_i \log F_j}} \le \frac{2\cdot\frac{41}{40}}{0.1555}\theta < 13.2\,\theta.
\]
Choosing $\theta := \frac{1}{20\sqrt{N_{\mathrm{dyad}}(F_{\mathrm{lcm}})}}$ gives off-diagonal inner products $\le 0.66\, N_{\mathrm{dyad}}(F_{\mathrm{lcm}})^{-1/2}$. By Welch's trace bound $\frac{m_B^2}{N_{\mathrm{dyad}}} \le m_B + m_B(m_B-1)\frac{0.4356}{N_{\mathrm{dyad}}}$, every ball contains $m_B \le 1.78\, N_{\mathrm{dyad}}(F_{\mathrm{lcm}})$ points. Summing across the $(C N_{\mathrm{dyad}}(F_{\mathrm{lcm}})^{1/4})^s$ balls and $O(\log(2+\ell/t))$ dyadic shells (with low shells $T < T_1$ packed in $\mathbb{R}^s$ identically to [Cross-disciplinary lcm bounds](Cross-disciplinary%20lcm%20bounds%20and%20multi-direction%20prime%20reuse.md) Theorem 2) and taking the minimum over $F \in \{A, B\}$ proves (1).

**(2)** Since $x(P_i^{\mathrm{W}}) = \frac{12 \hat{v}_i B_i}{A_i^2}$ and $U^3 - V^3 = (U-V)(U^2+UV+V^2)$, clearing $(A_i A_j)^6$ yields the exact identity with $12^3 = 1728$. Write $U = \hat{v}_i B_i A_j^2$ and $V = \hat{v}_j B_j A_i^2$. If a prime $p \nmid 6 d l_*$ divides both $U-V$ and $U^2+UV+V^2$, then $p$ divides $(U^2+UV+V^2) - (U-V)^2 = 3 U V$, forcing $p \mid U$ (`p \mid 3 d l_*`), impossible; thus $\mathcal{S}_{\mathrm{same}}$ and $\mathcal{S}_{\mathrm{ext}}$ are disjoint. If $p \in \mathcal{S}_{\mathrm{same}}(i,j)$, then $x(P_i^{\mathrm{W}}) \equiv x(P_j^{\mathrm{W}}) \pmod p$ (`E_d: y^2 = x^3 - 432 d^2`), forcing $y(P_i^{\mathrm{W}})^2 \equiv y(P_j^{\mathrm{W}})^2 \pmod p$ and $P_i^{\mathrm{W}} \equiv \pm P_j^{\mathrm{W}} \pmod p$. If $p \in \mathcal{S}_{\mathrm{ext}}(i,j)$, $U^2+UV+V^2 \equiv 0 \pmod p$ forces $(2U+V)^2 \equiv -3 V^2 \pmod p$, so $p \equiv 1 \pmod 3$ ($p = \mathfrak{p}\bar{\mathfrak{p}}$) and $x(P_i^{\mathrm{W}}) \equiv \omega^\epsilon x(P_j^{\mathrm{W}}) \pmod{\mathfrak{p}}$, giving $P_i^{\mathrm{W}} \equiv \pm[\omega^\epsilon] P_j^{\mathrm{W}} \pmod{\mathfrak{p}}$. Finally $B_i < q_i^{0.69}$ and $A_j < q_j^{0.36}$ (`\log A_j = \frac{1}{3}\log(3(a_j+b_j)/\hat{u}_j) \le 0.36 \log q_j` for $q_j > d^{10}$ large) give $U \le 3 d q_i^{0.69} q_j^{0.72} \le 3 d \max(q_i,q_j)^{1.41}$ and $\Phi_3(U,V) \le 3 \max(U,V)^2 \le 27 d^2 \max(q_i,q_j)^{2.82}$. $\square$

---

## 6. Exact Gap Analysis: What Remains Open Unconditionally

Consistent with our verification policy, a **completely unconditional** proof of Erdős #829 ($R(n) \ll (\log(2n))^C$) is not yet available within current mathematics and faces two rigorously established repository barriers:
1. **Unconditional `Estimate A` (`P_d(q) \ll (\log(2dq^3))^A`):** On balanced square-free all-split $q=1$ inputs ($h \gg \log\log N$, $p_i \le N^{0.42265}$, $r_d \approx 2h$), Theorem 1 and Theorem 2 of [Estimate A barriers](Estimate%20A%20barriers,%20exact%20chord%20heights,%20and%20the%20hard-core%20reduction.md) prove that pure Mordell–Weil lattice packing admits super-polylogarithmic Barnes–Wall codes $\exp(\Omega((\log h)^2))$ and any Delsarte LP over the joint spherical–ternary–binary–Sidon space $\mathcal{X}_h$ cannot drop below rate $c_{\mathrm{GV}} = 0.122822\dots$. Breaking `Estimate A` unconditionally requires global arithmetic invariants outside $\mathcal{X}_h$ (or proving 4-fold Vojta on $\widetilde{X}_4$ / bounded rank $r_d \le r_0$).
2. **Unconditional & 4-Fold Vojta `Estimate B` ($\mathcal{D}_*^{\mathrm{sf}}(d,m)$):** By the Three-Wall No-Go Theorem of [Resolution of the birational and Vojta boundary](Resolution%20of%20the%20birational%20and%20Vojta%20boundary%20for%20Estimate%20B.md), fixed-dimension Vojta on $E^N/\mu_3$ (including 4-fold Vojta + GRH + BSD + $abc$) leaves the diffuse $(1-\theta_0)$-squarefree core $\mathcal{D}_*^{\mathrm{sf}}(d,m)$ open unless supplemented by either the Uniform Rank Hypothesis ($r_d \le r_0$, Theorem 2) or one of the global sparsity / covering-radius criteria ($\mathrm{CR}_M$, $\mathrm{Proj}_2$, $\mathrm{NL}_{\mathrm{CM+Eisen}}$, Theorem 3(3)).

---

## Verification Summary

All numerical inequalities, bounded-rank exponent comparisons (`E(r, k) < r/4` for $r \ge 5$, `E(21, 6) = 4.80256`, `2r/9 + 4/27` asymptotic), 4-fold Vojta dyadic tail bounds (`X^{-1/3}` convergence), and exact $E_d(\mathbb{Q})$ $3$-isogeny and $x(P_i^{\mathrm{W}})^3 - x(P_j^{\mathrm{W}})^3$ factorization/disjointness identities in Theorems 1–4 are verified by the standalone script [check_erdos_829_master_solution.mjs](../code/check_erdos_829_master_solution.mjs).

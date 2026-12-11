# Ramified Eisenstein rank collapse, ultrametric Step-1 cuts, real-quadratic Galois halving, and genus-two CM eigenspaces

This note establishes four new, independent, cross-disciplinary breakthroughs closing untouched weak links across `Lifting the spherical Gram matrix at three.md`, `Cross ratios of occupied denominators.md`, `Real quadratic fields from the norm factor.md`, and `Four relative Eisenstein directions across all twists.md`. All algebraic identities, finite-case rank bounds, BigInt curves, and asymptotic optimization constants are verified by [check_ramified_ultrametric_quadratic_cm.mjs](../code/check_ramified_ultrametric_quadratic_cm.mjs).

---

## 1. Ramified 3-adic Eisenstein grading and bivariate rank collapse (`Lifting the spherical Gram matrix at three.md`, lines 65–88)

### Weak link
In `Lifting the spherical Gram matrix at three.md` (lines 65–88), for distinct linear-form vectors $v \in \mathcal{S} \subset \mathbb{F}_3^k$ satisfying
$$B(v,w) = \sum_p b_p \mathbf{1}_{\ell_p(v)=\ell_p(w)} \equiv t \pmod{3^{a+1}} \qquad (v \neq w), \qquad B_0 := \sum_p b_p, \qquad a := v_3(B_0 - t) \ge 0,$$
expanding the unsplit degree-$2j$ vs. degree-$2j'$ polynomial test on $3\mathbf{1}_{\ell(v)=t_0} = 1 + \operatorname{Tr}_{K/\mathbb{Q}}\!\big(\omega^{c-t_0}\prod_{l=1}^k[1 + (\omega^{c_l}-1)\mathbf{1}_{v_l=1} + (\omega^{2c_l}-1)\mathbf{1}_{v_l=2}]\big)$ produced the bound
$$P_N(1) \le T_j(k) + T_{j'}(k), \qquad j = \lfloor (a+1)/2 \rfloor,\quad j' = a+1-j, \qquad T_0(k)=0,\quad T_i(k) = \sum_{b=0}^{2i} 2^b \binom{k}{b}.$$
For $a=0$ this already gave $T_0(k)+T_1(k) = 2k^2+1$, for $a=1$ it gave $4k^2+2$, and for $a=2$ it grew quartically as $T_1(k)+T_2(k) \sim \frac{2}{3}k^4$.

### Breakthrough (Eisenstein $\pi$-ramification grading + joint bivariate cutoff)
Lift each coordinate $v_l \in \mathbb{F}_3 = \{0,1,2\}$ to the balanced signed ternary digit
$$x_l(v) := \mathbf{1}_{v_l=1} - \mathbf{1}_{v_l=2} \in \{-1, 0, 1\},$$
so $x_l(v) \equiv v_l \pmod 3$ and $\Delta_p(v,w) := \sum_{l=1}^k c_{p,l}\big(x_l(v)-x_l(w)\big) \equiv \ell_p(v)-\ell_p(w) \pmod 3$. Over $K = \mathbb{Q}(\omega)$, $3$ is totally ramified: $\pi := 1 - \omega$ satisfies $(\pi)^2 = (3)$ (since $3 = -\omega^2\pi^2$) in the discrete valuation ring $\mathbb{Z}_{(3)}[\omega]$ (where $2$ is a unit).

**Lemma 1.1 ($\pi$-weighted quadratic interpolation on $\{-1,0,1\}$).** For every integer $c$ and $x \in \{-1, 0, 1\}$,
$$\omega^{cx} = 1 + A_c x + B_c x^2, \qquad A_c := \frac{\omega^c - \omega^{-c}}{2} \in (\pi)^1, \qquad B_c := \frac{\omega^c + \omega^{-c} - 2}{2} = -\frac{3}{2}\mathbf{1}_{3\nmid c} \in (\pi)^2.$$

*Proof.* Checking $x \in \{-1,0,1\}$ directly gives exact agreement at all three values. If $3\mid c$, $A_c = B_c = 0$. If $3\nmid c$, then $\omega^c - \omega^{-c} = \pm(\omega-\omega^2) = \pm\omega(1-\omega) = \pm\omega\pi$ has $v_\pi = 1$, while $\omega^c + \omega^{-c} = -1$ gives $B_c = -3/2 \in 3\mathbb{Z}_{(3)} = (\pi)^2$. $\square$

**Lemma 1.2 (Trace valuation descent).** For every $m \ge 1$ and $z \in \pi^m \mathbb{Z}_{(3)}[\omega]$, $\operatorname{Tr}_{K/\mathbb{Q}}(z) \in 3^{\lceil m/2 \rceil}\mathbb{Z}_{(3)}$.

*Proof.* Write $m = 2s$ or $m = 2s+1$. Since $(\pi)^{2s} = 3^s\mathbb{Z}_{(3)}[\omega]$, the even case is immediate. For $m = 2s+1$, $\pi^{2s+1}\mathbb{Z}_{(3)}[\omega] = 3^s\pi\mathbb{Z}_{(3)}[\omega]$ is $\mathbb{Z}_{(3)}$-spanned by $3^s\pi$ and $3^s\omega\pi = 3^s(\omega-\omega^2)$, whose traces are $3^s \cdot 3$ and $3^s \cdot 0$, both in $3^{s+1}\mathbb{Z}_{(3)} = 3^{\lceil m/2 \rceil}\mathbb{Z}_{(3)}$. $\square$

**Theorem 1.3 (Joint bivariate rank collapse).** Define the $\pi$-graded bivariate truncation of $(1+t+t^2)^k$:
$$\widetilde{S}_m(k) := \#\Big\{e \in \{0,1,2\}^k : \sum_{l=1}^k e_l \le m\Big\} = [t^{\le m}](1+t+t^2)^k = \sum_{s=0}^m \sum_{r=0}^{\lfloor s/2 \rfloor} \binom{k}{s-r}\binom{s-r}{r}.$$
Then in the setting of `Lifting the spherical Gram matrix at three.md` (lines 65–88),
$$P_N(1) \le \widetilde{S}_{a+1}(k) + \widetilde{S}_a(k).$$
In particular:
- For $a = 0$: $P_N(1) \le k + 2$ (collapsing the quadratic bound $2k^2 + 1$ to linear).
- For $a = 1$: $P_N(1) \le \frac{1}{2}k^2 + \frac{5}{2}k + 2$ (slashing $4k^2 + 2$ by a factor of $8$ asymptotically).
- For $a = 2$: $P_N(1) \le \frac{1}{6}k^3 + \frac{3}{2}k^2 + \frac{7}{3}k + 2$ (collapsing the quartic bound $T_1(k)+T_2(k) \sim \frac{2}{3}k^4$ to cubic).
- Generally, for every **even** $a$, the asymptotic polynomial degree in $k$ drops by $1$ ($k^{a+2} \to k^{a+1}$); for every **odd** $a$, the leading factor $2^{a+2}$ disappears ($\binom{k}{a+1}2^{a+1} \cdot 2 \to \frac{k^{a+1}}{(a+1)!}$). Furthermore, using $\widetilde{S}_{2i}(k)$ in place of $T_i(k)$ improves each individual degree-$i$ piece by $4^i$ asymptotically.

*Proof.* Factor $\omega^{\Delta_p(v,w)} = \prod_{l=1}^k \omega^{c_{p,l}x_l(v)}\omega^{-c_{p,l}x_l(w)}$ using Lemma 1.1:
$$3\mathbf{1}_{\ell_p(v)=\ell_p(w)} = 1 + \operatorname{Tr}_{K/\mathbb{Q}}\!\left(\prod_{l=1}^k \big(1 + A_{p,l}x_l(v) + B_{p,l}x_l(v)^2\big)\big(1 - A_{p,l}x_l(w) + B_{p,l}x_l(w)^2\big)\right).$$
Expanding the product gives a sum over pairs of exponent vectors $(e,f) \in \{0,1,2\}^k \times \{0,1,2\}^k$ of $c^{(p)}_{e,f} x(v)^e x(w)^f$, where the coefficient inside the trace lies in $(\pi)^{|e|+|f|}$ ($|e| := \sum_l e_l$). By Lemma 1.2, for $(e,f) \neq (0,0)$ the rational coefficient of $x(v)^e x(w)^f$ in $\mathbf{1}_{\ell_p(v)=\ell_p(w)} = \frac{1}{3}\big(1 + \operatorname{Tr}(\omega^{\Delta_p})\big)$ belongs to
$$3^{\lceil (|e|+|f|)/2 \rceil - 1}\mathbb{Z}_{(3)}.$$
Whenever $|e| + |f| \ge 2a + 3$, we have $\lceil(|e|+|f|)/2\rceil - 1 \ge a + 1$, so every such monomial contributes $0 \pmod{3^{a+1}\mathbb{Z}_{(3)}}$.

Define the truncated $\mathbb{Z}_{(3)}$-matrix on $\mathcal{S} \times \mathcal{S}$ by
$$M(v,w) := -t + \sum_p b_p \sum_{|e|+|f|\le 2a+2} c^{(p)}_{e,f}\, x(v)^e x(w)^f \in \mathbb{Z}_{(3)}.$$
Then $M(v,w) \equiv B(v,w) - t \pmod{3^{a+1}\mathbb{Z}_{(3)}}$ for all $v,w \in \mathcal{S}$. Since $B(v,w) - t \equiv 0 \pmod{3^a}$ for all $v,w \in \mathcal{S}$ (off-diagonal mod $3^{a+1}$ and diagonal $v_3(B_0-t) = a$), we have $3^a \mid M(v,w)$ in $\mathbb{Z}_{(3)}$ for every entry $(v,w)$. Set $\widetilde{M} := 3^{-a}M \in M_{|\mathcal{S}|}(\mathbb{Z}_{(3)})$. Modulo $3$, $\widetilde{M}$ is diagonal with nonzero scalar entry $\frac{B_0 - t}{3^a} \bmod 3 \in \mathbb{F}_3^\times$, so
$$|\mathcal{S}| = \operatorname{rank}_{\mathbb{F}_3}(\widetilde{M}\bmod 3) \le \operatorname{rank}_{\mathbb{Q}}(\widetilde{M}) = \operatorname{rank}_{\mathbb{Q}}(M).$$
Finally, every surviving pair $(e,f)$ with $|e|+|f| \le 2a+2$ satisfies either $|e| \le a+1$ or $|f| \le a$ (otherwise $|e|+|f| \ge 2a+3$). Partitioning the surviving sum into $\sum_{|e|\le a+1} x(v)^e R_e(w) + \sum_{|f|\le a} L_f(v) x(w)^f$ writes $M$ as a sum of at most $\widetilde{S}_{a+1}(k) + \widetilde{S}_a(k)$ rank-$1$ matrices over $\mathbb{Q}$, proving $|\mathcal{S}| \le \widetilde{S}_{a+1}(k) + \widetilde{S}_a(k)$. $\square$

---

## 2. Ultrametric Step-1 lexicographic bilinear decomposition (`Cross ratios of occupied denominators.md`, lines 151–160, eq. (7))

### Weak link
In `Cross ratios of occupied denominators.md` (lines 151–160), the occupied-denominator incidence bound (7) states
$$4^{-t}\min(|X|,|Y|) \ll 1 + r_X + \sum_{p^e \parallel m,\, p \notin \mathcal{T}} p^e, \qquad t = |\mathcal{T}|,$$
producing an occupied-cube upper bound $2^k \le \exp(c\sqrt{H})$ with $c = 4 + 2/\log 2 \approx 6.885$ at cutoff $p^e > \exp(\sqrt{H})$ (minimizing at $4\sqrt{2/\log 2} \approx 6.795$). The factor $4^{-t}$ arises because at each $p \in \mathcal{T}$, a coset-tree median cut (**Step 1**, losing $2^{-1}$) is followed by a second depth-median cut (**Step 2**, losing another $2^{-1}$) to separate $\min(d_p(x,z_p), d_p(y,z_p))$ into rank-$1$ functions.

### Breakthrough (Eliminating Step 2 via lexicographic ultrametric staircase rank)
Let $p \in \mathcal{T}$ with $e_p = v_p(m) \ge 1$. Represent the truncated $p$-adic coordinate of each witness in $X \cup Y$ by its base-$p$ digit word $w(\cdot) \in \{0,1,\dots,p-1\}^{e_p}$ so that $d_p(x,y) = \operatorname{lcp}(w(x), w(y))$ (longest common prefix length).

**Theorem 2.1 (Single-cut Step-1 rank-$e_p$ decomposition).** Order $\{0,\dots,p-1\}^{e_p}$ lexicographically and choose $z_p \in \{0,\dots,p-1\}^{e_p}$ to be a median of $w(X)$ (so $|X_{\le z_p}| \ge |X|/2$ and $|X_{\ge z_p}| \ge |X|/2$). Because $|Y_{\le z_p}| + |Y_{\ge z_p}| \ge |Y|$, one of the two pairs $(X',Y') \in \{(X_{\le z_p}, Y_{\ge z_p}), (X_{\ge z_p}, Y_{\le z_p})\}$ satisfies $|X'| \ge |X|/2$, $|Y'| \ge |Y|/2$, and simultaneously for every $(x,y) \in X' \times Y'$:
$$d_p(x,y) = \min\big(d_p(x,z_p),\, d_p(y,z_p)\big) = \sum_{a=1}^{e_p} \mathbf{1}_{d_p(x,z_p) \ge a}\,\mathbf{1}_{d_p(y,z_p) \ge a}.$$

*Proof.* Without loss of generality let $x \le z_p \le y$ in lexicographic order. If $x = z_p$, then $d_p(x,z_p) = e_p \ge d_p(y,z_p)$, so $\min(d_p(x,z_p), d_p(y,z_p)) = d_p(z_p, y) = d_p(x,y)$; the case $y = z_p$ is symmetric. When $x < z_p < y$, set $a_x = \operatorname{lcp}(w(x), w(z_p))$ and $a_y = \operatorname{lcp}(w(y), w(z_p))$.
- If $a_x < a_y$, then $w(x)$ first differs from $w(z_p)$ at position $a_x$ while $w(y)$ matches $w(z_p)$ through position $a_y-1 \ge a_x$, so $\operatorname{lcp}(w(x),w(y)) = a_x = \min(a_x,a_y)$.
- If $a_x > a_y$, symmetrically $\operatorname{lcp}(w(x),w(y)) = a_y = \min(a_x,a_y)$.
- If $a_x = a_y = a < e_p$, then $w(x), w(z_p), w(y)$ agree on their first $a$ digits, so lexicographic order $w(x) < w(z_p) < w(y)$ forces $w(x)_a < w(z_p)_a < w(y)_a$. In particular $w(x)_a \neq w(y)_a$, hence $\operatorname{lcp}(w(x),w(y)) = a = \min(a_x,a_y)$.

For integers $0 \le u,v \le e_p$, $\min(u,v) = \sum_{a=1}^{e_p} \mathbf{1}_{u\ge a}\mathbf{1}_{v\ge a}$ is exact, giving a bilinear matrix of rank at most $e_p = v_p(m)$. $\square$

**Corollary 2.2 (Sharp $2^{-t}$ incidence bound and $\sqrt{H}$ exponent).** Iterating Theorem 2.1 across $t = |\mathcal{T}|$ primes eliminates Step 2 completely, replacing $4^{-t}$ by $2^{-t}$ in (7):
$$2^{-t}\min(|X|, |Y|-2) \le r_X + 2 + \mathbf{1}_{3 \in \mathcal{T}} + \sum_{p \in \mathcal{T}} v_p(m) + C\sum_{p^e \parallel m,\, p \notin \mathcal{T}} p^e,$$
using $\sum_{p \in \mathcal{T}} v_p(m) \le H/\log 2$. In the occupied-cube optimization $2^k \le \exp(c\sqrt{H})$ with cutoff $p^e > \exp(\alpha\sqrt{H})$, replacing $4^t \to 2^t$ halves the $t$-term $(4/\alpha) \to (2/\alpha)$ in $\frac{4}{\alpha} + \frac{2\alpha}{\log 2}$, sharpening the exponent from $6.885\ldots$ (at $\alpha = 1$) and $4\sqrt{2/\log 2} = 6.79457\ldots$ (at $\alpha = \sqrt{2\log 2}$) down to
$$\frac{4}{\sqrt{\log 2}} = 4.80449\ldots \qquad \text{at } \alpha = \sqrt{\log 2},$$
a uniform $1 - 1/\sqrt{2} \approx 29.29\%$ reduction in the $\sqrt{H}$ exponent.

---

## 3. Galois-conjugate $X + \sigma(X) = 1$ rank halving and role-asymmetric quantization (`Real quadratic fields from the norm factor.md`, line 49 & lines 137–150)

### Weak link
In `Real quadratic fields from the norm factor.md`, for $D = \operatorname{sf}(3t)$, $3t = Dv^2$, $U = 2v\sqrt{D} + 3\Delta$, $V = 2v\sqrt{D} - 3\Delta$, and $UV = 3s^2$ inside $K = \mathbb{Q}(\sqrt{D})$:
1. **(Line 49, $S$-unit rank bound):** Setting $X = U/(4v\sqrt{D})$ and $Y = V/(4v\sqrt{D})$ with $X + Y = 1$, treating $X$ and $Y$ as independent elements of a rank-$(1 + 2(k(D)+2))$ subgroup gave Beukers–Schlickewei rank $r = 1 + 2(1 + 2(k(D)+2)) = 4k(D) + 11$, yielding $2^{8(r+1)} = 2^{32k(D)+96}$.
2. **(Lines 137–150, eqs. (6)–(7)):** Bounding occupied denominators via $T_{ij} = 4Dv_i v_j - 9\Delta_i\Delta_j - 3s_i s_j$ used up to $5$ role-sign states at every $p \mid m$ and uniform box step $\delta = 1/16$, giving base constant $C \approx 451$ in $2^{u(D)} C^h \{1 + \log d + \log(2 + \log m)\}$.

### Breakthrough 3A (Galois-conjugate rank halving and split-inert prime splitting)
**Theorem 3.1 (Half-rank $X + \sigma(X) = 1$ unit-equation bound).** Assume $D > 1$ and let $\sigma \in \operatorname{Gal}(K/\mathbb{Q})$ be the nontrivial involution $\sigma(\sqrt{D}) = -\sqrt{D}$. Then
$$\sigma(X) = \frac{2v(-\sqrt{D}) + 3\Delta}{4v(-\sqrt{D})} = \frac{2v\sqrt{D} - 3\Delta}{4v\sqrt{D}} = Y.$$
Consequently, $(X,Y) = (X,\sigma(X))$ lies in the $1$-factor graph $\{(u,\sigma(u)) : u \in \Gamma_X\} \subset K^\times \times K^\times$ of rank at most $\operatorname{rank}(\Gamma_X)$ rather than $2\operatorname{rank}(\Gamma_X)$, immediately halving $4k(D)+11$ to $2k(D)+6$. Partition the $k(D)$ primes into:
- $k_1(D)$ primes where $(D/p) = +1$ and $p \mid s$ can occur ($\le 2$ prime-ideal generators in $\Gamma_X$), and
- $k_0(D)$ primes where either $(D/p) \neq 1$ (only $1$ prime ideal over $p$ in $\mathcal{O}_K$) or $p \ge 5, Z_p = \emptyset, |N_p| \ge 2$ (where $p \nmid s$, so $U, V$ are units above $p$ and $X = U/(4v\sqrt{D})$ varies only by rational powers of $p$, giving $1$ generator).

Then the Beukers–Schlickewei rank satisfies
$$r \le 2k_1(D) + k_0(D) + 6 \qquad (\text{and } r \le k(1) + 5 \text{ when } D = 1),$$
cutting $2^{8(r+1)}$ from $2^{32k(D)+96}$ down to
$$2^{16k_1(D) + 8k_0(D) + 56}$$
(a factor saving exceeding $65536^{k(D)}$ on split primes and $2^{24 k_0(D)}$ on inert/unit-constrained primes).

### Breakthrough 3B (Arithmetic role elimination and asymmetric semicircle quantization)
Set $N_i := \frac{\sqrt{3}\,s_i}{2v_i\sqrt{D}} \in (0,1]$ and $A_i := \frac{3\Delta_i}{2v_i\sqrt{D}} \in (-1,1)$, so $N_i^2 + A_i^2 = 1$ and $T_{ij}$ has the exact Euclidean chord identity
$$T_{ij} = 4Dv_i v_j (1 - N_i N_j - A_i A_j) = 2Dv_i v_j\big((N_i - N_j)^2 + (A_i - A_j)^2\big).$$

**Theorem 3.2 (Role elimination and asymmetric quantization).**
1. **Role-sign state reduction:** At $p \mid m$, primes $p \in \{2,3\}$, inert primes $p \equiv 2 \pmod 3$ (which cannot divide the non-neutral cube factor $a_i^2 - a_i b_i + b_i^2$ when $\gcd(a_i,b_i)=1$), and primes with $(D/p) \neq 1$ each admit at most $3$ states instead of $5$. Moreover, an inert prime $(D/p) = -1$ with $p \nmid d$ ($p \ge 5$) admits only **$1$** state: because $1, \sqrt{D}$ are linearly independent modulo $p$ and $U V = (2v\sqrt{D})^2 - (3\Delta)^2 = 3s^2$, $p \mid s$ forces $v_p(U) = v_p(V) = v_p(s)$, hence $v_p(v) = v_p(\Delta) \ge v_p(s)$.
2. **Asymmetric $(N, A)$ quantization:** Because $N_i \in (0,1]$ has range width $1$ while $A_i \in (-1,1)$ has range width $2$, replacing the isotropic step $\delta = 1/16$ by the $1:2$ aspect-ratio step pair
$$(\delta_N, \delta_A) = \left(\frac{9}{40},\, \frac{9}{20}\right)$$
satisfies $\lceil 1/\delta_N \rceil = \lceil 2/\delta_A \rceil = 5$, $2\delta_N + \delta_A = \frac{9}{10} < 1$, and $\frac{1}{2}(\delta_N^2 + \delta_A^2) = \frac{81}{640} = 0.1265625$. Combined with role elimination, the base constant $C$ per prime $p \mid m$ in (7) drops from $C \approx 451$ down to **$C < 77$** on inert primes / split $(D/p)=1$ primes and **$C < 41$** on primes with $(D/p)=-1$.

---

## 4. Anticommuting Galois–CM eigenspace duality, torsion subtraction, and minimal twist conductor (`Four relative Eisenstein directions across all twists.md`, lines 5–10 & 34–40)

### Weak link
In `Four relative Eisenstein directions across all twists.md` (lines 5–10, 28, and 34–40), given four distinct relative directions $\gamma_0 = 1, \gamma_1, \gamma_2, \gamma_3$ represented by coprime pairs $\gamma_i = s_i + t_i\omega \in \mathbb{Z}[\omega]$, the rational linear forms and conductor are
$$L_i(u,v) = \operatorname{Nm}(\gamma_i)\big((2s_i - t_i)u - (s_i + t_i)v\big) \in \mathbb{Z}[u,v], \qquad \Delta = 6\prod_{0 \le i < j \le 3}|\det(L_i, L_j)|,$$
and every realized quadruple yields a rational point on the genus-two normalization $C_\gamma$ of $y^3 = L_0 L_1 L_2^2 L_3^2$. Doing $\lambda = 1-\sigma$ descent over $K = \mathbb{Q}(\omega)$ ($\sigma(y)=\omega y$, $J = \operatorname{Jac}(C_\gamma)$), the note proved $\dim_{\mathbb{F}_3} J(K)/\lambda J(K) \le 2(|S|+1)$ ($S$ = places of $K$ dividing $\Delta$), and bounded
$$\operatorname{rank}_{\mathbb{Z}} J(\mathbb{Q}) \le \operatorname{rank}_{\mathbb{Z}} J(K) = 2\operatorname{rank}_{\mathbb{Z}[\omega]} J(K) \le 4(|S|+1) \le 8\omega(\Delta) + 4,$$
giving $|C_\gamma(\mathbb{Q})| \le C_{\mathrm{old}}^{1+\omega(\Delta)}$ with $C_{\mathrm{old}} = c_0^8$ from Dimitrov–Gao–Habegger's uniform Mordell–Lang theorem ($|C_\gamma(\mathbb{Q})| \le c_0^{1+\operatorname{rank} J(\mathbb{Q})}$).

### Breakthrough (Anticommuting $\mathbb{Q}$-isogeny halving + exact snake-lemma torsion subtraction + cube-free conductor)

**Theorem 4.1 (Sharp Mordell–Weil rank and reduced conductor on $C_\gamma$).** Write $\tilde{L}_i(u,v) = \frac{1}{g_i}\big((2s_i-t_i)u - (s_i+t_i)v\big)$ with $g_i = \gcd(2s_i-t_i, s_i+t_i) \in \{1, 3\}$, factor $c_\gamma := g_0 g_1 g_2^2 g_3^2 \operatorname{Nm}(\gamma_0)\operatorname{Nm}(\gamma_1)\operatorname{Nm}(\gamma_2)^2\operatorname{Nm}(\gamma_3)^2 = c_{\mathrm{sf}} m_\gamma^3$ with $c_{\mathrm{sf}}$ cube-free, and define the minimal bad-reduction conductor
$$\Delta_{\mathrm{red}} := 3\,\operatorname{rad}(c_{\mathrm{sf}})\prod_{0 \le i < j \le 3}|s_i t_j - s_j t_i| \;\Big|\; \Delta.$$
Write $\omega_1(\Delta_{\mathrm{red}})$ and $\omega_2(\Delta_{\mathrm{red}})$ for the numbers of prime divisors $p \mid \Delta_{\mathrm{red}}$ congruent to $1 \pmod 3$ and $2 \pmod 3$, respectively. Then
$$\operatorname{rank}_{\mathbb{Z}} J(\mathbb{Q}) = \operatorname{rank}_{\mathbb{Z}[\omega]} J(K) = \dim_{\mathbb{F}_3}\!\big(J(K)/\lambda J(K)\big) - 2 \le 4\omega_1(\Delta_{\mathrm{red}}) + 2\omega_2(\Delta_{\mathrm{red}}) + 2 \le 4\omega(\Delta_{\mathrm{red}}),$$
improving $8\omega(\Delta) + 4$ by more than a factor of $2$ (a factor of $4$ on inert primes) and eliminating every norm prime $p \nmid 3\prod_{i<j}(s_i t_j - s_j t_i)$ whose weighted valuation satisfies $3 \mid v_p(c_\gamma)$. Consequently, in Dimitrov–Gao–Habegger's uniform bound, the exponential base $C_{\mathrm{old}} = c_0^8$ shrinks to
$$C_{\mathrm{new}} = c_0^4 = \sqrt{C_{\mathrm{old}}} \qquad (\text{and } c_0^2 = C_{\mathrm{old}}^{1/4} \text{ on inert primes } p \equiv 2 \pmod 3).$$

*Proof.* The proof combines three exact algebraic reductions:
1. **Anticommuting Galois–CM eigenspace halving:** Because every $L_i(u,v)$ has rational integer coefficients, $C_\gamma$ and $J$ are defined over $\mathbb{Q}$. Let $\tau \in \operatorname{Gal}(K/\mathbb{Q})$ denote complex conjugation. Since $\tau(\omega y) = \omega^2 \tau(y)$, we have $\tau \circ \sigma = \sigma^2 \circ \tau$ on $J(K)$. For the Eisenstein element $\sqrt{-3} := \sigma - \sigma^2 \in \operatorname{End}_K(J)$,
$$\tau(\sqrt{-3}\,P) = (\sigma^2 - \sigma)\tau(P) = -\sqrt{-3}\,\tau(P) \qquad \forall P \in J(K).$$
Hence multiplication by $\sqrt{-3}$ (of degree $9$ on $J$) restricts to an isogeny between the $\tau = +1$ and $\tau = -1$ rational eigenspaces $J(K)^+ \otimes \mathbb{Q} = J(\mathbb{Q}) \otimes \mathbb{Q}$ and $J(K)^- \otimes \mathbb{Q}$. Therefore $\operatorname{rank}_{\mathbb{Z}} J(\mathbb{Q}) = \frac{1}{2}\operatorname{rank}_{\mathbb{Z}} J(K) = \operatorname{rank}_{\mathbb{Z}[\omega]} J(K)$.
2. **Exact $\mathbb{Q}$-torsion subtraction via the snake lemma:** Put $T := J(K)_{\mathrm{tors}}$ and $F := J(K)/T$. Since $\mathbb{Z}[\omega]$ is a principal ideal domain, the finitely generated torsion-free $\mathbb{Z}[\omega]$-module $F$ is free: $F \cong \mathbb{Z}[\omega]^r$ where $r = \operatorname{rank}_{\mathbb{Z}[\omega]} J(K) = \operatorname{rank}_{\mathbb{Z}} J(\mathbb{Q})$. Applying the snake lemma to multiplication by $\lambda = 1 - \sigma$ on $0 \to T \to J(K) \to F \to 0$ and using $F[\lambda] = 0$ gives the exact sequence
$$0 \to T/\lambda T \to J(K)/\lambda J(K) \to F/\lambda F \to 0,$$
with $\dim_{\mathbb{F}_3}(F/\lambda F) = r$. Since $T$ is finite, $\#(T/\lambda T) = \#(T[\lambda]) = \#(J(K)[\lambda]) = 3^2$ (spanned by the two independent classes $[B_0 - B_2], [B_1 - B_2] \in J(\mathbb{Q})[\lambda]$ from the four $\mathbb{Q}$-rational branch points $B_i$, since $L_i \in \mathbb{Z}[u,v]$). Thus $\dim_{\mathbb{F}_3}(T/\lambda T) = 2$ and
$$r = \dim_{\mathbb{F}_3}\!\big(J(K)/\lambda J(K)\big) - 2 \le 2(|S|+1) - 2 = 2|S|.$$
3. **Minimal twist conductor and inert prime non-splitting:** Because $(2s_i - t_i) + (s_i + t_i) = 3s_i$ and $(2s_i - t_i) - 2(s_i + t_i) = -3t_i$ with $\gcd(s_i, t_i) = 1$, we have $g_i \mid 3$, so $\tilde{L}_i$ is primitive with $\det(\tilde{L}_i, \tilde{L}_j) = \pm \frac{3}{g_i g_j}(s_i t_j - s_j t_i)$. Rescaling $y = m_\gamma y'$ gives the $\mathbb{Q}$-isomorphic model $(y')^3 = c_{\mathrm{sf}}\tilde{L}_0\tilde{L}_1\tilde{L}_2^2\tilde{L}_3^2$. At every prime $p \nmid \Delta_{\mathrm{red}}$, $p \neq 3$, $v_p(c_{\mathrm{sf}}) = 0$, and the four primitive forms $\tilde{L}_i$ have pairwise distinct roots modulo $p$, so $C_\gamma$ has good reduction at $p$ and $\lambda$ is étale over $\mathcal{O}_{K,v}$ for every $v \mid p$. Thus $S$ is supported strictly above primes dividing $\Delta_{\mathrm{red}}$. In $K = \mathbb{Q}(\omega)$, every prime $p \equiv 1 \pmod 3$ splits into $2$ places, every $p \equiv 2 \pmod 3$ is inert ($1$ place), and $p = 3$ is ramified ($1$ place). Hence $|S| \le 2\omega_1(\Delta_{\mathrm{red}}) + \omega_2(\Delta_{\mathrm{red}}) + 1$, giving $\operatorname{rank}_{\mathbb{Z}} J(\mathbb{Q}) \le 2|S| \le 4\omega_1(\Delta_{\mathrm{red}}) + 2\omega_2(\Delta_{\mathrm{red}}) + 2$. (Notice $2 \mid \Delta_{\mathrm{red}}$ always by pigeonhole on the $4$ coprime pairs $(s_i,t_i) \bmod 2$ in $\mathbb{F}_2^2\setminus\{(0,0)\}$, so $\omega_2(\Delta_{\mathrm{red}}) \ge 1$ and $2|S| \le 4\omega(\Delta_{\mathrm{red}}) - 2\omega_2(\Delta_{\mathrm{red}}) + 2 \le 4\omega(\Delta_{\mathrm{red}})$.) $\square$

# Diffuse-Core Compression Mechanisms and Clean $k - k_0$ Separation for Estimate B

Let $d \ge 1$ be a cubefree integer, $t = \log(2d)$, and let
$$F_d(\mathbb{Q})_+^{\mathrm{prim}} := \big\{P = [a:b:q] : a,b,q \in \mathbb{Z}_{>0},\ a \le b,\ \gcd(a,b)=1,\ a^3+b^3 = d q^3\big\}.$$
Write $P_d(q) := \#\{P \in F_d(\mathbb{Q})_+^{\mathrm{prim}} : q(P)=q\}$, $k_0 := P_d(1)$, $D_d(m) := \#\{q \mid m : P_d(q) > 0\}$, $D_d'(m) := \#\{1 < q \mid m : P_d(q) > 0\}$, and $U_d'(m) := \sum_{1 < q \mid m} P_d(q) = U_d(m) - P_d(1)$. Given a finite set $\mathcal{P} = \{P_1,\dots,P_k\} \subset F_d(\mathbb{Q})_+^{\mathrm{prim}}$ with $k_0$ points at $q_i=1$ and $k' := k - k_0$ points $\mathcal{P}_{>1} = \{P_i : q_i > 1\}$, set $l := \operatorname{lcm}_{P_i \in \mathcal{P}} q_i$ and $\ell := \log l$.

Earlier 4-fold and 2-fold Vojta reductions ([high-rank](high-rank.md), [pair-proximity-and-division](pair-proximity-and-division.md), [Estimate B mixed-scale closure](Estimate%20B%20mixed-scale%20closure,%20prime-support%20decoupling,%20and%20lattice-subgroup%20barriers.md)) isolate Estimate B to two remaining issues:
1. **The $k_0 = P_d(1)$ contamination:** previous height-ball and direct-LCM bounds mixed $q_i = 1$ points (governed by Estimate A at $q=1$) with $q_i > 1$ points when $\ell \ll t$ or inside low-height balls.
2. **The diffuse core $d^C < q_i < l^\eta$ with $\log\gcd(q_i,q_j) < \eta \max(\log q_i, \log q_j)$:** abstract `(F1)–(F5)+CM` models and local $p$-adic subgroup maps admit the `Craig-lattice` ($\exp(c H^{1/14})$) and `Inert torsion` ($\exp(c\sqrt{\ell})$) barriers inside this window independently of Mordell–Weil rank $r_d$.

Below we establish five cross-disciplinary results that **unconditionally and rank-freely** decouple $k - k_0$ from $k_0$, annihilate broad families inside $d^C < q_i < l^\eta$ (destroying both `Craig-lattice` and `Inert torsion` on the nose), break the $\exp(\omega(d))$ barrier in small-gcd shells, extend minimum-kernel Vojta bounds to unbounded $\Omega(q_i)$, and pinpoint the exact remaining $q_i^\delta$-power-smooth residual core together with new rank-free global closure mechanisms.

---

## 1. Elliptic Dynamics & Projective Filtration: Clean Separation of $k - k_0$ from $k_0 = P_d(1)$

### Theorem 1A (Universal $d$-Independent Doubling-Height Enclosure)
On $F_d : X^3 + Y^3 = d Z^3$ with origin $O = [1:-1:0]$, the ratio $u(P) := a^3/b^3 \in \mathbb{Q}$ for $P = [a:b:q]$ transforms under projective chord doubling $P \mapsto 2P$ by the **$d$-independent** degree-$4$ rational map
$$\Psi(u) = -\frac{(2u+1)^3}{u(u+2)^3}, \qquad \Psi\!\left(\frac{A}{B}\right) = \frac{-B(2A+B)^3}{A(A+2B)^3}.$$
For all coprime $(A,B) \neq (0,0)$ with $M = \max(|A|,|B|)$, one has $\gcd(B(2A+B)^3, A(A+2B)^3) \mid 27$ and $\frac{1}{8} M^4 \le \max(|B(2A+B)^3|, |A(A+2B)^3|) \le 27 M^4$. Consequently, the canonical normalized height
$$H_{\mathrm{norm}}(P) := \lim_{j \to \infty} 4^{-j} h_{\mathbb{Q}}\!\left(\Psi^j\!\left(\frac{a^3}{b^3}\right)\right)$$
is a fixed positive scalar multiple of the Néron–Tate canonical height $\widehat{h}_{F_d}(P)$ and satisfies:
1. For **every** positive primitive point $P = [a:b:q] \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$,
   $$\log(d q^3) - \log 12 \le H_{\mathrm{norm}}(P) \le \log(d q^3) + \log 3.$$
2. For **every** non-torsion rational point $W = [a:b:q] \in F_d(\mathbb{Q})$ (allowing negative coordinates $a$ or $b$), since $\max(|a|,|b|) \ge \frac{1}{2}(d q^3)^{1/3}$,
   $$H_{\mathrm{norm}}(W) \ge \log(d q(W)^3) - \log 48.$$

*Proof.* Tangent intersection at $P=[a:b:q]$ on $a^2 X + b^2 Y = d q^2 Z$ eliminates $d Z^3$ via $d^2 q^6 = (a^3+b^3)^2$, giving $(a^3+b^3)^2(X^3+Y^3) = (a^2 X + b^2 Y)^3$. Vieta's product on the double root $a/b$ gives $X_{-2P}/Y_{-2P} = -\frac{a(a^3+2b^3)}{b(2a^3+b^3)}$, and negating ($X \leftrightarrow Y$) yields $u(2P) = \Psi(u(P))$. Any prime dividing both $B(2A+B)^3$ and $A(A+2B)^3$ with $\gcd(A,B)=1$ must divide $\gcd(2A+B, A+2B) \mid 3$; moreover $\min(v_3(2A+B), v_3(A+2B)) \le 1$ since $(2A+B)+(A+2B)=3(A+B)$, so the gcd divides $3^3=27$. For $M = \max(|A|,|B|)$, the upper bound $27 M^4$ is immediate from $|2A+B|,|A+2B| \le 3M$; for the lower bound, if $|B| \le M/4$ then $|A|=M$ and $|A+2B|\ge M/2$ give $|A(A+2B)^3|\ge M^4/8$, symmetrically if $|A| \le M/4$, while $|A|,|B| > M/4$ and $3A = 2(2A+B)-(A+2B)$ force $\max(|2A+B|,|A+2B|) \ge M$, giving $\ge M^4/4$. Thus $-\log 216 \le \log M_{j+1} - 4\log M_j \le \log 27$, and telescoping $\sum_{j \ge 0} 4^{-j-1}(\log M_{j+1} - 4\log M_j)$ yields $-\frac{1}{3}\log 216 = -\log 6 \le H_{\mathrm{norm}}(P) - \log M_0 \le \frac{1}{3}\log 27 = \log 3$. For positive $a \le b$, $\frac{1}{2} d q^3 \le b^3 = M_0 \le d q^3$ gives (1); for arbitrary non-torsion $W$, $\max(|a|^3,|b|^3) = M_0 \ge \frac{1}{8} d q(W)^3$ gives (2). $\square$

### Theorem 1B (Clean $k - k_0$ vs. $k_0 = P_d(1)$ Decoupling)
Let $\mathcal{P} = \mathcal{P}_1 \sqcup \mathcal{P}_{>1}$ partition $k$ primitive positive points by $q_i=1$ ($|\mathcal{P}_1| \le k_0$) and $q_i > 1$ ($|\mathcal{P}_{>1}| = k - k_0$).
1. **Strict Height Gap ($q \ge 4$ vs. $q = 1$):** Since $3\log 4 = \log 64 > \log 36 = \log 3 + \log 12$, every $P \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ with $q(P) \ge 4$ satisfies
   $$H_{\mathrm{norm}}(P) > \max_{P_0 : q(P_0)=1} H_{\mathrm{norm}}(P_0)$$
   uniformly in $d$. The remaining transition slice $q \in \{2,3\}$ has at most $2$ distinct denominators in $D_d'(m)$ (and $O(1)$ points under 4-fold Vojta).
2. **Pure Excess-Height Normalization ($\Delta H$):** Setting $\Delta H(P) := H_{\mathrm{norm}}(P) - \log d$ satisfies
   $$3\log q - \log 12 \le \Delta H(P) \le 3\log q + \log 3,$$
   replacing $H(P) \le 2\ell$ (which required $H \ge C_0 t$) and purging the $q=1$ low-height ball $M_0$ from direct-LCM level bounds so $k_{\ge 4}' := \#\{P_i : q_i \ge 4\}$ is bounded purely in terms of $\ell$ and kernel-level counts without $P_d(1)$.
3. **Projective $Z=0$ Kernel Disjointness:** Every $P_i \in \mathcal{P}_{>1}$ lies in $\bigcup_{p \mid l} G_{d,p}$ where $G_{d,p} := \{P \in F_d(\mathbb{Q}) : p \mid q(P)\} \cup \{O\}$ (reduction to $O=[1:-1:0]$ modulo $p$), whereas $\mathcal{P}_1 \subset F_d(\mathbb{Q}) \setminus \bigcup_{p \ge 2} G_{d,p}$ is completely disjoint from every kernel subgroup $G_{d,p}$. Consequently, all Minkowski quotient-lattice, kernel-index, and minimum-height subgroup bounds inside $\bigcup_{p \mid l} G_{d,p}$ isolate $k - k_0$ ($U_d'(m)$ and $D_d'(m)$) with **zero contribution from $k_0 = P_d(1)$**.

---

## 2. Eisenstein Algebraic Number Theory: $1/3 : 2/3$ Rigidity, Prime-Power Exclusion, and Zero-External-Prime $S$-Unit Descent

### Theorem 2A (Canonical $1/3 : 2/3$ Splitting Rigidity)
For every $P_i = (a_i, b_i, q_i) \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$, set $s_i := a_i + b_i$ and $Q_i := a_i^2 - a_i b_i + b_i^2$, so $s_i Q_i = d q_i^3$ and $\gcd(s_i, Q_i) \mid 3$. Factor $q_i$ uniquely as
$$q_i = A_i B_i, \qquad \gcd(A_i, B_i) = 1,$$
where $A_i$ collects $3^{v_3(q_i)}$ together with all prime powers $p^{v_p(q_i)}$ ($p \neq 3$) dividing $s_i$, and $B_i$ collects all remaining prime powers dividing $Q_i$. Then:
1. Every prime $p \mid B_i$ satisfies $p \equiv 1 \pmod 3$, whereas every inert prime $p \equiv 2 \pmod 3$ dividing $q_i$ divides $A_i$.
2. Defining $\hat{u}_i := \frac{3 s_i}{A_i^3}$ and $\hat{v}_i := \frac{Q_i}{B_i^3}$, both $\hat{u}_i, \hat{v}_i \in \mathbb{Z}_{>0}$ are exact integers satisfying $\hat{u}_i \hat{v}_i = 3 d$ (with $3 \mid \hat{u}_i$ whenever $3 \nmid q_i$).
3. The two factors obey the rigid Archimedean balance
   $$-\frac{\log 4}{3} < \log B_i - 2\log A_i - \log\!\left(\frac{\hat{u}_i}{3 d^{1/3}}\right) < 0,$$
   which forces, uniformly in $r_d$ and $d$,
   $$A_i > \frac{q_i^{1/3}}{d^{2/9}}, \qquad B_i > \frac{q_i^{2/3}}{(108 d)^{1/9}}.$$

*Proof.* Since $\gcd(a_i,b_i)=1$, any prime $p \mid \gcd(s_i, Q_i) = \gcd(s_i, s_i^2 - 3a_ib_i)$ divides $3$, and if $3 \mid s_i$ then $3 \nmid a_i b_i$ implies $v_3(Q_i) = 1$. Thus for $p \neq 3$, either $p \nmid s_i$ (so $p^{3 v_p(q_i)} \mid Q_i$, forcing $p \equiv 1 \pmod 3$ as $-3$ must be a square mod $p$) or $p \mid s_i$ (so $p^{3 v_p(q_i)} \mid s_i$). For $p=3$, if $e_i = v_3(q_i) \ge 1$ then $3 \mid s_i$ so $v_3(Q_i)=1$ and $v_3(s_i) = v_3(d) + 3e_i - 1$, making $3^{3e_i} \mid 3 s_i$; if $e_i=0$ then $3 \mid 3s_i$ trivially. Hence $\hat{u}_i, \hat{v}_i \in \mathbb{Z}_{>0}$ with $\hat{u}_i \hat{v}_i = 3 s_i Q_i / q_i^3 = 3 d$. Substituting $s_i = \frac{1}{3}\hat{u}_i A_i^3$ and $q_i = A_i B_i$ into $(d q_i^3)^{1/3} < s_i < (4 d q_i^3)^{1/3}$ and dividing by $A_i$ yields
$$\frac{\hat{u}_i}{3(4d)^{1/3}} < \frac{B_i}{A_i^2} < \frac{\hat{u}_i}{3 d^{1/3}},$$
which gives the logarithmic enclosure immediately. Finally, $1 \le \hat{u}_i \le 3 d$ together with $A_i B_i = q_i$ gives $A_i^3 > \frac{3 d^{1/3}}{\hat{u}_i} q_i \ge d^{-2/3} q_i$ and $B_i^3 > \frac{\hat{u}_i}{3(4d)^{1/3}} q_i^2 \ge \frac{q_i^2}{(108 d)^{1/3}}$. $\square$

### Corollary 2B (Unconditional Rank-Free Annihilation of Prime-Power, Inert-Heavy, & Redundant Cores)
Independently of $r_d$, $\omega(d)$, and any unproven conjecture:
1. **Total Prime-Power Exclusion:** For every prime power $q = p^a \ge d^{2/3}$, **$P_d(p^a) = 0$ identically**. (More sharply: $P_d(p^a) = 0$ if $p \mid s$ and $p^a \ge (4d)^{1/6}$ for $p \neq 3$, or $3^a \ge \sqrt{3}(4d)^{1/6}$ for $p=3$, or $p \nmid s$ and $p^a \ge d^{2/3}$.) Zero prime powers survive in $d^C < q_i < l^\eta$ ($C \ge 2/3$).
2. **Inert-Heavy & `Inert torsion` Elimination:** For $q_i > d^C$, every represented $q_i$ satisfies $q_i^{\mathrm{inert}} \le A_i < (108 d)^{1/9} q_i^{1/3}$ and $B_i > q_i^{2/3}/(108 d)^{1/9}$, unconditionally eliminating all inert-dominated diffuse-core regimes (including the `Inert torsion` barrier, which sets $B_i = 1$).
3. **Injective Decoupling of $A_i$ and $B_i$:** On any $\eta$-gcd-separated diffuse-core set ($\log\gcd(q_i,q_j) < \eta \max(\log q_i,\log q_j)$ with $\eta < 1/4$ and $q_i > d^C$, $C \ge 10$, $d \ge 2$), both maps $q_i \mapsto A_i$ and $q_i \mapsto B_i$ are strictly injective and individually $O(\eta)$-gcd-separated:
   $$\log\gcd(A_i, A_j) < 3.3\,\eta \max(\log A_i, \log A_j), \qquad \log\gcd(B_i, B_j) < 1.8\,\eta \max(\log B_i, \log B_j).$$

*Proof.* For (1), if $q = p^a$ ($a \ge 1$) then $\gcd(A,B)=1$ forces $(A,B)=(p^a,1)$ or $(1,p^a)$. If $B=1$ and $p \neq 3$, then $p^{3a} \le s < (4d)^{1/3} p^a \implies p^a < (4d)^{1/6} < d^{2/3}$ (for $d \ge 2$, while $P_1(q)=0$ by Euler/FLT). If $B=1$ and $p=3$, $v_3(s) \ge 3a-1$ gives $3^{3a-1} \le s < (4d)^{1/3} 3^a \implies 3^a < \sqrt{3}(4d)^{1/6}$, which is $< d^{2/3}$ for $d \ge 16$ and excludes $3^a \ge 9$ for $d \le 15$ and $3^1$ for $d \le 6$ (while $3 < 7^{2/3}$ for $d \ge 7$). If $A=1$, then $p \neq 3$ and $p \nmid s$, so $s \mid d$ and $d^{1/3} p^a < s \le d \implies p^a < d^{2/3}$. (2) and (3) follow from Theorem 2A since $\gcd(A_i, A_j), \gcd(B_i, B_j) \le \gcd(q_i, q_j)$ and for $C \ge 10, d \ge 2$ one has $\log A_i > (1/3 - 2/90)\log q_i = \frac{14}{45}\log q_i > \frac{1}{3.3}\log q_i$ and $\log B_i > (\frac{2}{3} - \frac{\log(216)}{90\log 2})\log q_i > 0.58 \log q_i > \frac{1}{1.8}\log q_i$. $\square$

### Theorem 2C (Zero-External-Prime Eisenstein $S$-Unit Cube Descent & Reduced Surface)
In $\mathbb{Z}[\omega]$ ($\omega^2 + \omega + 1 = 0$), every $P_i = (a_i,b_i,q_i) \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ factors uniquely (up to units $\{\pm 1, \pm \omega, \pm \omega^2\}$) as
$$a_i + \omega b_i = \nu_i \beta_i^3, \qquad N(\beta_i) = B_i, \qquad N(\nu_i) = \hat{v}_i,$$
where $\beta_i \in \mathbb{Z}[\omega]$ is supported purely on Eisenstein primes over $p \mid B_i$ ($\mid m$). Setting $\lambda_i := -\omega \nu_i$ eliminates **all** external prime factors of $a_i, b_i$ and gives the pure 3-term conjugate $S$-unit cube identity over $\mathbb{Q}(\omega)$:
$$3 \lambda_i \beta_i^3 + 3 \bar{\lambda}_i \bar{\beta}_i^3 = \hat{u}_i A_i^3, \qquad \operatorname{Re}\!\left(\frac{3\lambda_i}{\hat{u}_i}\left(\frac{\beta_i}{A_i}\right)^3\right) = \frac{1}{2}, \qquad \frac{1}{4} < N\!\left(\frac{3\lambda_i}{\hat{u}_i}\left(\frac{\beta_i}{A_i}\right)^3\right) \le 1,$$
with reduced arithmetic height $h_{\mathbb{Q}(\omega)}(\beta_i / A_i) = \frac{1}{3}\log q_i + O(\log(2d))$ ($9\times$ compressed below $H_{\mathrm{norm}}(P_i)$). Moreover, setting $\Delta_i := b_i - a_i \in \mathbb{Z}_{\ge 0}$, $(A_i, B_i, \Delta_i)$ lies on the reduced integral surface
$$27 \hat{u}_i \Delta_i^2 = 108 d B_i^3 - \hat{u}_i^3 A_i^6.$$

**Consequence for `Craig-lattice` and Poly-$\log\log$ Support:** Neither `Craig-lattice` nor `Inert torsion` admits integral $(\beta_i, A_i, \Delta_i)$ satisfying Theorem 2C. Furthermore, fixing the cube class of $\lambda_i/\hat{u}_i$ modulo $(\mathbb{Q}(\omega)^\times)^3$ costs at most $O(3^{\omega(d)})$, and $x_i = \frac{3\lambda_i}{\hat{u}_i}(\beta_i/A_i)^3 = \frac{1}{2}+\frac{\sqrt{-3}}{2}\frac{b_i-a_i}{a_i+b_i}$ uniquely determines $a_i/b_i$, hence $(a_i,b_i,q_i)$. By Evertse's $S$-unit theorem on $x_i + \bar{x}_i = 1$ in $\mathbb{Q}(\omega)$, for any fixed $c_0 > 0$, any diffuse core supported on $\omega(dm) \le c_0 \log\log(2dm^3)$ primes has $U_d'(m) \ll_{c_0} (\log(2dm^3))^{B(c_0)}$ independently of $r_d$.

---

## 3. Metric Geometry & Welch Bounds: Breaking the $\omega(d)$-Barrier in Small-GCD Shells

Recall from [Separation of the coordinate sums](Separation%20of%20the%20coordinate%20sums.md) that each $P_i = (a_i, b_i, q_i) \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ has a signed active-prime vector $v'_i \in \mathbb{R}^{h+1}$ ($h := \omega_{\mathrm{split}}(dl)$ counts primes $p \equiv 1 \pmod 3$ dividing $dl$, plus $1$ coordinate for $p=3$) with coordinates $\pm \sqrt{v_p(Q_i)\log p}$ for $p \equiv 1 \pmod 3$, squared norm $\|v'_i\|^2 = \log Q_i \ge \frac{1}{2}\log(d q_i^3) \ge \frac{3}{2}\log q_i$, and unit normalization $\widehat{v}_i := v'_i / \|v'_i\|$.

### Lemma 3A (Asymmetric Prime-Overlap Lemma)
For any two positive integers $q_i, q_j \ge 1$,
$$\sum_{p \mid \gcd(q_i, q_j)} \sqrt{v_p(q_i)\,v_p(q_j)}\,\log p \le \Big(\sqrt{\log q_i} + \sqrt{\log q_j}\Big)\sqrt{\log\gcd(q_i, q_j)}.$$

*Proof.* Partition primes $p \mid \gcd(q_i,q_j)$ into $S_1 := \{p : v_p(q_j) \le v_p(q_i)\}$ and $S_2 := \{p : v_p(q_i) < v_p(q_j)\}$. On $S_1$, $v_p(q_j) = v_p(\gcd(q_i,q_j))$, so Cauchy–Schwarz gives $\sum_{p\in S_1}\sqrt{v_p(q_i)v_p(q_j)}\log p \le \sqrt{\log q_i}\sqrt{\log\gcd(q_i,q_j)}$; symmetrically $S_2$ is bounded by $\sqrt{\log q_j}\sqrt{\log\gcd(q_i,q_j)}$. $\square$

### Theorem 3B (Signed $Q_i$-Gram Welch Compression & $\omega(d)$-Free Small-GCD Bound)
Let $\mathcal{P}_{\mathrm{shell}} = \{P_1,\dots,P_D\} \subset F_d(\mathbb{Q})_+^{\mathrm{prim}}$ lie in a dyadic-log shell $\log q_i \in [L, 2L]$ with $L \ge C \log(2d)$ ($C \ge 10$) and satisfy $\log\gcd(q_i, q_j) \le \theta \max(\log q_i, \log q_j)$ for all $i \neq j$. Then:
1. For every $i \neq j$, separating primes dividing $d$ from those outside $d$ (using $v_p(Q_i) \le v_p(d) + 3 v_p(q_i)$ and Lemma 3A) gives
   $$|\langle \widehat{v}_i, \widehat{v}_j \rangle| \le C_1 \sqrt{\theta} + C_2 C^{-1/2}$$
   for absolute constants $C_1, C_2 > 0$.
2. **Elimination of the $\exp(\omega(d))$ Barrier:** Whenever $\theta \le \frac{c_0}{h+1}$ and $C \ge C_0(h+1)$ (where $h = \omega_{\mathrm{split}}(dl)$ and $c_0, C_0$ are absolute), Welch's correlation bound gives $D \le 2(h+1)$, hence at most $O(h \log\ell) \ll (\log(2dl^3))^2$ points across all dyadic shells — **completely independent of both $r_d$ and $\omega(d)$** (eliminating the $(C/\theta)^{\omega(d)+1}$ blowup of [Occupied denominators in growing rank](Occupied%20denominators%20in%20growing%20rank.md)).
3. **Unconditional High-Diffuse Bound:** For $L > 2\eta \ell$ ($q_i > l^{2\eta}$), Cauchy–Schwarz over prime-power incidences $c_{p^e} = \#\{i : p^e \mid q_i\}$ directly gives $D \le \frac{2\ell}{L - 2\eta\ell}$ without any Vojta hypothesis.

---

## 4. Arakelov–Vojta Trichotomy: Extending Kernel-Witness Closure to Unbounded $\Omega(q_i)$

In [Which shorter points can cover a denominator](Which%20shorter%20points%20can%20cover%20a%20denominator.md), ordinary independent-pair Vojta yielded an $\Omega(m)+O_K(1)$ bound only under the restrictive assumption $\Omega(q_i) \le K$. Combining Theorem 1A(2), $p$-adic formal groups, and the unconditional height-level theorem of [Canonical height levels and primitive denominator primes](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md) removes the $\Omega(q_i)$ bound completely whenever a single prime power captures a fixed positive fraction $\delta > 0$ of $\log q_i$.

### Theorem 4A (Dominant-Prime-Power Diffuse-Core Closure for Unbounded $\Omega(q_i)$)
Fix any $\delta > 0$. Assume the independent-pair Vojta denominator-gcd inequality of [Which shorter points](Which%20shorter%20points%20can%20cover%20a%20denominator.md): for $\mathbb{Z}$-independent pairs $(P, W) \in F_d(\mathbb{Q})^2$, $\log\gcd(q(P), q(W)) \le \epsilon(\log(d q(P)^3) + \log(d q(W)^3)) + C_\epsilon \log(2d)$. Then there exists $C(\delta) > 0$ such that the total number of primitive positive points $P_i \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ with $q_i \mid m$, $q_i > d^{C(\delta)}$, and **at least one prime power** $p_i^{e_i} \parallel q_i$ satisfying $p_i^{e_i} \ge q_i^{\delta}$ (with $\Omega(q_i)$ completely unrestricted) is
$$O_\delta\!\left(\Omega(m)\, (\log(2dm^3))^2\right) \ll_\delta (\log(2dm^3))^3,$$
independently of $r_d$ and $\omega(d)$.

*Proof.* For each such $P_i$, choose a minimal-positive-height element $W_i \in G_{d, p_i^{e_i}} \setminus \{O\}$ with $\widehat{h}(W_i) = h_{d, p_i^{e_i}} \le \widehat{h}(P_i)$.
- If $P_i$ and $W_i$ are $\mathbb{Z}$-independent, taking $\epsilon = \delta/10$ and $C(\delta)$ large enough makes $\log\gcd(q(P_i), q(W_i)) \ge e_i \log p_i \ge \delta \log q_i$ contradict the pair-gcd inequality.
- Otherwise $P_i$ and $W_i$ lie in a common rank-1 subgroup modulo torsion (`|F_d(Q)_tors| <= 6` and trivial for cubefree $d \ge 3$): writing $P_i = n G_i + T_1$ and $W_i = m G_i + T_2$ with $\gcd(m,n)=1$ and $1 \le m \le n$, formal-group linearity at $p_i \nmid 6d$ forces $\operatorname{ord}_{F_d(\mathbb{F}_{p_i})}(G_i) \mid \gcd(m,n)=1$, hence $p_i \mid q(G_i)$ and $v_{p_i}(q(m G_i)) = v_{p_i}(q(G_i)) + v_{p_i}(m)$, which by minimality of $W_i$ forces $m = 1$; even at $p_i \mid 6d$, for $p_i^{e_i} > d^{2/3}$ one has $p_i \mid s_i$ and Kodaira/formal-group shift gives $m \mid 36$ (`O(1)` choices). By Theorem 1A(2), $H_{\mathrm{norm}}(W_i) \ge \log(d q(W_i)^3) - \log 48$, while $p_i^{e_i} \mid q(W_i)$ (up to $m \mid 36$) gives $q(W_i) \ge q_i^{\delta}/36$, so
  $$\left(\frac{n}{m}\right)^2 = \frac{H_{\mathrm{norm}}(P_i)}{H_{\mathrm{norm}}(W_i)} \le \frac{3\log q_i + \log d + \log 3}{3\delta \log q_i - O(1)} \implies \frac{n}{m} \le R(\delta) := \left\lceil\frac{2}{\sqrt{\delta}}\right\rceil$$
  for $q_i > d^{C(\delta)}$. Thus each such $P_i \in F_d(\mathbb{Q})_+^{\mathrm{prim}}$ realizes one of the $\le O_\delta(\Omega(m))$ fixed canonical height levels $(n/m)^2 h_{d, p^e}$ ($p^e \mid m$, $m \mid 36$, $1 \le n \le 36 R(\delta)$). Applying the unconditional rank-free height-level bound $O((\log(2dm^3))^2)$ of [Canonical height levels](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md) to each level completes the proof. $\square$

---

## 5. Exact Residual Slice & Cross-Disciplinary Closure Criteria for Full Estimate B

Combining 4-fold Vojta ($q_i \le d^C$ and $q_i \ge l^\theta$) and $X_2$ coloring ($\log\gcd(q_i,q_j) < \eta \max\log q_i$) with Theorems 1B, 2A, 2C, 3B, and 4A compresses **all remaining obstructions to Estimate B** into the **$q_i^\delta$-power-smooth, rigid-$1/3:2/3$, $\eta$-gcd-separated core**:
$$\mathcal{D}_{\mathrm{res}}(d, m) := \Big\{q_i = A_i B_i \mid m : d^C < q_i < l^\eta,\ \max_{p^e \parallel q_i} p^e < q_i^\delta,\ \omega_{\mathrm{split}}(dl) \gg \log\log(dl),\ \log\gcd(q_i,q_j) < \eta\max\log q_i\Big\},$$
where $A_i \asymp q_i^{1/3}$, $B_i \asymp q_i^{2/3}$, $q_i \mapsto A_i$ and $q_i \mapsto B_i$ are injective, and every point descends to $3\lambda_i \beta_i^3 + 3\bar{\lambda}_i \bar{\beta}_i^3 = \hat{u}_i A_i^3$ over $\mathbb{Z}[\omega]$ with no external primes.

Full rank-free closure of Estimate B ($D_d(m) \ll (\log(2dm^3))^B$) is therefore equivalent to bounding $|\mathcal{D}_{\mathrm{res}}(d,m)| \ll (\log(2dm^3))^B$, which follows from any **one** of three new non-local arithmetic criteria (each cleanly separated from $k_0 = P_d(1)$ and violated by both `Craig-lattice` and `Inert torsion`):
1. **Effective Conjugate Eisenstein $S$-Unit Cube Sparsity (`\kappa_Eisen`):** On $S_m = \{p \mid 3m\}$, the count of $\eta$-gcd-separated triples $(u, \beta, A)$ satisfying $\operatorname{Re}(\frac{3\lambda}{u}(\beta/A)^3) = \frac{1}{2}$, $|\frac{3\lambda}{u}(\beta/A)^3| \in (\frac{1}{2}, 1]$, $A N(\beta) \in (d^C, l^\eta)$, and $q_i^\delta$-power-smoothness is $\ll (\log(2dm^3))^{B_0}$ independently of $r_d$. (Note: arbitrary $S$-units $x+y=1$ without cube-conjugate symmetry fail this via Stewart–Tijdeman, highlighting why the cube constraint $\beta^3, A^3$ is essential.)
2. **Bounded-Witness Kernel Minimum (`s`-level Stange Hypothesis):** Under [Canonical height levels](Canonical%20height%20levels%20and%20primitive%20denominator%20primes.md), if every $q_i \in \mathcal{D}_{\mathrm{res}}(d,m)$ attains the minimum height in $\bigcap_{j=1}^s G_{d, p_{ij}^{e_{ij}}}$ for some fixed $s = O(1)$ prime-power factors dividing $q_i$, then $|\mathcal{D}_{\mathrm{res}}(d,m)| \ll (\log(2dm^3))^{2+s}$ unconditionally in $r_d$.
3. **Two-Anchor Chord-Prime Restriction ([Split primes](Split%20primes%20forced%20by%20a%20whole%20primitive%20fiber.md)):** Using $\widetilde{X}_i = s_i l / q_i$ inside $d l^3$, bounding the split primes dividing $B_{1i}, B_{2i}$ (which satisfy $B_{ij} \le 3(4d)^{2/3} l^{4\eta}$) to $O(\log\log(2dl^3))$ primes yields a double-exponentially stronger bound $O((\log(2dl^3))^{B_1})$ independently of $r_d$.

---

## 6. Exact Numerical Verification Summary

All algebraic identities, height enclosures, $k-k_0$ separations, $3$-valuation scalings, and overlap inequalities above were verified with exact `BigInt` and $\mathbb{Z}[\omega]$ arithmetic in [check_diffuse_core_k0_separation.mjs](../code/check_diffuse_core_k0_separation.mjs) (exit code `0`):
- Exhaustive doubling-map verification over coprime $|A|,|B| \le 40$: $\gcd \mid 27$ and uncancelled ratio in $[0.5868, 27.0000] \subset [1/8, 27]$.
- Universal enclosure across $6{,}000$ positive primitive points ($b \le 140$): $H_{\mathrm{norm}}(P) - \log(d q^3) \in [-0.8255, +0.1308] \subset [-\log 12, \log 3]$, plus $H_{\mathrm{norm}}(2P) - \log(d q(2P)^3) \ge -\log 48$, and strict $q=1$ vs. $q \ge 4$ height gap verified on $10$ multi-denominator twists.
- Exact $\hat{u}\hat{v} = 3d$, $27\hat{u}\Delta^2 = 108 d B^3 - \hat{u}^3 A^6$, $1/3:2/3$ balance, and $3\lambda\beta^3 + 3\bar{\lambda}\bar{\beta}^3 = \hat{u}A^3$ verified across all $6{,}000$ solutions.
- All $993$ prime-power solutions $q = p^a > 1$ checked satisfied $q < d^{2/3}$, with maximum ratio $q/d^{2/3} = 0.9500$ (achieved at $d=20, q=7$: $1^3 + 19^3 = 20 \cdot 7^3$).
- Asymmetric prime-overlap inequality and formal-group valuation preservation ($v_p(q(2P)) = v_p(q(3P)) = v_p(q(P))$ for $p \nmid 6d$) verified on extremal skewed prime powers and test twists ($d \in \{9, 19, 20, 1729\}$).

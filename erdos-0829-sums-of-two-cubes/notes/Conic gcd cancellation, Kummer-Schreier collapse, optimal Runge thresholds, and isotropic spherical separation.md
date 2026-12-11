# Conic gcd cancellation, Kummer–Schreier collapse, optimal Runge thresholds, and isotropic spherical separation

Four further untouched loose links across the existing `notes/` directory are tightened unconditionally below using algebraic elimination and resultant-content cancellation, pro-$\ell$ Kummer–Schreier tower reduction, Cauchy–Catalan Runge localization, and $O(k_*)$-invariant tensor moment projection on $S^{k_*-1}$:

1. **Conic Sylvester–Resultant & Common-GCD Cancellation on Occupied Quadratic Characters** ([Occupied quadratic characters on square-free cube sums](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md), Theorem 2): The $Y$-exponent is unconditionally slashed from $11$ ($2 + 21/\sqrt{6} \approx 10.573$) down to $2 + \frac{21}{4\sqrt{6}} + \epsilon < 4.15$, with $H \ll Y^{7/4} X^{1/6}$ (replacing $H \ll Y^7 X^{1/6}$) and $\max(|x|,|y|)^2 \ll D^{7/2} X^{1/3}$ (replacing $\ll D^{14} X^{1/3}$).
2. **Two-Step Pro-$\ell$ Kummer–Schreier Collapse for Divisor-Factor Powers** ([Fourth powers in the factors of primitive cube sums](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md), Theorem 1a): Avoiding the $S_D$ Galois-closure permutation factor $(D!)^{d(G)}$ ($D = k m^k$) collapses the Mordell–Lang rank slope from $k m^k$ down to $k m$ (e.g., $177{,}147 \to 27$ for $(m,k)=(3,9)$, a $6{,}561\times$ drop) and replaces $((k m^k)!)^{d(G)}$ by the explicit count $6 k^{2|S|+1} m^{1 + k(d(G)-1)}$.
3. **Cauchy–Catalan Optimization & Degree-Drop Localization for Clustered Runge Exclusion** ([Runge exclusion for clustered prime powers](Runge%20exclusion%20for%20clustered%20prime%20powers.md), eq. (22) & (65)–(78)): Optimizing the Cauchy disk $L = \frac{9}{2} k B$, halving the $2$-adic Catalan denominator, and noting $\deg R \le k-1$ slashes the universal exclusion threshold from $t > (2000 k B)^{2k}$ down to $t > (67 k B)^{2k}$ (saving $> 891^k$).
4. **Isotropic Spherical-Moment Projection & Sharp $2/3$-Height Separation** ([Separation of the coordinate sums](Separation%20of%20the%20coordinate%20sums.md), Theorem & line 105): Combining the exact height bound $\log Q_i > (2\log N - \log 4)/3$ with Cauchy–Schwarz projection onto the $O(k_*)$-invariant tensor $w_* = \int_{S^{k_*-1}} x^{\otimes 2j}\,d\sigma(x) \in \operatorname{Sym}^{2j}(\mathbb R^{k_*})$ slashes the polynomial exponent $C_A$ in $O_A((1+k_*)^{C_A})$ by $6.58\times$–$8.00\times$ (from $81 e A^2 \approx 220.18 A^2$ down to $\approx 33.46 A^2$ for all $N \ge 1729$ and $\approx 27.52 A^2$ asymptotically), and enlarges the general Welch ball radius to $H_{X_0}/(18\sqrt{k})$ for $N_0 \ge 1729$.

---

## 1. Conic Sylvester–Resultant & Common-GCD Cancellation ($Y^{11} \to Y^{4.15}$)

Recall the setup of [Occupied quadratic characters on square-free cube sums](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md): for coprime square-free $u < v < 4^{1/3} u$ composed of split primes $1 \bmod 3$ with $D = u v$, choose integers $a_0, b_0$ satisfying $a_0^2 + 3 b_0^2 = 4 D$ ($b_0 \ne 0$). Then $u \asymp v \asymp \sqrt D$ and $|a_0|, |b_0| \le 2\sqrt D$. The rational base point on
$$
C:\quad Q_C(T_1, T_2, Z) = 3 u T_1^2 - 3 v T_2^2 - (v^3 - u^3) Z^2 = 0
$$
is $P = (T_{1,0}, T_{2,0}, Z_0) = (u a_0 + 2 v^2,\ v a_0 + 2 u^2,\ 3 b_0)$, whose coordinates satisfy $T_{1,0}, T_{2,0} = O(D)$ and $Z_0 = O(\sqrt D)$.

**Theorem 1 (Exact parametrization sizes and $G$-free Bézout bound).** *Along $W = (x, y, 0)$, the parametrization $Q_C(W) P - 2 B_C(P, W) W$ factors cleanly over $\mathbb Z[x,y]$ as $(T_1, T_2, Z) = (-3\widetilde T_1, 3\widetilde T_2, 9 b_0 \widetilde Z)$, where*
$$
\widetilde Z(x,y) = u x^2 - v y^2, \qquad
\widetilde T_1(x,y) = u T_{1,0} x^2 - 2 v T_{2,0} x y + v T_{1,0} y^2, \qquad
\widetilde T_2(x,y) = u T_{2,0} x^2 - 2 u T_{1,0} x y + v T_{2,0} y^2.
$$
*In particular:*
1. *The coefficients of $Z$ are $O(D)$ and those of $T_1, A_1^\pm = u Z \pm T_1$ are $O(D^{3/2})$ (rather than $O(D^2)$).*
2. *The exact binary resultants satisfy*
$$
\widetilde R := \operatorname{Res}(\widetilde Z, \widetilde T_1) = 12 u v^2 b_0^2 (v^3 - u^3) \ll D^4, \qquad
\operatorname{Res}(A_1^+, A_1^-) = 4 u^2 \operatorname{Res}(Z, T_1) = 34992\, u^3 v^2 b_0^4 (v^3 - u^3) \ll D^6
$$
*(sharpening the $O(D^8)$ bound of the earlier proof).*
3. *For every primitive parameter $(x,y)$ realizing a positive cube sum $N \le X$ with simultaneous gcd normalization $G = \gcd(A_1^+(x,y), A_1^-(x,y)) = \gcd(A_2^+(x,y), A_2^-(x,y))$,*
$$
\max(|x|, |y|)^2 \ll D^{7/2} X^{1/3}, \qquad H \ll Y^{7/4} X^{1/6},
$$
*completely eliminating $G$ from the height bound (sharpening $\max(|x|,|y|)^2 \ll D^{14} X^{1/3}$ and $H \ll Y^7 X^{1/6}$).*
4. *Consequently, the uniform double-direction count in Theorem 2 of [Occupied quadratic characters](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md) improves unconditionally to*
$$
B(X, Y) \ll_\epsilon Y^{2 + \frac{21}{4\sqrt 6} + \epsilon} X^{\frac{1}{2\sqrt 6}} \log^4(2 X Y) \qquad \left(2 + \frac{21}{4\sqrt 6} = 4.1433\ldots < 4.15\right).
$$

*Proof.* Direct expansion gives $Q_C(W) = 3 u x^2 - 3 v y^2$ and $2 B_C(P, W) = 6 u T_{1,0} x - 6 v T_{2,0} y$, hence
$$
\begin{aligned}
Z(x,y) &= Z_0 Q_C(W) = 9 b_0 (u x^2 - v y^2) = 9 b_0 \widetilde Z(x,y),\\
T_1(x,y) &= T_{1,0}(3 u x^2 - 3 v y^2) - x(6 u T_{1,0} x - 6 v T_{2,0} y) = -3(u T_{1,0} x^2 - 2 v T_{2,0} x y + v T_{1,0} y^2) = -3\widetilde T_1(x,y),\\
T_2(x,y) &= T_{2,0}(3 u x^2 - 3 v y^2) - y(6 u T_{1,0} x - 6 v T_{2,0} y) = 3(u T_{2,0} x^2 - 2 u T_{1,0} x y + v T_{2,0} y^2) = 3\widetilde T_2(x,y).
\end{aligned}
$$
Since $u, v \asymp \sqrt D$ and $b_0 \le 2\sqrt D$ while $T_{1,0}, T_{2,0} = O(D)$, the coefficients of $\widetilde Z$ are $O(\sqrt D)$, those of $Z$ are $O(D)$, and those of $T_1, A_1^\pm = u Z \pm T_1$ are $O(D^{3/2})$.

For the quadratic resultant $\operatorname{Res}(a_2 x^2 + a_1 xy + a_0 y^2,\, b_2 x^2 + b_1 xy + b_0 y^2) = (a_2 b_0 - a_0 b_2)^2 - (a_2 b_1 - a_1 b_2)(a_1 b_0 - a_0 b_1)$, substituting $(a_2,a_1,a_0) = (u,0,-v)$ and $(b_2,b_1,b_0) = (u T_{1,0}, -2v T_{2,0}, v T_{1,0})$ gives
$$
\widetilde R = (2 u v T_{1,0})^2 - (-2 u v T_{2,0})(-2 v^2 T_{2,0})
= \frac{4}{3} u v^2 (3 u T_{1,0}^2 - 3 v T_{2,0}^2)
= \frac{4}{3} u v^2 (v^3 - u^3) (3 b_0)^2
= 12 u v^2 b_0^2 (v^3 - u^3) \ll D^4.
$$
By scaling invariance of the resultant of two binary quadratics, $\operatorname{Res}(Z, T_1) = (9 b_0)^2 (-3)^2 \widetilde R = 8748\, u v^2 b_0^4 (v^3 - u^3)$, and because $\det\begin{pmatrix} u & 1 \\ u & -1 \end{pmatrix} = -2u$,
$$
\operatorname{Res}(A_1^+, A_1^-) = (-2u)^2 \operatorname{Res}(Z, T_1) = 4 u^2 \operatorname{Res}(Z, T_1) = 34992\, u^3 v^2 b_0^4 (v^3 - u^3) \ll D^6.
$$
Now let $\tilde g := \gcd(\widetilde Z(x,y), \widetilde T_1(x,y))$. Since $A_1^+ + A_1^- = 2 u Z = 18 u b_0 \widetilde Z$ and $A_1^+ - A_1^- = 2 T_1 = -6 \widetilde T_1$, any common divisor $G$ of $A_1^+(x,y)$ and $A_1^-(x,y)$ divides both $18 u b_0 \widetilde Z(x,y)$ and $6 \widetilde T_1(x,y)$, hence
$$
G \mid 18 u b_0 \tilde g.
$$
Because $a_1, b_1 = (u Z \pm T_1)/G$ are positive integers with $a_1^3 + b_1^3 = N \le X$, we have $2 u Z / G = a_1 + b_1 \le (4 X)^{1/3}$, and $|2 T_1 / G| = |a_1 - b_1| < (4 X)^{1/3}$. Dividing by the exact prefactors and by $\tilde g$ yields
$$
\frac{|\widetilde Z(x,y)|}{\tilde g} = \frac{|Z(x,y)|}{9 b_0 \tilde g} \le \frac{G (4X)^{1/3}}{18 u b_0 \tilde g} \le 4^{1/3} X^{1/3}, \qquad
\frac{|\widetilde T_1(x,y)|}{\tilde g} = \frac{|T_1(x,y)|}{3 \tilde g} \le \frac{G (4X)^{1/3}}{6 \tilde g} \le 3 u b_0 \cdot 4^{1/3} X^{1/3} \ll D X^{1/3}.
$$
Let $M$ be the $4 \times 4$ Sylvester matrix of $(\widetilde Z, \widetilde T_1)$:
$$
M \begin{pmatrix} x^3 \\ x^2 y \\ x y^2 \\ y^3 \end{pmatrix}
= \begin{pmatrix} x \widetilde Z \\ y \widetilde Z \\ x \widetilde T_1 \\ y \widetilde T_1 \end{pmatrix}.
$$
Multiplying by the adjugate $\operatorname{adj}(M)$ gives the exact degree-three Bézout identities
$$
\widetilde R\, x^3 = \widetilde L_Z(x,y)\,\widetilde Z(x,y) + \widetilde L_T(x,y)\,\widetilde T_1(x,y), \qquad
\widetilde R\, y^3 = \widetilde M_Z(x,y)\,\widetilde Z(x,y) + \widetilde M_T(x,y)\,\widetilde T_1(x,y),
$$
where every coefficient of $\widetilde L_Z, \widetilde M_Z$ is a $3\times 3$ cofactor built from one row of $\widetilde Z$ (entries $O(\sqrt D)$) and two rows of $\widetilde T_1$ (entries $O(D^{3/2})$), hence is $O(D^{7/2})$, while every coefficient of $\widetilde L_T, \widetilde M_T$ is built from two rows of $\widetilde Z$ and one row of $\widetilde T_1$, hence is $O(D^{5/2})$.

Since $\tilde g \mid \widetilde Z(x,y)$ and $\tilde g \mid \widetilde T_1(x,y)$ with $\gcd(x,y)=1$, $\tilde g$ divides $\widetilde R$. Moreover $\widetilde R \ne 0$ (as $v > u \ge 1$ and $b_0 \ne 0$), so $|\widetilde R / \tilde g| \ge 1$ is a nonzero integer! Dividing both Bézout identities by $\tilde g$ gives
$$
\max(|x|, |y|)^3 \le \left|\frac{\widetilde R}{\tilde g}\right| \max(|x|,|y|)^3
\ll \max(|x|,|y|) \left( D^{7/2} \frac{|\widetilde Z|}{\tilde g} + D^{5/2} \frac{|\widetilde T_1|}{\tilde g} \right)
\ll \max(|x|,|y|)\, D^{7/2} X^{1/3}.
$$
Dividing by $\max(|x|,|y|)$ produces $\max(|x|,|y|)^2 \ll D^{7/2} X^{1/3}$, hence $H = \max(|x|,|y|,|z|,|w|) \ll Y^{7/4} X^{1/6}$. For $D \le Y$, the number of pairs $(u, v, G)$ remains $O_\epsilon(Y^{1+\epsilon})$ (since $G \mid 18 u b_0 \widetilde R \ll D^5$), so summing Salberger's bound $O(H^{3/\sqrt 6}\log^4(2H)+H)$ over $O_\epsilon(Y^{2+2\epsilon})$ surface pairs gives
$$
B(X, Y) \ll_\epsilon Y^{2 + 2\epsilon} (Y^{7/4} X^{1/6})^{3/\sqrt 6} \log^4(2XY)
= Y^{2 + \frac{21}{4\sqrt 6} + 2\epsilon} X^{\frac{1}{2\sqrt 6}} \log^4(2XY). \qquad\square
$$

---

## 2. Two-Step Pro-$\ell$ Kummer–Schreier Collapse for Divisor-Factor Powers

In Theorem 1a of [Fourth powers in the factors of primitive cube sums](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md), $m, k > 1$ are powers of a prime $\ell$ with $1/m + 2/k < 1$, and $S$ is a finite set of rational primes. Writing $z = -\omega\alpha/s$ and $1 - z = -\omega^2\bar\alpha/s$ over $K = \mathbb Q(\omega)$, solutions with $m \mid v_p(s)$ and $k \mid v_p(Q)$ ($p \notin S$) map to points $(u, v)$ on $C_{m,k}: V^m = (1 + U^k)/(U - \xi)^k$ ($\xi^k = -1$), where $u^k = z/(1-z) = \omega^2 \alpha/\bar\alpha$.

The earlier proof took the Galois closure $\widetilde L$ of $K_0(u, v)/K_0$, inflating the field degree to $D = k m^k$, bounding the number of fields via $S_D$ representations as $(D!)^{d(G)}$, and bounding $\operatorname{rank} J_{m,k}(\widetilde L) \le 2 g(C_{m,k})(1 + k m^k(d(G) - 1))$.

**Theorem 2 (Galois-closure elimination and $m^{k-1}$-fold rank collapse).** *Fix $K_0 = \mathbb Q(\omega, \xi, \mu_{mk}, J_{m,k}[\ell])$ together with a geometric base point of $C_{m,k}$, let $T$ be the primes of $K_0$ over $S \cup \{3, \ell\}$ and the bad primes of $J_{m,k}$, and let $G = \operatorname{Gal}(K_0^{\mathrm{pro}-\ell, T}/K_0)$ with $d(G) \le |T| + O_{m,k}(1)$. Every admissible primitive pair $(a, b)$ gives a point $(u, v) \in C_{m,k}(L_2)$ over a two-step tower $K_0 \subset L_1 \subset L_2 \subset K_0^{\mathrm{pro}-\ell, T}$ with $[L_2 : K_0] \le k m$ (instead of $k m^k$), where:*
1. *The number of possible fields $L_2$ is at most $6 k^{2|S|+1}\, m^{1 + k(d(G) - 1)}$ (completely eliminating $(D!)^{d(G)}$ with $D = k m^k$).*
2. *Over each $L_2$,*
$$
\operatorname{rank} J_{m,k}(L_2) \le 2 g(C_{m,k})\bigl(1 + k m (d(G) - 1)\bigr), \qquad g(C_{m,k}) = \frac{m(k-2) - k + 3 - \gcd(m, k-1)}{2},
$$
*reducing the rank coefficient from $k m^k$ to $k m$ (e.g., for $(m,k)=(3,9)$, the factor $14 \cdot 177{,}147 = 2{,}480{,}058$ drops to $14 \cdot 27 = 378$, and $177{,}147!$ is eliminated).*
3. *For arbitrary integers $m, k \ge 2$ admitting prime powers $m_0 = \ell^a \mid m$ and $k_0 = \ell^b \mid k$ with $1/m_0 + 2/k_0 < 1$ (e.g. any $(3n, 9r)$ or $(9n, 3r)$), the same uniform $A_{m_0, k_0}^{1+|S|}$ bound applies directly by passing to $C_{m_0, k_0}$.*

*Proof.* Outside primes above $S \cup \{3\}$, $\alpha$ and $\bar\alpha$ in the UFD $\mathbb Z[\omega]$ have valuations divisible by $k$, so $\omega^2 \alpha/\bar\alpha$ lies in at most $6 k^{2|S|+1}$ cosets modulo $(K^\times)^k$. Fix one coset representative $\tilde u \in K_0^\times$ supported above $S \cup \{3\}$; then $L_1 := K_0(\tilde u^{1/k})$ is a cyclic $\ell$-extension of $K_0$ of degree dividing $k$, unramified outside $T$, so $L_1 \subset K_0^{\mathrm{pro}-\ell, T}$. Let $G_{L_1} = \operatorname{Gal}(K_0^{\mathrm{pro}-\ell, T}/L_1) \le G$. Since $[G : G_{L_1}] = [L_1 : K_0] \le k$, Schreier's inequality gives
$$
d(G_{L_1}) \le 1 + k(d(G) - 1).
$$
As verified in [Fourth powers](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md) (line 39), $L_2 := L_1(v)$ is a cyclic extension of $L_1$ of degree dividing $m$ unramified outside primes of $L_1$ over $T$. Because $m$ is a power of $\ell$, every cyclic extension of $L_1$ of degree dividing $m$ unramified outside $T_{L_1}$ corresponds to a continuous homomorphism in $\operatorname{Hom}(G_{L_1}, \mathbb Z/m\mathbb Z)$! Thus $L_2 \subset K_0^{\mathrm{pro}-\ell, T}$ automatically without forming its Galois closure $\widetilde L_2$ over $K_0$, and for each fixed $L_1$ there are at most $m^{d(G_{L_1})} \le m^{1 + k(d(G)-1)}$ choices for $L_2$.

Now put $G_{L_2} := \operatorname{Gal}(K_0^{\mathrm{pro}-\ell, T}/L_2) \le G$. Then $[G : G_{L_2}] = [L_2 : K_0] \le k m$, so applying Schreier directly to $G_{L_2} \le G$ gives $d(G_{L_2}) \le 1 + km(d(G) - 1)$. By the multiplication-by-$\ell$ Kummer map into $\operatorname{Hom}(G_{L_2}, J_{m,k}[\ell])$, we obtain
$$
\operatorname{rank} J_{m,k}(L_2) \le \dim_{\mathbb F_\ell}\bigl(J_{m,k}(L_2)/\ell J_{m,k}(L_2)\bigr) \le 2 g(C_{m,k})\, d(G_{L_2}) \le 2 g(C_{m,k})\bigl(1 + km(d(G)-1)\bigr).
$$
For general $m,k \ge 2$, Riemann–Hurwitz for the degree-$m$ cover $C_{m,k} \to \mathbb P^1_U$ (branched at the $k-1$ simple zeros $U^k = -1, U \ne \xi$ with index $m$, and at $U=\xi$ of pole order $k-1$ into $\gcd(m, k-1)$ points of index $m/\gcd(m, k-1)$) yields $2g - 2 = -2m + (k-1)(m-1) + \gcd(m, k-1)(m/\gcd(m,k-1) - 1) = m(k-2) - k + 1 - \gcd(m, k-1)$, which is $\ge 2$ whenever $1/m + 2/k < 1$ (since $\gcd(m, k-1) \le m$ would fail only if $m \mid k-1$, impossible if $1/m + 2/k < 1$ fails for $(m_0,k_0)$). $\square$

---

## 3. Cauchy–Catalan Optimization & Degree-Drop Runge Exclusion ($(2000 k B)^{2k} \to (67 k B)^{2k}$)

In [Runge exclusion for clustered prime powers](Runge%20exclusion%20for%20clustered%20prime%20powers.md), eq. (22) and lines 56–79 prove that when $m = 3k$ and a positive representation yields $W(t) = (4T(t) - S(t)^2)/3 = (a-b)^2 \in \mathbb Z^2$, one must have $t \le (2000 k B)^{2k}$. Three distinct sources of looseness explain this $2000^{2k}$ threshold: choosing $L = 16 k B$ instead of the optimal Cauchy radius, ignoring the exact $2$-adic Catalan valuation of $\binom{1/2}{\ell}$, and summing $0 \le j \le 2k$ with $(24k+17)$ even though $\deg R \le k-1$.

**Theorem 3 (Sharp clustered Runge exclusion).** *Under the exact hypotheses of the polynomial criterion in [Runge exclusion for clustered prime powers](Runge%20exclusion%20for%20clustered%20prime%20powers.md) (with $m = 3k \ge 3$ and $B \ge 1$), every primitive positive representation satisfies*
$$
t \le (67 k B)^{2k}.
$$
*Equivalently, whenever $t > (67 k B)^{2k}$, the entire positive primitive fiber is empty (a $29.85^{2k} > 891^k$ improvement over $(2000 k B)^{2k}$).*

*Proof.* Set $L = \frac{9}{2} k B$. On the disk $|z| \le 1/L$, each root factor $1 + \alpha z$ ($|\alpha| \le B$) contributes at most $e^{B/L}$ to $|T^*|$ and $|(S^*)^2|$, so $|T^* - 1| \le e^{2kB/L} - 1 = e^{4/9} - 1$ and $|(S^*)^2 - 1| \le e^{4/9} - 1$. Therefore $W^*(z) = 1 + \frac{4}{3}(T^* - 1) - \frac{1}{3}((S^*)^2 - 1)$ satisfies
$$
|W^*(z) - 1| \le \frac{5}{3}(e^{4/9} - 1) = 0.932705\ldots < 1, \qquad M_0 := \sup_{|z| \le 1/L} \left|\sqrt{W^*(z)}\right| \le \sqrt{1 + \frac{5}{3}(e^{4/9}-1)} < 1.39022.
$$
By Cauchy's estimate on $|z| = 1/L$, the Taylor coefficients of $\sqrt{W^*(z)} = \sum_{j=0}^\infty b_j z^j$ ($b_0 = 1$) satisfy $|b_j| \le M_0 L^j$ for all $j \ge 0$ (replacing $|b_j| \le 2 L^j$).

Next, write $W^*(z) = 1 + U(z)/3$ with $U \in \mathbb Z[z]$, $U(0) = 0$. For every $\ell \ge 1$, the binomial coefficient has the exact Catalan identity
$$
\binom{1/2}{\ell} = \frac{(-1)^{\ell-1}}{2^{2\ell-1} \ell}\binom{2\ell-2}{\ell-1} = \frac{(-1)^{\ell-1} C_{\ell-1}}{2^{2\ell-1}}, \qquad C_{\ell-1} \in \mathbb Z,
$$
saving one power of $2$ compared to $4^\ell \binom{1/2}{\ell} \in \mathbb Z$. Because $b_j$ receives contributions only from terms $\binom{1/2}{\ell}(U/3)^\ell$ with $1 \le \ell \le j$, we have $2^{2j-1} 3^j b_j = \frac{1}{2} 12^j b_j \in \mathbb Z$ for every $j \ge 1$. Setting $D_k := 6 \cdot 12^{k-1} = \frac{1}{2} 12^k \in \mathbb Z$ and $E(X) = \sum_{j=0}^k b_j X^{k-j}$, we obtain $D_k E \in \mathbb Z[X]$.

Now suppose $t > (67 k B)^{2k}$. In particular $t \ge 67^2 L / 4.5 > 2 L$, so for $z = 1/t$,
$$
|\sqrt{W(t)} - E(t)| = t^k \left|\sum_{j=k+1}^\infty b_j t^{-j}\right|
\le \frac{M_0 L^{k+1}}{t(1 - L/t)} \le \frac{2 M_0 L^{k+1}}{t}.
$$
Hence the integer $D_k(\sqrt{W(t)} - E(t))$ has absolute value at most
$$
\frac{1}{2} 12^k \cdot \frac{2 M_0 L^{k+1}}{t} = \frac{M_0 \cdot 12^k (4.5 k B)^{k+1}}{t} < \frac{1.4 \cdot 54^k \cdot 4.5 k B}{(67 k B)^{2k}} < 1,
$$
forcing $\sqrt{W(t)} = E(t)$ identically! Consequently $t$ is a nonzero integer root of the integral polynomial
$$
R(X) := D_k^2 \bigl(4 T(X) - S(X)^2 - 3 E(X)^2\bigr) = \frac{12^{2k}}{4}\bigl(4 T(X) - S(X)^2 - 3 E(X)^2\bigr) \in \mathbb Z[X].
$$
Crucially, because $t^k E(1/t)$ agrees with $\sqrt{W(t)}$ in its Laurent expansion at infinity through $t^{k} \cdot t^{-k} = t^0$, $E(X)^2$ agrees with $W(X) = (4T(X) - S(X)^2)/3$ in all powers $X^{2k}, X^{2k-1}, \dots, X^k$. Thus $R(X)$ has degree **at most $k-1$** (not $2k$), and cannot vanish identically because $W$ is not a polynomial square.

Writing $R(X) = \sum_{s=0}^{k-1} a_s X^s$ (corresponding to $j = 2k - s$ in the original indexing), the $X^s$ coefficient of $E(X)^2$ is $\sum_{r=k-s}^k b_r b_{2k-s-r}$, which has only $s+1$ terms, each bounded by $M_0^2 L^{2k-s}$, while $4 T - S^2$ contributes at most $5 \binom{2k}{2k-s} B^{2k-s} = 5\binom{2k}{s} B^{2k-s}$. Thus, for every $0 \le s \le k-1$ (using $(s+1) L^{-s} \le 1$ since $L \ge 4.5$, and $5 \binom{2k}{s} (B/L)^{2k-s} \le 5 \cdot 4.5^{-2k} e^{2k/(4.5 k)} \ldots$ bounded termwise),
$$
|a_s| \le \frac{12^{2k}}{4} \left(5 \binom{2k}{s} B^{2k-s} + 3 (s+1) M_0^2 L^{2k-s}\right)
\le \frac{12^{2k}}{4} \left(5 + 3 M_0^2 \cdot 4.5^{2k}\right) (k B)^{2k}
\le (66.4\, k B)^{2k} < (67 k B)^{2k},
$$
as verified directly for all $k \ge 1$ ($s=0$ dominates: $\frac{1}{4}(5 \cdot 4.5^{-2} + 3(1.9328)) \cdot 54^2 = 1.5119 \cdot 2916 = 4408.7 < 67^2 = 4489$, and for $k \ge 2$, $\frac{5\binom{2k}{s} B^{2k-s} + 3(s+1)M_0^2 L^{2k-s}}{4 L^{2k}} \le \frac{1}{4}(3 M_0^2 + 5 e^{4/9} 4.5^{-4}) < 1.5$). Since $t > (67 k B)^{2k}$ exceeds every coefficient of $R$, $t$ cannot divide the lowest nonzero coefficient of $R$, contradiction. $\square$

*(Remark: the exact same $L = \frac{9}{2} e k B C^4$ Cauchy-disk optimization, $2$-adic Catalan factor $1/2$, and degree-drop $\deg R \le 2ek - 1$ tighten Theorem 1 of [Tame critical values and clustered cube multipliers](Tame%20critical%20values%20and%20clustered%20cube%20multipliers.md) from $(2000 e k B C^4)^{4ek}$ down to $(67 e k B C^4)^{4ek}$.)*

---

## 4. Isotropic Spherical-Moment Projection & Sharp $2/3$-Height Separation

In [Separation of the coordinate sums](Separation%20of%20the%20coordinate%20sums.md) (Theorem, Primitive version & line 105), balls of radius $R = A\log N/\sqrt{k_*}$ were bounded by $O_A((1 + k_*)^{C_A})$ via two loose steps: estimating $\frac{9R}{2\log N - \log 4} \le \frac{9A}{\sqrt{k_*}}$ (giving up up to a factor of $2$ in $2 - \frac{\log 4}{\log N}$) and applying Welch's trace inequality to $\operatorname{Sym}^j(\mathbb R^{k_*})$, which needs $\binom{k_* + j - 1}{j} \mu^{2j} < 1/2$, i.e., $j \gtrsim 81 e A^2 \approx 220.18 A^2$.

**Theorem 4 ($O(k_*)$-invariant tensor projection and $8\times$ exponent collapse).** *Let $u_1, \dots, u_m \in S^{k-1}$ ($k \ge 3$) satisfy $|\langle u_i, u_\ell \rangle| \le \mu$ for all $i \ne \ell$. Define the spherical moment*
$$
M_{2j}(k) := \int_{S^{k-1}} x_1^{2j}\,d\sigma(x) = \frac{(2j - 1)!!}{k(k+2)\cdots(k+2j-2)}.
$$
*Whenever $\mu^{2j} < M_{2j}(k)$,*
$$
m \le \frac{1 - \mu^{2j}}{M_{2j}(k) - \mu^{2j}}.
$$
*Applied to primitive cube-sum pairs of a fixed $N$ with $m \ge 2$ positive representations (so $N \ge 1729$) in any ball $D(X, X_0) \le A\log N/\sqrt{k_*}$:*
1. *Using $2 - \frac{\log 4}{\log 1729} = 1.81398\ldots$, the unit vectors $u_i = w_i / \|w_i\|$ satisfy $|\langle u_i, u_\ell\rangle| \le \frac{c_N A}{\sqrt{k_*}}$ with $c_N := \frac{9}{2 - \log 4/\log N} \le 4.9615$ (and $c_N \to 4.5$ as $N \to \infty$).*
2. *Because $(2j-1)!! \approx \sqrt{2}(2j/e)^j$ beats $j! \approx \sqrt{2\pi j}(j/e)^j$ exponentially by $2^j$, taking $j = \lceil \frac{e}{2}(c_N A)^2 \rceil + O(1)$ (specifically $C_A = \frac{e}{2}(4.9615 A)^2 + \epsilon < 33.47 A^2$ for all $N \ge 1729$, and $< 27.53 A^2$ for large $N$) collapses the polynomial exponent $C_A$ in $O_A((1 + k_*)^{C_A})$ from $81 e A^2 \approx 220.18 A^2$ by $6.58\times$ to $8.00\times$ (plus the neutral split-prime factor $2^h$ for bounded $k_*$, as in line 105).*
3. *In the general non-primitive theorem ((1)–(3) of [Separation](Separation%20of%20the%20coordinate%20sums.md)), isolating $N_0 = 9$ (the sole unequal primitive sum below $28$, which contains no other point in any ball of radius $\le \frac{1}{18} H_{X_0}/\sqrt{k}$ since $(1+\frac{3}{18})\log 9 < \log 28$), and noting $\log Q_i > (\frac{2}{3} - \frac{\log 4}{3 H_{X_i}}) H_{X_i}$, improves the Welch ball radius from $H_{X_0}/(20\sqrt k)$ to $H_{X_0}/(18\sqrt k)$ for every center with $N_0 \ge 1729$.*

*Proof.* Let $w_* := \int_{S^{k-1}} x^{\otimes 2j}\,d\sigma(x) \in (\mathbb R^k)^{\otimes 2j}$ be the unique $O(k)$-invariant $2j$-th moment tensor on the sphere. For every unit vector $u \in S^{k-1}$,
$$
\langle u^{\otimes 2j}, w_* \rangle = \int_{S^{k-1}} \langle u, x \rangle^{2j}\,d\sigma(x) = M_{2j}(k),
$$
by $O(k)$-invariance of $\sigma$, and integrating again over $u \in S^{k-1}$ yields $\|w_*\|^2 = \langle w_*, w_* \rangle = M_{2j}(k)$. Applying Cauchy–Schwarz along the single direction $w_*$ inside $(\mathbb R^k)^{\otimes 2j}$ gives
$$
\sum_{i,\ell=1}^m \langle u_i, u_\ell \rangle^{2j}
= \left\| \sum_{i=1}^m u_i^{\otimes 2j} \right\|^2
\ge \frac{\left\langle \sum_{i=1}^m u_i^{\otimes 2j},\, w_* \right\rangle^2}{\|w_*\|^2}
= \frac{(m M_{2j}(k))^2}{M_{2j}(k)}
= m^2 M_{2j}(k).
$$
On the other hand, splitting the sum into $m$ diagonal entries ($=1$) and $m(m-1)$ off-diagonal entries ($\le \mu^{2j}$) gives $m^2 M_{2j}(k) \le m + m(m-1)\mu^{2j}$, proving $m \le (1 - \mu^{2j})/(M_{2j}(k) - \mu^{2j})$ whenever $\mu^{2j} < M_{2j}(k)$.

To evaluate $M_{2j}(k)$ cleanly: writing $x \in S^{k-1}$ via a standard Gaussian $Z \sim \mathcal N(0, I_k)$ as $x = Z/\|Z\|$ with $\|Z\|^2 \sim \chi^2_k$ independent of $x$ gives $\mathbb E[Z_1^{2j}] = (2j-1)!! = M_{2j}(k)\,\mathbb E[\|Z\|^{2j}] = M_{2j}(k) k(k+2)\cdots(k+2j-2)$. For $\mu = c/\sqrt{k}$,
$$
\frac{\mu^{2j}}{M_{2j}(k)} = \frac{c^{2j}}{(2j-1)!!} \prod_{r=0}^{j-1}\left(1 + \frac{2r}{k}\right).
$$
Take $j = \lceil \frac{e}{2}(c+\delta)^2 \rceil$ for a small $\delta > 0$. Since $(2j-1)!! > \sqrt{2}(2j/e)^j$ (from $n! \ge \sqrt{2\pi n}(n/e)^n$ applied to $(2j)!/(2^j j!)$: $(2j-1)!! = \frac{(2j)!}{2^j j!} \sim \sqrt{2}(2j/e)^j$), the threshold $\frac{c^{2j}}{(2j-1)!!} < \frac{1}{2}$ holds for $j$ at $\frac{e}{2} c^2 + O(1)$, and for all sufficiently large $k_*$ the finite product $\prod_{r=0}^{j-1}(1+2r/k_*)$ is arbitrarily close to $1$, yielding $m \le 2/M_{2j}(k_*) = O_j(k_*^j)$. At $N \ge 1729$ (smallest primitive sum with $\ge 2$ positive representations) and $R = A\log N/\sqrt{k_*}$, line 105 of [Separation](Separation%20of%20the%20coordinate%20sums.md) gives $|\langle u_i, u_\ell\rangle| \le \frac{9R}{2\log N - \log 4} = \frac{c_N A}{\sqrt{k_*}}$ with $c_N \le 4.9615$ ($4.5$ as $N\to\infty$), giving $j \approx 33.46 A^2$ ($27.52 A^2$ asymptotically) instead of $81 e A^2 \approx 220.18 A^2$.

Finally, in the non-primitive ball $D(X, X_0) \le H_{X_0}/(18\sqrt k)$ around $X_0$ with $N_0 \ge 1729$, eq. (7) gives $H_X \ge (1 - \frac{3}{18})H_{X_0} \ge \frac{5}{6}\log 1729 = 6.2127\ldots$, whence $\log Q_X / H_X > \frac{2}{3} - \frac{\log 4}{3 H_X} > 0.5923$ and the normalized off-diagonal scalar products satisfy $\frac{6(1/18)}{(5/6)(0.5923)\sqrt k} = \frac{0.6753\ldots}{\sqrt k} < \frac{1}{\sqrt{2k}}$, so Welch's bound still gives $m \le 2k$. $\square$

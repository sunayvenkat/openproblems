# Mason–Stothers Runge Closure for $k \ge 7$ and Multi-Scale Cluster Exclusion

In [Sidon-quotient rank bounds and hyperelliptic Young-lattice Runge exclusion.md](Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md), we reduced Runge collisions in $N = M \prod_{v=1}^{3k}(t+c_v)^e$ ($M \neq 2$, odd $e \ge 1$) to polynomial-square families $\mathcal F_b$ sharing a common square-free factor $G(X)$ on the hyperelliptic curve $\mathcal H: Z^2 = -(1-\delta)G(X)$ of genus $g = d_G/2 - 1$, proved $\deg G \ge 2(e-3)k + 4$, and bounded $|\mathcal F_b| \le W(k, k-1) \le \binom{2k-1}{k} < \frac{4^k}{2\sqrt{\pi k}}$ for all $k \ge 1$ (with exact clique bounds $1, 2, 3, 6$ through $k=6$).

Two obstructions remained open:
1. **The $k \ge 7$ collision barrier**: breaking the exponential $O(4^k/\sqrt{k})$ Young-lattice ceiling for $k \ge 7$.
2. **Multi-scale clusters**: extending single-window $[t, t+B]$ cofactor exclusion to separated multi-scale clusters $(t_1, \dots, t_m)$, multi-scale sub-clusters $(\tau_1, \dots, \tau_m)$ inside a Runge window, and nested polynomial scales $F_v(t) = t^{w_v} + c_v$ with general cofactor $M$.

Here we resolve both using polynomial $abc$ (Mason–Stothers) on eliminated collision equations, critical-point root separation on $R_I/S_I^2$, Cauchy–Schwarz Johnson overlap bounds, and complex Rouché contour locking across scales.

*Audit, December 2, 2026.* The first obstruction is resolved only for odd $e\ge7$. For $e\in\{1,3,5\}$, which includes the Erdős 829 exponent $e=3$, Theorems 1(4) and 2 give overlap constraints, and the ceiling $W(k,k-1)$ for $k\ge7$ is still open. The proofs of Lemma 1, Theorem 1, Theorem 2, and Theorem 3 (M1) were checked line by line, and Theorem 4(1) was checked except for its explicit constants. No error was found. The verifier checks only the arithmetic consequences of Theorem 1 and does not compute identity (S1). It also contains no $e=7$ clique search, although its header says so.

---

## 1. Mason–Stothers Closure of Runge Collisions for $k \ge 7$

Let $N = M \prod_{v=1}^{3k}(t+c_v)^e$ satisfy the hypotheses of Theorem 3 of [Sidon-quotient rank bounds...](Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md): $M \ge 1$ is cube-free with $M \neq 2$ (or more generally $4M$ is not a cube), $e \ge 1$ is odd, $0 \le c_1 < c_2 < \dots < c_{3k} \le B$ are integers with $(t+c_v)^e \parallel N$ of distinct prime bases coprime to $3M$, and $t > (2000 e k B (M^2 + 4M)^4)^{4 e k}$.

Fix $b \mid M$ with $0 < \delta := b^3/(4M) < 1$ and let $\mathcal F_b \subseteq \binom{\{1,\dots,3k\}}{k}$ be the colliding family sharing the monic square-free polynomial $G(X) \in \mathbb Q[X]$ of even degree $d_G = 2g + 2 \ge 2$:
$$W_I(X) := R_I(X)^e - \delta S_I(X)^{2e} = (1 - \delta) G(X) H_I(X)^2 \qquad (\forall I \in \mathcal F_b),$$
where $R_I(X) = \prod_{u \in I^c}(X+c_u)$, $S_I(X) = \prod_{v \in I}(X+c_v)$, and $\deg H_I = ek - d_G/2$.

### Lemma 1 (Elementary Proof of $\deg G \ge 2(e-3)k + 4$)
Differentiating $f_I(X) := R_I(X)^e / S_I(X)^{2e}$ gives
$$f_I'(X) = -e \frac{R_I(X)^{e-1}}{S_I(X)^{2e+1}} \big( 2 R_I(X) S_I'(X) - S_I(X) R_I'(X) \big), \qquad f_I(X) - \delta = \frac{(1-\delta) G(X) H_I(X)^2}{S_I(X)^{2e}}.$$
Every root $\beta \in \mathbb C$ of $H_I$ of multiplicity $\mu \ge 1$ is a root of $f_I - \delta$ of multiplicity $\ge 2\mu$, hence a root of $f_I'$ of multiplicity $\ge 2\mu - 1 \ge \mu$. Since $\gcd(R_I S_I, W_I) = 1$, $H_I(\beta) = 0$ forces $R_I(\beta) S_I(\beta) \neq 0$, so $H_I(X)$ divides $2 R_I(X) S_I'(X) - S_I(X) R_I'(X)$ unconditionally. Moreover $2 R_I S_I' - S_I R_I' \not\equiv 0$ (as $R_I/S_I^2$ is non-constant), and its $X^{3k-1}$ coefficient is $2k - 2k = 0$, so writing
$$2 R_I(X) S_I'(X) - S_I(X) R_I'(X) = H_I(X) M_I(X)$$
gives $\deg H_I = ek - d_G/2 \le 3k - 2$, i.e., $d_G \ge 2(e-3)k + 4$ and $\deg M_I \le (3-e)k + d_G/2 - 2$. $\square$

### Theorem 1 (Mason–Stothers Radical-Degree Inequality and $e \ge 7$ Closure for all $k \ge 1$)
Let $I \neq J \in \mathcal F_b$ with $r := |I \setminus J| = |J \setminus I| \ge 3$ and $d_0 := \deg \gcd(H_I, H_J)$. Then:
1. **(General radical inequality)**
   $$2(e - 3)k + 4 \;\le\; d_G + 2 d_0 \;\le\; (e + 1) r + 2k - 2.$$
2. **(Complete closure for $e \ge 9$)** For every odd $e \ge 9$ and **every** $k \ge 1$, $|\mathcal F_b| \le 1$, so $P(N) \le 2^{\omega(M)}$.
3. **(Uniform $O(1)$ closure for $e = 7$)** For $e = 7$ and every $k \ge 1$, colliding pairs satisfy $r \ge \lceil (3k+3)/4 \rceil$ (hence $|I \cap J| \le \lfloor (k-3)/4 \rfloor$), and:
   - $|\mathcal F_b| = 1$ for $k = 1, 2, 3$;
   - $|\mathcal F_b| \le 2$ for $k = 4, 5, 6$;
   - $|\mathcal F_b| \le 3$ for $7 \le k \le 10$;
   - $|\mathcal F_b| \le \left\lfloor \dfrac{9k^2 + 3k - 6}{k^2 + 11k - 6} \right\rfloor \le 8$ for **all** $k \ge 2$, so $P(N) \le 8 \cdot 2^{\omega(M)}$ for all $k \ge 1$ when $e = 7$.
4. **(Overlap threshold for $e = 5$)** For $e = 5$ and all $k \ge 1$, every colliding pair satisfies $r \ge \lceil (k+3)/3 \rceil$.

**Proof.** Put $P_1 := \prod_{w \in J \setminus I}(X+c_w)$, $P_2 := \prod_{v \in I \setminus J}(X+c_v)$, $S_0 := \prod_{v \in I \cap J}(X+c_v)$, and $T := \prod_{u \in (I \cup J)^c}(X+c_u)$. Then $R_I = P_1 T$, $S_I = P_2 S_0$, $R_J = P_2 T$, $S_J = P_1 S_0$, and $G \mid (P_2^{3e} - P_1^{3e})$ with $Q_0 := (P_2^{3e} - P_1^{3e})/G \in \mathbb Q[X]$ satisfying $\deg Q_0 \le 3er - 1 - d_G$. Eliminating $S_0^{2e}$ via $P_2^{2e} W_J - P_1^{2e} W_I$ gives identity $(S1)$:
$$P_2^{2e} H_J^2 - P_1^{2e} H_I^2 = \frac{1}{1-\delta} T^e Q_0.$$
Let $H_0 := \gcd(H_I, H_J)$ ($\deg H_0 = d_0$), $\tilde H_I := H_I / H_0$, $\tilde H_J := H_J / H_0$. For any $u \in (I \cup J)^c$, $W_I(-c_u) = -\delta S_I(-c_u)^{2e} \neq 0$ implies $H_I(-c_u) \neq 0$, so $\gcd(T, H_0) = 1$ and $H_0^2 \mid Q_0$. Dividing $(S1)$ by $H_0^2$ gives
$$A + B = C, \qquad A := P_2^{2e} \tilde H_J^2, \quad B := -P_1^{2e} \tilde H_I^2, \quad C := \frac{1}{1-\delta} T^e \frac{Q_0}{H_0^2}.$$
Here $\gcd(P_2, P_1) = 1$, $\gcd(P_2, \tilde H_I) = 1$ (since $W_I(-c_v) = R_I(-c_v)^e \neq 0$ for $v \in I \setminus J$), $\gcd(P_1, \tilde H_J) = 1$, and $\gcd(\tilde H_I, \tilde H_J) = 1$, so $A, B, C$ are pairwise coprime non-constant polynomials in $\mathbb C[X]$ (note $T \not\equiv \text{const}$ since $\deg T = 2k - r \ge k \ge 1$, and $Q_0 \not\equiv 0$ since $P_1, P_2$ are coprime of degree $r$). Moreover,
$$\deg A = \deg B = 2er + 2ek - d_G - 2d_0, \qquad \deg C \le 2er + 2ek - d_G - 2d_0 - 1.$$
By the Mason–Stothers theorem,
$$2er + 2ek - d_G - 2d_0 \;\le\; \deg\operatorname{rad}(ABC) - 1.$$
Bounding $\deg\operatorname{rad}$ by degree on each factor:
$$\begin{aligned}
\deg\operatorname{rad}(ABC) &\le \deg P_2 + \deg P_1 + \deg \tilde H_J + \deg \tilde H_I + \deg T + \deg(Q_0/H_0^2) \\
&\le r + r + 2(ek - d_G/2 - d_0) + (2k - r) + (3er - 1 - d_G - 2d_0) \\
&= 2er + 2ek + (e+1)r + 2k - 2d_G - 4d_0 - 1.
\end{aligned}$$
Substituting into Mason–Stothers and rearranging gives $d_G + 2d_0 \le (e+1)r + 2k - 2$; combining with Lemma 1 proves (1).

For (2), since $r \le k$ and $d_0 \ge 0$, (1) forces $(2e - 6)k + 4 \le (e + 3)k - 2$, i.e., $(e - 9)k + 6 \le 0$, which is impossible for every $e \ge 9$ and $k \ge 1$.

For (3), $e = 7$ in (1) gives $8k + 4 \le 8r + 2k - 2$, so $r \ge \lceil (3k+3)/4 \rceil$ and $|I \cap J| = k - r \le \lfloor (k-3)/4 \rfloor$. For $k \in \{1, 2\}$ this is negative ($|\mathcal F_b| = 1$). For $k \in \{3, 4, 5, 6\}$, $|I \cap J| = 0$; since $1, 3k \notin I \triangle J$, any $1 \in I$ or $3k \in I$ forces $|I \cap J| \ge 1$ ($|\mathcal F_b| = 1$), while $1, 3k \notin \bigcup I$ packs $m$ disjoint $k$-sets into $\{2, \dots, 3k-1\}$, so $mk \le 3k - 2 \implies m \le 2$ (and $m=1$ for $k=3$ by Theorem 4 of [Joint inert-split weights...](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md)).

For $k \ge 7$, set $s := |I \cap \{1, 3k\}| \in \{0, 1, 2\}$ (constant on $\mathcal F_b$ because $1, 3k \notin I \triangle J$). Every $I \in \mathcal F_b$ places $k - s$ elements in $\{2, \dots, 3k-1\}$ ($3k - 2$ coordinates), and any two distinct $I_a, I_b \in \mathcal F_b$ overlap in at most $\lfloor (k-3)/4 \rfloor - s$ coordinates inside $\{2, \dots, 3k-1\}$. Letting $Y(u) := \#\{a : u \in I_a\}$, $\sum_{u=2}^{3k-1} Y(u) = m(k - s)$, so Cauchy–Schwarz gives
$$\frac{1}{2}\!\left(\frac{m^2(k-s)^2}{3k-2} - m(k-s)\right) \le \sum_{u=2}^{3k-1} \binom{Y(u)}{2} = \sum_{1 \le a < b \le m} |I_a \cap I_b \cap [2, 3k-1]| \le \binom{m}{2}\!\left(\left\lfloor \frac{k-3}{4} \right\rfloor - s\right).$$
For $7 \le k \le 10$, $\lfloor (k-3)/4 \rfloor = 1$: $s=2$ gives $\le -1$ ($m=1$); $s=1$ gives disjoint $(k-1)$-sets in $3k-2$ coordinates so $m \le \lfloor (3k-2)/(k-1) \rfloor = 3$; $s=0$ gives $m k^2/(3k-2) - k \le m - 1 \implies m \le 3$. For general $k \ge 2$, replacing $\lfloor (k-3)/4 \rfloor$ by $(k-3)/4$ gives
$$m \cdot \frac{4(k-s)^2 - (3k-2)(k-3-4s)}{4(3k-2)} \le \frac{3k+3}{4}.$$
The quadratic $Q_s(k) := 4(k-s)^2 - (3k-2)(k-3-4s)$ satisfies $Q_0(k) = k^2 + 11k - 6 < Q_1(k) = k^2 + 15k - 10 < Q_2(k) = k^2 + 19k - 6$ for all $k \ge 2$, so $s=0$ dominates and yields $m \le \lfloor (9k^2 + 3k - 6)/(k^2 + 11k - 6) \rfloor \le 8$ (since $9(k^2+11k-6) - (9k^2+3k-6) = 96k - 48 > 0$). Part (4) follows immediately from (1) at $e = 5$: $4k + 4 \le 6r + 2k - 2 \implies r \ge \lceil (k+3)/3 \rceil$. $\square$

### Theorem 2 (Negative-$R_I$ Critical-Point Lower Bound on $\deg G$ and $e = 3$ Run-Overlap Obstruction)
For any $I \in \mathcal F_b$, let $b(I)$ be the number of maximal contiguous integer blocks ($1$-runs) in $I \subseteq \{1, \dots, 3k\}$, and let $S(I) := \{v \in I : \#\{u \in I^c : u < v\} \text{ is even}\}$ be the parity core. Then:
1. $M_I(X)$ in Lemma 1 has at least $2k - 2b(I) - |S(I)| - 1$ distinct real roots in $(-c_{3k}, -c_1)$ (and at least $2k - 2b(I)$ when $1, 3k \notin I$ and $S(I) = \emptyset$).
2. Consequently, at $e = 3$ (the Erdős 829 exponent $N = dq^3$):
   $$\deg G \;\ge\; 4k - 4b(I) - 2|S(I)| + 2 \qquad (\text{and } \ge 4k - 4b(I) + 4 \text{ when } 1, 3k \notin I, \; S(I) = \emptyset),$$
   and combining with Theorem 1(1) yields for every colliding pair $I \neq J \in \mathcal F_b$:
   $$r + b(I) + \frac{|S(I)|}{2} \;\ge\; \frac{k + 2}{2} \qquad (\text{and } r + b(I) \ge \left\lceil \frac{k + 3}{2} \right\rceil \text{ when } 1, 3k \notin I, \; S(I) = \emptyset).$$

**Proof.** On $\mathbb R \setminus \{-c_1, \dots, -c_{3k}\}$,
$$\frac{2 R_I(x) S_I'(x) - S_I(x) R_I'(x)}{R_I(x) S_I(x)} = \sum_{v \in I} \frac{2}{x + c_v} - \sum_{u \in I^c} \frac{1}{x + c_u}.$$
Inside each of the $k - b(I)$ adjacent pairs $\{v, v+1\} \subseteq I$, this rational function drops from $+\infty$ at $(-c_{v+1})^+$ to $-\infty$ at $(-c_v)^-$, forcing a root $\xi \in (-c_{v+1}, -c_v)$ of $2R_I S_I' - S_I R_I'$. On $(-c_{v+1}, -c_v)$, $\operatorname{sgn}(R_I(\xi)) = \operatorname{sgn}(R_I(-c_v))$, which is negative whenever $v \notin S(I)$ (and at most $|S(I)|$ such pairs have $v \in S(I)$). Similarly, the $2k$ elements of $I^c$ partition into $b' \le b(I) + 1$ contiguous $0$-runs of lengths $L_1, \dots, L_{b'}$ summing to $2k$. Within each $0$-run of length $L_j \ge 2$, each of the $L_j - 1$ gaps $(-c_{u+1}, -c_u)$ contains a root $\eta$ where $R_I$ alternates sign across consecutive gaps; thus at least $\lfloor (L_j - 1)/2 \rfloor \ge (L_j - 2)/2$ gaps have $R_I(\eta) < 0$, yielding at least $\sum_{j=1}^{b'} (L_j - 2)/2 = k - b' \ge k - b(I) - 1$ roots $\eta$ with $R_I(\eta) < 0$. (In the $0,0|$ case $1, 3k \notin I$ and $S(I) = \emptyset$, $b' = b(I)+1$, $L_1$ and $L_{b+1}$ are odd with $R_I < 0$ on $(-c_2, -c_1)$ and $(-c_{3k}, -c_{3k-1})$, and interior $L_j$ are even, giving $(L_1 - 1)/2 + (L_{b+1}-1)/2 + \sum_{j=2}^b (L_j - 2)/2 = k - b(I)$ negative-$R_I$ roots.) Since $e$ is odd, $R_I(\zeta) < 0 \implies W_I(\zeta) = R_I(\zeta)^e - \delta S_I(\zeta)^{2e} < 0 \implies H_I(\zeta) \neq 0$, so every such root belongs to $M_I$. Since $\deg M_I \le d_G/2 - 2$ at $e = 3$, this proves the lower bound on $d_G$, and substituting into Theorem 1(1) ($d_G \le 4r + 2k - 2$) proves (2). $\square$

---

## 2. Multi-Scale Cluster Runge Exclusion

We now extend clustered Runge exclusion to three multi-scale regimes.

### Theorem 3 (M1: Separated Multi-Scale Prime-Power Clusters)
Let $M \ge 1$ with $4M$ not a cube, and let
$$N = M \prod_{j=1}^m \prod_{v=1}^{n_j} (t_j + c_{j,v})^{e_j}$$
where each $(t_j + c_{j,v})^{e_j} \parallel N$ is a complete prime power of distinct prime base $p_{j,v} \nmid 3M$, with $0 \le c_{j,1} < \dots < c_{j,n_j} \le B_j$ ($B_j \ge 1$) and $e_j \ge 1$. Put $M_0 := M$ and $M_j := M \prod_{s=1}^j \prod_{v=1}^{n_s}(t_s + c_{s,v})^{e_s}$. Assume the recursive separation:
$$t_j > (8 M_{j-1}^2)^{1/e_j} + 4 m e_j n_j B_j \qquad (j = 1, \dots, m).$$
Then:
1. If $3 \nmid n_j$ for **any** scale $j \in \{1, \dots, m\}$, then **$P(N) = 0$ unconditionally**.
2. If $n_j = 3 k_j$ for all $j = 1, \dots, m$, then every primitive positive pair $N = x^3 + y^3$ locks $|I_j| = k_j$ at **every** scale $j = 1, \dots, m$, where $I_j = \{v : p_{j,v}^{e_j} \mid x+y\}$.
3. Moreover, if $t_m > (2000 e_m k_m B_m (M_{m-1}^2 + 4 M_{m-1})^4)^{4 e_m k_m}$ (and $4 M_{m-1}$ is not a cube, automatic when $M_{m-1}$ is cube-free and $M_{m-1} \neq 2$), then
   $$P(N) \;\le\; C_{e_m}(k_m) \cdot 2^{\omega(M)} \prod_{j=1}^{m-1} \binom{3k_j}{k_j},$$
   where $C_e(k) = 1$ if $e$ is even or $e \ge 9$ or $k \le 3$; $C_7(k) \le 8$; and $C_e(k) \le W(k, k-1)$ for $e \in \{1, 3, 5\}$.

**Proof.** For any primitive pair $N = x^3 + y^3$ ($x, y > 0$), $A := x + y$ and $B := x^2 - xy + y^2$ satisfy $\gcd(A, B) \mid 3$, so each $p_{j,v}^{e_j}$ divides either $A$ or $B$ wholly, giving $A = b \prod_{j=1}^m \prod_{v \in I_j} (t_j + c_{j,v})^{e_j}$ with $b \mid M$. Positive cubes satisfy $N < A^3 \le 4N$, i.e., $1 < A^3/N \le 4$, where
$$\frac{A^3}{N} = \frac{b^3}{M} \prod_{j=1}^m F_j, \qquad F_j := \frac{\big(\prod_{v \in I_j}(t_j + c_{j,v})^{e_j}\big)^3}{\prod_{v=1}^{n_j}(t_j + c_{j,v})^{e_j}}.$$
For every $s$, $(1 + B_s/t_s)^{e_s n_s} \le \exp(e_s n_s B_s / t_s) < e^{1/(4m)}$, so $\prod_{s > j} (1 + B_s/t_s)^{\pm e_s n_s} \in [e^{-1/4}, e^{1/4}] \subset [1/2, 2]$. Proceeding by top-down induction on $j = m, m-1, \dots, 1$, assume $3|I_s| = n_s$ for all $s > j$. Then $\prod_{s > j} F_s \in [1/2, 2]$, while $\frac{b^3}{M} \prod_{s < j} F_s \in [M_{j-1}^{-1}, M_{j-1}^2]$.
- If $3|I_j| \le n_j - 1$, then $F_j \le t_j^{-e_j} (1 + B_j/t_j)^{e_j n_j}$, so $A^3/N \le 2 M_{j-1}^2 e^{1/4} t_j^{-e_j} < 1$ (since $t_j^{e_j} > 8 M_{j-1}^2$), contradicting $A^3 > N$.
- If $3|I_j| \ge n_j + 1$, then $F_j \ge t_j^{e_j} (1 + B_j/t_j)^{-e_j n_j}$, so $A^3/N \ge \frac{1}{2 M_{j-1}} e^{-1/4} t_j^{e_j}$. Since $t_j^{e_j} \ge t_j > 8 M_{j-1}^2 + 4m e_j n_j B_j \ge 8 M_{j-1}^2 + 4$, we have $\frac{1}{2 M_{j-1}} e^{-1/4} t_j^{e_j} > 4 e^{-1/4} M_{j-1} > 4$ for $M_{j-1} \ge 2$, while for $M_{j-1} = 1$ we have $t_j^{e_j} > 12$ and $\frac{1}{2} e^{-1/4} \cdot 12 > 4$. This contradicts $A^3 \le 4N$.

Hence $3 |I_j| = n_j$ at every scale $j$. Applying the single-scale Runge collision theorem at scale $t_m$ with cofactor $M_{m-1}$ (fixing $(b, I_1, \dots, I_{m-1})$ fixes $b_{m-1} \mid M_{m-1}$, giving at most $C_{e_m}(k_m)$ choices of $I_m$, noting $e_m$ even forces $|\mathcal F_{b_{m-1}}| \le 1$ because $W_I(-c_v) = R_I(-c_v)^{e_m} > 0$ for $v \in I$ vs $W_J(-c_v) < 0$ for $v \notin J$) completes the proof. $\square$

### Theorem 4 (M2: Multi-Scale Sub-Clusters Inside a Runge Window via Rouché Locking)
Let $N = M \prod_{j=1}^m \prod_{v=1}^{n_j} (t + \tau_j + c_{j,v})^e$ ($m \ge 2$, $4M$ not a cube, odd $e \ge 1$) have distinct prime bases coprime to $3M$, total size $\sum_{j=1}^m n_j = 3k$, $0 \le c_{j,1} < \dots < c_{j,n_j} \le B_{loc}$, and $t > (2000 e k B (M^2 + 4M)^4)^{4 e k}$ where $B := \tau_m + B_{loc}$. Define $K_1 := 4M \cdot (1800 k^2 (B_{loc} + 1)^2)^k$ and assume the multi-scale gap condition:
$$\tau_1 \ge 0, \qquad \tau_2 > 2(\tau_1 + B_{loc} + 1) + K_1, \qquad \tau_s > K_1 (\tau_{s-1} + B_{loc} + 2)^{6k} \quad (s = 3, \dots, m).$$
Let $\mathcal F_b$ be any colliding family at $b \mid M$. Then:
1. **(Complete top-imbalance closure)** If $3 \nmid n_m$ (in particular, even for $e \in \{1, 3, 5\}$ and arbitrary $k \ge 7$!), then **$|\mathcal F_b| \le 1$ unconditionally**, so $P(N) \le 2^{\omega(M)}$.
2. **(Scale freezing below the highest unbalanced cluster)** More generally, if $s_0 := \max\{j : 3 \nmid n_j\} < m$, then every $I, J \in \mathcal F_b$ satisfies $I_j = J_j$ for all $j < s_0$ (and $I_{s_0} = J_{s_0}$ whenever all higher scales $s > s_0$ are balanced, or up to at most $\{C_{s_0}, \emptyset\}$), collapsing the collision ceiling from $W(k, k-1)$ onto the balanced top scales $s > s_0$.

**Proof.** Around each shift $\tau_j + c_{j,w}$, draw the open disk $D_{j,w} := \{z \in \mathbb C : |z + \tau_j + c_{j,w}| < \frac{1}{8k}\}$; since integer shifts differ by $\ge 1$, these $3k$ disks are pairwise disjoint. For any $I \in \mathcal F_b$ and $\beta \in D_{j,w}$, if $H_I(\beta) = 0$ then $2 R_I(\beta) S_I'(\beta) = S_I(\beta) R_I'(\beta)$, i.e., dividing by $R_I S_I$ separates the singular term $\frac{1}{\beta + \tau_j + c_{j,w}}$ (if $w \notin I$, modulus $> 8k$) or $\frac{2}{\beta + \tau_j + c_{j,w}}$ (if $w \in I$, modulus $> 16k$) from the remaining $3k - 1$ terms of total modulus at most $\frac{4k - 1}{1 - 1/(8k)} < 8k$ for all $k \ge 1$. Thus **no root of $W_I$ in $D_{j,w}$ is a root of $H_I$**, so every root of $W_I$ in $D_{j,w}$ is a root of $G(X)$.

Now fix any $I \in \mathcal F_b$, let $d_s := n_s - 3|I_s|$ ($\sum_{s=1}^m d_s = 0$), and let $s^*(I)$ be the largest index $s$ with $d_s \neq 0$ (if any; note $s^*(I) \ge 2$ if nonzero). For any $j \le s^*(I)$ and $z \in \partial D_{j,w}$:
- If $s = j$, factors have modulus $\in [\frac{1}{8k}, B_{loc} + 1]$;
- If $s < j$, factors have modulus $\in [\frac{1}{2}\tau_j, \frac{3}{2}\tau_j]$;
- If $s > j$, factors have modulus $\in [\frac{1}{2}\tau_s, \frac{3}{2}\tau_s]$.
Since $\sum_{s \neq s^*} |d_s| \le 6k$ and $K_1^e \ge 4M \cdot 3^{3ek} (8k(B_{loc}+1))^{2ek}$, the ratio $\frac{|R_I(z)^e|}{\delta |S_I(z)^{2e}|}$ on $\partial D_{j,w}$ has magnitude bounded away from $1$ by at least $\tau_{s^*}^{e |d_{s^*}|} / (K_1^e \max(1, \tau_{s^*-1})^{6ek}) > 1$ (if $d_{s^*}$ pushes $R^e > \delta S^{2e}$) or its reciprocal (if $\delta S^{2e} > R^e$). Note specifically:
- On $\partial D_{j,w}$ for $j < s^*(I)$: $R_I^e$ dominates iff $d_{s^*} > 0$, and $\delta S_I^{2e}$ dominates iff $d_{s^*} < 0$.
- On $\partial D_{s^*, w}$: since $d_s = 0$ for $s > s^*$, $\sum_{s < s^*} d_s = -d_{s^*}$, so $R_I^e$ dominates iff $d_{s^*} < 0$ (i.e. $3|I_{s^*}| > n_{s^*}$) and $\delta S_I^{2e}$ dominates iff $d_{s^*} > 0$.

By Rouché's theorem on $\partial D_{j,w}$:
- When $R_I^e$ dominates, $G$ has $e$ roots in $D_{j,w}$ iff $w \notin I_j$, and $0$ roots iff $w \in I_j$.
- When $\delta S_I^{2e}$ dominates, $G$ has $2e$ roots in $D_{j,w}$ iff $w \in I_j$, and $0$ roots iff $w \notin I_j$.

If $3 \nmid n_m$, then $s^*(I) = m$ for every $I \in \mathcal F_b$. Because $3k \in C_m$ and $3k \notin I \triangle J$:
- If $3k \notin I, J$, then $D_{m, 3k}$ contains $e$ roots of $G$ when $R_I^e$ dominates on $C_m$, and $0$ roots when $\delta S_I^{2e}$ dominates; since $e \neq 0$, both $I$ and $J$ must have the same domination mode on $C_m$, forcing $I_m = J_m$ and hence the same sign of $d_m$, which forces the same domination mode and $I_j = J_j$ for all $j = 1, \dots, m - 1$ as well.
- If $3k \in I, J$, $D_{m, 3k}$ contains $0$ roots under $R^e$-domination vs $2e$ roots under $S^{2e}$-domination ($0 \neq 2e$), again forcing $I_j = J_j$ for all $j = 1, \dots, m$.
Thus $|\mathcal F_b| \le 1$, proving (1). Part (2) follows identically by anchoring at $1 \in C_1$ (since $1 \notin I \triangle J$ forces identical domination on $C_1$, hence identical sign of $d_{s^*(I)}$ and $d_{s^*(J)}$, locking $I_j = J_j$ for all $j < \min(s^*(I), s^*(J))$; when $s^*(I) = s^*(J) = s_0$, it also locks $I_{s_0} = J_{s_0}$ unless one equals $C_{s_0}$ and the other $\emptyset$). $\square$

### Theorem 5 (M3: Polynomial Multi-Scale Clusters with Cofactor $M$)
Let $M \ge 1$ with $4M$ not a cube, and let $N = M \prod_{v=1}^n F_v(t)^{e_v}$ where $F_v(X) = X^{w_v} + \sum_{r=0}^{w_v-1} a_{v,r} X^r \in \mathbb Z[X]$ are monic of degrees $w_v \ge 1$ with $|a_{v,r}| \le B$ ($B \ge 1$), such that $F_v(t)^{e_v} \parallel N$ are pairwise coprime complete prime-power blocks coprime to $3M$. Put $D := \sum_{v=1}^n w_v e_v$.
1. **(Unbalanced exclusion)** If $3 \nmid D$ and $t > 4 M^2 3^D + 4B$, then **$P(N) = 0$**.
2. **(Polynomial-square reduction with cofactor)** If $D = 3K$ and $t > (2000 K (B + 1)(M^2 + 4M)^4)^{4K}$, then every primitive pair at $b \mid M$ locks $\sum_{v \in I} w_v e_v = K$ and yields $W_I(X) := R_I(X) - \delta S_I(X)^2 = (1-\delta) G(X) H_I(X)^2$ in $\mathbb Q[X]$.
3. **(Uniform-power reduction $F_v(t) = t^w + c_v$)** If $F_v(t) = t^w + c_v$ ($w \ge 1$, $0 \le c_1 < \dots < c_{3k} \le B$, $e_v = e$ odd, $t > (2000 e k B (M^2 + 4M)^4)^{4 e k / w}$), setting $Y = t^w$ reduces to single-scale Runge in $Y$ and gives $|\mathcal F_b| \le C_e(k)$ (with an extra factor of at most $2$ only when $w$ is even and $0 \notin \{c_v\}$, since $Y=0$ may have odd multiplicity in $W_I(Y)$ while $X^{2a}$ is a square in $\mathbb Q[X]$).

**Proof.** For (1), Cauchy's bound gives $|F_v(t) - t^{w_v}| \le B \frac{t^{w_v}-1}{t-1} < \frac{1}{2} t^{w_v}$ for $t > 4B$, so $\frac{1}{2} t^{w_v} \le F_v(t) \le \frac{3}{2} t^{w_v}$. Applying $N < A^3 \le 4N$ with $D_A := \sum_{v \in I} w_v e_v \neq D/3$ contradicts $t > 4 M^2 3^D + 4B$ exactly as in Theorem 3. For (2), every complex root $\rho$ of $F_v$ satisfies $|\rho| < B + 1$, so the Laurent-series truncation of $\sqrt{4(M/b)R_I(X) - b^2 S_I(X)^2}$ at $X = t$ obeys the same bound as linear roots in $[-(B+1), B+1]$ with $B+1$ in place of $B$ and $K$ in place of $ek$. For (3), substituting $Y = t^w$ puts the single-scale threshold on $Y = t^w$, and for any nonzero root $\alpha \neq 0$ of $\tilde W_I(Y) = \prod_{u \notin I}(Y+c_u)^e - \delta \prod_{v \in I}(Y+c_v)^{2e}$, $X^w - \alpha$ is separable, so every root of $X^w - \alpha$ has the same multiplicity in $\tilde W_I(X^w)$ as $\alpha$ has in $\tilde W_I(Y)$. Only $Y = 0$ can change parity when $w$ is even (giving at most 2 subfamilies according to whether $Y \mid \tilde G_I(Y)$, and only 1 subfamily if $w$ is odd or $c_1 = 0$ since then $\tilde W_I(0) \neq 0$). $\square$

# Defect–Index CM Coupling, Eisenstein Rotation Antichains, Hardy–Parseval Exclusions, and Trace Orthonormalization

This note closes four independent, previously untouched weak links across higher-rank Mordell–Weil CM geometry, Eisenstein rotation fibers, common prime-power square exclusions, and bilinear binary-Selmer reductions on $F_d: u^3 + v^3 = d$. Every estimate is unconditional.

1. **Defect–index CM coupling in higher rank:** Retaining the lower bound $I_p \ge g_p$ on local reduction indices in Step 4 of [Complex multiplication and successive minima below the $r/4$ exponent](Complex%20multiplication%20and%20successive%20minima%20below%20the%20r%20over%20four%20exponent.md) replaces $B L^{1/(r+1)} + s_B$ by $B L^{1/(r+1)} + B^{-(1-2/r)} s_B$. For multipliers supported on good split primes $\le Y$ with arbitrary exponents, the power-saving threshold over $L^{r/4}$ expands from $\frac{3r+2}{(r+1)(r+2)}$ to $\frac{4r}{(r+1)(r+2)}$ (`11/20 -> 3/5` in rank $3$, `7/15 -> 8/15` in rank $4$, `17/42 -> 10/21` in rank $5$, `5/14 -> 3/7` in rank $6$), with strictly smaller exponents at all intermediate $Y$.
2. **Sperner antichains and cubic-symbol gates on Eisenstein rotations:** Coupling the divisor condition $G \mid 3|j|$ with the real sum window $G \in (4^{-1/3}H, H)$ (`4^{1/3} < 2`) in [Binary differences and Eisenstein rotations](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Binary%20differences%20and%20Eisenstein%20rotations.md) proves $b(\gamma) \le \tau_{\mathrm{win}}(3|j|; H) \le \binom{\Omega(3|j|)}{\lfloor\Omega(3|j|)/2\rfloor} \le N^{o(1)}$ unconditionally for **all** $T \ge 1$ (cutting the $T=1$ fallback from $N^{1/6}$ to $N^{o(1)}$), isolates an exact cubic-symbol zeroing gate at every $p \mid T$, and pairs divisor gcds $Q \mid (G_1 - G_2)/\gcd(G_1,G_2)$ with a quadratic–sextic integer square obstruction.
3. **Hardy $H^2$ Parseval–Cauchy exclusions and two-thirds balanced prescriptions:** In [Integer squares from a common prime power](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Integer%20squares%20from%20a%20common%20prime%20power.md) Theorem 1, replacing $L = 256hA$ and the $(4k+8)L^{2k}$ convolution bound by $L = 18hA$ and Hardy $H^2$ Parseval + Cauchy–Schwarz removes the $k$-dependent coefficient factor down to $3$, extending the zero-representation criterion to composite $T = T_0 \ell^v$ whenever $\ell^v > 3(18hAT_0)^{2k}$ (lowering the prime-power cutoff by $> \frac{4k+8}{3}(128/9)^{2k} > 1.33(k+2)\cdot 202.27^k$, from $3.7900 \times 10^{108}$ to $5.1880 \times 10^{93}$ — a factor $> 7.3053 \times 10^{14}$ — on the 18-prime certificate). Theorem 2 simultaneously relaxes the prescribed fraction from $3/4$ to $2/3 + O(1/\log Y)$, i.e., any $(r,s)$ with $r > (2 + 2/\log_2 Y)s$.
4. **Trace orthonormalization over $\mathbb{F}_2$ for companion elliptic binary classes:** In [The second elliptic quotient and its common binary class](../research_notes/Coupling%20constraints%20for%20Estimate%20A/The%20second%20elliptic%20quotient%20and%20its%20common%20binary%20class.md), extracting one active coordinate functional $f_s = (L_s)_{\nu(s)} \in V^*$ per occupied class embeds $(f_s \otimes b_s) \in M_r(\mathbb{F}_2)$ as an orthonormal trace family $\operatorname{tr}(v_s v_t) = \delta_{s,t}$, collapsing the polynomial upper bound $P_N(1) \le \bigl(\sum_{j=0}^{\min(k,r)} \binom{r}{j}\bigr)^2$ (`r^{2k}` / `4^r`) to $P_N(1) \le r^2$ uniformly for every $k \ge 1$.

---

## 1. Defect–Index CM Coupling in Higher Rank

Retain the notation of [Complex multiplication and successive minima below the $r/4$ exponent](Complex%20multiplication%20and%20successive%20minima%20below%20the%20r%20over%20four%20exponent.md): $d>0$ is cube-free with $\operatorname{rank} F_d(\mathbb{Q}) = r \ge 3$, $t = \log(2d)$, $L = 1 + \log(m_+)/t$, $\Lambda = \phi F_d(\mathbb{Q}) \subset E_d(\mathbb{Q})$ has covolume $A \gg_r 1$, $\omega$ acts by $[\omega](X,Y) = (\omega X, Y)$, and for a good split prime $p \nmid d$, $\rho_p: \Lambda \to E_d(\mathbb{F}_p)$ has image order $I_p = |\rho_p(\Lambda)|$ and CM defect
\[
g_p = \frac{|\rho_p(\Lambda) + \omega \rho_p(\Lambda)|}{|\rho_p(\Lambda)|}.
\]
For $B \ge 1$, write $s_B = \#\{p \mid m_+ : p \nmid d,\ g_p > B\}$.

### Theorem 1 (Coupled defect–index estimate)
For every fixed $r \ge 3$, uniformly in cube-free $d > 0$ of rank $r$, $m \ge 1$, and $B \ge 1$,
\[
R(dm^3) \ll_r L^{\frac{r^2-4}{4r}} \left(B L^{\frac{1}{r+1}} + B^{-\left(1 - \frac{2}{r}\right)} s_B\right)^{\frac{r+2}{2r}} + L^{\frac{r}{r+2}} \log(2L).
\tag{1}
\]
In particular, if every good split prime dividing $m$ is at most $Y$ (with arbitrary exponents), then
\[
R(dm^3) \ll_r L^{\frac{r^2-4}{4r}} \left(L^{\frac{1}{r+1}} + Y^{\frac{r}{3r-2}} L^{\frac{2r-2}{(3r-2)(r+1)}}\right)^{\frac{r+2}{2r}} + L^{\frac{r}{r+2}} \log(2L).
\tag{2}
\]
Consequently, $R(dm^3) \ll_r L^{r/4 - \delta'}$ unconditionally for some $\delta' = \delta'(r,\delta) > 0$ whenever $Y \le L^{\theta_{\max}(r) - \delta}$ with
\[
\theta_{\max}(r) = \frac{4r}{(r+1)(r+2)},
\]
expanding the sub-$r/4$ range $(3r+2)/((r+1)(r+2))$ by $(r-2)/((r+1)(r+2))$ for every $r \ge 3$.

**Proof.** Fix a good split prime $p \nmid d$ and let $U = \rho_p(\Lambda) \subset E_d(\mathbb{F}_p)$. Because $E_d$ has good reduction at $p$ and $[\omega]$ defines a group automorphism of $E_d(\mathbb{F}_p)$ (identifying $\mathbb{F}_p$ with the completion at $\mathfrak{p} \mid p$), $|[\omega]U| = |U| = I_p$. The addition map $U \times [\omega]U \to U + \omega U$ is a surjective group homomorphism onto the finite subgroup $\rho_p(\Lambda) + \omega \rho_p(\Lambda)$, so
\[
g_p I_p = |U + \omega U| = \frac{|U| \cdot |[\omega]U|}{|U \cap \omega U|} \le |U|^2 = I_p^2,
\]
whence **$I_p \ge g_p$** for every good split prime $p$.

In Step 4 of the referenced proof, each of the $s_B$ good split primes $p \mid m_+$ with $g_p > B$ satisfies
\[
\sum_{\alpha \text{ at } p} \frac{\mu_\alpha}{I_\alpha} \ll \frac{1 + (A I_p)^{2/r}}{I_p} \ll A^{\frac{2}{r}} I_p^{-\left(1 - \frac{2}{r}\right)} \le A^{\frac{2}{r}} B^{-\left(1 - \frac{2}{r}\right)},
\]
since $1 - 2/r > 0$ for all $r \ge 3$ and $A, I_p \ge 1$. (In Step 2's bound (3) of that proof, the multiplier $1/A$ reduces the $A$-factor to $A^{2/r - 1} \ll_r 1$.) Summing over the $s_B$ large-defect primes replaces $B L^{1/(r+1)} + s_B$ in Step 4 by $X = B L^{1/(r+1)} + B^{-(1 - 2/r)} s_B$. Step 5 is unchanged (increasing $X$ above $L^{1/(r+1)}$ only decreases intermediate $3 \le k \le r-1$ terms, and if $X > L^{1/2}$ then $L^{(r^2-4)/(4r)} X^{(r+2)/(2r)} > L^{r/4}$, so the unconditional bound $R \ll_r L^{r/4}$ applies), establishing (1).

For (2), every good split prime $p \mid m$ lies in $[1, Y]$ and $g_p \le h_p$, so $s_B \le \#\{p \le Y : h_p > B\} \ll Y/B$ uniformly in $d$. When $Y \le L^{1/(r+1)}$, choosing $B = 1$ gives $X \ll L^{1/(r+1)}$. When $Y > L^{1/(r+1)}$, choosing
\[
B = \left(Y L^{-\frac{1}{r+1}}\right)^{\frac{r}{3r-2}} > 1
\]
equalizes $B L^{1/(r+1)}$ and $Y B^{-(2 - 2/r)}$, yielding
\[
X \ll L^{\frac{1}{r+1}} + Y^{\frac{r}{3r-2}} L^{\frac{1}{r+1}\left(1 - \frac{r}{3r-2}\right)} = L^{\frac{1}{r+1}} + Y^{\frac{r}{3r-2}} L^{\frac{2r-2}{(3r-2)(r+1)}},
\]
which proves (2). Finally, $L^{(r^2-4)/(4r)} X^{(r+2)/(2r)} < L^{r/4 - \delta'}$ holds whenever $X \le L^{2/(r+2) - \eta}$. Setting $Y = L^\theta$ requires
\[
\frac{r}{3r-2} \theta + \frac{2r-2}{(3r-2)(r+1)} < \frac{2}{r+2} \iff \theta < \frac{3r-2}{r}\left(\frac{2}{r+2} - \frac{2r-2}{(3r-2)(r+1)}\right) = \frac{4r}{(r+1)(r+2)}. \quad \square
\]

| Rank $r$ | Previous sub-$r/4$ $Y$-threshold | New sub-$r/4$ $Y$-threshold $\theta_{\max}(r)$ | Exponent gain |
|---:|---:|---:|---:|
| $3$ | $11/20 = 0.5500$ | $3/5 = 0.6000$ | $+1/20$ |
| $4$ | $7/15 \approx 0.4667$ | $8/15 \approx 0.5333$ | $+1/15$ |
| $5$ | $17/42 \approx 0.4048$ | $10/21 \approx 0.4762$ | $+1/14$ |
| $6$ | $5/14 \approx 0.3571$ | $3/7 \approx 0.4286$ | $+1/14$ |

---

## 2. Divisor-Antichain Locking and Cubic-Symbol Gates on Eisenstein Rotations

Retain the notation of [Binary differences and Eisenstein rotations](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Binary%20differences%20and%20Eisenstein%20rotations.md): fix a fiber $N = \prod p^e$ and a nonreal primitive rotation $\gamma = i + j\omega$ ($j \ne 0$), with $n = i^2 - ij + j^2 = AT^2$, $t = 2i - j$, $C = N/(AT)$, where $A,T,C$ are pairwise coprime integers and $\gcd(T, 3jC) = 1$. Every realized pair of positive primitive sums $zu, zv$ ($z = \gcd(zu, zv)$) for $\gamma$ satisfies $uv = A$, $G = 3|j|/z \in \mathbb{Z}$,
\[
G \mid 3|j|, \qquad 4^{-1/3} H < G < H \qquad \left(H = \frac{3|j|\sqrt{A}}{N^{1/3}}\right),
\tag{3}
\]
and the exact Diophantine equation
\[
9|j|\{T(u^3+v^3) - At\} = C G^3.
\tag{4}
\]
Let $b(\gamma)$ denote the multiplicity of $\gamma$ across distinct unordered positive pairs on the fiber, and let $\mathcal{D}_{\mathrm{win}}(3|j|; H) = \{G \in \mathbb{Z}_{>0} : G \mid 3|j|,\ 4^{-1/3}H < G < H\}$, with cardinality $\tau_{\mathrm{win}}(3|j|; H)$.

### Theorem 2 (Unconditional antichain cap, cubic-symbol gate, and congruence–divisor coupling)
For every fiber $N$ and every nonreal primitive Eisenstein rotation $\gamma = i + j\omega$:
1. **(Unconditional $T \ge 1$ Sperner cap.)** Every realized $G$ belongs to $\mathcal{D}_{\mathrm{win}}(3|j|; H)$, which is a Sperner antichain in the divisor poset of $3|j|$ (`4^{1/3} < 2`). Distinct realizations give distinct $G$, so uniformly for **all** $T \ge 1$ (including $T=1$),
\[
b(\gamma) \le \tau_{\mathrm{win}}(3|j|; H) \le \binom{\Omega(3|j|)}{\lfloor \Omega(3|j|)/2 \rfloor} \le \tau(3|j|) = N^{o(1)}.
\tag{5}
\]
2. **(Exact cubic-symbol zeroing.)** One has $\gcd(T, 3jACt) = 1$, and $b(\gamma) = 0$ identically unless for every prime $p \mid T$,
\[
\left(\frac{-9|j| A t C^{-1}}{p}\right)_3 = 1 \qquad (\text{i.e., } (-9|j|AtC^{-1})^{(p-1)/3} \equiv 1 \pmod p).
\tag{6}
\]
3. **(Divisor–congruence coupling and quadratic–sextic resolvent.)** Let $k_p \le 3$ bound the number of admissible cube-root residues of $G$ modulo $p^e$ (`p^e || T`) in (4). Then $b(\gamma) \le \min\bigl(\tau_{\mathrm{win}}(3|j|;H),\ \prod_{p \mid T} k_p\bigr)$ whenever $T > \rho H$ (`\rho = 1 - 4^{-1/3}`), and more generally any two distinct realized divisors $G_1, G_2 \in \mathcal{D}_{\mathrm{win}}(3|j|;H)$ sharing roots on a factor $Q \mid T$ satisfy
\[
Q \ \Big|\ \frac{G_1 - G_2}{\gcd(G_1, G_2)}, \qquad 0 < \frac{|G_1 - G_2|}{\gcd(G_1, G_2)} < \frac{\rho H}{\gcd(G_1, G_2)}.
\tag{7}
\]
Moreover, every realized $G \in \mathcal{D}_{\mathrm{win}}(3|j|;H)$ satisfies $(9|j|T) \mid (CG^3 + 9|j|At)$ and
\[
(C G^3 + 9|j|At)^2 - 324 j^2 T^2 A^3 = \bigl(9|j| T (u^3 - v^3)\bigr)^2 \in \mathbb{Z}_{\ge 0}^2.
\tag{8}
\]

**Proof.**
1. By (3), each $G \in \mathcal{D}_{\mathrm{win}}(3|j|; H)$ divides $3|j|$ and lies in $(4^{-1/3}H, H)$. If $G_1, G_2 \in \mathcal{D}_{\mathrm{win}}(3|j|; H)$ had $G_1 \mid G_2$ with $G_1 < G_2$, then $G_2 / G_1 \ge 2 > 4^{1/3} = 1.5874\dots$, contradicting $G_1, G_2 \in (4^{-1/3}H, H)$. Hence $\mathcal{D}_{\mathrm{win}}(3|j|; H)$ is a divisibility antichain in the divisor poset of $3|j|$. By Sperner's theorem for divisor multiset posets (Lubell–Yamamoto–Meshalkin inequality), any antichain of divisors of $3|j|$ has cardinality at most $\binom{\Omega(3|j|)}{\lfloor \Omega(3|j|)/2 \rfloor} \le \tau(3|j|)$. Since each $G$ determines $u^3 + v^3$ via (4) and $uv = A$ then determines the unordered pair $\{u,v\}$ and $\{zu, zv\}$, the map from realized pairs to $\mathcal{D}_{\mathrm{win}}(3|j|;H)$ is injective. Finally, $3|j|^2 \le 4n = 4AT^2 \le 4N$, so $|j| \le 2\sqrt{N/3}$ and Wigert's bound gives $\tau(3|j|) = N^{o(1)}$.

2. Pairwise coprimality of $A, T, C$ and $\gcd(T, 3jC) = 1$ already hold by definition; from $t^2 + 3j^2 = 4(i^2 - ij + j^2) = 4AT^2$, any prime $p \mid \gcd(T, t)$ would divide $3j^2$, impossible since $\gcd(T, 3j) = 1$. Thus $\gcd(T, 3jACt) = 1$. Reducing (4) modulo $p \mid T$ (necessarily $p \equiv 1 \pmod 3$, as every prime of $T$ switches between nonneutral split letters of $N$) gives $(CG^3 + 9|j|At) \equiv 0 \pmod p$, hence $G^3 \equiv -9|j|AtC^{-1} \pmod p$, forcing (6).

3. If $G_1 \ne G_2$ agree in their cube-root residues modulo every $p^e \parallel Q$ (`Q \mid T`), then $Q \mid (G_1 - G_2)$. Write $D_{12} = \gcd(G_1, G_2)$; since $D_{12} \mid 3|j|$ and $\gcd(T, 3j) = 1$, $\gcd(Q, D_{12}) = 1$, so $Q \mid (G_1 - G_2)/D_{12}$. In particular, if $T > \rho H$, no two distinct elements of $(4^{-1/3}H, H)$ can lie in the same congruence class modulo $T$, so at most one divisor survives per tuple of local roots modulo $p^e \parallel T$. Finally, rearranging (4) gives $u^3 + v^3 = (CG^3 + 9|j|At)/(9|j|T) \in \mathbb{Z}$, and multiplying the identity $(u^3+v^3)^2 - 4(uv)^3 = (u^3-v^3)^2$ through by $(9|j|T)^2$ with $uv = A$ produces (8). $\square$

---

## 3. Hardy $H^2$ Parseval–Cauchy Exclusions and Two-Thirds Prescriptions

Keep the setup of [Integer squares from a common prime power](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Integer%20squares%20from%20a%20common%20prime%20power.md): $N = \prod_{i=1}^h p_i$ is square-free with $h = 3k \ge 3$ and $p_i = 1 + 12 a_i T \in [P, 2P]$, $P = \min_i p_i$, $1 \le a_i \le A$.

### Theorem 3 (Sharpened Parseval–Cauchy exclusion for composite $T = T_0 \ell^v$)
Let $h = 3k \ge 3$ and $L = 18 h A = 54 k A$. Suppose $T = T_0 \ell^v$ where $\ell^v$ is a prime power ($\ell$ prime, $v \ge 1$) and $T_0 \ge 1$ is any integer cofactor. If
\[
\ell^v > 3 (18 h A T_0)^{2k} = 3 (L T_0)^{2k},
\tag{9}
\]
then $P_N(1) = 0$. In particular, for pure prime powers $T = \ell^v$ (`T_0 = 1`), the cutoff drops from $(4k+8)(256hA)^{2k}$ to $3(18hA)^{2k}$, an improvement factor exceeding
\[
\frac{4k+8}{3}\left(\frac{128}{9}\right)^{2k} > 1.33(k+2)\cdot 202.27^k.
\]

**Proof.** Replacing $(a_i, T)$ by $(a'_i, \ell^v) = (a_i T_0, \ell^v)$ puts $p_i = 1 + 12 a'_i \ell^v$ with $1 \le a'_i \le A T_0$. Write $A' = A T_0$ and $L' = 18 h A' = L T_0$. Since $\ell^v > 3(18 h A')^{2k}$ and $h \ge 3 \implies A' \ge 1, L' \ge 54$, we have $P \ge 1 + 12\ell^v > 36(54)^2 > 4\cdot 2^h$ (indeed $12\cdot 3 \cdot (54 k)^{2k} > 4 \cdot 8^k$ for all $k \ge 1$), so as in Theorem 1 of the referenced note any positive pair $(a,b)$ with sum $s \in (N^{1/3}, (4N)^{1/3}]$ must have $|I| = k$ prime factors, where $s = \prod_{i\in I} p_i$ and $N/s = \prod_{i \notin I} p_i$.

Form $S(X) = \prod_{i\in I}(1 + 12 a'_i X)$, $V(X) = \prod_{i \notin I}(1 + 12 a'_i X)$, and $W(X) = (4V(X) - S(X)^2)/3 \in 1 + 4X\mathbb{Z}[X]$ of degree $\le 2k$. Note that **both** $V$ ($|I^c| = 2k$) and $S^2$ ($2|I| = 2k$) are products of $2k$ factors $(1 + 12 a'_i X)$. Put $r = 1/L' = 1/(54 k A')$. For every $|X| \le r$,
\[
|12 a'_i X| \le \frac{12 A'}{54 k A'} = \frac{2}{9k},
\]
so both $|V(X) - 1|$ and $|S(X)^2 - 1|$ are bounded by $(1 + 2/(9k))^{2k} - 1 < e^{4/9} - 1$. Consequently, uniformly on the closed disk $|X| \le r$,
\[
|W(X) - 1| = \frac{|4(V(X)-1) - (S(X)^2 - 1)|}{3} < \frac{5}{3}\left(e^{4/9} - 1\right) = 0.932706\ldots < 1,
\]
so $\operatorname{Re} W(X) > 0$ and $|W(X)| < 1.9328 < 2$. Hence the normalized principal square-root branch $f(X) = \sqrt{W(X)} = \sum_{m=0}^\infty e_m X^m \in 1 + 2X\mathbb{Z}[[X]]$ is holomorphic on a neighborhood of $|X| \le r$. By **Parseval's identity** in Hardy space $H^2$ on $|X| = r$,
\[
\sum_{m=0}^\infty |e_m|^2 r^{2m} = \frac{1}{2\pi}\int_0^{2\pi} |W(r e^{i\theta})|\,d\theta \le \sup_{|X|=r} |W(X)| < 1.9328.
\tag{10}
\]
Let $E(X) = \sum_{m=0}^k e_m X^m \in \mathbb{Z}[X]$ and $R(X) = W(X) - E(X)^2 \in \mathbb{Z}[X]$. Then $R \not\equiv 0$ (`W` is not a real polynomial square, evaluating at $X = -1/(12 a'_i)$ for $i \notin I$), $\deg R \le 2k$, and $R(0) = 0$. For each $1 \le j \le 2k$, Cauchy's estimate on $W(X) - 1$ gives $|[X^j] W| r^j \le \sup_{|X|=r}|W(X)-1| < 0.9328$, while Cauchy–Schwarz together with (10) gives
\[
|[X^j] E(X)^2|\, r^j \le \sum_{\substack{0 \le i, m \le k \\ i+m=j}} \bigl(|e_i| r^i\bigr)\bigl(|e_m| r^m\bigr) \le \sum_{m=0}^k |e_m|^2 r^{2m} < 1.9328,
\]
completely eliminating the factor $2k$ in the convolution bound. Thus every coefficient of $R$ has absolute value strictly less than $(0.9328 + 1.9328) (L')^j < 2.866 (L')^{2k} < 3 (L')^{2k}$.

Now suppose $W(\ell^v) = z^2$ with integer $z \ge 0$. Because $R(X) \equiv 0 \pmod{X^{k+1}}$ in $\mathbb{Z}[X]$, $(\ell^v)^{k+1} \mid (z - E(\ell^v))(z + E(\ell^v))$, and since $E(\ell^v) \equiv 1 \pmod{\ell}$, at least one sign choice gives $z \pm E(\ell^v) = 0$ or $|z \pm E(\ell^v)| \ge (\ell^v)^{k+1}/2$. From (10), $|e_m| r^m < \sqrt{2}$, so
\[
|E(\ell^v)| \le 1 + \sqrt{2}\sum_{m=1}^k (L'\ell^v)^m < 1.42 (L'\ell^v)^k,
\]
while $0 \le z \le \frac{2}{\sqrt{3}}\sqrt{V(\ell^v)} \le \frac{2}{\sqrt{3}}\bigl(1 + 12 A'\ell^v\bigr)^k \le \frac{2}{\sqrt{3}}\bigl(\frac{2}{9k} + (L'\ell^v)^{-1}\bigr)^k (L'\ell^v)^k < 0.27 (L'\ell^v)^k$. Thus $z + |E(\ell^v)| < 2(L'\ell^v)^k < (\ell^v)^{k+1}/2$ because $\ell^v > 3(L')^{2k} > 4(L')^k$. This forces $z = \pm E(\ell^v)$, i.e. $R(\ell^v) = 0$. Dividing out the lowest power of $X$ in $R$ yields a nonzero integer constant term divisible by $\ell^v$ and strictly smaller than $3(L')^{2k}$ in absolute value, contradicting (9). $\square$

### Theorem 4 (Two-thirds prescribed balanced products)
Let $Y \ge 2$ and let $r, s \ge 1$ satisfy
\[
r > \left(2 + \frac{2}{\log_2 Y}\right)s \qquad \bigl(\text{equivalently } Y^r > (2Y)^{2s}\bigr).
\tag{11}
\]
Prescribe **any** $r$ distinct split primes in $[Y, 2Y]$, with product $M$, and let $Q$ range over products of $s$ distinct other split primes in $[Y, 2Y]$. Then
\[
\sum_Q P_{MQ}(1) \le \frac{3^r - 1}{2}.
\tag{12}
\]
In particular, as $Y \to \infty$ (with $r + s = h \asymp \log N / \log\log N$), one may take $r = (2/3 + O(1/\log Y)) h$ instead of $(3/4)h$, increasing the allowed unprescribed fraction from $1/4$ to $1/3 - O(1/\log Y)$. Moreover, for $r=3k, s=k$ ($Y>4$) and $|F|=4k$, $|G|=2k$ in the Corollary of the referenced note, replacing the factorwise $(2/C)^k$ bound by the exact binomial ratio $\binom{2k}{k}/\binom{Ck}{k} \sim \sqrt{2}\bigl(4/(eC)\bigr)^k$ reduces the pool requirement from $1028k$ down to $772k$ primes (`C = 768` outside $F$) for all $k \ge 20$.

**Proof.** Any ordered positive primitive pair $(a,b)$ for $MQ$ has $\gcd(ab, M) = 1$, root $\rho = -a/b \bmod M$ with $\rho^3 \equiv 1 \pmod M$, and $\max(a, b) < B := (M(2Y)^s)^{1/3}$. Under (11), $M \ge Y^r > (2Y)^{2s}$, so $B^2 = (M^2 (2Y)^{2s})^{1/3} < M$. Two ordered pairs sharing $\rho \bmod M$ satisfy $M \mid ab' - ba'$ with $|ab' - ba'| < B^2 < M$, forcing $(a,b) = (a',b')$ by primitivity and recovering $Q = (a^3+b^3)/M$. The self-inverse residue $\rho \equiv 1 \pmod M$ is excluded since $a = b \implies \gcd(a,b) = a = 1 \implies M \mid 2$, whereas $M$ is a product of primes $p \equiv 1 \pmod 3$. Pairing $(\rho, \rho^{-1})$ among the remaining $3^r - 1$ cube roots proves (12). $\square$

---

## 4. Trace Orthonormalization over $\mathbb{F}_2$ for Companion Elliptic Binary Classes

Keep the hypotheses of [The second elliptic quotient and its common binary class](../research_notes/Coupling%20constraints%20for%20Estimate%20A/The%20second%20elliptic%20quotient%20and%20its%20common%20binary%20class.md): let $N = d > 2$ be square-free, $V = \mathrm{Sel}^{(2)}(E_d/\mathbb{Q}) \cong \mathbb{F}_2^r$ (`r = \dim_{\mathbb{F}_2} V`), and for each surviving candidate sum $s$ let $U_s \subset V$ contain all possible common rational Kummer images of $E_d$ and $C_{d,D}$ (summands with $U_s = 0$ discarded). By binary saturation at denominator one, distinct occupied sums $s$ correspond to distinct nonzero classes $b_s \in U_s \setminus \{0\}$, and every two distinct occupied sums are compatible.

### Theorem 5 (Quadratic $r^2$ bound independent of codimension $k$)
Suppose for each surviving candidate sum $s$ there exists a linear map $L_s: V \to \mathbb{F}_2^k$ injective on $U_s$ such that for every compatible pair $s \ne t$, at least one of $L_s(U_t)$ or $L_t(U_s)$ is zero. Then unconditionally, for **every** $k \ge 1$ (including $k = r$ and growing $k$),
\[
P_N(1) \le r^2,
\tag{13}
\]
collapsing the previous multilinear polynomial bound $P_N(1) \le \bigl(\sum_{j=0}^{\min(k,r)} \binom{r}{j}\bigr)^2$ (`O_k(r^{2k})`, or $4^r$ at $k = r$) down to quadratic in $r$. Moreover, for a general multiplier $N = dq^3$ (`q \ge 1`), the number of distinct nonzero binary Kummer classes in $V$ realized by occupied sums satisfying the same hypothesis is at most $r^2$.

**Proof.** Let $M = P_N(1)$ (respectively, the count of distinct nonzero realized classes $b_s \in U_s \setminus \{0\}$) and index the occupied classes $b_1, \dots, b_M \in V \setminus \{0\}$. For each $s \in \{1, \dots, M\}$, because $L_s$ is injective on $U_s$ and $b_s \in U_s \setminus \{0\}$, we have $L_s(b_s) \ne 0$ in $\mathbb{F}_2^k$. Hence there exists at least one coordinate $\nu(s) \in \{1, \dots, k\}$ such that $(L_s(b_s))_{\nu(s)} = 1$.

Define the single linear functional $f_s \in V^* \cong \mathbb{F}_2^r$ by
\[
f_s(x) := \bigl(L_s(x)\bigr)_{\nu(s)} \qquad (x \in V),
\]
and form the rank-$1$ endomorphism $v_s := f_s \otimes b_s \in M_r(\mathbb{F}_2)$ (in coordinates, $(v_s)_{ij} = f_{s,i} b_{s,j}$). On the matrix space $M_r(\mathbb{F}_2)$ of dimension $r^2$ over $\mathbb{F}_2$, the trace pairing $\langle X, Y \rangle := \operatorname{tr}(XY) = \sum_{i,j=1}^r X_{ij} Y_{ji}$ satisfies
\[
\langle v_s, v_t \rangle = \operatorname{tr}\bigl((f_s \otimes b_s)(f_t \otimes b_t)\bigr) = f_s(b_t)\, f_t(b_s).
\]
- For $s = t$: $f_s(b_s) = 1$, so $\langle v_s, v_s \rangle = 1$.
- For $s \ne t$: since $s$ and $t$ are distinct occupied sums (or distinct classes), they are compatible, so $L_s(U_t) = 0$ or $L_t(U_s) = 0$. As $b_t \in U_t$ and $b_s \in U_s$, either $L_s(b_t) = 0$ (forcing $f_s(b_t) = 0$) or $L_t(b_s) = 0$ (forcing $f_t(b_s) = 0$). Thus $\langle v_s, v_t \rangle = 0$.

Equivalently, $A_{s,t} := f_s(b_t) \in \mathbb{F}_2^{M \times M}$ has rank $\le r$ and satisfies $A \odot A^\mathsf{T} = I_M$, with matrix-orthonormal family $\{v_1, \dots, v_M\} \subset M_r(\mathbb{F}_2)$ satisfying $\langle v_s, v_t \rangle = \delta_{s,t}$. Any linear relation $\sum_{s=1}^M c_s v_s = 0$ over $\mathbb{F}_2$ pairs against $v_t$ to give $c_t = 0$. Therefore $v_1, \dots, v_M$ are linearly independent in the $r^2$-dimensional $\mathbb{F}_2$-vector space $M_r(\mathbb{F}_2)$, proving $M \le r^2$. $\square$

*Remark on near-tightness.* Exhaustive clique searches over all pairs $(f, b) \in (\mathbb{F}_2^r \setminus \{0\})^2$ with $f \cdot b = 1$ give maximum system sizes $M_{\max}(1) = 1$, $M_{\max}(2) = 3$, and $M_{\max}(3) = 7$ (attained by $(1,1), (2,3), (3,6), (4,7), (5,4), (6,5), (7,2)$ in bitmask notation), and Kronecker tensoring produces orthonormal cliques of size $9$ at $r=4$ and $21$ at $r=6$. In particular, $M_{\max}(3) = 7 > \binom{4}{2} = 6$, proving that no $O(r^2)$ bound below $r^2$ can hold with leading constant below $7/9$ without additional arithmetic structure beyond pairwise compatibility.

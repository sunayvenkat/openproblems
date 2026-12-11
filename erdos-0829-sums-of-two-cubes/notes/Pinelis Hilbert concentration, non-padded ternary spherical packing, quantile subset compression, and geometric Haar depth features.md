# Pinelis Hilbert Concentration, Non-Padded Ternary Spherical Packing, Quantile Subset Compression, and Geometric Haar Depth Features

**Round 7 breakthroughs across four untouched weak links in the Erdős #829 program (`R(n) \ll (\log(2n))^C`).** Each theorem improves a published baseline across [A positive point carrying a multiplier](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20positive%20point%20carrying%20a%20multiplier.md), [Beyond the binary rank barrier and controlling smooth cube sums](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md), and [Heights and denominator masks](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md) by combining four distinct mathematical tools: (1) Pinelis' dimension-free Hilbert-space $\cosh$ ODE via real-analytic Wronskian comparison + Fourier subgroup conditioning, (2) non-padded $\{0,\pm 1\}^{\lceil 2h/3\rceil}$ Kabatiansky–Levenshtein spherical packing with exact Johnson-ball overlap accounting, (3) arbitrary-quantile Markov tail compression + elementary symmetric polynomial / Rankin truncated-series encoding, and (4) refined $(1+\eta)$-geometric Haar-type orthogonal depth-tree compression with closed-form algebraic variance optimization.

---

## Summary Table of Round 7 Improvements

| Target Source & Locus | Previous Baseline | Round 7 Breakthrough | Core Technique |
|---|---|---|---|
| [A positive point carrying a multiplier](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20positive%20point%20carrying%20a%20multiplier.md), eq. `(1)` | $h(R)\ll U[r\log(2+rU)]^4[\log(2J)]^2\eta^{-2}$ | **$h(R)\ll U[r\log(2+rU)]^3[\log(2J)]^2\eta^{-2}$** (exponent `4 -> 3`) | Pinelis Hilbert-space $\cosh$ ODE + $\rho_m$-conditioned Chernoff tail |
| [Beyond the binary rank barrier](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md), Thm 5(2) | $\log P_d(1)\le (0.52937+o(1))h$ (`r=0.051`, `MRRW1`) | **$\log P_d(1)\le (0.47778+o(1))h$** (`r=0.07386`, **$3.58\times$** gap below Bombieri–Pila) | Exact Johnson overlap (`3r - 3\beta - 2\gamma`) + non-padded spherical KL in $\mathbb{R}^{\lceil 2h/3\rceil}$ |
| [Heights and denominator masks](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md), eq. `(7)` | $D_d(m')\ge \dfrac{D_d(m)}{2(1+V)^{\lfloor 2s/(t+1)\rfloor}}$ (`t=\lceil 4s/B\rceil`, $(2+H)^{B/2}/2$) | **$D_d(m')\ge \dfrac{\delta}{1+\delta}\dfrac{D_d(m)}{\sum_{j\le k}\binom{s}{j}(V/s)^j}\ge \dfrac{\delta}{1+\delta}\dfrac{D_d(m)}{(eV/k)^k}$** ($k\le V$, nearly **$2\times$** faster sampling / full exponent) | Quantile Markov ($\delta>0$) + elementary symmetric subset bound $e_j(v)\le V^j/j!$ |
| [Heights and denominator masks](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md), eq. `(15)` & `(177)` | $\frac{9}{4}H_i\le \|G_i\|^2\le 3H_i$, $\|X_i-X_l\|^2\ge \frac{1}{4}(H_i+H_l)-O(1)$ | **$(3-3\kappa_\eta)H_i\le \|G_i\|^2$, $\|X_i-X_l\|^2\ge (1-3\kappa_\eta)(H_i+H_l)-O(1)$** (already **$2.485 H_i, 0.485(H_i+H_l)$** at $\eta=1$) | Integer-grid $(1+\eta)$-geometric Haar-block projection (`O_\eta(D)` coords) |

---

## Theorem 1 (Exponent Reduction `[r \log(2+rU)]^4 -> [r \log(2+rU)]^3` via Pinelis Hilbert-Space Concentration)

**Setup.** Preserve the notation of [A positive point carrying a multiplier](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20positive%20point%20carrying%20a%20multiplier.md#a-finite-character-or-a-positive-common-multiple): $F_d:x^3+y^3=d$ ($d>0$ cube-free) has Mordell–Weil rank $r\ge 1$, torsion-free group $F_d(\mathbb{Q})$, positive real arc $I=(1/3,2/3)$ under circle isomorphism $\alpha:F_d(\mathbb{R})\to\mathbb{R}/\mathbb{Z}$, $K_m=\{O\}\cup\{P:m\mid W(P)\}$, $A_m=F_d(\mathbb{Q})/K_m$ of order $J=|A_m|$, and height norm $\|P\|^2:=h(P)=3\widehat{h}(P)$ extending canonically to a Euclidean Hilbert norm on $\mathcal{H}:=F_d(\mathbb{Q})\otimes\mathbb{R}\cong\mathbb{R}^r$. For $U\ge 2$ and $0<\eta\le 1/4$, recall
\[
\Delta_m(U):=\min_{\chi\in\operatorname{Hom}(A_m,\mathbb{R}/\mathbb{Z})}
\max_{P\in F_d(\mathbb{Q}),\ h(P)\le U} \|\alpha(P)-\chi(\rho_m P)\|_{\mathbb{T}}.
\]

**Theorem 1.** *If $0<\eta\le 1/4$ and $\Delta_m(U)>\eta$, there exists a positive rational point $R\in K_m$ satisfying*
\[
h(R) \le 18\,U\,b\,\lceil\log(4J)\rceil\,\lceil 2b/\eta\rceil^2\,\log(12J)
\ll U\,[r\log(2+rU)]^3\,[\log(2J)]^2\,\eta^{-2},
\]
*where $b\ll r\log(2+rU)$ is the maximal distinct-subset-sum cardinality of the ball $\{P:h(P)\le U\}$, strictly saving an entire factor of $r\log(2+rU)$ over equation `(1)` of [A positive point carrying a multiplier](../research_notes/Occupied%20denominators%20in%20Estimate%20B/A%20positive%20point%20carrying%20a%20multiplier.md#a-finite-character-or-a-positive-common-multiple).*

**Remark on consequence for Estimate B.** In consequence `(2)` of that note, the height threshold $U_0$ required for a sequence violating $D_d(m)\ll H^C$ to produce a character $\chi\in\widehat{A_m}$ approximating $\alpha$ within $H^{-b}$ on $\{h(P)\le H^a\}$ drops accordingly by a factor of $r\log(2+rU)$.

### Lemma 1.1 (Self-contained Pinelis dimension-free $\cosh$ ODE in Hilbert space)

*Let $\mathcal{H}$ be any real inner-product space and let $Z_1,\dots,Z_N$ be independent symmetric ($\mathbb{P}(Z_m\in E)=\mathbb{P}(-Z_m\in E)$) random vectors in $\mathcal{H}$ with $\|Z_m\|\le c_m$ almost surely ($c_m\ge 0$). Put $S_N=\sum_{m=1}^N Z_m$. Then for every $\lambda>0$,*
\[
\mathbb{E}\big[\cosh(\lambda\|S_N\|)\big] \le \exp\!\left(\frac{\lambda^2}{2}\sum_{m=1}^N c_m^2\right).
\]

*Proof.* By induction on $N$, it suffices after conditioning on $x=S_{N-1}$ to show that for any deterministic $x\in\mathcal{H}$ and symmetric random vector $Y\in\mathcal{H}$ with $\|Y\|\le c$,
\[
v(t):=\mathbb{E}\big[\cosh(\lambda\|x+tY\|)\big]
\]
satisfies $v(1)\le \cosh(\lambda c)v(0)\le e^{\lambda^2 c^2/2}v(0)$. Because $\cosh(\lambda u)=\sum_{n=0}^{\infty}\frac{\lambda^{2n}}{(2n)!}u^{2n}$ converges uniformly on compact subsets of $\mathbb{R}$, inserting $u^2=\|x+tY\|^2=\|x\|^2+2t\langle x,Y\rangle+t^2\|Y\|^2\le (\|x\|+c)^2$ expresses $v(t)$ as a power series in $t$ with infinite radius of convergence, real-analytic everywhere including whenever $x+tY=0$.

At $t=0$, termwise differentiation gives $v'(0)=\mathbb{E}\big[\sum_{n\ge 1}\frac{2n\lambda^{2n}}{(2n)!}\|x\|^{2n-2}\langle x,Y\rangle\big]=0$ by symmetry $Y\stackrel{d}{=}-Y$. Next, compute the second $t$-derivative of $f(\|x+ty\|)$ for $f(u)=\cosh(\lambda u)$ and fixed $y$ with $\|y\|\le c$:
- Whenever $w=x+ty\ne 0$, write $w^{\perp}$ for projection orthogonal to $w$ and $y_{\parallel}=\langle y,w\rangle/\|w\|$ for the radial part:
  \[
  \frac{d^2}{dt^2}f(\|w\|)=f''(\|w\|)\frac{\langle w,y\rangle^2}{\|w\|^2}+\frac{f'(\|w\|)}{\|w\|}\left(\|y\|^2-\frac{\langle w,y\rangle^2}{\|w\|^2}\right).
  \]
  For every $u>0$, $\sinh(\lambda u)=\sum_{n\ge 0}\frac{(\lambda u)^{2n+1}}{(2n+1)!}\le (\lambda u)\sum_{n\ge 0}\frac{(\lambda u)^{2n}}{(2n)!}=\lambda u\cosh(\lambda u)$, so $\frac{f'(u)}{u}=\frac{\lambda\sinh(\lambda u)}{u}\le \lambda^2\cosh(\lambda u)=f''(u)$. Hence $\frac{d^2}{dt^2}f(\|w\|)\le f''(\|w\|)\|y\|^2\le \lambda^2 c^2 f(\|w\|)$.
- At any $t$ where $x+ty=0$, expanding $f(\|w\|)=\sum_{n\ge 0}\frac{\lambda^{2n}}{(2n)!}(\delta t)^{2n}\|y\|^{2n}$ directly around $t$ shows $\frac{d^2}{dt^2}f(\|w\|)=\lambda^2\|y\|^2\le \lambda^2 c^2 f(0)$.

Taking expectations in $Y$ yields the linear differential inequality
\[
v''(t)\le (\lambda c)^2 v(t)\qquad (t\in[0,1]),\qquad v'(0)=0.
\]
Set $w(t):=v(0)\cosh(\lambda c t)$, so $w>0$, $w(0)=v(0)$, $w'(0)=0$, and $w''=(\lambda c)^2 w$. Consider the Wronskian $(v'w - vw')'=v''w - vw''\le (\lambda c)^2 vw - (\lambda c)^2 vw = 0$. Since $v'(0)w(0)-v(0)w'(0)=0$, we have $v'(t)w(t)-v(t)w'(t)\le 0$ for all $t\in[0,1]$, so $(v/w)'\le 0$. Consequently $v(1)/w(1)\le v(0)/w(0)=1$, giving $v(1)\le \cosh(\lambda c)v(0)\le e^{\lambda^2 c^2/2}v(0)$. $\square$

### Proof of Theorem 1

Choose generators $T_1,\dots,T_b$ of $\{h(P)\le U\}$ with distinct subset sums (`b\ll r\log(2+rU)` as in the baseline note). If $b=0$ then $\Delta_m(U)=0$, impossible since $\eta>0$. Otherwise put
\[
t:=\lceil\log(4J)\rceil,\qquad B:=\lceil 2b/\eta\rceil,\qquad R_0:=\sqrt{2\,b\,t\,B^2\,U\,\log(12J)},
\]
and draw i.i.d. uniform coefficients $X_{i,u},Y_{i,u}\in\{0,\dots,B-1\}$ ($1\le i\le b$, $1\le u\le t$). Form the symmetric random vector sum
\[
S=\sum_{i=1}^b\sum_{u=1}^t (X_{i,u}-Y_{i,u})T_i = \sum_{i=1}^b\sum_{u=1}^t Z_{i,u}.
\]
Each summand $Z_{i,u}=(X_{i,u}-Y_{i,u})T_i$ is symmetric and satisfies $\|Z_{i,u}\|\le (B-1)\|T_i\|\le B\sqrt{U}$ almost surely. Since there are $N=bt$ independent summands, Lemma 1.1 gives for every $\lambda>0$:
\[
\mathbb{P}\big(\|S\|\ge R_0\big) \le \frac{\mathbb{E}[\cosh(\lambda\|S\|)]}{\cosh(\lambda R_0)} \le 2\exp\!\left(-\lambda R_0 + \frac{\lambda^2}{2}b t B^2 U\right).
\]
Choosing $\lambda=R_0/(b t B^2 U)$ yields
\[
\mathbb{P}\big(\|S\|\ge R_0\big) \le 2\exp\!\left(-\frac{R_0^2}{2 b t B^2 U}\right) = 2\exp\!\big(-\log(12J)\big) = \frac{1}{6J}.
\]

By character orthogonality on $A_m$ (`|A_m|=J`), with $f_B(v)=B^{-1}\sum_{j=0}^{B-1}e(jv)$,
\[
p_0:=\mathbb{P}(\rho_m(S)=0)=\frac{1}{J}\sum_{\chi\in\widehat{A_m}}\prod_{i=1}^b |f_B(\chi(\rho_m T_i))|^{2t} \ge \frac{1}{J},
\]
retaining only the trivial character (`|f_B(0)|=1`). Suppose for contradiction that every realization $S$ satisfying both $\rho_m(S)=0$ and $\|S\|<R_0$ has $\|\alpha(S)\|_{\mathbb{T}}<1/6$. Then on $\{\rho_m(S)=0\}\cap\{\|S\|<R_0\}$ we have $\operatorname{Re}e(\alpha(S))\ge 1/2$, while always $\operatorname{Re}e(\alpha(S))\ge -1$, giving the pointwise inequality
\[
\mathbf{1}_{\rho_m(S)=0}\operatorname{Re}e(\alpha(S)) \ge \frac{1}{2}\mathbf{1}_{\rho_m(S)=0} - \frac{3}{2}\mathbf{1}_{\|S\|\ge R_0}.
\]
Taking expectations and multiplying by $J$ (noting that each Fourier product $\prod_{i=1}^b |f_B(\alpha(T_i)-\chi(\rho_m T_i))|^{2t}\ge 0$ is real):
\[
\sum_{\chi\in\widehat{A_m}}\prod_{i=1}^b |f_B(\alpha(T_i)-\chi(\rho_m T_i))|^{2t}
= J\,\mathbb{E}\big[\mathbf{1}_{\rho_m(S)=0}\operatorname{Re}e(\alpha(S))\big]
\ge \frac{1}{2}J p_0 - \frac{3}{2}J\cdot\frac{1}{6J} \ge \frac{1}{2} - \frac{1}{4} = \frac{1}{4}.
\]
Hence at least one character $\chi\in\widehat{A_m}$ satisfies $\prod_{i=1}^b |f_B(\alpha(T_i)-\chi(\rho_m T_i))|^{2t} \ge (4J)^{-1}$. Because all $b$ factors lie in $[0,1]$ and $t=\lceil\log(4J)\rceil\ge\log(4J)$, every factor satisfies
\[
|f_B(\alpha(T_i)-\chi(\rho_m T_i))| \ge (4J)^{-1/(2t)} \ge e^{-1/2} = 0.60653\dots > \frac{1}{2}.
\]
Since $|f_B(v)|\le \frac{1}{2B\|v\|_{\mathbb{T}}}$ for nonintegral $v$, this forces $\|\alpha(T_i)-\chi(\rho_m T_i)\|_{\mathbb{T}}<1/B$ for every $1\le i\le b$. Every point $P$ with $h(P)\le U$ is a $\{\pm 1,0\}$-linear combination of $T_1,\dots,T_b$, so signed additivity gives $\Delta_m(U)<b/B\le \eta/2<\eta$, a contradiction.

Thus there exists a realization $S\in K_m$ with $\|S\|<R_0$ and $\|\alpha(S)\|_{\mathbb{T}}\ge 1/6$. Taking $R=kS$ for the appropriate $k\in\{1,2,3\}$ rotates $\alpha(S)$ into the positive arc $I=(1/3,2/3)$ (`kS` remains in $K_m$, and $S\ne O$ forces irrational circle coordinate on $F_d(\mathbb{R})$). Therefore $R\in K_m$ is positive and has height
\[
h(R)=k^2\|S\|^2 < 9 R_0^2 = 18\,U\,b\,\lceil\log(4J)\rceil\,\lceil 2b/\eta\rceil^2\,\log(12J) \ll U\,[r\log(2+rU)]^3\,[\log(2J)]^2\,\eta^{-2}. \qquad \square
\]

---

## Theorem 2 (Non-Padded Ternary Spherical Packing Breaks `0.52937` Down to `0.47778` Unconditionally)

**Setup.** Let $N=\prod_{k=1}^h p_k$ ($p_k\equiv 1\pmod 3$) be square-free (`q=1`) with balanced prime sizes $p_k=N^{(1+o(1))/h}$, as in Theorem 5(2) of [Beyond the binary rank barrier and controlling smooth cube sums](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md#theorem-5-r_d-free-elementary-smooth-q1-control-via-linear-radius-separation-and-mrrw1-packing). Each unordered positive primitive cube pair $P_i=(a_i,b_i)$ ($s_i=a_i+b_i=\prod_{p\in I_i}p$, $|I_i|/h=\frac{1}{3}+o(1)$) corresponds to a signed active coordinate vector $w_i\in\{0,\pm 1\}^h$ vanishing on $I_i$ and having $\pm 1$ on $I_i^c$, normalized by $u_{w_i}:=w_i/\|w_i\|_2$ with $\|w_i\|_2^2=(\frac{2}{3}+o(1))h$. By Theorem 5(1) (`Separation`), for any $0<\rho<2/9$, distinct pairs $P_i\ne P_j$ inside a divisor ball $|I_i\triangle I_j|\le (\rho+o(1))h$ satisfy
\[
|\langle u_{w_i},u_{w_j}\rangle| \le \frac{9}{4}\rho + o(1), \qquad\text{so}\qquad |\langle w_i,w_j\rangle| \le \left(\frac{3}{2}\rho + o(1)\right)h.
\]

**Why binary padding was suboptimal.** Theorem 5(2) previously covered $\binom{[h]}{\lfloor h/3\rfloor}$ by Johnson balls $|I\triangle I_0|\le rh$ ($r=0.051$), restricted to $I_0^c$ (length $n=\lceil 2h/3\rceil$), **padded `0 -> +1` on $I_i\cap I_0^c$** to obtain $\sigma_i\in\{\pm 1\}^n$ with $|\langle \sigma_i,\sigma_j\rangle|/n\le \frac{27}{4}r$, and applied binary `MRRW1`, getting $(0.52937+o(1))h$. That padding artificially added $1.5r$ (up to $(r-\beta)h$) to the inner product, obscuring the fact that leaving $0$'s intact in $\{0,\pm 1\}^n$ keeps vectors sparser and better separated on $S^{n-1}$.

**Theorem 2.** *Under the exact hypotheses of Theorem 5(2) of [Beyond the binary rank barrier and controlling smooth cube sums](Beyond%20the%20binary%20rank%20barrier%20and%20controlling%20smooth%20cube%20sums.md#theorem-5-r_d-free-elementary-smooth-q1-control-via-linear-radius-separation-and-mrrw1-packing), the balanced $r_d$-free $q=1$ count satisfies*
\[
\log P_d(1) \le (0.4777763 + o(1))h < 0.47778\,h < 0.52937\,h < 0.54931\,h = \log(3^{h/2}),
\]
*evaluated at radius $r = 0.07386$, widening the unconditional margin below Bombieri–Pila `3^{h/2}` from `0.01994 h` to `0.07153 h` (`3.587\times` larger).*

*Proof.* Write $H(x)=-x\log x-(1-x)\log(1-x)$ for natural-log binary entropy and
\[
K_{\mathrm{KL}}(s):=\big(1+A(s)\big)\log\big(1+A(s)\big)-A(s)\log A(s),\qquad A(s):=\frac{(1-s^2)^{-1/2}-1}{2},
\]
for the Kabatiansky–Levenshtein spherical packing exponent in $S^{n-1}\subset\mathbb{R}^n$ (`s\in(0,1)`). Fix $r\in(0,2/19)$ (below we take $r=0.07386$). By Stein–Lovász greedy Johnson covering on $\binom{[h]}{\lfloor h/3\rfloor}$ (taking common ball size $\binom{h/3}{\lfloor rh/2\rfloor}\binom{2h/3}{\lfloor rh/2\rfloor}$, matching the covering term in Theorem 5(2)), $\binom{[h]}{\lfloor h/3\rfloor}$ is covered by at most
\[
\exp\!\Big(\big(H(1/3)-\tfrac{1}{3}H(\tfrac{3}{2}r)-\tfrac{2}{3}H(\tfrac{3}{4}r)+o(1)\big)h\Big)
\]
Johnson balls $B(I_0,rh):=\{I:|I\triangle I_0|\le rh\}$ (`|I_0|=\lfloor h/3\rfloor`).

Fix one ball center $I_0$ and restrict every vector $w_i$ in this ball to $w_i':=w_i|_{I_0^c}\in\{0,\pm 1\}^n$, where $n=|I_0^c|=\lceil 2h/3\rceil$. For any two distinct witnesses $P_i\ne P_j$ in $B(I_0,rh)$, set
\[
a_i:=\frac{|I_i\setminus I_0|}{h}=\frac{r_i}{2}+o(1)\le\frac{r}{2}+o(1),\qquad
\beta:=\frac{|(I_i\setminus I_0)\cap(I_j\setminus I_0)|}{h},\qquad
\gamma:=\frac{|(I_0\setminus I_i)\cap(I_0\setminus I_j)|}{h}.
\]
Because $|I_i|/h=|I_0|/h=1/3+o(1)$, exact inclusion–exclusion on $I_0$ and $I_0^c$ gives
\[
|I_i\triangle I_j| = \big(2(a_i+a_j)-2\beta-2\gamma+o(1)\big)h \le (2r-2\beta-2\gamma+o(1))h.
\]
(Note $2r<2/9$ holds for $r<1/9$.) By Theorem 5(1), $|\langle w_i,w_j\rangle|\le (3r-3\beta-3\gamma+o(1))h$. Moreover $w_i$ and $w_j$ are simultaneously nonzero on $I_0$ precisely on $(I_0\setminus I_i)\cap(I_0\setminus I_j)$, which has cardinality $\gamma h$. Subtracting those $I_0$-coordinates yields
\[
|\langle w_i',w_j'\rangle| \le |\langle w_i,w_j\rangle| + \gamma h \le (3r-3\beta-2\gamma+o(1))h \le (3r+o(1))h.
\]
Meanwhile, since $|I_i\setminus I_0|=(a_i+o(1))h\le (\frac{r}{2}+o(1))h$, each restricted vector has Euclidean norm squared
\[
\|w_i'\|_2^2 = |I_0^c\setminus I_i| = \left(\frac{2}{3}-a_i+o(1)\right)h \ge \left(\frac{2}{3}-\frac{r}{2}+o(1)\right)h > 0.
\]
Put $u_i':=w_i'/\|w_i'\|_2\in S^{n-1}$. Whenever $P_i\ne P_j$, both $\langle u_i',u_j'\rangle$ and $\langle u_i',-u_j'\rangle$ have absolute value at most
\[
\frac{3r}{\frac{2}{3}-\frac{r}{2}} + o(1) = \frac{9r}{2-\frac{3}{2}r} + o(1) =: s(r)+o(1).
\]
At $r=0.07386$, $s(r)=0.351861<1$, so all vectors $\{\pm u_i'\}$ are pairwise distinct (in fact separated by distance $>1$). Applying the Kabatiansky–Levenshtein spherical packing bound in $\mathbb{R}^n$ (`n=\lceil 2h/3\rceil`) to the symmetric code $\{\pm u_i'\}\subset S^{n-1}$ (`|\{\pm u_i'\}|=2\cdot|B\cap\text{witnesses}|`, so the $\log 2$ factor is $o(h)$) bounds the number of witnesses in one Johnson ball by
\[
\exp\!\Big(\big(\tfrac{2}{3}K_{\mathrm{KL}}(s(r))+o(1)\big)h\Big).
\]
Multiplying by the Johnson ball covering count gives
\[
\frac{1}{h}\log P_d(1) \le H(1/3)-\frac{1}{3}H\!\left(\frac{3}{2}r\right)-\frac{2}{3}H\!\left(\frac{3}{4}r\right) + \frac{2}{3}K_{\mathrm{KL}}\!\left(\frac{9r}{2-\frac{3}{2}r}\right) + o(1).
\]
Evaluating at $r=0.07386$ yields covering cost $0.3777237$ and spherical term $\frac{2}{3}K_{\mathrm{KL}}(0.351861)=0.1000526$, summing to $0.4777763<0.47778$. $\square$

*(Comparison note: Had one retained binary `0 -> +1` padding on $I_0^c$ and used exact overlap tracking `(3r - 3\beta - 3\gamma)h + \gamma h + \beta h + (r - 2\beta)h = (4r - 4\beta - 2\gamma)h \le 4rh`, the normalized inner product `6.75r` drops to `6r` and binary `MRRW1` improves from `0.52937` to `0.51108` at `r=0.0623`; eliminating the padding completely via Theorem 2 achieves nearly double the further reduction down to `0.47778`.)*

---

## Theorem 3 (Markov-Quantile Compression & Elementary Symmetric Subset Encoding in Shorter Multipliers)

**Setup.** Let $\mathcal{D}$ be a nonempty finite set of occupied divisors of $m$, with $s=\omega(m)\ge 1$, $V=\sum_{p\mid m} v_p(m)$ (so $1+V\le 2+H$ where $H=\log(2dm^3)$), as in [Heights and denominator masks](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md#most-of-a-large-family-can-use-a-multiplier-determined-by-few-points). Equation `(7)` of that note took Markov at $1/2$ and encoded residual quotients $q/(q,\ell)$ by ordered prime-power lists with blanks, losing $2(1+V)^{\lfloor 2s/(t+1)\rfloor}$; at $D_d(m)=(2+H)^B$ and $t=\lceil 4s/B\rceil$, it retained only $(2+H)^{B/2}/2$.

**Theorem 3.** *For every integer $t\ge 1$ and real parameter $\delta>0$, set $k:=\big\lfloor\frac{(1+\delta)s}{t+1}\big\rfloor$. There exists an lcm $m'\mid m$ of at most $t+1$ occupied divisors in $\mathcal{D}$ satisfying*
\[
D_d(m') \ge \frac{\delta}{1+\delta}\,\frac{|\mathcal{D}|}{\sum_{j=0}^{\min(k,s)} e_j(v_1,\dots,v_s)}
\ge \frac{\delta}{1+\delta}\,\frac{|\mathcal{D}|}{\sum_{j=0}^{\min(k,s)}\binom{s}{j}(V/s)^j}
\ge \frac{\delta}{1+\delta}\,\frac{|\mathcal{D}|}{\sum_{j=0}^k V^j/j!},
\]
*where $v_1,\dots,v_s$ are the valuations $v_p(m)$ ($p\mid m$), and $e_j$ is the $j$-th elementary symmetric polynomial (satisfying $e_j(v_1,\dots,v_s)\le\binom{s}{j}(V/s)^j\le V^j/j!$ by Maclaurin's inequality). Whenever $k\le V$ (and in particular whenever $k\le s$, as $s\le V$), Rankin's bound on the truncated exponential series gives*
\[
\sum_{j=0}^k \frac{V^j}{j!} < \left(\frac{eV}{k}\right)^k \qquad (k\ge 1),
\]
*and taking $k=0$ gives $D_d(m')\ge \frac{\delta}{1+\delta}|\mathcal{D}|$ directly (`(eV/k)^k:=1` for $k=0$).*

**Corollaries for Estimate B compression.**
1. *(Nearly full exponent recovery.)* Fix any $\epsilon\in(0,1/2)$. If $D_d(m)=(2+H)^B$ along a sequence with $B\to\infty$, choose $\delta=\epsilon/2$ and $t=\lceil \frac{1+\delta}{\epsilon}s/B\rceil$ (roughly **half** the $t\ge \lceil 2s/(\epsilon B)\rceil$ generators required by the baseline Markov-$1/2$ proof for the same residual budget). Then $k\le\epsilon B\le V$, and since $k\mapsto (eV/k)^k$ is increasing on $[1,V]$ (`d/dk[k\log(eV/k)]=\log(V/k)\ge 0`) and $V<2+H$,
   \[
   D_d(m') \ge \frac{\epsilon}{2+\epsilon}\cdot\frac{(2+H)^B}{(e(2+H)/k)^k} \ge \frac{\epsilon}{2+\epsilon}\,(2+H)^{(1-\epsilon)B}\left(\frac{\epsilon B}{e}\right)^{\epsilon B},
   \]
   retaining arbitrarily close to the **full exponent $B$**.
2. *(Exact same generator count $t=\lceil 4s/B\rceil$.)* Setting $\delta=1/3$ at the baseline $t=\lceil 4s/B\rceil$ gives $k\le B/3\le V$, yielding
   \[
   D_d(m') \ge \frac{1}{4}\,(2+H)^{2B/3}\,\left(\frac{B}{3e}\right)^{B/3} \gg (2+H)^{2B/3}\quad \text{(vs.\ baseline }\tfrac{1}{2}(2+H)^{B/2}\text{)}.
   \]
3. *(Minimal generator count for polynomial fraction.)* Choosing $\delta=\epsilon/2$ and $t=\lceil (1+\epsilon)s/B\rceil$ reduces the generator count nearly **$4\times$** below $\lceil 4s/B\rceil$ while still keeping $k\le k_+:=\frac{1+\epsilon/2}{1+\epsilon}B\le (1-\frac{\epsilon}{3})B\le V$ (`\epsilon\in(0,1/2)`), hence retaining
   \[
   D_d(m') \ge \frac{\epsilon}{2+\epsilon}\,(2+H)^{B-k_+}\left(\frac{k_+}{e}\right)^{k_+} \ge \frac{\epsilon}{2+\epsilon}\,(2+H)^{\frac{\epsilon}{3}B}\qquad (B\ge 4).
   \]

*Proof.* Sample $q_1,\dots,q_t,q\in\mathcal{D}$ independently and uniformly, and set $\ell=\operatorname{lcm}(q_1,\dots,q_t)$. At each prime $p\mid m$, $q$ strictly exceeds $\max(v_p(q_1),\dots,v_p(q_t))$ precisely when $v_p(q)$ is the unique strict maximum among the $t+1$ symmetric i.i.d. draws $(q_1,\dots,q_t,q)$; by symmetry of the $t+1$ indices, the probability that the $(t+1)$-st draw strictly exceeds all preceding $t$ draws is at most $\frac{1}{t+1}$. Summing over the $s$ primes dividing $m$, the random variable $N(q_1,\dots,q_t;q):=\omega(q/\gcd(q,\ell))$ satisfies
\[
\mathbb{E}\big[N(q_1,\dots,q_t;q)\big] \le \frac{s}{t+1}.
\]
Hence there exists a fixed $t$-tuple $(q_1,\dots,q_t)\in\mathcal{D}^t$ with lcm $\ell$ such that the conditional expectation over $q\in\mathcal{D}$ satisfies $\mathbb{E}_q[N(\ell;q)]\le \frac{s}{t+1}$.

With $k=\lfloor\frac{(1+\delta)s}{t+1}\rfloor$, every integer $N\ge k+1$ satisfies $N\ge k+1 > \frac{(1+\delta)s}{t+1}$, so Markov's inequality yields
\[
\mathbb{P}_q\big(N(\ell;q)\ge k+1\big) \le \frac{\mathbb{E}_q[N(\ell;q)]}{k+1} < \frac{s/(t+1)}{(1+\delta)s/(t+1)} = \frac{1}{1+\delta}.
\]
Thus the subset $\mathcal{D}_0:=\{q\in\mathcal{D}: \omega(q/\gcd(q,\ell))\le k\}$ has cardinality $|\mathcal{D}_0|>\frac{\delta}{1+\delta}|\mathcal{D}|$ (when $k=0$, every $q\in\mathcal{D}_0$ divides $\ell$, so $m'=\ell$ already works!).

For $k\ge 1$, write $r(q):=q/\gcd(q,\ell)$. Any residual quotient $r(q)$ for $q\in\mathcal{D}_0$ is uniquely specified by its prime support $S=\operatorname{supp}(r(q))\subseteq\{p\mid m\}$ of size $j=|S|\le\min(k,s)$, together with the choice of positive exponent $1\le e_p\le v_p(m)$ for each $p\in S$. For each fixed $j\in\{0,\dots,\min(k,s)\}$, the number of such data $(S,\{e_p\}_{p\in S})$ is exactly
\[
\sum_{\substack{S\subseteq\{p\mid m\}\\ |S|=j}}\prod_{p\in S} v_p(m) = e_j(v_1,\dots,v_s).
\]
Expanding $(\sum_{i=1}^s v_i)^j$ shows every square-free monomial $v_{i_1}\cdots v_{i_j}$ occurs with multinomial coefficient $j!$, and since all $v_i\ge 1$ are positive, $e_j(v_1,\dots,v_s)\le \frac{1}{j!}\big(\sum_{i=1}^s v_i\big)^j = \frac{V^j}{j!}$. Summing over $0\le j\le\min(k,s)$ counts all possible residual quotients $r(q)$. Finally, whenever $1\le k\le V$, every term $0\le j\le k$ has $(k/V)^j\le 1$, so Rankin's trick gives
\[
\sum_{j=0}^k \frac{V^j}{j!} = \left(\frac{V}{k}\right)^k \sum_{j=0}^k \frac{k^j}{j!}\left(\frac{k}{V}\right)^{k-j} < \left(\frac{V}{k}\right)^k \sum_{j=0}^{\infty}\frac{k^j}{j!} = \left(\frac{eV}{k}\right)^k.
\]
Pigeonholing $\mathcal{D}_0$ over the distinct residual quotients selects one common quotient $a'=r(q_0)$ (`q_0\in\mathcal{D}_0`) realized by at least $|\mathcal{D}_0|/\sum_{j\le\min(k,s)}e_j(v)$ members of $\mathcal{D}_0$. Putting $m':=\operatorname{lcm}(\ell,q_0)=\ell a'$ realizes an lcm of at most $t+1$ members of $\mathcal{D}$ divisible by all members in this fiber, proving Theorem 3. $\square$

---

## Theorem 4 (Geometric Haar-Block Spectral Projection with Closed-Form Exact Variance Bound)

**Setup.** Keep the notation of [Heights and denominator masks](../research_notes/Occupied%20denominators%20in%20Estimate%20B/Heights%20and%20denominator%20masks.md#keeping-the-average-in-few-coordinates) (`eq. (15)` and lines `157–178`): $n=dm^3$, $H_i=\log(dq_i^3)/3$, $H_*=\frac{1}{M}\sum_i H_i$, $h=\omega(n)$, $e_p=v_p(n)$, $\Omega(n)=\sum_p e_p$, and for $\theta\in\{0,2\}$ the coordinate budget is
\[
D = 3 + \mathbf{1}_{\theta=2}r_d + \min\!\Big(\Omega(n),\; h^{4/3}+\log\tau(n),\; L/\log(2L)\Big), \qquad K=\lceil D^{1/4}\rceil.
\]
The original features $F_i$ have entry $\sqrt{\log p}$ on $(p,j,t)$ whenever witness $i$ passes prime $p$ at depth $j$ with root $t$ (`\|F_i\|^2 = 3H_i`, `\|\bar F\|^2 = I`). Partitioning depths $j\ge 1$ by powers of $2$ (`1,2,4,8,\dots`) and projecting orthogonally onto block-constant vectors yielded `(15)`: $\frac{9}{4}H_i\le \|G_i\|^2\le 3H_i$, and hence line `177`: $\|X_i-X_l\|^2\ge \frac{1}{4}(H_i+H_l)-O(1)$ where $X_i=(\sqrt{\theta}P_i, G_i)$ (omitting $P_i$ when $\theta=0$).

**Theorem 4.** *For any parameter $\eta\in(0,1]$, define the integer depth-bucket boundaries*
\[
t_0:=1,\qquad t_{k+1}:=t_k+\max\!\big(1,\,\lfloor\eta(t_k-1)\rfloor\big)\qquad (k\ge 0),
\]
*together with the frequency refinement at the $K=\lceil D^{1/4}\rceil$ equal bins of $\sqrt{f_{p,j,t}}\in[0,1]$, yielding projected feature vectors $G_i$ in $O_\eta(D)$ coordinates. Set the exact variance-to-depth constant*
\[
\kappa_\eta := \frac{\eta}{2+\eta+2\sqrt{1+\eta}} = \left(\frac{\sqrt{1+\eta}-1}{\sqrt{\eta}}\right)^2 < \frac{\eta}{4}.
\]
*Then for every witness $i$ and pair $i\ne l$:*
1. **Exact binary-dyadic sharpening ($\eta=1$):** Even with the **unchanged** dyadic grid $t_k=2^k$, $\kappa_1=3-2\sqrt{2}=0.17157\dots$, upgrading $\frac{9}{4}H_i = 2.25 H_i$ directly to
   \[
   (6\sqrt{2}-6)H_i \approx 2.48528\,H_i \le \|G_i\|^2 \le 3H_i,\qquad \|X_i-X_l\|^2 \ge (6\sqrt{2}-8)(H_i+H_l)-O(1) \approx 0.48528(H_i+H_l)-O(1).
   \]
2. **Arbitrary $\eta\in(0,1)$ gap amplification:** In $O_\eta(D)$ coordinates,
   \[
   \langle G_i,G_l\rangle \le \langle F_i,F_l\rangle,\qquad 3(1-\kappa_\eta)H_i \le \|G_i\|^2 \le 3H_i,\qquad 0\le I-\|\bar G\|^2 \le \frac{12 H_*}{D^{1/2}},
   \]
   *and the guaranteed metric separation $\|X_i-X_l\|^2$ is amplified nearly **$4\times$** over $\frac{1}{4}(H_i+H_l)-O(1)$ to*
   \[
   \|X_i-X_l\|^2 \ge (1-3\kappa_\eta)(H_i+H_l)-O(1) \ge \left(1-\frac{3\eta}{4}\right)(H_i+H_l)-O(1).
   \]

### Lemma 4.1 (Algebraic maximum of block-projection deficit relative to cumulative depth)

*For every block $B_k=[t_k,t_{k+1})$ of size $s=t_{k+1}-t_k\ge 1$ containing partial overflow $a\in\{0,1,\dots,s\}$ (so the prime's true active depth is $e = t_k-1+a$),*
\[
a\left(1-\frac{a}{s}\right) \le \kappa_\eta\, e.
\]

*Proof.* When $s=1$ (`a\in\{0,1\}`), $a(1-a/s)=0\le \kappa_\eta e$. When $s>1$, the recurrence forces $s=\lfloor\eta(t_k-1)\rfloor\le \eta(t_k-1)$, so $t_k-1\ge s/\eta$ and $e\ge \frac{s}{\eta}+a$. For $a=0$ both sides vanish; for $a>0$ (`u:=a/s\in(0,1]`),
\[
\frac{a(1-a/s)}{e} \le \frac{u(1-u)}{\frac{1}{\eta}+u} = \frac{\eta\,u(1-u)}{1+\eta u}.
\]
Maximize $g(u)=\frac{\eta u(1-u)}{1+\eta u}$ on $[0,1]$: compute
\[
\frac{1+\eta u}{\eta} - \frac{\eta u(1-u)}{\eta} \quad\Longrightarrow\quad g'(u)=\eta\,\frac{(1-2u)(1+\eta u)-\eta u(1-u)}{(1+\eta u)^2} = \eta\,\frac{1-2u-\eta u^2}{(1+\eta u)^2}.
\]
The unique positive root of $\eta u^2+2u-1=0$ is $u_*=\frac{-1+\sqrt{1+\eta}}{\eta} = \frac{1}{1+\sqrt{1+\eta}}\in(0,1)$. Note $1-2u_*=\eta u_*^2$ and $1+\eta u_*=\sqrt{1+\eta}$, so substituting $u_*$ yields
\[
g(u_*) = \frac{\eta\cdot \frac{\sqrt{1+\eta}-1}{\eta}\cdot\frac{\eta+1-\sqrt{1+\eta}}{\eta}}{\sqrt{1+\eta}}
= \frac{(\sqrt{1+\eta}-1)^2}{\eta}
= \frac{\eta}{2+\eta+2\sqrt{1+\eta}} = \kappa_\eta.
\]
Note also $2+\eta+2\sqrt{1+\eta} > 2+0+2 = 4$ for every $\eta>0$, so $\kappa_\eta < \eta/4$. $\square$

### Proof of Theorem 4

First check coordinate count: the first $1+\lfloor 1/\eta\rfloor$ blocks are singletons ($s_k=1$). For every subsequent index ($t_k-1\ge \lfloor 1/\eta\rfloor+1 > 1/\eta$), $\eta(t_k-1)>1$, so $\lfloor\eta(t_k-1)\rfloor\ge\frac{1}{2}\eta(t_k-1)$, yielding $t_{k+1}-1\ge (1+\eta/2)(t_k-1)$. Hence the number of blocks meeting $\{1,\dots,e_p\}$ is at most $2+1/\eta+\frac{\log(1+e_p)}{\log(1+\eta/2)}=O_\eta(1+\log(1+e_p))$. Combining with the $K=\lceil D^{1/4}\rceil$ monotone $\sqrt{f_{p,j,t}}$ frequency cuts (at most $K$ cuts per prime because $f_{p,j,t}$ decreases in $j$) uses $O_\eta(K+\log(1+e_p))$ blocks per prime, and keeping exact coordinates at $p>\sqrt{L}$ on the third branch of $D$ gives $O_\eta(D)$ coordinates exactly as in the baseline proof of `(15)`.

Second, because block averaging preserves $\frac{ab}{s}\le\min(a,b)$ on every block (`\max(a,b)\le s`), $\langle G_i,G_l\rangle\le\langle F_i,F_l\rangle$ holds for any depth partition. Furthermore, refining the geometric partition by the $K$ frequency cuts only shrinks each boundary block's length $s_m\le s$ without moving $(t_k-1)$ earlier, so Lemma 4.1 holds on the refined partition as well: each active $(p,t)$ loses at most $\kappa_\eta e_{p,t}\log p$, and summing over all $(p,t)$ loses at most $\kappa_\eta\|F_i\|^2 = 3\kappa_\eta H_i$. Therefore
\[
3(1-\kappa_\eta)H_i \le \|G_i\|^2 \le 3H_i.
\]
Since the frequency intervals have width $1/K$ on $\sqrt{f_{p,j,t}}$, $(f-u^2)^2\le 4f/K^2$, preserving $0\le I-\|\bar G\|^2\le 12H_*/K^2\le 12H_*/D^{1/2}$. Finally, recall from the baseline proof that $\langle X_i,X_l\rangle\le H_i+H_l+O(1)$ (`i\ne l`) and $\|X_i\|^2=\|G_i\|^2+\theta\|P_i\|^2\ge \|G_i\|^2\ge 3(1-\kappa_\eta)H_i$. Expanding $\|X_i-X_l\|^2=\|X_i\|^2+\|X_l\|^2-2\langle X_i,X_l\rangle$ gives
\[
\|X_i-X_l\|^2 \ge \big(3(1-\kappa_\eta)-2\big)(H_i+H_l)-O(1) = (1-3\kappa_\eta)(H_i+H_l)-O(1). \qquad \square
\]

---

## Verification Summary

All inequalities, asymptotic rates, finite-$J$ and finite-$e$ algebraic identities, and numerical constants across Theorems 1–4 are verified independently by the standalone script [check_pinelis_ternary_quantile_haar.mjs](../code/check_pinelis_ternary_quantile_haar.mjs).

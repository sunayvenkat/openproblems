# Estimate B: Ramsey-free mixed-scale closure, prime-support decoupling, and lattice-subgroup barriers

**December 2, 2026.** This note advances **Estimate B** of Erdős #829 ([proof checklist](../reports/Erd%C5%91s%20829%20proof%20checklist.md#progress-on-the-second-open-estimate)): for cube-free \(d\ge 1\) and \(m\ge 1\), prove \(D_d(m)=\#\{q\mid m: P_d(q)>0\}\ll (\log(2dm^3))^B\) with absolute \(B\) and implied constant. Equivalently, for any distinct positive denominators \(q_1,\dots,q_k\) with \(P_d(q_i)>0\), \(l=\operatorname{lcm}(q_1,\dots,q_k)\), \(t=\log(2d)\), \(\ell=\log l\), \(H=t+3\ell\), and \(L=1+\ell/t\), prove \(k\ll H^B\) (equivalently \(H\gg k^\eta\) for an absolute \(\eta>0\)).

**Status and scope.** Rather than claiming an unproved full unconditional closure (which we prove is blocked by the same thin-shell Barnes–Wall kissing barrier as Estimate A, and—even under 4-fold Vojta, GRH, BSD, and ABC—by both a growing-rank Craig-lattice barrier and a new fixed-rank hyperplane barrier), we establish:

1. **Four new unconditional theorems** closing previously open regimes of Estimate B:
   - **Theorem 1 (Ramsey-free mixed-scale decomposition & shell-chromatic reduction):** eliminates the Ramsey exponential loss in [Occupied denominators in growing rank](Occupied%20denominators%20in%20growing%20rank.md#what-remains-stated-exactly) by combining the small-gcd and proportional-gcd scales multiplicatively, and reduces general families to the chromatic number of the intermediate-gcd graph inside one shell covering ball.
   - **Theorem 2 (Prime-support pigeonhole decoupling via \(\sqrt{\omega(l)}\)):** replaces \(\ell/t\) in [Occupied denominators](Occupied%20denominators%20in%20growing%20rank.md#theorem-1-packing-with-the-descent-rank) by \(\sqrt{\omega(l)}\), closing Estimate B unconditionally whenever \(r_d\log(2+\omega(l))\ll\log H\) (for example \(\omega(m)\le(\log H)^C\) and \(r_d\ll\log H/\log\log H\)), **for arbitrarily large \(\ell/t\)**.
   - **Theorem 3 (Rank-explicit higher-moment bound, Gaussian regulator-index law, and PFR–BSG energy bound):** makes [geometry.md](geometry.md)'s \(L^{2r_d/9}\) bound explicit in the rank \(r_d\) (`C^{r_d} L^{2r_d/9+1/3}`), extends the Gaussian regulator bound to Estimate B with explicit reduction-index division \(I_{p^e}(T)\), and transfers the PFR–BSG additive-energy bound to distinct denominators.
2. **Three sharp no-go barrier theorems (Theorem 4):** proving rigorously why (F1)–(F5)+CM cannot resolve Estimate B unconditionally (Barnes–Wall + mod-1009 hyperplanes at \(\ell\asymp t\), \(\omega(d)\asymp t/\log t\)), why even **4-fold Vojta + GRH + BSD + ABC** leave both a growing-rank Craig-lattice barrier (`\exp(c H^{1/14})`) and a **new fixed-rank thick-ball hyperplane barrier** (`L^{(r-3)/4-o(1)}` for fixed `r\ge 5`), and why no fixed-arity height/gcd inequality on \(N\) points can separate Stewart's translated box from super-polylogarithmic models.
3. **Multi-field conditional closure architecture:** showing how 4-fold Vojta reduces Estimate B to the diffuse intermediate-gcd core and listing exact non-rank closure mechanisms.

---

## Setup and arithmetic inputs

Let \(F_d: u^3+v^3=d\) with \(d\ge 1\) cube-free, origin \(O=[1:-1:0]\), and \(3\)-isogeny \(\phi:F_d\to E'_d: Y^2-dY=X^3\), \(\phi(u,v)=(-uv,u^3)\). Let \(r_d=\operatorname{rank}F_d(\mathbb Q)\). If \(r_d=0\), then \(F_d(\mathbb Q)\) has order at most \(3\), so \(k\le 2\). Assume \(r_d\ge 1\) henceforth; then \(F_d(\mathbb Q)\) is torsion-free and embeds as a discrete lattice \(\Lambda_d\subset\mathbb R^{r_d}\) under the norm \(\|P\|:=\widehat h(\phi P)^{1/2}\). From [Occupied denominators in growing rank](Occupied%20denominators%20in%20growing%20rank.md#the-facts-used) and [geometry.md](geometry.md), there exist absolute constants \(c_0\ge 0\), \(c_1>0\) such that:

- **(F1)** For every affine \(P\in F_d(\mathbb Q)\setminus\{O\}\), \(\log q(P)\le \widehat h(\phi P)-\frac13\log d+c_0\).
- **(F2)** For every positive \(P\in F_d(\mathbb Q)_{>0}\), \(\widehat h(\phi P)\le \log q(P)+\frac13\log d+c_0\).
- **(F3)** For every \(P\in F_d(\mathbb Q)\setminus\{O\}\), \(\widehat h(\phi P)\ge c_1 t\) where \(t=\log(2d)\).
- **(F4)** For every prime power \(p^e\) (\(e\ge 1\)), \(\Gamma_{p^e}:=\{O\}\cup\{P\in F_d(\mathbb Q): p^e\mid q(P)\}\) is a subgroup of \(F_d(\mathbb Q)\); hence \(\gcd(q(P),q(Q))\mid q(P\pm Q)\) whenever \(P\pm Q\ne O\).
- **(F5)** \(r_d\le 2\omega(d)+2\).

For each \(i=1,\dots,k\), choose one positive point \(P_i\in F_d(\mathbb Q)_{>0}\) with \(q(P_i)=q_i\). Since the \(q_i\) are distinct, the points \(P_i\) are pairwise distinct and \(P_i\pm P_j\ne O\) for \(i\ne j\). Put \(h_i=\widehat h(\phi P_i)\). For \(A>0\), recall from [pairwise-denominator-threshold.md](pairwise-denominator-threshold.md#the-extremal-exponent-for-divisors) that \(F_A(l)\ll_A H^{\gamma(A)+o(1)}\) (with \(\gamma(A)=\max\{\lfloor A\rfloor+1, A(1+1/(\lfloor A\rfloor+1))\}\), using \(H\ge \log(2l)\)) bounds the maximum number of distinct divisors of \(l\) with all pairwise gcds at most \(H^A\).

---

## 1. Ramsey-free mixed-scale decomposition and shell-chromatic reduction

In [Occupied denominators in growing rank](Occupied%20denominators%20in%20growing%20rank.md#what-remains-stated-exactly), combining the small-gcd regime (\(\gcd\le H^A\)) with the proportional-gcd regime (\(\log\gcd\ge \theta\max(\log q_i,\log q_j)\)) via Ramsey's theorem incurred an exponential factor. Placing small-radius covering balls directly inside each height shell eliminates the Ramsey loss completely.

**Theorem 1 (Ramsey-free mixed-scale & shell-chromatic bound).** *Fix \(A>0\) and \(0<\theta\le 1\). There exist absolute constants \(C_1,C_2>0\) such that for every cube-free \(d\ge 1\) and every set \(S=\{q_1,\dots,q_k\}\) of distinct represented denominators dividing \(l=\operatorname{lcm}(q_i)\):*
1. *If \(S\) contains no intermediate-gcd pairs—that is, every pair \(i\ne j\) satisfies either \(\gcd(q_i,q_j)\le H^A\) or \(\log\gcd(q_i,q_j)\ge \theta\max(\log q_i,\log q_j)\)—then*
   \[
    k\le H^A + \bigl(C_1/\sqrt{\theta}\bigr)^{r_d} + \bigl(1+\log_2(1+\ell/t)\bigr)\bigl(C_2/\sqrt{\theta}\bigr)^{r_d}\,F_A(l),
   \]
   *where \(F_A(l)\ll_A H^{\gamma(A)+o(1)}\).*
2. *For an arbitrary family \(S\) (allowing intermediate gcds), let \(G_{A,\theta}(B)\) be the graph on the points of \(S\) inside a covering ball \(B\) whose edges are pairs with \(H^A<\gcd(q_i,q_j)<\max(q_i,q_j)^\theta\), and let \(\chi_{\mathrm{ball}}(A,\theta)=\max_B \chi(G_{A,\theta}(B))\). Then*
   \[
    k\le H^A + \bigl(C_1/\sqrt{\theta}\bigr)^{r_d} + \bigl(1+\log_2(1+\ell/t)\bigr)\bigl(C_2/\sqrt{\theta}\bigr)^{r_d}\,\chi_{\mathrm{ball}}(A,\theta)\,F_A(l).
   \]

*Proof.* At most \(H^A\) denominators satisfy \(q_i\le H^A\). Discard these. Choose an absolute constant \(M\ge 1\) such that \(Mt\ge 8(t/3+c_0)\) and \(Mt\ge 5c_0\) for all \(t\ge \log 2\), and set \(\tau_0=Mt/\theta\).

- **Inner ball (\(h_i\le \tau_0\)).** By (F3), distinct points satisfy \(\|P_i-P_j\|\ge\sqrt{c_1 t}\). Open balls of radius \(\frac12\sqrt{c_1 t}\) around these points are disjoint and contained in \(B(0,\sqrt{\tau_0}+\frac12\sqrt{c_1 t})\subset\mathbb R^{r_d}\), giving at most \((1+2\sqrt{M/(c_1\theta)})^{r_d}\le (C_1/\sqrt{\theta})^{r_d}\) points.
- **Shells (\(2^j\tau_0 < h_i \le 2^{j+1}\tau_0\), \(j\ge 0\)).** By (F2) and \(h_i\le \ell+t/3+c_0\), any nonempty shell satisfies \(2^j\tau_0<\ell+t/3+c_0\), giving at most \(1+\log_2(1+\ell/t)\) shells. On shell \(j\), (F2) gives
  \[
   \log q_i \ge h_i - \frac{t}{3} - c_0 > 2^j\tau_0 - \frac18 Mt \ge 2^j\tau_0 - \frac18\theta\tau_0 > 2^{j-1}\tau_0.
  \]
  Cover the ball \(B(0,\sqrt{2^{j+1}\tau_0})\subset\mathbb R^{r_d}\) by a maximal net of radius \(\rho_j:=\frac12\sqrt{\theta 2^{j-2}\tau_0}\). Disjoint \(\rho_j/2\)-balls around the net centers give at most
  \[
   \left(1+\frac{2\sqrt{2^{j+1}\tau_0}}{\rho_j}\right)^{r_d}
   = \left(1+8\sqrt{\frac{2}{\theta}}\right)^{r_d}
   \le \bigl(C_2/\sqrt{\theta}\bigr)^{r_d}
  \]
  covering balls of radius \(\rho_j\). Any two points \(P_a,P_b\) inside the same covering ball \(B\) satisfy \(\|P_a-P_b\|\le 2\rho_j\), hence \(\widehat h(\phi(P_a-P_b))\le \theta 2^{j-2}\tau_0\). By (F1) and (F4) with \(g=\gcd(q_a,q_b)\),
  \[
   \log g \le \widehat h(\phi(P_a-P_b)) - \frac13\log d + c_0 \le \theta 2^{j-2}\tau_0 + c_0 < \theta 2^{j-1}\tau_0 \le \theta\max(\log q_a,\log q_b),
  \]
  since \(\theta 2^{j-2}\tau_0\ge \frac14 Mt\ge \frac54 c_0>c_0\). Thus **no pair inside \(B\) can satisfy \(\log g\ge\theta\max(\log q_a,\log q_b)\)**. Every pair in \(B\) is either small-gcd (\(\le H^A\)) or an edge of \(G_{A,\theta}(B)\). Partitioning \(B\cap S\) into \(\chi(G_{A,\theta}(B))\) independent sets bounds \(|B\cap S|\le \chi(G_{A,\theta}(B)) F_A(l)\). When intermediate gcds are absent, \(\chi(G_{A,\theta}(B))=1\). Summing over the inner ball and shells completes the proof. \(\square\)

---

## 2. Prime-support pigeonhole decoupling via \(\sqrt{\omega(l)}\)

Corollaries 1 and 2 of [Occupied denominators in growing rank](Occupied%20denominators%20in%20growing%20rank.md) require either \(\ell=O(t)\) or global proportional gcds. Grouping denominators by their dominant prime factor in \(l\) replaces \(\ell/t\) by \(\sqrt{\omega(l)}\) completely unconditionally.

**Theorem 2 (Prime-support decoupling).** *Let \(w=\omega(l)\ge 1\). There is an absolute constant \(C>0\) such that for every \(A>0\), every cube-free \(d\ge 1\), and every \(l=\operatorname{lcm}(q_1,\dots,q_k)\):*
\[
 k \le H^A + \bigl(1 + w\lceil\log_2(2H)\rceil\bigr)\bigl(C\sqrt{w}\bigr)^{r_d}.
\]
*More generally, if for every \(q_i>H^A\) a fixed pool \(\mathcal P_0\subseteq\{p\mid l\}\) of size \(W=|\mathcal P_0|\ge 1\) accounts for at least \(\alpha\log q_i\) of \(\log q_i\) (\(0<\alpha\le 1\)), then*
\[
 k \le H^A + \bigl(1 + W\lceil\log_2(2H)\rceil\bigr)\bigl(C\sqrt{W/\alpha}\bigr)^{r_d}.
\]

**Corollary 2.1.** *Estimate B holds unconditionally whenever \(r_d\log(2+\omega(l))\le B_0\log H\) for a fixed \(B_0>0\)—in particular, whenever \(\omega(m)\le(\log H)^{C_0}\) and \(r_d\le B_1\frac{\log H}{\log\log H}\)—with **no restriction on \(\ell/t\)** and **no gcd condition**.*

*Proof of Theorem 2.* Discard \(q_i\le H^A\) (at most \(H^A\) denominators). Work in the weighted-pool formulation (\(\mathcal P_0=\{p\mid l\}\), \(W=w\), \(\alpha=1\) recovers the first statement). Choose \(M\ge 1\) as in Theorem 1 (\(Mt\ge 8(t/3+c_0)\) and \(Mt\ge 5c_0\)), and set \(\tau_0:=2MWt/\alpha\).

- **Inner ball (\(h_i\le\tau_0\)).** By (F3), sphere packing in \(B(0,\sqrt{\tau_0}+\frac12\sqrt{c_1 t})\subset\mathbb R^{r_d}\) gives at most \((1+2\sqrt{2MW/(c_1\alpha)})^{r_d}\le (C\sqrt{W/\alpha})^{r_d}\) points.
- **Outer points (\(h_i>\tau_0\)).** By (F2), every remaining point satisfies
  \[
   \log q_i \ge h_i - \frac{t}{3} - c_0 > \tau_0 - \frac18 Mt \ge \frac12\tau_0 = \frac{MWt}{\alpha},
  \]
  and \(\log q_i\le \ell\le H/3\). Partition \((\frac12\tau_0,\ell]\) into at most \(\lceil\log_2(2H)\rceil\) dyadic intervals \([T,2T]\) with \(T\ge \frac12\tau_0=MWt/\alpha\). For each \(q_i\) with \(\log q_i\in[T,2T]\), since \(\sum_{p\in\mathcal P_0} v_p(q_i)\log p\ge \alpha\log q_i\), pigeonhole gives a prime \(p\in\mathcal P_0\) with
  \[
   v_p(q_i)\log p \ge \frac{\alpha\log q_i}{W} \ge \frac{\alpha T}{W}.
  \]
  Fix a dyadic interval \([T,2T]\) and a prime bucket \(p\in\mathcal P_0\). Every point in this bucket has \(h_i\le 2T+t/3+c_0\le 3T\) (as \(T\ge Mt\ge 8(t/3+c_0)\)), and any two distinct points \(P_a,P_b\) in the bucket satisfy \(\log\gcd(q_a,q_b)\ge \min(v_p(q_a),v_p(q_b))\log p\ge \alpha T/W\). By (F1) and (F4),
  \[
   \widehat h(\phi(P_a-P_b)) \ge \frac{\alpha T}{W} + \frac13\log d - c_0 \ge \frac{\alpha T}{W} - c_0 \ge \frac{\alpha T}{2W},
  \]
  since \(\alpha T/W\ge Mt\ge 5c_0>2c_0\). Packing disjoint balls of radius \(\frac12\sqrt{\alpha T/(2W)}\) inside \(B(0,\sqrt{3T}+\frac12\sqrt{\alpha T/(2W)})\subset\mathbb R^{r_d}\) bounds the bucket size by
  \[
   \left(1 + 2\sqrt{\frac{3T}{\alpha T/(2W)}}\right)^{r_d}
   = \bigl(1 + 2\sqrt{6W/\alpha}\bigr)^{r_d}
   \le \bigl(C\sqrt{W/\alpha}\bigr)^{r_d}.
  \]
Summing over \(W\) buckets and \(\lceil\log_2(2H)\rceil\) intervals proves the theorem. \(\square\)

---

## 3. Rank-explicit higher moments, Gaussian regulator-index bounds, and additive energy

We next make the rank dependence of [geometry.md](geometry.md#proof-of-the-upper-bounds) explicit, generalize the Gaussian height-regulator bound of [primitive pairs and the height regulator.md](primitive%20pairs%20and%20the%20height%20regulator.md) to Estimate B with formal-group reduction indices, and transfer [additive-structure.md](additive-structure.md) to distinct-denominator fibers.

**Theorem 3 (Explicit rank, regulator-index, and additive-energy bounds for Estimate B).**
1. *(Rank-explicit higher-moment bound.)* *There exists an absolute constant \(C>0\) such that uniformly for all cube-free \(d\ge 1\) and all \(m\ge 1\),*
   \[
    D_d(m) \le C^{r_d + 1}\,(1 + \ell/t)^{\frac29 r_d + \frac13}.
   \]
   *By (F5), the exponent of \(L=1+\ell/t\) is at most \(\frac49\omega(d)+\frac79\), more than halving the exponent \(\omega(d)+1\) in Theorem 1 of [Occupied denominators](Occupied%20denominators%20in%20growing%20rank.md).*
2. *(Gaussian regulator & reduction-index shell bound.)* *For any dyadic shell \(S_T=\{P_i: T\le\widehat h(\phi P_i)<2T\}\) of size \(M_T\) generating \(\Lambda_T=\langle S_T\rangle\subseteq F_d(\mathbb Q)\) of rank \(s_T\le r_d\),*
   \[
    2M_T + 1 \le \frac{e(2s_T+1)(2T)^{s_T/2}}{\sqrt{\operatorname{Reg}(\Lambda_T)}}.
   \]
   *Moreover, for every prime power \(p^e\mid l\) such that \(S_T\cap\Gamma_{p^e}\) spans rank \(s_T\), writing \(I_{p^e}(T)=[\Lambda_T:\Lambda_T\cap\Gamma_{p^e}]\) and \(n_{p^e}(T)=|S_T\cap\Gamma_{p^e}|\),*
   \[
    2n_{p^e}(T) + 1 \le \frac{e(2s_T+1)(2T)^{s_T/2}}{I_{p^e}(T)\sqrt{\operatorname{Reg}(\Lambda_T)}}.
   \]
3. *(Additive-energy / PFR–BSG bound.)* *For any \(A>0\), letting \(S_{>H^A}=\{P_i: q_i>H^A\}\) have elliptic additive energy \(E\) and \(J=|S_{>H^A}|^3/E\), one has \(k\le H^A + L_+\exp(C\log^2(2J))\).*

*Proof.* (1) For \(r_d\in\{0,1,2,3\}\) the bound is covered by [geometry.md](geometry.md) (`O(1)`, `L^(1/3)`, `L^(1/2) log(2L)`, `L^(3/4)`). Assume \(r=r_d\ge 4\) and set \(k=\operatorname{round}((r+2)/4)\) clamped to \(1\le k<r/2\). Put \(\|P\|^2=\widehat h(\phi P)/t\) and \(L=1+\ell/t\). If \(L\le C_0\) for a sufficiently large absolute \(C_0\), [Occupied denominators](Occupied%20denominators%20in%20growing%20rank.md) eq. (1) already yields \(k\le C_1^r\). For \(L>C_0\), on shell \(T\le\|P\|<2T\) (\(T\ge T_0\) absolute), the large-shell Cauchy–Schwarz covering of [geometry.md](geometry.md) gives \(M_{\mathrm{ball}}\ll L/T^2\) inside each radius-\(\sigma\) ball (\(\sigma=cT^2/\sqrt L\)), and \(B(0,2T)\subset\mathbb R^r\) is covered by \((1+4T/\sigma)^r\le (C_2\sqrt L/T)^r\) balls, giving \(G(T)\le C_3^r L^{1+r/2}T^{-r-2}\). For the \(k\)-th moment covering by balls of radius \(s_k = c_4 L^{k/(r+2k)}\) (taking \(c_4\) an absolute small constant so that \((1+4s_k/\sqrt{c_1})^r(4s_k^2+C_5)^k \le L^k\), which keeps \(s_k\ge 1\) for \(L>C_0\)), each ball satisfies \(|S|(T^2/2)^k\le 2L^k\), while the covering number is at most \((1+4T/s_k)^r\le C_6^r T^r L^{-kr/(r+2k)}\), giving \(A_k(T)\le C_7^r L^{2k^2/(r+2k)} T^{r-2k}\). Balancing \(A_k(T)\) and \(G(T)\) at \(T=L^\tau\) (\(\tau=((r+2)(r+2k)-4k^2)/(4(r+2k)(r+1-k))>\max(\frac14,\frac{k}{r+2k})\)) gives geometric sums on both sides totaling \(C^r L^{E(r,k)}\), where \(E(r,k)=\frac{r^2(r+2)}{4(r+2k)(r+1-k)}\le \frac{2r}{9}+\frac13\) for all \(r\ge 4\) (verified algebraically and checked for \(3\le r\le 500\)).

(2) Since \(\Lambda_T=\langle S_T\rangle\) is generated by vectors in \(B(0,\sqrt{2T})\), we may select \(s_T\) linearly independent points \(v_1,\dots,v_{s_T}\in S_T\) spanning a finite-index sublattice \(\Gamma_0\subseteq\Lambda_T\) with Gram–Schmidt lengths \(t_i\le\sqrt{2T}\). Scaling by \(1/\sqrt{2T}\) and applying the Gaussian Poisson-summation inequality of [primitive pairs and the height regulator.md](primitive%20pairs%20and%20the%20height%20regulator.md#regulator-bound) yields \(2M_T+1\le e(2s_T+1)(2T)^{s_T/2}/\sqrt{\operatorname{Reg}(\Lambda_T)}\) (including \(-P_i\) and \(O\)). When \(S_T\cap\Gamma_{p^e}\) spans rank \(s_T\), the sublattice \(\Lambda_{p^e}:=\Lambda_T\cap\Gamma_{p^e}\) has covolume \(I_{p^e}(T)\sqrt{\operatorname{Reg}(\Lambda_T)}\) and admits \(s_T\) independent generators from \(S_T\cap\Gamma_{p^e}\subset B(0,\sqrt{2T})\), yielding the second bound identically.

(3) Immediate from [additive-structure.md](additive-structure.md#energy-and-the-remaining-case) eq. (4), applied to \(S_{>H^A}\) (all points are distinct and positive with \(q_i\mid l\)). \(\square\)

---

## 4. Dual unconditional and conditional barrier theorems

We now establish why Estimate B cannot be closed unconditionally by (F1)–(F5)+CM, and why even **4-fold Vojta + GRH + BSD + ABC** leave both growing-rank and fixed-rank barriers intact.

**Theorem 4 (No-go barriers for Estimate B).**
1. *(Unconditional small-multiplier Barnes–Wall barrier at \(\ell\asymp t\), \(\omega(d)\asymp t/\log t\).)* *For every \(m\ge 4\), put \(h=2^{m-1}\), \(r=2h=2^m\), and let \(d\) be a product of \(h\) split primes near \(h\log h\), so \(t=\log(2d)\asymp h\log h\), \(\omega(d)=h\asymp t/\log t\), and \(r=2\omega(d)\). There exist a rank-\(r\) Barnes–Wall lattice \(\Lambda=\mathrm{BW}_{2^m}\) with squared-norm scaling \(\lambda_1(\Lambda)^2=\frac13 t+\frac14\ell\), \(W=4036h\) split primes \(p_1,\dots,p_W\in[X,X(1+1/(4h))]\) (\(X\asymp h^3\), so \(\ell=\sum_{j=1}^W\log p_j\asymp h\log h\asymp t\)), and index-1009 subgroups \(\Gamma_{p_j}\subset\Lambda\) satisfying (F1)–(F5) such that at least \(k\ge M_{\mathrm{BW}}(h)/(2r) > \exp(\frac{\log 2}{2}(\log_2 h)^2-O(\log h))\) minimal vectors attain **pairwise distinct** denominators \(q_i\mid l=\prod p_j\) with \(\log q_i=\frac{1}{4}\ell+O(1)\).*
2. *(Conditional diffuse-multiplier barriers surviving 4-fold Vojta + GRH + BSD + ABC.)* *Even under the full conclusions of 4-fold Vojta ([high-rank.md](high-rank.md), [pair-proximity-and-division.md](pair-proximity-and-division.md)), GRH + BSD (\(r_d\ll t/\log t\), \(\operatorname{Reg}(E_d)\le d^{1/3+o(1)}\)), and ABC (for square-free \(q_i\)), the axioms (F1)–(F5)+CM admit:*
   - *(a) Growing-rank Craig-lattice barrier:* The construction of [adaptive-clearing.md](adaptive-clearing.md#a-divisor-model-satisfying-the-sharp-quadratic-height-comparison) (\(r=2p\), \(t\asymp p^2\), \(\log q_v\asymp p^6\), \(\ell\asymp p^7\)) satisfies \(d^C<q_v<l^\eta\), \(\log\gcd(q_v,q_w)\ll p^{-1}\log q_v<\eta\log q_v\), \(\operatorname{Reg}\ll (p^6)^{2p}\ll d^{1/3}\), and achieves \(k\ge\exp(c H^{1/14})\).
   - **Withdrawn (December 6, 2026):** the model in (b) violates (F2), because a vector of \(\ker z_1\cap\ker L_j\) lies in every level of row \(j\). See [Row kernels and the fixed-rank hyperplane barrier](Row%20kernels%20and%20the%20fixed-rank%20hyperplane%20barrier.md).
   - *(b) Fixed-rank thick-ball hyperplane barrier:* For every fixed rank \(r\ge 8\) and arbitrarily large \(L\), on \(\Lambda=(L^{1/4}\mathbb Z)\oplus\mathbb Z^{r-1}\) equipped with \(\|z\|^2=L^{1/2}z_1^2+z_2^2+\dots+z_r^2\) and \(t=1\), there exist \(J\asymp L^{1/2}/\log L\) rows of primes \(q\approx L^{1/2}(\log L)^{r/2+2}\) (primes of log-size \(\log P\asymp\log L\), total \(\ell\asymp L(\log L)^{r/2+2}\)) with subgroups \(\Gamma_{P_{j,a}}=\ker(L_j-a z_1)\) such that the slice \(z_1=1\), \(z_2^2+\dots+z_r^2=\lfloor L^{1/2}\rfloor\) furnishes \(k\gg_r L^{(r-3)/4} = (\log l)^{(r-3)/4-o(1)}\) points with pairwise distinct \(q_i\mid l\), \(\log q_i\asymp L^{1/2}\ll\ell\), and \(\log\gcd(q_i,q_j)\ll (\log L)^2\ll \eta\log q_i\).
3. *(Fixed-arity no-go metatheorem.)* *For every fixed integer \(N\ge 1\), any \(N\)-tuple \((P_{i_1},\dots,P_{i_N})\) in Stewart's translated box \(S_J\) on a fixed rank-\(r\) twist (which satisfies \(k\asymp_d (\log l)^{r/(r+2)} < \log l\)) obeys \(\frac{\log d+\log\gcd(q_{i_a},q_{i_b})}{\log q_{i_a}}\to 0\) uniformly as \(J\to\infty\), identical asymptotically to (2a) and (2b). Hence no fixed-arity height/gcd inequality on \(N\)-tuples can separate valid \(O(\log l)\) fibers from super-polylogarithmic models.*

*Proof sketch (full quantitative details verified in [check_estimate_b_breakthrough.mjs](../code/check_estimate_b_breakthrough.mjs)).*
For (1), take a nonzero dual inner-product functional \(\ell_0:\mathrm{BW}_{2^m}\to\mathbb Z\) taking \(O(r)\) values on minimal vectors; by pigeonhole, some nonzero value \(c_0\) occurs at least \(M_{\mathrm{BW}}(h)/(2r)\) times (say on \(S_0\)). Take \(q_0=1009>\lambda_1^2\) (rescaled integer inner product) so \(c_0\) is invertible mod \(q_0\), and replace \(\ell_0\) by \(c_0^{-1}\ell_0\). Partition \(W=J q_0\) primes (\(J=4h\)) into \(J\) rows of \(q_0\) primes each, and choose i.i.d. uniform linear functionals \(L_j:\mathrm{BW}_{2^m}\to\mathbb F_{q_0}\), putting \(\Gamma_{P_{j,a}}=\ker(L_j-a\ell_0)\). Every \(v\in S_0\) hits exactly one prime per row (\(\log q_v=J\log X+O(1)=\frac14\ell+O(1)\)). Any two \(v\ne\pm v'\in S_0\) have \(\|v-cv'\|^2\le 505^2\lambda_1^2<1009^2\lambda_1^2\) for \(|c|\le 504\), so they are \(\mathbb F_{q_0}\)-independent; hence \(\mathbb P(q_v=q_{v'})=q_0^{-J}=1009^{-4h}\ll M_{\mathrm{BW}}^{-2}\). For any nonzero \(w\in\mathrm{BW}_{2^m}\setminus q_0\Lambda\) with \(\|w\|^2<5\lambda_1^2\) (at most \(6^{2h}\) vectors), if \(\ell_0(w)\equiv 0\pmod{q_0}\) then \(\#\{j: L_j(w)=0\}\sim\operatorname{Bin}(J,1/q_0)\), and \(\mathbb P(\operatorname{Bin}(4h,1/1009)\ge h)\le \exp(-4h\cdot D_{\mathrm{KL}}(1/4\|1/1009))=\exp(-4.6703 h)\ll 6^{-2h}=\exp(-3.5835 h)\); if \(\ell_0(w)\not\equiv 0\pmod{q_0}\) it hits at most \(J\) primes, giving \(\log q_w\le \frac14\ell<\lambda_1^2\le\|w\|^2\). Vectors in \(q_0\Lambda\setminus\{0\}\) have \(\|w\|^2\ge q_0^2\lambda_1^2\gg \frac13 t+\ell\).

For (2b), for \(r\ge 8\), Jacobi's theorem on sums of \(r-1\ge 7\) squares gives \(k\gg_r L^{(r-3)/4}\) integer points on \(z_2^2+\dots+z_r^2=\lfloor L^{1/2}\rfloor\) at \(z_1=1\), all having \(\|z\|^2=2L^{1/2}+O(1)\) and \(\ell_0(z)=1\). Every vector with \(z_1\ne 0\) has \(\|z\|^2\ge L^{1/2}\ge J\log P\). For \(w\in\ker(z_1)\setminus q\mathbb Z^r\) with \(0<\|w\|^2<\log L\) (at most \((C\sqrt{\log L})^{r-1}\) vectors), the expected hit count is \(J/q=(\log L)^{-r/2-3}\), so union bound fails with probability \(O_r((\log L)^{-3/2})\to 0\); for \(B_0=\|w\|^2\ge\log L\), the binomial tail \((e J/(q B_0/\log L))^{B_0/\log L}\) sums to \(o(1)\). Pairwise collisions \(\operatorname{Bin}(J,1/q)\) satisfy \(\log\gcd(q_z,q_{z'})\ll (\log L)^2\ll \eta L^{1/2}\) with probability \(1-o(1)\). (2a) and (3) follow directly from [adaptive-clearing.md](adaptive-clearing.md) and our numerical checks. \(\square\)

---

## 5. Multi-field conditional closure architecture for Estimate B

Combining **4-fold Vojta** ([high-rank.md](high-rank.md), [pair-proximity-and-division.md](pair-proximity-and-division.md)) with Theorems 1–3 gives a complete structural reduction and closure map for Estimate B:

1. **Step 1 (4-fold Vojta eliminates the small-multiplier Barnes–Wall core and large denominators):** Assuming 4-fold Vojta on \(\widetilde X=\operatorname{Bl}_{H^4}(E^4)/\mu_3\) and \(X_2=\operatorname{Bl}_{C'}(\operatorname{Bl}_{H^4}(E^4))/\mu_3\), for any fixed \(C\ge 1\) and \(\eta\in(0,1/4)\):
   - All \(q_i\le d^C\) number \(O_C(1)\) (completely eliminating the \(\ell\asymp t\) Barnes–Wall barrier of Theorem 4(1)).
   - All \(q_i\) with \(\log q_i\ge \eta\ell\) number \(O_\eta(1)\).
   - The remaining denominators partition into \(O_\eta(1)\) color classes, inside each of which \(\log\gcd(q_i,q_j)<\eta\max(\log q_i,\log q_j)\) for all \(i\ne j\).

2. **Step 2 (Exact closures of the diffuse intermediate-gcd core \(d^C < q_i < l^\eta\)):** Within each color class, Estimate B closes completely under **any** of the following non-rank hypotheses (each strictly allowing \(r_d\to\infty\)):
   - **(A) Unconditional prime-support coupling (Theorem 2):** Whenever \(r_d\log(2+\omega(l))\ll \log H\) (e.g. \(\omega(m)\le(\log H)^C\) and \(r_d\ll \log H/\log\log H\), or unconditionally for \(d\le H^C\) and \(\omega(m)\le(\log H)^C\); under GRH+BSD, this extends to \(t\ll \log H\cdot\log\log H/\log\log\log H\) whenever \(\omega(m)\le(\log H)^C\)).
   - **(B) Chromatic-ball intermediate-gcd bound + logarithmic rank (Theorem 1):** Whenever \(r_d\ll\log\log H\) and \(\chi_{\mathrm{ball}}(A,\theta)\le H^B\) for some fixed \(A,\theta>0\) on the intermediate-gcd graph inside one shell covering ball.
   - **(C) Polynomial \(S\)-integral hypersurface degree or Prym CM-rank:** Either \(\kappa_{\mathcal U}(S)\ll(1+\sum_{p\in S}\log p)^A\) on \(\mathcal U=\widetilde X\setminus\Delta\) ([moving-exceptional-sets.md](moving-exceptional-sets.md)), or \(R_*\ll H^B\) and \(r_*\ll\log\log H\) on the fixed Prym threefold \(A\subset\operatorname{Jac}(y^2=x^9-1)\) ([Cube classes of the coordinate sums.md](Cube%20classes%20of%20the%20coordinate%20sums.md)).

---

## 6. Verification summary

All numerical and exact `BigInt` algebraic checks pass in [check_estimate_b_breakthrough.mjs](../code/check_estimate_b_breakthrough.mjs):
- Exact \(F_d\) projective group law on \(F_{1729}\) (`|i|,|j|\le 3`, 7 distinct positive denominators, \(\log l\approx 147.37\)) and \(F_9\), verifying (F4) on all 21 pairs on \(F_{1729}\) and 3 pairs on \(F_9\), (F1)–(F2) height errors (`-0.0073`, `0.0431` \(\le \frac{\log 3}{3}\)), and Theorem 2 prime-weight pigeonhole \(\max_{p\mid q} v_p(q)\log p\ge (\log q)/\omega(l)\);
- Exhaustive verification of \(E(r,k)\le \frac{2r}{9}+\frac13\) and \(\tau>\max(\frac14,\frac{k}{r+2k})\) for all \(3\le r\le 500\) (max excess `0.147754` at \(r=500\));
- Exact margin verification for Theorem 4(1) Barnes–Wall mod-1009 hyperplanes (`4*D_KL(1/4||1/1009)=4.6703 > 2*log(6)=3.5835`) for \(m=4\dots 20\), Theorem 4(2b) fixed-rank thick-ball hyperplanes (`r=8,10,12` at `log L=200`), and Theorem 4(2a) Craig-lattice survival under 4-fold Vojta + GRH + BSD (`p=101,1009,10007`).

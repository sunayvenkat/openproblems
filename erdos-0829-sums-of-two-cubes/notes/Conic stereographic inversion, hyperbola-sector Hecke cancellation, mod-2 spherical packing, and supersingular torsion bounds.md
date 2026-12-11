# Conic stereographic inversion, hyperbola-sector Hecke cancellation, mod-2 spherical packing, and supersingular torsion bounds

We establish four unconditional breakthroughs sharpening key exponents and thresholds across [Occupied quadratic characters on square-free cube sums](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md), [Hecke traces of primitive cube pairs](Hecke%20traces%20of%20primitive%20cube%20pairs.md), [Fourth powers in the factors of primitive cube sums](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md), and [Spherical collisions after rational division](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md):

1. **Conic stereographic inversion (`B(X,Y)` from `Y^{11}` to `Y^{2+\sqrt{6}/2+\epsilon} < Y^{3.23}`):** By deriving explicit inverse-stereographic linear identities on the conic \(3uT_1^2-3vT_2^2=(v^3-u^3)Z^2\) from the base point \(P_0=(ua_0+2v^2,va_0+2u^2,3b_0)\) and peeling common prime divisors \((u_0,v_0)\) of \((u,v)\) via scaled coordinates \((x,y)=(v_0 x',u_0 y')\), we replace the \(O(D^8)\) Sylvester resultant and \(O(D^6)\) adjugate bound in [Occupied quadratic characters](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md) by \(G_1 \mid 2c p_3^3 = O(D^3)\) and \(H' \ll D X^{1/6}\) (down from \(H \ll D^7 X^{1/6}\)). Substituting into Salberger's smooth sextic surface bound cuts Theorem 2 unconditionally from \(Y^{11}\) down to \(Y^{2+\sqrt{6}/2+\epsilon}\) (`3.22474487...+\epsilon`, hence \(B(X,Y)\ll Y^{3.23} X^{1/(2\sqrt{6})}\log^4(2XY)\)).
2. **Unitary \(c\)-splitting and hyperbola-sector interchange (`C_4(X)` from `(\log 2X)^7` to `(\log 2X)^5`):** In \((ut_1-vt_2)(ut_1+vt_2)=c^2(v^6-u^6)/3\), coprimality forces every odd prime divisor of \(c\) into exclusively one linear factor to exponent \(2v_p(c)\), reducing \(\tau(c^2)\) splits to \(O(2^{\omega(c)})\). Combining with \(ut_1<cu^3\) confines \(c_1/c_2\) to a narrow interval of ratio \(16u^6/D\). Counting the hyperbola sector \(c_1c_2\le B/u^2\) *inside* \((u,v,b_1,b_2)\) and treating small \(v-u\) uniformly via de la Bretèche–Browning (2006) Theorem 1 on \((u+k)^6-u^6\) eliminates two full powers of \(\log(2X)\), improving Theorem 3 unconditionally to \(C_4(X)\ll X^{1/3}(\log 2X)^5\).
3. **Mod-2 lattice cosets and Kabatiansky–Levenshtein packing on \(E_B\) (`M_C` from `4^{r_C}` to `3.062^{r_C}`):** Partitioning the rank-\(r_C\) free lattice \(\langle P'_s\rangle/\mathrm{tors}\) into its \(2^{r_C}\) cosets modulo \(2\Lambda\) doubles the minimal difference norm inside each coset to \(\hat h(P'_1-P'_2)\ge \frac{1}{4}\log N-2.024\). Combined with \(\hat h(P'_s)=\frac{1}{3}\log N+O(1)\), distinct vectors in the same mod-2 coset have normalized spherical inner product \(\le 5/8+o_N(1)\). Applying the Kabatiansky–Levenshtein spherical code bound per coset improves Theorem 2 of [Fourth powers](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md) unconditionally from \(4^{r_C}=2^{2r_C}\) to \((2e^{K_{\mathrm{sph}}(5/8)}+\epsilon)^{r_C}\) (`2 e^{K_sph(5/8)} = 3.06132982... = 2^{1.614158...}`), giving \(M_C\ll (3.062)^{r_C}\).
4. **Supersingular inert-prime torsion and CM \(\lambda\)-duality (`5s+12u \ge 1` to `35s \ge 1`):** At every inert good prime \(p\equiv 2\bmod 3,\ p\nmid 18d\), \(F_d\) is supersingular (\(\#F_d(\mathbb F_p)=p+1\)) with \(|F_d[2](\mathbb F_p)|=2\) and cyclic \(F_d[9](\mathbb F_p)\) of order \(\gcd(9,p+1)\in\{3,9\}\), forcing \(k_p=2\gcd(9,p+1)\in\{6,18\}\) and unique base letter (\(\sum f_{pj}^2=1\)). Its weight coefficient in (5) of [Spherical collisions](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md) is therefore **54** (\(p\equiv 8\bmod 9\)) or **162** (\(p\equiv 2,5\bmod 9\)). Together with CM \(\lambda\)-duality at split primes in \(J\) (coefficient \(\ge 36\)), criterion (6) sharpens unconditionally from \(5s+12u\ge 1+\epsilon\) (`u=0` threshold `1/5`, `u=s` threshold `1/17`) to **`35s_{\mathrm{split}}+53s_{8(9)}+161s_{2,5(9)}\ge 1+\epsilon`** (`35s >= 1+\epsilon`, threshold `1/35` with zero graph prescription), and the single-field \(M_d\) criterion sharpens from `1/2` to \(2w_{\mathrm{split,non-}M_d}+53w_{\mathrm{inert}}\ge 1+\epsilon\) (`w_inert > 1/53`).

---

## 1. Conic stereographic inversion for simultaneous quadratic characters

Let \(B(X,Y)\) count square-free \(N\le X\) admitting two different unordered pairs of occupied quadratic characters, each with quotient direction \(D\le Y\), in the notation of [Occupied quadratic characters](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md).

**Theorem 1.** *Uniformly for \(X,Y\ge 2\) and every fixed \(\epsilon>0\),*
\[
 B(X,Y)\ \ll_\epsilon\ Y^{2+\frac{\sqrt{6}}{2}+\epsilon}\,X^{\frac{1}{2\sqrt{6}}}\log^4(2XY),
 \qquad 2+\frac{\sqrt{6}}{2}=3.22474487\ldots . \tag{1}
\]
*In particular, with an absolute implied constant,*
\[
 B(X,Y)\ \ll\ Y^{3.23}\,X^{\frac{1}{2\sqrt{6}}}\log^4(2XY),
\]
*so \(B(X,X^{1/100})\ll X^{0.23638}\log^4(2X)\) (down from \(X^{0.314125}\)) and \(B(X,Y)=o(X^{1/3})\) holds up to \(Y=X^{0.04}\) (nearly quadrupling the \(Y\)-range from \(X^{1/86}\)).*

**Proof.** Fix an admissible square-free \(D=uv\le Y\) with \(1\le u<v<4^{1/3}u\), \(\gcd(u,v)=1\), and all primes of \(uv\) congruent to \(1\bmod 3\). Notice that \(u,v\asymp \sqrt{D}\) (specifically \(4^{-1/6}\sqrt{D}<u<\sqrt{D}<v<4^{1/6}\sqrt{D}\)) and \(c:=(v^3-u^3)/3\in\mathbb Z_{>0}\) satisfies \(c\ll D^{3/2}\).

Any simultaneous cube-sum realization \(N=a_1^3+b_1^3=a_2^3+b_2^3\le X\) with \(s_1/s_2=u/v\) yields the primitive integer point
\[
 (\tilde T_1,\tilde T_2,\tilde Z)=(a_1-b_1,\;a_2-b_2,\;\gcd(s_1,s_2))
\]
on the diagonal conic
\[
 Q_C(T_1,T_2,Z):=uT_1^2-vT_2^2-cZ^2=0.
\]
Positivity \(a_i,b_i>0\) and \(s_i=u_i\tilde Z\in (N^{1/3},(4N)^{1/3}]\) imply
\[
 |\tilde T_1|<u\tilde Z\le (4X)^{1/3},\qquad |\tilde T_2|<v\tilde Z\le (4X)^{1/3},\qquad 0<\tilde Z\le \frac{(4X)^{1/3}}{v}<\frac{(4X)^{1/3}}{\sqrt{D}}. \tag{2}
\]

Choose integers \(a_0,b_0\) with \(a_0^2+3b_0^2=4D\); since \(D>1\) is square-free, \(b_0\ne 0\). Set \(P_0=(p_1,p_2,p_3):=(ua_0+2v^2,\;va_0+2u^2,\;3b_0)\). Direct expansion confirms \(Q_C(P_0)=0\):
\[
 3u p_1^2 - 3v p_2^2 = 3(u^3-v^3)a_0^2 + 12uv(v^3-u^3) = (v^3-u^3)(12D-3a_0^2) = (v^3-u^3)(3b_0)^2.
\]
Its coordinates satisfy
\[
 |p_1|\le 2u\sqrt{D}+2v^2\ll D,\qquad |p_2|\le 2v\sqrt{D}+2u^2\ll D,\qquad 1\le |p_3|\le 2\sqrt{3D}\ll D^{1/2}. \tag{3}
\]
At most one projective point on \(C\) equals \([P_0]\), contributing \(O_\epsilon(Y^{1+\epsilon})\) integers \(N\le X\) across all \(D\le Y\).

For every other point \([\tilde T_1:\tilde T_2:\tilde Z]\), stereographic projection from \(P_0\) onto \(W=(x,y,0)\) assigns a unique (up to overall sign) primitive integer pair \((x,y)\in\mathbb Z^2\), \(\gcd(x,y)=1\), proportional to \((p_3\tilde T_1-p_1\tilde Z,\; p_3\tilde T_2-p_2\tilde Z)\), with parametrization
\[
 (T_1(x,y),\; T_2(x,y),\; Z(x,y)) = Q_C(W)P_0 - 2B_C(P_0,W)W,
\]
where \(B_C\) is the symmetric polar bilinear form of \(Q_C\):
\[
 Z(x,y) = p_3(ux^2-vy^2),\quad
 T_1(x,y) = -up_1x^2+2vp_2xy-vp_1y^2,\quad
 T_2(x,y) = up_2x^2-2up_1xy+vp_2y^2.
\]
Write \(G_0:=\gcd(T_1(x,y),T_2(x,y),Z(x,y))\ge 1\), so \((T_1(x,y),T_2(x,y),Z(x,y))=\pm G_0(\tilde T_1,\tilde T_2,\tilde Z)\).

Now introduce the two auxiliary linear forms
\[
 L_1(x,y):=up_1x-vp_2y,\qquad L_2(x,y):=p_2x-p_1y.
\]
Direct expansion gives the four exact bilinear identities:
\[
 \begin{aligned}
 p_3 T_1 - p_1 Z &= -2p_3 L_1(x,y)\,x, &\qquad p_3 T_2 - p_2 Z &= -2p_3 L_1(x,y)\,y, \\
 p_3 T_2 + p_2 Z &= \;\;2u p_3 L_2(x,y)\,x, &\qquad p_3 T_1 + p_1 Z &= \;\;2v p_3 L_2(x,y)\,y.
 \end{aligned} \tag{4}
\]
Because \(\det\begin{pmatrix} up_1 & -vp_2 \\ p_2 & -p_1\end{pmatrix} = vp_2^2-up_1^2 = -cp_3^2\), Cramer's rule expresses \(cp_3^2 x = p_1 L_1 - vp_2 L_2\) and \(cp_3^2 y = p_2 L_1 - up_1 L_2\). Multiplying by \(2up_3 x\) and \(2vp_3 y\) respectively and substituting (4) yields the exact quadratic-inversion identities:
\[
 \begin{aligned}
 2u c p_3^3\,x^2 &= -u p_1(p_3 T_1 - p_1 Z) - v p_2(p_3 T_2 + p_2 Z), \\
 2v c p_3^3\,y^2 &= -v p_2(p_3 T_2 - p_2 Z) - u p_1(p_3 T_1 + p_1 Z).
 \end{aligned} \tag{5}
\]
Since \(\gcd(x,y)=1\) and \(\gcd(u,v)=1\), any prime power dividing \(G_0\) divides both \(2ucp_3^3 x^2\) and \(2vcp_3^3 y^2\). Moreover, \(u,v\) are odd (all their prime factors are \(1\bmod 3\)), \(c=(v^3-u^3)/3\) is coprime to \(uv\), and \(a_0^2+3b_0^2=4uv\) with square-free \(uv\) forbids any odd prime divisor of \(uv\) from dividing \(p_3=3b_0\); hence \(\gcd(uv,2cp_3^3)=1\). Because \(D=uv\) is square-free, any prime \(p\mid u\) dividing \(G_0\) must have \(p\parallel G_0\) and \(p\mid y^2\), so \(p\mid y\); symmetrically any prime \(p\mid v\) dividing \(G_0\) satisfies \(p\parallel G_0\) and \(p\mid x\). Putting \(u_0:=\gcd(G_0,u)=\gcd(G_0,u,y)\) and \(v_0:=\gcd(G_0,v)=\gcd(G_0,v,x)\) therefore yields the exact coprime factorization
\[
 G_0 = u_0 v_0 G_1,\qquad G_1 \mid 2cp_3^3,\qquad x = v_0 x',\qquad y = u_0 y'.
\]
Notice there are at most \(\tau(u)\tau(v)=\tau(D)\ll_\epsilon D^\epsilon\) choices for \((u_0,v_0)\) and at most \(\tau(2cp_3^3)\ll_\epsilon D^\epsilon\) choices for \(G_1\) (since \(2c|p_3|^3\ll D^3\)).

Substitute \((x,y)=(v_0 x', u_0 y')\) into \((T_1,T_2,Z)\): since \(u_0\mid u\) and \(v_0\mid v\), every term in \(Z(v_0 x',u_0 y')\), \(T_1(v_0 x',u_0 y')\), \(T_2(v_0 x',u_0 y')\) is divisible by \(u_0 v_0\). Setting
\[
 Z' := \frac{Z(v_0 x',u_0 y')}{u_0 v_0},\qquad T'_1 := \frac{T_1(v_0 x',u_0 y')}{u_0 v_0},\qquad T'_2 := \frac{T_2(v_0 x',u_0 y')}{u_0 v_0},
\]
we have \((T'_1,T'_2,Z')=\pm G_1(\tilde T_1,\tilde T_2,\tilde Z)\) and the sextic \(F'_{D,u_0,v_0}(x',y'):=2uZ'(u^2Z'^2+3T'_1^2)\) satisfies \(|F'_{D,u_0,v_0}(x',y')|=G'^3 N\) with \(G'\in\{G_1,2G_1\}\). Because \((x,y)\mapsto(v_0 x',u_0 y')\) is an invertible linear map over \(\mathbb Q\), \(F'_{D,u_0,v_0}\) remains separable (having six distinct roots in \(\mathbb P^1_{\overline{\mathbb Q}}\)).

Dividing (5) by \(u_0 v_0 \cdot 2ucp_3^3\) and substituting \(T_i=\pm G_0 \tilde T_i, Z=\pm G_0 \tilde Z\) yields
\[
 \begin{aligned}
 x'^2 &= \frac{u_0}{v_0 u}\cdot \frac{G_1}{2c|p_3|^3}\left|-up_1(p_3\tilde T_1-p_1\tilde Z)-vp_2(p_3\tilde T_2+p_2\tilde Z)\right|, \\
 y'^2 &= \frac{v_0}{u_0 v}\cdot \frac{G_1}{2c|p_3|^3}\left|-vp_2(p_3\tilde T_2-p_2\tilde Z)-up_1(p_3\tilde T_1+p_1\tilde Z)\right|.
 \end{aligned}
\]
Using \(G_1/(2c|p_3|^3)\le 1\), \(u_0/u\le 1\), \(v_0/v\le 1\), \(v_0,u_0\ge 1\), together with (2) and (3):
- \(u|p_1||p_3||\tilde T_1| \ll D^{1/2}\cdot D\cdot D^{1/2}\cdot X^{1/3} = D^2 X^{1/3}\),
- \(v|p_2||p_3||\tilde T_2| \ll D^2 X^{1/3}\),
- \((up_1^2+vp_2^2)|\tilde Z| \ll D^{1/2}\cdot D^2\cdot D^{-1/2} X^{1/3} = D^2 X^{1/3}\).
Hence every realization satisfies
\[
 \max(|x'|,|y'|)^2 \ll D^2 X^{1/3} \qquad\Longrightarrow\qquad H':=\max(|x'|,|y'|) \ll D X^{1/6}. \tag{6}
\]

For each pair of sextic models \((D_1,u_{1,0},v_{1,0},G'_1)\) and \((D_2,u_{2,0},v_{2,0},G'_2)\) with \(D_1,D_2\le Y\), simultaneous realization gives an integral point \([x':y':z':w']\in\mathbb P^3(\mathbb Q)\) on the smooth sextic surface
\[
 G_2'^3 F'_{1}(x',y') = \pm G_1'^3 F'_{2}(z',w')
\]
of projective height at most \(H'\ll Y X^{1/6}\). As proved in [Occupied quadratic characters](Occupied%20quadratic%20characters%20on%20square-free%20cube%20sums.md), the finitely many lines over \(\mathbb Q\) on the surface carry only duplicate witnesses (same ratio and same unordered pair) or at most one projective point. Applying Salberger's Theorem 0.5 uniformly to each smooth sextic surface bounds the points off all lines by \(O(H'^{3/\sqrt{6}}\log^4(2H')+H')\). Summing over the \(O_\epsilon(Y^{1+\epsilon})\) choices of \((D_i,u_{i,0},v_{i,0},G'_i)\) on each side (`O_\epsilon(Y^{2+\epsilon})` surfaces) gives
\[
 B(X,Y) \ll_\epsilon Y^{2+\epsilon}\left((YX^{1/6})^{3/\sqrt{6}}\log^4(2XY)+YX^{1/6}\right) \ll_\epsilon Y^{2+\frac{\sqrt{6}}{2}+\epsilon}X^{\frac{1}{2\sqrt{6}}}\log^4(2XY),
\]
proving (1). Taking \(\epsilon = 3.23 - (2+\sqrt{6}/2) > 0.00525\) makes the implied constant absolute. \(\square\)

---

## 2. Unitary \(c\)-splitting and hyperbola-sector Hecke cancellation

Let \(C_4(X)\) count unordered sets of two distinct primitive positive cube-sum pairs at the same \(N\le X\) having identical good Hecke traces modulo four.

**Theorem 2.** *Uniformly for \(X\ge 2\),*
\[
 C_4(X)\ \ll\ X^{1/3}(\log 2X)^5. \tag{7}
\]

**Proof.** By [Hecke traces](Hecke%20traces%20of%20primitive%20cube%20pairs.md), two distinct primitive pairs \((a_1,b_1),(a_2,b_2)\) at \(N\le X\) have identical good traces modulo four if and only if \(s_2/s_1=(v/u)^2\) for coprime integers \(1\le u<v<2^{1/3}u\) all of whose prime factors are \(1\bmod 3\), with \(s_1=cu^2<s_2=cv^2\le B:=(4X)^{1/3}\). Setting \(t_i=a_i-b_i\in[0,s_i)\) and \(D:=(v^6-u^6)/3\in\mathbb Z_{>0}\) gives
\[
 d_1 d_2 = c^2 D,\qquad d_1:=ut_1-vt_2>0,\qquad d_2:=ut_1+vt_2>0,\qquad d_1+d_2=2ut_1<2cu^3. \tag{8}
\]

**Lemma 2.1 (Unitary \(c\)-splitting).** *Write \(c=2^a c_{\mathrm{odd}}\) with \(2\nmid c_{\mathrm{odd}}\). Then \(\gcd(c_{\mathrm{odd}},d_1,d_2)=1\), so every odd prime power \(p^{2v_p(c)}\) divides exclusively one of \(d_1\) or \(d_2\). At \(p=2\), if \(a\ge 2\) then \(\min(v_2(d_1),v_2(d_2))\le 2\); moreover, \(v_2(D)\ge 3\) always.*

*Proof of Lemma 2.1.* Since all prime factors of \(uv\) are \(1\bmod 3\), both \(u,v\) are odd, so \(8\mid (v^2-u^2)\mid (v^6-u^6)/3=D\), giving \(v_2(D)\ge 3\). Suppose an odd prime \(p\mid c\) divides both \(d_1\) and \(d_2\). Then \(p\mid (d_1+d_2)=2ut_1\) and \(p\mid (d_2-d_1)=2vt_2\). Since \(s_1=cu^2=a_1+b_1\), \(t_1=a_1-b_1\), and \(\gcd(a_1,b_1)=1\), we have \(\gcd(s_1,t_1)\mid 2\), so \(p\nmid t_1\) and \(p\nmid t_2\). Thus \(p\mid u\) and \(p\mid v\), contradicting \(\gcd(u,v)=1\). Finally, if \(a=v_2(c)\ge 2\), then \(4\mid s_1=a_1+b_1\), so \(a_1,b_1\) are odd with \(a_1\equiv -b_1\pmod 4\), forcing \(t_1=a_1-b_1\equiv 2a_1\equiv 2\pmod 4\). Since \(u\) is odd, \(v_2(d_1+d_2)=v_2(2ut_1)=2\), whence \(\min(v_2(d_1),v_2(d_2))\le 2\). \(\square\)

By Lemma 2.1, factor \(c=c_1c_2\) (\(c_1,c_2\ge 1\)) and \(D=b_1 b_2\) (\(b_1,b_2\ge 1\)) so that
\[
 d_1 = \eta b_1 c_1^2,\qquad d_2 = \eta^{-1} b_2 c_2^2,\qquad \eta\in\bigl\{\tfrac{1}{4},\tfrac{1}{2},1,2,4\bigr\}
\]
(explicitly: if \(a=0\), set \(\eta=1\); if \(a=1\), use \(v_2(D)\ge 3\) to place \(2^1\) into \(c_1\) if \(v_2(d_1)\ge 2\) and into \(c_2\) if \(v_2(d_1)\le 1\) with \(\eta=1\); if \(a\ge 2\), place \(2^a\) in \(c_i\) and \(2^{v_2(D)}\) in \(b_i\) on whichever side has larger 2-adic valuation, leaving \(\eta=2^{\pm \min(v_2(d_1),v_2(d_2))}\in\{1/4,1/2,1,2,4\}\)). Once \((u,v,b_1,b_2,\eta,c_1,c_2)\) are fixed, \(d_1,d_2,c\) are determined, hence \(t_1=(d_1+d_2)/(2u)\), \(t_2=(d_2-d_1)/(2v)\), and \(N=cu^2(c^2u^4+3t_1^2)/4\) are uniquely recovered.

Condition (8) and \(s_1\le B\) require:
\[
 c_1 c_2 \le R:=\frac{B}{u^2},\qquad L_1:=\frac{b_2}{8u^3} < \frac{c_1}{c_2} < \frac{8u^3}{b_1}=:L_2. \tag{9}
\]
Fix \((u,v,b_1,b_2,\eta)\). Every \(c_2\) satisfying (9) lies in \(1\le c_2\le \min(R,\; T_1)\), where \(T_0:=\sqrt{R/L_2}\) and \(T_1:=\sqrt{R/L_1}\). Observe that
\[
 \frac{T_1}{T_0} = \sqrt{\frac{L_2}{L_1}} = \sqrt{\frac{64u^6}{D}}.
\]
For each integer \(c_2\in[1,\min(R,T_1)]\), the number of integers \(c_1\in(L_1c_2,L_2c_2)\cap[1,R/c_2]\) is at most \(\min(L_2 c_2,R/c_2)-L_1 c_2+1\). Summing over \(c_2\) splits into two parts:
1. *Main hyperbola-sector term:* For \(1\le c_2\le T_0\) (empty if \(T_0<1\)), \(\sum_{1\le c_2\le T_0} L_2 c_2 \le L_2 T_0(T_0+1)/2\le R\). For \(\max(1,\lceil T_0\rceil)\le c_2\le T_1\) (empty if \(T_1<1\)),
   \[
    \sum_{\max(1,\lceil T_0\rceil)\le c_2\le T_1}\frac{R}{c_2}
    \ \le\ R\left(1+\log\frac{T_1}{\max(1,T_0)}\right)
    \ \le\ R\left(1+\frac{1}{2}\log\frac{64u^6}{D}\right).
   \]
2. *Boundary `+1` term:* There are at most \(\min(R,T_1)\le \min(B/u^2,\; \sqrt{8Bu})\) values of \(c_2\) (using \(b_2\ge 1\)).

Notice that \(\frac{64u^6}{D} = \frac{192u^6}{v^6-u^6} \ll \frac{u}{v-u}\) for \(1\le u<v<2^{1/3}u\). Sum over dyadic blocks \(U\le u < v\le \min(2U,2^{1/3}u)\), \(U=2^m\le \sqrt{B}\), and over the at most \(5\tau(v^6-u^6)\) choices of \((b_1,b_2,\eta)\):
- For the `+1` boundary term on \(u\le B^{1/5}\), summing \(\sqrt{8Bu}\cdot \tau(v^6-u^6)\) over dyadic \(U\le B^{1/5}\) gives
  \[
   \ll \sum_{U\le B^{1/5}} \sqrt{BU}\cdot U^2(\log 2U)^4 \ll B^{1/2}(B^{1/5})^{5/2}(\log 2B)^4 = B(\log 2B)^4.
  \]
- For the `+1` boundary term on \(B^{1/5}<U\le \sqrt{B}\), using \(\min(B/u^2,\sqrt{8Bu})\le B/u^2\) and \(\sum_{U\le u<v\le 2U}\tau(v^6-u^6)\ll U^2(\log 2U)^4\) (de la Bretèche–Browning 2006, Theorem 1) gives
  \[
   \ll \sum_{\text{dyadic } U\le \sqrt{B}} \frac{B}{U^2}\cdot U^2(\log 2U)^4 \ll B(\log 2B)^5.
  \]
- For the main hyperbola-sector term, put \(k:=v-u\in [1,U]\). Partition \(k\) dyadically into \(K_j = U/2^j\). For \(k\le U^{0.2}\), the trivial bound \(\log(48u/k)\le \log(48U)\) times \(\sum_{u\le 2U, k\le U^{0.2}}\tau((u+k)^6-u^6)\) (`<= U^{1.2} (\log 2U)^O(1)` by de la Bretèche–Browning Theorem 1) contributes \(o(U^2)\). For each \(K=U/2^j > U^{0.2}\), apply de la Bretèche–Browning (2006, Theorem 1) directly to the **fixed** primitive binary form \(F(u,k):=(u+k)^6-u^6 = kG(u,k)\) on the rectangle \(1\le u\le 2U,\; 1\le k\le K\) (`d_1=0, d_2=1`, \(G(1,0)=6\ne 0, G(0,1)=1\ne 0\), \(\mathrm{disc}(G)\ne 0\), \(\|F\|=O(1)\)), choosing \(\delta=1/10\):
  \[
   \sum_{\substack{1\le u\le 2U\\ 1\le k\le K}} \tau((u+k)^6-u^6)
   \ \ll\ U K \prod_{p\le K}\left(1+\frac{\varrho_G^*(p)+1}{p}\right) + U^{1.1}
   \ \ll\ U K (\log 2U)^4 + U^{1.1},
  \]
  since \(\varrho_G^*(p)=\gcd(6,p-1)-1\in\{5,1\}\) (`average 3`) for \(p>6\). Multiplying by \(1+\log(48U/K)\asymp 1+j\) and summing \(\sum_{j\ge 0}(1+j)2^{-j}=4\) gives
  \[
   \sum_{\substack{U\le u<v\le 2U\\ v<2^{1/3}u}} \tau(v^6-u^6)\left(1+\frac{1}{2}\log\frac{64u^6}{D}\right)
   \ \ll\ U^2(\log 2U)^4.
  \]
Multiplying by \(B/U^2\) and summing over the \(O(\log 2B)\) dyadic scales \(U\le \sqrt{B}\) gives \(C_4(X)\ll B(\log 2B)^5\ll X^{1/3}(\log 2X)^5\). \(\square\)

---

## 3. Mod-2 lattice cosets and Kabatiansky–Levenshtein packing on \(E_B\)

Let \(M_C\) and \(r_C\) be as in Theorem 2 of [Fourth powers](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md): for a fourth-power-free class \(C\) at fixed \(N\), \(M_C\) counts primitive pairs in class \(C\) and \(r_C=\operatorname{rank}\langle P'_s\rangle\) on \(E_B:y^2=x^3+Bx\). Recall the Kabatiansky–Levenshtein spherical code exponent for cosine \(s\in(0,1)\):
\[
 A_s:=\frac{1-\sqrt{1-s^2}}{2\sqrt{1-s^2}},\qquad
 K_{\mathrm{sph}}(s):=(1+A_s)\log(1+A_s)-A_s\log A_s.
\]

**Theorem 3.** *Uniformly in \(C\) and \(N\), for every \(\epsilon>0\),*
\[
 M_C\ \ll_\epsilon\ \bigl(2e^{K_{\mathrm{sph}}(5/8)}+\epsilon\bigr)^{r_C},
 \qquad 2e^{K_{\mathrm{sph}}(5/8)} = 3.0613298221\ldots = 2^{1.61415848\ldots}. \tag{10}
\]
*In particular, with an absolute implied constant,*
\[
 M_C\ \ll\ (3.062)^{r_C} < 2^{1.615\, r_C} \qquad (\text{improving } M_C\ll 4^{r_C}).
\]

**Proof.** Let \(\Lambda:=\langle P'_s : s\text{ at }N\rangle/E_B(\mathbb Q)_{\mathrm{tors}}\cong\mathbb Z^{r_C}\), embedded in \(V=\Lambda\otimes_{\mathbb Z}\mathbb R\cong \mathbb R^{r_C}\) with Euclidean norm \(\|v\|:=\sqrt{\hat h(v)}\). Because \(|E_B(\mathbb Q)_{\mathrm{tors}}|\mid 4\) and distinct sums \(s\) map to distinct free-lattice vectors, \(M_C\) points give \(M_C\) distinct vectors \(v_i\in\Lambda\) satisfying:
- \(\|v_i\|^2 = \hat h(P'_s) = \frac{1}{3}\log N + O(1)\) by [Fourth powers](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md) eq. (2), and
- \(\|w\|^2 = \hat h(w) \ge \frac{1}{16}\log N - 0.506\) for every nonzero \(w\in\Lambda\) by [Fourth powers](Fourth%20powers%20in%20the%20factors%20of%20primitive%20cube%20sums.md) eq. (1).

If \(r_C=0\), \(M_C\le 1\). For \(r_C\ge 1\), partition the vectors \(v_i\) into the \(2^{r_C}\) cosets of \(\Lambda/2\Lambda\). Two distinct vectors \(v_1,v_2\) in the same mod-2 coset satisfy \(v_1-v_2=2w\) for some nonzero \(w\in\Lambda\), whence
\[
 \|v_1-v_2\|^2 = 4\|w\|^2 \ge \frac{1}{4}\log N - 2.024.
\]
Normalizing \(u_i:=v_i/\|v_i\|\in S^{r_C-1}\), their pairwise inner product satisfies
\[
 \langle u_1,u_2\rangle
 = \frac{\|v_1\|^2+\|v_2\|^2-\|v_1-v_2\|^2}{2\|v_1\|\|v_2\|}
 \le \frac{\frac{2}{3}\log N + O(1) - \left(\frac{1}{4}\log N - 2.024\right)}{\frac{2}{3}\log N - O(1)}
 = \frac{5}{8} + O\!\left(\frac{1}{\log(2N)}\right).
\]
Fix \(\epsilon>0\). Choose \(\delta>0\) sufficiently small by continuity of \(K_{\mathrm{sph}}\) so that \(e^{K_{\mathrm{sph}}(5/8+\delta)} < e^{K_{\mathrm{sph}}(5/8)} + \epsilon/4\), and choose \(N_0(\delta)\) so that the error \(O(1/\log(2N))\le \delta\) whenever \(N>N_0(\delta)\) (smaller \(N\) satisfy \(M_C\le P(N)\le N_0(\delta)^{1/3}=O_\epsilon(1)\)). For \(r_C\ge R_0(\epsilon)\), the Kabatiansky–Levenshtein spherical packing bound bounds the number of unit vectors in \(S^{r_C-1}\) of pairwise cosine \(\le 5/8+\delta\) by \(\exp\bigl((K_{\mathrm{sph}}(5/8+\delta)+o_{r_C}(1))r_C\bigr) \le \bigl(e^{K_{\mathrm{sph}}(5/8)}+\epsilon/2\bigr)^{r_C}\). For \(1\le r_C<R_0(\epsilon)\), any bounded-dimension spherical code of angle \(\ge\arccos(5/8+\delta)\) has size \(O_\epsilon(1)\). Multiplying by \(2^{r_C}\) cosets proves (10). Taking \(\epsilon = 3.062 - 2e^{K_{\mathrm{sph}}(5/8)} > 0.00067\) makes the constant absolute. \(\square\)

---

## 4. Supersingular inert-prime torsion and sharp level-18 collisions

In [Spherical collisions](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md), let \(N=dq^3>2\) with \(d\) cube-free, fix \(n=18\), and consider positive pairs in a single rational coset of \(18F_d(\mathbb Q)\) on any cell surviving the graph and residue rows. Recall criterion (5): pairs in the cell-coset are \(O_\epsilon(1)\) whenever
\[
 3\sum_{p\mid N} w_p \frac{18^2}{k_p}\sum_j f_{pj}^2 \ \ge\ 2+\epsilon,
 \qquad k_p = \begin{cases}
 |F_d[18](\mathbb F_p)|,& p\nmid 18d,\\
 \gcd(3,18)=3,& p\mid d,\ p\nmid 18,\\
 18^2,& p\mid 18.
 \end{cases}
\]

**Theorem 4.** *(a) Let \(p\equiv 2\bmod 3,\ p\nmid 18d\) be any good inert prime. Then \(F_d/\mathbb F_p\) is supersingular with \(\#F_d(\mathbb F_p)=p+1\), \(|F_d[2](\mathbb F_p)|=2\), and \(F_d[9](\mathbb F_p)\) cyclic of order \(\gcd(9,p+1)\in\{3,9\}\). Hence \(k_p = 2\gcd(9,p+1)\in\{6,18\}\), \(\sum_j f_{pj}^2=1\), and the local coefficient in (5) is*
\[
 \frac{3\cdot 18^2}{k_p}\sum_j f_{pj}^2\ =\ \frac{486}{\gcd(9,p+1)}\ =\ \begin{cases} 162,& p\equiv 2,5\bmod 9,\\ 54,& p\equiv 8\bmod 9. \end{cases} \tag{11}
\]
*(b) Consequently, for the exact set \(J\) of good primes \(p\mid N,\ p\nmid 18d\) where neither \(F_d[2]\) nor \(F_d[9]\) is fully rational over \(\mathbb F_p\), let \(s_{\mathrm{split}}\) be the weight of split primes in \(J\), and \(s_{8(9)}, s_{2,5(9)}\) the weights of inert primes \(p\equiv 8\bmod 9\) and \(p\equiv 2,5\bmod 9\) (all inert good primes automatically belong to \(J\)). With \(s=s_{\mathrm{split}}+s_{8(9)}+s_{2,5(9)}\), condition (5) follows unconditionally without any graph prescription (`u = 0`) from*
\[
 35s_{\mathrm{split}}+53s_{8(9)}+161s_{2,5(9)}\ \ge\ 1+\epsilon
 \qquad (\text{in particular } 35s \ge 1+\epsilon), \tag{12}
\]
*improving criterion (6) (`5s + 12u >= 1 + \epsilon`) by a factor of 7 at `u = 0` (`1/5 -> 1/35`) and more than 2 at `u = s` (`1/17 -> 1/35`).*
*(c) On the single-field criterion \(M_d=\mathbb Q([18]^{-1}\Phi)\), writing \(w_{\mathrm{split,non-}M_d}\) for split good primes not completely split in \(M_d\) and \(w_{\mathrm{inert}}\) for inert good primes, \(O_\epsilon(1)\) pairs per rational level-18 coset hold unconditionally under*
\[
 2w_{\mathrm{split,non-}M_d}+53w_{\mathrm{inert}}\ \ge\ 1+\epsilon \tag{13}
\]
*(so inert primes alone of weight \(\ge (1+\epsilon)/53\) suffice, vs weight `1/2` previously), with \(O(1+\log N)\) pairs at exact equality.*

**Proof.** Fix an inert good prime \(p\equiv 2\bmod 3,\ p\nmid 18d\). On the Weierstrass model \(y^2=x^3-432d^2\) of \(F_d\) over \(\mathbb F_p\), the cubing map \(x\mapsto x^3\) is a bijection on \(\mathbb F_p\) because \(\gcd(3,p-1)=1\). Hence for every \(y\in\mathbb F_p\) there is a unique \(x\in\mathbb F_p\) with \(x^3=y^2+432d^2\); including the point at infinity gives \(\#F_d(\mathbb F_p)=p+1\), so \(F_d\) is supersingular.

For 2-torsion, \(y=0\) gives \(x^3=432d^2\), which has a unique root in \(\mathbb F_p\), so \(|F_d[2](\mathbb F_p)|=2\). For 3-power torsion, the primitive cube roots of unity \(\mu_3\) do not lie in \(\mathbb F_p\) since \(p\equiv 2\bmod 3\). Nondegeneracy and Galois equivariance of the Weil pairing \(e_3:F_d[3]\times F_d[3]\to\mu_3\) prevent \(F_d[3]\) from being contained in \(F_d(\mathbb F_p)\). Thus \(F_d[3](\mathbb F_p)\) has order at most \(3\); since \(3\mid p+1=\#F_d(\mathbb F_p)\), \(F_d[3](\mathbb F_p)\cong\mathbb Z/3\mathbb Z\). Any finite abelian 3-group whose 3-torsion is cyclic is itself cyclic, so the 3-Sylow subgroup of \(F_d(\mathbb F_p)\) is cyclic of order \(3^{v_3(p+1)}\). Its 9-torsion subgroup \(F_d[9](\mathbb F_p)\) therefore has order \(\gcd(9,p+1)\in\{3,9\}\). By CRT, \(k_p=|F_d[18](\mathbb F_p)|=2\gcd(9,p+1)\in\{6,18\}\). Since \(p\equiv 2\bmod 3\), \(-1\) is the unique cube root of \(-1\) in \(\mathbb F_p\), so \(\sum_j f_{pj}^2=1\) unconditionally. Substituting into \(3\cdot 18^2/k_p\) proves (11).

For (b), every inert good prime \(p\equiv 2\bmod 3\) has neither \(F_d[2]\) nor \(F_d[9]\) rational over \(\mathbb F_p\), so all such primes lie in \(J\). At any split good prime \(p\equiv 1\bmod 3\) in \(J\), CM by \(\mathbb Z[\omega]\) already shows in [Spherical collisions](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md) that \(|F_d[2](\mathbb F_p)|=1\) (factor \(4\)), \(|F_d[9](\mathbb F_p)|\le 27\) (factor \(3\)), and the CM coset distinguishes all three infinity flexes so \(\sum_j f_{pj}^2=1\) (factor \(3\)), yielding local coefficient \(\ge 36\). At all remaining primes dividing \(N\), the local coefficient is at least \(1\). Since \(\sum_{p\mid N} w_p=1\), subtracting \(1\) from each coefficient turns \(3\sum w_p(18^2/k_p)\sum f_{pj}^2\ge 2+\epsilon\) into (12).

For (c), any good prime failing to split completely in \(M_d\) either is inert (coefficient \(\ge 54\)) or is split with incomplete \(M_d\)-splitting (coefficient \(\ge 3\), as proved in [Spherical collisions](../research_notes/Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md) lines 106–108). Subtracting \(1\) yields (13), and the endpoint argument with recorded bounded primes at \(p\in\{2,3\}\) or small \(N\) gives \(O(1+\log N)\) at equality. \(\square\)

---

## Verification summary

All algebraic identities, conic divisibilities, numerical spherical-packing and surface-height constants, and finite-field supersingular torsion structures are verified unconditionally in [the standalone verifier](../code/check_conic_hecke_mod2_supersingular.mjs).

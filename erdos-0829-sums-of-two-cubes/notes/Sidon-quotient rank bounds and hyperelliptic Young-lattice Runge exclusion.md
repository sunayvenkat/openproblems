# Sidon-quotient rank bounds and hyperelliptic Young-lattice Runge exclusion

*Companion formal extension to [Parity, additive energy and primitive sums of two cubes](parity%20cubes%20and%20primitive%20sums.md), [Runge exclusion for clustered prime powers](Runge%20exclusion%20for%20clustered%20prime%20powers.md), and [Joint inert-split weights, extended Runge exclusion, and affine-hyperplane rank bounds](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md), verified with exact arithmetic in [check_breakthroughs.mjs](../code/check_breakthroughs.mjs).*

Two major structural gaps remained in the local and Runge bounds for primitive cube sums \(a^3+b^3=N=dq^3>2\):
1. Away from the parity/ternary congruences \(2\mid N\) or \(N\equiv\pm 2\pmod 9\), the best unconditional rank bound in the codebase remained \(P_d(q)\le 2^{s-1}\) (exponent \(1.000\,s\) in \(s=\operatorname{rank}\Gamma\)).
2. In the Runge exclusion theory for clustered prime powers \(N=M\prod_{v=1}^{3k}(t+c_v)^e\), colliding supports \(I\neq J\) at the same cofactor divisor \(b\mid M\) were ruled out unconditionally only for \(k\le 3\) (at most \(9\) clustered factors), leaving an exponential witness-graph factor \(A(u',6,k)\le 2^{3k-2}\) for all \(k\ge 4\).

We break both bottlenecks unconditionally using tools from additive combinatorics on \(\mathbb F_2^s\), hyperelliptic function fields, and Stanley's hard-Lefschetz Sperner theorem on Young's lattice:
- **Universal \(2^{3s/4}\) rank breakthrough:** For **every** \(N=dq^3>2\) and **every** rank \(s\ge 1\), \(P_d(q)\le \frac{3}{2}\,2^{3s/4}\) (more sharply, \(M(M-1)\le 2M_s(2^s-1)\) with \(M_s=\lfloor(1+\sqrt{4\cdot 2^s-7})/2\rfloor\)), improving \(2^{s-1}\) for all \(s\ge 7\) (`53 < 64`) and saving \(0.25\,s\) in the binary exponent universally. Under \(2\mid N\) or \(N\equiv\pm 2\pmod 9\), the same method improves even the recursive affine-hyperplane sequence \(c_s\) from \(s=9\) (`90 < 92`) onward.
- **Hyperelliptic & Young-lattice Runge exclusion:** Passing to the hyperelliptic curve \(Z^2=-(1-\delta)G(X)\) forces \(\deg G\ge 2(e-3)k+4\) (so genus \(g\ge 1\) whenever \(e\ge 3\), as in \(N=dq^3\)). Combined with real-root majorization exclusion and parity-core partitioning, every colliding family \(\mathcal F_b\) embeds as an antichain in Young's lattice \(L(k',k-1)\), cutting the exponential collision ceiling from \(6.75^k\) down to \(W(k,k-1)\le\binom{2k-1}{k}<\frac12\cdot 4^k/\sqrt{\pi k}\) for all \(k\ge 1\), and yielding exact unconditional bounds through \(k=6\) (`18` clustered prime powers): \(P(N)\le 2\cdot 2^{\omega(M)}\) (`k=4`), \(3\cdot 2^{\omega(M)}\) (`k=5`), and \(6\cdot 2^{\omega(M)}\) (`k=6`).

---

## 1. Universal \(2^{3s/4}\) rank bounds via Sidon quotients and Gowers \(U^3\) norms

Retain the setup of [Secants](secants.md#distinct-primitive-representations-modulo-doubling) and [Parity cubes](parity%20cubes%20and%20primitive%20sums.md): for \(N=dq^3>2\) (\(d>0\) cube-free), let \(A\subset F_d(\mathbb Q)\) consist of one orientation \((a/q,b/q)\) with \(a>b>0\) for each of the \(M=P_d(q)\) unordered primitive positive representations \(a^3+b^3=N\), let \(\Gamma=\langle A\rangle\subset G_q\subset F_d(\mathbb Q)\) have rank \(s\ge 1\), and let \(C\subset \Gamma/2\Gamma\) be the image of \(A\).

By [Secants](secants.md#distinct-primitive-representations-modulo-doubling), for \(N=dq^3>2\) the subgroup \(G_q\) (and hence \(\Gamma\)) is torsion-free (`\Gamma\cong\mathbb Z^s`, so \(\Gamma/2\Gamma\cong \mathbb F_2^s\) has order exactly \(2^s\)), and \(A\) maps injectively into \((\Gamma/2\Gamma)\setminus\{0\}\), so \(|C|=M\) and \(0\notin C\). Furthermore, [Parity cubes](parity%20cubes%20and%20primitive%20sums.md) proves that every \(3\)-dimensional affine subspace \(A_3\subset\mathbb F_2^s\) satisfies \(|C\cap A_3|\le 6\), and that the additive energy \(E(C)=\#\{(x_1,x_2,x_3,x_4)\in C^4:x_1+x_2=x_3+x_4\}\) satisfies \(E(C)\le 7^{1/3}M^{8/3}\) and
\[
Q_3(C):=\sum_{x,h_1,h_2,h_3\in\mathbb F_2^s}\prod_{\omega\in\{0,1\}^3} 1_C(x+\omega\cdot h) = 7E(C)-14M^2+8M.
\]

**Theorem 1 (Universal \(2^{3s/4}\) rank bound).**
For every \(N=dq^3>2\) admitting \(M=P_d(q)\ge 1\) unordered primitive positive representations and \(\operatorname{rank}\Gamma=s\ge 1\), put
\[
M_s:=\left\lfloor\frac{1+\sqrt{4\cdot 2^s-7}}{2}\right\rfloor.
\]
1. *(Sidon-quotient bound for all \(N>2\))* Every nonzero difference \(h\in\mathbb F_2^s\setminus\{0\}\) has \(r_{C+C}(h):=|C\cap(C+h)|=2m_h\le 2M_s\). Consequently,
   \[
   M(M-1)\le 2M_s\,(|C+C|-1)\le 2M_s\,(2^s-1),
   \]
   which implies
   \[
   P_d(q)<\sqrt{2}\,2^{3s/4}+2^{s/4-3/2}+\frac{1}{2}\le \frac{3}{2}\,2^{3s/4}\qquad (\forall s\ge 1).
   \]
   In particular, \(P_d(q)<2^{s-1}\) unconditionally for all \(s\ge 7\) (`53 < 64` at \(s=7\), `90 < 128` at \(s=8\), `256 < 512` at \(s=10\)). For \(s\le7\) the [explicit table](parity%20cubes%20and%20primitive%20sums.md#how-many-signatures-can-lie-in-a-small-binary-subspace) \(1,2,4,6,10,18,34\) is smaller, so this bound first improves a recorded explicit bound at \(s=8\). Since \(C\) contains no dependent triple ([Parity cubes](parity%20cubes%20and%20primitive%20sums.md#why-seven-vertices-are-impossible)), \(C\) is sum-free for every \(N>2\), and \(2^s-1\) strengthens to \(2^s-1-M\).
2. *(Gowers \(U^3\) proof)* Monotonicity of Gowers uniformity norms gives \(\|1_C\|_{U^2}^8\le \|1_C\|_{U^3}^8=Q_3(C)/2^{4s}\), forcing \(E(C)<7\cdot 2^{2s}\) and, via \(E(C)\ge M^4/2^s\), the independent bound \(P_d(q)<7^{1/4}2^{3s/4}\).
3. *(Affine-hyperplane sharpening for \(2\mid N\) or \(N\equiv\pm 2\pmod 9\))* When \(2\mid N\) or \(N\equiv\pm 2\pmod 9\) and \(s\ge 2\), \(C\) lies in an affine hyperplane \(e_1+H\) (`H\cong\mathbb F_2^{s-1}`). Then \(r_{C+C}(h)\le 2M_{s-1}\) for all \(h\in H\setminus\{0\}\), giving
   \[
   M(M-1)\le 2M_{s-1}\,(2^{s-1}-1),\qquad P_d(q)\le \sqrt{2}\,2^{3(s-1)/4}+2^{(s-1)/4-3/2}+\frac{1}{2}\approx 0.8409\,2^{3s/4},
   \]
   which beats even the recursive affine-hyperplane sequence \(c_s\) of [Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#3-affine-hyperplane-binary-bounds-for-2mid-n-and-nequivpm-2bmod-9) for all \(s\ge 9\) (`90 < 92` at \(s=9\), `153 < 173` at \(s=10\)).

*Proof.*
**(1)** Fix \(h\in\mathbb F_2^s\setminus\{0\}\) and set \(C_h:=C\cap(C+h)\). Because \(x\mapsto x+h\) is a fixed-point-free involution on \(C_h\), \(|C_h|=r_{C+C}(h)=2m_h\) is even, partitioning \(C_h\) into \(m_h\) pairs \(\{x_i,x_i+h\}\) (`1\le i\le m_h`). Let \(\bar x_i\in\mathbb F_2^s/\langle h\rangle\cong \mathbb F_2^{s-1}\) denote the quotient classes; they are pairwise distinct.

Suppose \(\bar x_i+\bar x_j=\bar x_k+\bar x_\ell\) for unordered pairs \(\{i,j\}\neq \{k,\ell\}\) with \(i<j\) and \(k<\ell\). If \(i=k\), then \(\bar x_j=\bar x_\ell\) gives \(j=\ell\), contradiction. Hence \(i,j,k,\ell\) are four distinct indices, so the eight elements
\[
x_i,\;x_i+h,\;x_j,\;x_j+h,\;x_k,\;x_k+h,\;x_\ell,\;x_\ell+h\in C
\]
are pairwise distinct. Moreover, \(\bar x_i+\bar x_j+\bar x_k+\bar x_\ell=0\) means \(x_\ell\in\{x_i+x_j+x_k,\; x_i+x_j+x_k+h\}\), so all eight elements lie in the single \(3\)-dimensional affine subspace \(A_3:=x_i+\langle h,\,x_i+x_j,\,x_i+x_k\rangle\), contradicting \(|C\cap A_3|\le 6\).

Therefore \(\{\bar x_1,\ldots,\bar x_{m_h}\}\) is a **Sidon set** (`B_2`-set) in \(\mathbb F_2^s/\langle h\rangle\): all \(\binom{m_h}{2}\) pairwise sums \(\bar x_i+\bar x_j\) (`i<j`) are distinct nonzero elements of \(\mathbb F_2^{s-1}\). Thus
\[
\frac{m_h(m_h-1)}{2}\le 2^{s-1}-1 \implies m_h^2-m_h\le 2^s-2 \implies m_h\le M_s.
\]
Summing \(r_{C+C}(h)=2m_h\) over all nonzero \(h\in (C+C)\setminus\{0\}\) (remembering \(0\in C+C\) always, and noting \(|(C+C)\setminus\{0\}|\le 2^s-1-M\) if \(C\) is sum-free) yields
\[
M(M-1)=\sum_{h\in(C+C)\setminus\{0\}} r_{C+C}(h)\le 2M_s(|C+C|-1)\le 2M_s(2^s-1).
\]
Since \(2M_s\le 1+\sqrt{4\cdot 2^s-7}<1+2\cdot 2^{s/2}\), we have
\[
\Big(M-\frac{1}{2}\Big)^2 = M(M-1)+\frac{1}{4} < (2\cdot 2^{s/2}+1)(2^s-1)+\frac{1}{4} < 2\cdot 2^{3s/2}+2^s.
\]
Using \(\sqrt{a+b}<\sqrt{a}+b/(2\sqrt{a})\) gives \(M<\sqrt{2}\,2^{3s/4}+2^{s/4-3/2}+\frac{1}{2}\). Direct evaluation gives `2, 4, 7, 11, 19, 32` for \(s=1,\ldots,6\) (all \(\le \frac{3}{2}2^{3s/4}\)), while for \(s\ge 7\) one checks \(\sqrt{2}+2^{-s/2-3/2}+\frac{1}{2}2^{-3s/4}<\frac{3}{2}\).

**(2)** Since \(\|1_C\|_{U^2}^4 = E(C)/2^{3s}\) and \(\|1_C\|_{U^3}^8 = Q_3(C)/2^{4s}\), Cauchy–Schwarz monotonicity \(\|1_C\|_{U^2}\le \|1_C\|_{U^3}\) gives
\[
\frac{E(C)^2}{2^{6s}}\le \frac{7E(C)-14M^2+8M}{2^{4s}} < \frac{7E(C)}{2^{4s}}\implies E(C)<7\cdot 2^{2s}.
\]
Combined with Cauchy–Schwarz on \(r_{C+C}(h)\), \(M^4/2^s\le M^4/|C+C|\le E(C)<7\cdot 2^{2s}\), giving \(M<7^{1/4}2^{3s/4}\).

**(3)** When \(2\mid N\) or \(N\equiv\pm 2\pmod 9\), [Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#3-affine-hyperplane-binary-bounds-for-2mid-n-and-nequivpm-2bmod-9) places \(C\) inside an affine hyperplane \(e_1+H\) with \(\dim H=s-1\). Hence \((C+C)\setminus\{0\}\subset H\setminus\{0\}\) has size at most \(2^{s-1}-1\), and every pair sum \(\bar x_i+\bar x_j\) (`i<j`) lies in \((H\setminus\{0\})/\langle h\rangle\) of size \(2^{s-2}-1\), replacing \(M_s\) by \(M_{s-1}\) and \(2^s-1\) by \(2^{s-1}-1\). \(\square\)

**Proposition 2 (Binary \(0.500\,s\) optimality barrier for purely binary \(|C\cap A_3|\le 6\) constraints).**
For every \(s\ge 2\), there exists a sum-free subset \(C\subset\mathbb F_2^s\setminus\{0\}\) satisfying \(|C\cap A_3|\le 6\) for every affine \(3\)-space \(A_3\subset\mathbb F_2^s\) with
\[
|C| > 0.82\cdot 2^{s/2}
\]
(and at \(s=1\), a singleton has \(|C|=1>\frac{1}{\sqrt 2}2^{1/2}\)). Consequently, no purely \(\mathbb F_2^s\)-combinatorial argument resting solely on sum-freeness and \(|C\cap A_3|\le 6\) can lower the exponent below \(s/2\).

*Proof.* For \(2\le s\le 7\), explicit sum-free \(|C\cap A_3|\le 6\) subsets in the affine hyperplane \(\{x_1=1\}\) achieve sizes \(2,4,6,10,16,28\), all strictly exceeding \(0.82\cdot 2^{s/2}\) (`1.64, 2.32, 3.28, 4.64, 6.56, 9.28`; see the rank table and bent-quadric constructions in [Parity cubes](parity%20cubes%20and%20primitive%20sums.md#how-many-signatures-can-lie-in-a-small-binary-subspace) and [Theorem 6 of Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#3-affine-hyperplane-binary-bounds-for-2mid-n-and-nequivpm-2bmod-9)). For \(s\ge 8\), sample \(C_0\subset\mathbb F_2^s\setminus\{0\}\) by keeping each nonzero vector independently with probability \(p=2^{-s/2}\). The number of \(3\)-flats in \(\mathbb F_2^s\) is
\[
N_3=\frac{2^{s-3}(2^s-1)(2^s-2)(2^s-4)}{7\cdot 6\cdot 4} < \frac{2^{4s}}{1344},
\]
each containing \(8\) subsets of size \(7\), so the number of \(7\)-element subsets contained in an \(A_3\) is less than \(2^{4s}/168\). Meanwhile the number of unordered sum triples \(\{x,y,x+y\}\subset \mathbb F_2^s\setminus\{0\}\) (`x\neq y`) is \(\frac{1}{6}(2^s-1)(2^s-2)<2^{2s}/6\). Deleting one element from each \(7\)-subset in an \(A_3\) lying in \(C_0\) and one element from each triangle \(\{x,y,x+y\}\subset C_0\) leaves a sum-free \(C\subset\mathbb F_2^s\setminus\{0\}\) with \(|C\cap A_3|\le 6\) and expected size
\[
\mathbb E[|C|] \ge p(2^s-1) - \frac{2^{4s}}{168}p^7 - \frac{2^{2s}}{6}p^3 = \left(1-\frac{1}{168}-\frac{1}{6}\right)2^{s/2} - 2^{-s/2} > 0.82\,2^{s/2}
\]
for all \(s\ge 8\) (`13.175 > 13.120` at \(s=8\)). \(\square\)

---

## 2. Hyperelliptic differential degree, Young-lattice antichains, and Runge bounds through \(k=6\)

Retain the clustered Runge setup of [Theorem 4 of Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#2-unconditional-runge-uniqueness-for-k123-clustered-prime-powers): let \(k\ge 1\), let \(e\ge 1\) be odd, and assume
\[
N=M\prod_{v=1}^{3k}(t+c_v)^e,\qquad 0\le c_1<c_2<\cdots<c_{3k}\le B,\qquad B\ge 1,
\]
where the \(t+c_v\) are distinct integers coprime to \(3M\) whose underlying prime bases are distinct (equivalently, each \((t+c_v)^e\) is a complete prime-power factor of \(N\)), \(M\neq 2\), and \(t>(2000ekB(M^2+4M)^4)^{4ek}\). Write \(P(N)\) for the number of unordered primitive positive representations of \(N\) (equal to \(P_d(q)\) when \(N=dq^3\)). For a fixed divisor \(b\mid M\) with \(b^3<4M\) (and \(v_3(b)=v_3(M)-1\) if \(3\mid M\)), let \(\mathcal F_b\) be the set of all \(k\)-element subsets \(I\subset\{1,\ldots,3k\}\) occurring as supports \(s=bS_I(t)^e\) of primitive positive representations of \(N\).

Put \(A=4M/b>D=b^2\), \(\delta=D/A\in(0,1)\), \(S_I(X)=\prod_{v\in I}(X+c_v)\), \(R_I(X)=\prod_{v\notin I}(X+c_v)\), and
\[
W_I(X):=\frac{V_I(X)}{A}=R_I(X)^e-\delta S_I(X)^{2e}.
\]
Whenever \(|\mathcal F_b|\ge 2\), every \(I\in\mathcal F_b\) shares the same monic square-free polynomial \(G(X)\in\mathbb Q[X]\):
\[
W_I(X)=(1-\delta)G(X)H_I(X)^2\qquad (H_I\in\mathbb Q[X]\text{ monic}).
\]

**Theorem 3 (Hyperelliptic differential law, majorization exclusion, and Young-lattice antichain bound).**
Assume \(|\mathcal F_b|\ge 2\) with shared monic square-free factor \(G(X)\). Then:
1. *(Hyperelliptic abelian-differential bound)* Set \(d_G=\deg G\). Over \(\mathbb C\), the projective hyperelliptic curve \(\mathcal H: Z^2 = -(1-\delta)G(X)\) has even \(d_G=2g+2\ge 2\), and for every \(I\in\mathcal F_b\) the rational function \(\Phi_I:=(\sqrt{\delta}S_I^e+H_I Z)/(\sqrt{\delta}S_I^e-H_I Z)\in\mathbb C(\mathcal H)^\times\) has divisor \(e\sum_{v\in I^c}(P_v^{\epsilon_I(v)}-P_v^{-\epsilon_I(v)})\) and logarithmic differential
   \[
   \frac{d\Phi_I}{\Phi_I} = \sqrt{\delta}(1-\delta)\frac{S_I(X)^{e-1}M_I(X)}{R_I(X)}\,\frac{dX}{Z},
   \]
   where \(M_I(X):=\big(2e G S_I' H_I - 2 G S_I H_I' - G' S_I H_I\big)/R_I(X)^{e-1}\in\mathbb Q[X]\) is a nonzero polynomial of degree at most \((3-e)k+\frac{d_G}{2}-2\). Consequently,
   \[
   \deg G \ge 2(e-3)k + 4.
   \]
   In particular, for \(N=dq^3\) (`e=3`), \(\deg G\ge 4\) (`g\ge 1`) holds unconditionally for all \(k\ge 1\).
2. *(Majorization exclusion and sign-change law)* For any distinct \(I,J\in\mathcal F_b\), write \(I\setminus J=\{a_1<\cdots<a_r\}\) and \(J\setminus I=\{b_1<\cdots<b_r\}\) (`r\ge 3`), \(P_1=\prod_{a\in I\setminus J}(X+c_a)\), \(P_2=\prod_{b\in J\setminus I}(X+c_b)\). Neither \(a_i\le b_i\) (`\forall i`) nor \(b_i\le a_i\) (`\forall i`) can hold; in particular, \(I\) and \(J\) are incomparable in coordinate-wise Gale order. Furthermore, ordering \(I\triangle J=\{v_1<\cdots<v_{2r}\}\), the exact sign sequence \(\sigma(v_m):=\operatorname{sgn}\big(P_2(-c_{v_m})-P_1(-c_{v_m})\big)\) given by
   \[
   \sigma(v)=\begin{cases} (-1)^{\#\{b\in J\setminus I:\,b<v\}}, & v\in I\setminus J,\\ (-1)^{1+\#\{a\in I\setminus J:\,a<v\}}, & v\in J\setminus I \end{cases}
   \]
   exhibits at most \(r-3\) sign changes along \(v_1,\ldots,v_{2r}\).
3. *(Parity-core invariant and Young-lattice Sperner bound)* For \(I\in\mathcal F_b\), define its boundary pair \((b_1,b_{3k}):=(1_{1\in I},1_{3k\in I})\) and parity-even core
   \[
   S(I):=\big\{v\in I\setminus\{1,3k\} : \#\{u\in I^c:u<v\}\equiv 0\pmod 2\big\}.
   \]
   All \(I\in\mathcal F_b\) share the **same** \((b_1,b_{3k},S)\). Writing \(k'=k-|S|-b_1-b_{3k}\), the family \(\mathcal F_b\) maps injectively into the Young lattice \(L(k',k-1)\) of partitions in a \(k'\times (k-1)\) rectangle (`0\le t_1\le\cdots\le t_{k'}\le k-1`) as an **antichain**. By Stanley's Sperner theorem on \(L(k,k-1)\),
   \[
   |\mathcal F_b| \le W(k',k-1) \le W(k,k-1) \le \binom{2k-1}{k} < \frac{4^k}{\sqrt{\pi k}},
   \]
   where \(W(k',k-1)\) is the middle-rank coefficient of the \(q\)-binomial \(\binom{k'+k-1}{k'}_q\). Hence \(P(N)\le W(k,k-1)\,2^{\omega(M)}\) unconditionally for all \(k\ge 1\) without any witness-graph assumption.

*Proof.*
**(1)** Since \(\deg W_I = 2ek\) and \(W_I=(1-\delta)GH_I^2\), \(d_G\) is even, say \(d_G=2g+2\ge 2\), and \(\deg H_I = ek - d_G/2\). In \(\mathbb C[X,Z]/(Z^2+(1-\delta)G)\),
\[
\alpha_I\overline{\alpha_I} := (\sqrt{\delta}S_I^e + H_I Z)(\sqrt{\delta}S_I^e - H_I Z) = \delta S_I^{2e} + (1-\delta)G H_I^2 = R_I(X)^e.
\]
Since \(\gcd(R_I,S_I)=1\), no prime of \(\mathcal O_{\mathcal H}\) divides both \(\alpha_I\) and \(\overline{\alpha_I}\). At each \(-c_v\) (`v\in I^c`), \(W_I(-c_v)=-\delta S_I(-c_v)^{2e}\neq 0\) and \(H_I(-c_v)\neq 0\), so \(Z^2=-(1-\delta)G(-c_v)\neq 0\) splits \(-c_v\) into two unramified points \(P_v^+,P_v^-\in\mathcal H\), while near \(X=\infty\) the leading coefficient \(-(1-\delta)\neq 0\) splits \(\infty\) into \(\infty_\pm\) where \(\Phi_I(\infty_\pm)=e^{\pm 2i\phi_0}\) (`\cos\phi_0=\sqrt{\delta}`). Thus \(\operatorname{div}(\Phi_I)=e\sum_{v\in I^c}(P_v^{\epsilon_I(v)}-P_v^{-\epsilon_I(v)})\).

Differentiating \(\Phi_I=\alpha_I/\overline{\alpha_I}\) with respect to \(X\) (using \(Z'=-\frac{1-\delta}{2Z}G'=\frac{G'Z}{2G}\) and \(\frac{Z}{G}=-\frac{1-\delta}{Z}\)) gives
\[
\frac{\Phi_I'}{\Phi_I} = \frac{2(H_I'\alpha_{I,0}Z + H_I\alpha_{I,0}Z' - \alpha_{I,0}'H_I Z)}{R_I^e} = \sqrt{\delta}(1-\delta)\frac{S_I^{e-1}\big(2eGS_I'H_I-2GS_I H_I'-G'S_I H_I\big)}{R_I^e Z},
\]
where \(\alpha_{I,0}=\sqrt{\delta}S_I^e\). Because \(d\Phi_I/\Phi_I\) has only simple poles at \(P_v^\pm\) (`v\in I^c`) and is holomorphic at all zeros of \(Z\) (where \(dX/Z\) is holomorphic), \(R_I(X)^{e-1}\) divides \(P_I(X):=2e G S_I' H_I - 2 G S_I H_I' - G' S_I H_I\). In \(P_I(X)\), each term has nominal degree \(d_G+(k-1)+(ek-d_G/2)=(e+1)k+d_G/2-1\), and the leading coefficient is \(2ek - 2(ek-d_G/2) - d_G = 0\). Hence \(\deg P_I\le (e+1)k+d_G/2-2\), so \(M_I=P_I/R_I^{e-1}\) satisfies
\[
\deg M_I \le (e+1)k+\frac{d_G}{2}-2 - 2(e-1)k = (3-e)k+\frac{d_G}{2}-2.
\]
Since \(\Phi_I\) is non-constant (`\operatorname{div}(\Phi_I)\neq 0`), \(M_I\not\equiv 0\), forcing \((3-e)k+d_G/2-2\ge 0\), i.e. \(d_G\ge 2(e-3)k+4\).

**(2)** By Theorem 4(3) of [Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#2-unconditional-runge-uniqueness-for-k123-clustered-prime-powers), \(G\) has at least two distinct real roots \(\alpha_-<-c_{\max I^c}\) and \(\alpha_+>-c_{\min I^c}\), and every real root \(x_0\) of \(G\) solves \(P_1(x_0)=P_2(x_0)\). By the parity condition (2) there, \(p_I(v_1)\) is odd, so \(\min I^c < v_1 = \min(I\triangle J)\); symmetrically, since \(|I^c|=2k\) is even while \(p_I(v_{2r})\) (if \(v_{2r}\in I\setminus J\)) or \(p_J(v_{2r})\) (if \(v_{2r}\in J\setminus I\)) is odd, \(\max I^c = \max J^c > v_{2r}\). Hence \(\alpha_+ > -c_{\min I^c} > -c_{v_1}\) and \(\alpha_- < -c_{\max I^c} < -c_{v_{2r}}\). If \(a_i\le b_i\) for all \(1\le i\le r\) (necessarily strict as \(a_i\neq b_i\)), then for every \(x\ge -c_{a_1}\) each factor satisfies \(0\le x+c_{a_i}<x+c_{b_i}\), forcing \(P_1(x)<P_2(x)\) for all \(x\ge -c_{a_1}\ge -c_{v_1}\), contradicting \(P_1(\alpha_+)=P_2(\alpha_+)\). By symmetry, \(b_i\le a_i\) (`\forall i`) is impossible. Moreover, if \(I\le J\) in coordinate-wise Gale order, then for every threshold \(x\), \(|(I\setminus J)\cap[1,x]|=|I\cap[1,x]|-|(I\cap J)\cap[1,x]|\ge |(J\setminus I)\cap[1,x]|\), giving \(a_i\le b_i\) (`\forall i`), contradiction.

For \(v\in I\setminus J\), \(P_1(-c_v)=0\) and \(P_2(-c_v)=\prod_{b\in J\setminus I}(c_b-c_v)\) has sign \((-1)^{\#\{b\in J\setminus I:b<v\}}\); for \(v\in J\setminus I\), \(P_2(-c_v)=0\) and \(-P_1(-c_v)=-\prod_{a\in I\setminus J}(c_a-c_v)\) has sign \((-1)^{1+\#\{a\in I\setminus J:a<v\}}\). Since \(-c_{v_{2r}}<\cdots<-c_{v_1}\) all lie strictly inside \((\alpha_-,\alpha_+)\), each sign change of \(\sigma(v)\) forces a real root of \(P_2-P_1\) in \((-c_{v_{2r}},-c_{v_1})\). Together with \(\alpha_-,\alpha_+\) this produces at least \(\mathrm{sc}(I,J)+2\) distinct real roots of the nonzero polynomial \(P_2-P_1\) of degree at most \(r-1\), yielding \(\mathrm{sc}(I,J)\le r-3\).

**(3)** For any \(I,J\in\mathcal F_b\), Theorem 4(2) of [Joint inert-split weights](Joint%20inert-split%20weights%2C%20extended%20Runge%20exclusion%2C%20and%20affine-hyperplane%20rank%20bounds.md#2-unconditional-runge-uniqueness-for-k123-clustered-prime-powers) states \(1,3k\notin I\triangle J\), \(p_I(v)\equiv 1\pmod 2\) for \(v\in I\setminus J\), and \(p_I(v)\equiv p_J(v)\pmod 2\) for \(v\in I\cap J\) (where \(p_I(v)=\#\{u\in I^c:u<v\}\)). Hence any \(v\in S(I)\) cannot lie in \(I\setminus J\), so \(v\in I\cap J\) with \(p_J(v)\equiv p_I(v)\equiv 0\pmod 2\), i.e. \(v\in S(J)\); by symmetry \(S(I)=S(J)=:S\).

Fix \((b_1,b_{3k},S)\), put \(k'=k-|S|-b_1-b_{3k}\), and set \(U=\{1,\ldots,3k\}\setminus((\{1,3k\}\cap I)\cup S)=\{w_1<\cdots<w_{2k+k'}\}\). If \(k'=0\), \(|\mathcal F_b|\le 1\). If \(k'\ge 1\), write \(I':=I\setminus(\{1,3k\}\cup S)=\{w_{j_1}<\cdots<w_{j_{k'}}\}\), and let \(n_0,\ldots,n_{k'}\) count the elements of \(I^c\) in \(U\) before \(w_{j_1}\), between consecutive \(w_{j_m}\), and after \(w_{j_{k'}}\). Because every \(w_{j_m}\notin S\) has \(p_I(w_{j_m})\) odd while \(S\subset I\) contributes nothing to \(I^c\), \(n_0\) is odd (`2q_0+1`), each interior \(n_m\) (`1\le m\le k'-1`) is even (`2q_m`), and since \(\sum_{m=0}^{k'}n_m=|I^c|=2k\) is even, \(n_{k'}\) is also odd (`2q_{k'}+1`). Thus \(q_0+\cdots+q_{k'}=k-1\), and \(j_m=2t_m+m+1\) where \(t_m=\sum_{a=0}^{m-1}q_a\) obeys \(0\le t_1\le\cdots\le t_{k'}\le k-1\), defining an injection \(\mathcal F_b\hookrightarrow L(k',k-1)\). If \(t(I)\le t(J)\) in \(L(k',k-1)\), then \(j_m(I)\le j_m(J)\) and \(w_{j_m(I)}\le w_{j_m(J)}\) for all \(m\), forcing \(I\le J\) in Gale order (as \(I\setminus I'=J\setminus J'\)), contradicting (2). Hence \(\mathcal F_b\) is an antichain in \(L(k',k-1)\). Prepending \(k-k'\) zeros embeds \(L(k',k-1)\) order-isomorphically into \(L(k,k-1)\), so any antichain in \(L(k',k-1)\) yields an antichain in \(L(k,k-1)\) of the same size; by Stanley's Sperner theorem (hard Lefschetz on Grassmannians), its size is at most the middle-rank width \(W(k,k-1)\le |L(k,k-1)|=\binom{2k-1}{k}<\frac{1}{2}\frac{4^k}{\sqrt{\pi k}}\). \(\square\)

**Theorem 4 (Unconditional witness-free Runge bounds for \(k=4,5,6\)).**
Under the hypotheses of Theorem 3 (`M\neq 2`, odd \(e\ge 1`, `t>(2000ekB(M^2+4M)^4)^{4ek}`), without any difference-prime witness-graph assumption:
- For **`k=4`** (`12` clustered prime powers): only `11` pairs out of `\binom{495}{2}=122{,}265` pass parity, `r\ge 3`, majorization exclusion, and `sc(I,J)\le r-3`; those `11` edges form a forest (triangle-free, max clique `2`). Hence
  \[
  P(N)\le 2\cdot 2^{\omega(M)}\qquad (k=4).
  \]
- For **`k=5`** (`15` clustered prime powers): only `711` pairs out of `\binom{3003}{2}=4{,}507{,}503` survive, with maximum clique `3`. Hence
  \[
  P(N)\le 3\cdot 2^{\omega(M)}\qquad (k=5).
  \]
- For **`k=6`** (`18` clustered prime powers): only `25{,}796` pairs out of `\binom{18564}{2}=172{,}301{,}766` survive, with maximum clique `6`. Hence
  \[
  P(N)\le 6\cdot 2^{\omega(M)}\qquad (k=6).
  \]

*Proof.* By [Runge exclusion](Runge%20exclusion%20for%20clustered%20prime%20powers.md#a-short-separator-with-an-unclustered-cofactor), there are at most \(2^{\omega(M)}\) admissible cofactor divisors \(b\mid M\), and for each \(b\) the surviving colliding supports \(\mathcal F_b\) form a clique in the compatibility graph defined by Theorem 3(2)–(3). Exact exhaustive clique search over all parity-core buckets `(b_1,b_{3k},S)` gives maximum clique sizes `1` (`k=3`, `0` edges), `2` (`k=4`, `11` edges across `200` buckets: using `1`-based indices `{1,\ldots,12}`, bucket `1,0|\emptyset` has one isolated edge `\{1,3,8,9\}\text{–}\{1,5,6,11\}`, bucket `0,1|\emptyset` has one isolated edge `\{2,7,8,12\}\text{–}\{4,5,10,12\}`, and bucket `0,0|\emptyset` has nine edges forming two isolated edges and a tree with seven edges on eight vertices, in which `\{2,7,8,9\}` and `\{4,5,6,11\}` have degree \(3\) and `\{2,3,8,9\}`, `\{4,5,10,11\}` have degree \(2\); the whole graph is a forest, hence triangle-free. *Correction, December 1, 2026: an earlier version called every component a star with only two vertices of degree \(\ge2\). The verifier asserted only the two degree-3 centers, so it did not catch this. The clique bound is unaffected.*), `3` (`k=5`, `711` edges across `889` buckets), and `6` (`k=6`, `25{,}796` edges across `4{,}007` buckets); all counts and cliques are independently verified in [check_breakthroughs.mjs](../code/check_breakthroughs.mjs). \(\square\)

---

## 3. Verification scope and remaining bottlenecks

All theoretical identities and combinatorial enumerations above are verified computationally in [check_breakthroughs.mjs](../code/check_breakthroughs.mjs) (exact `BigInt` polynomial algebra for \(M_I/R_I^{e-1}\), exact integer table of \(M_s\) and \(2^{3s/4}\) vs \(c_s\) and \(2^{s-1}\), exact clique enumerations and `k=4` star structure for `k=3,4,5,6`, and explicit `BigInt` clustered prime-power Runge parameters through `k=6`).

What remains open for Box A (`P_d(q)\ll (\log(2dq^3))^A`):
- For `k\ge 4`, continuous optimization of `W_I=(1-\delta)GH_I^2` and `W_J=(1-\delta)GH_J^2` over ordered tuples `c_1<\cdots<c_{3k}`, `\delta\in(0,1)` finds zero non-collapsed solutions at `k=4,5`, suggesting `|\mathcal F_b|=1` may hold for all \(k\ge 1\), though proving a polynomial-in-\(k\) or \(O(1)\) bound on `|\mathcal F_b|` for **all** \(k\ge 7\) remains open (`W(k,k-1)` still grows like \(4^k/k^2\)).
- Bridging the universal rank bound from \(2^{3s/4}\) (`0.750\,s`) to \((\log N)^A\) remains open unless height-regulator or `F_d(\mathbb Q)`-specific input beyond `|C\cap A_3|\le 6` breaks the `0.500\,s` binary alteration barrier of Proposition 2.

**Comparison with the height bound (added December 1, 2026).** Height input of exactly this kind is already in the notes, and it beats \(2^{3s/4}\) for large \(s\). [Kissing numbers and a moment uniform in the multiplier](secants.md#kissing-numbers-and-a-moment-uniform-in-the-multiplier) shows that two distinct primitive points of the same denominator in one short real arc make an angle of at least \(60^\circ\) in the canonical-height space. That argument uses only the points themselves, and they span \(\Gamma\otimes\mathbb R\), which has dimension \(s\). Hence
\[
 P_d(q)\le C_0\,K(s)\le 2^{(0.401+o(1))s},
\]
where \(C_0\) is the absolute number of arcs and \(K(s)\) is the kissing number in dimension \(s\), bounded by Kabatiansky–Levenshtein. So the \(0.500\,s\) barrier of Proposition 2 binds only purely binary arguments. Theorem 1 keeps its value for explicit small ranks, where it has no unspecified constant. Adding the local roots gives [\(P_d(q)\ll_\epsilon\exp((0.0619+\epsilon)s+(0.1897+\epsilon)h)\)](height-root-spherical-code.md), with \(s\) in place of \(r_d\) by the same remark. In this bound the split-prime term, not the rank, blocks Box A for smooth square-free \(N\).

*Self-contained proof of the \(60^\circ\) step when \(q=1\).* Let \(N\) be cube-free, \(\gamma=N^{1/3}\), \(H=\log N\). Send a rational point \((u/W,v/W)\) of \(F_N\), with \(\gcd(u,v,W)=1\), to \(R=[u:v:W\gamma]\) on the fixed curve \(F_1\) over \(K=\mathbb Q(\gamma)\). Let \(h\) be the absolute logarithmic height for the hyperplane divisor \(3(O)\), so \(|h-3\widehat h|\le 3C\) on \(F_1(\overline{\mathbb Q})\) with \(C\) absolute.

- *Finite places.* If \(p\mid W\), then \(p\) divides at most one of \(u,v\), so the local maximum is \(1\). If \(p\nmid W\) and \(p\mid u,v\), then \(p^3\mid NW^3\), so \(p^3\mid N\), which is excluded. All local maxima are \(1\).
- *Infinite places.* \(K\) has one real and one complex place, and \(|W\gamma|=WN^{1/3}\) at both. So \(h(R)\ge H/3+\log W\ge H/3\) for every \(R\ne O\).
- *A primitive pair.* For \(P=[a:b:\gamma]\) with \(0<a,b<\gamma\) coprime, the same computation gives \(h(P)=H/3\) exactly.
- *Short arcs.* Cut the real circle \(F_1(\mathbb R)\) into an absolute number of arcs so small that \(P,Q\) in one arc puts \(R=P-Q\) where \(W\gamma/\max(|u|,|v|)\le e^{-18C}\) at the real place. Then \(h(R)\ge H/3+6C\), so \(\widehat h(P-Q)\ge H/9+C\ge\max(\widehat h(P),\widehat h(Q))\).

The last inequality is \(|P-Q|^2\ge\max(|P|^2,|Q|^2)\) in the height norm, which forces an angle of at least \(60^\circ\). Each arc therefore holds at most \(K(s)\) points.

# Cross-disciplinary breakthroughs on primitive representations \(P_d(q)\)

*Rigorous multi-discipline advances on Estimate A (\(P_d(q) \ll (\log(2dq^3))^A\)) verified computationally in [check_primitive_representations_breakthroughs.mjs](../code/check_primitive_representations_breakthroughs.mjs).*

Let \(d \ge 1\) be cube-free, \(q \ge 1\), and \(N = dq^3 > 2\). Write
\[
P_d(q) \;:=\; \#\bigl\{(a,b)\in\mathbb Z_{>0}^2 : a \le b,\; \gcd(a,b,q) = 1,\; a^3+b^3 = dq^3\bigr\}.
\]
Since \(d\) is cube-free, any prime \(p \mid \gcd(a,b)\) satisfies \(p^3 \mid dq^3\) and hence \(p \mid q\), contradicting \(\gcd(a,b,q)=1\); thus \(\gcd(a,b)=1\) automatically, and \(a < b\) because \(N > 2\). Let \(S = \{p \mid N : p \equiv 1 \pmod 3\}\) (`h = |S|`), let \(C_0 = \prod_{p \mid N,\, p\not\equiv 1(3)} p^{v_p(N)}\), and write \(L_q := 1 + \frac{\log q}{\log(2d)}\) and \(L_{q,+} := 1 + \frac{\log q_+}{\log(2d)}\) (where \(q_+\) is the split-prime part of \(q\)).

As audited in [Estimate A barriers, exact chord heights, and the hard-core reduction](./Estimate%20A%20barriers%2C%20exact%20chord%20heights%2C%20and%20the%20hard-core%20reduction.md), full Estimate A remains open overall and on the balanced square-free all-split \(q=1\) hard core (\(h \gg \log\log N\), \(p \le N^{0.42265}\), \(r_d \approx 2h\)), where `Barnes–Wall` lattice codes and `Gilbert–Varshamov` spherical–ternary–binary–Sidon packings obstruct every pure invariant on \(\mathcal X_h = S^{2h-1} \times \mathcal T_h' \times \mathbb F_2^{2h}\) above \(\exp(0.122822\,h)\). Breaking past \(\mathcal X_h\) therefore requires importing exact invariants from outside \(\mathcal X_h\): **9th-order Kummer class-field cohomology**, the **Diophantine Bombieri–Pila determinant** and **Rankin spherical geometry**, **modular Frey curves & 2-adic Hecke traces**, **Hilbert reciprocity & spectral \(\mathbb F_2\)-Laplacian graph theory on \(\mathbb Q(\omega)\)**, **elliptic additive combinatorics (PFR–BSG / Gowers \(U^3\))**, and **Shannon ternary information theory**.

---

## 1. Algebraic Number Theory, Bombieri–Pila Determinants, and Rankin Projection

Following [Ninth-order ideal classes and primitive sums of two cubes](./Ninth-order%20ideal%20classes%20and%20primitive%20sums%20of%20two%20cubes.md) and [ternary projections for primitive cube pairs](./ternary%20projections%20for%20primitive%20cube%20pairs.md), every primitive representation \((a,b)\) assigns to each prime \(p \in S\) a ternary branch digit \(c_p \in \{0,1,2\}\) according to whether \(p^{v_p(N)}\) divides \(a+b\) (`c_p = 0`) or one of the two Eisenstein/Kummer cube-root branches \(a + \omega_p b\) or \(a + \omega_p^2 b\). By the 9th-order Kummer cohomology of \(K_d = \mathbb Q(d^{1/3})\), the dual-isogeny image \(f(P) \in \mathbb Q(\omega)^\times/\mathbb Q(\omega)^{\times 3}\) lies in a subspace of \(\mathbb F_3\)-dimension
\[
D_0 \;\le\; \min\bigl\{e(d),\, \rho_9(K_d) + 4 + w_d - h_d\bigr\} + \kappa,
\]
such that **within each of the at most \(3^{D_0}\) cosets**, every split prime \(p \in \mathcal I(N) \cup \mathcal N_d(q) \cup \mathcal P_d(q)\) has its ternary digit \(c_p \in \{0,1,2\}\) **uniquely locked** across all solutions in that coset. Define the locked logarithmic weight
\[
\theta_{\mathrm{lock}} \;:=\; \frac{1}{\log N} \sum_{p \in \mathcal I(N)\cup \mathcal N_d(q)\cup \mathcal P_d(q)} v_p(N)\log p \;\in\; [0,1].
\]

### Theorem 1 (Locked-Weight Bombieri–Pila Collapse, Rankin \(\frac{2}{3}\)-Threshold, and Joint Coset Reduction)

1. **(Unconditional Bombieri–Pila Locked-Weight Collapse)** For any \(\eta > 0\), let \(h_{\mathrm{rem}}(\eta) \le |\mathcal B_d(q)|\) denote the minimum number of primes in \(\mathcal B_d(q)\) whose normalized weights \(\frac{v_p(N)\log p}{\log N}\) sum to at least \(\max\bigl(0,\, \frac{1}{2}+\eta - \theta_{\mathrm{lock}}\bigr)\), and set \(b := \lfloor \frac{1}{2\eta}\rfloor + 1\). There exists an effective constant \(C_\eta > 0\) such that unconditionally in **every** Mordell–Weil rank \(r_d\),
   \[
   P_d(q) \;\le\; C_\eta \, 3^{D_0 + h_{\mathrm{rem}}(\eta)} \qquad \Bigl(\le 3b \cdot 3^{D_0 + h_{\mathrm{rem}}(\eta)} \le \Bigl(\frac{3}{2\eta}+3\Bigr)3^{D_0 + h_{\mathrm{rem}}(\eta)} \text{ for } N \ge (3b)^{9b/2}\Bigr).
   \]
   In particular, whenever \(\theta_{\mathrm{lock}} \ge \frac{1}{2} + \eta\), we have \(h_{\mathrm{rem}}(\eta) = 0\) and
   \[
   P_d(q) \;\ll_\eta\; 3^{D_0},
   \]
   independently of \(r_d\), \(h\), and arbitrarily many uncaptured \(\mathcal B_d(q)\)-primes.
2. **(Rankin \(\frac{2}{3}\)-Threshold & Joint Spherical–Ternary Coset Bound)** Inside each \(\mathbb F_3^{D_0}\)-coset, every distinct pair \(P \neq Q\) satisfies the normalized Mordell–Weil inner product bound
   \[
   y_{PQ} \;\le\; 1 - \frac{3}{2}\theta_{\mathrm{lock}} + O\!\left(\frac{1}{H_0}\right),
   \]
   yielding \(P_d(q) \le C_\eta 3^{D_0}\) (`\le (1 + 1/\eta) 3^{D_0}` for large \(N\)) at \(\theta_{\mathrm{lock}} \ge \frac{2}{3} + \eta\) purely by Rankin's spherical packing bound, and globally for every \(\epsilon > 0\):
   \[
   P_d(q) \;\le\; C_\epsilon \, 3^{D_0} \exp\!\bigl((A+\epsilon) s + (B+\epsilon) h_{\mathrm{free}}\bigr),
   \]
   where \(h_{\mathrm{free}} = w_d + |\mathcal B_d(q)|\), \(s \le \min\bigl(r_d,\, 2 + \rho_3(K_d) - \max(0, h_d - \rho_9(K_d))\bigr)\) is the effective spanned rank inside a coset, and \(A = 0.060695\dots\), \(B = 0.191026\dots\) satisfy \(2A + B = 0.31241728\dots\) as in [ternary projections for primitive cube pairs](./ternary%20projections%20for%20primitive%20cube%20pairs.md).

*Proof.*
**(1)** Partition the \(P_d(q)\) primitive pairs into the at most \(3^{D_0}\) \(\mathbb F_3^{D_0}\)-cosets, and subdivide each coset across all ternary branch assignments on the \(h_{\mathrm{rem}}(\eta)\) chosen primes in \(\mathcal B_d(q)\), giving at most \(3^{D_0 + h_{\mathrm{rem}}(\eta)}\) cells. Fix one cell \(\mathcal F\). If \(\sum_{p \in S} \frac{v_p(N)\log p}{\log N} < \frac{1}{2} + \eta\), then \(h_{\mathrm{rem}}(\eta) = |\mathcal B_d(q)|\), so \(\mathcal F\) fixes \(c_p\) for every split prime \(p \in S\); since every prime \(r \mid C_0\) with \(r \equiv 2 \pmod 3\) divides \(a+b\) to full valuation \(v_r(N)\) and \(9 \mid N\) admits at most three classes modulo \(3^{v_3(N)}\), \(a/b\) is fixed modulo \(N/\gcd(N,3)\), leaving \(|\mathcal F| \le 3^{\mathbf 1_{9\mid N}} \le 3\).

Otherwise, let \(L \subset S\) be the union of \(\mathcal I(N)\cup \mathcal N_d(q)\cup \mathcal P_d(q)\) and those \(h_{\mathrm{rem}}(\eta)\) primes, so \(\sum_{p \in L} \frac{v_p(N)\log p}{\log N} \ge \frac{1}{2}+\eta\). Suppose \(|\mathcal F| > 3b\) with \(N \ge (3b)^{9b/2}\). For any \(3b\) distinct pairs \((a_r, b_r) \in \mathcal F\) (\(1 \le r \le 3b\)), work in the \(3b\)-dimensional coordinate space \(\mathbb Q[x,y]_{\le b}/(x^3+y^3-N)\) with standard basis \(\{x^i y^j : 0 \le i \le 2,\, i+j \le b\}\), whose degree sum is
\[
\sum_{\substack{0 \le i \le 2\\ i+j \le b}} (i+j) \;=\; 0\cdot 1 + 1\cdot 2 + \sum_{d=2}^b 3d \;=\; \frac{3}{2}b(b+1) - 1.
\]
Since \(0 < a_r < b_r < N^{1/3}\), Hadamard's inequality on the \(3b \times 3b\) interpolation determinant \(\Delta = \det(a_r^i b_r^j)\) yields
\[
|\Delta| \;\le\; (3b)^{3b/2} N^{\frac{b(b+1)}{2} - \frac{1}{3}}.
\]
Now fix any \(p \in L\). Since \(p \equiv 1 \pmod 3\), \(p \neq 3\), so the branch relation \(a_r \equiv \lambda_p b_r \pmod{p^{v_p(N)}}\) holds for all \(r\) with a single \(\lambda_p \in \{-1, -\omega_p, -\omega_p^2\} \subset \mathbb Z_p^\times\) lifted by Hensel's lemma, and \(x^3+y^3-N \equiv (x-\lambda_p y)Q_2(x,y) \pmod{p^{v_p(N)}}\) with \(p \nmid Q_2(\lambda_p, 1)\). For each homogeneous degree \(d \ge 3\), the \(d-2\) relations \((x^3+y^3-N)(x-\lambda_p y)^k y^{d-3-k}\) (\(0 \le k \le d-3\)) are unimodular over \(\mathbb Z_p\) and eliminate \((x-\lambda_p y)\)-orders \(1, \dots, d-2\), leaving a \(\mathbb Z_p\)-unimodular basis of degree \(\le b\) modulo \((x^3+y^3-N)\) whose \((x-\lambda_p y)\)-orders are \(\{0\}\) (\(d=0\)), \(\{0,1\}\) (\(d=1\)), and \(\{0, d-1, d\}\) (\(2 \le d \le b\)). Summing these orders gives \(m_b(3b) = 1 + \sum_{d=2}^b (2d-1) = b^2\) (as in [covered-determinants](./covered-determinants.md)), so \(p^{b^2 v_p(N)} \mid \Delta\) for every \(p \in L\).

Taking the product over \(p \in L\), if \(\Delta \neq 0\) then
\[
N^{b^2 (\frac{1}{2}+\eta)} \;\le\; \prod_{p \in L} p^{b^2 v_p(N)} \;\le\; |\Delta| \;\le\; (3b)^{3b/2} N^{\frac{b(b+1)}{2}-\frac{1}{3}}.
\]
Because \(b = \lfloor \frac{1}{2\eta} \rfloor + 1 > \frac{1}{2\eta}\), the \(\log N\) exponent gap satisfies
\[
b^2\Bigl(\frac{1}{2}+\eta\Bigr) - \Bigl(\frac{b(b+1)}{2} - \frac{1}{3}\Bigr) \;=\; b\Bigl(\eta b - \frac{1}{2}\Bigr) + \frac{1}{3} \;>\; \frac{1}{3},
\]
contradicting \((3b)^{3b/2} \le N^{1/3}\) for \(N \ge (3b)^{9b/2}\). Thus every \(3b \times 3b\) evaluation minor vanishes, so the linear map evaluating \(\mathbb Q[x,y]_{\le b}/(x^3+y^3-N)\) at all points of \(\mathcal F\) has rank strictly less than \(3b\). Hence a single nonzero polynomial \(F(x,y) \in \mathbb Q[x,y]_{\le b}\) not divisible by \(x^3+y^3-N\) vanishes simultaneously on all of \(\mathcal F\); by Bézout's theorem in \(\mathbb P^2\), \(|\mathcal F| \le 3b \le \frac{3}{2\eta} + 3\). For \(N < (3b)^{9b/2}\), \(P_d(q) \le \tau(N) \ll_\eta 1\).

**(2)** Equation (3) of [ternary projections for primitive cube pairs](./ternary%20projections%20for%20primitive%20cube%20pairs.md) states
\[
y_{PQ} + \sum_{p \in S} w_p \cos\!\left(\frac{2\pi(c_p - c'_p)}{3}\right) \;\le\; \theta - \frac{1}{2} + O\!\left(\frac{1}{H_0}\right),
\]
where \(\theta = \sum_{p \in S} w_p \le 1\). Inside one \(\mathbb F_3^{D_0}\)-coset, every \(p \in L_0 := \mathcal I(N)\cup \mathcal N_d(q)\cup \mathcal P_d(q)\) has \(c_p = c'_p\), contributing \(+w_p\) on the left, while every \(p \in S \setminus L_0\) satisfies \(\cos(2\pi(c_p - c'_p)/3) \ge -\frac{1}{2}\). Subtracting \(\theta_{\mathrm{lock}} = \sum_{p \in L_0} w_p\) yields
\[
y_{PQ} \;\le\; \frac{3}{2}\theta - \frac{1}{2} - \frac{3}{2}\theta_{\mathrm{lock}} + O\!\left(\frac{1}{H_0}\right) \;\le\; 1 - \frac{3}{2}\theta_{\mathrm{lock}} + O\!\left(\frac{1}{H_0}\right).
\]
If \(\theta_{\mathrm{lock}} \ge \frac{2}{3} + \eta\) and \(H_0\) is sufficiently large, then \(y_{PQ} \le -\eta\) for all \(P \neq Q\) in the coset; hence \(0 \le \|\sum_{P \in \mathcal F} u_P\|^2 = |\mathcal F| + \sum_{P \neq Q} y_{PQ} \le |\mathcal F| - \eta |\mathcal F|(|\mathcal F|-1)\) gives \(|\mathcal F| \le 1 + \frac{1}{\eta}\). More generally, projecting differences \(P-Q\) inside one coset onto the \(s\)-dimensional Mordell–Weil subspace and retaining only the \(h_{\mathrm{free}}\) uncaptured split primes gives the joint spherical–ternary bound from [ternary projections](./ternary%20projections%20for%20primitive%20cube%20pairs.md) with \((r_d, h)\) replaced by \((s, h_{\mathrm{free}})\). \(\square\)

---

## 2. Modular Forms & Elliptic Curves: Corrected Frey Atkin–Lehner Sign and Mod-4 Hecke Partitioning

In [Estimate A barriers, exact chord heights, and the hard-core reduction](./Estimate%20A%20barriers%2C%20exact%20chord%20heights%2C%20and%20the%20hard-core%20reduction.md) Proposition 6 and [Frey curves on one cubic twist](./Frey%20curves%20on%20one%20cubic%20twist.md), each primitive representation \(a^3 + b^3 = N\) gives the Frey elliptic curve
\[
E_{a,b} : Y^2 \;=\; X^3 + 3ab X + (a^3 - b^3)
\]
with discriminant \(\Delta(E_{a,b}) = -2^4 \cdot 3^3 \cdot N^2\). Proposition 6 of the barrier audit wrote \(a_p(E_{a,b}) = (-b/p)\) for \(p \ge 5\) dividing \(N\). **That formula misses a factor of \(3\)** whenever \(\left(\frac{3}{p}\right) = -1\) (e.g., for \(N = 1729\), \((a,b) = (1,12)\) at \(p = 7 \equiv 7 \pmod{12}\), \(\left(\frac{-12}{7}\right) = +1\) whereas direct point counting gives \(a_7(E_{1,12}) = -1\)).

### Theorem 2 (Exact Frey Atkin–Lehner Sign, Mod-4 Hecke Partitioning, and \(S_{\mathrm{even}}\)-Antichains)

Let \(N = a^3 + b^3 = dq^3 > 2\) with \(\gcd(a,b) = 1\). Define \(S_{\mathrm{odd}}(N) := \{p \ge 5 \text{ prime} : v_p(N) \equiv 1 \pmod 2\}\) and \(S_{\mathrm{even}}(N) := \{p \ge 5 \text{ prime} : v_p(N) \ge 2 \text{ even}\}\).
1. **(Corrected Exact Atkin–Lehner Sign)** For **every** prime \(p \ge 5\) dividing \(N\), \(E_{a,b}\) has multiplicative reduction at \(p\) of Kodaira type \(I_2\) with exact Frobenius trace / Atkin–Lehner eigenvalue
   \[
   a_p(E_{a,b}) \;=\; \left(\frac{-3b}{p}\right) \;=\;
   \begin{cases}
   \left(\frac{b}{p}\right) & \text{if } p \equiv 1 \pmod 3,\\[4pt]
   \left(\frac{-b}{p}\right) & \text{if } p \equiv 2 \pmod 3.
   \end{cases}
   \]
2. **(Mod-4 Hecke Square-Class Partitioning)** Write \(s = a + b = c u^2\) with \(c \ge 1\) square-free and \(u \ge 1\), and set \(t := b - a\). Every odd prime \(p \mid c\) divides \(N\) to an odd power (`c` is supported on \(S_{\mathrm{odd}}(N) \cup \{2, 3\}\)), and inside each fixed square-free class \(c\), distinct primitive pairs \((a_i, b_i), (a_j, b_j)\) with \(s_i = c u_i^2 < s_j = c u_j^2\) satisfy:
   - the \(4\)-adic / \(S_{\mathrm{even}}\) ratio trap \(1 < \frac{u_j}{u_i} < 2^{1/3}\), and
   - the exact Hecke-difference identity
     \[
     3(u_i t_i - u_j t_j)(u_i t_i + u_j t_j) \;=\; c^2(u_j^6 - u_i^6),
     \]
     which forces \((u_i)\) to form a divisor antichain inside the divisibility poset of \(N_0 = \prod_{p \in S_{\mathrm{even}}(N) \cup \{2,3\}} p^{\lfloor v_p(N)/2 \rfloor}\) (when \(S_{\mathrm{even}}(N) = \varnothing\) and \(v_2(N), v_3(N) \le 1\), each square-free class \(c\) has **at most one** primitive pair, uniquely identifying the mod-4 Hecke eigensystem on \(S_{\mathrm{odd}}(N)\)).

*Proof.*
**(1)** Since \(p \ge 5\) and \(p \mid (a^3+b^3)\) with \(\gcd(a,b)=1\), we have \(p \nmid 3ab\). Reducing modulo \(p\), set \(X_0 := -a^2 b^{-1} \pmod p\). Using \(a^3 \equiv -b^3 \pmod p\), we get \(-a^6 b^{-3} \equiv -b^3\) and hence
\[
X_0^3 + 3ab X_0 + (a^3 - b^3) \;\equiv\; -b^3 - 3(-b^3) + (-b^3) - b^3 \;\equiv\; 0 \pmod p,
\]
while the derivative at \(X_0\) is \(3X_0^2 + 3ab \equiv 3(a^4 b^{-2} + ab) = 3ab^{-2}(a^3 + b^3) \equiv 0 \pmod p\). Expanding \(X = X_0 + u\) modulo \(p\) gives
\[
Y^2 \;\equiv\; 3 X_0 u^2 + u^3 \;\equiv\; \Bigl(\frac{-3a^2}{b}\Bigr) u^2 + u^3 \pmod p.
\]
Hence the node at \((X_0, 0)\) is split (`a_p = +1`) iff \(\left(\frac{-3a^2/b}{p}\right) = \left(\frac{-3b}{p}\right) = +1\), and non-split (`a_p = -1`) iff \(\left(\frac{-3b}{p}\right) = -1\). Since \(\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)\), this equals \(\left(\frac{b}{p}\right)\) for \(p \equiv 1 \pmod 3\) and \(\left(\frac{-b}{p}\right)\) for \(p \equiv 2 \pmod 3\).

**(2)** Since \(N = s(s^2 + 3t^2)/4\) with \(s > 0\), \(t = b - a > 0\), the positive interval \(N^{1/3} < s < (4N)^{1/3}\) gives \(u_j^3 / u_i^3 = (s_j / s_i)^{3/2} < (4N / N)^{1/2} = 2\), so \(1 < u_j/u_i < 2^{1/3}\). Substituting \(s_\nu=c u_\nu^2\) for each representation gives
\[
3(u_\nu t_\nu)^2+c^2u_\nu^6=\frac{4N}{c},\qquad \nu\in\{i,j\}.
\]
Subtracting cancels \(4N/c\). Factoring the difference of squares gives the stated identity. At \(N=2\,832\,011\,508\,016\), both sides equal \(6\,874\,000\,293\,888\). [Explicit pair of representations](Hecke%20traces%20of%20primitive%20cube%20pairs.md#which-square-ratios-occur)

Furthermore \(v_p(N)\) even for \(p \ge 5\) with \(p \mid s\) requires \(p \nmid (s^2 + 3t^2)\) (as \(\gcd(s, t) \mid 2\)), so \(v_p(s) = v_p(N)\) is even; thus every \(p \mid c\) with \(p \ge 5\) lies in \(S_{\mathrm{odd}}(N)\), while \(u_i \mid N_0\). Finally \(u_i \mid u_j\) with \(u_i < u_j\) implies \(u_j \ge 2 u_i > 2^{1/3} u_i\), contradiction; hence the \(u_i\) form an antichain. \(\square\)

---

## 3. Spectral & Algebraic Graph Theory: The Generalized Eisenstein Quadratic Graph

[Eisenstein quadratic graph of a fixed fiber](./Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md) constructed the quadratic nonresidue graph solely for integers whose primes are all \(1 \pmod{12}\). We extend the entire Hilbert-symbol, Laplacian, and quartic-parity formalism to **arbitrary** integers \(N > 1\) coprime to \(3\)—simultaneously accommodating primes \(p \equiv 7 \pmod{12}\), arbitrary inert primes \(q \equiv 2 \pmod 3\) (including \(2\)), and arbitrary exponents.

### Theorem 3 (Generalized Eisenstein Quadratic Graph & Universal Quartic Parity Law)

Let \(N = M_0 \prod_{i=1}^h p_i^{e_i}\) satisfy \(3 \nmid N\), where \(p_1,\dots,p_h \equiv 1 \pmod 3\) are distinct split primes and \(M_0 = \prod_{q \equiv 2(3)} q^{e_q}\) is the inert cofactor. Normalize each generator \(\pi_i \in \mathbb Z[\omega]\) of \(p_i\) modulo \(4\) by
\[
\pi_i \;\equiv\;
\begin{cases}
1 \pmod 4 & \text{if } p_i \equiv 1 \pmod{12},\\
1 + 2\omega \pmod 4 & \text{if } p_i \equiv 7 \pmod{12},
\end{cases}
\qquad t_i := \mathbf 1_{p_i \equiv 7 \pmod{12}} \in \mathbb F_2.
\]
Define over \(\mathbb F_2\) the nonresidue matrices \(A_{ij} := a_{\pi_i,\pi_j}\), \(B_{ij} := a_{\pi_i,\bar\pi_j}\), and for \(i \neq j\) put \(L_{ij} := A_{ij} + B_{ij}\) (with \(L_{ii} = 0\), noting \(L_{ij}\) is the rational nonresidue bit \(\mathbf 1_{(p_j/p_i) = -1}\)). Then:
1. **(Generalized Hilbert Reciprocity)** For all \(i \neq j\),
   \[
   B_{ij} \;=\; B_{ji}, \qquad A_{ij} + A_{ji} \;\equiv\; L_{ij} + L_{ji} \;\equiv\; t_i t_j \pmod 2.
   \]
2. **(Generalized Inhomogeneous \(\mathbb F_2\)-Laplacian System)** For any primitive positive representation \(N = a^3+b^3\), let \(S = \{i : p_i \mid (a+b)\}\), \(T = S^c\), \(S_{\mathrm{odd}} = \{i \in S : 2 \nmid e_i\}\), \(T_{\mathrm{odd}} = \{i \in T : 2 \nmid e_i\}\), and \(T_7^{\mathrm{odd}} = \{i \in T_{\mathrm{odd}} : t_i = 1\}\). Write \(\alpha = a+b\omega\), \(W = \omega^2\bar\alpha = \sigma \omega^k \prod_{j\in T} \bar v_j^{e_j}\) with \(v_j \in \{\pi_j, \bar\pi_j\}\) dividing \(\alpha\), orientation bit \(\eta_j = \mathbf 1_{v_j = \bar\pi_j} \in \mathbb F_2\), and unit sign bit \(\epsilon_{\mathrm{sign}} = \mathbf 1_{\sigma = -1} \in \mathbb F_2\). Setting \(m_i := \mathbf 1_{(M_0/p_i) = -1} + t_i \pmod 2\), the orientations satisfy at every \(i \in T_{\mathrm{odd}}\):
   \[
   \sum_{\substack{j \in T_{\mathrm{odd}}\\ j \neq i}} L_{ij} (\eta_i + \eta_j) \;\equiv\; m_i + \epsilon_{\mathrm{sign}} t_i + \sum_{j \in S_{\mathrm{odd}}} L_{ij} + \sum_{j \in T_{\mathrm{odd}}} B_{ij} \pmod 2.
   \]
3. **(Universal Quartic Parity Law)** Summing over \(i \in T_{\mathrm{odd}}\) yields
   \[
   (|T_7^{\mathrm{odd}}| - 1) \sum_{i \in T_7^{\mathrm{odd}}} \eta_i + \epsilon_{\mathrm{sign}} |T_7^{\mathrm{odd}}| \;\equiv\; \sum_{i \in T_{\mathrm{odd}}} m_i + \sum_{i \in T_{\mathrm{odd}},\, j \in S_{\mathrm{odd}}} L_{ij} + \sum_{i \in T_{\mathrm{odd}}} B_{ii} \pmod 2.
   \]
   In particular:
   - whenever \(|T_7^{\mathrm{odd}}|\) is **odd**, \(\epsilon_{\mathrm{sign}}\) is uniquely determined by \((S, T, M_0)\);
   - whenever \(|T_7^{\mathrm{odd}}|\) is **even**, \(\epsilon_{\mathrm{sign}}\) drops out completely: if \(T_7^{\mathrm{odd}} = \varnothing\) this gives the scalar quartic parity obstruction \(\sum_{T_{\mathrm{odd}}} B_{ii} \equiv \sum_{T_{\mathrm{odd}}} m_i + \sum_{T_{\mathrm{odd}},S_{\mathrm{odd}}} L_{ij} \pmod 2\), while if \(|T_7^{\mathrm{odd}}| \ge 2\) is even it forces the global parity of \(\sum_{T_7^{\mathrm{odd}}} \eta_i\) independently of \(\epsilon_{\mathrm{sign}}\).

*Proof.*
**(1)** For normalized primes \(\pi_i, \pi_j\) (\(i \neq j\)), \(\pi_i\) and \(\pi_j\) are odd places in \(\mathbb Q(\omega)\), and Hilbert's product formula for the quadratic Hilbert symbol over \(\mathbb Q(\omega)\) gives
\[
(\pi_i, \pi_j)_{\pi_i}(\pi_i, \pi_j)_{\pi_j}(\pi_i, \pi_j)_2 \;=\; 1, \qquad (\pi_i, \bar\pi_j)_{\pi_i}(\pi_i, \bar\pi_j)_{\bar\pi_j}(\pi_i, \bar\pi_j)_2 \;=\; 1.
\]
Notice \((\pi_i, \pi_j)_2\) depends only on \(\pi_i, \pi_j \pmod 4\): when \(t_i = 0\) or \(t_j = 0\), one argument is \(\equiv 1 \pmod 4\) so adjoining its square root is unramified at \(2\), making the local Hilbert symbol at \(2\) trivial (\(+1\)). When \(t_i = t_j = 1\), both \(\pi_i, \pi_j \equiv 1+2\omega \pmod 4\), whereas \(\bar\pi_j \equiv -(1+2\omega) \pmod 4\). Since \(N(1+2\omega) = 3 \equiv 3 \pmod 4\) implies \((1+2\omega, -1)_2 = -1\) while the norm-identity gives \((1+2\omega, -(1+2\omega))_2 = +1\) and hence \((1+2\omega, 1+2\omega)_2 = -1\), we obtain \((\pi_i, \bar\pi_j)_2 = +1\) unconditionally and \((\pi_i, \pi_j)_2 = (-1)^{t_i t_j}\). Since \((\pi_i, \bar\pi_j)_{\bar\pi_j} = (\bar\pi_i, \pi_j)_{\pi_j}\) by conjugation, Hilbert reciprocity gives \(B_{ij} = B_{ji}\) and \(A_{ij} + A_{ji} \equiv t_i t_j \pmod 2\). Subtracting gives \(L_{ij} + L_{ji} \equiv t_i t_j \pmod 2\) (which also matches rational quadratic reciprocity on \(p_i, p_j\)).

**(2)** Set \(U = a+b\), \(V = \omega\alpha\), \(W = \omega^2\bar\alpha\) so \(U+V+W = 0\) and \(UVW = N\). Since inert primes \(q \equiv 2 \pmod 3\) cannot divide \(\alpha\) (by \(\gcd(a,b)=1\)), all of \(M_0\) divides \(U = M_0 \prod_{j\in S} (\pi_j \bar\pi_j)^{e_j}\), while \(W = \sigma \omega^k \prod_{j\in T} \bar v_j^{e_j}\). At every \(i \in T_{\mathrm{odd}}\), \(v_i \mid V\) gives \(U W \equiv -W^2 \pmod{v_i}\), so \(\left(\frac{UW}{v_i}\right)_2 = \left(\frac{-1}{p_i}\right) = (-1)^{t_i}\). On the product side:
- \(\omega^k = (\omega^{2k})^2\) is always a square;
- \(\sigma = (-1)^{\epsilon_{\mathrm{sign}}}\) contributes \((-1)^{\epsilon_{\mathrm{sign}} t_i}\);
- \(M_0\) contributes \(\left(\frac{M_0}{p_i}\right)\);
- each \(j \in S\) contributes \((-1)^{e_j L_{ij}}\) (zero mod \(2\) if \(2 \mid e_j\), \(L_{ij}\) if \(j \in S_{\mathrm{odd}}\));
- each \(j \in T \setminus \{i\}\) contributes zero if \(2 \mid e_j\), and by checking the four orientations \((\eta_i, \eta_j) \in \mathbb F_2^2\) using conjugation \(\left(\frac{z}{\bar\pi_i}\right)_2 = \left(\frac{\bar z}{\pi_i}\right)_2\) and \(A_{ij} = B_{ij} + L_{ij}\), \(\bar v_j \bmod v_i\) has nonresidue bit \(B_{ij} + L_{ij}(\eta_i + \eta_j)\);
- finally \(j = i\) (`e_i` odd) contributes \(B_{ii}\) whether \(\eta_i = 0\) or \(1\).
Equating the two evaluations of \(\left(\frac{UW}{v_i}\right)_2\) modulo \(2\) yields (2).

**(3)** Summing (2) over \(i \in T_{\mathrm{odd}}\), off-diagonal \(B_{ij}\) cancel in pairs by \(B_{ij} = B_{ji}\), leaving \(\sum_{i\in T_{\mathrm{odd}}} B_{ii}\). On the left, pairing \(\{i,j\} \subset T_{\mathrm{odd}}\) uses \(L_{ij} + L_{ji} \equiv t_i t_j \pmod 2\), giving \(\sum_{\{i,j\}\subset T_7^{\mathrm{odd}}} (\eta_i + \eta_j) = (|T_7^{\mathrm{odd}}|-1)\sum_{i\in T_7^{\mathrm{odd}}} \eta_i \pmod 2\). Moving \(\sum_{i\in T_{\mathrm{odd}}} \epsilon_{\mathrm{sign}} t_i \equiv \epsilon_{\mathrm{sign}} |T_7^{\mathrm{odd}}|\) to the left completes the proof. \(\square\)

---

## 4. Additive Combinatorics: Elliptic Energy, PFR–BSG, and Binary Sidon-Quotient Unification

Let \(A \subset F_d(\mathbb Q)\) be the set of \(M = P_d(q)\) primitive positive points \((a/q, b/q)\) with \(a < b\), let \(s = \dim\operatorname{span}(A - A) \le r_d\) be the affine Mordell–Weil dimension of \(A\), let \(E(A) = \#\{(P_1,P_2,P_3,P_4) \in A^4 : P_1 + P_2 = P_3 + P_4\}\) be the elliptic additive energy, and set \(J := M^3 / E(A) \in [1, M]\).

### Theorem 4 (Rank-Uniform Additive-Energy Dichotomy for \(P_d(q)\))

There is an absolute constant \(C > 0\) such that for every \(N = dq^3 > 2\) (`d` cube-free) with \(s \ge 1\),
\[
P_d(q) \;\le\; \min\!\left\{\, L_q \exp\bigl(C\log^2(2J)\bigr),\;\; \frac{3}{2} 2^{3s/4},\;\; C^{s+1} L_{q,+}^{\frac{s(s+2)}{4(s+1)}} J^{-\frac{s+2}{2(s+1)}} \,\right\}.
\]
Consequently:
1. **(All-Rank High-Energy Closure of Estimate A)** Whenever \(E(A) \ge M^3 \exp(-c\sqrt{\log\log(2dq^3)})\) (for sufficiently small \(c > 0\)), Estimate A holds unconditionally in **all** Mordell–Weil ranks \(r_d\) (`P_d(q) \le L_q (\log(2dq^3))^{o(1)} \ll \log(2dq^3)`, and \(P_d(1) \le \exp(C\log^2(2J))\)).
2. **(Low-Energy Improvement Over \(2s/9 + 1/3\))** Whenever \(E(A) \le M^{3-\beta}\) with \(\beta > \frac{1}{4}\), the third branch gives
   \[
   P_d(q) \;\le\; C^{s+1} L_{q,+}^{\frac{s(s+2)}{4(s+1)+2\beta(s+2)}} \;\le\; C^{s+1} L_{q,+}^{\frac{s+1}{4+2\beta}}.
   \]
   The exact exponent lies strictly between \(s/(4+2\beta)\) and \((s+1)/(4+2\beta)\). For \(\beta>1/4\) the upper endpoint is below \(2(s+1)/9<2s/9+1/3\). At Sidon energy \(E(A)\ll M^2\), we have \(J\gg M\), so the \(\beta=1\) exponent is \(s/6+s/(9s+12)\), giving \(2/5\) at \(s=2\). The implied constant can depend on the energy constant. The second branch gives \(P_d(q) \le \frac{3}{2} 2^{3s/4}\) uniformly in \(d,q\).

*Proof.* The first bound is eq. (4) of [Additive structure and the common denominator](./additive-structure.md) (proved via Balog–Szemerédi–Gowers and weak PFR over \(\mathbb Z\)), applied to points all having common denominator \(q\). The second bound is Theorem 1 of [Sidon-quotient rank bounds and hyperelliptic Young-lattice Runge exclusion](./Sidon-quotient%20rank%20bounds%20and%20hyperelliptic%20Young-lattice%20Runge%20exclusion.md), derived by projecting \(A\) into \(\mathbb F_2^s \cong \Gamma/2\Gamma\) (`\Gamma = \langle A \rangle` torsion-free) where quotient fibers form Sidon sets avoiding 8 points in any affine 3-space (and equivalently via \(\|1_A\|_{U^2} \le \|1_A\|_{U^3}\)). The third bound is the explicit rank-uniform version of eq. (5) of [Additive structure](./additive-structure.md) obtained in Theorem 3 of [Cross-disciplinary bounds on occupied divisors](./Cross-disciplinary%20bounds%20on%20occupied%20divisors.md), whose split-prime covering inequality \(\sum_{P \in V} \log q_+(P) \le \log q_+ + \sum_{Q \in (V-V)\setminus\{0\}} \log q_+(Q)\) holds identically when all points in \(V\) share the same denominator \(q\). Taking \(J \ge M^\beta\) yields (2). \(\square\)

---

## 5. Information Theory & Average Moments: Shannon Ternary Entropy and Moment-Order Extension

Let \(M = P_d(q) \ge 1\), write \(w_p := \frac{v_p(N)\log p}{\log N}\) for \(p \in S\), and let \(q_p = (q_p(0), q_p(1), q_p(2))\) be the empirical probability distribution on \(\{0,1,2\}\) of the ternary branch digit \(c_p\) across the \(M\) pairs counted by \(P_d(q)\), with base-2 Shannon entropy \(H_3(q_p) := -\sum_{r=0}^2 q_p(r)\log_2 q_p(r) \in [0, \log_2 3]\).

### Theorem 5 (Shannon Ternary Subadditivity, Entropy-Prefix Collapse, and Subfamily Moment Extension)

1. **(Entropy Subadditivity & Locked-Weight Mean Law)**
   \[
   \log_2\!\left(\frac{P_d(q)}{3^{\mathbf 1_{9 \mid N}}}\right) \;\le\; \sum_{p \in S} H_3(q_p),
   \]
   and the \(w_p\)-weighted average neutral frequency satisfies
   \[
   \frac{1}{3} - \frac{\log C_0}{\log N} \;\le\; \sum_{p \in S} w_p q_p(0) \;\le\; \frac{1}{3} - \frac{\log C_0}{\log N} + \frac{\log 4}{3\log N}.
   \]
   In particular, choosing any prefix \(J_\eta \subset S\) of minimal cardinality satisfying \(\sum_{p \in J_\eta} w_p \ge \frac{1}{2} + \eta\) (for instance ordered greedily by maximal \(w_p / H_3(q_p)\) or simply \(w_p\)) gives
   \[
   P_d(q) \;\le\; C_\eta \, 3^{|J_\eta|} \qquad \Bigl(\le \Bigl(\frac{3}{2\eta}+3\Bigr)3^{|J_\eta|} \text{ for } N \ge N_0(\eta)\Bigr),
   \]
   and even tighter \(P_d(q) \le C_\eta \exp\!\left((\log 2)\sum_{p \in J_\eta} H_3(q_p)\right)\) whenever the empirical distributions \(q_p\) concentrate within the greedy prefix.
2. **(Moment-Order Extension)** Unconditionally across all \(N \le X\), [ternary projections for primitive cube pairs](./ternary%20projections%20for%20primitive%20cube%20pairs.md) yields convergence of the primitive-vector power moments whenever \(k \le b \log\log X\) for \(b < \frac{2}{3(2A+B)} = 2.133898\dots\). Restricting to any subfamily \(\mathcal N_\alpha\) of integers \(N = dq^3\) on which Theorem 1 gives \(3^{D_0} \exp(As + B h_{\mathrm{free}}) \le \exp((\alpha - o(1))\omega(N))\) with \(\alpha < 2A+B = 0.31241728\dots\) strictly extends the same primitive-vector moment argument over \(\mathcal N_\alpha\) to all \(k \le b\log\log X\) with
   \[
   b \;<\; \frac{2}{3\alpha} \qquad \Bigl(> 2.133898\dots\Bigr)
   \]
   (while if \(D_0, s, h_{\mathrm{free}} = o(\omega(N))\) along \(\mathcal N_\alpha\), moments converge for all \(k = O(\log\log X)\)).

*Proof.*
**(1)** Fixing all ternary digits \((c_p)_{p\in S}\) fixes \(a/b \pmod{p^{v_p(N)}}\) for every \(p \in S\). Moreover, every prime \(r \mid C_0\) with \(r \equiv 2 \pmod 3\) must divide \(a+b\) to its full valuation \(v_r(N)\) (`r \nmid a^2-ab+b^2`), and if \(3 \mid N\) then \(9 \mid N \implies 3 \mid (a+b)\) with at most three classes modulo \(3^{v_3(N)}\) (`a + b \equiv 0` at exponent `v_3(N)-1`). Together with \(0 < a < b < N^{1/3}\), fixing \((c_p)_{p\in S}\) leaves at most \(3^{\mathbf 1_{9\mid N}}\) primitive positive solutions. Hence the map from solutions to \(c \in \mathbb F_3^S\) has fibers of size at most \(3^{\mathbf 1_{9\mid N}}\), so \(\log_2(P_d(q)/3^{\mathbf 1_{9\mid N}}) \le H_2(c) \le \sum_{p\in S} H_3(q_p)\) by subadditivity of Shannon entropy. For the mean neutral frequency, every pair satisfies \(N^{1/3} < a+b < (4N)^{1/3}\), and all \(p \in S\) dividing \(a+b\) do so to full valuation \(v_p(N)\), while every \(r \mid C_0\) divides \(a+b\) up to a factor at most \(3\) (if \(9 \mid N\)). Taking logarithms and averaging over all \(M\) pairs yields \(\frac{1}{3}\log N - \log C_0 \le \sum_{p\in S} q_p(0) v_p(N)\log p \le \frac{1}{3}\log N + \frac{1}{3}\log 4 - \log C_0\), and dividing by \(\log N\) gives the interval. The prefix bound \(C_\eta 3^{|J_\eta|}\) applies Theorem 1(1) directly to \(L = J_\eta\).

**(2)** As noted in [ternary projections for primitive cube pairs](./ternary%20projections%20for%20primitive%20cube%20pairs.md), the primitive-vector moment argument takes \(P_d(q) \le C_\epsilon D^{\omega(N)}\) (`D = e^{2A+B+3\epsilon}`) as its sole numerical input, giving moment convergence for every fixed \(b < \frac{2}{3\log D}\). Over \(\mathcal N_\alpha\), Theorem 1 replaces \(2A+B\) by \(\alpha\), so choosing \(D = e^{\alpha+3\epsilon}\) directly extends the moment threshold to \(b < \frac{2}{3\alpha}\). \(\square\)

---

## Summary of Disciplines & Barriers Closed

| Discipline | Core Invariant / Tool | Regime Where Estimate A / Sub-Exponential Bound Closes |
| :--- | :--- | :--- |
| **ANT + Bombieri–Pila + Rankin** | 9th-order Kummer space \(D_0\), `m_b(3b)=b^2` determinant, Rankin \(\frac{2}{3}\)-cosine bound | Unconditional \(P_d(q) \ll_\eta 3^{D_0}\) whenever \(\theta_{\mathrm{lock}} \ge \frac{1}{2}+\eta\) (Rankin at \(\ge \frac{2}{3}+\eta\)); globally cuts \((r_d,h)\) to \((s, h_{\mathrm{free}})\) |
| **Modular Curves & Hecke Traces** | Corrected \(a_p(E_{a,b}) = (-3b/p)\), mod-4 square-class \(s = c u^2\) | Unique mod-4 Hecke eigencharacter per pair when \(S_{\mathrm{even}}(N)=\varnothing\); \(u_j/u_i < 2^{1/3}\) antichains on \(S_{\mathrm{even}}(N)\) |
| **Spectral \(\mathbb Q(\omega)\) Graph Theory** | Hilbert norm-sign \(\pi_p \equiv 1+2\omega \pmod 4\), \(\mathbb F_2\)-Laplacian + quartic parity | All \(3 \nmid N\) (including \(p \equiv 7\pmod{12}\), inert \(M_0\), arbitrary exponents); fixes \(\epsilon_{\mathrm{sign}}\) (odd \(|T_7^{\mathrm{odd}}|\)) or \(\sum_{T_7^{\mathrm{odd}}}\eta_i\) (even \(\ge 2\)) |
| **Additive Combinatorics** | Elliptic energy \(E(A)\), PFR–BSG, Gowers \(U^3\) / \(\mathbb F_2^s\) Sidon quotients | All-rank Estimate A when \(E(A) \ge M^3 e^{-c\sqrt{\log\log(2dq^3)}}\). Also \(P_d(q) \le \frac{3}{2}2^{3s/4}\), and \(P_d(q)\le C^{s+1} L_{q,+}^{(s+1)/(4+2\beta)}\) when \(E(A)\le M^{3-\beta}\) with \(\beta>1/4\). |
| **Information Theory & Moments** | Shannon ternary entropy \(H_3(q_p)\), weighted \(q_p(0)\) mean, Poisson tail | Greedy entropy-prefix bound \(C_\eta 3^{|J_\eta|}\); extends moment range \(b < \frac{2}{3\alpha}\) on subfamilies \(\mathcal N_\alpha\) (\(\alpha < 0.312417\)) |

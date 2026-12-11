# Critical high moments for two-cube representations

Write \(U(n)\) for the number of unordered positive representations, including \(a=b\), and \(V_H(n)\) for the number with \(1\le a<b\le H\). The diagonal and a possible zero coordinate add at most two unordered pairs to \(V_H(n)\) when \(H\ge n^{1/3}\). The conclusions concern every positive \(n\). The Fourier norm theorem and finite-grid refinement below are deductions in this note.

## How much cancellation does the critical equal-sum moment require?

### Takeaway

A polylogarithmic bound is equivalent to a polynomial upper bound for a particular signed Fourier integral at \(k=\lfloor\log H/\log\log H\rfloor\). The absolute value of the integrand has integral \((1+o(1))H^k\), even after removing every coincidence among its \(2k\) input coordinates. The same estimate with the appropriate frequency mass holds on any set of individual frequencies of measure at least \(7/8\).

### Cited Findings

- Heath-Brown's Theorem 1 counts all integral quadruples off the rational lines on the equal-two-cubes surface up to height \(O(H)\) by \(O_\epsilon(H^{4/3+\epsilon})\). The statement incorporates imprimitive vectors. [Heath-Brown, pp. 17–19](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)
- Finner's product-space Hölder inequality allows all exponents to equal two when every independent variable occurs in at most two factors on probability spaces. One can supply any missing half-exponent by inserting a constant-one function of that variable. [Finner, 1992](https://doi.org/10.1214/aop/1176989534) · [Bennett, Carbery, Christ and Tao, §7, formulas (7.2) and (7.3)](https://math.berkeley.edu/~mchrist/Papers/bcctshort.pdf)
- The project's existing moment theorem reaches \(k\le b\log\log X\) with \(b<2.12684\ldots\). Its critical-moment equivalence uses \(k\asymp\log X/\log\log X\), and its perturbed count illustrates the inability of smaller moments and cube dilation to exclude exceptions. [Project moment results](../moments.md)

### Inferences

Give \(\mathbb T=\mathbb R/\mathbb Z\) Haar probability measure. Let \(\Lambda_k=\{(\alpha_1,\ldots,\alpha_k):\sum_i\alpha_i=0\}\) have Haar probability measure \(\lambda\). Put \(e(t)=\exp(2\pi it)\) and \(f(t)=\sum_{1\le a\le H}e(a^3t)\). On \(\Lambda_k\) define the single, already restricted polynomial
\[
 Q_{k,H}(\alpha)=
 \sum_{\substack{x_1,\ldots,x_{2k}\in[1,H]\cap\mathbb Z\\
                 x_1,\ldots,x_{2k}\ {\rm pairwise\ distinct}}}
 e\left(\sum_{j=1}^k (x_{2j-1}^3+x_{2j}^3)\alpha_j\right).
\]
Orthogonality and the fact that two different representations of one integer have disjoint coordinates give
\[
 \int_{\Lambda_k} Q_{k,H}\,d\lambda
   =2^k\sum_n (V_H(n))_k, \qquad (v)_k=v(v-1)\cdots(v-k+1).              \tag{1}
\]
In particular it is nonnegative. For \(k=\lfloor\log H/\log\log H\rfloor\), an estimate \(\int Q_{k,H}\ll H^C\) for every sufficiently large integer \(H\) is equivalent to the desired pointwise assertion with some absolute exponent. If \(V_H(n)\ge2k\) then (1) is at least \(V_H(n)^k\). The case \(V_H(n)<2k\) is already logarithmic. Choose \(H=\lceil n^{1/3}\rceil\). Conversely the pointwise bound \(U(n)\ll(\log(2n))^A\), together with \(n\le2H^3\), gives \(\int Q_{k,H}\le H^{3+A+o(1)}\).

**Absolute integral after all diagonals are removed.** Let \(M_H\subset\mathbb T\) be any measurable set with \(|M_H|\ge7/8\), and put \(\mu_H=\int_{M_H}|f(t)|^2\,dt\). Uniformly in such sets and in integers \(k=k(H)\to\infty\) with \(k=o(H^{1/4})\),
\[
 \int_{\Lambda_k\cap M_H^k}|Q_{k,H}|\,d\lambda=(1+o(1))\mu_H^k,
 \qquad \mu_H\gg H.                                                     \tag{2}
\]
For the full torus, \(\mu_H=H\) exactly. This includes the critical order in (1). The set \(M_H\) can be the minor arcs, and every frequency, including \(-\sum_{i<k}\alpha_i\), is restricted.

To prove (2), the diagonal quadruples in \(\int |f|^4\) give \(2H^2-H\), and Heath-Brown bounds the rest by \(O_\epsilon(H^{4/3+\epsilon})\). Orthogonality gives \(\int|f|^2=H\). Consequently
\[
 \mu_H\ge H-\sqrt{1-|M_H|}\,(\int|f|^4)^{1/2}
 \ge (1/2-o(1))H.
\]
Let \(g=1_{M_H}|f|^2\), so \(\|g\|_2/\mu_H\le C\). Such a nonnegative function has a uniform Fourier gap. For every \(t\ne0\), choose a phase arc of fixed sufficiently short length centered on the phase of \(\widehat g(t)\). Its inverse image under multiplication by \(t\) has that same measure. Cauchy–Schwarz puts at most \(\mu_H/2\) of the mass there. On the complement the real part of the suitably rotated character is bounded above by a constant strictly below one. Thus \(\sup_{t\ne0}|\widehat g(t)|\le\rho\mu_H\) with an absolute \(\rho<1\). Plancherel gives
\[
 \int_{\Lambda_k}\prod_jg(\alpha_j)\,d\lambda
 =\sum_{t\in\mathbb Z}\widehat g(t)^k
 =\mu_H^k(1+O(\rho^{k-2})).                                              \tag{3}
\]
The Fourier series for \(g^{*k}\) converges absolutely for \(k\ge2\), and \(g*g\) is continuous. Symmetry of \(M_H\) is unnecessary. The left side is the absolute integral for the term with no imposed equalities.

Use Möbius inversion in the partition lattice of the \(2k\) slots. Each partition \(\pi\) has \(b\) blocks, deficit \(r=2k-b\), and coefficient \(\mu(\pi)=\prod_{B\in\pi}(-1)^{|B|-1}(|B|-1)!\). Its term is
\[
 \prod_{B\in\pi} f\left(\sum_{j=1}^k a_{Bj}\alpha_j\right),
 \qquad a_{Bj}=\#\bigl(\{2j-1,2j\}\cap B\bigr),
\]
Each frequency row occurs in at most two different factors. Call the row touched if one of its slots belongs to a nonsingleton block. There are \(s\le2r\) touched rows since \(|B|\le2(|B|-1)\) on nonsingletons.

If at least two rows are untouched, fix all other frequencies and integrate over this pair with fixed sum. The integral of their two \(|f|^2\) factors is at most \(\||f|^2\|_2^2\ll H^2\) by Cauchy–Schwarz. Every other untouched row contributes \(\mu_H\) and all remaining touched frequencies can now be treated as independent. Their \(2s-r\) blocks have nonzero integral linear forms of the independent variables, each uniform on \(\mathbb T\). Finner's inequality therefore bounds the remaining integral by \(H^{(2s-r)/2}\). The absolute integral of the term is at most
\[
 C H^2\mu_H^{\,k-s-2}H^{s-r/2}
 \le C\mu_H^k (C'/\sqrt H)^r.                                          \tag{4}
\]
If there are fewer than two untouched rows, \(r\ge(k-1)/2\). Eliminate any single frequency using the sum constraint. Bound its at most two incident factors by \(H\) each. All other factors still use independent variables, with each variable present at most twice, and each surviving factor is nonconstant. Finner gives the bound \(H^{b/2+1}\). Since \(k\le2r+1\) and \(\mu_H\gg H\), (4) holds with one extra factor \(H\) and adjusted absolute constants.

The sum of \(|\mu(\pi)|\) at deficit \(r\) is the unsigned Stirling number of the first kind. Indeed it counts permutations by cycle partition. It equals the \(r\)th elementary symmetric function of \(0,1,\ldots,2k-1\), at most \((2k^2)^r/r!\). Set \(t=Ck^2/\sqrt H=o(1)\). The total bound in (4) over \(r\ge1\), divided by \(\mu_H^k\), is \(O(e^t-1)=o(1)\) for the first case. The second case contributes at most \(CH\sum_{r\ge(k-1)/2}t^r/r!=o(1)\). To see uniformity, for \(k\le H^{1/8}\) use \(t\ll H^{-1/4}\) and \(k\to\infty\). For \(k>H^{1/8}\) use \(t\le1/2\) for large \(H\). Comparing the absolute integral of the total polynomial with its unrestricted term by the triangle inequality proves (2).

One can quantify the required bias in the phases. At the critical \(k\), the pointwise conjecture is equivalent to
\[
 \frac{\int_{\Lambda_k}Q_{k,H}\,d\lambda}
      {\int_{\Lambda_k}|Q_{k,H}|\,d\lambda}
 \ \le H^{-k+O(1)}.                                                       \tag{5}
\]
For comparison, \(V_H(n)\le\tau(n)\) because \(a+b\mid n\) and \(a+b\) determines \(ab\) and hence the unordered pair. The divisor bound by itself gives only an upper bound \(H^{-k+O(k/\log\log H)+O(1)}\) for the ratio. The difference between these error exponents remains unbounded at the critical moment.

### Gaps

No estimate of the signed integral at the strength of (5) follows from (2). Estimates on an individual frequency or on absolute values over all frequency variables lose the cancellation quantified by (2). A decomposition that retains oscillation through integration remains a possible route.

## Can a translation or a bounded-degree rational map enlarge the family of exceptional inputs?

### Takeaway

Any nonzero common translation separates all unordered pairs on a fixed fiber whose transformed coordinates remain nonnegative. A bound on the degree of an arbitrary rational transformation also controls how many finite input configurations can move together to a target with a different cube-free part.

### Cited Findings

- The project proves that every nonconstant rational map \(E_n^r\dashrightarrow E_m\) over \(\mathbb Q\), where \(E_n:x^3+y^3=nz^3\), forces \(m/n\in\mathbb Q^{\times3}\). On the same twist it is a translation of an integral linear combination in the elliptic-curve group. The proof uses complex multiplication and the transformation theorem for maps of abelian varieties. [Project rational-map argument](../moments.md) · [Milne, Corollary 3.7](https://www.jmilne.org/math/CourseNotes/AVc.pdf#page=19)
- Heath-Brown's off-line bound permits an error of order \(X^{4/9+\epsilon}\) when counting collisions up to \(X\). Reducing a common gcd and summing dilations already yields the stated count over all vectors. [Heath-Brown, Theorem 1 and corollary](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)

### Inferences

For \(a\le b\) set \(s=a+b,\ n=a^3+b^3\). For a common affine change \((a,b)\mapsto(z(a+\tau),z(b+\tau))\), \(z>0\), the unscaled new sum is
\[
 G(s)=n+\tau(s^2+2n/s)+3\tau^2s+2\tau^3,\qquad
 G'(s)=3\tau(2ab/s+\tau).
\]
For \(\tau>0\) the derivative is positive. For \(\tau<0\), eligibility \(a+\tau\ge0\) implies \(2ab/s+\tau\ge a+\tau\ge0\). Eligibility is an interval in \(s\) since \(a=(s-\sqrt{(4n/s-s^2)/3})/2\) increases on the original arc. Strict monotonicity on the nondegenerate subinterval follows, so every eligible distinct unordered pair goes to a different sum. The only common shifts that preserve collisions are the zero shifts, which are dilations.

A finite-grid version of rational-map rigidity gives a broader statement. Let \(S_i\subset E_n(\mathbb Q)\) have \(h_i\) distinct affine points. Take a rational projective map \(\Phi=[A:B:C]\) on \(E_n^r\) over \(\mathbb Q\), represented by polynomials of degree at most \(D_i\) in the \(i\)th affine coordinate pair and nonconstant on the product. For \(m/n\notin\mathbb Q^{\times3}\), the fraction of the Cartesian product \(\prod_iS_i\) mapped to \(E_m\), counting only defined evaluations, is at most
\[
 1-\prod_i\left(1-\frac{9D_i}{h_i}\right)_+
 \ \le\ \min\left(1,\sum_i \frac{9D_i}{h_i}\right).                     \tag{6}
\]
Indeed \(A^3+B^3-mC^3\) cannot vanish identically on the product by the project classification above. In one variable, Bézout on the integral plane cubic bounds its roots by \(9D_i\) unless the restriction is identically zero. Over the algebraic closure choose a point in the last variable whose specialization is nonzero as a function of the others. Inductively at least \(\prod_{i<r}(h_i-9D_i)_+\) grid tuples have that specialized value nonzero. For each such tuple the last-variable equation is nontrivial, hence at least \((h_r-9D_r)_+\) last-variable choices have nonzero value. This proves (6); in particular, a one-input map sending ten or more distinct points into another fiber at degree one must preserve the cube-free class. For an invertible affine map the quadratic terms of the identity force its translation to vanish. The roots of \(x^3+y^3\) comprise one rational root and one quadratic conjugate pair, so the rational linear stabilizer modulo scalars has just the identity and coordinate exchange.

Pure dilation of all points from a fixed integer tuple with global coordinate gcd one gives exactly \(\lfloor(Y/n)^{1/3}\rfloor\) integral copies below \(Y\). A rational scaling with denominator \(>1\) would divide that global gcd. From a moment bound \(\sum_{v\le Y}U(v)^k\le C_kY^\beta\) one gets \(U(n)^k\ll C_k n^{1/3}Y^{\beta-1/3}\) by scaling. For \(\beta\ge1/3\) the right side is minimized up to constants by \(Y\asymp n\). Any positive moment functional supported on all cubic multiples of even a single example already has total size \(\gg Y^{1/3}\). At fixed moment order this gives no mechanism to derive a polylogarithmic upper bound.

### Gaps

The finite-grid bound concerns a single map with a degree budget. It allows maps of degrees comparable with the cardinality, and arithmetic identities on configurations outside its density threshold. It places no restriction on a method exploiting analytic correlation without an algebraic map.

## Can the moment problem be expressed using the natural Dirichlet weight of the represented integer?

### Takeaway

For every fixed real \(\sigma>4/9\), uniform polylogarithmic growth with exponent \(A\) is equivalent to \(O(k^A)\) root growth for a natural Dirichlet series of collision tuples. Its exact denominator formula involves the single weight \((d\,\operatorname{lcm}(q_i)^3)^{-\sigma}\) and an explicit \(\zeta(3\sigma)\).

### Cited Findings

- Heath-Brown controls the mass of ordered distinct unordered pairs, \(\sum_{n\le X}U(n)(U(n)-1)\ll_\epsilon X^{4/9+\epsilon}\). Each ordered pair gives a nontrivial quadruple in the cubic surface theorem. [Heath-Brown, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)
- The earlier project criterion uses squared core and denominator weights, allowing the moment exponent to agree exactly with the desired logarithmic exponent. Its other version sums distinct tuples with reciprocal lcm weight. [Earlier distinct-denominator and repeated-tuple criteria](../A%20single%20moment%20problem%20for%20all%20high%20representations.md)
- The project's unrestricted large-value estimate has exponent \(B(v)=\min(4/9,(2/3)(1-v/\kappa))\) for \(0<v\le\kappa=0.3134533471\ldots\), when the threshold is \(\exp(v\log X/\log\log X)\). [Project distribution theorem, equation (2)](../moments.md)

### Inferences

For \(k\ge1\) and \(\sigma>4/9\) put
\[
 D_k(\sigma)=\sum_{n\ge1}
     \frac{U(n)(U(n)-1)U(n)^k}{n^\sigma}.
\]
For fixed \(k\) this converges by \(U(n)\le\tau(n)\ll_{k,\epsilon}n^{\epsilon/k}\) and the off-line estimate. Writing \(n=dm^3\), \(d\) cube-free, represent each positive unordered pair as a rational point \(P\in E_d\) with least denominator \(q(P)\mid m\). Tonelli's theorem and the sum over multiples of a common denominator give exactly
\[
 \frac{D_k(\sigma)}{\zeta(3\sigma)}
  =\sum_{d\ \mathrm{cube\text{-}free}}\quad
     \sum_{\substack{P_0,P_1,\ldots,P_{k+1}\in E_d(\mathbb Q)\\
              \mathrm{positive,\ unordered},\ P_0\ne P_1}}
  \left[d\,\operatorname{lcm}(q(P_0),\ldots,q(P_{k+1}))^3\right]^{-\sigma}.
\]
The first two points are distinguished and the last \(k\) are unrestricted. The bracketed integer is the unique smallest integer realizing the entire tuple after simultaneous clearing of denominators.

For each \(A\ge0\) and each fixed \(\sigma>4/9\),
\[
 U(n)\ll(1+\log n)^A\ {\rm for\ all}\ n
 \quad\Longleftrightarrow\quad
 D_k(\sigma)^{1/k}\ll_\sigma(1+k)^A\ {\rm for\ all}\ k\ge1.
\]
If \(U(n)\ge2\), the \(n\)th summand is at least \(n^{-\sigma} U(n)^k\); take \(k=\lceil\sigma\log(2n)\rceil\). Conversely choose \(\beta\in(4/9,\sigma)\). Grouping inputs with \(e^j\le n<e^{j+1}\) and bounding the two distinguished points by Heath-Brown gives
\[
 D_k(\sigma)\ll_\beta C^k\sum_{j\ge0}e^{-(\sigma-\beta)j}(j+2)^{Ak}
 \le \big(C_{\sigma,A}(k+1)^A\big)^k.
\]
The last step bounds the polynomial times half of the exponential by its maximum and sums the other half. The exponent is unchanged for \(A<1\) because ordinary powers are retained. At \(\sigma\le1/3\) the dilation series alone already diverges, using \(1729=1^3+12^3=9^3+10^3\). Both the exponent \(4/9\) in the sufficient convergence region and the unconditional interval gap \(1/3<\sigma\le4/9\) should be distinguished.

There is an unconditional quantitative consequence of the project's distribution bound. Define
\[
 L(\sigma)=\limsup_{k\to\infty}\frac{\log\log(e+D_k(\sigma)^{1/k})}{k},
 \quad c=\limsup_{n\to\infty,\,U(n)\ge2}
    \frac{\log U(n)\log\log n}{\log n}.
\]
Then
\[
 \frac{c}{\sigma}\ \le\ L(\sigma)\
 \le\max\left(\frac{\kappa}{\sigma},
               \frac{\kappa}{3(\sigma-4/9)}\right).                    \tag{7}
\]
In particular \(L(1)\le0.313454\). These are bounds on double-exponential moment growth, with exact \(\sigma\)-dependence in the limit \(c=\kappa,\ \sigma\ge2/3\) should such saturation occur. To verify \(c\le\kappa\), use the project's multiplicative majorant \(C_B\prod_{p^a\parallel n}\min(B^a,a+1)\) for any \(B>e^\kappa\) sufficiently close to \(e^\kappa\). For \(p\le(\log n)^{1-\delta}\), the total of \(\log(a+1)\) is \(o(\log n/\log\log n)\). For larger \(p\), the sum of \(a\) is at most \(\log n/((1-\delta)\log\log n)\). Send \(\delta\) to zero and \(B\) to \(e^\kappa\).

For the upper bound in (7), partition \(0\le v\le\kappa+o(1)\) into a fixed fine grid, where \(v=\log U(n)\log j/j\) on \(e^{j-1}<n\le e^j\). Among \(U(n)\ge2\), each bin \([v,v+\eta)\) has at most \(\exp((B(v)+\eta)j)\) members for all sufficiently large \(j\), using \(B(0)=4/9\) there. Its contribution to \(D_k\) is at most
\[
 e^\sigma\exp\left[j\left(-\sigma+B(v)+\eta+
                      (k+2)(v+\eta)/\log j\right)\right].
\]
Fix \(\gamma>\max_{0\le v\le\kappa} v/(\sigma-B(v))\). For sufficiently small grid width \(\eta\), the bracket is negative by a fixed margin whenever \(j\ge e^{\gamma k}\) and \(k\) is large. Below this cutoff the crude bound \(\log D_k\ll k e^{\gamma k}\) for that part suffices. Since \(B(v)\) changes its formula at \(v=\kappa/3\), the maximum is exactly the right side of (7). For the lower bound take any \(0<v<c\) and infinitely many \(n\) with \(\log U(n)\ge v\log n/\log\log n\). Choose \(k=\lceil(\sigma/v+\eta)\log\log n\rceil\) and use the \(n\)th term alone. Then \(\log D_k^{1/k}\gg_{\sigma,v,\eta}\log n/\log\log n\). Send \(\eta\) to zero and \(v\) to \(c\). The case \(c=0\) is immediate.

### Gaps

The required estimate on \(D_k(\sigma)^{1/k}\) with polynomial dependence on \(k\) is open here. The abscissa bound controls height for fixed moment order and supplies no such dependence. These reductions and the Fourier obstruction do not establish the requested uniform representation bound.


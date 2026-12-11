# Propagating ninth-division restrictions across a bipartite graph

Let \(P_d(q)\) count unordered primitive positive representations of \(N=dq^3\). For infinitely many square-free cores \(d\) and multipliers \(q\), the following three facts hold at the same \(N\).

* The quadratic graph on odd-valuation primes is bipartite and every edge lies on a four-cycle. Graph parity alone allows exponentially many assignments on the selected multiplier primes.
* The genuine ninth-division ramified ideal rows on \(d\), followed by graph parity and the height inequality, give \(P_d(q)=O(1)\) with an absolute constant.
* At least \(\exp(c\sqrt{\log N})\) different divisor sums in the strict positive window have words satisfying the graph, the ordinary cubic equations and all the core ideal rows simultaneously.

These statements build on the project's effective core and prime-prescription results cited below. The lower bound counts candidate sums. Positive global occupation on this family is unknown.

## Parity at pivots with the same digit

Take odd-valuation pivot vertices all of whose oriented ternary digits are equal to \(t\) on a cell of the joint cubic and ninth-division kernel. Let \(J\) be a set of marked odd-valuation vertices with unknown digits. Suppose the only contributions to each pivot's parity from unfixed vertices come from these marked vertices. Let \(A\) be their binary adjacency matrix against the pivots. Write \(z_j=\mathbf1_{w_j\ne t}\). The quadratic equations at the pivots give \(Az=b\), where the fixed neighbors determine \(b\). If \(A\) has full column rank and \(b=0\), every \(J\)-digit equals \(t\). More generally any coordinate forced to zero by this affine system is fixed. This argument works inside a biconnected block and ignores the target-vertex equations, which can only restrict the words further. [Quadratic parity law](../../notes/Eisenstein%20quadratic%20graph%20of%20a%20fixed%20fiber.md)

For \(k\) even, the square matrix \(A=\mathbf1\mathbf1^{\mathsf T}+I_k\) satisfies \(A^2=I_k\) over \(\mathbb F_2\). With four pivots and four targets its graph is the cube graph. Thus four equal pivot digits force all four target digits even though deleting any single edge leaves the graph connected. In growing size, if a ternary core kernel has dimension \(b\), its coordinate maps take at most \(3^b\) different values in the dual space. A common set of at least \(n/3^b\) among \(n\) pivot coordinates therefore agrees **on every word**. Choosing the multiplier after computing this equivalence relation lets the same parity submatrix work in all core cells.

## Realizing the graph before selecting the multiplier

Use the effective core construction with \(n=m+1=6j+3\) matched primes \(p_i\) in \([Y,Y(1+m^{-2})]\), \(m\asymp\log Y\), \(D=577\prod_i p_i\), and \(d=D r_1r_2r_3\). The core graph is empty, its ordinary cubic matrix vanishes, and the genuine ramified ideal rows on \(d\) leave a space \(W\) of dimension at most five. Put \(A_0=n\log Y\). The three large primes have \(\log r_i=C\log D+O(1)\). Choose the sufficiently large fixed \(C=2K-11/9\) of the same-denominator construction and \(e=18K\), so \(3(4+3C)=e+1\). [Effective core theorem](Effective%20variation%20of%20the%20higher%20rows.md) · [Simultaneous selection with multiplier pools and anchors](Ninth%20powers%20of%20the%20Eisenstein%20factors.md#genuine-ninth-order-rows-and-the-height-sphere-at-the-same-denominator)

Use the latter selection with its two fixed primes \(\lambda_1,\lambda_2\), its \(n\) free primes \(f_i\), and \(n\) potential multiplier primes \(g_i\) in the same short interval. Make the following change to the prescribed colors before selecting the \(r_i\). Give all \(g_i,g_j\) pairs trivial symbols. For \(p_i,g_j\) keep every ninth symbol trivial. For \(i\ne j\) prescribe one negative quadratic sign above the marked Eisenstein generator and positive signs on the other five coordinates, giving one marked-to-marked edge and its conjugate. For \(i=j\) prescribe all signs positive. Keep the prescriptions involving \(577,r_i,f_i,\lambda_i\) from the selection. The six-coordinate eighteenth-symbol estimate is uniform in the requested colors and future prime pools. The number of primes selected, the final abelian splitting conditions on the \(r_i\), and the cubic profiles within \(D\) are the same as in the cited proof. In particular the bound on \(\dim W\) still applies. [Six-coordinate selection](Ninth%20powers%20of%20the%20Eisenstein%20factors.md#prescribing-the-lifted-rows) · [Smith, Theorem 5.8](https://arxiv.org/pdf/2207.05674#page=40)

In \(W^*\) choose \(k=2\lfloor n/(2\cdot243)\rfloor\) identical coordinate maps among the marked \(p_i\), and call their index set \(J\). This is possible by the pigeonhole bound above. Retain only \(g_j\) with \(j\in J\), and put
\[
 G=\prod_{j\in J}g_j^{729},\qquad
 N=dG\,\lambda_1^{18a}\lambda_2^{18b}\prod_{i=1}^n f_i^e .
\]
All exponents outside \(d\) are multiples of three, so the cube-free core and its ideal rows are exactly those used to choose \(J\). The odd graph consists of two conjugate copies of the complete bipartite graph on \(n,k\) vertices with the \(k\) matched edges deleted, and isolated vertices. For large \(n\) each remaining edge belongs to a four-cycle. At pivot \(p_i,\ i\in J\), the only contributing neighbors are the marked \(g_j\) for \(j\ne i\); the even exponents at \(f_i,\lambda_i\) contribute zero. The \(k\) restricted rows have the invertible matrix above. It follows that fixing one core word fixes **every retained multiplier digit**.

To see the freedom of the parity equations alone, use any two colors on the \(k\) matched pairs, assigning the same color at both ends of each omitted edge and using the second color an even number of times. On the \(n-k\) unmatched core vertices give each of the three colors an odd multiplicity, possible since \(n-k\) is odd and at least three. At a core pivot the total number of unlike target colors is even, and deleting a matched edge removes an equal color. At a target the unmatched pivots contribute an even number of unlike colors and the matched pivots also contribute an even number. Give the conjugate vertices the conjugate colors. Even-valuation vertices may always be colored to pass their own parity row: among the three neighbor-color parity bits, at least one equals their sum. Thus the graph permits at least \(2^{k-1}\) target assignments before the core restrictions.

## Spherical bound and surviving divisor sums

Choose positive \(a,b\) such that
\[
 18(a\log\lambda_1+b\log\lambda_2)=2\log(dG)-\log2+o(1).
\]
The ratio of the two prime logarithms is irrational, so a finite segment of multiples of the first is arbitrarily dense modulo the second. Letting the target tend to infinity gives positive coefficients with error tending to zero. Now \(\log G=3A_0+o(A_0)\) and \(\log N=(2e+1+o(1))A_0\).

Fix a core word and the two anchor digits, giving at most \(3^7\) cells. All \(g_j\) are fixed by the parity calculation. Only the \(f_i\) remain free, of weight \(v=e/(2e+1)+o(1)\) in \(\log N\). The core and anchors alone fix only \((e-2)/(2e+1)+o(1)<1/2\). In each cell, append the free weighted triangle coordinates to the unit Mordell–Weil vector for each actual point. The squared norms are at most two. The inner product for distinct points is at most \(v-1/2+O(1/\log N)\), which tends to \(-1/[2(2e+1)]\). Nonnegativity of the squared norm of the sum bounds the cell size by an absolute constant. This proves the pointwise assertion in every division class. [Height inequality and cell bound](../../reports/Coupling%20constraints%20for%20Estimate%20A.md#half-the-logarithmic-prime-weight-gives-a-polynomial-bound)

For the lower bound on candidates, give the entire core and all retained \(g_j\) digit zero, give the anchors nonzero digits, and give exactly \(n/3\) free primes digit zero. The selected neutral primes \(T\) give distinct sums \(s=dG\prod_{i\in T}f_i^e\), with \(s^3/N=2+o(1)\) uniformly by the interval widths. The odd graph is monochromatic. At an active even pivot the odd factors contribute the quadratic symbol of the rational integer \(dG\), which is a square there by prescription. At a neutral even pivot they contribute nothing. The core word vanishes identically. For the ordinary cubic equations all off-diagonal contributions from active digits have exponent divisible by three. At each active pivot the remaining diagonal is zero because \(d\) is a local cube there, and the unit term vanishes at primes \(1\bmod9\). Thus all \(\binom n{n/3}\) sums pass the three tests. Since \(\log N\asymp n^2\), this gives the stated exponential lower bound. [Cubic row and exponent conventions](../../notes/cubic-residue-matrix.md)

The pointwise proof requires enough multiplier weight to be forced by equal core digits. When the graph has no edges the adjacency matrix has rank zero; when the core kernel has growing dimension the guaranteed common set can be too small. No bound for the occupied sums on those general fibers follows from this construction.

## A projective-line test on the square-free stratum

There is also a way to extract ternary rows directly from graph parity on a common linear kernel \(W\). At a marked or conjugate vertex \(v\), let \(l_v\in W^*\) be its signed coordinate. Its parity row is the sum over contributing neighbors \(u\) of \(\mathbf1_{(l_v-l_u)(w)\ne0}\) in \(\mathbb F_2\). Discard zero forms, identify \(l\) with \(-l\), and cancel repetitions in pairs. One may add rows over \(\mathbb F_2\) at this stage. If the remaining directions are exactly the projective points of a subspace \(U\subseteq W^*\), then every genuine word annihilates **all** of \(U\). Indeed, if evaluation at \(w\) is nonzero on the \(b\)-dimensional space \(U\), exactly \(3^{b-1}\) projective directions evaluate nontrivially. This is odd. One can impose the resulting ternary rows on \(W\) and repeat the calculation. The argument accepts the genuine ideal rows as part of the initial kernel.

Here is a square-free family using this test with \(b=2\). Take \(m\) disjoint copies of \(K_{2,4}\) on marked primes, their conjugates, and \(4m\) additional isolated rational indices. Thus \(h=10m\), and take \(3\mid m\). Prescribe a ternary kernel on the \(6m\) block coordinates whose two pivots in every block have the single common digit \(t\), and whose four other digits in block \(i\) are
\[
 t+x_i,\quad t+y_i,\quad t+x_i+y_i,\quad t+x_i-y_i .
\]
The \(4m\) isolated digits are unrestricted. This space has dimension \(6m+1\). To prescribe the cubic matrix, inject its quotient space into the coordinate-sum-zero hyperplane in \(\mathbb F_3^h\), giving a matrix with zero column sums and the required kernel. Use the project's pairwise prime-pattern theorem for this matrix and graph, putting the block primes in its low interval and the isolated primes in its high interval. Take \(m\asymp\log Y\) with suitably small implied constant. The theorem provides actual square-free \(N\) with all these prescriptions. At either pivot the projective-line test forces \(x_i=y_i=0\). This uses the quadratic graph on the ordinary cubic kernel; adding the genuine higher rows preserves the upper bound. [Prime-pattern theorem and interval definitions](residues.md#which-quadratic-graphs-and-cubic-matrices-occur-on-actual-primes)

Write \(F\) for the product of all block primes. They account for \(3/5+o(1)\) of \(\log N\). The case \(t=0\) gives \(s\ge F>(4N)^{1/3}\). Reverse each actual pair if needed to obtain \(t=1\). Every surviving pair then has the same nonneutral root at every prime of \(F\).

In fact **there is at most one unordered primitive pair**. For two distinct oriented pairs \((a,b),(a',b')\), put \(s=a+b,\ s'=a'+b'\). Their nonzero determinant \(ab'-a'b\) is divisible both by \(F\) and by \(\gcd(s,s')\), which are coprime. Both sums divide \(N/F\). Hence
\[
  |ab'-a'b|\ \ge F\gcd(s,s')\ \ge F^2ss'/N
     \ > F^2/N^{1/3}.
\]
Positivity gives \(|ab'-a'b|<N^{2/3}\), contradicting \(F>\sqrt N\). This determinant argument works at any \(N\) with a common product \(F\) of prime powers on which the two slopes agree, provided both sums divide \(N/F\) and are coprime to \(F\).

Despite this bound, the graph and ordinary cubic equations together permit at least \(\binom{4m}{10m/3}\) distinct sums in the window. Use \(t=1,\ x_i=y_i=0\) and put exactly \(10m/3\) isolated primes in \(s\). To verify the strict lower endpoint, put \(l=\log Y\). Each chosen prime has logarithm at least \(\log Y-1/(4l^2)+O(l^{-4})\), whereas each of the \(6m\) block primes has logarithm at most \(\log Y-7/(4l^2)+O(l^{-4})\). Thus \(3\log s-\log N\) is positive, and is \(O(m/l^2)=o(1)\). This candidate lower bound is for the first two tests; no dimension of the higher kernel is prescribed in this second construction.

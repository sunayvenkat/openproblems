# Higher-order coupling of the observed 3+1 saturation faces

15 November 2026. **No complete listed problem was resolved.** This round proves a local inward-coupling result at one exact noncommuting saturation model and executes one new, explicitly constrained zero-block curvature search. The latter completed all four prescribed starts without a strict negative feasible curvature value. No generic first-jet menu was rerun, and no process remains active.

## 1. What do the saved saturation profiles actually imply, and does coupling an exact model point outward?

### Takeaway

Every saved numerical endpoint has a proper-block support profile; that observation alone is not an exact reconstruction. A chosen exact rational model on one observed face has strictly negative coupling curvature in every complex \(3\times1\) direction for its fixed imaginary spectral direction, excluding this local mechanism.

### Cited Findings

- The authoritative prior endpoints and verified inequalities are [jet_facet_search.json](../Hexagon%20boundary%20jet%20attacks/jet_facet_search.json), [jet_facets.json](../Hexagon%20boundary%20jet%20attacks/jet_facets.json) and [their scope note](../Hexagon%20boundary%20jet%20attacks/jet_facets.md).
- The read-only support diagnostics are [endpoint_support_profiles.json](endpoint_support_profiles.json). The exact rational face, its full first-jet certificate, the coupling polynomial identity and the negative-definiteness certificate are [higher_order.py](higher_order.py) and [higher_order.json](higher_order.json).
- The full target remains the arbitrary-complex-normal, real-convex-hull statement in the [pinned definition](https://github.com/conjectures-io/conjectures-tasks/blob/ab3ecc93d19428ced0f14cdc467a6a075e3dd852/staged/historical-open-20261023/statements/Statements.lean). The previously checked [Hexagon 2611.00117v1](https://hexagonmath.org/pdf/2611.00117v1) treats Hermitian cones and supplies no arbitrary-normal extension.

### Inferences

At squared-entry threshold \(10^{-8}\), the 114 saved endpoints have 68 profiles of type \(3+1\), 44 of type \(2+1+1\), and two permutations. The \(3+1\) profiles have one further internal zero in their \(3\times3\) block. None has connected \(4\times4\) support at that threshold. These are numerical diagnostics, not assertions of exact zeros or uniquely determined algebraic limits.

**Exact proper-block obstruction.** Any relative unitary whose row/column support splits into blocks of order at most three satisfies MOC for every complex spectral pair. Here is a self-contained justification. At order three, complementary unitary minors show that every nonconstant coefficient in
\(\det(D_a+UD_bU^*)\) is determined by the doubly stochastic matrix \(W_{ij}=|U_{ij}|^2\). A nonnegative convex permutation decomposition of \(W\) therefore reproduces the entire determinant polynomial. Such a decomposition follows by Hall's matching argument on its positive support, subtracting the smallest matching weight and iterating. Orders one and two are simpler. Multiplying the block representations gives a convex combination of block-preserving permutations of the full matrix. Thus fixed sparse proper-block limits cannot supply a counterexample.

For a genuinely noncommuting exact model, choose
\[
 U_0=\begin{pmatrix}
 0&5/13&12/13&0\\
 0&0&0&1\\
 3/5&-48/65&4/13&0\\
 4/5&36/65&-3/13&0
 \end{pmatrix}.
\]
It is exactly unitary and lies on prior facet 5 at \(a^0=(0,1,2,3)\), \(b^0=-a^0\), with full normal
\[
 (\lambda,x,y)=(-35;\,-42,-8,8,-24;\,42,0,0,0),\qquad h=48.
\]
Its four nonzero signed permutation weights are actually positive:
\[
 w_{2413}=9/169,\quad w_{2431}=16/169,\quad
 w_{3412}=1296/4225,\quad w_{3421}=2304/4225.
\]
They sum to one and all four vertex jets saturate the stated facet. They also give a global determinant representation for this fixed \(U_0\), independently of the spectra.

**The new coupling formula.** Reorder the isolated row/column last and write
\[
 A=A_3\oplus\alpha,\quad B_0=B_3\oplus\beta,\quad
 M=A_3+B_3,\quad s=\alpha+\beta,\quad T=\beta I-B_3.
\]
For
\[
 K=\begin{pmatrix}0&v\\-v^*&0\end{pmatrix},\qquad B_\delta=e^{\delta K}B_0e^{-\delta K},
\]
direct determinant multilinearity gives, without any invertibility assumption,
\[
 \det(A+B_\delta)=s\det M+\delta^2v^*Qv+O(\delta^4),
\]
\[
 Q=\frac{s}{2}\{T\operatorname{adj}M+\operatorname{adj}M\,T\}
 -(\det M)T-T\operatorname{adj}M\,T. \tag{1}
\]
The determinant is even in \(\delta\): conjugating by \(\operatorname{diag}(I_3,-1)\) reverses \(K\). Rational Cayley coupling
\((I+\delta K)(I-\delta K)^{-1}\) has the same second-order sign, with coefficient \(4v^*Qv\). The checker independently verifies this coefficient at complex spectra using determinant column multilinearity.

For the exact model above, take \(a=a^0+i\varepsilon x\), \(b=b^0+i\varepsilon y\) and support \(\zeta_\varepsilon=\lambda-i/\varepsilon\). Let \(Q(t)\) be (1) with real perturbations \(a^0+tx,b^0+ty\). The coupling support matrix tends, as \(\varepsilon\to0\), to
\[
 C=\lambda Q(0)+Q'(0)
 =\begin{pmatrix}
 -171264/4225&432/169&1728/169\\
 432/169&-326967/4225&576/25\\
 1728/169&576/25&-103008/4225
 \end{pmatrix}.
\]
Its leading principal minors are
\[
 -171264/4225,\quad 55881036288/17850625,\quad
 -812375986176/17850625.
\]
Sylvester's criterion proves strict negative definiteness. This controls every complex \(v\), not a sampled direction.

Consequently this fixed spectral direction admits no sufficiently small outward cross-coupling at this \(U_0\). The support function extends analytically through \(\varepsilon=0\), since the imaginary determinant is divisible by \(\varepsilon\). Compactness of \(\|v\|=1\), strict negative definiteness and the even \(O(\delta^4)\) remainder give a uniform small neighborhood in \(\varepsilon,\delta\) where the support decreases from its uncoupled value. That uncoupled value already lies in the full scalar hull by the four positive weights.

### Gaps

- This is one exact model and one fixed spectral direction, not an obstruction for the whole observed face or all higher-order perturbations.
- The numerical endpoint profiles are not exact algebraic reconstructions. No negative rational first-jet approximation was called an exact saturator.

## 2. Does the zero-block construction give a genuinely complete counterexample criterion?

### Takeaway

Yes. Setting the two isolated eigenvalues to zero exposes a particularly simple sufficient condition: all 18 nonpreserving scalar products must lie in a closed half-plane, while a rank-three adjugate expression must have a negative Rayleigh value. An exact instance would give a full finite counterexample after rational unitary coupling.

### Cited Findings

- The zero-block polynomial identity and singular-matrix controls are in [higher_order.py](higher_order.py).
- The new constrained implementation and derivative/direct-adjugate controls are [zero_block_search.py](zero_block_search.py) and [zero_block_checks.json](zero_block_checks.json). They do not import or rerun an old optimization menu.
- The independent [review_circle_zero_block.md](review_circle_zero_block.md) checks the coefficient and exposure criterion separately; [its polynomial checker](review_circle_zero_block.py) and [results](review_circle_zero_block_checks.json) independently verify the three-plus-one identity without an invertibility assumption. The reviewer also inspected the objective sign, complete 18 constraints, complex-direction derivative and finite-coupling verification branch.

### Inferences

Fix the real rational unitary
\[
 U_3=\begin{pmatrix}0&5/13&12/13\\3/5&-48/65&4/13\\
 4/5&36/65&-3/13\end{pmatrix},
\]
and set
\[
 A=\operatorname{diag}(a_1,a_2,a_3,0),\qquad
 B_0=(U_3\operatorname{diag}(b_1,b_2,b_3)U_3^*)\oplus0.
\]
There is no centering or additive gauge here: both isolated eigenvalues are fixed zero. Six permutation products vanish. The other 18 are
\[
 z_{ij,\tau}=a_i b_j\prod_{k\ne i}(a_k+b_{\tau(k)}),
\]
where \(\tau\) bijects the two remaining indices to the two remaining column indices. If every \(\Re z_{ij,\tau}\ge0\), then the functional \(\zeta=-1\) exposes zero in the full scalar hull.

At \(s=\alpha+\beta=0\), (1) simplifies polynomially to
\[
 Q=B_3\operatorname{adj}(A_3+B_3)A_3. \tag{2}
\]
This remains valid for singular \(A_3+B_3\). If a complex direction \(v\) has
\[
 \Re(v^*Qv)<0,
\]
the rational Cayley coupling gives
\(\Re\det(A+B_\delta)=4\delta^2\Re(v^*Qv)+O(\delta^4)<0\)
for small \(\delta\ne0\). Thus its negative real part strictly exceeds every one of the 24 scalar vertex scores, a complete MOC counterexample. Exact finite-\(\delta\) verification is decisive even if rational reconstruction slightly changes a half-plane constraint.

For fixed real \(U_3\), \(B_3\) and \(M\) are complex symmetric. The identity
\[
 B_3\operatorname{adj}M\,A_3
 =A_3\operatorname{adj}M\,B_3
 =(\det M)A_3-A_3\operatorname{adj}M\,A_3
\]
shows \(Q=Q^\top\). Hence its Hermitian part is the real symmetric matrix \(\Re Q\). A real \(v\) already attains its least eigenvalue; the implemented explicit complex \(v\) adds harmless redundancy.

The smooth objective is \(-\Re(v^*Qv)\), with all six complex spectral values and all three complex coordinates of \(v\) free, subject to
\[
 \|a\|^2+\|b\|^2=6,\quad \|v\|^2=1,\quad
 \Re z_{ij,\tau}\ge \text{floor}.
\]
The fixed-support products provide analytic derivatives through omitted factors. Their coefficients in the quadratic form in \(v\) are precomputed Hermitian matrices. Independent direct adjugates recover (2), including a singular \(M\) whose adjugate is nonzero. All 18 variable derivatives and exposure-constraint Jacobians passed; maximum objective-gradient discrepancy was \(1.933\times10^{-10}\). No inverse of \(M\) is used.

### Gaps

- The half-plane condition is sufficient for this origin-exposure route, not a necessary formulation of unrestricted MOC.
- The fixed unitary and any positive search floor restrict the search. A failed menu cannot imply universal nonnegative curvature.

## 3. What did the single bounded conditional search actually find?

### Takeaway

The four-case menu finished without a strict negative feasible value. Zero-floor endpoints have two-dimensional numerical null spaces rather than all-flat projected payoffs or collapsed spectra. These numerical observations establish no universal theorem.

### Cited Findings

- Complete starts, final points, numerical feasibility, solver statuses and recorded best points are in [zero_block_search.json](zero_block_search.json); additional read-only eigenvalue and basis diagnostics are [zero_block_diagnostics.json](zero_block_diagnostics.json).
- The approved script exited zero in 2.67 seconds. Recorded optimization time was 0.158 seconds for 490 objective evaluations; all four cases finished and none was unvisited. — [terminal record](zero_block_search.json).

### Inferences

Four fixed feasible complex starts used distinct positive spectral magnitudes and distinct small phases. The first two imposed floor \(10^{-4}\); the last two used floor zero. Each SLSQP run allowed 400 iterations, under one 90-second overall cap. All real coordinates remained free within norm-radius boxes. No additional starts, unitary sweep or generic full-MOC restart followed.

| Case | Search floor | Final direct \(\Re(v^*Qv)\) | Best recorded within numerical feasibility tolerance |
|---:|---:|---:|---:|
| 0 | \(10^{-4}\) | \(1.0000000\times10^{-4}\) | \(1.0000000\times10^{-4}\) |
| 1 | \(10^{-4}\) | \(1.0000080\times10^{-4}\) | \(9.9998596\times10^{-5}\) |
| 2 | \(0\) | \(3.33\times10^{-16}\) | \(-4.02\times10^{-15}\) |
| 3 | \(0\) | \(5.15\times10^{-15}\) | \(5.15\times10^{-15}\) |

All four solvers returned status zero. Numerical feasibility allowed exposure residual \(10^{-8}\) and norm residual \(10^{-7}\); it is not exact feasibility. In particular case 2's best apparent negative value has a simultaneous vertex half-plane violation \(-5.46\times10^{-15}\), and case 1's best allowed point misses its positive floor by \(3.24\times10^{-9}\). Neither is an exact counterexample. No point crossed the predeclared \(-10^{-10}\) reconstruction trigger, and no exact scalar candidate was generated.

The two zero-floor endpoints do not have all 18 projected payoffs flat: their largest real vertex magnitudes are about \(0.0102\) and \(0.3864\). Neither spectrum collapses: the squared norms are respectively \((1.818,4.182)\) and \((3.091,2.909)\), with positive centered variances. Instead, \(\Re Q\) has eigenvalues approximately \((0,0,0.00871)\) and \((0,0,0.13939)\), within numerical error; ten exposure constraints are active at tolerance \(10^{-8}\). Their chosen \(v\) has first-coordinate squared magnitude below \(2\times10^{-15}\). These are boundary/null-direction outcomes, not proof that no other conditional point can have negative curvature.

### Gaps

- No strict exact origin exposure with negative curvature was obtained. The implemented rational finite-coupling branch was not triggered by a validated candidate.
- Neither the four local runs nor the exact local exclusion for facet 5 proves a universal inequality or settles the full catalogue entry.
- **The full objective remains unmet.** All computations are terminal, and this expressly bounded higher-order round ends here.

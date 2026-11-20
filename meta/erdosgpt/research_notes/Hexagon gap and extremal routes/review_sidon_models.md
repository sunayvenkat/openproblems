# Independent review of the Sidon cusp and quantile models

15 November 2026. **The analytic model and ordinary-integer quantile construction are valid with the endpoint and normalization details below. No Sidon realization, full divergence theorem, or solution of Erdős 153 follows.** This review uses mathematical proofs, not a new numerical scan; no process or solver was launched.

## 1. Are the weak-limit scaling and every-κ cusp compatible with the stated Sidon constraints?

### Takeaway

Yes. The exact necessary L2 bound is ||f||₂²≤κ when D/n²→κ. For every κ>1, the stated cusp can satisfy it, have bounded correlation and autoconvolution, and still have a finite reciprocal-autoconvolution integral. Its leading endpoint constant is correct.

### Cited Findings

- The [live target](https://conjectures.io/problems/erdos153-erdos-153) asks for divergence of the average squared consecutive gaps in the distinct sumset of every growing finite strong Sidon set. The model in [sidon_gaps.md](sidon_gaps.md) explicitly does not assert Sidon realizability.
- [Liu's corrected primary note](https://leon2k2k2k.github.io/assets/pdf/erdos/erdos153.pdf), Theorem 2 and Remark 3, proves divergence for D=(1+o(1))n² and leaves the fixed-ratio regime above one open. Its Lemma 5 gives the exact disjoint-interval localization inequality used in Question 2.
- [Tomar's primary Hexagon paper](https://hexagonmath.org/pdf/2611.00395v1), Theorem 1.1 and Corollary 1.2, concerns a lower bound on an autoconvolution peak and the large-generalized-multiplicity Sidon asymptotic. It does not state a divergence theorem for the reciprocal of local sumset density or a fixed-strong-Sidon realization theorem.

### Inferences

**Scaling audit.** Translate each Sidon set A_n into [0,D_n], with |A_n|=n and D_n/n²→κ, and put
\[
\mu_n=\frac1n\sum_{a\in A_n}\delta_{a/D_n}.
\]
Strong Sidon uniqueness implies that every nonzero ordered difference a−b occurs at most once. For an interval I, the number of such integer differences in D_nI is at most D_n|I|+O(1); at most n diagonal pairs must be added. Dividing by n², passing to a weakly convergent subsequence, and applying the open-interval form of weak convergence gives
\[
\nu:=\mu*\widetilde\mu\le\kappa\,dx. \tag{1}
\]
There is no missing factor two: an interval on the positive axis counts positive ordered differences, not both signs.

For \(\phi_\varepsilon=\varepsilon^{-1}1_{[0,\varepsilon]}\), its autocorrelation is nonnegative with integral one. Therefore
\[
\|\mu*\phi_\varepsilon\|_2^2
=\int(\phi_\varepsilon*\widetilde\phi_\varepsilon)\,d\nu
\le\kappa.
\]
The smoothed measures have common bounded support. Weak L2 compactness and convergence against continuous test functions identify their limit with μ. Thus μ=f dx, f≥0, supported in [0,1], with integral one and
\[
\boxed{\|f\|_2^2\le\kappa.} \tag{2}
\]
Conversely, (2) already implies the pointwise correlation bound (1) by Cauchy–Schwarz. Consequently these are not two independent restrictions. It also implies \(0\le f*f\le\kappa\).

**The cusp.** Let 0<α<1/2, let Bα=B(1−α,1−α), and set
\[
f_\alpha(x)=c_\alpha[x(1-x)]^{-\alpha}1_{(0,1)}(x),\qquad c_\alpha=B_\alpha^{-1}.
\]
The beta integrals give its mass one and
\[
\|f_\alpha\|_2^2=
\frac{B(1-2\alpha,1-2\alpha)}{B(1-\alpha,1-\alpha)^2}.
\]
Dominated convergence on any fixed α-range bounded away from 1/2 shows that this tends to one as α↓0. Thus for every prescribed κ>1 some positive α has norm squared below κ. Its endpoint singularity does not invalidate L2 integrability.

Write gα=fα*fα. For 0<s≤1, substitution x=su gives
\[
\frac{g_\alpha(s)}{s^{1-2\alpha}}
=c_\alpha^2\int_0^1
 [u(1-u)]^{-\alpha}
 [(1-su)(1-s+su)]^{-\alpha}\,du.
\]
As s↓0 the second bracket tends to one and is uniformly bounded for s≤1/2. The limit is cα²Bα=cα. Thus the stated asymptotic
\[
g_\alpha(s)\sim c_\alpha s^{1-2\alpha}
\]
has the correct constant. Reflection about one gives gα(2−s)=gα(s).

There is also a convenient explicit bound on the entire left half: the last bracket is at least one, so
\[
g_\alpha(s)\ge c_\alpha s^{1-2\alpha}\qquad(0<s\le1).
\]
Therefore
\[
\boxed{\quad I_\alpha:=\int_0^2\frac{ds}{g_\alpha(s)}
\le\frac{B(1-\alpha,1-\alpha)}{\alpha}<\infty.\quad} \tag{3}
\]
L2 translation continuity makes gα continuous, Cauchy–Schwarz bounds it by ||fα||₂²≤κ, and the displayed lower bound proves positivity throughout the interior. All Fourier correlation-positivity and convolution-square identities hold because these are actual convolutions of the nonnegative density fα.

Under Tomar's scaling F(x)=2f(2x+1/2), one has (F*F)(t)=2g(2t+1) and mass one. Hence its peak bound gives only ||g||∞≥0.6685. It does not contradict the cusp or imply that Iα is infinite.

### Gaps

- Nothing in (1)–(3) proves that fα is an empirical weak limit of actual dense Sidon sets.
- Even such a weak realization would not control fine-scale sumset holes, so it would not by itself refute the gap conjecture.
- The accepted barrier is against using only the displayed support, mass, L2/correlation, Fourier-square, and reciprocal-integral conditions to force divergence. It is not a claim that every possible continuous argument fails.

## 2. Does the localization inequality have the correct factor, and do the quantiles survive endpoints and integer rounding?

### Takeaway

Yes. The localization factor is 4κ². Defining the endpoint quantiles explicitly and proving their absolute continuity makes the gap estimate rigorous. The rounding error is uniformly bounded after averaging and cannot merge points.

### Cited Findings

- [Liu, Lemma 5 and its proof](https://leon2k2k2k.github.io/assets/pdf/erdos/erdos153.pdf), proves
  \(\sum d_i^2\ge\sum_j|I_j|^2/(|T\cap I_j|+1)\)
  for disjoint intervals inside the span of an arbitrary finite ordered real set T. It handles clipped gap pieces directly; no assumption of microscopic density is needed.
- The quantile construction and its claimed uniform bound appear in [sidon_gaps.md](sidon_gaps.md). They are reviewed as assertions about ordinary integer sets.

### Inferences

**Localization scaling.** The uniform probability measure on the distinct sumset has the same weak limit g=f*f as the ordered-pair measure: off-diagonal sums receive twice the ordered weight, while the n diagonal sums have total ordered mass 1/n. With t=n(n+1)/2, D/t→2κ. For a fixed disjoint interval partition I_j of [0,2], the exact localization inequality gives
\[
Q(A_n)\ge \frac{D_n^2}{t_n^2}
 \sum_j\frac{|I_j|^2}{m_{j,n}/t_n+1/t_n},
\]
where m_{j,n} counts sumset points in D_nI_j. Weak convergence is legitimate at partition boundaries because g dx has no atoms. Thus
\[
\liminf Q(A_n)\ge4\kappa^2
 \sum_j\frac{|I_j|^2}{\int_{I_j}g}. \tag{4}
\]
Zero denominators give the extended infinite value. For refining dyadic partitions the sum is \(\int1/E(g\mid\mathcal P)\). Jensen bounds it above by \(\int1/g\), while almost-everywhere convergence of the conditional averages and Fatou give the reverse limit inequality. Thus the extended reciprocal-integral bound follows, without exchanging a microscopic scale with n.

**Endpoints and differentiability.** Let H(s)=∫₀ˢgα, and define its continuous inverse q on [0,1] with q(0)=0 and q(1)=2. On the open interval q is C1 and q′=1/gα(q). Change of variables gives
\[
\int_0^1q'(u)^2\,du=I_\alpha<\infty.
\]
For completeness, integrate q′ first on compact subintervals. Letting their endpoints approach 0 and 1 shows ∫q′=2, and q(v)−q(u)=∫ᵤᵛq′ also at the endpoints. Thus q is absolutely continuous on the closed interval, indeed in W1,2. There is no finite-derivative assumption at 0 or 1.

Let G=||gα||∞. The CDF bound H(y)−H(x)≤G(y−x) implies
\[
q(v)-q(u)\ge(v-u)/G
\]
for all endpoint-inclusive 0≤u<v≤1. Choose a fixed L≥G, and set
\[
x_i=Lm\,q(i/m),\qquad T_i=\lceil x_i\rceil,\quad 0\le i\le m.
\]
Then x_{i+1}−x_i≥L/G≥1, hence T_{i+1}−T_i≥1 even when a value is an integer. All m+1 ceilings are distinct. The endpoints are exactly T0=0 and Tm=ceil(2Lm).

Writing ε_i=ceil(x_i)−x_i∈[0,1),
\[
T_{i+1}-T_i=Lm\,\Delta_iq+\varepsilon_{i+1}-\varepsilon_i
\le Lm\,\Delta_iq+1.
\]
Cauchy–Schwarz on each quantile interval gives
\[
\sum_i(\Delta_iq)^2\le I_\alpha/m.
\]
Consequently the slightly sharper bound is
\[
\frac1{m+1}\sum_i(T_{i+1}-T_i)^2
\le\frac{2m}{m+1}(L^2I_\alpha+1)
\le2L^2I_\alpha+2. \tag{5}
\]
This includes all discretization errors, including the last rounded endpoint. The measure convergence means explicitly
\[
\frac1{m+1}\sum_i\delta_{T_i/(Lm)}
\ \Longrightarrow\ g_\alpha(s)\,ds;
\]
it follows from Riemann sums for the continuous inverse q and rounding errors at most 1/(Lm).

An actual sumset starting at zero has an even endpoint, while ceil(2Lm) need not be even. This is not an error for the stated ordinary-integer model. If one wants that additional necessary endpoint property, take D_m=ceil(Lm) and replace x_i by D_mq(i/m). Then T0=0, Tm=2D_m, distinctness remains valid, and (5) is replaced by the uniform bound 2(L+1)²Iα+2. This modification still supplies no Sidon realization.

Finally, the scale can be made consistent with the original κ: restrict m+1 to the triangular values n(n+1)/2 and choose L=2κ, which is allowed since G≤κ. Then D_m/n²→κ. Thus neither cardinality nor the elementary even-span condition defeats this model; the missing condition is that the points actually arise as pair sums of a strong Sidon set.

### Gaps

- The conclusion of (5) concerns T_m alone. It does not exhibit A_m with A_m+A_m=T_m.
- The optional even-endpoint version is a harmless strengthening of the ordinary point model, not a new additive construction.
- No computer run is offered as a substitute for the analytic proof. No active process exists.

## 3. Does discrete Sidon uniqueness currently supply a uniform cap excluding small α?

### Takeaway

The direct interval/difference packing constraints do not give such a cap: they reproduce the L2-scale restrictions already satisfied by α<1/2. No additional theorem or argument excluding the cusp was established in this focused review.

### Cited Findings

- The [primary corrected note](https://leon2k2k2k.github.io/assets/pdf/erdos/erdos153.pdf) explicitly leaves the fixed intermediate-diameter regime open. The larger scope of its result cannot be assumed.
- [sidon_gaps.md](sidon_gaps.md) correctly marks its translated-block and uniform-host observations as restrictions on those particular assemblies, rather than exclusions of every Sidon family. It also explicitly retains fine-scale gap control as a separate missing requirement.

### Inferences

For a macroscopic interval I of length ℓ, the normalized Sidon local-count constraint is
\[
\mu(I)\le\sqrt{\kappa\ell}.
\]
It follows at once from (2). Applying the same difference-packing argument to the restricted measure also gives \(\int_I f^2\le\kappa\), consistent with the global bound. Dividing the mass estimate by ℓ gives a local-average bound of order ℓ^−1/2, not a uniform L∞ cap.

The cusp has endpoint mass of order ℓ^(1−α). Since 1−α>1/2, that mass is smaller than the permitted square-root scale as ℓ↓0. Thus interval packing does not exclude it. Counting distinct cross-differences between separate windows is likewise already controlled by the bounded correlation measure in (1). This observation concerns these particular counting relaxations; it is not a proof that all discrete consequences reduce to (1).

A bounded-gap-energy sequence would need information stronger than weak convergence. An o(D)-length hole can vanish in the weak limit while its squared-gap contribution is unbounded. Conversely, the quantile construction proves that the displayed analytic conditions plus integrality of the sum-point set are consistent with bounded energy. It establishes neither side of the real Sidon realization question.

The reviewed safe common-host digit construction has the claimed overhead: with radix 2H+1, low-digit sums cannot carry, so Sidon label sums identify the unordered block pair and the common Sidon host identifies the actual points. Since nonempty blocks occupy labels of span Ω(m²), the assembled diameter is Ω(Hm²). If H is comparable to the squared total cardinality, the diameter ratio grows as Ω(m²). This does not bound arbitrary correlated block constructions. Likewise, dominated subsets or bounded lifts of an equidistributed host have bounded limiting densities under the stated comparability assumptions; that is a conditional host-family observation.

### Gaps

- No uniform density cap for all Sidon weak limits at fixed κ>1 was proved or located in this review. No absence theorem is claimed.
- No actual Sidon set sequence realizing the cusp and satisfying the full-range gap bound was constructed.
- The accepted result is a precise barrier/model and proof audit. **Erdős 153 remains unresolved; nothing here excludes a genuine complete proof or supplies a counterexample.**

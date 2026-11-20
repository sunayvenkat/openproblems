# Erdős153: Sidon sumset gap energy and the Tomar autoconvolution framework

**The full target remains unresolved.** No new complete proof of universal divergence, and no sequence of Sidon sets with uniformly bounded mean squared sumset gaps, was obtained. The analytic models below are explicitly not Sidon realizations. They show why the inspected continuous framework needs an additional discrete construction or obstruction.

## What is the exact target, and what has already been proved?

### Takeaway

The problem asks for divergence uniformly over all finite strong Sidon sets of increasing size. The large-diameter regime and the asymptotically minimum-diameter regime are already covered; a possible bounded-energy counterexample would have to lie at a fixed intermediate diameter ratio and have nonuniform endpoint behavior.

### Cited Findings

- For a finite Sidon set \(A\subseteq\mathbb N\), order \(A+A=\{s_1<\cdots<s_t\}\). The live conjecture is that
  \[
  Q(A)=\frac1t\sum_{i=1}^{t-1}(s_{i+1}-s_i)^2\longrightarrow\infty
  \qquad\text{as }|A|\longrightarrow\infty.
  \]
  The pinned source defines \(f(n)\) as the infimum of this quantity over all \(n\)-element Sidon sets and asks whether \(f(n)\to\infty\). The Sidon convention distinguishes all unordered pairs, including diagonal pairs, so \(t=n(n+1)/2\). The live page remains open and lists an earlier contribution covering small values and the classical asymptotic lower bound16. — [live153](https://conjectures.io/problems/erdos153-erdos-153), [pinned153](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/153.lean).
- The original paper states exactly this question in Section12, Problem2, printed p.345. Its sumset boundary theorem and its largest-gap theorem do not assert divergence of this average. The relevant statement was read on the institutional scan, not inferred from an abstract. — [Erdős–Sárközy–Sós, *On Sum Sets of Sidon Sets, I*, JNT47 (1994), 329–347](https://real.mtak.hu/110604/1/1-s2.0-S0022314X84710407-main.pdf).
- Yu Leon Liu's corrected note proves \(Q(A_n)\to\infty\) when \(\operatorname{diam}(A_n)=(1+o(1))|A_n|^2\). It uses Pikhurko's uniformity lemma, triangular sumset density, and a disjoint-window Cauchy–Schwarz localization inequality. Remark3 explicitly leaves the case \(\liminf\operatorname{diam}(A_n)/|A_n|^2>1\) open. All three pages, including the localization proof and the order of limits, were read. The old URL redirects to the canonical file below. — [Liu, corrected note, May20,2026](https://leon2k2k2k.github.io/assets/pdf/erdos/erdos153.pdf).
- A fresh quantitative distribution theorem also has a near-optimal hypothesis: Carter–O'Bryant–Tao require \(D\le n^2-bn^{3/2}\) with \(b\) fixed; its error constants depend on \(b\). This is not a theorem for \(D=\kappa n^2\), \(\kappa>1\) fixed, obtained by substituting an \(n\)-dependent \(b=-(\kappa-1)\sqrt n\). — [*On the diameter and distribution of Sidon sets*, arXiv2610.36207, Section1.3 and the uniform-distribution theorem](https://arxiv.org/html/2610.36207v1).
- Ruzsa's primary publisher page records constructions with largest sumset gap \(O(N^{1/3})\) throughout the range, or \(O(\log N)\) inside one subinterval of length \(cN\). Neither assertion states bounded full-range mean square gaps. — [Ruzsa, *Sumsets of Sidon sets*, Acta Arith.77 (1996),353–359](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/77/4/109059/sumsets-of-sidon-sets).

### Inferences

For \(n\ge2\), by translation assume \(\min A=0\), and put \(D=\max A\). Since the sumset span is \(2D\), Cauchy–Schwarz gives the exact inequality
\[
Q(A)\ge\frac{4D^2}{t(t-1)}\sim16\left(\frac D{n^2}\right)^2.
\]
Thus \(D/n^2\to\infty\) forces divergence. This is an elementary previously observed reduction, not a new solution. Along any bounded-energy sequence one can pass to a subsequence with \(D/n^2\to\kappa<\infty\); the classical Sidon bound gives \(\kappa\ge1\). The remaining case is fixed \(\kappa>1\), since the corrected near-optimal result covers \(\kappa=1\).

A single large gap does not settle the target. For example, a gap of size \(c\log n\) contributes only \(O((\log n)^2/n^2)\) to \(Q\). Likewise, a theorem giving a good gap bound only on a central subinterval leaves both ends and all unexamined gaps uncontrolled.

### Gaps

- No independently checked primary file for the stronger Kapoor partial claim mentioned by a secondary catalogue was located. Its reported scope is not used as a proved ingredient here. The earlier withdrawn universal argument based on a retracted shifted-intersection bound is also not used.
- Ruzsa's introduction and publisher statements were accessible, but direct full-paper retrieval encountered an anti-bot page. No audit of its interior construction is claimed, and no extension of that construction is asserted.
- Exact small cases and the constant16 are already known and do not meet the full-goal requirement.

## What does Hexagon2611.00395 actually give, and can Fourier positivity close the gap?

### Takeaway

The Hexagon paper gives a stronger lower bound for the peak of an autoconvolution. The natural gap-energy lower bound instead depends on the reciprocal of its local mass. For every fixed \(\kappa>1\), an explicit endpoint cusp satisfies the basic Sidon weak-limit correlation constraints and has a finite reciprocal-convolution integral, so those continuous constraints alone do not force divergence.

### Cited Findings

- Tomar defines the first constant through
  \[
  \sup_{|t|\le1/2}(F*F)(t)\ge C_1
  \left(\int_{-1/4}^{1/4}F\right)^2
  \quad(F\ge0),
  \]
  and proves \(C_1\ge1.337\). The finite reduction minimizes the maximum of quadratic averages of bin masses; the new bound uses spatial subdivision and exact certificates. The signed theorem gives the strict peak bound \(4/3\) for nonzero-integral signed functions supported in that interval. Its generalized-Sidon corollary concerns the large-multiplicity asymptotic constant and uses ordered representation counts. — [Tejasvi Singh Tomar, *Certified lower bounds for the first and the signed third autocorrelation constants*, Theorems1.1,1.3, Corollary1.2 and Section2](https://hexagonmath.org/pdf/2611.00395v1).
- The inspected dense-Sidon transference theorem goes from an existing dense Sidon set to arithmetic structure or a dense model. It does not assert that every chosen \(L^2\) density is realizable as a dense-Sidon weak limit. — [Sean Prendiville, *Solving equations in dense Sidon sets*, introduction and modelling sections](https://eprints.lancs.ac.uk/181541/1/Dense_Sidon_Sets_revision1.pdf).

### Inferences

**Exact necessary correlation condition.** Let \(A_n\subseteq[0,D_n]\) be Sidon, with \(|A_n|=n\) and \(D_n/n^2\to\kappa\). Define the empirical probability measure
\[
\mu_n=\frac1n\sum_{a\in A_n}\delta_{a/D_n}.
\]
Distinct nonzero ordered differences are distinct integers. For each fixed interval \(I\), their number with \((a-b)/D_n\in I\) is at most \(D_n|I|+O(1)\), plus at most \(n\) diagonal pairs. Consequently, every weak limit \(\mu\) satisfies
\[
\mu*\widetilde\mu\le\kappa\,dx.
\]
Convolving \(\mu\) with a compact approximate identity and applying this bound gives a uniform \(L^2\) bound; hence \(\mu=f\,dx\) with \(f\ge0\), support in \([0,1]\), integral1, and
\[
\|f\|_2^2\le\kappa.
\]
One way to justify the last step is to take \(\phi_\epsilon=\epsilon^{-1}1_{[0,\epsilon]}\). Its autocorrelation is nonnegative and has integral1, so
\(\|\mu*\phi_\epsilon\|_2^2
=\langle\mu*\widetilde\mu,\phi_\epsilon*\widetilde\phi_\epsilon\rangle\le\kappa\).
Weak compactness in \(L^2\) identifies the limit with \(\mu\).

Put \(g=f*f\). Diagonal sums have normalized mass \(1/n\), so the uniform measure on the distinct sumset has the same weak limit \(g\,dx\). For any fixed finite partition by disjoint intervals \(I_j\subseteq[0,2]\), the localization inequality gives
\[
\liminf Q(A_n)\ge4\kappa^2\sum_j
\frac{|I_j|^2}{\int_{I_j}g}.
\]
By refinement this corresponds to the extended lower bound
\[
\liminf Q(A_n)\ge4\kappa^2\int_0^2\frac{ds}{g(s)}.
\]
The finite-partition form suffices for the divergence argument and avoids any unsupported exchange of microscopic and macroscopic limits. If \(f\) is bounded near the left endpoint, then \(g(s)\ll s\) there and the inverse integral diverges. This recovers the mechanism in the known uniform case.

**An explicit obstruction for every \(\kappa>1\).** For \(0<\alpha<1/2\), define
\[
f_\alpha(x)=\frac{[x(1-x)]^{-\alpha}}{B(1-\alpha,1-\alpha)}
\quad(0<x<1),
\]
and zero elsewhere. This is a probability density, and
\[
\|f_\alpha\|_2^2=
\frac{B(1-2\alpha,1-2\alpha)}{B(1-\alpha,1-\alpha)^2}
\longrightarrow1\qquad(\alpha\downarrow0).
\]
For any prescribed \(\kappa>1\), choose \(\alpha>0\) small enough that this norm squared is at most \(\kappa\). Cauchy–Schwarz then gives both
\[
0\le f_\alpha*\widetilde f_\alpha\le\kappa,
\qquad 0\le g_\alpha=f_\alpha*f_\alpha\le\kappa.
\]
Writing \(c_\alpha=B(1-\alpha,1-\alpha)^{-1}\), substitution \(x=su\) shows
\[
g_\alpha(s)\sim c_\alpha s^{1-2\alpha}
\quad(s\downarrow0).
\]
Symmetry gives the same behavior at2. The convolution is strictly positive on the interior and bounded below on compact interior intervals. Therefore
\[
\int_0^2\frac{ds}{g_\alpha(s)}<\infty.
\]
It also has all the basic Fourier positivity and square-root identities automatically:
\[
\widehat{f_\alpha*\widetilde f_\alpha}=|\widehat f_\alpha|^2\ge0,
\qquad \widehat g_\alpha=\widehat f_\alpha^{\,2}.
\]
Thus adding these identities does not exclude the cusp. They cannot by themselves resolve any of the fixed ratios \(\kappa>1\).

Tomar's peak theorem is consistent with this example. Under the rescaling \(F(x)=2f(2x+1/2)\), its support has length \(1/2\), its integral is1, and \(\|F*F\|_\infty=2\|f*f\|_\infty\). The new bound consequently gives \(\|f*f\|_\infty\ge0.6685\) on support \([0,1]\). It supplies neither a lower density near an endpoint nor divergence of the inverse integral. Its large-\(g\) generalized-Sidon asymptotics cannot be substituted as a fixed-\(g=2\) asymptotic theorem for the strong-Sidon target.

**A discrete gap model, not a Sidon sumset.** This compatibility can be made concrete without claiming Sidon realizability. Let \(q\) be the quantile function of \(g_\alpha\), \(G=\|g_\alpha\|_\infty\), and choose \(L\ge G\). For \(m\ge1\), put
\[
T_m=\{\lceil Lm\,q(i/m)\rceil:0\le i\le m\}.
\]
Since \(q'\ge1/G\), consecutive unrounded values differ by at least1, so all \(m+1\) integers are distinct. Also
\[
\sum_{i=0}^{m-1}\bigl(q((i+1)/m)-q(i/m)\bigr)^2
\le\frac1m\int_0^1 q'(u)^2\,du
=\frac1m\int_0^2\frac{ds}{g_\alpha(s)}.
\]
Rounding increases each gap by at most1, yielding
\[
\frac1{m+1}\sum_{i=0}^{m-1}(T_{m,i+1}-T_{m,i})^2
\le2L^2\int_0^2\frac{ds}{g_\alpha(s)}+2.
\]
These are actual integer point sets of linear span and uniformly bounded gap energy, converging to the desired convolution density. **There is no proof here that \(T_m=A_m+A_m\) for Sidon \(A_m\).** The construction is an obstruction to a purely continuous proof strategy, not a counterexample to153.

### Gaps

- No theorem realizing every compactly supported \(L^2\) density satisfying the correlation cap as a dense-Sidon weak limit was found in the targeted primary search. No converse is assumed. This is a statement of the investigation's limits, not a claim to have classified all possible Sidon limits.
- Even such a weak realization would not suffice for a counterexample: an \(o(D)\)-length hole can cause unbounded squared-gap energy while disappearing in the weak limit. One needs a genuine Sidon construction and uniform fine-scale gap control simultaneously.
- The inspected Tomar statements and finite reduction were read, but its large computational certificates were not rerun. Even granting its theorems, the missing bridge remains.

## Can a variable-density algebraic or coalescing-block construction supply the missing realization?

### Takeaway

The natural safe constructions preserve Sidonness by retaining an existing uniform host or by separating block labels. The former cannot create an unbounded endpoint density at bounded diameter ratio, while the straightforward latter construction incurs increasing diameter overhead. No construction avoiding both losses was found.

### Cited Findings

- The standard near-optimal cyclic constructions are among the sources behind the known uniform dense regime; the corrected note explicitly gives Bose–Chowla examples and invokes the relevant uniformity theorem. — [Liu, footnote1 and Lemma4](https://leon2k2k2k.github.io/assets/pdf/erdos/erdos153.pdf).
- The primary dense-Sidon modelling work establishes useful forward implications for equations with at least five variables; it does not construct Sidon sets with prescribed unbounded endpoint density and controlled pair-sum gaps. — [Prendiville, Theorem1.1 and Sections2,5](https://eprints.lancs.ac.uk/181541/1/Dense_Sidon_Sets_revision1.pdf).

### Inferences

**Translated copies fail.** If a block contains distinct \(a,b\), two different translated copies give
\[
(a+t_1)+(b+t_2)=(b+t_1)+(a+t_2).
\]
Unless the two unordered pairs collapse to the same points, this violates Sidonness. In particular, disjoint translates of one block cannot be freely superposed to shape a cusp.

**Safe common-host digit labels cost too much in the straightforward model.** Partition a Sidon host \(B\subseteq[0,H]\) into \(m\) nonempty blocks. Let \(u_1,\ldots,u_m\) themselves form a Sidon set of nonnegative integer labels, and use
\[
A=\bigcup_j\{(2H+1)u_j+b:b\in B_j\}.
\]
Digit separation first identifies the unordered label pair; the host Sidon property then identifies the underlying points, so this is a valid safe assembly. But a Sidon label set of size \(m\) has span \(\Omega(m^2)\). When the host already has span comparable to \(|B|^2\), the assembled diameter has ratio \(D/|A|^2=\Omega(m^2)\). An unbounded number of such refinement blocks therefore falls into the large-diameter divergence regime. This is an obstruction to this particular safe assembly, not a lower bound for all possible block constructions.

**Subsets and bounded lifts of an equidistributed cyclic host retain a bounded density.** Suppose \(B_j\subseteq\mathbb Z/M_j\mathbb Z\) are equidistributed hosts with \(|B_j|\asymp\sqrt{M_j}\). Let \(A_j\) consist of distinct integer lifts of a subset of \(B_j\), with \(|A_j|\asymp\sqrt{M_j}\) and diameter \(O(M_j)\). Only boundedly many periods are relevant. Counting host points in the bounded union of residue intervals gives, after normalization, \(\mu(I)\le C|I|\) for every interval and some fixed \(C\). Hence any weak limit has a bounded density. The edge localization then forces divergence. This conditional argument covers such host-based modifications; it does not classify arbitrary algebraic Sidon families.

The proposed cusp requires infinitely refined concentration without either repeated nonzero differences between blocks or a diameter penalty growing with the refinement depth. The difference condition is global: putting two separately valid Sidon blocks next to each other does not certify their union, because within-block differences and cross-block differences must all remain distinct. Neither a safe overlap rule nor an arithmetic source with the required fine-scale sumset regularity was obtained.

### Gaps

- No genuine Sidon realization of the cusp profile was constructed. The algebraic and block ideas above remain incomplete and are not claimed as a new family.
- No stronger high-frequency or arithmetic positivity condition excluding the cusp was proved. Basic Fourier positivity is already satisfied; the missing condition would have to use additional discrete Sidon structure.
- To finish the target, one must either prove universal divergence in every bounded intermediate diameter regime or give an unbounded sequence of actual Sidon sets with a uniform full-range \(Q\) bound. Neither happened. No blind finite scan or optimization experiment was launched in this round; there are no pending computations.

# Sidon extension and distinct consecutive sums

15 November 2026. **No complete listed problem was resolved.** This audit read the exact live targets and the closest Hexagon primary paper, then checked a concrete proposed extension mechanism. A bounded-deletion repair of a full-scale cyclic perfect difference set is obstructed; other constructions and the full targets remain open. No blind construction search was run.

## What are the exact targets and their different quantifiers?

### Takeaway

Erdős44 requires every prescribed finite Sidon prefix to admit a near-optimal finite extension. The357 variants require asymptotically zero density or reciprocal summability for increasing sequences; ordinary Sidon bounds and known lower-density-zero results do not supply these conclusions.

### Cited Findings

* [Live44](https://conjectures.io/problems/erdos44-erdos-44), source hash `e885ea00dc26001060d18272ca708ffbe9aebbd00b2e456a1afbd88e9e0b1985`, asks for every `N>=1`, every Sidon `A subset [1,N]`, and every `epsilon>0`, an `M>N` and `B subset [N+1,M]` such that `A union B` is Sidon and has at least `(1-epsilon)sqrt(M)` points. The formal quantifier order permits `M` to depend on `A,N,epsilon`, despite the abbreviated prose `M=M(epsilon)`.
* [Live357 finite](https://conjectures.io/problems/erdos357-erdos-357-parts-i) asks whether the maximum length `f(n)` of a strictly increasing sequence in `[1,n]` with all consecutive-term sums distinct is `o(n)`. The [monotone version](https://conjectures.io/problems/erdos357-erdos-357-variants-monotone-parts-i) is equivalent: equal singleton terms would already violate distinct sums. The live monotone card credits this reduction as an existing contribution; it is not a new solution.
* The [infinite-density variant](https://conjectures.io/problems/erdos357-erdos-357-variants-infinite-set-density) asks for `HasDensity 0`, and the [reciprocal variant](https://conjectures.io/problems/erdos357-erdos-357-variants-infinite-set-sum) asks for `sum 1/a_i<infinity`. All four checked357 cards remain open.
* The [primary formal source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/357.lean) explicitly distinguishes the already-solved **lower density zero** theorem from the open density-zero and reciprocal-sum variants. It also distinguishes Hegyvári's linear bounds for sequences without monotonicity from the increasing-sequence problem.
* [Alexeev--Mixon, arXiv:2510.19804v2](https://arxiv.org/html/2510.19804v2), resolves extension to a **finite perfect difference set**, problem707. Its prefix `{1,2,4,8,13}` is forbidden in every such set; Hall's earlier forbidden prefix is `{1,3,9,10,13}`. The paper explicitly identifies44 as intermediate between707 and the infinite limsup-density problem329. A707 counterexample therefore cannot be announced as a44 counterexample.

### Inferences

For `a_1,...,a_k`, put `s_0=0`, `s_j=sum_(i<=j)a_i`. Consecutive sums are precisely the positive differences `s_j-s_i`. Hence distinct consecutive sums are equivalent to the prefix-mark set `S={s_0,...,s_k}` being Sidon. Increasing `a_i` gives **strictly increasing gaps** in `S`, so the additional structure is convexity of the marks, not ordinary Sidon alone.

For an infinite sequence, finite `f(n)=o(n)` would imply density0, because its terms at most `n` form an admissible finite prefix. Reciprocal summability also implies density0, but density0 by itself does not imply summability. No reverse implication between these listed targets was established here.

### Gaps

No new convexity-dependent upper bound `f(n)=o(n)` was proved, and no infinite admissible sequence with positive upper density or divergent reciprocal sum was constructed. A finite example or an improved constant-factor ceiling would settle none of these asymptotic targets.

## Do the Hexagon additive results furnish a full bridge?

### Takeaway

Hexagon2610.00135 gives a genuine improvement in a general sum--difference inequality, but its direct use on the Sidon prefix marks is quantitatively too weak. Its small-sumset transfer has a fixed-doubling hypothesis which the prefix marks do not satisfy.

### Cited Findings

* [2610.00135v1](https://hexagonmath.org/abs/2610.00135v1), [primary PDF](https://hexagonmath.org/pdf/2610.00135v1), Theorem2.1, proves for all finite `X,Y` in an abelian group

  \[
  |X-Y|\le |X+Y|^\lambda,\qquad
  \lambda=\frac{9451e-3286}{5378e+787}=1.454277448906\ldots.
  \]

  Theorem2.2 transfers a universal pair exponent to the Gyarmati--Hennecart--Ruzsa exponent under a **fixed** condition `|A+B|<=K|A|`. The primary proof uses a representative coupling for distinct differences, non-Shannon entropy inequalities, and a multiscale packing argument. Local PDF: `hexagon-sum-difference.pdf`, SHA-256 `e7d35df9919db8f0f0910a850ba8eb35654785bb640c561b0f1698a690683813`.
* [2611.00395](https://hexagonmath.org/abs/2611.00395v1) supplies improved autocorrelation constants and a consequence for `g`-Sidon sets for sufficiently large `g`; that stated consequence is not a theorem about arbitrary convex Sidon sets or about the `g=1` extension problem. No complete implication was found in the metadata audit.
* [Carter--O'Bryant--Tao, October2026](https://arxiv.org/abs/2610.36207), [primary full text](https://arxiv.org/html/2610.36207v1), improves ordinary Sidon diameter and near-optimal distribution estimates. Its main bound is `diam(S)>=|S|^2-1.89|S|^(3/2)`. The distribution conclusions are for sets close to optimal diameter; they do not prove that arbitrary convex Sidon marks are sparse.
* [Bloom--Führer--Roche-Newton, Additive Structure in Convex Sets](https://link.springer.com/article/10.1007/s00493-026-00200-7), studies additive energy and large Sidon subsets **inside** convex sets. Those conclusions do not say that every convex Sidon set has diameter superquadratic in its cardinality. Passing to an arbitrary subset of a convex set also need not preserve increasing consecutive gaps.

### Inferences

For the357 prefix set `S` of size `k+1`,

\[
|S-S|=k(k+1)+1,\qquad |S+S|=(k+1)(k+2)/2.
\]

Substitution in the Hexagon pair inequality compares a quadratic quantity with a power of a quadratic quantity with exponent greater than1; it gives no sublinear bound for `k/n`. Also `|S+S|/|S|=(k+2)/2` is unbounded, so the fixed-`K` transfer cannot be applied directly to these marks.

Ordinary Sidon diameter gives only a linear ceiling: the distinct terms in `[1,n]` satisfy

\[
\operatorname{diam}(S)=\sum_i a_i\le k(2n-k+1)/2.
\]

Combining this with `diam(S)>= (k+1)^2-O(k^(3/2))` yields `k<=(2/3+o(1))n`, not `o(n)`. Sharper lower-order diameter constants do not change that conclusion. A valid further entropy argument would need an additional convexity-dependent compression or incompatibility statement, which was not derived.

### Gaps

No sets meeting a fixed-doubling hypothesis and retaining a sufficiently large convex-Sidon difference set were obtained. Nor was a rational/entropy identity found which turns the Hexagon exponent improvement into a growing loss for357. These are actual missing implications, not numerical precision issues.

## Can a perfect difference set be repaired by deleting a bounded prefix-dependent number of points?

### Takeaway

That proposed shortcut fails. In the cyclic setting, inserting one external point requires deleting at least a quarter of the source points. For ordinary integer Sidon sets represented at the full cyclic scale, at least a sixteenth minus a vanishing error must be deleted. This excludes the proposed source-and-deletion mechanism, not the full44 extension statement.

### Cited Findings

* A perfect difference set `D subset Z/VZ`, with `V=q^2+q+1` and `|D|=k=q+1`, represents each nonzero residue uniquely as an ordered difference. Singer provides such sets for prime powers; the definition and construction are stated in the [Alexeev--Mixon primary paper](https://arxiv.org/html/2510.19804v2).
* The same source proves that the fixed integer Sidon prefix `A={1,2,4,8,13}` is contained in no finite perfect difference set. Thus for each such source and every sufficiently large modulus, at least one `x in A` is external to it. This is a theorem about perfect difference sets, with the scope distinguished above.
* The independent proof below is recorded here, with its structural accounting checked by `verify_sidon_repair.py` on four explicit perfect difference sets of orders2,3,4,5. All2288 finite subset-extension checks passed. Results: `sidon_repair_checks.json`. These checks are for the accounting, not a computer proof of the asymptotic Fourier estimate.

### Inferences: exact cyclic repair obstruction

Fix `x notin D`. For every `z in D`, unique differences give `u(z),v(z) in D` with

\[
x+v(z)=z+u(z)\pmod V.
\]

Here `v(z)` differs from both `z` and `u(z)`; otherwise `x` would belong to `D`. Uniqueness also shows `u(u(z))=z`, so `u` is a permutation. A given value `v` occurs at most twice, since `x+v=z+u` has at most one unordered pair on its right side in the Sidon set `D`.

Thus a point of `D` occurs in at most four of these **indexed** equations: once as `z`, once as `u(z)`, and at most twice as `v(z)`. If `T subset D` and `{x} union T` is cyclic Sidon, every indexed equation must lose one of its source points. Consequently

\[
|D\setminus T|\ge k/4.
\]

### Inferences: ordinary integer repair at the full source scale

Represent `D` in `[0,V-1]`, and assume `0<=x<=N` where `N` is fixed. Set

\[
\Delta_q=1+\sqrt q(1+\log V)=o(k).
\]

For any nontrivial Fourier character, the perfect-difference property gives `|sum_(s in D) exp(2pi i h s/V)|=sqrt(q)`. Fourier inversion of an interval indicator, using `sum_(h=1)^((V-1)/2)1/h<=1+log V`, yields

\[
\left|\#\{s\in D:s/V<t\}-kt\right|\le\Delta_q.
\]

In particular `M_D=sum_(s in D)s/V <=k/2+Delta_q`. Because the multiset of values `v(z)` has multiplicities at most2, integration of its counting function gives

\[
W_D:=\sum_zv(z)/V\ge\int_0^{1/2}(k-2kt-2\Delta_q)\,dt
=k/4-\Delta_q.
\]

Write

\[
z+u(z)-x-v(z)=h_zV,\qquad h_z\in\{-1,0,1\}.
\]

Summation gives `sum h_z=2M_D-kx/V-W_D <=3k/4+3Delta_q`. If `h_z=-1`, then `z+u(z)=x+v(z)-V<=x-1`, so there are at most `N` such indices. Therefore at least

\[
L_0\ge k/4-3\Delta_q-2N
\]

indexed equations have `h_z=0`, making them genuine **integer** collisions. The same four-incidences-per-deleted-point argument proves

\[
|D\setminus T|\ge k/16-3\Delta_q/4-N/2
\]

whenever `{x} union T` is ordinary integer Sidon. In particular bounded deletion, or even `o(q)` deletion, cannot insert a fixed external `x` while retaining an asymptotically full source of size `q+1`.

Applying this to the known forbidden five-point prefix rules out the proposed “choose a perfect difference set, keep almost all its points, and repair the fixed prefix” approach at its natural scale `M~q^2`. The argument allows every translate, reflection and unit dilation of a perfect difference set, since these retain the perfect-difference Fourier identity. It does not require any unverified classification of cyclic projective planes.

### Gaps and exact remaining scope

This family exclusion does **not** rule out altering a positive fraction of source points, using another near-optimal Sidon construction, or exploiting a specially structured subinterval on a different scale. It does not prove a density gap for all ordinary integer Sidon extensions of the forbidden prefix. Conversely, no construction embedding that prefix near optimal density was found. Thus44 and all examined357 targets remain unresolved, and these notes should not be counted as fulfillment of the user's complete-solution goal.

# Global constructions leave uniform families missing

**No genuinely new complete solution to a live-open conjectures.io problem was obtained.** This round tried global geometric repairs of a published Hexagon seed and developed more general Pfaffian Boolean constructions. The geometry now has an exact two-state closure theorem under a fixed palette. The algebra has a genuinely coupled five-variable example, a sharp theorem with an essential decomposability hypothesis, and a six-variable higher-rank example showing why that hypothesis cannot be dropped. None produces the required full counterexample or proves the unrestricted target. All research, validation and scope reviews are terminal; restricted results and already approved targets are not counted as success.

## Centroid switches stay in a two-state component

Erdős 1082(i) asks whether every planar \(n\)-point set with no three collinear determines at least \(\lfloor n/2\rfloor\) distances. Sixteen general-position points with seven distances would refute the entire assertion. Hexagon 2610.00534v1 supplies an exact sixteen-point triangular-lattice seed \(X\), with squared palette \(D=\{1,3,4,7,9,12,13\}\), but it has **42 collinear triples**. The seed is attributed to earlier Erdős–Fishburn examples, not claimed as a new construction here. ([Target](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i), [Hexagon, Section 10](https://hexagonmath.org/pdf/2610.00534v1))

The first repair reflects a subset about its centroid while leaving the complement fixed. Every source collinear triple wholly within either piece remains collinear, so success requires a proper two-colouring of the triple hypergraph. All **65,534 nonempty proper subsets** fail that condition. A separate hand proof uses six central lines, six shell lines and an impossible triangle of opposite-colour requirements. This excludes every two-piece rigid repair of this seed, regardless of which rigid motion each piece receives or which distance palette results. It does not exclude three-piece constructions or compositions through collinear intermediate states. ([Proof and exact first menu](../research_notes/Hexagon%20global%20witness%20constructions/geometry.md))

The final menu therefore allowed collinear intermediates and tested a different criterion: sixteen distinct points with every squared distance in the original fixed \(D\). It visited all 65,534 subsets without the earlier prune or any complement-symmetry reduction. There were **64,755 failures and 779 survivors**. Exact coordinate comparison gives 652 outputs literally equal to \(X\) and 127 literally equal to \(-X\); every survivor retains all 42 collinear triples. Every supplied complete-set isometry certificate, pair palette and triple count was independently replayed. Rejected-mask coverage was verified by inspecting the complete loop and exact criterion, rather than a second exhaustive run. ([Terminal record](../research_notes/Hexagon%20global%20witness%20constructions/palette_component.json), [independent review](../research_notes/Hexagon%20global%20witness%20constructions/independent_review.md))

Centroid reflection commutes with Euclidean isometries, in particular negation. Thus induction closes **every finite fixed-\(D\) centroid-switch composition** inside \(\{X,-X\}\), including empty and full-subset switches. This is stronger than failure of one move, but it remains a source-and-palette theorem. Changed seven-value palettes, temporary additional distances, collisions, other seeds and arbitrary multi-block motions remain outside its scope. ([Closure argument](../research_notes/Hexagon%20global%20witness%20constructions/geometry.md))

## Coupled Pfaffians exceed the coordinate bound

Source20 asks for uniform \(C,\varepsilon>0\) such that every finite Boolean function satisfies \(s(f)\le C\max(1,\deg_{\mathbb R}f)^{2-\varepsilon}\). Hexagon 2610.00694v3 provides the forced Boolean-completion viewpoint, not this exponent theorem. For invertible real skew \(J\) of order \(2r\), consider
\[
F(x)=\frac{\operatorname{Pf}(J-\sum_i x_i(u_iv_i^T-v_iu_i^T))}
{\operatorname{Pf}J}.
\]
Decomposable updates make \(F\) multilinear of degree at most \(r\). Singleton zeros and ternarity on the entire cube make \(1-F^2\) Boolean, fully sensitive at zero, and of degree at most \(2r\). Near-quadratically many variables along unbounded \(r\) would refute the full target. ([Target](https://conjectures.io/problems/math30catalog-source20), [Hexagon framework](https://hexagonmath.org/pdf/2610.00694v3), [exact criterion](../research_notes/Hexagon%20global%20witness%20constructions/pfaffian.md))

The criterion has an exact paired-block reformulation. With \(\Omega\) the standard matching skew form and \(U=[u_1,v_1,\ldots,u_n,v_n]\), set \(R=\Omega+U^TJ^{-1}U\). Singleton normalization means zero diagonal pair blocks; cube values are precisely Pfaffians on unions of whole pairs. Conversely real skew factorization of \(R-\Omega\), of rank \(2r\), reconstructs the pencil. This requires **paired principal ternarity**, not full scalar principal unimodularity, which is stronger. No near-quadratic family satisfying these conditions was found. ([Equivalence and real-rank domains](../research_notes/Hexagon%20global%20witness%20constructions/pfaffian.md))

Coordinate-edge updates in one common basis cannot work: three incident edges force the restriction \(1-x-y-z\), violating ternarity at \(111\). Every coordinate therefore has degree at most two and \(n\le2r\). Genuinely coupled updates escape that restriction. The five-cycle polynomial
\[
F=1-\sum_{i=1}^{5}x_i+\sum_{\{i,j\}\in E(C_5)}x_ix_j
\]
is ternary on the whole cube and has an exact real-algebraic order-four Pfaffian realization with decomposable updates. Its Boolean completion has sensitivity five and degree four. A real Fourier-coordinate certificate verifies the realization. **Five is the sharp maximum at \(r=2\) for decomposable updates**, not for arbitrary skew pencils. ([Construction and sharp theorem](../research_notes/Hexagon%20global%20witness%20constructions/pfaffian.md), [independent algebraic review](../research_notes/Hexagon%20global%20witness%20constructions/independent_review.md))

## Higher-rank updates require a wider construction question

The domain qualification is substantive. Put \(s=x_1+x_2+x_3\), \(t=x_4+x_5+x_6\), and
\[
Q(\tau,x)=\tau^2-\tfrac32\tau(s+t)+\tfrac12(s^2+t^2).
\]
An exact decomposition \(Q=p^2+q^2-w^2\) realizes it as an order-four affine Pfaffian, with base Pfaffian one. On the cube at \(\tau=1\),
\[
F=1-\operatorname{NAE}_3(x_1,x_2,x_3)
   -\operatorname{NAE}_3(x_4,x_5,x_6)\in\{0,\pm1\}.
\]
Every singleton value is zero. Each update has Pfaffian \(1/2\) and rank four, so it is not decomposable. The raw \(x_i^2\) terms are essential: Boolean reduction can increase the rank of the quadratic coefficient matrix, invalidating the rank argument used to exclude six decomposable updates. This six-variable control contradicts an unqualified five-variable bound, without contradicting the proved restricted theorem. ([Exact higher-rank construction](../research_notes/Hexagon%20global%20witness%20constructions/pfaffian.md))

More generally, arbitrary linear skew updates still give raw Pfaffian degree at most \(r\), and Boolean reduction cannot increase degree. They therefore remain eligible for the same completion criterion. **An unbounded near-quadratic higher-rank family remains unconstructed**, rather than excluded by the coordinate or decomposable-update results.

## Two natural extensions retain decisive gaps

The graph-independence extension is uniformly obstructed in actual Boolean degree. Its cube values are \(I_{G[S]}(-1)\); ternarity for every induced subgraph is equivalent to having no induced cycle of length divisible by three. Published Kalai–Meshulam and chromatic-boundedness theorems give an absolute finite \(K\) with \(\alpha(G)\ge n/K\). On a maximum independent set, every label with \(h(0)=1,h(1)=0\) restricts to OR, so its **actual degree is at least \(n/K\)**, regardless of cancellation elsewhere. No numerical value for \(K\) is assumed. ([Kalai–Meshulam theorem](https://web.math.princeton.edu/~mchudnov/ternary.pdf), [primary chromatic theorem](https://arxiv.org/pdf/1408.2172), [restriction proof](../research_notes/Hexagon%20global%20witness%20constructions/pfaffian.md))

A non-graph attempt to place the five-cycle gadget on every handle pair also fails: updates from two cells sharing one handle produce a two-variable value strictly between \(-1\) and zero. This excludes that packing, not arbitrary coupled mixing. Meanwhile the fresh Erdős 617 bridge fails at its hypotheses. The target quantifies over every \(r\)-colouring of \(K_{r^2+1}\); balancedness gives an independence cap, whereas Hexagon polarity stability requires a near-extremal **\(C_4\)-free** graph on \(q^2+q\) vertices, with additional even-\(q\) size conditions. No valid reduction supplies these assumptions. The restricted affine-plane extension observation does not classify arbitrary colourings. Already approved alternatives were excluded from consideration. ([617](https://conjectures.io/problems/erdos617-erdos-617), [Hexagon stability theorem](https://hexagonmath.org/pdf/2611.00176v1), [complete scope audit](../research_notes/Hexagon%20global%20witness%20constructions/fresh_target.md))

## The missing step remains uniform

All finite controls and reviews are terminal, with no complete candidate or pending computation. Geometry needs a changed-palette global mechanism or another realization; algebra needs a genuinely near-quadratic coupled or higher-rank family with full-cube ternarity. Finite gadgets, direct sums, and the proved class exclusions do not establish either. This round narrows the construction problem while leaving the requested complete solution unachieved.

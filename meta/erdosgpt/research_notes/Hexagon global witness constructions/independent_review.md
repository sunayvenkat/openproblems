# Independent review of the two final construction routes

15 November 2026. **No complete solution of either full target follows.** The geometric exclusion, the coupled five-variable Pfaffian control, the sharp half-order-two bound, and the paired block reformulation pass the checks below. No additional target scan or subset menu was launched.

## Does the geometric obstruction and terminal component computation check?

### Takeaway
Yes. The hand proof that the seed's collinearity hypergraph is not two-colourable is correct. The new exhaustive source-palette menu has a stronger terminal conclusion: its 779 survivors are exactly 652 copies of the coordinate set X and 127 copies of -X. Hence every finite composition of switches that each preserve the fixed source palette stays in {X,-X}.

### Cited Findings
- The reviewed proof, coordinate conventions, and source attribution are in [geometry.md](geometry.md). The seed is the Section 10 configuration in [Hexagon 2610.00534v1](https://hexagonmath.org/pdf/2610.00534v1).
- The producer loops once over every mask from 1 through 65,534. It has no general-position or collinearity rejection. The saved record reports complete=true, visited=65,534, palette failures=64,755, and 779 survivors. — [Producer](palette_component.py), [terminal record](palette_component.json)
- A separate exact replay, without importing producer helpers or rerunning its subset menu, reconstructed all 779 centroid-reflected point lists, verified their full pair-distance palettes, replayed every supplied isometry, and checked all their collinear-triple counts. It printed PASS and exited 0. Every survivor has 42 collinear triples. Record SHA-256: `f52e6f22e98453a9174ac0189c68914713394912c70c20c3bdd267de9cd2904a`. — [Reviewed terminal data](palette_component.json)

### Inferences

**Hand proof.** Independently listing the Q=1 and Q=3 shells confirms that the six central lines partition the fifteen noncentral points into groups of sizes 3,3,3,2,2,2. If the origin is red, each group has at most one red point; blue therefore has size at least nine. Each of the six stated noncentral four-point lines contains only shell points, every shell point is counted twice, and each line has at most two blue points. This bounds the blue shell population by six and the total blue population by nine. Equality forces all three outer points blue and exactly two blue points per noncentral line.

The three listed outer-edge midpoints are consequently red. The three opposite unit-shell points are blue because their central lines already contain the red origin and red midpoint. The pairs A,B on a+b=-1, B,C on a=1, and C,A on b=1 each occur with one red and one blue unit-shell point. The exact two-blue condition forces each of A,B,C to have the opposite colour from both others. This is impossible. None of these steps uses a numerical tolerance.

**Menu criterion.** For a selected subset U of size k and sum s, its switched point is 2s/k-p. For a selected p and unselected q, the squared cross distance is Q(2s-k(p+q))/k^2. Thus membership in k^2 D is the exact necessary and sufficient fixed-palette criterion. Since 0 is absent from D, it also prevents cross collisions; within-block distinctness is preserved by the rigid motion. The producer checks precisely this condition, without the earlier two-colouring prune.

**Congruence certificates.** In triangular coordinates,

R(a,b)=[[a,-b],[b,a+b]], F(x,y)=(x+y,-y).

The first map multiplies squared norms by Q(a,b); the second preserves them. The certificate uses Q(v)=k^2 and maps every source point to `base+R(v)p` or `base+R(v)F(p)`. Exact equality of the resulting complete coordinate set with the saved numerator set certifies an actual Euclidean congruence after division by k. It is stronger than matching a distance histogram. All 779 certificates passed.

A further replay of the same saved survivors checked literal coordinate-set equality: 652 equal kX and 127 equal -kX. Each negative-set mask consists of all three outer points, an arbitrary union of the six antipodal shell pairs, and optionally the origin, excluding the full set. There are 2^7-1=127 such proper masks. Every such subset has centroid zero, so its switch indeed gives -X.

**Finite-composition induction.** Centroid reflection is equivariant under every Euclidean isometry g: g(switch_U(X))=switch_(gU)(gX), since centroids transform affinely. In particular a switch of -X is the negative of the corresponding switch of X. If each step preserves the same original palette D, the complete source menu therefore shows inductively that every intermediate set lies in {X,-X}. Empty switches are identity; switching the full set gives -X because the source centroid is zero. Both states retain the same 42 collinear triples.

### Gaps
- The coverage of the 64,755 rejected masks was checked by inspecting the producer's simple complete loop and exact criterion, not by a second exhaustive run. Every positive certificate was independently replayed.
- This excludes compositions preserving the fixed source palette at every step. It does not exclude paths through a different seven-value palette, paths temporarily having more distances, a different seed, arbitrary point motions, or all sixteen-point seven-distance sets.
- These are exclusions of proposed routes, not a solution of [Erdős 1082(i)](https://conjectures.io/problems/erdos1082-erdos-1082-parts-i).

## Do the Pfaffian control, normalization, and sharp bound check?

### Takeaway
Yes. The five-cycle polynomial is a genuine real 4-by-4 affine Pfaffian pencil with decomposable normalized updates. Five is the exact maximum number of variables for this normalized ternary criterion at half-order two. The block paired-principal formulation is an exact equivalence with the stated real rank condition.

### Cited Findings
- The reviewed definitions, construction, and block identities are in pfaffian.md (reference-only archive omitted). The source target remains the full uniform sensitivity-versus-degree question. — [Live source20](https://conjectures.io/problems/math30catalog-source20)

### Inferences

**Common-factor and coordinate bounds.** If three decomposable update forms have pairwise zero wedges, all pair coefficients and the triple coefficient vanish in their restriction. Singleton normalization therefore makes that restriction 1-x-y-z, which is -2 at 111. Thus no three update planes may be pairwise intersecting. For updates that are coordinate edges in one common basis, every coordinate has degree at most two in the update multigraph, yielding n<=2r by the handshake count. Repeated edges and arbitrary real edge weights do not invalidate this argument. Individual decomposability alone does not make all updates coordinate edges in one common basis.

**Five-variable control.** For F=1-sum_i x_i+sum_(ij in C5) x_i x_j, every nonempty proper induced subgraph of C5 is a forest with one or two components: an induced forest with three components would give an independent three-set, absent in C5. Hence F=1-components is 0 or -1 there; the empty and full inputs both give 1. This proves ternarity on every cube input.

The homogenized symmetric coefficient matrix is

M=[[1,-1^T/2],[-1/2,A(C5)/2]].

A(C5) has inertia (3,2), and A(C5)^(-1)1=1/2. Its Schur complement is 1-(1/2)(5/2)=-1/4, so M has inertia (3,3) and rank six. The real order-four Pfaffian form af-be+cd has the same inertia. Real quadratic-form congruence therefore supplies the invertible real linear map L used in the construction. With J=L(1,0) and D_i=-L(0,e_i), one has Pf(J)=1, Pf(D_i)=0, and D_i!=0. A nonzero 4-by-4 skew matrix with zero Pfaffian has rank two and is decomposable over the reals. Finally Pf(J-tD_i)/Pf(J)=1-t*v_i^T J^(-1)u_i, so its singleton zero forces precisely the stated normalization v_i^T J^(-1)u_i=1. The signs are consistent.

The Boolean completion 1-F^2 has sensitivity five at zero and degree four. On four consecutive cycle vertices its top multilinear coefficient is 1-2+3-4=-2. This is a finite positive control with linear n/degree, not an asymptotic counterexample.

**Explicit Fourier certificate.** The additional formula supplied by the construction agent was also checked algebraically. The constant Fourier mode has adjacency eigenvalue 2; the first cosine/sine pair has eigenvalue (sqrt(5)-1)/2 and the second pair has eigenvalue -(sqrt(5)+1)/2. The proposed weights therefore yield the required quadratic form. In particular p0=(sum x-5t/2)/sqrt(5) and q0=t/2 give p0^2-q0^2=(sum x)^2/5-t sum x+t^2. With upper skew entries a=p0+q0, f=p0-q0, b=p1+q1, e=q1-p1, c=p2+q2, d=p2-q2, the expression af-be+cd is exactly the proposed signature-(3,3) form. The displayed J has J12=(1-sqrt(5))/2 and J34=-(1+sqrt(5))/2, whose product is one. For each update delta=D12=-1/sqrt(5) is nonzero. The proposed vectors u=(1,0,-D23/delta,-D24/delta) and v=(0,delta,D13,D14) reproduce the first five independent skew entries directly; their 34 entry is (D13*D24-D14*D23)/delta, exactly D34 by Pf(D)=0. Thus the explicit factorization and normalization have no sign or scaling defect.

**Sharp half-order-two bound.** For a normalized ternary quadratic, each a_ij belongs to {0,1,2}. Every three-set has a positive pair coefficient, so the support graph has independence number at most two. Mantel's theorem on its complement gives at least choose(n,2)-floor(n^2/4) support edges. Evaluation at the full input bounds the sum of nonnegative coefficients by n; together these force n<=6. At n=6 all inequalities are equalities: every support weight is one and its complement is K_(3,3). The support is therefore two disjoint triangles. Its adjacency matrix is invertible, and the homogenized matrix has Schur complement 1-(1/2)(6/2)=-1/2, hence rank seven. A quadratic form obtained by pulling back the order-four Pfaffian from the six-dimensional skew-matrix space has rank at most six. Thus n=6 is impossible for such a pencil, while the C5 example attains five.

**Paired block equivalence.** For Omega=direct_sum_i [[0,1],[-1,0]], U=[u_1,v_1,...,u_n,v_n], and R=Omega+U^T J^(-1)U, eliminating J from [[J,U_S],[-U_S^T,Omega_S]] gives Pf(J)Pf(R<S>). Eliminating Omega_S gives Pf(Omega_S)Pf(J-U_S Omega_S U_S^T), with Pf(Omega_S)=1. Both eliminations have the signs recorded in the notes. Thus F(1_S)=Pf(R<S>) exactly. The normalization gives zero diagonal pair blocks, and rank(R-Omega)<=2r.

Conversely every real skew K=R-Omega of rank 2r factors as U^T J^(-1)U with J invertible skew and U of full row rank. Zero diagonal pair blocks force the singleton normalization and independent vector pairs. Decomposable updates make the reconstructed polynomial multilinear of degree at most r. This proves the converse. Scalar principal unimodularity is a sufficient stronger condition; it is not equivalent to the paired condition. All ranks in this argument are real ranks.

**Concrete overlapping-handle extension.** The final additional analytic attempt in pfaffian.md also checks. The diagonal congruence T=diag(1,J12^(-1),1,J34^(-1)) gives the standard two-handle skew base. Each normalized update P_i=Jstd^(-1)T^T D_i T has diagonal blocks alpha*I2 and beta*I2, where alpha=(1+1/sqrt(5))/2 and beta=(1-1/sqrt(5))/2. This follows directly by dividing delta=-1/sqrt(5) by J12 and J34. For normalized decomposable updates, P_i^2=P_i and tr(P_i)=2. The two-variable expansion gives a_ij=1-tr(P_i P_j)/2 and therefore F(e_i+e_j)=-tr(P_i P_j)/2. If two embedded cells share only one handle, the trace product is twice the product of their scalar blocks on that handle. The resulting value is -alpha^2, -alpha*beta, or -beta^2, all strictly between -1 and 0. Thus this specific all-handle-pairs packing fails ternarity already on a pair. Within-handle symplectic basis changes leave those scalar blocks unchanged. The argument does not cover arbitrary mixing between cells.

### Gaps
- No unbounded family with n>=r^(2-o(1)) was constructed. Products or block sums of the five-variable control give only a linear variable count.
- The positive example and exact reformulation do not establish a universal rank lower bound, exclude all non-graph paired pencils, or solve source20.
- No new claim of worldwide novelty or Lean verification was audited.

## Does the ternary-graph exclusion have the stated scope?

### Takeaway
Yes. The published graph results imply a linear actual-degree lower bound for normalized Boolean completions built from graph independence polynomials. They do not classify the general paired-Pfaffian class.

### Cited Findings
- Chudnovsky, Scott, Seymour and Spirkl define a ternary finite simple graph as one with no induced cycle of length divisible by three. Their Theorem 1.4 proves |I_G(-1)|<=1 for such graphs. They also record I_(C_(3k))(-1)=+/-2. — [Primary paper, revised April 2019](https://web.math.princeton.edu/~mchudnov/ternary.pdf)
- Bonamy, Charbit and Thomasse prove that graphs without induced cycles of length divisible by three have bounded chromatic number. They explicitly do not calculate a numerical bound. Thus the usable conclusion here is existence of an absolute constant K, not K=3 or any specified value. — [Primary paper](https://arxiv.org/pdf/1408.2172)

### Inferences

Define F_G(x)=sum_(S independent) (-1)^|S| product_(i in S) x_i. Its cube values are I_(G[T])(-1), and its exact multilinear degree is alpha(G). The all-induced ternary-value condition holds if and only if G has no induced C_(3k): sufficiency is Theorem 1.4 applied hereditarily, and necessity follows by evaluating on such a cycle's vertex set. The chromatic theorem then gives alpha(G)>=n/K. — [CSSS](https://web.math.princeton.edu/~mchudnov/ternary.pdf), [BCT](https://arxiv.org/pdf/1408.2172)

For any maximum independent set I, setting all outside variables to zero gives F_G=product_(i in I)(1-x_i). A Boolean label y with y(1)=0 and y(0)=1 therefore restricts to OR on I, irrespective of y(-1). Every resulting Boolean completion has actual real degree at least |I|>=n/K. The same degree bound holds for the opposite normalization by complementing the Boolean output. This rules out a superlinear sensitivity-versus-degree separation from this specific graph-independence completion mechanism.

### Gaps
- An arbitrary normalized ternary polynomial or paired Pfaffian need not be a graph independence polynomial. The published graph theorems do not justify imposing that representation.
- Bounded chromatic number here does not imply a stated small numerical constant, and no such constant is needed for the linear exclusion.
- No further target, source sweep, parameter search, or subset menu is pending from this review.

# Fixed-order paired Pfaffian constructions

15 November 2026. **No complete solution of source20 was obtained.** A common-factor lemma excludes every coordinate-edge pencil at near-quadratic size, while a genuinely coupled five-variable pencil of half-order two does satisfy the full-cube condition. Five is the sharp maximum at that half-order **with decomposable updates**. General higher-rank updates are not excluded. An exact equivalent low-rank block-Pfaffian problem identifies the unresolved decomposable-update construction.

## Can the transitive coordinate-edge construction be repaired by selecting fewer edges?

### Takeaway

Every coordinate-edge family has at most \(2r\) variables, regardless of the invertible skew base of order \(2r\). The obstruction is a three-update common-factor identity; it is stronger than the particular six-edge counterexample in the assignment, but it does not solve the unrestricted conjecture.

### Cited Findings

- The [live source20 page](https://conjectures.io/problems/math30catalog-source20), checked this round, still advertises the uniform subquadratic sensitivity-versus-exact-real-degree question with no proof or counterexample attempts. The intended mathematical target remains uniform \(C,\varepsilon>0\) with \(s(f)\le C\max(1,\deg_{\mathbb R}f)^{2-\varepsilon}\) for every finite Boolean function.
- [Hexagon 2610.00694v3](https://hexagonmath.org/pdf/2610.00694v3) supplies the ternary derivative and forced Boolean completion framework, not a proved sensitivity exponent theorem. The present reasoning does not assume the paper's unrefereed relevant-variable estimate.
- The exterior-algebra formula \(\omega(A)^r=r!\operatorname{Pf}(A)e_1\wedge\cdots\wedge e_{2r}\), and Pfaffian congruence, are recorded in [Movshev's Pfaffian notes](https://www.math.stonybrook.edu/~mmovshev/mat535-spr21/Pfaffian.pdf). The identities below are derived directly from that formula.

### Inferences

Write the decomposable update as \(\alpha_i=u_i\wedge v_i\), and let
\[
F(x)=\frac{\operatorname{Pf}(J-\sum_i x_i\alpha_i)}{\operatorname{Pf}J},
\qquad v_i^TJ^{-1}u_i=1.
\]
In particular every singleton coefficient of \(F\) is \(-1\).

**Common-factor lemma.** If three distinct updates obey
\[
\alpha_i\wedge\alpha_j=\alpha_i\wedge\alpha_k
=\alpha_j\wedge\alpha_k=0,
\]
then their three-variable restriction is exactly
\[
F(x_i,x_j,x_k,0)=1-x_i-x_j-x_k.
\tag{1}
\]
Every quadratic coefficient contains the corresponding exterior product and vanishes. The cubic coefficient also vanishes because it contains any such pair product. The constant and linear coefficients give (1). At \(111\), (1) is \(-2\), contradicting ternarity.

Consequently no three update planes may be pairwise intersecting. In particular, at most two updates can contain any fixed nonzero vector: if \(u\ne0\) lies in three update planes, all their two-forms have the factor \(u\).

**Coordinate-edge theorem.** Suppose some basis \(b_1,\ldots,b_{2r}\) makes every update a nonzero scalar multiple of \(b_a\wedge b_b\). Draw its corresponding edge on the \(2r\) basis vertices, counting repeated updates as separate edges. Three edges incident to one vertex violate the common-factor lemma, so every vertex has degree at most two. Therefore
\[
2n=\sum_{a=1}^{2r}\deg(a)\le4r,
\qquad n\le2r.
\tag{2}
\]
This proof permits arbitrary real normalization weights and any invertible skew \(J\); it does not use transitivity or a particular orientation. It also applies after an arbitrary simultaneous invertible change of ambient basis. It does not apply merely because each individual update is decomposable: all of them must be coordinate edges in one common basis.

The tempting forward triangular family \(\{(2i-1,2j):i\le j\}\), of size \(r(r+1)/2\), is thus excluded uniformly. At \(r=3\), deleting precisely the three edges \((1,6),(3,6),(5,6)\) from the transitive skew base already gives Pfaffian \(-2\); all three updates share coordinate vector \(e_6\).

One bounded exact control evaluated the proposed forward-triangular identity at \(r=3\), six variables and 64 inputs, using integer Pfaffian expansion. Its value distribution was \(1:1,\ 0:26,\ -1:22,\ -2:10,\ -3:5\). The first failure was the displayed three-edge star. Assertions checked the \(2\times2\) Pfaffian convention and the transitive \(4\times4\) unit Pfaffian. This was a one-time control of the new proposed identity; no parameter search or larger cube was run. The proof of (1)–(2) is uniform and does not depend on the control.

### Gaps

- The theorem excludes all coordinate-edge pencils, including their global basis changes. It does not exclude arbitrary coupled noncoordinate updates.
- A partial source-family exclusion does not count as the requested new complete solution. No counterfamily, unrestricted sensitivity bound, or Lean verification is claimed.

## What is the exact matrix problem for genuinely coupled updates?

### Takeaway

The paired pencil criterion is equivalent to finding a skew matrix with zero diagonal \(2\times2\) blocks, ternary paired principal Pfaffians, and a low-rank difference from the standard matching form. This is an exact converse as well as a necessary reformulation; it preserves the degree scale.

### Cited Findings

- [Knuth, Overlapping Pfaffians](https://arxiv.org/abs/math/9503234) gives classical Pfaffian identities. The block factorization used below follows directly from Pfaffian congruence in [Movshev's notes](https://www.math.stonybrook.edu/~mmovshev/mat535-spr21/Pfaffian.pdf).
- [Bouchet, Cunningham and Geelen, Principally Unimodular Skew-Symmetric Matrices](https://www.math.uwaterloo.ca/~jfgeelen/Publications/pumatrices2.pdf) defines principal unimodularity and its relation to regular delta-matroids. Full scalar principal unimodularity is stronger than the paired-principal requirement below; the distinction is essential.

### Inferences

Let
\[
\Omega=\bigoplus_{i=1}^n\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\quad U=[u_1,v_1,\ldots,u_n,v_n],
\quad R=\Omega+U^TJ^{-1}U.
\tag{3}
\]
For \(S\subseteq[n]\), write \(R\langle S\rangle\) for the principal submatrix on both coordinates of each pair in \(S\), preserving the displayed order. Then
\[
F(1_S)=\operatorname{Pf}R\langle S\rangle.
\tag{4}
\]

For completeness, apply block elimination to
\[
M=\begin{pmatrix}J&U_S\\-U_S^T&\Omega_S\end{pmatrix}.
\]
Eliminating the first block gives
\(\operatorname{Pf}M=\operatorname{Pf}J\operatorname{Pf}(\Omega_S+U_S^TJ^{-1}U_S)\).
Eliminating the second gives
\(\operatorname{Pf}M=\operatorname{Pf}\Omega_S\operatorname{Pf}(J-U_S\Omega_SU_S^T)\),
because \(\Omega_S^{-1}=-\Omega_S\). Here \(\operatorname{Pf}\Omega_S=1\). Equating these expressions proves (4), including its sign.

Normalization is exactly the statement that every diagonal \(2\times2\) block of \(R\) vanishes: its upper entry is
\(1+u_i^TJ^{-1}v_i=1-v_i^TJ^{-1}u_i=0\).
Also
\[
\operatorname{rank}(R-\Omega)\le2r.
\tag{5}
\]

Conversely, let \(R\) be any real skew matrix of order \(2n\) such that its diagonal pair blocks vanish. If \(K=R-\Omega\) has rank \(2r\), skew rank factorization supplies a full-row-rank real matrix \(U\in\mathbb R^{2r\times2n}\) and an invertible real skew \(J\in\mathbb R^{2r\times2r}\) with \(K=U^TJ^{-1}U\). Reading successive column pairs as \(u_i,v_i\), the zero pair blocks give the required singleton normalizations. Equation (4) then reconstructs the normalized affine Pfaffian pencil, which is multilinear of degree at most \(r\).

Thus the exact unresolved construction problem is
\[
R^T=-R,\quad R\langle\{i\}\rangle=0,\quad
\operatorname{Pf}R\langle S\rangle\in\{0,\pm1\}\ (\forall S),
\quad \operatorname{rank}(R-\Omega)=2r,
\quad n\ge r^{2-o(1)}.
\tag{6}
\]
If (6) is realized, \(1-F^2\) is Boolean, has degree at most \(2r\), and has sensitivity \(n\) at zero. This would refute the full uniform subquadratic target. Full scalar principal unimodularity of \(R\) is a sufficient way to prove the third condition of (6), but it is not known here how to combine it with the last two conditions.

### Gaps

- Neither a near-quadratic family in (6), nor a general rank lower bound excluding it, was found.
- It would be invalid to replace paired principal Pfaffians by all principal Pfaffians and then claim the stronger assumption was forced.
- The rank condition is over the reals. Finite-field rank or congruence does not prove it.

## Do genuinely coupled updates provide any positive construction?

### Takeaway

Yes: a five-variable construction of half-order two satisfies the full-cube condition and exceeds the coordinate bound \(n\le2r\). It is sharp at \(r=2\) among decomposable-update pencils, but does not provide an asymptotic separation. General higher-rank updates admit at least six variables at \(r=2\), as checked below. The wider decomposable family also contains arbitrary normalized rank-one determinant pencils, so skewness alone supplies no universal exclusion.

### Cited Findings

- The standard block identity \(\operatorname{Pf}\begin{pmatrix}0&A\\-A^T&0\end{pmatrix}=(-1)^{\binom r2}\det A\) and Pfaffian congruence are stated in [the primary ECCC report](https://eccc.weizmann.ac.il/report/2021/172/download), Lemmas 2.25–2.26.
- The earlier determinant route and its precise unresolved scope are recorded in [the prior checkpoint](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/ROUND_STATE.md>); the old rank-three/rank-four tables and label controls were not recomputed.
- [Chudnovsky, Scott, Seymour and Spirkl, Proof of the Kalai–Meshulam conjecture](https://web.math.princeton.edu/~mchudnov/ternary.pdf), Theorem 1.4, proves \(|I_G(-1)|\le1\) for every finite simple graph with no induced cycle of length divisible by three. Its abstract records \(|I_{C_{3k}}(-1)|=2\). Thus all-induced-subgraph ternarity is equivalent to that forbidden-cycle condition.
- [Bonamy, Charbit and Thomassé, Graphs with large chromatic number induce \(3k\)-cycles](https://arxiv.org/pdf/1408.2172) proves a universal finite chromatic bound for these graphs. Page 2 explicitly says the authors do not calculate a numerical bound. No value such as three is used below.

### Inferences

For vectors \(a_i,b_i\in\mathbb R^r\), choose
\[
J=\begin{pmatrix}0&I_r\\-I_r&0\end{pmatrix},
\qquad u_i=\binom{a_i}{0},\qquad v_i=\binom0{b_i}.
\]
Then the Pfaffian quotient is exactly
\[
F(x)=\det\left(I_r-\sum_i x_i a_i b_i^T\right),
\qquad v_i^TJ^{-1}u_i=b_i^Ta_i.
\tag{7}
\]
No symmetric, positive-definite, common-coordinate-basis, or two-sparse property follows from (7). Consequently (2) cannot be extrapolated to (7), and an arbitrary-pencils linear bound would subsume the previously unresolved native nonsymmetric principally-unimodular route.

**Positive coupled construction.** Let \(C_5\) be the five-cycle and set
\[
F(x)=1-\sum_{i=1}^5x_i+\sum_{\{i,j\}\in E(C_5)}x_ix_j.
\tag{8}
\]
For a proper nonempty vertex subset \(S\), the induced subgraph is a forest with one or two components: three components would contain an independent three-set, which \(C_5\) does not have. Therefore \(F(1_S)=1-c(S)\in\{0,-1\}\). For the empty and full subsets its value is one. This proves ternarity on the entire cube without enumeration.

To prove that (8) is an actual order-four affine Pfaffian with decomposable updates, homogenize:
\[
Q(t,x)=t^2-t\boldsymbol1^Tx+\tfrac12x^TAx,
\quad A=\operatorname{Adj}(C_5).
\tag{9}
\]
The adjacency matrix \(A\) has three positive and two negative eigenvalues (its eigenvalues are \(2\cos(2\pi k/5)\), \(0\le k<5\)). Also \(A\boldsymbol1=2\boldsymbol1\), so the Schur complement of the \(A/2\) block of the symmetric coefficient matrix of (9) is
\[
1-\tfrac12\boldsymbol1^TA^{-1}\boldsymbol1
=1-\tfrac54=-\tfrac14.
\]
Thus \(Q\) is nondegenerate of inertia \((3,3)\). The quadratic form
\[
\operatorname{Pf}\begin{pmatrix}
0&a&b&c\\-a&0&d&e\\-b&-d&0&f\\-c&-e&-f&0
\end{pmatrix}=af-be+cd
\]
also has inertia \((3,3)\). Real quadratic-form congruence therefore gives an invertible real linear map
\(L:\mathbb R^6\to\operatorname{Skew}_4(\mathbb R)\)
with \(\operatorname{Pf}L(t,x)=Q(t,x)\).
Here is an explicit algebraic choice, avoiding reliance on an unspecified congruence. Index the five cycle vertices by \(j=0,\ldots,4\), put \(\theta=2\pi/5\), and define the real Fourier coordinates
\[
C_k(x)=\sqrt{\tfrac25}\sum_{j=0}^4\cos(kj\theta)x_j,\qquad
S_k(x)=\sqrt{\tfrac25}\sum_{j=0}^4\sin(kj\theta)x_j
\quad(k=1,2).
\]
Set
\[
\begin{aligned}
p_0&=\frac{\sum_jx_j-\tfrac52t}{\sqrt5},&q_0&=\tfrac12t,\\
p_1&=\sqrt{\tfrac{\sqrt5-1}{4}}\,C_1,&
p_2&=\sqrt{\tfrac{\sqrt5-1}{4}}\,S_1,\\
q_1&=\sqrt{\tfrac{\sqrt5+1}{4}}\,C_2,&
q_2&=\sqrt{\tfrac{\sqrt5+1}{4}}\,S_2 .
\end{aligned}
\tag{10}
\]
All coefficients are real algebraic numbers. The elementary finite Fourier identities
\(\sum_{j=0}^4e^{ikj\theta}=0\) for \(5\nmid k\) make these five Fourier coordinates orthonormal; the adjacency action on frequency \(k\) is multiplication by \(2\cos(k\theta)\). Completing the square with \(y=x-\tfrac12t\boldsymbol1\) therefore proves the exact identity
\[
Q(t,x)=\tfrac12y^TAy-\tfrac14t^2
=p_0^2+p_1^2+p_2^2-q_0^2-q_1^2-q_2^2.
\tag{11}
\]
Define
\[
a=p_0+q_0,\quad f=p_0-q_0,\quad
b=p_1+q_1,\quad e=q_1-p_1,\quad
c=p_2+q_2,\quad d=p_2-q_2
\]
and let \(M(t,x)\) be the displayed order-four skew matrix with upper entries \(a,b,c,d,e,f\). Then
\[
\operatorname{Pf}M(t,x)=af-be+cd=Q(t,x)
\tag{12}
\]
identically over the reals. Its base \(J=M(1,0)\) has only the two nonzero upper entries
\[
J_{12}=\frac{1-\sqrt5}{2},\qquad
J_{34}=-\frac{1+\sqrt5}{2},
\qquad \operatorname{Pf}J=1.
\tag{13}
\]
Let \(D_i=-M(0,e_i)\). Its entry \(\delta=(D_i)_{12}=-1/\sqrt5\) is nonzero and \(\operatorname{Pf}D_i=0\), since (9) has no \(x_i^2\) term. Define explicitly
\[
u_i=\begin{pmatrix}
1\\0\\-(D_i)_{23}/\delta\\-(D_i)_{24}/\delta
\end{pmatrix},
\qquad
v_i=\begin{pmatrix}
0\\\delta\\(D_i)_{13}\\(D_i)_{14}
\end{pmatrix}.
\tag{14}
\]
The first five upper entries of \(u_iv_i^T-v_iu_i^T\) equal those of \(D_i\). The last follows from
\(\delta(D_i)_{34}-(D_i)_{13}(D_i)_{24}+(D_i)_{14}(D_i)_{23}=0\).
Thus (14) factors \(D_i\) exactly. Finally
\[
J-\sum_i x_iD_i=M(1,x),\qquad
\frac{\operatorname{Pf}(J-\sum_i x_iD_i)}{\operatorname{Pf}J}=F(x).
\]
The singleton values force \(v_i^TJ^{-1}u_i=1\). Equations (10)–(14) are a full real-algebraic realization, rather than an assertion that every ternary quadratic is representable.

For this construction \(1-F^2\) has sensitivity five at zero and exact Boolean degree four. The upper bound is immediate from squaring (8). On four consecutive cycle vertices its degree-four coefficient is
\(1-2+3-4=-2\), proving the lower bound. Thus it does not refute source20.

**Sharp maximum at half-order two, for decomposable updates.** Every normalized order-four pencil with decomposable updates is already a multilinear quadratic polynomial, before passing to the Boolean cube. Thus its ternary polynomial has the form
\[
F=1-\sum_{i=1}^n x_i+\sum_{i<j}a_{ij}x_ix_j.
\]
Pair evaluations give \(a_{ij}\in\{0,1,2\}\), and triple evaluations give \(\sum_{\{i,j\}\subset T}a_{ij}\ge1\) for every three-set \(T\). Thus the support graph has independence number at most two. Its complement is triangle-free, so its number of edges is at least
\(\binom n2-\lfloor n^2/4\rfloor\).
Full-input ternarity gives \(\sum a_{ij}\le n\). These inequalities force \(n\le6\).

At \(n=6\), equality forces six support edges of weight one and a nine-edge triangle-free complement. The equality case is \(K_{3,3}\), so the support graph is two disjoint triangles. The homogenization then has \(A=\operatorname{Adj}(K_3\sqcup K_3)\), with \(A\) invertible and
\[
1-\tfrac12\boldsymbol1^TA^{-1}\boldsymbol1
=1-\tfrac32=-\tfrac12\ne0.
\]
Its symmetric coefficient matrix has rank seven. Any homogeneous order-four Pfaffian in \(t,x_1,\ldots,x_6\) is a quadratic form pulled back from the six-dimensional space \(\operatorname{Skew}_4(\mathbb R)\), so its rank is at most six. Because decomposability made the raw polynomial multilinear, this is the homogenization of that raw Pfaffian, not just its Boolean reduction. This excludes \(n=6\) under the decomposable-update hypothesis. Hence the maximum for the decomposable paired-pencil criterion at \(r=2\) is exactly five, attained by (8).

For clarity, the graph inequality and equality used here need no finite classification. In a triangle-free graph on \(n\) vertices with \(m\) edges, every edge \(uv\) has \(\deg u+\deg v\le n\). Summing over edges and applying Cauchy gives \(4m^2/n\le\sum_v\deg(v)^2\le nm\), hence \(m\le n^2/4\). Equality at \(n=6,m=9\) forces every degree to be three. For any edge \(uv\), its two neighborhoods partition the six vertices into independent three-sets; three-regularity then forces \(K_{3,3}\).

**Uniform graph extension, completely excluded at the required scale.** For a finite simple graph \(G\), let
\[
F_G(x)=\sum_{T\text{ independent in }G}(-1)^{|T|}x_T.
\tag{15}
\]
Since the complement of \(C_5\) is another five-cycle, (8) is a special case of (15) after relabeling. Then \(F_G(1_S)=I_{G[S]}(-1)\), \(\deg F_G=\alpha(G)\), \(F_G(0)=1\), and all singleton values vanish. By the primary theorem above, (15) is ternary on the whole cube exactly when \(G\) has no induced \(C_{3k}\). The implication from forbidden cycles is hereditary; the reverse implication follows by restricting to the vertex set of an induced \(C_{3k}\), whose value has absolute value two.

For precisely this graph class the chromatic theorem supplies a universal \(K<\infty\) with \(\chi(G)\le K\). Consequently \(\alpha(G)\ge n/K\). More importantly, this is an **actual Boolean-degree** obstruction, not just a degree bound on an observable. On a maximum independent set \(I\), fixing every variable outside \(I\) to zero gives
\[
F_G|_I=\prod_{i\in I}(1-x_i).
\]
For every normalized Boolean label \(h\) with \(h(0)=1,\ h(1)=0\), the function \(h(F_G)\) restricts to
\[
1-\prod_{i\in I}(1-x_i),
\]
of exact degree \(|I|=\alpha(G)\). Thus every such completion has degree at least \(n/K\), and its sensitivity is at most \(n\le K\deg(h(F_G))\). This uniformly eliminates the graph-independence extension even if its actual Boolean degree were lowered by coefficient cancellation elsewhere. It does not constrain arbitrary non-graph Pfaffian coefficient systems.

The 2019 CSSS paper states the sharper three-colourability question as open. The focused primary-source check here establishes and uses only a universal finite \(K\); it does not claim a best numerical value or certify that no later numerical improvement exists.

**One non-graph symplectic extension and its exact failure.** A natural way to obtain quadratically many variables is to place the five-update gadget (10)–(14) on every pair of symplectic handles. This is not a graph-independence polynomial. Normalize each local base to \(J_2\oplus J_2\), where \(J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\), by the diagonal congruence
\[
T=\operatorname{diag}(1,J_{12}^{-1},1,J_{34}^{-1}).
\]
Indeed \(T^TJT=J_2\oplus J_2\). Put \(D_i'=T^TD_iT\) and \(P_i=(J_2\oplus J_2)^{-1}D_i'\). Independently of the cycle vertex \(i\), the two diagonal handle blocks of \(P_i\) are
\[
\alpha I_2,\quad\beta I_2,\qquad
\alpha=\frac{1+1/\sqrt5}{2},\quad
\beta=\frac{1-1/\sqrt5}{2}.
\tag{16}
\]
This follows directly from \((D_i)_{12}=(D_i)_{34}=-1/\sqrt5\) and (13); the cross blocks depend on \(i\).

For any normalized rank-two updates in any half-order, writing \(P_i=J^{-1}D_i\) gives
\[
P_i^2=P_i,\qquad\operatorname{tr}P_i=2,\qquad
F(1_{\{i,j\}})=-\tfrac12\operatorname{tr}(P_iP_j).
\tag{17}
\]
The last identity follows by expanding
\(\log F=\tfrac12\operatorname{tr}\log(I-\sum_i x_iP_i)\)
to second order at zero; equivalently it follows from the two-update Pfaffian expansion. The idempotent identity follows directly from \(v_i^TJ^{-1}u_i=1\).

Now take one update from each of two local cells sharing exactly one handle and otherwise supported on distinct handles. Only their common diagonal handle blocks contribute to the trace of their product; there is no reverse cross block between the two distinct other handles. Thus their pair value is one of
\[
-\alpha^2,\quad-\alpha\beta,\quad-\beta^2.
\]
All three lie strictly between \(-1\) and \(0\), violating ternarity. This proves that the concrete all-handle-pairs extension fails already on two selected variables, at every size permitting overlapping cells. Reversing which handle is first or applying independent within-handle symplectic basis changes does not repair (16). Arbitrary extra mixing between different cells is outside this exclusion.

**Domain caution: higher-rank updates.** The bound \(n\le5\) does not hold for arbitrary order-four linear skew pencils. As an exact countercontrol, set
\[
s=x_1+x_2+x_3,\quad t=x_4+x_5+x_6,\qquad
Q(\tau,x)=\tau^2-\tfrac32\tau(s+t)+\tfrac12(s^2+t^2).
\]
With
\[
p=\tfrac12(s+t-3\tau),\qquad q=\tfrac12(s-t),\qquad
w=\tfrac{\sqrt5}{2}\tau,
\]
direct expansion gives \(Q=p^2+q^2-w^2\). In the same order-four skew template take
\[
a=p+w,\quad f=p-w,\quad b=q,\quad e=-q,\quad c=d=0.
\]
Its Pfaffian is \(Q\) and its base at \(\tau=1,x=0\) has Pfaffian one. At \(\tau=1\) on the Boolean cube,
\[
Q=1-\operatorname{NAE}_3(x_1,x_2,x_3)
  -\operatorname{NAE}_3(x_4,x_5,x_6)\in\{0,\pm1\},
\]
because \(\tfrac12s^2-\tfrac32s\) is zero for \(s=0,3\) and minus one for \(s=1,2\). Every singleton value is zero. Each coefficient update has Pfaffian \(1/2\), hence rank four, so it violates the decomposability hypothesis. Its Boolean reduction is the two-disjoint-triangles polynomial used in the sharp-bound proof, but its raw homogenized Pfaffian includes the \(x_i^2/2\) terms. Reduction can increase the rank of the quadratic coefficient matrix; the rank-seven contradiction therefore does not apply.

More generally, an arbitrary linear skew pencil of order \(2r\) has raw Pfaffian degree at most \(r\), and reducing powers by \(x_i^2=x_i\) cannot increase that degree. Thus higher-rank updates can also yield degree-at-most-\(r\) cube observables. If base normalization, singleton zeros and full-cube ternarity hold, their Boolean square completions still have degree at most \(2r\) and full sensitivity. This broader class remains unclassified here; the six-variable control is not an asymptotic counterfamily.

### Gaps

- The five-cycle proof gives a genuine coupled full-cube example, but direct sums give only \(n=5r/2\). No near-quadratic unbounded family was constructed.
- The full graph-independence route has a linear actual-degree obstruction. The one non-graph all-handle-pairs extension is also excluded, but arbitrary coupled symplectic pencils are not classified.
- The new coordinate theorem, exact algebraic five-cycle pencil, sharp decomposable-update half-order-two result, and exact block reformulation advance the construction boundary but leave the user's full objective unachieved. Generic higher-rank linear skew updates remain possible.
- No further cube grid, rank menu, numerical candidate, or asymptotic construction is pending.

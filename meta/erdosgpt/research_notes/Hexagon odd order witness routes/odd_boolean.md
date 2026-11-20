# Odd-order Pfaffian Boolean completions

15 November 2026. **No complete solution of source20 was obtained.** The literal one-root parity-sector construction has a uniform degree obstruction. A different, genuinely mixed-coefficient Pfaffian construction can be classified exactly: ternarity forces a path-matching model whose normalized Boolean completions have full degree. A wider affine-skew pencil criterion remains unconstructed. The only computation was a fixed symbolic identity control, not a search.

## Does one fixed root remove the parity obstruction?

### Takeaway

Not if the forced-branch derivative is supported on one input parity. This gives a direct degree lower bound without needing a classification of unit Pfaffian tables. The proposed simplification to a coordinate character is false unless a restricted-permutation phase is also included.

### Cited Findings

- The [live source20 page](https://conjectures.io/problems/math30catalog-source20), checked this round, still advertises the uniform subquadratic sensitivity-versus-exact-real-degree problem with no proof or counterexample attempts. The scope remains
  \[
  \exists C,\varepsilon>0\quad\forall n,f:\{0,1\}^n\to\{0,1\},
  \qquad s(f)\le C\max(1,\deg_{\mathbb R}f)^{2-\varepsilon}.
  \]
  The prior patched-Lean-body caveat is unchanged; this work addresses the full natural mathematical statement.
- [Hexagon 2610.00694v3, Sections 2 and 5](https://hexagonmath.org/pdf/2610.00694v3) uses a ternary derivative and forced Boolean branches. Its relevant-variable result is explicitly unrefereed; it is not a claimed sensitivity exponent theorem.
- The previous actual-degree parity and layer-root results are recorded in [the prior checkpoint](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/ROUND_STATE.md>). The argument below does not rerun its finite controls.

### Inferences

For sign-valued \(g(z,x)=zA(x)+B(x)\), \(z\in\{-1,1\}\), the two branch equations are equivalent to
\[
A B=0,\qquad A^2+B^2=1.
\]
In particular \(A\) is ternary. Conversely these equations make both branches sign-valued.

Let \(K\) be skew on ordered indices \(1,\ldots,n\), and \(L\) its enlargement by index \(0\). The literal root pair is
\[
A(S)=\begin{cases}\operatorname{Pf}K[S]&|S|\ {\rm even},\\0&|S|\ {\rm odd},\end{cases}
\quad
B(S)=\begin{cases}0&|S|\ {\rm even},\\
\operatorname{Pf}L[\{0\}\cup S]&|S|\ {\rm odd}.
\end{cases}
\]
Here the empty Pfaffian is one. Write \(\chi_{[n]}(S)=(-1)^{|S|}\). Then \(A\chi_{[n]}=A\), so in the ordinary Fourier basis
\[
\widehat A(T)=\widehat A([n]\setminus T).
\]
Since \(A\ne0\), a nonzero complementary pair has one member of size at least \(\lceil n/2\rceil\). Therefore
\[
\deg(zA+B)=\max(1+\deg A,\deg B)\ge1+\lceil n/2\rceil.
\]
This proof requires neither unit Pfaffians nor Booleanity of the completion. It applies to any nonzero real-valued derivative supported on one parity, including auxiliary-root versions that retain this support condition.

If the literal pair does satisfy the forced-branch equations, every even principal Pfaffian of \(L\) has absolute value one. Size two gives entries \(\pm1\). Switching signs at coordinates makes \(L_{0i}=1\), after which
\[
\operatorname{Pf}L[\{0,i,j,k\}]=K_{ij}-K_{ik}+K_{jk}\in\{-1,1\}.
\]
This forbids directed triangles in the tournament encoded by the signs of \(K\), hence that tournament is transitive. Reordering it, however, contributes the sign of the restricted permutation on each selected subset. That inversion-parity phase is generally quadratic in the subset bits; it is not merely a coordinate character.

For example, take \(L_{01}=L_{02}=L_{03}=1\), \(K_{12}=-1\), \(K_{13}=K_{23}=1\). Every even principal Pfaffian of \(L\) is a unit, but its three pair values multiply to \(-1\). Pair values of any coordinate character multiply to \(+1\). Thus the character-only classification is false; the Fourier parity-support proof above remains valid.

### Gaps

- A potentially useful forced derivative must genuinely mix both input parity sectors. Merely adding roots while preserving one-parity support does not help.
- The class obstruction does not bound arbitrary Boolean functions, or all affine Pfaffian constructions.

## Can a mixed-coefficient one-root generating polynomial work?

### Takeaway

This candidate initially mixes even and odd coefficients and does not impose zero values on odd input sets. Nevertheless, its complete ternarity condition forces exactly a path-matching family. Every normalized Boolean label of that family has degree \(n\), so it cannot yield the desired separation.

### Cited Findings

- [check_odd_identity.py](check_odd_identity.py) and [odd_identity.json](odd_identity.json) give one symbolic four-coordinate identity check, one 16-input control at edge parameters \((-1,0,1)\), and the preceding unit-Pfaffian character countercontrol. They completed with exit code zero. No earlier rank-three/rank-four determinant table was used or recomputed.

### Inferences

Define a skew matrix \(L\) on \(0,1,\ldots,n\) by \(L_{0i}=-1\), \(L_{ij}=K_{ij}\). Put
\[
F(x)=\sum_{\substack{T\subseteq[n]\\|T|\ {\rm even}}}
\operatorname{Pf}K[T]x_T+
\sum_{\substack{T\subseteq[n]\\|T|\ {\rm odd}}}
\operatorname{Pf}L[\{0\}\cup T]x_T.
\tag{1}
\]
This is the Möbius/Pfaffian generating polynomial, not the raw table of principal Pfaffians. It has \(F(0)=1,F(e_i)=0\). If it were ternary on the whole cube, \(f=1-F^2\) would be a normalized fully sensitive Boolean completion.

**Exact classification.** The polynomial (1) is ternary on the cube if and only if
\[
K_{ij}=1\quad(j-i\ge2),\qquad
K_{i,i+1}=1+t_i,\quad t_i\in\{-1,0,1\}.
\tag{2}
\]
Necessity follows already from pairs and triples. Pairs give
\[
F(\{i,j\})=-1+K_{ij}\in\{-1,0,1\},
\quad K_{ij}\in\{0,1,2\}.
\]
For \(i<j<k\), the odd coefficient is
\[
[x_i x_j x_k]F=-K_{jk}+K_{ik}-K_{ij}.
\]
Consequently
\[
F(\{i,j,k\})=2(K_{ik}-1).
\]
Its being ternary forces \(K_{ik}=1\), proving (2).

For sufficiency, write \(K=J+E\), where \(J_{ij}=1\) for \(i<j\) and \(E_{i,i+1}=t_i\) are its only possibly nonzero upper entries. Pfaffian multilinearity gives the exact identity
\[
F(x)=\sum_{M\ {\rm matching\ of}\ P_n}
\left(\prod_{\{i,i+1\}\in M}t_i x_i x_{i+1}\right)
\prod_{j\notin V(M)}(1-x_j).
\tag{3}
\]
Here \(P_n\) is the ordered path. To see the signs, Pfaffians of all even principal submatrices of \(J\) are one; adjoining the root with entries minus one gives Pfaffian minus one on each odd subset. Selecting an \(E\)-edge contracts two adjacent indices, with positive contraction sign. Thus the coefficient of \(x_T\) is \((-1)^{|T|}\) times the matching polynomial of \(P_n[T]\). Summing over supersets of matching vertices yields (3).

At Boolean input \(1_S\), only a matching with \(V(M)=S\) survives. A path-induced graph has at most one perfect matching: each selected consecutive run must have even length, and its matching is forced from its endpoint. Hence \(F(1_S)\) is zero or a product of the \(t_i\), proving ternarity on **every** input for all \(n\).

Let \(G\) be the path retaining edges with \(t_i\ne0\). Then \(F(1_S)^2=1\) exactly when \(S\) is the vertex set of a matching of \(G\). The correspondence is one-to-one, and all such sets have even size. Therefore
\[
[x_1\cdots x_n](1-F^2)
=(-1)^{n+1}\#\{\text{matchings of }G\}\ne0.
\tag{4}
\]
The empty matching is included. Thus this fully sensitive Boolean function has **exact degree \(n\)**.

More generally, take any Boolean label \(y\) of the ternary values with \(y(0)=1,y(1)=0\), allowing either value at \(-1\). Formula (3) gives \(F(1_S)=0\) on every odd set, so \(y(F)\) is constantly one on odd sets and is zero at the empty set. Its complementary Boolean function is supported only on even sets, contains the empty set, and has nonzero top coefficient of a fixed sign. Thus every such normalized label also has degree \(n\).

The control at \(n=4,t=(-1,0,1)\) has four active-path matchings, top coefficient \(-4\), degree four, and sensitivity four, agreeing with (4). This verifies a new identity only; the uniform proof is (2)–(4).

### Gaps

- This classification uses the particular one-root coefficient formula (1), including its fixed singleton normalization. It is not a classification of all Pfaffian polynomials or all bounded-degree Boolean completions.
- The fact that ternarity recreates odd-input zeros is a proved consequence of this formula, not an assumption that can be imposed on every more general candidate.

## What genuinely mixed affine-skew construction remains possible?

### Takeaway

A fixed-order affine-skew pencil gives a precise wider criterion, with valid degree and sensitivity accounting. No vectors satisfying its full-cube ternarity condition at near-quadratic size were constructed or supplied by the Hexagon paper.

### Cited Findings

- The forced-branch mechanism used here is the exact completion framework discussed in [Hexagon 2610.00694v3, Section 5](https://hexagonmath.org/pdf/2610.00694v3). The earlier failed determinant and native sparse-basis constructions remain excluded only within their proved scope, as documented in [native_matrices.md](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Hexagon determinant degree structure/native_matrices.md>).

### Inferences

Let \(J\) be an invertible real skew matrix of order \(2r\), with \(\operatorname{Pf}J\ne0\), and set
\[
F(x)=\frac{\operatorname{Pf}\!\left(J-\sum_{i=1}^n
x_i(u_i v_i^T-v_i u_i^T)\right)}{\operatorname{Pf}J}.
\tag{5}
\]
Each update is a decomposable two-form, whose exterior square is zero. Thus (5) is multilinear and has degree at most \(r\). The rank-two Pfaffian identity gives
\[
F(e_i)=1-v_i^T J^{-1}u_i.
\]
Impose \(v_i^T J^{-1}u_i=1\) for every \(i\). If in addition
\[
F(1_S)\in\{0,\pm1\}\qquad\text{for every }S\subseteq[n],
\tag{6}
\]
then \(1-F^2\) is Boolean, has exact real degree at most \(2r\), and is fully sensitive on all \(n\) coordinates at zero. Equivalently,
\[
g(z,x)=zF(x)+(1-F(x)^2)
\]
is a sign Boolean forced-branch completion, of degree at most \(2r\) for \(r\ge1\), fully sensitive on \(n+1\) coordinates at \(z=-1,x=0\). A family with \(n\ge r^{2-o(1)}\) would refute source20 in full.

The coefficient identities in (5) involve *paired* vectors for each variable. They are not the unpaired one-root identities used in (1); in particular the triple relation forcing (2) is not automatic. Thus the class theorem above cannot be extrapolated to (5).

Two simpler alternatives do fail. First, taking raw bordered principal Pfaffians of a low-rank skew matrix makes all sufficiently large input sets have the same zero table. For a nonconstant Boolean label constant on layers \(m,\ldots,n\), symmetrization of its nonnegative difference from that constant has \(n-m+1\) distinct integer roots, giving degree at least \(n-m+1\). A bounded number of roots cannot repair a low-rank cutoff.

Second, the normalized positive rank-one border
\[
A=K+uu^T-\operatorname{diag}(u_i^2),\qquad K^T=-K,
\]
has zero diagonal but
\[
I-A=\left(I+\operatorname{diag}(u_i^2)-K\right)-uu^T
\]
has rank at least \(n-1\): the matrix in parentheses has positive-definite symmetric part and is invertible. This does not give the needed low-rank family. The positivity hypothesis is material; arbitrary signed rank-one borders are not classified by this observation.

### Gaps

- Condition (6), uniformly over all \(2^n\) inputs, is the decisive unfulfilled requirement in (5). Singleton normalization, a finite example, rank bounds, or an outer polynomial alone does not establish it.
- No unbounded family, coherent construction, or full sensitivity-degree upper theorem was found. No claim of a new complete solution is made.
- The symbolic control is terminal; no optimizer, broad parameter grid, new Boolean-rank computation, or numerical candidate remains live.

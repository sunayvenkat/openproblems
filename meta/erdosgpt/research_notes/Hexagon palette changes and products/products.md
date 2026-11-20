# Commuting higher-rank Pfaffian products

15 November 2026. **No complete solution of source20 was obtained.** A recursive essential-cover argument gives a uniform factor-count obstruction for integer-valued factors, and more generally for real factors with small spectra on the nonzero set of their product. It allows arbitrary signs, overlaps and large values hidden by zero factors. Unrestricted real products with growing nonzero-set spectra remain unconstructed and unexcluded.

## What does the commuting higher-rank class actually permit?

### Takeaway

Each variable may affect many linear factors, so decomposable-update coordinate bounds do not apply. There is already an exact five-variable, two-factor example whose individual factors exceed one in absolute value; the useful new restrictions must allow this masking and compensation.

### Cited Findings

- The [live source20 page](https://conjectures.io/problems/math30catalog-source20), checked this round, continues to advertise the uniform subquadratic sensitivity-versus-exact-real-degree problem with no proof or counterexample attempts. Its intended scope is uniform \(C,\varepsilon>0\) over every finite Boolean function.
- [Hexagon 2610.00694v3](https://hexagonmath.org/pdf/2610.00694v3), particularly its ternary-derivative and completion discussion, supplies completion groundwork. It does not establish the target sensitivity exponent.
- The decomposable-update scope and the order-four six-variable higher-rank countercontrol were settled in [the previous checkpoint](../Hexagon%20global%20witness%20constructions/ROUND_STATE.md). Those finite cube and rank controls were not rerun.

### Inferences

Put
\[
L_j(x)=1-\sum_{i=1}^n a_{ji}x_i,\qquad
F(x)=\prod_{j=1}^rL_j(x).
\tag{1}
\]
The block-diagonal skew pencil with blocks \(L_j(x)J_2\), where \(J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\), has normalized Pfaffian \(F\). A single variable can change every block, giving update rank as large as \(2r\). The raw polynomial and its Boolean reduction have degree at most \(r\); multilinearity of the raw expression is not required.

If
\[
F(0)=1,\qquad F(e_i)=0\ (1\le i\le n),\qquad
F(\{0,1\}^n)\subseteq\{0,\pm1\},
\tag{2}
\]
then \(f=1-F^2\) is Boolean, has degree at most \(2r\), and is fully sensitive at zero. A family with \(n\ge r^{2-o(1)}\) would refute the full uniform target. The singleton condition says that every coefficient column contains at least one entry \(a_{ji}=1\); it does not constrain every entry in that column.

**Exact compensation control.** Let \(s=x_1+x_2+x_3\), \(y=x_4\), \(z=x_5\), and take
\[
F=(1-s-y+2z)(1-\tfrac12s+\tfrac12y-z).
\tag{3}
\]
In the Boolean quotient, direct expansion gives
\[
F=1-A-B,\qquad
A=\operatorname{NAE}_3(x_1,x_2,x_3),\quad
B=\operatorname{XOR}_2(y,z).
\tag{4}
\]
Indeed \(A=s-\binom{s}{2}\) on \(s=0,1,2,3\), and \(B=y+z-2yz\). Thus \(A,B\in\{0,1\}\), proving (2) for all inputs without enumeration. Here \(r=2,n=5>2r\). The two factors, on the nonzero set of \(F\), take respectively the values
\[
\{1,-1,2,-2\},\qquad \{1,-1,\tfrac12,-\tfrac12\}.
\]
The square completion is \(A+B-2AB\), of exact degree four and sensitivity five. For example its \(x_1x_2yz\) coefficient is \(-4\). Products of disjoint copies give only linear \(n/r\), not an asymptotic counterexample.

**A masking-aware elementary bound.** Suppose all nonzero \(a_{ji}\) in (1) are nonnegative and at least \(\delta>0\). Then
\[
n\le \left\lfloor\frac2\delta\right\rfloor r.
\tag{5}
\]
Let \(q=\lfloor2/\delta\rfloor\). Repeatedly select a row having between one and \(q\) nonzero coefficients among the remaining variables and delete all those variables. Each selected row is used only once and deletes at most \(q\) variables. If \(n>qr\), a nonempty set \(S\) remains. Every row has either zero or at least \(q+1\) nonzeros in \(S\). Each active row then has \(\sum_{i\in S}a_{ji}\ge(q+1)\delta>2\), so its factor at \(1_S\) is strictly less than \(-1\); every inactive factor is one. At least one row is active because every variable has a coefficient equal to one somewhere. Hence \(|F(1_S)|>1\), contradicting (2).

This argument permits zero masks and does not suppose any individual factor is bounded on the whole cube. It does require the stated coefficient signs and lower bound. Negative coefficients and coefficients tending to zero remain outside (5).

### Gaps

- A finite example such as (3), or a direct product of copies, does not give the required near-quadratic family.
- No general real-coefficient classification follows from (5). In particular, the decomposable-update common-vector argument cannot be applied to (1).

## Can essential-cover bounds handle factors hidden by zeros?

### Takeaway

Yes, when each factor takes only \(K\) different values on the nonzero set of the whole product. A recursive support deletion preserves the variables that a single minimal-subcover argument would otherwise lose. It yields
\[
n=O\!\left(((K+1)r)^{3/2}\log((K+1)r+1)\right).
\tag{6}
\]
Integer-valued factors in a ternary product have \(K\le2\), even if they are arbitrarily large on zero-masked inputs.

### Cited Findings

- [Sauermann and Xu, Essential covers of the hypercube require many hyperplanes](https://arxiv.org/pdf/2310.05775), Definition 1.1 and Theorem 1.2, requires coverage of the whole cube, occurrence of every coordinate, and a private cube vertex for every retained hyperplane. It proves that an essential cover of the \(d\)-cube, \(d\ge2\), has at least \(10^{-2}d^{2/3}/(\log d)^{2/3}\) hyperplanes.
- The same [primary paper](https://arxiv.org/pdf/2310.05775), Lemma 2.4, records the Linial–Radhakrishnan result that every individual hyperplane in an essential \(m\)-plane cover uses at most \(2m\) coordinates. The paper has a [published journal version](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/essential-covers-of-the-hypercube-require-many-hyperplanes/996B79941A096CE522639C2B25AB8A2E).

### Inferences

For any product (1), define its **nonzero-set spectrum**
\[
V_j=\{L_j(x):x\in\{0,1\}^n,\ F(x)\ne0\}.
\tag{7}
\]
Every \(V_j\) contains one because \(F(0)=1\), and contains no zero. The next theorem uses \(|V_j|\le K\), together with base normalization and singleton zeros; its covering proof does not otherwise need ternarity.

**Recursive spectrum theorem.** Suppose (1) has \(F(e_i)=0\) for all coordinates and \(\max_j|V_j|\le K\). Then (6) holds with a universal implicit constant.

First, an essential \(m\)-plane cover in dimension \(d\) obeys
\[
d\le C\,m^{3/2}\log(m+1).
\tag{8}
\]
For \(d\ge2\), raising the cited lower bound to power \(3/2\) gives
\(d\le1000m^{3/2}\log d\).
Since every coordinate appears and every plane uses at most \(2m\) coordinates, \(d\le2m^2\). Consequently
\[
d\le1000m^{3/2}\log(2m^2),
\]
which proves (8). The case \(d=1\) is absorbed into its universal constant. The change from the sign cube in the source to the bit cube here is an affine coordinate change preserving nonzero coefficients and private witnesses.

Now choose any nonconstant factor, relabelled \(L_1\). Constant-one factors may be discarded. The following hyperplanes cover the entire current cube:
\[
\{L_j=0:\ L_j\text{ nonconstant}\}
\quad\cup\quad
\{L_1=v:\ v\in V_1\}.
\tag{9}
\]
If \(F(x)=0\), at least one zero-factor plane covers \(x\). If \(F(x)\ne0\), its \(L_1\)-value lies in \(V_1\). These are proper real affine hyperplanes.

Choose an inclusion-minimal subcover of (9). It necessarily retains \(L_1=1\): that is the unique plane in (9) containing the origin, because every factor has value one there and all other levels differ from one.

Let \(J\) be the indices of retained zero-factor planes, set
\[
I=J\cup\{1\},\qquad k=|I|\ge1,\qquad
U=\bigcup_{j\in I}\operatorname{supp}(L_j).
\tag{10}
\]
Repeated hyperplanes can be identified and assigned either available label; this can only lower the plane count. Every retained plane depends only on coordinates in \(U\), and every coordinate in \(U\) appears in a retained plane: \(L_1=1\) is retained, as is the zero plane for each other index in \(I\). Therefore the minimal subcover projects to an essential cover of the \(U\)-cube. A private witness projects to a private witness because the plane evaluations ignore coordinates outside \(U\); every \(U\)-assignment lifts to a full assignment, so coverage also projects.

The retained cover has at most
\[
m\le |J|+|V_1|\le k+K
\tag{11}
\]
planes. Applying (8) gives
\[
|U|\le C(k+K)^{3/2}\log(k+K+1).
\tag{12}
\]

Fix every variable in \(U\) to zero. All \(k\) factors indexed by \(I\) become identically one and can be removed. The remaining product still has value one at zero, still vanishes at every remaining singleton, and retains any assumed cube alphabet. Moreover each remaining nonzero-set spectrum only shrinks: a point where the restricted product is nonzero lifts to a nonzero point of the original product, with the removed factors equal to one.

Repeat this construction. Let its disjoint removed-coordinate sets be \(U_1,\ldots,U_t\), and its numbers of charged factors be \(k_1,\ldots,k_t\). Each \(k_\ell\ge1\) and
\[
\sum_\ell k_\ell\le r.
\tag{13}
\]
If any variables remained after all nonconstant factors disappeared, the singleton-zero condition would fail, so the process removes all \(n\) variables. Thus
\[
\begin{aligned}
n&=\sum_\ell |U_\ell|\\
&\le C\sum_\ell(k_\ell+K)^{3/2}
             \log(k_\ell+K+1)\\
&\le C(K+1)^{3/2}
        \log((K+1)r+1)\sum_\ell k_\ell^{3/2}\\
&\le C((K+1)r)^{3/2}\log((K+1)r+1).
\end{aligned}
\]
This proves (6). The step that fixes the whole support union \(U\), rather than stopping after one minimal subcover, is essential: it preserves the hypotheses on all remaining coordinates.

**Integer-valued corollary.** If every affine factor is integer-valued on the cube and \(F\) is ternary, then at every nonzero point all factors are nonzero integers with product \(1\) or \(-1\). Hence every individual factor is \(1\) or \(-1\), so \(K\le2\). Consequently
\[
n=O(r^{3/2}\log(r+1)).
\tag{14}
\]
This permits arbitrary signed integer coefficients, shared variables, redundant factors, and unbounded factor values at points where another factor vanishes. In particular it excludes \(n\ge r^{2-o(1)}\) for this integer-product strategy.

### Gaps

- Equation (14) bounds variables by the number of factors. It is **not** an inequality in the actual Boolean degree: raw degree and factor count can exceed the degree after cube reduction or Boolean labelling.
- Therefore (14) neither proves source20 for every function admitting an integer-factor expression nor resolves unrestricted Boolean functions. It excludes the particular near-quadratic-in-factor-count counterfamily criterion.
- A small alphabet for the whole product does not by itself bound the individual spectra (7) for real factors.

## What exact uniform construction gap remains?

### Takeaway

The remaining product route requires substantially growing spectra of factor values on genuinely nonzero inputs, not merely large coefficients hidden behind zeros. It also requires almost all variables to affect at least three factors: arbitrary signed real products whose variables each affect at most two factors satisfy \(n\le14r\). A near-quadratic family would need \(\max_j|V_j|\ge r^{1/3-o(1)}\). No such family was constructed.

### Cited Findings

- The recursive restriction uses exactly the ordinary essential-cover theorem cited above. The stronger all-points/all-coordinates condition in [Sauermann and Xu, Nondegenerate hyperplane covers of the hypercube](https://arxiv.org/pdf/2507.00773) is not assumed and has not been inferred from (2).
- The [prior Pfaffian notes](../Hexagon%20global%20witness%20constructions/pfaffian.md) retain arbitrary noncommuting higher-rank linear skew pencils as an open construction class. The present commuting-product argument does not classify those pencils.

### Inferences

If \(K=r^{o(1)}\), (6) gives
\[
n\le r^{3/2+o(1)},
\]
so small-spectrum real products also cannot meet the near-quadratic factor-count criterion. Conversely, if \(n\ge r^{2-o(1)}\), (6) forces
\[
K=\max_j|V_j|\ge r^{1/3-o(1)}.
\tag{15}
\]
This is a necessary condition only. It neither constructs a family nor says that all factors must have many nonzero-set values.

Large values at zero-masked inputs do not evade the theorem. For example
\((1-x)(1-y+Mx)\) can have arbitrarily large second-factor values when \(x=1\), but its nonzero-set spectra remain small; those masked values never enter (7).

The finite-alphabet version also has a precise arithmetic scope. If integer-valued factors have product alphabet \(A\subset\mathbb Z\), every nonzero-set factor value divides some nonzero \(a\in A\). Hence
\[
K\le \left|\bigcup_{a\in A\setminus\{0\}}
      \{d\in\mathbb Z\setminus\{0\}:d\mid a\}\right|.
\]
The spectrum theorem applies with this bound. A small number of alphabet values does not force a small divisor union when their magnitudes or arithmetic complexity grow.

For completeness, if a real product has a **proved** finite alphabet \(A\), with \(1\in A\) and \(0\in A\), the explicit label
\[
h(t)=\prod_{a\in A\setminus\{0\}}(1-t/a)
\]
makes \(h(F)\) Boolean, zero at the origin and one at all singletons. Its degree is at most \(r|A\setminus\{0\}|\). This is an upper bound and a Booleanity proof; it is not a lower bound on its actual degree and supplies no missing all-cube alphabet construction.

**The direct all-pairs packing fails.** Treat the two factors in (3) as local slots \(A,B\). Each core variable \(x_1,x_2,x_3\) has coefficient column \((1,\tfrac12)\); \(y\) has \((1,-\tfrac12)\); and \(z\) has \((-2,1)\), in the convention \(L=1-\sum a_ix_i\). When cells share one factor, their contributions add inside that shared affine form.

Two cells sharing their \(A\)-slot, with one core variable selected from each, therefore give
\[
(1-1-1)(1-\tfrac12)(1-\tfrac12)=-\tfrac14.
\]
If a first cell's \(A\)-slot is a second cell's \(B\)-slot, select a core variable of the first and the \(z\)-variable of the second. Their value is
\[
(1-1-1)(1-\tfrac12)(1-(-2))=-\tfrac32.
\]
For two cells sharing their \(B\)-slot, select the two \(z\)-variables. The value is
\[
(1-1-1)(1-(-2))^2=-9.
\]
In each case the two other slots are distinct, and all unselected variables and unaffected factors have value zero and one respectively. These are exact two-input failures, not an assumption that local ternarity composes.

**A uniform obstruction to every two-factor-supported repair.** The following theorem also permits arbitrary cross-cell coefficient changes within two-factor supports:
\[
\boxed{\text{If every variable affects at most two factors in (1), then }n\le14r.}
\tag{16}
\]
Here the factors and coefficients are real, can have either sign, and obey (2). The hypothesis does not bound the factors individually or their nonzero-set spectra.

Partition the coefficient columns into two classes. Columns whose entries are all zero or one form a subproduct restriction with at most \(2r\) variables by (5), with \(\delta=1\). Every other column, having support at most two, must contain exactly one coefficient equal to one because of the singleton-zero condition. Its other nonzero coefficient is some \(t\notin\{0,1\}\). Orient its support pair from the coefficient-one factor, called its anchor, toward the other factor.

Suppose one anchor had nonunit columns leading to three distinct other factors, with other coefficients \(t_1,t_2,t_3\). Write \(w_i=1-t_i\ne0\). Selecting any two of these variables gives the value
\[
-w_iw_j\in\{1,-1\}.
\tag{17}
\]
These pair values cannot be zero. The three pair equations imply
\[
|w_1|^2=\frac{|w_1w_2||w_1w_3|}{|w_2w_3|}=1,
\]
and similarly \(|w_2|=|w_3|=1\). Selecting all three variables then gives
\(-2w_1w_2w_3\), of absolute value two, a contradiction. Thus every anchor has at most two distinct outgoing neighbors, so all nonunit columns use at most \(2r\) distinct unordered support pairs.

Each such support pair carries at most six variables. Indeed, restrict to columns supported on that pair and fix all other variables to zero. The surviving product has only two nonconstant affine factors, so its Boolean reduction is a normalized ternary quadratic in, say, \(q\) variables:
\[
G=1-\sum_{i=1}^q z_i+\sum_{i<j}b_{ij}z_iz_j.
\]
Pair evaluations give \(b_{ij}\in\{0,1,2\}\). Triple evaluations show that every three vertices contain a positive-coefficient pair. The support graph therefore has independence number at most two, while full-input ternarity gives \(\sum b_{ij}\le q\). The triangle-free complement bound gives at least
\(\binom q2-\lfloor q^2/4\rfloor\) support edges, which exceeds \(q\) for every \(q\ge7\). Hence \(q\le6\). This reasoning concerns the Boolean-reduced quadratic; it does not reuse the invalid raw-rank argument for higher-rank updates.

There are consequently at most \(12r\) nonunit columns and at most \(2r\) zero-one columns, proving (16). In any larger product, restriction to its variables affecting at most two factors preserves (2), so **that subfamily also has at most \(14r\) variables**. Thus a near-quadratic family requires all but \(O(r)\) variables to affect at least three factors. The theorem does not exclude such denser support or general noncommuting pencils.

No broad cube grid, new rank computation, numerical optimizer, or parameter menu was run. The positive product identity (3)–(4), the coefficient peeling bound (5), and the recursive theorem (6)–(14) are exact uniform arguments.

### Gaps

- No unrestricted real or rational near-quadratic product family with a proved bounded whole-product alphabet was found.
- No theorem bounds the spectra (7) subpolynomially for arbitrary real factors; imposing that as an assumption would discard the remaining route.
- Independent two-slot gadget packing and every real signed two-factor-supported coupling are excluded, but variables affecting three or more factors remain outside that obstruction.
- No actual-degree theorem bridges a large factor count to the required sensitivity exponent in the presence of cancellation.
- No noncommuting higher-rank family was investigated in this focused product round.
- The user's full objective remains active and unachieved. These class obstructions and finite controls are progress only; no complete solution or Lean verification is claimed.

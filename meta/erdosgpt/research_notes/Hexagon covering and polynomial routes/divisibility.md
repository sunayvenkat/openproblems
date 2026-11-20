# Erdős13 general divisibility and the related Erdős789 extraction problem

The full goal was **not achieved**. No new complete solution or asymptotic counterexample was found. The results below are audited source scopes, exact obstructions to proposed proof mechanisms, and two explicitly bounded construction models. Neither a failed model nor the already solved two-summand theorem counts as solving the general target.

## What exactly must an all-order divisibility proof establish?

### Takeaway

The target requires a constant additive error for every fixed order, with repeated larger summands allowed. Bedert's sharp two-summand theorem is genuine groundwork, but the inspected Hexagon sum–difference result does not supply its essential arithmetic-progression and residue packing statements at arbitrary order.

### Cited Findings

- The live target is `Erdos13.erdos_13.variants.general`. For every natural number (r), it asks for a real constant (C_r) such that every (A\subseteq[1,N]) satisfying
  \[
  a\nmid b_1+\cdots+b_r\qquad
  (a,b_i\in A,\ a<b_i\text{ for every }i)
  \]
  obeys \(|A|\le N/(r+1)+C_r\). The (b_i) form a function on `Fin r`, so repetitions are permitted. — [live target](https://conjectures.io/problems/erdos13-erdos-13-variants-general), [pinned source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/13.lean).
- Bedert proves the (r=2) bound with an absolute additive constant, and the exact upper bound \(\lceil N/3\rceil\) for sufficiently large (N). His proof uses induction, multiplicative folding, divisibility packing, and a precise sumset alternative: either a two-set sumset grows substantially or it contains a long arithmetic progression of controlled common difference. The upper-tail, middle-tail, and sparse-tail cases use different interval and residue arguments. — [Bedert, *On a problem of Erdős and Sárközy about sequences with no term dividing the sum of two larger terms*, Theorems1–2 and proof](https://arxiv.org/html/2301.07065).
- Hexagon2610.00135, Logan J. Kleinwaks, proves \(|X-Y|\le|X+Y|^\lambda\) in every abelian group, with \(\lambda=(9451e-3286)/(5378e+787)=1.454277448906\ldots\). Its representative coupling, entropy certificate, and multiscale transfer bound sum–difference cardinality exponents; the stated results do not assert long arithmetic progression containment or the exact divisibility packing needed here. — [Theorems2.1–2.2 and Sections2,4–7](https://hexagonmath.org/pdf/2610.00135v1).
- A relevant iterated-sumset statement is Lemma2.2 of the linked author-hosted paper: if each of \(S_1,\ldots,S_\ell\) has at least (n\ge3) elements in an interval of (q+1) integers and is not contained in an arithmetic progression with step greater than one, then \(\ell\ge2\lceil(q-1)/(n-2)\rceil\) guarantees an interval of length at least \(\ell(n-1)+1\) in their sum. — [author-hosted paper, Lemma2.2, attributed there to Lev](https://www.its.caltech.edu/~dconlon/subset_sums.pdf).

### Inferences

Write (P_r(A)) for the forbidden-divisibility property above.

1. **The density scale is sharp.** For (r\ge1), the interval \(A=(rN/(r+1),N]\cap\mathbb Z\) has (P_r): a sum of (r) larger elements is strictly greater than (ra), and is at most (rN<(r+1)a), leaving no integer multiple of (a). It has size (N/(r+1)+O_r(1)). For (r=0), the empty tuple has sum zero, so the property forces (A=\varnothing).
2. **Induction in the summand number does not immediately close the problem.** If (d\mid r), then (P_r\Rightarrow P_d), by repeating a forbidden (d)-tuple (r/d) times. The resulting bound (N/(d+1)+O_d(1)) is weaker than the required one when (d<r). In particular, primitiveness and the known two-summand theorem do not settle all orders.
3. **The inspected entropy theorem loses the relevant scale.** For dense interval sets, sumsets and difference sets already have cardinality of order (N). A comparison (O(N)\le O(N^{1.454\ldots})) leaves polynomial slack. It does not produce the linear exclusion of folded positions used in Bedert's proof. A new sharp packing/structure argument is necessary, rather than a substitution of this exponent.
4. **The quoted iterated-sumset input has an exact-order restriction.** Substituting \(\ell=r\) requires its explicit density and common-difference hypotheses. Increasing \(\ell\) until the theorem applies is invalid: (P_r) excludes exactly (r) summands, not all longer sums. Even an all-order asymptotic density theorem would still leave the catalogue's (O_r(1)) error unproved.

### Gaps

- No all-order replacement was derived for Bedert's interval/residue packing with bounded additive error. His headline statements and the relevant structural parts of his proof were read; this was not a complete independent verification of every case in the 43-page proof.
- Neither inspected Hexagon result states the general divisibility conclusion. No new source-to-target theorem bridge is established.
- A fixed (N) excess over (N/(r+1)), or an (o(N)) error bound, would not refute or prove this target respectively.

## Can a scalable residue construction refute the divisibility target?

### Takeaway

The repeated-summand condition alone is substantially too weak, so a proof using only pairwise ratio exclusions cannot suffice. Exact models for one rational interval and for several fixed rational cells found no scalable counterexample in their prescribed finite menus; they make no claim about arbitrary moduli, meshes, or sets.

### Cited Findings

- The one-interval model and its direct tuple controls are recorded in [check_divisibility_residues.py](check_divisibility_residues.py) and [divisibility_residue_checks.json](divisibility_residue_checks.json). The completed run enumerated every nonempty proper residue subset for moduli2–14, at each (r=3,4,5,6): 32,738 profiles per order, 130,952 total. No tested density exceeded (1/(r+1)).
- The separate rational-cell model, with all repeated summand-cell multisets, is [check_divisibility_cells.py](check_divisibility_cells.py), with [results](divisibility_cell_checks.json). The three specified cases (r=3,(J,m)=(8,2),(12,3)), and (r=4,(J,m)=(10,2)) produced 1,217, 32,672, and 10,765 distinct hyperedges. HiGHS reported optima4,9,4 selected cells, respectively, giving exactly (1/4,1/4,1/5). All returned profiles passed a separate scan using exact integer inequalities. All processes terminated normally; none is pending.

### Inferences

**A rigorous obstruction to the repeated-only proof mechanism.** Put
\[
A_N=\{a:N/2<a\le N\}\setminus
\{a:N/2<a\le2N/3,\ a\text{ even}\}.
\]
Then \(|A_N|=5N/12+O(1)\). If (a<b\) are both in the upper half and (a\mid2b), the integer (2b/a) lies strictly between2 and4, hence equals3. Thus (a) must be even and (a\le2N/3), and has been removed. Consequently (a\nmid2b) for all increasing pairs in (A_N), despite density (5/12>1/3). It does not have the full (P_2) property: at (N=12), the set is \(\{7,9,10,11,12\}\), and (7\mid9+12). This disproves sufficiency of the weaker mechanism, not the conjecture. The exact extremal density for this weaker property was not established here.

**An arbitrary-tail shadow bound also fails.** Let (U\subset(2N/3,N]) consist of integers congruent to1 modulo60, and let (I=(N/3,2N/3]\). If (x\in I) divides some element of (U+U), its quotient is3,4,or5. But every sum in (U+U) is2 modulo60, so none is divisible by3,4,or5. Thus this tail of size (N/180+O(1)) excludes no positions in (I) by this particular divisor-shadow rule. This is only a countermodel to a proposed stand-alone tail lemma; it is not an admissible full (P_2) construction.

**One-interval construction formula.** Fix (r,d\) and a nonempty residue set (S\subseteq\mathbb Z/d\mathbb Z). Here (rS) denotes the exact (r)-fold sumset, allowing repetitions. Define
\[
K=\min\{k>r:(k\cdot S)\cap rS\ne\varnothing\},
\qquad
A_N=\{n:rN/K<n\le N,\ n\bmod d\in S\}.
\]
The minimum exists with (K\le r+d): (k=r+d) works using a repeated single residue. A forbidden configuration in (A_N) would have quotient (r<k<K), contradicting the definition of (K). Hence this is a valid family for every (N), of density
\[
\delta=\frac{|S|}{d}\left(1-\frac rK\right).
\]
A strict improvement over (1/(r+1)) would be a full counterexample. In the completed bounded model, the best proper profiles were (13/[14(r+1)]); the full residue set gives the usual top interval and density exactly (1/(r+1)).

**Several-cell construction and its exact feasibility test.** Fix (J,m\). Cell ((j,c)) consists of integers
\[
jN/J<n<(j+1)N/J,\qquad n\equiv c\pmod m.
\]
For anchor cell ((j_0,c_0)), summand cells ((j_i,c_i)) (repetitions allowed), and integer quotient (k>r\), a necessary congruence is \(\sum c_i\equiv kc_0\pmod m\). In units of (N/J\), an interior real configuration exists exactly when some (a\) satisfies
\[
j_0<a<j_0+1,\quad a<\min_i(j_i+1),\quad
\sum_i\max(j_i,a)<ka<\sum_i(j_i+1).
\]
The function \(ka-\sum_i\max(j_i,a)\) is continuous and strictly increasing, since its slope is at least (k-r>0\). Its permissible upper endpoint is (h=H/k\), where
\[
H=\min\{k(j_0+1),\ k\min_i(j_i+1),\ \sum_i(j_i+1)\}.
\]
The exact test is therefore
\[
H>kj_0,\qquad \sum_i\max(kj_i,H)<kH.
\]
Every selected cell combination passing this conflict test is prohibited as a hyperedge. Avoiding all hyperedges excludes every actual integer forbidden configuration. Conversely, when the strict real inequalities and congruence hold, a real solution can be approximated in the prescribed residue lattice for all sufficiently large (N\): choose the anchor and (r-1\) summands in their residue classes near a fixed interior solution, and use the equation to determine the final summand. The bounded adjustment stays inside all strict inequalities.

The (j=0\) cells can be discarded in this whole-cell ansatz: for any residue (c\), the self-cell tuple with (k=r+m/\gcd(c,m)\) satisfies the congruence and has an interior solution near zero. For (j_0\ge1\), only (k j_0<rJ\) is possible, so the finite enumeration includes every quotient. A legal profile with (t\) cells has size \(tN/(Jm)+O_{J,m}(1)\); interval endpoints contribute only (O_J(1)\). Thus a strict density improvement would refute the fixed-(r\) conjecture asymptotically, not merely create a finite excess. None appeared in the stated menu.

### Gaps

- Solver optimality is a numerical HiGHS report, not a separately certified exact upper-bound proof for the finite hypergraphs. Feasibility of the returned profiles was checked with exact arithmetic. No positive candidate depended on an optimizer tolerance.
- Neither bounded menu rules out larger meshes, different moduli, several-scale constructions, or arbitrary (P_r\) sets. No further model or search was launched after this menu.

## Does the new zero-sum theorem close either Erdős13 or Erdős789?

### Takeaway

It does not provide a complete bridge to either inspected target. The natural length tag for exact-(r\) sums is false without an enlarged group, and the valid repair loses the quantitative bound. Erdős789 still requires a universal square-root extraction theorem, which is not supplied by a lower bound on the number of subset sums of an already zero-sum-free set.

### Cited Findings

- Hexagon2610.00599, Chao Liu, defines zero-sum-free sets by exclusion of every nonempty zero-sum subset. Its Theorem1.1 states that a zero-sum-free (k\)-element set in any finite abelian group has at least
  \[
  k^2/2-13k\log(k+1)-116k
  \]
  distinct nonempty subset sums. Corollary1.2 gives \(\operatorname{Ol}(G)\le\sqrt{2|G|}+13\log(|G|+1)+266\). The leading constant in the Olson estimate is explicitly credited to earlier work; the claimed improvement is in its error term. The repeated-support part assumes zero-sum-freeness of multiple copies, not merely absence of sums of one specified length. — [definitions, Theorem1.1, Corollary1.2, Lemma3.3](https://hexagonmath.org/pdf/2610.00599v1).
- The live target `Erdos789.erdos_789.variants.sq` asks for \(h(n)=\Theta(\sqrt n)\). The pinned definition requires a subset (B\) of every (n\)-element integer set such that equal sums over **nonempty subsets** (S,T\subseteq B\) imply \(|S|=|T|\). Terms within a subset are distinct; the two subsets may overlap. The source records \((n\log n)^{1/3}\ll h(n)\ll\sqrt n\), marking the upper bound and the cube-root-logarithmic lower bound as solved and the universal square-root lower bound as open. — [live target](https://conjectures.io/problems/erdos789-erdos-789-variants-sq), [pinned definition and variants](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/789.lean).
- Erdős's 1973 survey, printed p.130, states the arbitrary-set definition, attributes the square-root upper bound to Straus, and announces Choi's improved lower bound. Choi's publisher abstract confirms that his 1974 paper treats this extraction function for nonzero integers. — [Erdős, *Problems and Results on Combinatorial Number Theory*, p.130](https://www.renyi.hu/~p_erdos/1973-21.pdf), [Choi, *On an extremal problem in number theory*, DOI10.1016/0022-314X(74)90048-1](https://www.sciencedirect.com/science/article/pii/0022314X74900481).

### Inferences

**Why a length tag modulo (r\) is invalid for13.** Fix (r=3\), (a=31\), and (B=\{1,\ldots,10\}\subset\mathbb Z/31\mathbb Z\). Every sum of exactly three elements of (B\), even allowing repetitions, lies between3 and30, so is nonzero modulo31. But the six distinct tags
\[
\{(b,1):b\in\{1,2,3,6,9,10\}\}
\subset\mathbb Z/31\mathbb Z\times\mathbb Z/3\mathbb Z
\]
sum to zero: their first-coordinate sum is31 and their second-coordinate sum is6. The tag detects lengths divisible by (r\), not length exactly (r\).

**A valid tag has the wrong size.** For a distinct residue set (B\subset\mathbb Z/a\mathbb Z\) avoiding zero sums of exactly (r\) distinct elements, choose (M>|B|+r\) and put
\[
X=\{(b,1):b\in B\}\cup\{(0,-r)\}
\subset\mathbb Z/a\mathbb Z\times\mathbb Z/M\mathbb Z.
\]
A nonempty zero-sum subset without the anchor would have positive length at most \(|B|<M\), impossible in the second coordinate. With the anchor, that coordinate is (s-r\), whose absolute value is less than (M\), so it vanishes precisely at (s=r\); the first coordinate is then excluded by hypothesis. Thus (X\) is genuinely zero-sum-free. Applying the Olson estimate gives only
\[
|B|+1\ \lesssim\ \sqrt{2a(|B|+r+1)},
\]
or roughly \(|B|\lesssim2a\), already weaker than the elementary \(|B|\le a\). Future elements of (A\) need not be distinct modulo (a\), causing a further loss before this construction is even available. This valid encoding does not yield (N/(r+1)+O_r(1)\).

**Zero-sum-freeness is not789 homogeneity.** The set \(\{1,2,3\}\) in \(\mathbb Z/7\mathbb Z\) is zero-sum-free, but as integers it has the unequal-cardinality equality (3=1+2\). More generally, every positive integer set is zero-sum-free after embedding into a sufficiently large cyclic group, whereas most such sets are not homogeneous. A theorem that counts its subset sums alone cannot be used as an extraction theorem without a new argument.

**Naive inclusion-maximality can fail even at constant size.** Under the exact nonempty-subset convention, \(B=\{0\}\) is homogeneous but inclusion-maximal in every larger ambient set containing zero: adjoining (x\) gives equal sums on \(\{0,x\}\) and \(\{x\}\), of sizes2 and1. Removing zero does not fix the general signed case: \(B=\{-1,1\}\) is homogeneous, but adjoining any other (x\) gives \(\{-1,1,x\}\) and \(\{x\}\), of sizes3 and1. These are obstructions to a maximality proof, not upper bounds for the largest homogeneous subset of those ambient sets.

One may pass to a subset of one sign, losing at most a factor of two after discarding zero. For positive (B\), if adjoining (a\) destroys homogeneity, cancellation must leave (a\) on just one side, so (a\) is a signed sum of elements of (B\) with coefficients in \(\{-1,0,1\}\). A maximal positive (B\) of size (k\) therefore gives at most an exponential ambient cover, \(|A|\le k+3^k\); this observation yields only a logarithmic guarantee. It does not give a polynomial lower bound.

**The square-root upper bound is not the missing result.** For a homogeneous (k\)-element (B\subseteq[1,n]\), its restricted sumsets (j\wedge B\), (1\le j\le k\), are pairwise disjoint. A strictly increasing chain of (j\)-subsets, moving their sorted indices one at a time, gives \(|j\wedge B|\ge j(k-j)+1\). All nonempty sums lie in \([1,kn]\). Consequently
\[
\frac{k(k^2+5)}6
=\sum_{j=1}^k\bigl(j(k-j)+1\bigr)\le kn,
\]
so (k^2+5\le6n\). This elementary bound already supplies (O(\sqrt n)\) for the ambient interval and illustrates the direction of the counting argument: it bounds the size of a homogeneous set inside one special ambient set; it does not produce one inside every ambient set. It is a rederivation of a known exponent, not a new solution.

### Gaps

- The universal lower bound \(h(n)\gg\sqrt n\) remains unproved here. No maximality, tagging, or subset-sum-growth argument in this investigation supplies it.
- The original Choi full-text fetch was blocked and the publisher abstract omits its mathematical formulas in the available rendering. The exact recorded lower formula is supported by the pinned source and Erdős's announcement; this note does not claim an independent audit of Choi's proof. The OCR of the later additions to Erdős's 1965 survey has a different-looking logarithmic factor, so it was not used to choose that exponent.
- The inspected Hexagon hypotheses were checked at theorem and relevant mechanism depth. No independent verification of its entire manuscript is asserted. Even granting its stated theorems, the transfers attempted above do not close either live target.

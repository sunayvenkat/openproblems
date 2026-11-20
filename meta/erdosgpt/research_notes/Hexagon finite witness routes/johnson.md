# Erdős 835: complement closure, extension, and the topological gap

Research round: 15 November 2026 UTC. **No finite positive witness and no universal nonexistence proof were obtained.** The known small cases and divisibility exclusions do not settle this existential problem. This note records the exact surviving problem, the relevant Hexagon framework, and a proved extension equivalence that removes a possible ambiguity about complement closure.

## What would constitute a complete solution?

### Takeaway

One must either construct a colouring for one \(k>2\), or prove that none exists for every such \(k\). After the known exclusions, the remaining parameters have \(k+1\) prime; the first candidate is \(k=16\). A new exclusion at a single fixed \(k\) would be partial.

### Cited Findings

The [live target](https://conjectures.io/problems/erdos835-erdos-835) asks whether all \(k\)-subsets of a \(2k\)-set can be coloured with \(k+1\) colours so that the \(k\)-subsets of every \((k+1)\)-set display all colours. The [primary formal source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/835.lean) states the existential problem and its equivalent Johnson-graph formulation \(\chi(J(2k,k))=k+1\). It separately records the known small, odd, and composite-parameter exclusions.

The [earlier targeted audit](../Hexagon%20conjecture%20solution%20search/erdos835_targeted.md) records the precise small-case sources. In particular, [Kramer–Mesner](https://www.sciencedirect.com/science/article/pii/0097316574900545) prove that at most two small Witt systems \(S(5,6,12)\) can be mutually disjoint; seven are required at \(k=6\). [Brouwer's Johnson table](https://aeb.win.tue.nl/graphs/Johnson.html) excludes \(k=4\) and \(k=6\). Derived-design obstructions exclude \(k=10\) and \(k=12\); the latter follows from [Östergård–Pottonen's nonexistence theorem](https://pottonen.kapsi.fi/nonexistence.pdf). None of these is a universal theorem for the remaining primes.

### Inferences

Any two adjacent Johnson vertices lie among the facets of their \((k+1)\)-element union. Thus the required property is precisely a proper \((k+1)\)-colouring. The \(k+1\) extensions of any fixed \((k-1)\)-set form another clique. Consequently every colour class is a Steiner system

\[
S(k-1,k,2k),
\]

and the full colouring is a partition into \(k+1\) such systems. A single Steiner system does not suffice.

For one colour class, the number of blocks containing a fixed \(j\)-set is

\[
\lambda_j=\frac{\binom{2k-j}{k-j}}{k+1}\qquad(0\le j<k).
\]

**Correction to the earlier audit's divisibility explanation.** Its composite exclusion is correct, but its assertion that the relevant numerator is one modulo a prime divisor is inaccurate. The valid valuation argument is as follows. Put \(p=k+1\), let \(q\mid p\) be prime, and suppose \(p\) is composite. Then \(q\le k\), so \(j=k-q\) is permitted. We have

\[
\binom{p+q-1}{q}
=\frac pq\prod_{i=1}^{q-1}\frac{p+i}{i},
\qquad
v_q\binom{p+q-1}{q}=v_q(p)-1.
\]

The product consists of \(q\)-adic units. The numerator therefore fails divisibility by \(p\), making \(\lambda_{k-q}\) nonintegral. For prime \(p\), all these standard divisibility conditions pass, since \(\binom{p+t-1}t\) is divisible by \(p\) for \(1\le t<p\).

**Complement closure is forced.** Fix a block \(B\) in one class and count class blocks disjoint from it by inclusion–exclusion. The result is

\[
n_0(B)=\frac{1+(-1)^k k}{k+1}.
\]

For odd \(k>1\) it is negative, ruling out the design. For even \(k\) it equals one. Since the only \(k\)-set disjoint from \(B\) is \(B^c\), every class is complement closed. Thus the putative colouring descends to the folded Johnson graph. This is a proved constraint, not an additional assumption or a solution.

### Gaps

The remaining prime parameters are unbounded. Standard divisibility, complement closure, and the known small-design obstructions do not exclude them all. At \(k=16\), a colouring would partition \(\binom{32}{16}=601080390\) vertices into seventeen classes; no unrestricted finite witness was produced.

## Does a Hexagon theorem or the folded graph's topology close the gap?

### Takeaway

The relevant Hexagon result supplies a finite certification framework, not a theorem about the required Johnson adjacency. A newly inspected topological theorem identifies a nontrivial double-cover obstruction in the folded graph, but no argument forces an optimal colouring to preserve that obstruction. Nontrivial fundamental group alone does not prohibit a colouring.

### Cited Findings

A targeted title-and-abstract search of the 999-work Hexagon snapshot found one direct generalized-Johnson result: [2611.00358v2, *The independence number of the generalized Johnson graph J(13,5,3)*](https://hexagonmath.org/pdf/2611.00358v2). Its Theorem 1.1 proves independence number 33, where adjacency means intersection size three. Its proof fixes a vertex, performs orbital branching, and certifies 200 finite residual clique problems. The paper carefully distinguishes this from forbidding all distances below a minimum code distance.

[Burkey–Martin–Oulon, *On Lewis's homotopy in distance-regular graphs*, October 2026](https://arxiv.org/html/2610.33869v1), Theorems 5.1 and 5.5, proves that the triangle-filled Johnson complex is simply connected. For the folded Johnson graph with \(k>3\), its corresponding complex has fundamental group \(\mathbf Z/2\mathbf Z\); filling all cycles through length \(k\) kills that group. Section 5.1 describes the antipodal double cover explicitly. This is a genuine topological theorem, but it is not a chromatic-number theorem.

### Inferences

The exact Hexagon adjacency is intersection \(5-2\), while 835 requires intersection \(k-1\). No graph embedding, independence-number inequality, or uniform reduction connecting those statements was established. Reusing the certifying method at one new \(k\) could at most give a fixed-parameter exclusion. It would solve the existential problem only if it produced a positive colouring, or if accompanied by a theorem treating every remaining parameter.

For even \(k\), complement closure gives a proper colouring of the quotient whose vertices are complementary pairs \(\{B,B^c\}\). Two pairs are adjacent when representatives intersect in \(k-1\) or one point. Equivalently, on \((k-1)\)-subsets of a \((2k-1)\)-set, folded adjacency is intersection \(k-2\) or zero.

The topological result does not yield a contradiction merely by comparing fundamental groups. Any proper \(p\)-colouring induces a simplicial map from the clique complex into the \((p-1)\)-simplex: a clique maps injectively to a face. The target is contractible, so the induced homomorphism on fundamental groups is trivial. A simplicial map need not induce an injection on fundamental groups. One would have to prove an additional property forcing a nontrivial image of the folded graph's generator, or compute an appropriate equivariant obstruction for a colouring complex. Neither property follows from the quoted fundamental-group theorem, and neither was proved here.

The known pairwise spectral formulation also remains insufficient. The earlier audit constructs a feasible positive semidefinite pair model at every surviving prime. Repeating a two-point Hoffman or association-scheme calculation does not repair the missing higher-order compatibility.

### Gaps

No forced nontrivial map on fundamental groups, colouring-complex index bound, or all-prime higher-order association-scheme obstruction was found. The existence of the double cover is established; its claimed incompatibility with a \((k+1)\)-colouring would be a new, unproved bridge.

## Can complement closure be turned into an exact constructive reduction?

### Takeaway

Yes: for even \(k\), there is an exact extension correspondence with large sets of \(S(k-2,k-1,2k-1)\) systems. Every single derived system automatically has the intersection property needed for extension. This removes the need to search separately for complement symmetry, but it does not supply the required large set.

### Cited Findings

The design definitions and Johnson-colouring interpretation are those of the primary sources above. The extension proof below is reconstructed directly by inclusion–exclusion; no generic design-existence theorem is invoked. Fixed-strength asymptotic existence results cannot be substituted for the parameters here, where the strength grows with the ground-set size.

### Inferences

Let \(k\) be even, put \(\ell=k-1\) (so \(\ell\) is odd), and let \(X\) have size \(2\ell+1\). Suppose \(\mathcal D\) is a Steiner system

\[
S(\ell-1,\ell,2\ell+1).
\]

For any \(\ell\)-set \(T\subseteq X\), write \(d(T)=1\) when \(T\in\mathcal D\) and zero otherwise. The number \(a(T)\) of blocks in \(\mathcal D\) disjoint from \(T\) is

\[
\boxed{a(T)=1-d(T).}
\tag{1}
\]

To prove (1), the number of blocks through a \(j\)-subset, for \(j<\ell\), is

\[
\lambda_j=\frac{\binom{2\ell+1-j}{\ell-j}}{\ell+2}.
\]

Apply inclusion–exclusion over subsets of \(T\). If the same formula were used also at \(j=\ell\), the resulting alternating sum would equal

\[
\frac{\binom{\ell+1}{\ell}}{\ell+2}=\frac{\ell+1}{\ell+2};
\]

this is the count of all \(\ell\)-subsets disjoint from \(T\), divided by \(\ell+2\). The actual final term is \((-1)^\ell d(T)\), instead of \((-1)^\ell/(\ell+2)\). Since \(\ell\) is odd, the correction is \(-d(T)+1/(\ell+2)\), proving (1).

In particular, distinct blocks of \(\mathcal D\) are never disjoint. Introduce a new point \(\infty\) and define

\[
\mathcal E(\mathcal D)=
\{\{\infty\}\cup A:A\in\mathcal D\}
\;\cup\;
\{X\setminus A:A\in\mathcal D\}.
\]

This is an \(S(k-1,k,2k)\) system:

- A \((k-1)\)-set containing \(\infty\) is contained in exactly one block of the first type, by the derived Steiner property.
- An old \((k-1)\)-set \(T\subseteq X\) lies in a first-type block exactly when \(T\in\mathcal D\). By (1), it lies in exactly \(1-d(T)\) blocks of the second type. Thus its total multiplicity is one.

The extension is complement closed. Conversely, deriving an \(S(k-1,k,2k)\) system at \(\infty\) recovers \(\mathcal D\), and complement closure forces all the other blocks. The extension is therefore unique.

This correspondence preserves full partitions. If \(\mathcal D_1,\ldots,\mathcal D_{k+1}\) partition all \((k-1)\)-subsets of \(X\), then the extensions partition both the \(k\)-sets containing \(\infty\) and those not containing it. Conversely, deriving a full partition gives that large set. Hence, for even \(k\),

\[
\boxed{
\text{835 at }k
\iff
\text{a large set of }k+1\text{ systems }S(k-2,k-1,2k-1).
}
\]

At \(k=16\), this means seventeen \(S(14,15,31)\) systems partitioning all fifteen-subsets of a 31-set. Further derivations impose lower-strength large-set conditions, but a solution to a lower-strength condition alone does not supply an inverse extension through every level.

### Gaps

No such large set was constructed for any surviving parameter, and no theorem was proved excluding all of them. The exact extension correspondence is the completed constructive reduction from this round. The complete existential problem remains unresolved by this investigation. No search process is left running.

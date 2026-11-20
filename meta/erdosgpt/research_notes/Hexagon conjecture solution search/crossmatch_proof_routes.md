# Crossmatched proof routes

## Do the new Hexagon permanent counterexamples resolve listed targets?

### Takeaway
They resolve their own precisely stated questions, but I found no direct implication to an active Conjectures.io matrix target. They must not be presented as a solution merely because all involve permanents.

### Cited Findings
- Hexagon 2611.00424v1 constructs an 11 by 11 sign matrix with permanent 2029568 and excludes that absolute permanent for every sign matrix with all subdiagonal entries positive. This resolves Ingram–Razborov triangular realization, also called AC-12 in OpenProblemsInNLA. [Primary source](https://hexagonmath.org/2611.00424v1).
- Hexagon 2611.00198v1 gives complex rank-two order-twelve and real rank-three order-twenty-one counterexamples to a principal-minor inequality derived from Drury's conjecture. [Primary source](https://hexagonmath.org/2611.00198v1).
- Hexagon 2611.00429v1 proves the author's quadratic permanental inequality only through order five; its implications to Lieb dominance and Chollet do not make it an all-order theorem. [Primary source](https://hexagonmath.org/2611.00429v1).
- The listed block-permanent target concerns arbitrary complex Hermitian PSD block matrices, with an equality characterization; the normal-matrix target concerns det(A+B) in a convex hull of eigenvalue pairing products; the Hadamard target concerns nonvanishing permanents of every real Hadamard matrix of order greater than two. [Catalogue](https://conjectures.io/problems).

### Inferences
The Drury and triangular-realization examples do not directly violate any of these three statements. A separate embedding theorem would be needed. The local workspace already contains extensive Marcus block and normal-matrix searches, so those are high-risk repetition rather than the easiest fresh route.

### Gaps
I have no complete new-target proof or counterexample from these permanent sources.

## Which finite targets offer concrete algebraic reductions?

### Takeaway
Erdos835 has a clean exact design reformulation, but it is not an easy finite coloring problem. Other numerical witness targets are easy to state and hard to make finite in advance.

### Cited Findings
- The target asks whether for some k greater than two, the k-subsets of a 2k-element set can receive k+1 colors such that every (k+1)-subset has all colors among its k-subsets. [Target](https://conjectures.io/problems/erdos835-erdos-835).
- Other existential finite targets include one n greater than 24 with max over m<n of m+tau(m) at most n+2, and eleven consecutive primes in arithmetic progression. [Erdos647](https://conjectures.io/problems/erdos647-erdos-647); [Erdos141](https://conjectures.io/problems/erdos141-erdos-141-variants-eleven).
- The catalogue also contains the ratio targets 4 and 25 for products of equal-length disjoint consecutive integer blocks. [Erdos686 four](https://conjectures.io/problems/erdos686-erdos-686-variants-four); [Erdos686 twenty five](https://conjectures.io/problems/erdos686-erdos-686-variants-twenty-five).

### Inferences
An Erdos835 coloring is precisely a proper (k+1)-coloring of the Johnson graph J(2k,k). Each color class must be a Steiner S(k-1,k,2k) system: the k+1 k-sets containing any given (k-1)-set form a clique, and hence contain each color once. Thus the question asks for a large set of k+1 such Steiner systems. Necessary divisibility is (k+1) dividing binomial(k+t,t) for every t from 1 through k; k+1 prime satisfies these divisibility conditions. This reduction is elementary but supplies neither existence nor nonexistence. It avoids wasting effort on unconstrained SAT at arbitrary k.

### Gaps
No Hexagon manuscript found in the bounded search provides a demonstrated route from an existing design to this large-set requirement. Existing local Erdos686 computation should be reused before further searches.

## Which already solved listed problems have direct full-scope matches?

### Takeaway
The catalogue intentionally retains solved targets. Full matches can be studied honestly as already-known complete solutions, but they do not constitute a fresh breakthrough.

### Cited Findings
- Erdos96, Erdos108, Erdos196, Erdos944, both parts of Erdos14, Erdos18b, Erdos1062(ii), and Green15 are recorded solved in the saved catalogue snapshot. The live catalogue retains solved entries. [Catalogue](https://conjectures.io/problems).
- Erdos156 is currently marked accepted, on 4 November 2026. Its entire target is existence of maximal Sidon subsets of [1,N] of size O(N^(1/3)). [Current target](https://conjectures.io/problems/erdos156-erdos-156).
- Erdos653 is marked proved: for n planar points, the number of different counts of distinct distances seen from the individual points can be asymptotic to n. [Current target](https://conjectures.io/problems/erdos653-erdos-653).
- Erdos579 is marked accepted, on 6 October 2026; its target is a linear independent set in every dense octahedron-free graph. [Current target](https://conjectures.io/problems/erdos579-erdos-579).
- Erdos416(i) is marked proved and asserts that the number V(x) of distinct totient values obeys V(2x)/V(x) tending to two. [Current target](https://conjectures.io/problems/erdos416-erdos-416-parts-i).
- Hexagon 2610.00254v2 gives distance-separated configurations in a fixed dimension with diameter below (1/2+epsilon)n^2 for every fixed epsilon and all sufficiently large n; it also gives a dimension-29 counterexample below .998n^2 for arbitrarily large n. This fully disproves the leading-n^2 separated-distance claim, rather than just improving a bound, but presence of problem 670 in the catalogue was not verified by this agent. [Latest result appearing in catalogue](https://hexagonmath.org/search?per_page=100); [Earlier version, with explicit primary source links](https://hexagonmath.org/2610.00254v1).

### Inferences
For a fully written known proof rather than a new theorem, the most plausible geometric frameworks are the convex unit-distance construction behind 96 or the fixed-dimensional separated-distance construction behind 670, provided the exact catalogue target matches. The new geometric source must not be used as evidence that every distinct-distance conjecture is solved.

### Gaps
This bounded crossmatch found no verified complete solution of a genuinely unsolved catalogue target. No formal Lean replay, large matrix certificate enumeration, or numerical witness search was performed here.

### Follow-up: the 607 counting transfer

The current canonical Erdős tracker search record for 607 already marks it PROVED and credits Szemerédi–Trotter (1983). It asks whether the number of possible sets of line intersection cardinalities for n planar points is at most exp(O(sqrt(n))). [Tracker](https://www.erdosproblems.com/607).

The 1984 primary paper Block Sizes in Pairwise Balanced Designs proves the corresponding stronger abstract profile-set theorem, g(n)=exp(Theta(sqrt(n))), Theorem 2.4. [Primary PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6C08378F909F579D157715429990439A/S0008439500068016a.pdf/block_sizes_in_pairwise_balanced_designs.pdf).

A self-contained upper-bound proof is straightforward and mathematically sound. For any family of subsets of an n-set with pairwise intersections at most one, n at least four, and k at least 2sqrt(n), there cannot be p=ceil(2n/k) distinct sets each of size at least k: Bonferroni gives n >= pk - p(p-1)/2 >= 2n -(2n/k+1)(2n/k)/2 >= 3n/2-sqrt(n)/2 >n. Thus the number of large sets, and hence of large cardinalities, is less than 2n/k. The cardinalities below 2sqrt(n) contribute at most 2^(2sqrt(n)). At scale k=2^(t+1)sqrt(n), there are O(2^t sqrt(n)) possible integer cardinalities and at most O(sqrt(n)/2^t) selected ones, so the log of the number of choices is O((t+1)sqrt(n)/2^t). Sum over t. This proves the complete exp(O(sqrt(n))) bound without using incidence geometry or accepting a black-box PBD theorem.

However, 607 does not occur in the saved complete 307-target catalogue and the direct current Conjectures.io URL did not load. Its inclusion among the user's permitted targets therefore remains unverified; the other catalogue agent should decide. It is also a classical solved target, so the derivation does not establish novelty.

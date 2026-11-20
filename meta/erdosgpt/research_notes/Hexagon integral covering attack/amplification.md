# Erdős 624: restriction and product amplification audit

Research date: 15 November 2026. **No complete solution or counterexample to the asymptotic target was obtained.** The main proposed amplification inequalities are false, including at exact small parameters. The verified restrictions produce list-valued colourings; replacing those by ordinary colourings is not valid. All finite certificates below are independently checked with a standard-library verifier.

## Which candidate product inequalities survive exact small cases?

### Takeaway

The diagonal inequality p(h+k)≤p(h)p(k), its same-ground generalization, its disjoint-ground generalization, and the natural one-coordinate restriction inequality all fail. The finite counterexamples are statements about recursion, not new solutions of the conjecture.

### Cited Findings

- The [formal target](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) uses exactly n ground points and n colours. The equivalent p(h)/2^h→0 formulation and mixed-rank antichain reduction were established in the earlier [covering audit](../Hexagon%20series%20and%20covering%20transfers/covering.md).
- Hexagon [2610.00669v1](https://hexagonmath.org/abs/2610.00669v1) claims the finite covering value C(13,7,4)=30 using local links and compatibility. That finite theorem does not itself state a product amplification result. This continuation tests possible amplification rather than repeating the source audit.
- Exact colourings are preserved in [capacity_10_4_10.json](capacity_10_4_10.json) and [capacity_5_3_7.json](capacity_5_3_7.json). The independent [verify_capacity.py](verify_capacity.py) checks all required cubes, as well as the elementary small upper bounds used below. The solver was used only to find witnesses; verification of those witnesses uses integer arithmetic alone.

### Inferences

Define M(N,h) to be the maximum number q of colours in a colouring of the subsets of an N-element set such that every h-set has every colour among its subsets. Here N≥h, and q is independent of N. The original diagonal capacity is p(h)=max{n:M(n,h)≥n}. Distinguishing these two parameters is essential.

**Corrections to earlier coordination messages.** Earlier messages incorrectly identified M(3,2) with p(2)=3 and consequently asserted incorrect small generalized counterexamples. Those messages are explicitly withdrawn. In fact M(3,2)=4 and M(4,3)=8. Both have explicit colourings checked by the verifier, and the matching upper bounds are the cardinalities of individual cubes. The corrected counterexamples below use M(4,2)=3, not M(3,2).

**Exact upper M(4,2)=3.** A four-colouring would have to be injective on every pair-cube, since each cube contains four sets. Rename the empty colour 0. Every singleton must then receive one of the other three colours, and every pair of singleton colours must differ. This is impossible on four points. The verifier also exhausts all 3^4 possible assignments of those singleton colours. Three colours exist by colouring each subset of size at most two by its cardinality. Thus M(4,2)=3 exactly. It follows that p(2)=3: three points admit the rank colouring with three colours, four points do not admit four colours, and a single two-cube already excludes n>4.

**Diagonal product failure.** The ten-point certificate has ten colours and every one of its 210 four-set cubes sees all ten. Thus

`p(4)≥10>p(2)^2=9`.

This directly falsifies p(h+k)≤p(h)p(k) at h=k=2. Subsets larger than four may receive any colour; the four-set property implies the property for every larger set.

**Same-ground failure.** M(4,4)=16 by assigning a different colour to each subset, whereas M(4,2)^2=9. Therefore M(N,h+k)≤M(N,h)M(N,k) is false.

**Disjoint-ground failure.** Restrict the ten-point certificate to any eight ground points without merging any colours. Each four-set still sees all ten, so

`M(8,4)≥10>M(4,2)M(4,2)=9`.

Therefore M(N_1+N_2,h+k)≤M(N_1,h)M(N_2,k) is false even with N_1=N_2=4 and h=k=2.

**One-coordinate restriction failure.** The five-point certificate has seven colours on every one of its ten three-set cubes. Hence

`M(5,3)≥7>2M(4,2)=6`.

Thus M(N+1,h+1)≤2M(N,h) fails at N=4,h=2. This prevents a direct halving of the colour count when one coordinate is removed.

The corrected values M(3,2)=4 and M(4,3)=8 can be checked without a solver. For the first, give the empty set colour 0, the three singletons colours 1,2,3, and each pair the colour of the omitted singleton. For the second, give the empty set colour 0, four singletons colours 1,2,3,4, each triple the colour of its omitted singleton, and the six pairs colours 5,6,7 according to the three perfect matchings of K_4. Every three-cube then sees all eight colours.

### Gaps

- None of these finite counterexamples decides whether a weaker dyadic loss inequality for the diagonal normalized capacity is true.
- The value p(4) was not determined; the ten-point colouring is a sufficient recursion counterexample, not an optimality claim.

## What does restriction actually produce, and can it be rounded?

### Takeaway

Restriction to cubes containing a fixed set produces a bounded-size list of colours at each smaller subset. This is an exact identity for that restricted subproblem. The proposed division of the number of colours by the list size fails even at two-dimensional cubes with lists of size two.

### Cited Findings

- The [formal definition](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) constrains every sufficiently large Y, including those containing any prescribed set K. The following restriction is obtained directly from that definition.
- The seven-label list example below is checked exhaustively on its six required pair-cubes in [verify_capacity.py](verify_capacity.py).

### Inferences

Let L_r(N,h) be the maximum q for which each subset A⊆[N] can be assigned a list ell(A)⊆[q] of at most r colours, such that the union of the lists on every h-cube is [q]. Empty lists are allowed. For any k≥0,

`M(N+k,h+k)≤L_(2^k)(N,h)`.

**Proof.** Fix the removed k-set K. For each A⊆[N], define ell(A)={f(A∪T):T⊆K}. This has at most 2^k members. If Y is an h-set, the union of its lists is exactly the colour image of the full cube on Y∪K, and hence contains every colour. This argument preserves all q colours; it does not merge them or assume q=N. □

This list reduction is exact if only cubes containing K are required. Conversely, given lists of size at most 2^k, fill empty lists arbitrarily and assign their members surjectively to the 2^k values f(A∪T). One recovers a colouring satisfying every cube containing K. This converse does not guarantee the other (h+k)-cubes, so it cannot reconstruct the full original property.

**The rounding inequality L_r(N,h)≤r M(N,h) is false.** Take N=4,h=2,r=2 and seven labels 0,...,6. Put labels 0 and 1 at the empty set. Let C be the four edges of a cycle on the ground set, and give these edges distinct labels 2,...,5. For the label corresponding to edge S∈C, put that label on each singleton belonging to S and on the pair complementary to S. Put label 6 on every pair. All other lists may be empty.

Each singleton lies in exactly two cycle edges, so has exactly two labels. A pair has label 6 and at most one complementary-edge label. On a pair-cube with adjacent cycle endpoints, the singleton lists cover three of the four cycle-edge labels and the pair supplies the remaining one. On a pair-cube with opposite endpoints, the singleton lists already cover all four. Along with the two empty-set labels and label 6, every pair-cube therefore sees all seven labels. Thus

`L_2(4,2)≥7>2 M(4,2)=6`.

The empty-set list is essential to track; silently treating its two labels as one distinguished ordinary colour would destroy this exact example. In general a list colouring has several colours whose minimal family contains the empty set, unlike an ordinary colouring's unique empty colour.

### Gaps

- No valid rounding theorem was proved that converts these lists into the number of ordinary colours needed for a useful diagonal recursion.
- The full problem carries compatibility conditions between different choices of K; the list relaxation discards them. Recovering a useful cross-K condition remains a substantive missing step.

## Can a fixed finite covering loss yield the required asymptotic loss?

### Takeaway

Ordinary tensor iteration cannot multiply a fixed integral loss: even for a general finite hypergraph, the polychromatic capacity of its tensor powers has exponential rate equal to the minimum edge size. A weaker scale-dependent diagonal inequality remains compatible with this fact, but no such inequality was established.

### Cited Findings

- The finite Hexagon input [C(13,7,4)=30](https://hexagonmath.org/abs/2610.00669v1) concerns one local parameter. Its use in the earlier audit corresponds to uniform rank 6 inside an h=9 restriction; it does not supply an asserted uniform bound over mixed ranks or over growing h.
- All random-colouring bounds and the tensor statement below are elementary deductions included in full, rather than consequences attributed to that Hexagon paper.

### Inferences

**Elementary random-colouring criterion.** If a finite hypergraph has E edges, each of size at least s, independent uniform q-colouring has a missing colour in some edge with probability at most

`q E (1−1/q)^s ≤ q E exp(−s/q)`.

Whenever the last expression is below one, a q-polychromatic colouring exists. For the Boolean-cube hypergraph, E=C(N,h) and s=2^h. This gives a fully rigorous lower bound without structural assumptions on the colouring.

**Tensor theorem.** Let a fixed finite hypergraph have minimum edge size s≥2, and E≥1 edges. Its m-fold Cartesian tensor has E^m edges, each of size at least s^m. Let Q_m be its maximum number of polychromatic colours. Certainly Q_m≤s^m. Choose any constant c>log(sE)+1 and q_m=floor(s^m/(cm)). For all sufficiently large m this is positive. The random-colouring bound is at most

`q_m E^m exp(−s^m/q_m) ≤ exp(m log(sE)−cm)<1`.

Consequently Q_m≥q_m, and therefore

`lim_(m→∞) Q_m^(1/m)=s`.

Thus a finite polychromatic capacity strictly smaller than s does not force its loss to repeat multiplicatively under tensoring. The loss can be amortized. Any asserted bound Q_m≤a^m with a<s contradicts this theorem. For Boolean downset cubes, the tensor edges encode only balanced coordinate selections; full cubes impose additional conditions, so the tensor theorem alone is neither a construction nor an upper bound on the diagonal target.

There is also a direct diagonal obstruction to any exponential improvement. For h sufficiently large put n=floor(2^h/(2h^2)). Independent n-colouring gives

`Pr(failure)≤n C(n,h) exp(−2^h/n)`.

Here 2^h/n≥2h^2 and log(n C(n,h))≤(h+1)log n≤h(h+1)log 2<2h^2. Hence failure probability is below one, so p(h)≥floor(2^h/(2h^2)). Combined with p(h)≤2^h, this proves

`lim_(h→∞) p(h)^(1/h)=2`.

In particular a stationary iteration of any fixed normalized loss that gives p(mh_0)≤(a 2^h_0)^m with a<1 is impossible. This conclusion is stronger than merely observing that the desired limit has not yet been proved: exponential amplification is genuinely incompatible with an elementary construction.

For comparison, a bound of the form rho(2h)≤c rho(h)+o(1), with rho(h)=p(h)/2^h and 0<c<1, would not be excluded in this way. With a sufficiently controlled error it could give a polynomial or slower decay, consistent with the random lower bound. Establishing it would require a new argument using global compatibility of the lists or the simultaneous integral cover packing; the finite covering value alone does not supply it.

### Gaps

- No useful dyadic normalized-capacity inequality was proved, so the required p(h)/2^h→0 remains open in this investigation.
- The finite Hexagon compatibility loss was not shown to iterate across ranks, choices of K, or scales. The exact obstruction is the missing global compatibility inequality, not a missing numerical finite case.
- No complete solution, counterexample, or breakthrough is claimed. The completed outputs are exact counterexamples to the naive recursions, the valid list restriction, and the tensor-amplification barrier.

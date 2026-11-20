# Erdős155: local Sidon record gaps and the precise missing stability step

15 November 2026. **No complete listed problem was resolved.** The focused target is155; the supplied Hexagon autocorrelation theorem does not close it. No extremal search or long-running job was launched.

## 1. What is the exact open target and its useful discrete reformulation?

### Takeaway

The question concerns consecutive record lengths of optimal Sidon rulers, rather than their first-order density. Their successive gaps must tend to infinity. A bounded record gap forces two distinct bounded endpoint gaps in an optimal ruler, but that necessary condition does not itself use enough optimality.

### Cited Findings

- [Live155](https://conjectures.io/problems/erdos155-erdos-155) remains open. Its [upstream source](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/155.lean) defines F(N) as the largest Sidon subset size of {1,…,N}; the target is `∀ k≥1, eventually F(N+k)≤F(N)+1`. The threshold N may depend on k.
- The live page already lists a checked contribution recasting the conjecture as divergence of gaps between consecutive records. No novelty is claimed for that equivalence or the elementary endpoint consequence below.
- The exact elementary constructions and abstract comparison sequence below are checked by [check_sidon_gap_reductions.py](check_sidon_gap_reductions.py), with [output](check_sidon_gap_reductions.json). These are verification examples of stated proofs, not an optimal-ruler enumeration.

### Inferences

Let L_m be the smallest span of an m-element integer Sidon set, normalized to start at0, and put R_m=L_m+1. Then `F(N)≥m` iff `N≥R_m`. The records are strictly increasing: deleting an endpoint of an(m+1)-mark ruler lowers its span by at least one.

The target is equivalent to

`D_m=L_(m+1)−L_m → ∞`.

Indeed, two adjacent records R_m,R_(m+1) lying in a fixed-length window force a two-unit rise of F. Conversely, every two-unit rise contains two adjacent records. More precisely, D_m≤K gives a violating window of length K+1 starting at N=R_m−1; failure for a window of length k yields D_m≤k−1.

If `0=a0<a1<…<a_m=L_(m+1)` is optimal, write d=a1 and e=a_m−a_(m−1). Deleting the first or last point gives m-mark rulers, so

`d≤D_m`, `e≤D_m`.

For m≥2, d≠e by uniqueness of positive differences. Thus D_m≥2. This settles the trivial length-two-window special case, not the full conjecture. If the conjecture fails, some fixed pair of distinct positive integers d,e occurs as the two endpoint gaps along infinitely many optimal rulers. In addition, both endpoint-deleted m-mark rulers lie within a bounded additive span of L_m: their excesses are D_m−d and D_m−e. The attempted compression must use this simultaneous near-optimality. Bounded endpoint gaps by themselves are only a necessary consequence of a bounded record gap, not an equivalent reformulation.

### Gaps

- No proof was found that this simultaneous near-optimality forces the required compression. Merely forbidding fixed endpoint-gap pairs in all optimal rulers would be a stronger, unproved sufficient statement, not a necessary reformulation of155.

## 2. What does the actual Hexagon result prove, and can its framework control these gaps?

### Takeaway

Hexagon's result is a continuous convolution bound and a large-g density theorem. It supplies neither a fixed ordinary-Sidon stability theorem nor an integer compression preserving all differences. Using it to claim155 would omit the main argument.

### Cited Findings

- [Hexagon2611.00395v1](https://hexagonmath.org/pdf/2611.00395v1), Theorem1.1, proves `C1≥1337/1000` for nonnegative autoconvolution; Corollary1.2 bounds the limiting large-g Sidon constant by `sqrt(2000/1337)<1.2231`. The paper defines g by **ordered** sum multiplicity. Ordinary Sidon sets correspond to the fixed ordered bound g=2, whereas its density corollary concerns g tending to infinity. Its signed theorem gives C3′≥4/3. The proof's finite spatial certificate uses39 bins. These are source claims; this audit does not reproduce its formal certificates.
- The preceding [Sidon extension audit](../Hexagon%20additive%20matrix%20constructions/sidon.md) concerns a different arbitrary-prefix problem. It does not supply the optimal-record stability required here.

### Inferences

The attempted discrete move can be stated exactly. Delete one mark and partition the remaining ruler into nonempty consecutive parts P,Q. Shift Q left by s, keeping its smallest point to the right of P. Let

`I=D(P)∪D(Q)`, `C=Q−P`,

where D denotes positive differences. The shifted set is Sidon exactly when

`(C−s)∩I=∅`.

Within-part differences do not change, and the cross differences all undergo the same shift, so this is the complete collision condition. To contradict a bounded optimal record gap D_m, one needs a deletion, cut and shift whose total span reduction is at least D_m+1 and which satisfies this avoidance condition. Neither bounded endpoint gaps nor the source's continuous mass inequality gives such a choice.

The scale mismatch is explicit. For a probability mass vector p on a fixed number n of bins, the paper's window forms have the shape `2n/(length+2)·sum p_i p_j`. Their change is at most `2n||p−q||_1`. Moving or deleting finitely many marks of an m-mark set changes its normalized bin masses by O(1/m). Thus bounded endpoint configurations disappear at fixed spatial resolution. This is not an impossibility theorem for refinements of the method; it identifies the missing discrete stability input in the theorem actually proved.

### Gaps

- The required refinement must retain exact unit-scale difference collisions and optimality as m grows. No such uniform compression/stability theorem appears in the cited source.
- A large-g bound cannot be specialized by silently setting g=2, and no continuous leading constant controls consecutive integer record gaps by itself.

## 3. What mathematical obstacles survive, and why were the other candidates not substituted as solved results?

### Takeaway

Bounded endpoint gaps occur in arbitrarily large Sidon sets, and even a very accurate first-order record model can have infinitely many tiny consecutive gaps. The remaining problem is genuinely local optimality. The other eight exact definitions also retain substantial unproved quantifiers; none yielded a justified full transfer.

### Cited Findings

- The other statements were read from the actual upstream files, not inferred from truncated catalogue summaries: [82](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/82.lean), [454](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/454.lean), [893](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/893.lean), [942](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/942.lean), [945](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/945.lean), [950](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/950.lean), [1073](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/1073.lean), [1203](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/1203.lean).
- [Hexagon2611.00366v1](https://hexagonmath.org/pdf/2611.00366v1) explicitly leaves893's doubling ratio tending to infinity open; its thin-index reduction is not the desired conclusion. [Hexagon2611.00310v1](https://hexagonmath.org/pdf/2611.00310v1) concerns fixed moduli and prime-free factorial units, not growing composite divisors of n!+1.
- Suggested secondary finite variants are already accepted, for example the [two-entry lonely-runner classification](https://conjectures.io/problems/math15catalog-source04) and [degree-four polynomial minimal graphs](https://conjectures.io/problems/math30catalog-source28). They cannot count toward a new open-target solution.

### Inferences

**An explicit endpoint obstruction.** For every m≥1 let M=10^m and

`A_m={0,1,10,…,10^m,3M,3M+2}`.

This is a Sidon set of size m+4 with endpoint gaps1 and2. The set of0 and powers of10 is Sidon: decimal place values distinguish all its positive differences. None of these differences is2. Differences from either new right-hand point to an old point exceed M, so cannot collide with old differences. Differences from the two new points collide with one another only if two old points differ by2, which they do not. Finally, the new within-pair difference2 is absent from the old set. Thus no argument bounding the cardinality of an arbitrary Sidon set from two bounded endpoint gaps can work. These sets are very far from optimal, so they are not counterexamples to155.

**First-order information is insufficient.** Consider the abstract increasing integer sequence

`L_(2j)=(2j)²+4j`, `L_(2j+1)=(2j+1)²+1` for j≥1, with initial terms extended monotonically.

It satisfies L_m=m²+O(m) but L_(2j+1)−L_(2j)=2 for every j. The associated abstract cardinality staircase is asymptotic to sqrt(N), increases by at most one at each integer, and nevertheless has two jumps in infinitely many length-three windows. These are not asserted to be actual Sidon records. They show why even an O(m) pointwise error for record lengths would require additional oscillation control.

For future exact comparison, the remaining inspected definitions are:

| Target | Exact quantified object |
|---|---|
|82|F(n) is the largest guaranteed order of a regular **induced** subgraph in every n-vertex graph; regular degree0 is allowed. Target F(n)/log n→∞.|
|454|p_n is the zero-based nth prime; f(n)=min_{1≤i<n}(p_(n+i)+p_(n−i)) for n>1. The ENat-truncated excess f(n)−2p_n must have unbounded limsup.|
|893|f(n)=sum_{k=1}^n τ(2^k−1). Target f(2n)/f(n)→∞, stronger than unbounded limsup.|
|942|h(n) counts powerful integers in[n²,(n+1)²). One c>0 must give an eventual(log n)^(c+o(1)) upper bound and an infinitely-often(log n)^(c−o(1)) lower bound.|
|945|F(x) is the longest consecutive block ending by x with all divisor counts pairwise distinct. Target a polylogarithmic upper bound for **every** large x.|
|950|f(n)=sum_{p<n}1/(n−p). Separate listed targets are liminf=1, limsup=∞, and f=o(loglog n).|
|1073|A(x) counts distinct composite u<x dividing n!+1 for **some** n. Target A(x)≤x^o(1).|
|1203|F(n)=sup_{k∈N} ω(n+k)·loglog k/log k, using the stated real-log conventions. Target F(n)→∞ for every large n, not just an unbounded subsequence.|

### Gaps

- The missing step in the attempted155 route is uniform collision avoidance under the **bounded record-gap hypothesis**, including the simultaneous near-optimality of the two endpoint deletions. Endpoint-gap bounds alone are not equivalent to that hypothesis. No such compression theorem was proved.
- No result in this note completes an open listed problem. There is no candidate proof awaiting verification and no solver session still running. The full user goal remains unchanged.

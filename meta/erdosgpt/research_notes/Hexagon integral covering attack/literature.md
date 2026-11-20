# Erdős 624: narrow zero-fixing disperser and cooling-code theorem audit

Audit date: 15 November 2026. **No published theorem inspected here closes the target in its diagonal regime.** This was a bounded primary-source bridge audit, not a claim that the literature has been exhaustively searched. Theorem statements, definitions, and parameter hypotheses were inspected; this is not an independent proof audit of every cited paper.

## What exact coding or disperser tradeoff would settle the target?

### Takeaway

The target is exactly the cooling-code capacity problem with t=N−h, number of information classes q=N, and h approximately log_2 N. A bound losing one output bit or excluding perfect capacity is insufficient; the entropy loss must tend to infinity.

### Cited Findings

- The [formal 624 definition](https://raw.githubusercontent.com/google-deepmind/formal-conjectures/main/FormalConjectures/ErdosProblems/624.lean) requires every h-set's principal Boolean cube to contain all N colours, on an N-element ground set.
- [Chee–Etzion–Kiah–Vardy, Cooling Codes (2018), Lemma 1 and Corollary 3](https://ymchee66.github.io/home/PDF/coolingjournal.pdf) give C_cool(N,t)≤2^(N−t), and C_cool(N,t)≤2^(N−t)−1 when 1<t<N−1. Their Corollary 15 identifies the optimal asymptotic rate for fixed protected-coordinate fraction tau≤0.687; it does not assert a uniform near-tau=1 estimate.

### Inferences

Identifying a binary vector with its support gives

`C_cool(N,N−h)=M(N,h)`.

Unused vectors can be assigned arbitrarily to existing classes, so the code definition's allowance of unused vectors does not change this equality. The needed theorem is M(N,h)<N whenever N≥epsilon 2^h and h is sufficiently large, for each fixed epsilon>0. A uniform bound M(N,h)≤2^h/g(h), with g(h)→infinity throughout that range, would suffice.

For bit-valued disperser outputs, any q-colouring can be merged onto 2^m colours, where m=floor(log_2 q). Hence a valid upper m≤h−g(h), g(h)→infinity, in this regime would also suffice. A constant loss does not suffice. In the target t/N=1−h/N→1, so a fixed-tau rate theorem away from one cannot be extrapolated to it. The perfect-code exclusion permits normalized capacity approaching one.

### Gaps

- No inspected theorem supplies a diverging entropy loss when N and q are comparable to 2^(h−O(1)).
- Fixed-tau limits do not establish the required finite-length estimate when tau approaches one with N.

## Do the later zero-fixing source theorems provide that loss?

### Takeaway

Pudlák–Rödl's later structural upper bound has precisely the useful form of a loss in the number of colours on some cube, but its first nontrivial case requires a double-exponential ground set. Modern extractor constructions supply neither the missing upper bound nor zero-error near-full output at the target parameters.

### Cited Findings

- [Cohen–Shinkar, ECCC TR14-160, Theorem 3.2](https://eccc.weizmann.ac.il/report/2014/160/download/) bounds the number m of output bits of an (N,h)-zero-fixing zero-error disperser by log_2(h+1), under N>Tower(h^2). This is a very-small-entropy impossibility theorem with an essential tower-scale hypothesis.
- [Pudlák–Rödl, arXiv:1904.07949v2, Theorem 6.3](https://arxiv.org/pdf/1904.07949) states: for h≥2, integer i≤h, 2≤q≤2^h, and N≥exp_2^(i+1)(h+2log_2 h+2), every q-colouring of subsets of [N] of size at most h has an h-set whose subsets receive at most 2^(h−i)+i colours. Here exp_2^j means j-fold iterated exponentiation. The published paper is [Combinatorica 42 (2022), 587–616](https://doi.org/10.1007/s00493-020-4626-7).
- [Doron–Fridman, RANDOM 2025, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol353-approx-random2025/html/LIPIcs.APPROX-RANDOM.2025.33/LIPIcs.APPROX-RANDOM.2025.33.html) constructs extractors for k≥log_2 N·(log_2 log_2 N)^c, some c>1, with m=(1−o(1))k and error epsilon=2^(−(k/log_2 N)^beta), beta∈(0,1).

### Inferences

For the first nontrivial Pudlák–Rödl loss, i=1, the required threshold is

`N≥2^(2^(h+2log_2 h+2))=2^(4h^2 2^h)`.

The diagonal target has N=q≤2^h. Thus its hypotheses fail even before any issue of mixed-rank witnesses arises. Increasing i makes the threshold larger. Taking a much smaller cube dimension does not help: coverage of every h-cube does not imply coverage of the smaller cubes. The Cohen–Shinkar threshold likewise fails in the target regime.

For the 2025 construction, the target entropy h=log_2 N+O(1) is below its stated threshold. Moreover total-variation error epsilon alone forces full support on m output bits only if epsilon<2^(−m): a missing output already contributes that much discrepancy. The stated error and output parameters do not give this condition. This construction therefore supplies no constant-gap zero-error colouring or contradiction to the target.

### Gaps

- No primary later zero-fixing impossibility theorem with a single-exponential ground threshold and diverging near-full-output loss was found in the targeted search.
- An extractor entropy upper bound is not automatically a support-size bound; the structural colour-count form in Theorem 6.3 was used deliberately.

## Do recent cooling-code upper bounds remove the mismatch?

### Takeaway

The relevant 2026 improvements concern error-correcting or constant-weight variants. Their hypotheses cannot be imposed on arbitrary mixed-rank, distance-one colour classes from 624. Several numerical weight conditions are also incompatible with t=N−h and h about log N.

### Cited Findings

- [Chee et al., Low-Power Cooling Codes With Efficient Encoding and Decoding, Theorem 5](https://personal.ntu.edu.sg/hmkiah/docs/papers/efficientLPCC.pdf) bounds a constant-power weight-w code by `(N−w+1)/(t+1) · C(N−t−1,w−1)`. The same paper's Theorem 3 gives the general bounded-weight count `sum_(j=0..w) C(N−t,j)`.
- [Liu–Tong–Zhang–Zhao–Zhao, arXiv:2608.08742v1, Definition 2.1 and Theorem 4.2](https://arxiv.org/html/2608.08742v1) require inter-class distance at least 2e+1 and prove `C(N,t,w,w−2)≤N(N+1)/[2(2w−3)(t+1)]`, for w≥3 and N≥(2w−3)(t+1). Their Theorem 3.11 concerns the constant-power variant with the same e=w−2.
- [Tong–Hu, arXiv:2609.35061v1, Theorem 4.7 and Remark 4.8](https://arxiv.org/html/2609.35061v1) prove `C(N,t,w,w−3)≤floor(C(N+2,3)/C(w+t,3))`, requiring N≥w+t and w≥mu(t), where `mu(t)~sqrt(2)t^(3/2)`. Theorem 3.3's underlying shadow bound also assumes uniform rank w and a corresponding large-weight threshold.

### Inferences

In the unrestricted problem, one may discard every witness of weight greater than h, since it cannot help an h-cube. This permits the bounded-weight normalization w=h with error requirement e=0. Distinct colour classes guarantee distance at least one, but do not guarantee any higher distance.

The constant-power theorem applies only when every witness in every class has the same weight w. Its hypothesis does not follow from mixed-rank antichains. The unrestricted bounded-weight count at w=h reduces to sum_(j=0..h) C(h,j)=2^h, so it supplies no growing loss.

For the August 2026 theorem, e=w−2≥1 when w≥3, so the required distance is absent. Also N≥(2w−3)(N−h+1) is impossible for w≥3 and h=O(log N) at large N. Setting e=0 would force w=2, outside that theorem and without any justified reduction of all witnesses to rank at most two.

For the September 2026 theorem, w≤h follows from N≥w+t. But t=N−h is of order N, so w≥mu(t) of order N^(3/2) cannot coexist with w≤h=O(log N). The inter-class distance requirement is independently absent. Thus these improvements do not establish an unrestricted cooling-code bound in the required regime.

### Gaps

- No valid transformation preserving all h-cube covers while imposing constant weight, positive error correction, or those large-weight hypotheses was found.
- This narrow audit found no overlooked theorem assembly yielding a complete solution of 624. It also did not find a published counterexample to its conjectured limit. No settled theorem was recast as a new breakthrough.

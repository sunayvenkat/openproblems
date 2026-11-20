# Hexagon frameworks and exact permanent targets

## Which concrete Hexagon proofs look transferable?

### Takeaway
The most concrete proofs located are permanent counterexamples and matching-entropy bounds. Their exact match to the current Conjectures.io catalog is not established. Hexagon explicitly does not peer review correctness or novelty. [Hexagon](https://hexagonmath.org/)

### Cited Findings
- Weiming Zhang's order-eleven triangular permanent counterexample uses A = J11 - 2(C direct-sum I7), with C the 4-by-4 cyclic matrix having rows 1100, 0110, 0011, 1001. Its permanent is 2,029,568. Every order-eleven sign matrix having +1 entries below the diagonal is claimed to avoid this absolute permanent. The witness calculation is elementary via rook polynomials; universal exclusion is computer assisted. [Record](https://hexagonmath.org/2611.00424v1), [proof PDF](https://hexagonmath.org/pdf/2611.00424v1)
- Its reusable framework: retain all square permanental minors of a triangular suffix, exploiting identical all-one common columns; extend the suffix by permanent expansion; prune by a complementary-minor absolute bound; merge only states related by column permutation; finish with signed sums of first-row cofactors. There are 34,099 terminal absolute cofactor profiles, none attaining the target. The complete C++17 program is in Appendix A. [Proof PDF, Sections 3–4 and Appendix A](https://hexagonmath.org/pdf/2611.00424v1)
- Yair Lavi gives low-rank Gram-matrix counterexamples to a Drury-derived inequality: a complex order-twelve rank-two example and a real order-twenty-one rank-three example. This supplies a potentially reusable Gaussian/permanent framework, but is not itself Marcus's block permanent conjecture. [Record](https://hexagonmath.org/2611.00198v1)
- Another short work proves irrationality of sum 1/(a_n^2 a_(n+1)) assuming strictly increasing positive integers and limsup log(a_n)/(sqrt(3))^n = infinity. This is a sufficient growth criterion, not a full resolution of arbitrary reciprocal-series conjectures. [Record](https://hexagonmath.org/2611.00428v1)

### Inferences
- If triangular sign-matrix realization is in the target catalog, its current full disproof can be reproduced computationally, but it will not be a new breakthrough.
- Drury's low-rank counterexample cannot be silently transferred to Marcus, Chollet, or de Oliveira: their inequalities and quantifiers differ.

### Gaps
- No exact current catalog entry for triangular sign permanents has been found.
- I read the triangular enumeration's mathematical correctness argument and finite counts but did not execute its C++ program.

### Stronger geometry candidate: Erdős 607

- Hexagon 2610.00170v1, Raphael Ducay, claims the full upper bound F(n) <= exp(C sqrt(n)) for the number of sets of line multiplicities of n-point plane configurations. It reduces to PBD profile sets. [Two-page proof](https://hexagonmath.org/pdf/2610.00170v1)
- I checked the original cited Colbourn–Phelps–Rödl paper, not just the Hexagon citation. Its Theorem 2.4 indeed says precisely that the number of distinct block-size sets of order-n pairwise balanced designs is bounded by exp(C sqrt(n)); no unmentioned restriction on allowed block sizes is present. [Original Cambridge PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6C08378F909F579D157715429990439A/S0008439500068016a.pdf/block_sizes_in_pairwise_balanced_designs.pdf)
- The geometry-to-PBD map is valid. The Hexagon phrase "precisely PBDs" overstates the reverse direction, but the proof needs only the correct forward direction.
- Exact current catalog presence of problem 607 remains to be confirmed by the coordinating agent.

### Independent self-contained proof for the upper bound

The following is my own derivation, suggested by the intersection-counting idea in the original 1984 paper. It avoids importing its theorem or the Hexagon proof's lower-bound claims.

Let V be an n-element set and let B be any family of distinct subsets of V, each of size at least 2, with pairwise intersections of size at most 1. Let S(B) be its set of block sizes. The goal is to count all possible S(B), allowing all such B.

Set k=ceil(2 sqrt(n)). Any such family has fewer than 2n/k blocks of size at least k. Indeed, if at least s=ceil(2n/k) such blocks existed, choose s. The elementary union bound from the first two inclusion–exclusion terms gives

    n >= size(union) >= s k - binom(s,2)
      > s(k - n/k)
      >= (2n/k)(k - n/k)
      = 2n - 2n^2/k^2 >= 3n/2,

a contradiction. The strict inequality uses s-1 < 2n/k, and k-n/k is positive. If k>n, there are no large blocks, so the conclusion holds trivially.

For each size in S(B) at least k, choose one representative block. Let p be the number chosen. Then p < 2n/k <= sqrt(n). Applying the same inclusion–exclusion union estimate to these representatives gives

    sum(large distinct sizes) <= n + binom(p,2) <= 3n/2.

The small-size part is an arbitrary subset of {2,...,k-1}, with at most 2^(k-2) possibilities. The number H(M) of finite subsets T of positive integers with sum(T)<=M obeys, for every t>0,

    H(M) <= exp(tM) product_{j>=1}(1+exp(-tj))
         <= exp(tM + sum_{j>=1} exp(-tj))
         = exp(tM + 1/(exp(t)-1))
         <= exp(tM + 1/t).

Choose M=3n/2 and t=sqrt(2/(3n)). Thus H(3n/2)<=exp(sqrt(6n)). Therefore the number of possible block-size sets is at most

    2^(k-2) exp(sqrt(6n))
      <= exp((2 log(2)+sqrt(6)) sqrt(n)).

For a finite point set P in R^2, the nontrivial line intersections form just such a family: two different lines share at most one point. This proves the desired F(n)<=exp(C sqrt(n)), with the explicit C=2 log(2)+sqrt(6), for every n>=1. No computation, asymptotic exception, general-position hypothesis, or lower bound is needed. Collinear configurations are covered. The argument also works in every real Euclidean dimension.

### Other complete candidate and important scope mismatches

- Tripodo's separated-distance construction fully disproves Erdős 670 in some fixed dimension: in R^29 the diameter is below 0.998 n^2 for arbitrarily large n. It also gives bounds approaching n^2/2 as the fixed dimension grows with the chosen tolerance. [Current record](https://hexagonmath.org/2610.00254v2)
- The four-uniform Erdős matching paper solves only uniformity four, not arbitrary uniformity. It cannot settle a full general #1020 target. [Record with explicit scope disclosure](https://hexagonmath.org/2610.00607v1)
- The binomial paper's eventual fixed-n/free-m result must not be confused with the diagonal m=n+k needed by the original Erdős 389 product divisibility question. [Catalog abstract](https://hexagonmath.org/users/user_55c212a6-8c04-49f6-964a-395dc5110b13)
- The finite C4-free drop f(48)>f(49) does not disprove eventual monotonicity of f. [Record](https://hexagonmath.org/2611.00091v2)
- Turán 519 and Euclidean Ramsey 188 papers provide improved bounds, not full optimal constants. [519](https://hexagonmath.org/2611.00069v1), [188](https://hexagonmath.org/2610.00297v1)

## What exactly does the Minc circulant paper settle?

### Takeaway
The original corrected Minc Problem 10 conjunction is easily false. Its surviving stricter circulant lower-bound question is separate and substantially harder. [Proof PDF](https://hexagonmath.org/pdf/2611.00430v1)

### Cited Findings
- For binary n-by-n matrices with every row and column sum six, the original corrected request is constants m,M with 2.31^n < m^n <= permanent(A) <= M^n < 2.99^n, for every sufficiently large n and every matrix in the class; alternatively restrict the same assertion to circulants.
- At n=6k, support {0,k,2k,3k,4k,5k} gives k independent J6 blocks and permanent 720^k. Since 720*100^6 > 299^6, these violate the proposed upper bound for arbitrarily large n, even among circulants.
- The remaining lower-bound question asks whether circulants improve the sharp unrestricted base 3125/1296. The paper claims the uniform circulant lower base (3125/1296)*exp(7/250000) and identifies the optimal base as an explicit lattice-cover matching entropy limit. Its method combines bipartite 2-lift monotonicity, local convergence, endpoint continuity and exact numerical certificates. [Entire paragraph source: PDF pp. 1–5](https://hexagonmath.org/pdf/2611.00430v1)

### Inferences
- For a catalog entry asking the original complete conjunction, the direct-sum circulant construction is already a complete negative solution.
- For an entry asking the surviving lower question, the simple upper counterexample proves nothing relevant.

### Gaps
- Exact catalog correspondence has not been established.
- The matching entropy lower-bound certificates have not been independently executed.

## Which catalog comparisons are currently verified?

### Takeaway
The catalog change log explicitly includes Marcus Block Permanent, Marcus De Oliveira, and Wang Hadamard Permanent Nonvanishing. It does not list Minc Problem 10 or triangular sign permanent realization in that batch. [Change log](https://conjectures.io/problems/changes)

### Cited Findings
- The 23 October 2026 batch includes those three matrix problems alongside graph and number-theory targets. [Change log](https://conjectures.io/problems/changes)
- The live catalog has 330 entries and four linear algebra entries. Its server-rendered field-filter URL still displayed the initial unfiltered first 25 entries, so the field-filter response cannot establish the four actual titles. [Catalog](https://conjectures.io/problems)
- Hexagon offers a read-only API, described at /api/v1, with work and source endpoints and an arXiv-compatible query endpoint. [API](https://hexagonmath.org/api/v1)

### Inferences
- A permanent proof match must be checked against the exact formal statement, rather than inferred from a shared author name or the word permanent.

### Gaps
- Full Conjectures.io catalog retrieval is being handled elsewhere; the research here cannot certify absence from all 330 targets.

### Final targeted check: Erdős 699

The [exact listed target](https://conjectures.io/problems/erdos699-erdos-699?mode=counterexample) permits p=i. Thus the familiar strict-threshold exception (n,i,j)=(28,5,14), whose gcd is 1080=2^3*3^3*5, is not a counterexample. The [original formal source](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/699.lean) likewise has i<=p.

No full Hexagon closure or valid weak-threshold counterexample was found in the targeted search. The strongest author-maintained [current research guide](https://erdosproblems.ai/wiki/research/erdos_699) explicitly leaves indices 3,4,5,6,8. It records that any cubic counterexample would require n>10^19, v2(n)>=49 and at least three prime factors in (n-2)/2; the remaining four indices have only ineffective finiteness. Its computer-assisted results are author-recorded, without independent review. This is evidence against selecting 699 for a rapid full solution, not a theorem independently verified here.

One elementary reduction, checked directly: if a prime p lies in (n-i,n], then p divides both binomial coefficients because both numerator intervals contain p and neither denominator factorial contains p (p>n-i>=j). Thus a counterexample needs i<=n-prevprime(n). This filters finite searches but gives no control over all n at fixed small i. A prime-free-interval construction alone supplies only this necessary condition.

For i=3, if all common primes are below3, the odd part of C(n,3) divides both C(j,3) and C(n-j,3). This follows from C(n,3)C(n-3,j-3)=C(n,j)C(j,3), and the complementary identity. Eliminating the remaining cubic cases requires more than this rough-part transfer; uniformly optimizing polynomial certificates on the six Kummer points cannot supply the needed exponent gain, as explained in the author's [cubic investigation](https://erdosproblems.ai/wiki/research/erdos_699/proofs/details/cutoff_and_cubic).

### Already solved listed targets: verified leads and limits

- The full listed Erdős108 target is already refuted by arbitrarily high-chromatic arc graphs whose C4-free subgraphs have chromatic number at most6, taking required girth5 and chromatic7. The [accepted self-contained formal proof](https://conjectures.io/results/8c083793-9c3c-4960-8a23-869e54fcb584/solution) uses a multipartite random base. Hexagon's [projector-rank paper](https://hexagonmath.org/pdf/2611.00344v1) explicitly cites and builds on this arc-graph framework, but does not itself reprove108.
- [Erdős14i](https://conjectures.io/problems/erdos14-erdos-14-parts-i) already has an accepted stronger bound E_A(N)>sqrt(N)/12000 for N>=2*10^24, hence both listed parts are settled. The site's linked explanatory PDF returned404; I did not obtain a short complete proof or a direct Hexagon proof.
- [Erdős18b](https://conjectures.io/problems/erdos18-erdos-18b) is accepted. Its h requires small SETS OF DIVISORS of n whose subset sums contain each requested target. Hexagon's ordinary short Egyptian-fraction representations do not immediately preserve that denominator restriction.
- [Green40f(2)=1](https://conjectures.io/results/8186c13b-077f-45bb-8702-870f1dab27e3) is accepted for radius-two linear covering codes. No short self-contained Hexagon proof was located.
- [Erdős944](https://conjectures.io/results/e7afff2c-bb07-4fa8-92b6-67a530aaad70) is accepted with every k>=4 and every r>=1; reproducing only single-edge robustness is insufficient. No exact short Hexagon proof located.

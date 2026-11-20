# Open Egyptian fraction witness attacks

## Exact targets and current status

Both requested targets were checked directly on 15 November 2026 UTC (14 November in the user's timezone). Both remain open and accept a full proof or full refutation:

- [Erdős 287](https://conjectures.io/problems/erdos287-erdos-287): every finite increasing sequence 1<n1<...<nk with reciprocal sum one has a successive gap at least three. A complete counterexample needs all gaps one or two, all denominators positive and above one.
- [Erdős 307](https://conjectures.io/problems/erdos307-erdos-307): there exist finite PRIME sets P,Q with the product of their reciprocal sums equal to one. Composite denominators, prime ideals, repeated primes, approximate equality, and signed fractions do not resolve this target.

No complete solution was found in this attack. The results below are working deductions and bounded falsification checks, not substitutes for the requested breakthrough.

## 307: exact partition-free witness search

For a finite prime set P let M(P)=product(P) and A(P)=sum over p in P of M(P)/p. The fraction A(P)/M(P) is reduced: modulo any p in P, its numerator is M(P)/p, nonzero. Consequently a solution forces P and Q disjoint and A(P)=M(Q), A(Q)=M(P).

This is the classical arithmetic-derivative two-cycle reformulation. It is not new. See [Ufnarovski–Åhlander and subsequent work, as indexed by the author's current repository](https://github.com/ElVec1o/erdos307/blob/main/README.md). The current repository version explicitly still says the full problem is open. It reports a proven union-cardinality barrier at least 60, and later finite work toward excluding size 60. No arbitrary-size nonexistence theorem appears there.

For the union U=P union Q write R=product(U), C=sum over p in U of R/p. With M=product(P), N=product(Q), the forcing identities give

C=N*A(P)+M*A(Q)=N^2+M^2, R=MN.

Therefore every solution has

C-2R=(M-N)^2, C+2R=(M+N)^2.

This allows testing a union without enumerating its 2^|U| partitions. If both expressions are squares and their roots have matching parity, recover M,N by their sum/difference. These tests are necessary only: the exact prime reciprocal sums must still be verified. The implementation explicitly rejects the spurious toy R=6,C=13, which passes both square tests but does not give a derivative cycle.

### Computation actually completed

The script `erdos307_support_search.py` exhaustively tested each support obtained by deleting exactly four primes from an initial prime pool:

| Pool size | Support size | Largest pool prime | Supports tested | Reciprocal mass above 2 | C-2R squares | Full witnesses |
|---:|---:|---:|---:|---:|---:|---:|
|65|61|313|677040|54200|0|0|
|66|62|317|720720|99642|0|0|
|67|63|331|766480|151028|0|0|
|68|64|337|814385|205747|0|0|
|69|65|347|864501|261290|0|0|

Total: 3,843,126 supports; 771,907 passed the archimedean mass condition. No support passed even the first exact square test. All arithmetic was integer arithmetic, including integer square roots. The script self-checks its prime list, the fast numerator update against direct calculation, rejection of overlapping/empty prime sets, and the necessity of final fraction verification. The exact result record is `erdos307_support_search.json`.

This does not exclude all supports of those sizes: primes outside the listed pools and other omissions remain untouched. It is not a solution of 307 and its numerical range must not be portrayed as a global theorem.

### Other mechanisms examined and not completed

- A global inequality comparing the reciprocal-prime masses of n and n' cannot be assumed. The primary repository gives an explicit squarefree n with sigma(n')>sigma(n)>1, ruling out the natural proposed Lyapunov argument above mass two.
- Quadratic reciprocity supplies necessary local conditions, not a universal contradiction; the primary work supplies locally soluble families and warns against inferring global impossibility.
- Unrestricted Egyptian fractions with semiprime denominators do not imply a solution. The target requires the entire rank-one rectangle P times Q, with all coefficients one. Neither generic Egyptian-fraction completeness nor a divisor representation permits dropping that condition.
- Twisted arithmetic derivatives in number fields and degree-lowering derivatives in Fq[t] do not transfer back to positive rational prime reciprocals.

## 287: all-parameter p-adic attack and its exact missing input

The elementary prime obstruction is valid, but its global supply step is unresolved.

Let M=max(A) and choose an integer B with p>B and L_B*H_B<p for a prime p>M/(B+1), where L_B=lcm(1,...,B) and H_B=sum(1/j,j<=B). Assume p^2>M. If A contains any multiple pj of p, all selected multiples have 1<=j<=B and p does not divide j. Multiplying the selected reciprocal sum by p and reducing modulo p forces

sum over selected j of j^{-1}=0 mod p.

Multiplication by L_B turns its left-hand side into the positive integer K=sum(L_B/j), with 1<=K<=L_B H_B<p. Contradiction. Thus no such multiple p can appear in an integer-valued reciprocal sum.

To finish the gap-two problem by this method one would need, in every relevant large interval inside the denominators' range, two consecutive integers each with such a large prime factor. Taking B of order log(M) makes the threshold essentially M/log(M). This is stronger than the prime-factor results supplied by ordinary zero-free regions or bounded gaps between primes. I did not prove this input. It is closely related to the already known good-prime-chain mechanism, rather than a new complete proof.

The simplest special case takes consecutive p and 2q with p,q prime; it gives two forbidden neighboring denominators. Its availability at every large scale is an unproved safe-prime-type assertion. The existence of bounded gaps between ordinary primes does not establish it.

I also examined a potential Maynard-style workaround with many forms representing different divisors of the same consecutive integers. It fails at admissibility: if several constant cofactors divide the same linear form Qt+r identically, its divided forms are proportional, and at most one is primitive. A theorem guaranteeing primes in a non-proportional admissible tuple cannot be applied to that collection.

### Known finite scope prevents useful small brute force

The source map [Erdős 287](https://erdosproblems.ai/wiki/problems/unit_fractions/E0287), with links to public proof repositories, records pending finite-range Lean developments extending the exclusion to a largest denominator with 959 digits. It carefully distinguishes pending partial claims from a full solution. Directly enumerating small binary gap patterns would repeat much weaker work, so no such small search was represented as a new result here.

### Hexagon framework boundary

The Hexagon factorial-divisor representation work is useful for unrestricted short divisor sums, but does not force the corresponding reciprocal denominators to have successive gaps at most two. The modern reciprocal-series irrationality work also does not imply this finite spacing assertion. No Hexagon theorem located in this attack supplies the missing global consecutive-large-prime-factor input or the exact rectangular prime-reciprocal identity.

## Outcome

No finite witness and no all-parameter impossibility proof was obtained for either open target. The 307 search is reproducible and exact; the global proof attempts stop at stated arithmetic inputs. These notes must not be delivered as satisfaction of the user's requirement that partial results do not count.

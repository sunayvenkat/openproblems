# Conjectures catalogue candidates

## What is actually in the complete live catalogue?

### Takeaway
The complete catalogue contains 330 entries, and includes already solved entries. I opened the live in-app-browser catalogue and expanded the Show more button thirteen times until all 330 problem cards were present. The static web extractor initially exposes only the first 24 and does not apply query filters after hydration. None of the published Hexagon permanent counterexample results reported by the companion researcher directly matches a catalogue target: the actual matrix targets are much stronger or different.

### Cited Findings
- There are 330 catalogue entries and 4 labelled linear algebra: Marcus Block Permanent, Marcus De Oliveira, Wang Hadamard Permanent Nonvanishing, and Hadamard. The full catalogue was read live in the browser; filtering the live search for permanent returns only Marcus and Wang. [Catalogue](https://conjectures.io/problems)
- Marcus Block Permanent asks, for every complex Hermitian PSD block matrix A, whether per(A) >= per([per(A_ij)]); its strict equality condition is also part of the target. [Target](https://conjectures.io/problems/fulloldproblemscatalog-marcusblockpermanent-conjecture)
- Marcus De Oliveira asks for every order and all complex normal A,B whether det(A+B) belongs to the real convex hull of the products over permutations of pairwise eigenvalue sums. [Target](https://conjectures.io/problems/fulloldproblemscatalog-marcusdeoliveira-conjecture)
- Wang requires nonzero permanent of every real sign **Hadamard** matrix of order greater than two, without Sylvester or circulant restriction. A generic sign-matrix counterexample in odd order does not settle this. [Target](https://conjectures.io/problems/fulloldproblemscatalog-wanghadamardpermanentnonvanishing-conjecture)
- Hadamard asks existence in every positive order divisible by four. [Target](https://conjectures.io/problems/hadamard-hadamardconjecture)
- Erdős 670 is absent from all 330 cards. The planar separated-distance target present is Erdős 100, which asks diameter > C*n eventually for every planar n-point distance-separated set. A dimension-29 counterexample to a different diameter question does not resolve it. [Erdős 100](https://conjectures.io/problems/erdos100-erdos-100)
- The only unsolved entries from Math30/Math15 bounded-challenge groups are complex 3x3 border rank >=18, complex 4x4 multiplication with <=47 bilinear products, uniform cubic block sensitivity versus sensitivity, and uniform subquadratic sensitivity versus exact real degree. [Catalogue](https://conjectures.io/problems)

### Inferences
- A proof or counterexample must be matched against the exact catalogue target. Small-order sign/permanent successes do not automatically bridge to normal matrices or block PSD permanents.
- The finite-looking targets below can in principle have complete, independently checkable witness solutions; they are not necessarily easy in practice.

### Gaps
- I did not retrieve every individual Lean source or review report. The user explicitly excluded a Lean requirement.

## Which unresolved targets look most suitable for a complete result?

### Takeaway
The most plausible complete-result routes are finite counterexamples or explicit finite witnesses. No fully closing Hexagon transfer was established in this catalogue-only research stage.

### Cited Findings
- **Erdős 49, primes maximal.** Is f(N)=pi(N) for all N>=2? One valid finite counterexample would settle the universal assertion negatively. Need the source definition of f before any search; card alone is insufficient. [Target](https://conjectures.io/problems/erdos49-erdos-49-variants-primes-maximal)
- **Erdős 141, eleven.** Are there eleven consecutive primes in arithmetic progression? A finite tuple plus certification of primality and absence of intermediate primes would close this existential question. [Target](https://conjectures.io/problems/erdos141-erdos-141-variants-eleven)
- **Erdős 686, four or twenty-five.** Can 4 (respectively 25) equal product_(1<=i<=k)(m+i)/product_(1<=i<=k)(n+i), with k>=2 and m>=n+k? An exact integer witness closes the positive case; negative requires all k,m,n. [Four](https://conjectures.io/problems/erdos686-erdos-686-variants-four); [Twenty-five](https://conjectures.io/problems/erdos686-erdos-686-variants-twenty-five)
- **Erdős 287.** Whenever 1<n1<...<nk and sum1/ni=1, must some consecutive gap be >=3? A finite Egyptian-fraction set with all gaps<=2 is a complete negative witness. [Target](https://conjectures.io/problems/erdos287-erdos-287)
- **Erdős 307.** Do finite prime sets P,Q exist with (sum_(p in P)1/p)*(sum_(q in Q)1/q)=1? Exact finite sets would settle the positive case. [Target](https://conjectures.io/problems/erdos307-erdos-307)
- **Erdős 366.** Does a 2-full n exist for which n+1 is 3-full? Again an exact witness closes the positive case. [Target](https://conjectures.io/problems/erdos366-erdos-366)
- **Erdős 1049.** For every rational t>1, is sum_(n>=1)1/(t^n-1) irrational? This is a natural potential bridge from Hexagon determinant/Padé irrationality work, but all rational t>1 is a substantive universal demand. [Target](https://conjectures.io/problems/erdos1049-erdos-1049)
- **Erdős 68.** Is sum_(n>=2)1/(n!-1) irrational? This is another exact irrationality question potentially aligned with arithmetic approximation tools. [Target](https://conjectures.io/problems/erdos68-erdos-68)
- **Erdős 128.** Must a graph contain a triangle if every induced subgraph on >=n/2 vertices has >n^2/50 edges? An explicit finite triangle-free graph satisfying every required subset bound would refute it. [Target](https://conjectures.io/problems/erdos128-erdos-128)
- **Erdős 723, order 12.** Existence of a projective plane of order twelve. Finite-looking but major and not a realistically easy candidate. [Target](https://conjectures.io/problems/erdos723-erdos-723-variants-eq-12)

### Inferences
- Prioritize a genuine exact witness over a large analytic partial bound, provided the Hexagon framework can actually produce it.
- Remaining apparent simplifications are generally major open questions: consecutive powerful triples (364), all rational Lambert-series irrationality (1049), full Marcus/MDO, etc. Do not claim a bridge merely because a title is related.

### Gaps
- The definitions of f in49 and graph predicate in128 must be read from their individual sources before doing mathematics.
- No explicit witness was found here.

## Which already solved entries can supply a truthful full proof, without claiming a new breakthrough?

### Takeaway
Thirty-six cards are marked solved, three with documentation pending. Green15 and Erdős944 have already approved full solutions, including all quantifiers. These cannot truthfully be presented as newly settled here.

### Cited Findings
- Green15 was approved 11 September2026 and states existence of an infinite integer-valued Lipschitz function whose graph has no three distinct points in AP, with adjacent increments1..125. Submitter JenW1N; verification passed, review approved, paid. [Result](https://conjectures.io/problems/green15-green-15)
- Erdős944 was approved15September2026: for all k>=4 and r>=1 a k-vertex-critical graph exists whose chromatic number cannot be lowered by deleting <=r edges. Submitter JenW1N; verification passed, approved, paid; full exposition PDF linked. [Result](https://conjectures.io/problems/erdos944-erdos-944)
- Erdős653 was approved16September2026: the number of distinct pointwise-distance-count values in an n-point planar set can be asymptotic to n. [Result](https://conjectures.io/problems/erdos653-erdos-653)
- Complete solved-card list as observed in the full live catalogue: Erdős12iii;14i;14ii;18b;94 regular-ngon(documentation pending);96;108;156;196;272 Szabó strong;354i;416i;579;653;859;944;1057;1062ii; Green15;Green24 conjecture;Green39;Green40 f(2)=1;Green47;Green51 one-half; Erdos Critical Minimum Degree; degree<=4 scalar polynomial minimal graph affine in all dimensions; scalar polynomial minimal graph dimension8 affine; uniform polynomial degree bound for all n>=8(documentation pending); four-speed amended lonely-runner spectrum; fourth planar Dirichlet Pólya inequality; graceful degree4-degree3 trees; graceful three-degree3 trees; six-speed maxspeed/denominator bound; third planar Dirichlet Pólya inequality(documentation pending); two-entry tight lonely-runner classification; Wilf conductor<=4multiplicity. [Catalogue](https://conjectures.io/problems)

### Inferences
- A self-contained proof of a solved listed problem can fulfill the literal full-proof portion of the user request, but it must be labelled a new derivation/exposition, not a breakthrough or a new resolution.
- Green15's relatively bounded increments suggest a finite morphism/infinite-word certificate; the proof itself needs inspection before choosing it.
- Erdős944's quantifier lift from k=4 to arbitrary k may be easier to verify than a new open permanent inequality, but the whole result is already approved.

### Gaps
- I did not establish a direct Hexagon provenance for these solved proofs. The Hexagon researcher should crossmatch authors/titles.

### Requested exact follow-up targets
- **Erdős124** explicitly quantifies nonzero k and distinct bases 3<=d1<...<dr with gcd1 and sum1/(di-1)>=1, asking eventual representation as a sum of at most one base-di {0,1}-digit integer divisible by di^k for each i. [Target](https://conjectures.io/problems/erdos124-erdos124-ne-zero)
- **Erdős647**: exists n>24 such that max_(m<n)(m+tau(m))<=n+2. [Target](https://conjectures.io/problems/erdos647-erdos-647)
- **Erdős699**: forall natural n,i,j with 1<=i<j<=n/2, exists prime p>=i dividing gcd(binomial(n,i),binomial(n,j)). A contribution already gives Kummer-carry criteria and exceptional triples. [Target](https://conjectures.io/problems/erdos699-erdos-699)
- **Erdős835**: exists k>2 coloring all k-subsets of [2k] in k+1 colors such that every (k+1)-subset sees all colors on its k-subsets. Existing contributions already reduce to prime parameters and prove chi(J(18,9))>10. Equivalent to coloring the Johnson graph J(2k,k) with k+1 colors. [Target](https://conjectures.io/problems/erdos835-erdos-835)
- **Erdős607** is absent from all330 catalogue cards, just like670. Adjacent catalogue numbers are600parti,617,624,647. [Catalogue](https://conjectures.io/problems)

### Independent mathematical observations, not literature claims
- For647, n>24 must be even: otherwise n-1 is even >=24 with at least4 divisors, making (n-1)+tau(n-1)>=n+3. For even n, tau(n-2)<=4 requires n-2=2p for an odd prime p (the even exceptional prime power with <=4 divisors is8, too small). Then n-1=2p+1 must be prime, as an odd composite has at least3 divisors; caution: an odd square has exactly3, giving equality n+2 rather than violating it, so this step requires separately ruling out 2p+1=q^2. That equality implies p=(q-1)(q+1)/2; for odd q>=5 this is composite, and q=3 givesp4, impossible. Thus n-1prime. For n>36, n-4 has tau<=6 and is divisible4, requiring n-4=4q with q odd prime; exceptional powers2 up to32 are excluded byn>36. Hence any witness n>36 must be n=4q+4 with q,2q+1,4q+3 all prime and 8 dividingn. This is only a filtering lemma, not a solution.
- For835 each color class after complement is a Steiner S(k-1,k,2k) design. A single such design does not solve the problem: k+1 pairwise disjoint designs partitioning all k-subsets are required. In particular existence of the Witt S(5,6,12) design alone says nothing decisive about k=6.

### Final targeted round: Erdős124 does not close through Brown's criterion

**Primary literature read.** Burr–Erdős–Graham–Li, *Complete sequences of sets of integer powers*, Acta Arithmetica77(1996),133–138, formulates precisely the strong tail-completeness conjecture with reciprocal sum>=1 and gcd1. Their Pow(A;s) is a nondecreasing sequence of all base powers, retaining multiplicities when equal powers arise from different bases. [Original abstract/PDF search text](https://matwbn.icm.edu.pl/ksiazki/aa/aa77/aa7722.pdf); [publisher](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/77/2/109048/complete-sequences-of-sets-of-integer-powers)

Bergelson–Simmons, *New examples of complete sets, with connections to a Diophantine theorem of Furstenberg*, Acta Arithmetica177.2(2017), Theorem1.23, proves strong completeness when bases split into three disjoint reciprocal-sum>=1 groups and a fourth gcd1 group. They explicitly say they can neither prove nor disprove the original conjecture. [Author-hosted full paper](https://people.math.osu.edu/bergelson.1/BS_CompleteSets.pdf)

Steve Fan, *Strongly complete sets and a conjecture of Erdős*, arXiv2607.14071v5(16September2026), Theorem1.5, reduces the requirement to two nonempty reciprocal-sum>=1 groups and a separate nonempty gcd1 group, assuming no pair of bases is powers of the same integer. His Lemma2.1 only turns bounded Brown deficit into bounded subset-sum gaps; it does not prove cofiniteness. His three-component criterion, Theorem2.2, explains the extra resources. This leaves tuples whose total reciprocal sum lies in[1,2] outside the theorem. [Full primary text](https://arxiv.org/html/2607.14071v5)

**What the one-group condition actually proves (independent derivation).** For fixed tail exponent k, let m_i be the least exponent>=k with d_i^(m_i)>=x. Counting all allowed powers below x with their source multiplicities gives

    S(x)=sum_i (d_i^(m_i)-d_i^k)/(d_i-1)
         >= x * sum_i 1/(d_i-1) - K,
    K=sum_i d_i^k/(d_i-1).

Thus the reciprocal-sum condition bounds the sorted sequence's Brown deficit, giving bounded gaps in its finite subset sums. Every tail also has gcd1, since gcd(d_1^k,...,d_r^k)=1. Neither fact completes the proof.

**Explicit obstruction to the proposed bridge (complete independent proof).** Put a_n=2^n+1 for n>=0. Then

    sum_(j<n) a_j - a_n = n-2 -> infinity,
    gcd(a_n,a_(n+1))=1.

All tails therefore have gcd1 and the Brown slack diverges. Finite subset sums have gaps at most2: for any initial segment with totalT, adjoining a<=T+2 preserves a maximum gap2 between subset sums (the two supporting intervals overlap or are separated by at most2); initialize with{0,2}. The inequality a_n<=sum_(j<n)a_j+2 holds for every n.

Nevertheless these subset sums are not cofinite. A finite subset of exponents is uniquely encoded by a nonnegative binary integer x, and its sum is f(x)=x+s_2(x), where s_2 counts binary ones. For every t>=0,

    f(8t+3)=8t+5+s_2(t)=f(8t+4).

The corresponding input pairs are disjoint. Any represented integer<=N is f(x) with x<=N. Among these N+1 inputs there are N/8+O(1) disjoint collision pairs, so at most7N/8+O(1) outputs<=N are represented. Infinitely many integers, in fact at least one eighth asymptotically, remain missing. Consequently bounded gaps plus gcd of every tail equal1 plus diverging Brown slack is insufficient. This is an obstruction to an auxiliary argument, **not** a counterexample to124: these a_n are not integer-base powers.

**Verdict.** No complete proof/counterexample to124 or exact Hexagon framework closing its one-group gap was established in this targeted round. The classical theorem cannot simply be invoked to declare it complete.

### Final exact status corrections
- Erdős108 is **disproved**, not proved: arbitrarily high-chromatic finite graphs exist whose girth>=5 subgraphs are all6colorable, refuting the r=5,k=7 instance. Approved16September2026. Original question quantifies allr>=4,k>=2. [Official result](https://conjectures.io/problems/erdos108-erdos-108)
- Erdős944 is proved in the full k>=4,r>=1 scope already recorded above. [Official result](https://conjectures.io/problems/erdos944-erdos-944)
- Erdős196 is disproved via a permutation of natural numbers with no monotone4-term AP. [Official result](https://conjectures.io/problems/erdos196-erdos-196)
- Explanation PDF links for108,196,944 returned404 in this research; the underlying prose proofs were not inspected. Thus none can responsibly be recommended as a simple self-contained derivation on the strength of the summary alone.
- The apparent647 witness n=48 fails at m=45: tau45=6, so45+tau45=51>n+2=50.

# Erdős #307: Products of two prime reciprocal sums

**Problem.** Are there two finite set of primes $P$ and $Q$ such that

$$
1 = \left( \sum_{p \in P} \frac{1}{p} \right) \left( \sum_{q \in Q} \frac{1}{q} \right)
$$
?

Asked by Barbeau [Ba76].

[Ba76] Barbeau, E. J., _Computer challenge corner: Problem 477: A brute force program._ ([catalogue](https://conjectures.io/problems/erdos307-erdos-307))

[Remaining proof gaps and LLM checklist](notes/proof-checklist.md)

## Checking a candidate

Write $M(S)=\prod_{s\in S}s$ and $A(S)=\sum_{s\in S} M(S)/s$. The witness checker requires two nonempty lists of primes and rejects a repeated prime anywhere in the input. It checks both $A(P)=M(Q)$ and $A(Q)=M(P)$ with integers. Both must hold for exit status `0`. Primality is exact throughout. For integers above 32 bits it uses FLINT’s primality proof when `python-flint` is installed. Otherwise it uses trial division through the integer square root, which can be slow for large primes. [Witness checker](code/check_witness.py) · [FLINT primality proof](https://flintlib.org/doc/fmpz/fmpz_is_prime.html)

For every $p\in S$, one has $A(S)\equiv M(S)/p\not\equiv0\pmod p$. Thus each reciprocal sum $A(S)/M(S)$ is in lowest terms, and their product equals one exactly when the two integer identities hold. A shared prime would divide both denominators and neither numerator, so rejecting overlap preserves every possible witness.

Run from this problem folder with Python 3.8 or later.

```sh
python code/check_witness.py --p 2 3 5 --q 31
```

Here $A(P)=15+10+6=31=M(Q)$, while $A(Q)=1\ne 30=M(P)$. The reciprocal sums multiply to $(31/30)(1/31)=1/30$. The checker reports `PASS` for the first identity, `FAIL` for the second, and `REJECT` with exit status `1`. Run the checker tests with `python -m unittest discover -s code -p test_check_witness.py`. The full research suite uses `python-flint` and runs with `python -m unittest discover -s code`.

Given only $P$, run `python code/check_witness.py --p 2 3 5`. The checker factors $A(P)$, verifies its prime factors, prints the unique possible $Q$ if $A(P)>1$ is squarefree, and tests the reverse identity. For this input it recovers 31 and rejects the pair. An accepted candidate prints both prime lists, both integer equalities and the independently computed reciprocal product $1/1$. Large factorizations can take substantial time. A supplied $Q$ certifies the factorization directly through the forward identity.

At every size there is also an exact modular test. For each of the largest half of the primes, rounded up, the opposite reciprocal sum must equal that prime modulo its square. These congruences together imply both identities. Through 37,962 primes in total, mutual divisibility $M(P)\mid A(Q)$ and $M(Q)\mid A(P)$ already suffices. [Proof and threshold certificate](notes/local-witness-tests.md)

## The 61-prime search

Every prime through 73 must occur, and each side needs at least five primes. Fixing 2 and three other primes through 73 on the five-prime side gives 1,140 choices. Divisibility eliminates 805. Of the other 335, a reciprocal-sum bound rules out 307 and an exact partner search rules out 28, covering every fifth prime in this family. [First 805 exclusions](notes/size61-five-against-56.md) · [Proof for the 335 progressions](notes/size61-progressions.md) · [Case records](results/size61-progressions.jsonl)

The full five-against-56 split is excluded. With fourth prime above 73 only three starting triples are possible. Checking all 690 remaining cores through 1,600 and recovering the two largest primes from their sum and product above that threshold excludes the rest. A parity and reciprocal-sum argument also eliminates six against 55. [Proof and exact counts](notes/size61-progressions.md#completing-the-five-against-56-split)

Seven against 54 and eight against 53 are both excluded. Two enumerations checked the remaining 7,926,969 six-prime cores for the seven-prime side. At total size 62 the eight-prime case is excluded whenever that member omits 2. [Seven-against-54 proof and independent check](notes/size61-seven.md) · [Eight-prime and other short-side exclusions](notes/size61-short-sides.md)

Nine against 52 is excluded in full. With both largest primes on the nine-prime side, 433 splits passed five necessary congruences and all failed the sixth. With one largest prime on each side, the large-tail search excluded a second-largest prime above one million. The finite search covered all 4,409,315,090 remaining supports. Its integer interval test sent 309,153 to exact reconstruction and none gave a witness. [Proof, interval counts and verifiers](notes/size61-nine.md)

Ten against 51 is also excluded. The ten-prime side must be odd and contain 3, 5 and 7. Above 1,587 for its ninth prime, all 27,997 modular matches failed the necessary divisibility. Through 1,587 the partner search found no integer completion in 561,795 final divisions. [Ten-prime proof and verifier](notes/size61-ten.md)

Eleven against 50 and twelve against 49 are both excluded at every prime height. With the second-largest prime through one million, a 224-bit interval calculation covers all 4,409,315,090 possible sets of the 60 smaller primes. Above one million, the two placements of the largest primes reduce to 50,108 bases. The opposite-side searches made 227,467,596 exact partner-tail divisions for eleven and 660,927 for twelve, without an integral tail. [Eleven-prime cases](notes/size61-eleven.md) · [Bounded cores](notes/size61-core-interval.md) · [Large-prime cases](notes/size61-high-short-sides.md)

At every size-61 split, the second-largest prime is below $10^{40}$, the largest is below $10^{111}$, each member product is below $10^{131}$, and the product of the union is below $10^{262}$. An exact subset search covers all 49,961 bases when both large primes exceed the first bound. If both lie on one side, the second-largest is below $10^{34}$ and the largest is below $3\cdot10^{65}$. At every size the product on each side exceeds $10^{61}$. [Size-61 height certificate](notes/size61-mass-lattice.md) · [Same-side bounds](notes/size61-mass-lattice.md#both-largest-primes-on-the-same-side) · [All-size lower bound](notes/member-height.md)

At 61 primes the largest prime exceeds one million at every split. The products $m,n$ must differ by more than $10^{49}$, with $|m-n|/\sqrt{mn}>10^{-12}$. If removing the largest prime leaves reciprocal sum below 2, that prime is below $1.64\cdot10^{15}$ and both member products are below $2.6\cdot10^{68}$. Removing the two largest primes leaves reciprocal sum above 2 whenever the second-largest is at least 120 million. [Largest prime above one million](notes/size61-tail-placements.md#the-largest-prime-exceeds-one-million-at-every-split) · [Member product separation](notes/member-height.md#separation-between-the-two-member-products-at-size-61) · [Two-base exclusion](notes/size61-tail-placements.md#the-ordinary-mass-exceeds-two-from-120-million-onward)

When the second-largest prime is at most one million, a size-61 witness needs at least **fifteen primes on each side** and its largest prime is below $9.18\cdot10^{63}$. The interval bounds for the short-side products contradict the exact reconstruction on all 93,140,802 residual supports. [Bounded-core certificate](notes/size61-core-interval.md)

Thirteen against 48 and fourteen against 47 are excluded at every prime height. Above one million, the sixth congruence eliminated all same-side candidates. With one large prime on each side, 8,311,054,888 exact division tests at thirteen and 117,683,701 at fourteen gave zero integral partner tails. Any 61-prime witness needs **at least fifteen primes on each side**. [Case tables and verifiers](notes/size61-high-short-sides.md)

Sixteen against 45 is excluded at every height. With one large prime on each side and the second-largest above one million, the four possible starting triples gave 7,180,768,471 exact division tests and zero integral partner tails. The 15 open size-61 splits are $15+46$ and $k+(61-k)$ with $17\le k\le30$. [Sixteen-prime proof and case counts](notes/size61-fifteen-sixteen.md#opposite-tails-above-one-million)

At $15+46$ the second-largest prime $q$ exceeds one million. Removing both largest primes still leaves reciprocal sum above 2. The 49,961 possible sets of 59 ordinary primes contain every prime through 167 and end at or below 787. The shorter side starts with $(2,3,u)$ for $u\in\{11,13,17,19,23\}$, or $(2,5,u)$ for $u=7,11$. The largest prime $x$ lies on the shorter side and $q$ must lie on the longer side. The final eight same-side cases had zero splits satisfying all required congruences. The opposite placement is also closed for $(2,3,7)$, $(2,3,29)$ and $(2,3,31)$. For the seven open triples, 89 four-prime prefixes cover the remaining search. Throughout the open cases $q<10^{40}$ and $x>7\cdot10^{15}q^2$. [All 89 prefixes](notes/size61-fifteen-sixteen.md#searching-by-the-fourth-prime) · [Prefix certificates](notes/size61-fifteen-sixteen.md#the-third-prime-on-the-fifteen-prime-side) · [Same-side bounds](notes/size61-fifteen-sixteen.md#where-3-and-5-can-go-at-fifteen) · [Ordinary-mass proof](notes/size61-prefix-interval.md#the-59-smaller-primes-must-already-have-reciprocal-sum-above-two) · [Opposite-side bounds](notes/size61-prefix-interval.md#upper-bounds-when-the-two-largest-primes-are-on-opposite-sides) · [Uniform bound on $q$](notes/size61-mass-lattice.md)

At $15+46$ with one large prime on each side, the fourteen ordinary primes of the shorter side determine at most two possible 59-prime bases. The largest of those fourteen ordinary primes is at least 131. [Proof and counts](notes/size61-core-residue.md#at-most-two-bases-for-each-fourteen-prime-core)

Across every size-61 split, propose the primes on either side after removing the two largest primes $x>q$. Their reciprocal sum leaves at most 374 possible 59-prime unions for $q>10^6$, five for $q>10^9$, and one for $q>750{,}000{,}000{,}000$. These counts cover all placements of the two largest primes. [Exact interval and counts](notes/size61-tail-placements.md#how-many-bases-can-contain-a-proposed-ordinary-side)

Every size-61 witness contains every prime through 127, and every prime through 167 if $q>25{,}267$. At least one of 3 and 5 lies opposite 2. The third-largest prime is at most 1,597. The largest lies on the shorter side through the split $28+33$. At $29+32$ and $30+31$, both largest primes can lie on the longer side only if $q\le100{,}000$. Across 52,976 bases above that cutoff, two shorter sides reached factorization. Both forced partners failed the reverse identity. [Forced primes](notes/size61-tail-placements.md#every-prime-through-127-is-forced) · [Small-prime allocation](notes/size61-fifteen-sixteen.md#where-3-and-5-can-go-at-fifteen) · [Largest-prime placement](notes/size61-tail-placements.md)

Any five-prime side with four primes through 73 requires **at least 60 partner primes**. All 335 recorded cores fail at their first even cardinality allowed by reciprocal mass, ranging from 56 to 530. At any cardinality, each of these cores requires at least three eligible primes to be omitted before the fourth-largest partner prime. The calculation covers 14,410,531 possible initial sets and puts no upper cutoff on the three largest primes. For all 1,140 even cores formed with three odd primes through 73, at least one eligible prime is missing below the fifth-largest partner prime. [Partner bounds](notes/bado-partner-support.md) · [Four unrestricted final primes](notes/bado-partner-support.md#four-unrestricted-primes-after-a-consecutive-prefix)

Along each of the 335 saved progressions, squarefree partners satisfying the forward identity can approach the reverse identity from either side with arbitrarily small relative error. Two explicit 69-prime examples give reciprocal products within $3\cdot10^{-117}$ of 1. Both fail the reverse identity. At fixed side sizes, either example needs at least four prime replacements to reach equality. For exactly four, the two examples reduce to one common case. The upper $10^{19}$ integer values of its smallest new prime are excluded. With the same retained primes, every progression index $0\le k<14{,}908{,}272$ is excluded for every partner size. Only 13 indices through $15{,}084{,}040$ remain. Each has a certified 303-digit short-side prime and requires five more prime factors on the long side, for 71 primes in total. Extending the example below 1 requires at least two new primes on each side. Adding exactly two to each side is excluded at every height. At 74 primes, fixing the two smaller new primes on the five-prime side reduces all remaining choices to divisors of one explicit integer. [All 13 candidate indices](notes/progression-mass.md#remaining-candidates-through-index-15084040) · [Forced-partner exclusions](notes/progression-mass.md#checking-the-forced-partners) · [Finite 74-prime search](notes/progression-mass.md#a-finite-search-for-the-74-prime-extension) · [Remaining four-replacement case](notes/progression-mass.md#the-single-remaining-choice-of-four-entries) · [Extension constraints and full four-prime certificate](notes/progression-mass.md#all-four-new-primes)

Even when the partner size is unrestricted, each of the original 335 progressions requires a fifth prime greater than $10^{143}$. For the core $\{2,59,61,71\}$ it must exceed $10^{1640}$. The calculation imposes the 17 original congruences and allows every even partner cardinality. A continued fraction reconstructs every possible partner sharing a sufficiently large divisor with a chosen product of primes. [Reconstruction formula and bounds for all 335 rows](notes/partner-reconstruction.md)

On the same 335 progressions, remove any partner prime $q>73$ and write $F=e/q$ and $h=dF-d'F'$. If $h\le10^6$, the fifth prime must exceed $10^{280}$. If $h=1$, it must exceed $10^{286}$. The certificate recovers $F$ and $h$ together, allowing any partner cardinality. [Proof, character restrictions and certificate](notes/partner-prime-defects.md)

For these progressions, 13 ways of selecting partner primes by residue class through a variable endpoint are excluded even with three arbitrary primes at the end. An additional 56,049 prefixes formed by choosing the smallest prime that keeps the reciprocal sum below its target fail with one or two final primes. [Definitions and scope of the exclusions](notes/bado-partner-support.md#one-change-of-residue-classes)

## Bado’s equation at arbitrary sizes

For every squarefree core $d>1$, with $u=d'$, the forward identity admits reciprocal products arbitrarily close to 1 on either side except when $d,u$ are odd and $u>2d$. For each of those exceptional cores every candidate has reciprocal product greater than $u/(2d)>1$. In the other cases the partner can have arbitrarily many prime factors. [Proof and limiting distribution](notes/progression-mass.md#which-cores-can-approach-equality-at-arbitrary-sizes)

For a fixed core and partner cardinality, the unknown largest prime lies in a single residue class modulo 8 when the partner is odd, or modulo 32 when it is even. This strengthens all 335 recorded progressions and excludes specified cardinality splits on supports of arbitrarily large reciprocal sum. [Cardinality congruences and proof](notes/cardinality-residues.md)

A witness needs a largest prime of at least **487** and a second-largest prime of at least **313**. The first bound exhausts every subset of the 92 primes through 479. The second rules out 1,954 bases through 293 and all 39,774 bases with second-largest prime 307. A further 637,393 bases exhaust the case of second-largest prime 311, allowing the largest prime to vary over its entire possible range. [Largest-prime bounds](notes/largest-prime.md) · [Exclusions at 307 and 311](notes/single-tail-decoding.md#excluding-311-as-the-second-largest-prime)

Each side must contain a prime of at least **223**, whatever the size of the opposite primes. An exact search through 211 checked 155,681,664 modular matches and ruled out every one. [Proof, counts and verifier](notes/smooth-member.md)

On the side opposite the largest prime $x$, the second-largest prime is at least **163**. It is also at least $(1/2-o(1))\log x$ as $x$ grows. Both bounds allow arbitrary cardinalities on both sides. [Proof through 151 and asymptotic bound](notes/largest-prime.md#two-large-primes-on-the-side-opposite-the-largest) · [Exclusion at 157](code/penultimate_157.py)

The largest prime on either side exceeds **33 times** the smallest prime on the opposite side. This ratio must grow without bound as the largest prime on that side increases, regardless of the two cardinalities. [Proof and exact finite certificate](notes/opposite-prime-ranges.md)

For every fixed squarefree core $d$, the smallest partner prime is at most $(1+o(1))(\log x)^{\exp(-d/d')}$ as $x=e'/d$ grows. For example, at $d=2$, a partner with all its prime factors above a million would require more than $10^{42}$ primes and $\log x>10^{44}$. [Least factors and omissions for arbitrary cores](notes/bado-partner-support.md#rough-partners-and-omitted-primes-for-arbitrary-cores)

For a fixed product $D=de$, the local two-square test for a prime tail has a complete criterion at all prime powers. At 3 and 5 it rules out entire bases when $D'$ vanishes and $D$ is a nonzero square. A separate pair of congruences at 5 and 29 excludes infinite families in which the individual square tests all pass. [Local criteria and all-size exclusions](notes/prime-tail-congruences.md)

For a fixed base $D$, at most $2^{\omega(D)}$ reduced residue classes of the largest prime pass the exact product comparisons at its base primes. For a complete union, cubic characters give a linear system over $\mathbb F_3$ whose solution must have every coordinate nonzero. At 19 and 487 this excludes entire families that pass all power-of-two character tests, even at arbitrarily large reciprocal mass. [Residue classes, cubic obstruction, and realization theorem](notes/partition-residues.md)

For $d=2$, the largest-prime expression in Bado’s $(4,3,2,1)$ branch is always divisible by 3 and exceeds 3. This excludes one of the seven branches at every size. In all remaining $d=2$ cases, the number of partner primes must be $x-1$ modulo 8. [Proof and the six remaining branches](notes/bado-fixed-divisors.md#a-branch-with-a-composite-largest-prime) · [Factor-count congruence](notes/bado-fixed-divisors.md#a-factor-count-test-at-every-size)

Every witness needs at least two primes congruent to $1\bmod4$. If both sides are odd, it needs at least **1,414 primes**. A certificate rules out all 1,412-prime unions at once, and parity excludes 1,413. At $d=2$, the six remaining branches need at least **1,416 primes in total**. The branches $(4,3,2)$ and $(4,3)$ each need at least **40,270**. Each defect-4 branch omits an eligible prime below its ninth-largest inner prime. Each other branch omits one below its eleventh-largest. [Proofs, branch table, and reproducible certificates](notes/odd-support-certificates.md)

For every fixed squarefree $d>1$, the number of possible largest primes $x\le X$ is $O_d(\sqrt{X\log X/\log\log X})$, with no prescribed partner cardinality. The bound follows from a divisor near $\sqrt X$ and a single residue class modulo its square. It permits individual witnesses. [Proof and short-interval version](notes/bado-prime-sieve.md#a-stronger-bound-from-the-exact-equality)

If the partner $e=d+d'x$ has a prime factor at least $\lambda\sqrt e$ for fixed $\lambda>0$, the count for that core is $O_{d,\lambda}(X^{1/4}\sqrt{\log X/\log\log X})$. The proof also counts composite $x$. [Large-factor counting bound](notes/partner-prime-defects.md#counting-partners-with-a-large-prime-factor)

If a member consists of two odd primes $p<q$, its partner has at least **114,916,198 prime factors**. For $p\ge5$ it needs more than **$2.88\cdot10^{58}$**. The corresponding largest prime $q$ has more than a billion decimal digits at $p=3$, and more than $10^{60}$ digits at $p\ge5$. [Bounds, congruence modulo 32, and exact certificate](notes/two-prime-members.md)

There is also a power saving with the core allowed to vary. For example, the number of Bado pairs with $e\le X$ and at most four prime factors in $d$ is $O_\epsilon(X^{15/16+\epsilon})$, allowing any number of partner primes and composite $e'/d$. A divisor of the partner located relative to the largest entry on the other side gives a bound for every fixed core factor count. [Uniform counting proof](notes/bounded-side-count.md)

With both $d$ and $e$ allowed to vary, the number of Bado pairs with $e\le X$ and $e'/d\ge Y$ is $O_\epsilon(X^{1+\epsilon}Y^{-1/4})$. Across all sizes, even the weighted sum $\sum_{(d,e)}(e'/d)^\eta/e$ converges for every $0\le\eta<1/4$. The total number of pairs is at most $X\exp(-c\sqrt{\log X\,\log\log X})$ for each fixed $c<\sqrt{2/3}$ and all sufficiently large $X$. All three estimates include composite values of $e'/d$. [Proof, exact bounded-height search and verification](notes/large-prime-count.md)

For $d=2\,214\,502\,422$, the partner needs at least 74 primes and a witness needs at least 81 primes in total. Two independent enumerations exclude 72 partner primes, allowing both largest primes to be arbitrarily large. They also reproduce Bonfioli’s 70-prime total bound at $d=42$. [Proof and reproduction commands](notes/bado-ppn-sectors.md)

For $d=42$, a separate calculation excludes 66 partner primes as well. On all 156 remaining tails, the least possible product of the last two primes in the required residue class exceeds its upper bound. A witness in this sector needs at least 68 partner primes and **72 primes in total**. [Rank bounds and exact search](notes/bado-ppn-sectors.md#the-66-prime-case-at-42)

## Status: OPEN / NUM

## ErdosGPT progress mapped 2026-11-19

Partition-free necessary square tests with exact recovered-witness checks; finite support searches found no witness. Classical derivative-cycle reformulation is attributed.

These are workspace results and source-audit outcomes. Status dates and attribution in the linked notes govern; this import is not a new mathematical or live catalogue review. Read accompanying reviews before using a draft claim.

### Files

- conjecture_candidates.md (reference-only archive omitted)
- [egyptian_attacks.md](../meta/erdosgpt/research_notes/Open%20Hexagon%20witness%20attacks/egyptian_attacks.md)

Scripts and their saved outputs are indexed together in the [complete problem inventory](../meta/erdosgpt/PROBLEM_INDEX.md#erdős-0307). The source snapshot retains sibling files and the original `tasks/` and `research_notes/` layout so script-relative reads remain valid.

See the [import and verification record](../meta/erdosgpt/README.md) for execution instructions, provenance and limits.

## Layout and how to continue

Uploaded 11 December 2026 from the local workspace. Before that date this folder held only the mapped summary above.

| Path | Contents |
|---|---|
| `notes/` | 38 proof notes, one per case or technique. [notes/proof-checklist.md](notes/proof-checklist.md) is the master list of open gaps. [notes/prime-reciprocal-product-checklist.md](notes/prime-reciprocal-product-checklist.md) is an earlier round summary. |
| `code/` | Python verifiers and tests, plus C++ headers for the interval searches (`*.hpp`, `size61_nine_same.cpp`). `WitnessHeight.cs` is a C# height bound. |
| `results/` | Saved certificates and case records (`*.jsonl`, `*.json`, `core-partner-bounds.csv`). |

The raw console logs of the long C++ searches (`tmp/erdos307-*.txt`, about 2 GB) and the compiled `Erdos307*.exe` binaries were not uploaded. The notes record the counts each search reported, and the sources in `code/` regenerate them.

To continue, read `notes/proof-checklist.md` and pick an open size-61 split (15+46, or k+(61−k) with 17 ≤ k ≤ 30) or one of the 13 open progression indices in `notes/progression-mass.md`. Run `python -m unittest discover -s code` before and after changes. Some tests need `python-flint`.

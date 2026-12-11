# Finding a witness for Erdős #307

**I would pick Erdős #307, Barbeau’s prime reciprocal product problem.** Do two finite sets of primes $P,Q$ exist such that

$$
\left(\sum_{p\in P}\frac1p\right)\left(\sum_{q\in Q}\frac1q\right)=1?
$$

Its appeal for an LLM is that one example answers the whole question, and a reader can verify it with integer arithmetic. Another repository entry, Erdős #423, asks for an asymptotic law for a sequence. Any finite sample there still needs an argument about all sufficiently large terms. For #307 the search itself could produce a proof. The problem remains open in the sources checked on November 19, 2026. [Repository entry for #307](https://github.com/sunayvenkat/openproblems/tree/0190ac86db932b3b5d891698cf54ef724c16cb78/erdos-0307-prime-reciprocal-products) · [Repository entry for #423](https://github.com/sunayvenkat/openproblems/tree/0190ac86db932b3b5d891698cf54ef724c16cb78/erdos-0423-greedy-consecutive-sums) · [Barbeau’s original discussion, p. 178](https://smc.math.ca/wp-content/uploads/crux-pdfs/Crux_v3n07_Aug.pdf)

## Choosing one side determines the other

Write $a=\prod_{p\in P}p$ and $b=\prod_{q\in Q}q$. The arithmetic derivative sends each prime to $1$ and obeys the product rule, so $a'=\sum_{p\in P}a/p$. The first reciprocal sum is $a'/a$ in lowest terms. For each prime $p\mid a$, only the nonzero term $a/p$ survives modulo $p$. The same holds for $b'/b$. Two positive reduced fractions are reciprocals precisely when their numerators and denominators exchange places. Thus the **exact witness test** is

$$a'=b\qquad\text{and}\qquad b'=a.$$

These identities force $P$ and $Q$ to be disjoint. Given $P$, the prime factors of $a'$ are the only possible $Q$, and $a'$ must be squarefree. For example, $P=\{2,3,5\}$ forces $b=31$. The return test fails because $31'=1$ while $a=30$. Ufnarovski and Åhlander proved that any arithmetic-derivative cycle of period exactly two has squarefree members with disjoint prime factors, giving the converse from cycles to prime sets. [Ufnarovski and Åhlander, §2, p. 5](https://cs.uwaterloo.ca/journals/JIS/VOL6/Ufnarovski/ufnarovski.pdf#page=5)

## What the lower bounds establish

**59 primes follow from an elementary inequality.** The two sums are $s$ and $1/s$, with $s\ne1$ by the reduced-denominator argument. Thus the union’s reciprocal sum exceeds $2$. The first 58 primes sum reciprocally to about $1.99874$, the first 59 to about $2.00235$. **60 primes follow from Bonfioli’s Lean-checked exclusion** of the 49,961 candidate unions of size 59. **Bonfioli’s October 2026 computation raises the lower bound to 61.** The Lean theorem assumes the conclusion of one exhaustive search, called Stage A, which found no cycle in the remaining case. His project ran two independent implementations outside Lean. I checked the proof dependencies. I did not rebuild the proof or rerun that search. [Bonfioli’s manuscript](https://github.com/ElVec1o/erdos307/blob/v1.76.2/paper/erdos307.tex#L1184-L1233) · [Formal verification status](https://github.com/ElVec1o/erdos307/blob/v1.76.2/README.md)

I reproduced the user repository’s separate search. It deleted four primes in every possible way from each initial pool of 65 through 69 primes. Of **3,843,126 unions**, 771,907 had reciprocal sum above two. None passed the first square test. For $R=ab$, the product rule at a solution gives $R'=a^2+b^2$, so $R'-2R=(a-b)^2$. This calculation excludes precisely the tested unions. Each fixed pair of set sizes admits a finite search in principle, but the sizes themselves have no known uniform upper bound. [Repository search and counts](https://github.com/sunayvenkat/openproblems/blob/0190ac86db932b3b5d891698cf54ef724c16cb78/meta/erdosgpt/research_notes/Open%20Hexagon%20witness%20attacks/erdos307_support_search.json) · [Fixed-size finiteness proof](https://github.com/ElVec1o/erdos307/blob/v1.76.2/paper/erdos307.tex#L539-L576)

## A first case with an unrestricted fifth prime

At 61 primes, every prime through 73 must occur. If one were missing, the union’s reciprocal sum would be at most $T_{62}-1/73<2$, where $T_k$ sums the reciprocals of the first $k$ primes. Denote those 21 required primes by $F$. [Bonfioli’s forced-prime calculation](https://github.com/ElVec1o/erdos307/blob/v1.76.2/paper/erdos307.tex#L666-L675)

**A 61-prime solution needs at least five primes on each side.** Since $T_{61}<2.01<0.9+1/0.9$, both reciprocal sums exceed $0.9$. A side $P$ of at most four primes would need 2 to reach that sum. Every cofactor of the odd product $b$ is odd, so $b'=a$ even forces $|Q|$ even and $|P|$ odd. A singleton falls below $0.9$. Three primes would have to be $2,3,p$ with $p<15$. Then $a'=5p+6$ is one of $31,41,61,71$, all prime, forcing $Q$ to be a singleton. This leaves the split of five and 56 as a first target.

Fix four primes $C\subset F$ including 2, and let $x$ be the fifth prime of $P$. Put $H=\prod C$ and $h=H'$. The required product of $Q$ is $b=hx+H$. If $x\le73$, then $b\le5\cdot73^4<2^{56}$, too small for 56 primes. Thus every $r\in F\setminus C$ must divide $b$. Any such $r$ dividing $h$ rules out the entire choice of $C$, since $b\equiv H\ne0\bmod r$. For example, $C=\{2,3,7,13\}$ gives $H=546$, $h=575$. Both 5 and 23 must divide $575x+546$, yet neither can, whatever prime $x$ is.

Choosing three of the 20 odd primes in $F$ alongside 2 gives 1,140 cores. Counting those with a prime of $F\setminus C$ dividing $h$ eliminates **805**. The respective counts for zero through five such divisors are $335,464,229,89,22,1$. The **335** cores with zero divisors give the next assignment. [Counting rule and worked proof](<C:/Users/sunay/OneDrive/Documents/ChatGPT/ErdosGPT/research_notes/Prime reciprocal product checklist/worklist.md>)

## Checklist for the next LLM

- [ ] **Build the witness check.** Accept two nonempty lists of distinct primes. Verify primality, disjointness and both integer identities. Use $\{2,3,5\},\{31\}$ to test that a one-way match is rejected.
- [ ] **Reproduce the 805 exclusions.** Enumerate the 1,140 cores as defined above. Output each excluded core with one prime divisor of $h$ witnessing its exclusion, and retain the 335 survivors.
- [ ] **Constrain the fifth prime.** For each survivor and $r\in F\setminus C$, reduce $b'=Hx$ modulo $r$ to get $b/r\equiv Hx\bmod r$. Substitute $b=hx+H$ to obtain $(h-rH)x\equiv-H\bmod r^2$. Combine the 17 congruences by the Chinese remainder theorem. For each resulting progression, seek a prime $x$ for which $b$ has the remaining 39 required distinct prime factors above 73 and $b'=Hx$, or prove that every $x$ in the progression fails. Record open progressions explicitly.
- [ ] **For a positive answer, certify the pair.** Return both prime lists, their products and cofactor sums, with an independent exact check of the original equation. One pair at any size completes the problem.
- [ ] **For a negative answer, tackle the uniform gap.** Bado’s largest-prime criterion gives a precise target. For every coprime squarefree $d,e>1$ satisfying $d'e'=d(e-d)$, prove that $e'/d$ cannot be a prime larger than every prime divisor of $de$. Such a prime $q$ would give $(qd)'=d+qd'=e$ and $e'=qd$. Conversely, removing the largest prime from a genuine cycle produces exactly these conditions. A proof for all $d,e$ would settle nonexistence. [Bado, Theorem 3.1](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO_CYCLES)
- [ ] **State the exact scope of an unfinished result.** Even exhausting all 335 progressions leaves five-prime sides with fewer than four primes through 73, other size splits at 61, and every larger size. Identify the first family still open and the lemma needed to handle it.

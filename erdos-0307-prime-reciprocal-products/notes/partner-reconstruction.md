# Recovering a partner from the primes it shares with a reference set

Let $d>1$ be squarefree, $u=d'$, and let $e$ be a coprime squarefree partner in Bado's equation $ue'=d(e-d)$. For any squarefree reference product $J>1$ coprime to $du$, one continued-fraction calculation recovers every possible partner which shares enough of $J$. Both the reference primes and the partner can have arbitrary cardinality. [Bado’s reduction](bado-fixed-divisors.md) · [Exact certificate](../code/bado_reconstruct_partner.py)

## The reconstruction formula

Set $F=\gcd(e,J)$, $M=J/F$ and $v=e/F$. The identity $u\mid e-d$ follows from $\gcd(d,u)=1$. Define the least nonnegative residue modulo $uJ$ by

$$
 c\equiv-d^2(uJ')^{-1}\pmod J,\qquad cJ\equiv d\pmod u .
$$

The inverse exists by squarefreeness of $J$, and $\gcd(J,u)=1$ makes the two congruences compatible. For every prime $p\mid F$, reducing Bado's equation gives $u(e/p)\equiv-d^2\pmod p$, whereas $J'\equiv J/p\pmod p$. Canceling $F/p$ in $e/p\equiv cJ/p\pmod p$ gives $v\equiv cM\pmod F$. So $F^2\mid cJ-e$. Also $u\mid cJ-e$ and $\gcd(u,F)=1$. Thus for some integer $h$,

$$
 e=cJ-uhF^2,\qquad \frac c{uJ}-\frac h{M^2}=\frac e{uJ^2}.
$$

In particular, for two distinct partners $e_1,e_2$ of the same $d$, take $J=\gcd(e_1,e_2)>1$. Then $uJ^2\mid e_2-e_1$. Their corresponding values of $x$ are separated by a multiple of $J^2$.

If $p\mid M$, then $p$ divides neither $e$ nor $F$, so $p\nmid h$. The fraction $h/M^2$ is reduced. Whenever **$uF>2vM^2$**, equivalently $2eM^4<uJ^2$, its distance from $c/(uJ)$ is less than $1/(2M^4)$. Legendre's criterion makes it a continued-fraction convergent. Enumerate the convergents of $c/(uJ)$, keep square denominators $M^2$ with $M\mid J$, and recover $e$ from the displayed formula. Only $O(\log(uJ))$ fractions are inspected. [Legendre’s criterion](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html)

There is a faster test for partners of bounded height $e\le H$. Put $B=\lfloor\sqrt{(uJ^2-1)/(2H)}\rfloor$. Two distinct reduced fractions of denominator at most $B$ are at least $1/B^2$ apart. If $2HM^4<uJ^2$, then $M^2\le B$ and the true fraction is within $H/(uJ^2)<1/(2B^2)$ of $c/(uJ)$. It is the unique nearest fraction of denominator at most $B$. When $B=0$ there is no such partner.

As a positive check, the relaxed Bado solution $d=47057$, $u=1$, $e=47058=2\cdot3\cdot11\cdot23\cdot31$ is recovered using $J=2\cdot3\cdot5\cdot11\cdot31$ and $H=47058$. Here the prime 5 is missing from the partner and the prime 23 is missing from the reference. Its $x=(e-d)/u=1$ explains why it gives no witness.

A second check uses $d=3\cdot11\cdot331=10923$, $u=4667$ and $e=2\cdot5\cdot1559=15590$. Exact addition gives $e'=10923$ and $e=d+u$, again with $x=1$. The reference $J=17\cdot1559$ recovers $e$ with just the prime 1559 shared. Here $F=1559<2vM^2=5780<uF$.

## Applying the test to the original 335 progressions

For each recorded four-prime core $d$, impose just the 17 original congruences on $x$, so the product $D_0$ of the 17 primes through 73 outside the core divides $e=d+ux$. Bado's equation itself then fixes $x\bmod D_0^2$ by the previous local calculation with $F=J=D_0$. The partner is odd and $e'=dx$ is even, so its number of primes is even. Every even count allowed by the saved lower bound is included. [Original progressions](../results/size61-progressions.jsonl) · [Partner count bounds](../results/core-partner-bounds.csv)

Let $s$ be the lower bound in the last column for this core and $E_s$ the product of its first $s$ eligible primes, those coprime to $du$. Hence $e\ge E_s$. The certificate uses the height

$$
 H=\max(d+u\,10^{143},\,1000E_s).
$$

All 335 rows are empty up to their respective heights, at every partner cardinality. Thus each row requires $x>10^{143}$ and $x>(1000E_s-d)/u$. The latter inequality is stronger on 255 rows. For $\{2,59,61,71\}$ it gives $x>10^{1640}$.

This bounded exclusion also holds for **every positive integer $x$**, including composites, under the same congruences and Bado's equation. Let $b$ be the least positive residue for $x\bmod D_0^2$. The 335 exact checks give $2^{70}d^2<u(d+ub)$, hence $\sigma(e)>d/u-2^{-70}$. This supplies the only preliminary mass bound needed for the recorded lower cardinality $s$. The earlier count calculation excludes its boundary cardinalities by checking for integer completions. Both steps apply to composite $x$ as well. In the bounded part of the new search, all 62,076 values reaching the progression failed at a prime divisor or on reciprocal mass. None needed the primality test to eliminate it. [Integer cardinality certificate](../code/bado_partner_counts.py)

To bound all partners up to $H$, fix the membership decisions for an initial segment of the eligible primes. Its included primes have product $f$. If $uf^2>H$, the congruence for $e/f$ modulo $uf$ determines at most one positive $e\le H$. Otherwise build a lower bound on the remaining partner primes in increasing order. Suppose their predecessors, including the fixed primes, have product at least $G$. For each possible next prime $q$, use the reference $J$ consisting of all eligible primes through $q$ except those explicitly excluded in the fixed segment. If the prime at this rank is $q$, the true shared product $F$ is at least $Gq$. Hence $u(Gq)^4>2HJ^2$ implies reconstruction as above. After setting aside such cases, the first remaining $q$ bounds this prime from below. Multiply $G$ by $q$ and repeat. Once $Gq>H$, no further prime fits.

This gives an upper bound on the cardinality and on the reciprocal sum of every partner still under consideration. If the largest allowed even count is below $s$, or the sum cannot reach $(d/u)(1-d/E_s)$, check the reference sets set aside above and close the branch. Otherwise split on inclusion of the first undecided prime. Reciprocal contributions are rounded up in units of $2^{-80}$ and the required bound is rounded down. A direct comparison with all subsets on small prime tables tested the rank argument on 56,077 choices. It covered 7,939 by the reconstruction inequality and bounded each prime at its rank on the other 48,138.

Every reconstructed integer must meet the progression for $x$. The code checks each known small divisor, bounds the reciprocal sum, and tests primality of $x$ as needed. After trial division through a prime $p$, the remaining cofactor $w$ contributes at most $n/(p+1)$ to the mass, where $n=\lfloor\operatorname{bitlength}(w)/\lfloor\log_2(p+1)\rfloor\rfloor$. The product of more than $n$ primes above $p$ would exceed $w$. One candidate for the core $\{2,7,47,59\}$ had a 607-digit value of $x$. After division through 99,991 its missing mass exceeded $0.0039$, while its remaining factors could contribute less than $0.00064$. The verifier increases its trial limit to one million when required. An unresolved candidate stops the calculation.

The same program checks all convergents for each reference consisting of the first $j$ eligible primes, from $j=17$ through $s+16$. For each such reference it covers every $e\ge E_s$ with $uF>2vM^2$, including partners above $H$. Outside the searched heights and these neighborhoods, partners at larger cardinalities remain possible. The original five-against-56 family has already been excluded for every $x$. [Proof for the original family](size61-progressions.md)

The calculation exhausted 1,513,785 prefixes and checked 12,798,516 reference sets in the bounded search. Across 61,238 initial segments, the additional convergent checks produced 18,786 products. Across both checks, 78,475 reconstructed values passed the progression. Of these, 62,875 failed at a prime divisor, 14,603 failed the mass bound and 997 had composite $x$. These are counts of checks and can include repeats. No value remained.

The search was also run using just the congruence modulo $J$ to reconstruct $e$, with $x$ capped at $10^{140}$ and the same per-core bound $1000E_s$. This uses the weaker sufficient condition $F>2vM^2$ and checks a different collection of branches. It exhausted 1,496,323 prefixes and 11,901,980 reference sets. Of 30 reconstructed products in the progression, 25 failed at a prime divisor and five failed the reciprocal-sum bound.

Run from the problem folder with Python 3.8 or later.

~~~sh
python code/bado_reconstruct_partner.py
~~~

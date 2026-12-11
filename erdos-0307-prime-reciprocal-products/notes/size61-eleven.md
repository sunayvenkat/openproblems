# Eleven primes against 50

Let $P$ have eleven primes, let $x>y$ be its two largest, and let $q=\max Q$. Write $\sigma$ for the sum of the reciprocals of a set of primes and $H_j$ for the mass of the first $j$ primes. Parity forces $2\in P$. The product of the first 50 odd primes exceeds $11(10^9)^{10}$, so $x>10^9$. Removing $x$ gives $\sigma(P)>0.926$ and forces every prime through 103 into the union. The $j$-th largest remaining prime is bounded by $\lfloor j/(2-H_{60-j}-10^{-9})\rfloor$. For $j=2,\ldots,10$ the bounds are $1587,606,461,400,366,344,326,313,303$. [Exact integer checks](../code/size61_eleven.py)

If $y>q$, the product of the nine smaller primes in $P$ is at most twice the product of the first eight rank bounds. The partner has product at least that of the first 50 odd primes. The member ratio then gives $x>10^{35}$. If $q>y$, bound the ten-prime product $M(P)/x$ by twice the product of all nine rank bounds and bound $M(Q)/q$ below by the product of the first 49 odd primes. Then $x>10^{66}q$. In particular $x$ is the largest prime in either placement.

## The case where both 3 and 5 are absent from the eleven-prime side

This case is excluded. In an $11+50$ witness, the eleven-prime side must contain **2 and at least one of 3 and 5**.

First consider the first missing prime among $7,11,13$, assigning all preceding primes in that list to $P$. For $y\le1587$ enumerate the ten-prime cores whose mass is greater than $0.926-10^{-9}$. For $y>1587$ the largest two primes are on $P$. Remove them, enumerate the 59-prime bases and apply the short-side divisibility test. When 11 is the first omission and $y>1587$, omitting 13 as well would put the maximum mass of $P$ below 0.926. Both enumerations use the exact partner procedures from ten against 51, with 50 slots on the partner side. [Equations and coverage of the unbounded last prime](size61-ten.md)

| First omission | Small-$y$ cores | Excluded by forced divisor | Excluded by partner mass | Partner searches | Final divisions | Large-$y$ cores | Large-$y$ splits passing the prefix congruence |
|---|---:|---:|---:|---:|---:|---:|---:|
| 7 | 43 | 27 | 1 | 15 | 0 | 0 | 0 |
| 11 | 814,499 | 537,577 | 231,030 | 45,892 | 22,106 | 5,149 | 32,282 |
| 13 | 6,507,781 | 4,004,128 | 2,245,985 | 257,668 | 308,668 | 53,189 | 215,815 |

All small-$y$ searches gave zero admissible integer completions. Every large-$y$ split failed the division for $xy$. Hence only $2,7,11,13\in P$ needs further testing under the two omissions.

**Both largest on $P$.** Delete $x,y$ and write the nine-prime core as $a$, with $c=2\cdot7\cdot11\cdot13\mid a$. The remaining base $D=ab$ has 59 primes, each at most 1,587, and the union second prime $y$ is at least 311. Use the same 18,284,220-base enumeration as for nine against 52. Its extra rounding unit also covers $1/x<10^{-35}$. The mass bound leaves 4,245,561 possible five-prime extensions of $c$. Index their reciprocal sums modulo $c^2$ and retain the splits with $\sigma(b)\equiv c/c'\bmod c^2$. Of the 1,236,547 splits passing the congruence and membership, 53 pass the next prime-square congruence and none pass the following one. [Congruences](local-witness-tests.md) · [Native verifier](../code/size61_nine_same.cpp)

**Opposite sides, $q>10^6$.** Delete $x,q$, write $D=dF$ with $d=M(P)/x$, put $s=d'/d$, and let $U=Dq$. The single-tail identity gives

$$
s+1/s-\sigma(D)=\frac{1+d^2/(sD)}q .
$$

Also $\sigma(D)>2-10^{-6}-10^{-35}$. The 59-prime mass bound leaves 50,108 bases, and comparing $H_{59}+10^{-6}+10^{-35}$ at $0.952+10^{-35}$ gives $s>0.952$. At scale $L=2^{60}$ the correction $Ld^2/(sDq)$ is below one. Sort the bases by $\lfloor L\sigma(D)\rfloor$. For each core, put $v=\lfloor L(s+1/s)\rfloor$. Inspect all base entries between $v-\lceil L/10^6\rceil-2$ and $v+1$ inclusive. There are 4,671,227 cores, 45,790,270 mass matches and 8,622,092 matches with $d\mid D$. With $K=D-d'F'>0$, the exact division $q=(d^2+Fd')/K$ gave zero admissible integers. [High-prime verifier](../code/size61_eleven.py)

**Opposite sides, $q\le10^6$.** Let $p_1<\cdots<p_{10}$ be the primes of $d$ and $T$ the product of the five largest primes of $D$. Since $d\mid D$ and $D$ contains 59 primes, $T\ge\prod_{i=6}^{10}\max(257,p_i)$. At most five primes of $d$ can exceed 257, since otherwise $\sigma(d)\le1/2+1/7+1/11+1/13+6/257<0.926-10^{-9}$. Replace the primes above 257 by the same number of smallest primes above 257. This increases the reciprocal mass and preserves

$$
\frac{d}{\prod_{i=6}^{10}\max(257,p_i)} .
$$

The replacement primes end at 281. Enumerating the resulting ten-prime sets with outward-rounded mass at scale $2^{50}$ gives 2,631,874 entries and maximum ratio $782782/257<3100$. Thus $d<3100T$. The rank bounds above also give $T\le T_0=1587\cdot606\cdot461\cdot400\cdot366$ in this placement. The interval certificate for all size-61 partitions excludes this entire range of $d$. [Calculation and reproduction commands](size61-nine.md#remaining-branches)

To reproduce the short-side tests, run the following from the problem folder. Build the native program with the command in the linked interval certificate.

~~~sh
python code/size61_eleven.py
python code/size61_eleven.py --large-opposite
./size61_nine_same --eleven-same
~~~

## Completion of the two remaining assignments

The disjoint cases were $3\in P$, and $3\notin P$ with $5\in P$. The bounded-core certificate excludes both placements of the two largest primes when the second-largest is at most one million. Above that cutoff, a prefix congruence excludes both largest on $P$. With one on either side, the two possible smallest-prime pairs gave 227,467,596 exact divisions and zero integral partner primes. **There is no $11+50$ witness.** [Bounded range](size61-core-interval.md) · [Both large-prime placements](size61-high-short-sides.md)

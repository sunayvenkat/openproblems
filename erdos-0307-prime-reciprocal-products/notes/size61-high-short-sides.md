# Two large primes at total size 61

Let $P$ be the short side, $k=|P|$, and $x>q$ the two largest primes of the union. This search covers $q>10^6$. The complementary interval has an independent core reconstruction. [Bounded second-largest prime](size61-core-interval.md)

## Which primes have to be on the short side

For $11\le k\le14$, the largest prime $y$ of $P$ exceeds $10^6$, since $k y^{k-1}\ge M(Q)\ge\Pi_{61-k}$. After deleting $y$, the second-largest of the remaining 60 primes is below 1,600 by their reciprocal mass. If the next prime on $P$ exceeds every prime of $Q$, then $y=x$ and $x^2>(9/10)\Pi_{61-k}/1600^{k-2}$. Otherwise, bounding the other $k-1$ primes of $P$ gives $y/\max Q>(9/10)\Pi_{60-k}/1600^{k-1}>10^{30}$. Thus again $y=x$. In both placements $x>10^{20}$, with $x>10^{25}$ for $k=11,12$. For eleven this also follows from the stronger earlier bounds. [Integer inequalities](../code/size61_core_bound.py) · [Eleven-prime rank bounds](size61-eleven.md)

Let $D$ be the product of the 59 primes after deleting $x,q$. Then $\sigma(D)>2-10^{-6}-10^{-20}$. The two independent base enumerations give the identical 50,108 sets. The first 59 primes end at 277. Each base exchanges at most five of them for primes above 277. Since $\sigma(P)+1/\sigma(P)\le H_{59}+10^{-6}+10^{-20}$, the reciprocal sum on $P$ is between $0.952$ and $1.05$. Even after deleting both large primes its remaining sum exceeds $0.951$.

For eleven, parity puts 2 on $P$ and the earlier search forces at least one of 3 and 5 onto $P$. If both belong to $P$, the maximum partner sum is the sum of the first 50 primes outside $\{2,3,5\}$. Its reciprocal exceeds $1.0567$, so this assignment is impossible above one million. More precisely, comparing that lower bound and its reciprocal to $H_{59}+1/q+10^{-35}$ gives $q\le1439$. Thus the two possible smallest primes of $P$ at large $q$ are $(2,3)$ and $(2,5)$, with the third at least 7. For twelve, $P$ is odd. Omitting either 3 or 5 puts the sum of its first eleven primes plus $10^{-6}$ below $0.926$, while $H_{60}+10^{-6}$ gives $\sigma(P)>0.926$. The two smallest primes of $P$ are therefore 3 and 5. [Small-prime and mass comparisons](../code/size61_core_bound.py) · [The joint omission at eleven](size61-eleven.md)

## Both large primes on the short side

Write $D=ab$ and $P$ as the primes of $a$ together with $x,q$. Then $M(Q)=b$. For every $p\mid a$, $\sigma(b)\equiv p\pmod{p^2}$. If $c$ is the product of the four smallest primes of $a$, the four congruences combine into $\sigma(b)\equiv c/c'\pmod{c^2}$. Those four primes belong to the first 59 primes, since $a$ has at least nine factors and at most five exceed 277. [Prime-square congruences](local-witness-tests.md)

For each allowed four-prime prefix, the native verifier indexes subsets of the first 59 primes by the sum of their inverses modulo $c^2$. For every base it assigns each inserted prime to either side, subtracts its contribution and looks up the exact complementary residue. It checks the base membership and then the remaining prime-square congruences in descending prime order. Its mass pruning rounds outwards. As a control, it computes the target residues directly from a planted 50-prime complement after replacing 233 by 293 and recovers the planted split. [Native enumeration](../code/size61_eleven_high.hpp)

| Split | Nonempty four-prime prefixes | Residue lookups | Splits passing four congruences and membership | Passing fifth | Passing sixth |
|---|---:|---:|---:|---:|---:|
| $11+50$ | 203 | 71,618,709 | 2,727,451 | 65 | 0 |
| $12+49$ | 2 | 623,220 | 7,723 | 0 | 0 |
| $13+48$ | 282 | 258,131,834 | 117,014,899 | 1,837 | 0 |
| $14+47$ | 5 | 3,082,215 | 1,876,425 | 28 | 0 |

The last two rows sum the individual triples listed below. The program checks disjoint batches of subsets against every eligible base. A base can require several lookups across batches, but each compatible split has one short-side subset. The sixth congruence excludes **every** surviving same-side split at all four sizes.

## One large prime on each side

Write $P$ as the primes of $a$ together with $x$, and $Q$ as the primes of $b$ together with $q$, so $D=ab$. Put $s=a'/a$, $S=D'/D$ and $T=10^6$. Then

$$
0<1-s(S-s)<9/(8T),\qquad
s+1/s-S=1/q+\frac{1/x}{s(s+1/x)}.
$$

The first inequality follows by adding $1/x$ and $1/q$ back to the two partial sums, each below $10/9$. For each base, integer square roots bound the two possible intervals for $s$ by expanding $(2s-S)^2$. At scale $L=2^{60}$ the intervals include every sum of $\lfloor L/p\rfloor$ for $p\mid a$, with room for all $k-1$ floors. The Python enumeration computes the windows. The native program checks the bases against its independent replacement enumeration and reconstructs their products, derivatives and rounded masses from the listed primes. [Window construction](../code/size61_nine_large_tails.py) · [Input generator](../code/size61_eleven.py)

For each prefix and number of assigned primes above 277, sort the possible remaining subsets of the first 59 primes by their rounded weight. Visit each mass window in increasing order, retaining only subsets that belong to the actual base. For a retained weight $V$ and $U=\lfloor LS\rfloor$, put

$$
C=(V-L)^2-(U-2L)V,\qquad N=LV,\qquad E=8V.
$$

Any possible $q$ satisfies $|N/q-C|<E$. Indeed $|s-V/L|<13/L$ and the derivative of $s+1/s$ has absolute value less than $1/5$ throughout this range. Rounding $S$ costs less than $1/L$ and the correction containing $1/x$ is less than $1/L$. When $C>E$, the integer comparisons $m(C+E)<N$ and $(m+1)(C-E)>N$ would put $q$ strictly between $m$ and $m+1$. A floating-point quotient proposes $m$. The program discards a split when it verifies both inequalities by integer multiplication.

The implementation first tries a smaller integer comparison. It proposes $g$ near $(V-L)^2/V$ and verifies $|gV-(V-L)^2|\le4V$ exactly. Then $h=g-(U-2L)$ satisfies $|L/q-h|<12$ for every possible $q$. For $16<h<L$ write $L=mh+r$, with $0\le r<h$. If $r>12m$ and $h-r>12(m+1)$, the whole allowed interval for $q$ lies strictly between $m$ and $m+1$. All other inputs continue to the original test. On a sector with 3,264,167,553 mass and support matches, the two implementations sent the same 21,345,410 splits to exact division.

The original identities give $bq=a+a'x$ and $ax=b+b'q$. Eliminating one unknown at a time gives $K=D-a'b'>0$ and the two exact divisions

$$
q=(a^2+ba')/K,\qquad x=(b^2+ab')/K.
$$

The native program prints both base products and both tails for any integral pair in range. Those data determine both lists for the original prime witness checker. The core product and derivative fit the native 128-bit arithmetic since each is below $13\cdot1600^5\cdot277^8<2^{128}$. The divisions use arbitrary-precision integers. A separate Python enumeration builds the cores first and tests exact divisibility on every matching support in its chosen sectors, including those discarded by the native integer interval test. Its counts below agree with the native verifier. All five sectors gave zero admissible integral $q$. [Native divisions](../code/size61_eleven_opposite.hpp) · [Independent enumeration](../code/size61_eleven.py)

| Short side | First three primes | Mass and support matches | Passing integer interval |
|---|---|---:|---:|
| 11 | 2, 3, 47 | 48 | 0 |
| 11 | 2, 5, 17 | 33,627 | 201 |
| 12 | 3, 5, 11 | 159 | 1 |
| 13 | 2, 11, 13 | 5,634 | 37 |
| 14 | 3, 5, 11 | 3,013,671 | 19,314 |

| Split and smallest primes on $P$ | Table entries | Mass and support matches | Exact divisions | Integral $q>10^6$ |
|---|---:|---:|---:|---:|
| $11+50$, $(2,3)$ | 678,352,766 | 29,872,035,498 | 196,660,582 | 0 |
| $11+50$, $(2,5)$ | 102,123,901 | 4,687,448,970 | 30,807,014 | 0 |
| $12+49$, $(3,5)$ | 4,117,897 | 101,041,128 | 660,927 | 0 |
| $14+47$, all three admissible triples | 570,678,608 | 17,966,221,139 | 117,683,701 | 0 |

Together with the bounded search and the thirteen-prime counts below, these placements exclude **$11+50$, $12+49$, $13+48$ and $14+47$ at every prime height**. Any size-61 witness requires at least fifteen primes on each side.

## Bounds for thirteen and fourteen

For $k=13,14$ and $q>10^6$, rerun the base enumeration with $1/x<10^{-20}$. It yields 50,108 bases, including 147 with $D'/D<2$. Each of those 147 gives $q<2D/(2D-D')$ because $1/x+1/q\le2/q$. Otherwise $G=(D')^2-4D^2>0$. Let $a$ have $k-2$ base primes with both tails on $P$ or $k-1$ with one on each side. Its reciprocal sum $s$ exceeds $0.951$. With opposite tails, fix a possible three-prime prefix from the table below, let $f$ be its product and put $h=\sigma(f)$. With both tails on $P$ use $f=1,h=0$. Then $s-h$ is the reciprocal sum of the remaining primes, in lowest terms with denominator $a/f$. Bound that product by $B$ by concentrating mass $0.951-h$ among the eligible ordered primes of $D$. [Product maximization](size61-core-interval.md#applying-the-bound-to-short-sides)

If $S=D'/D$, then $0<s^2-Ss+1<3/q$ by adding the two tails. The nearer root of $z^2-Sz+1$ lies within $3D/(q\sqrt G)$ of $s$. Write $J=\lfloor\sqrt G\rfloor$. For $q>\lfloor12B^2D/J\rfloor$, the distance is less than $1/(4B^2)$, and approximating the root by $(2D'\pm\lfloor2\sqrt G\rfloor)/(4D)$ adds less than $1/(4D)$. Since $B^2<D$, subtracting $h$ gives an approximation to $s-h$ within $1/(2B^2)$. Fractions of denominator at most $B$ are separated by at least $1/B^2$, so its nearest fraction is the only candidate. Multiplying the recovered denominator by $f$ determines $a$. Exact division and the reciprocal sum test decide the core. Across both sizes and both placements, zero recovered fractions gave a valid core. The displayed ceilings round the integer bounds upwards.

| Short side | Both largest primes on that side | Largest on that side and second-largest on the other |
|---|---:|---:|
| 13 | $q<6.87\cdot10^{47}$ | $q<8.21\cdot10^{48}$ |
| 14 | $q<4.66\cdot10^{43}$ | $q<3.48\cdot10^{44}$ |

The verifier prints the exact integer ceilings. The independent congruence enumeration above closes both same-side intervals below them. [Exact calculation](../code/size61_eleven.py)

For thirteen, parity forces the first prime to be 2. For fourteen, the side is odd and its first prime must be 3 since the thirteen smallest primes starting at 5 and $1/x$ give reciprocal sum below $0.926$. Fix the next two primes in order. Upper-bound the short-side mass by taking the least eligible primes in the remaining slots and adding the deleted tail reciprocals. Upper-bound the partner mass by taking the least primes outside the fixed triple in all its ordinary slots. Discard triples whose upper bounds have product at most one, or which violate $0.952<\sigma(P)<1.05$. The resulting lists include every possible triple. [Exact prefix bounds](../code/size61_core_bound.py)

| Short side | Second prime | Possible third primes with both tails on the short side | Additional third primes allowed with opposite tails |
|---|---:|---|---|
| 13 | 3 | 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59 | 61 |
| 13 | 5 | 7, 11, 13, 17, 19 | 23 |
| 13 | 7 | 11, 13, 17 | — |
| 13 | 11 | 13 | — |
| 14 | 5 | 7, 11 | — |
| 14 | 7 | — | 11 |

At fourteen, opposite tails gave 17,963,207,468 mass and support matches with prefix $(3,5,7)$, 3,013,671 with $(3,5,11)$, and zero with $(3,7,11)$. Their exact division counts were 117,664,387, 19,314 and zero. Combined with the same-side and bounded-core tests, this covers every fourteen-prime side.

## Completing thirteen against 48

Here $x$ belongs to the thirteen-prime side and $q$ to the 48-prime side, with $10^6<q<8.21\cdot10^{48}$. The first prime on the thirteen-prime side is 2. These are whole-prefix exclusions across all 50,108 bases.

| Second prime | Third primes excluded | Mass and support matches | Exact divisions | Integral $q$ |
|---:|---|---:|---:|---:|
| 3 | 7, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61 | 301,820,938,980 | 1,978,913,905 | 0 |
| 3 | 11 | 208,582,281,135 | 1,381,246,428 | 0 |
| 3 | 13 | 254,057,992,324 | 1,678,042,895 | 0 |
| 3 | 17 | 235,533,272,388 | 1,551,256,065 | 0 |
| 5 | 7, 11, 13, 17, 19, 23 | 258,296,342,134 | 1,700,023,723 | 0 |
| 7 | 11, 13, 17 | 3,299,062,961 | 21,571,835 | 0 |
| 11 | 13 | 5,634 | 37 | 0 |
| **All** | **Every admissible triple** | **1,261,589,895,556** | **8,311,054,888** | **0** |

This covers every opposite-tail assignment. The bounded search covers $q\le10^6$ and the sixth prime-square test excludes the other placement above that cutoff. Thus **thirteen against 48 is excluded**. The following partial reruns independently covered all fourth primes $t$ above each displayed cutoff in the final three triples. Their counts overlap the preceding totals.

| $r$ | Excluded $t$ | Mass and support matches | Exact divisions | Integral $q$ | Largest remaining $t$ |
|---:|---:|---:|---:|---:|---:|
| 11 | $t\ge67$ | 34,729,097,572 | 227,080,968 | 0 | 61 |
| 13 | $t\ge59$ | 28,386,953,583 | 184,741,422 | 0 | 53 |
| 17 | $t\ge47$ | 14,514,729,116 | 94,162,172 | 0 | 43 |

An independent reconstruction from the twelve ordinary primes also excluded the part of these triples in which every ordinary prime is at most 167. [Independent core reconstruction](size61-core-residue.md) · [Witness checker](../code/check_witness.py)

## Reproduction

Use the GMP build command in the bounded-core proof. Run these commands from the problem folder.

The generated base file contains 49,961 rows with two mass intervals and 147 with one. The generator also certifies each endpoint by squaring integer bounds. With ASCII encoding and one LF after each row, the file's SHA-256 is `d467e413ee99927f2c72bdfeef3913ba370bf0a60ab92f5162981b3b63d55660`.

~~~sh
python code/size61_eleven.py --write-high-bases bases.txt
./size61 --eleven-large-same
./size61 --eleven-large-opposite bases.txt 3
./size61 --eleven-large-opposite bases.txt 5
./size61 --twelve-large-same
./size61 --twelve-large-opposite bases.txt
./size61 --high-same-prefix 13 7 17
./size61 --high-opposite-prefix bases.txt 14 5 7
python code/size61_eleven.py --verify-high-sectors
python code/size61_eleven.py --tail-ceiling 13
python code/size61_eleven.py --tail-ceiling 14
~~~

The last two native commands take the short-side size followed by its second and third primes. An optional final argument on `--high-opposite-prefix` sets the inclusive lower bound on the fourth prime. Substitute the triples and fourth-prime cutoffs from the coverage tables to reproduce each sector.

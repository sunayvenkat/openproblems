# Fifteen against 46 and sixteen against 45

Let $x>q$ be the two largest primes, $D$ the product of the other 59, $t$ their largest prime, and $D_0=\Pi_{59}$ the product of the first 59 primes. The largest prime $x$ belongs to the shorter side in both splits. Every member product exceeds $10^{61}$ and $t\le1597$. Write $d$ for the short-side product after deleting $x$. [Placement proof](size61-tail-placements.md) · [Member product bound](member-height.md)

## Fifteen against 46

Suppose $100{,}001\le q\le10^6$ and $q$ lies on the longer side. Then $d$ consists of fourteen primes of $D$, includes 2, and exceeds $2^{94}$ by the bounded-core certificate. Since $d\le1597^{14}$, we have $1/x<\eta=10^{-15}$. Set $u=1/100{,}001+\eta$. The conditions $\sigma(D)+u>2$ and $\sigma(D)>2-2/100{,}000$ leave 51,444 bases. Each has $D<3D_0$ and contains every prime through 19. [Bounded-core certificate](size61-core-interval.md)

Let $F$ consist of the primes through 19 in $d$. Map the factors of $d$ to the same ranks in $D_0$. Their reciprocal sum can only increase and the ratio of their products is at most $D/D_0$. The smaller root of $z+1/z=H_{59}+u$, rounded down and reduced by $\eta$, bounds $\sigma(d)$ from below. Fixing $F$, bound the remaining product by concentrating the required reciprocal mass in the smallest eligible primes. Using $D/D_0<3$ leaves only $F=\{2,3,r\}$ for $r=5,7,11,13$. [Mass and product bound](size61-core-interval.md#applying-the-bound-to-short-sides)

Repeat this calculation on each actual base with $H_{59}$ replaced by $\sigma(D)$. Only 8,808 bases for $r=7$ and 1,246 for $r=11$ can reach $d>2^{94}$. Enumerate the remaining eleven factors in decreasing order. Discard a branch if even its largest remaining factors would give $d\le2^{94}$. This gives **66,273 cores**. With $a=d,b=D/a$, compute $b'=(D'-a'b)/a$. No core gave two integral tails under $q=(a^2+ba')/(D-a'b')$ and $x=(b^2+ab')/(D-a'b')$ with positive denominator. This excludes the full stated interval. [Enumeration and small exhaustive control](../code/size61_fifteen_sixteen.py)

### Where 3 and 5 can go at fifteen

In both placements $x>10^{20}$. Indeed $M(P)>(9/10)\Pi_{46}$ and the product of $j$ ordinary primes is less than $6\cdot277^j$ by the rank comparison. If both tails are on $P$ then $M(P)<6\cdot277^{13}x^2$. Otherwise $M(P)<6\cdot277^{14}x$. Set $\eta=10^{-20}$. [Rank comparison](size61-tail-placements.md#testing-which-side-can-contain-x)

**Both 3 and 5 on $P$.** Since $2\in P$, the mass of the 46-prime member satisfies $\sigma(Q)\le v=\sum_{i=4}^{49}1/p_i<1$. Consequently $v+1/v\le \sigma(Q)+1/\sigma(Q)<H_{59}+1/q+\eta$. This gives $q\le330$. Every prime of $Q$ is therefore between 7 and 317. Bound $\sigma(Q)$ below by the smaller root of $s+1/s=H_{59}+1/311+\eta$. Only **207** possible sets $Q$ attain the required mass. For $b=M(Q)$, the three prime-square congruences from $2,3,5\in P$ combine to $31b'\equiv30b\pmod{900}$. None of the 207 passes. This excludes the joint inclusion at every height.

In fact **2, 3 and 5 cannot all lie on one side of any size-61 witness**. Any side omitting all three with at most 45 primes has mass at most $v_{45}=\sum_{i=4}^{48}1/p_i<0.925$. Its mass plus its reciprocal would be at least $v_{45}+1/v_{45}>2.00609$. The union has mass at most $H_{59}+1/311+311/190{,}000{,}000<2.00557$. Thus the opposite side would need at least 46 primes. Both sides have at least fifteen, so only $15+46$ with all three on the fifteen-prime side could qualify. The 207 cases above exclude it. [Union mass bound](size61-tail-placements.md#bounding-the-product-of-the-59-smaller-primes) · [Fifteen-prime minimum](size61-high-short-sides.md#completing-thirteen-against-48)

**Both 3 and 5 absent from $P$ through $q=10^6$.** Let $F$ be the exact subset of the primes through 19 on $P$. It comprises 2 and a subset of $7,11,13,17,19$. For $q\ge l$ set $u=1/l+\eta$. The smaller root of $s+1/s=H_{59}+u$ bounds the full short-side mass from below. Subtract $\eta$ for the fourteen ordinary primes with opposite tails or $u$ for the thirteen with both tails on $P$. Fix $F$, bound the product of the other mapped primes at the remaining mass, and multiply the full mapped product by 6. With opposite tails this bounds $d$ below $2^{91}$ throughout. With both tails on $P$ multiply by the upper endpoint of the $q$ interval to bound $d=qa$. The resulting caps are $2^{93}$ for 311–509, $2^{92}$ for 510–1,000 and $2^{91}$ in each of 1,001–5,000 and 5,001–10,000. All contradict the corresponding core certificates. [Core bounds](size61-core-interval.md) · [Stronger bounds through 1,000](#reproduction)

For the remaining same-side interval $10{,}000<q\le10^6$, the two established bounds on $d=qa$ require $a>2^{94}/10^6$ in both subintervals split at 100,000. There are 67,022 bases with $\sigma(D)>2-1/10001-\eta$. The rank bound first leaves five choices of $F$. On each actual base use $\sigma(D)$ in place of $H_{59}$ and the actual primes in the product bound. Only $F=\{2,7,11,13,17,19\}$ on 63 bases survives. Of 3,658,767 possible large cores, 186,829 have enough mass. None satisfies $a\mid b'$ for $b=D/a$, which is necessary since $b'=axq$. [Exact small-prime verifier](../code/size61_fifteen_sixteen.py)

**Opposite tails with 5 on $P$ and 3 on $Q$ through $q=100{,}000$.** Here $d$ consists of fourteen ordinary primes. For each possible largest ordinary prime $t$, put $q_0=\max(l,t+1)$ in an interval starting at $l$. Bound $D/D_0$ from the required mass of the 58 primes below $t$, as in the sixteen-prime calculation below. Fixing $F$ through 19 gives $d<2^{93}$ for $311\le q\le509$ and $d<2^{92}$ for $510\le q\le1000$. For $1001\le q\le100{,}000$, only 114 choices of $t$ allow the product estimate to exceed $2^{91}$. They have 732,665 bases with $\sigma(D)>2-1/q_0-\eta$. Repeating the mass-product bound on each actual base leaves only $F=\{2,5,7,11\}$ on eight bases. Of 24 large cores, 23 have enough reciprocal mass and none yields two integer tails. Thus **a fifteen-prime side with opposite tails and $q\le10^6$ must start with $2,3$, omit 5, and have $q\le100{,}000$**. [Verifier](../code/size61_fifteen_sixteen.py)

The known factors 2 and 3 let the interval reconstruction cover all 939,574,171 supports in this last bounded opposite-side case. None of the 8,632 residual supports gave a possible core. When $q$ joins $x$, factoring out $2q$ covers all 4,409,315,090 supports through one million. The 36,534 exact reconstructions returned zero cores. Thus **both placements require $q>10^6$**. The 50,108 initial bases all include every prime through 167 and end at or below 787. A separate test excludes all 147 with ordinary mass below two, leaving 49,961 in either placement. [Bounded-$q$ counts](size61-prefix-interval.md#results) · [Ordinary-mass exclusion](size61-prefix-interval.md#the-59-smaller-primes-must-already-have-reciprocal-sum-above-two)

**Both 3 and 5 absent above $q=10^6$.** For both tails on $P$ the admissible starting triples are $(2,7,r)$ with $r=11,13,17,19$ and $(2,11,13)$. The congruence search over 50,108 bases gave 24,883,436 splits passing the first four tests, 401 passing the fifth and zero passing the sixth. For opposite tails the prefix bounds add $(2,11,17)$. The six disjoint triples gave 1,988,603,385 exact division tests and zero integral partner tails above the cutoff. Together with the bounded cases and the exclusion of joint inclusion, **the fifteen-prime side contains 2 and exactly one of 3 and 5 at every height**. [Division counts by triple](#opposite-tails-above-one-million) · [Prefix bounds](../code/size61_core_bound.py) · [Congruence verifier](../code/size61_eleven_high.hpp)

At $15+46$ the search has a finite upper endpoint on $q$ in both placements. For each allowed starting triple subtract its reciprocal sum from the two roots of $s+1/s=\sigma(D)$. Bound the denominator of the remaining ordinary-prime sum by its mass and the available primes of $D$. At large enough $q$ the nearest fraction with that denominator bound is the unique candidate. The same reconstruction as at thirteen found zero ordinary cores in the 49,961 bases with $\sigma(D)>2$. The other 147 bases give $q<2/(2-\sigma(D))$ directly. Taking the largest certified cutoff over every base and triple gives **$q<4.31\cdot10^{53}$ with both tails on the short side** and **$q<2.22\cdot10^{58}$ with opposite tails**. [Reconstruction proof](size61-high-short-sides.md#bounds-for-thirteen-and-fourteen) · [Exact computation](../code/size61_eleven.py)

With both largest primes on the fifteen-prime side, the product identity gives a sharper bound. It suffices to consider $q>10^6$. Write $M(P)=axq$, $b=M(Q)$ and $D=ab$. As $H_{59}+10^{-6}+10^{-20}<21/20+20/21$, each member has reciprocal sum below $21/20$. The base satisfies $D<3D_0$ by the bound for $q>100{,}000$ above. For the unique $r\in\{3,5\}$ on $P$, the eleven ordinary primes of $a$ other than $2,r$ have reciprocal sum below $c_r=21/20-1/2-1/r$. By AM–GM, $a>2r(11/c_r)^{11}$. The identity $axq=b'$ and $x>q$ now give

$$q^2 < \frac{b'}a = \frac{\sigma(Q)D}{a^2} < \frac{(21/20)3D_0}{[2r(11/c_r)^{11}]^2}.$$

Thus **$q<1.52\cdot10^{37}$ if $3\in P$**, and **$q<1.78\cdot10^{39}$ if $5\in P$**. Both endpoints also cover $q\le10^6$. [Exact inequalities](../code/size61_fifteen_sixteen.py)

With opposite tails, search the mass intervals for every ordinary core above a specified threshold. This gives $q<10^{54}$ with 3 and $q<10^{51}$ with 5. The later all-split calculation gives **$q<10^{40}$** in both cases, hence $x>7\cdot10^{15}q^2$ throughout. [All-split height bounds](size61-mass-lattice.md) [Proof, exact rounding test and reproduction commands](size61-prefix-interval.md#upper-bounds-when-the-two-largest-primes-are-on-opposite-sides)

## Sixteen against 45

The sixteen-prime side is odd. With opposite tails, $d$ consists of 15 primes of $D$, so $x>10^{61}/1597^{15}>10^{12}$. With both tails on the sixteen-prime side and $q\le1000$, $d$ is a product of fifteen primes at most 1000, giving the same lower bound for $x$. Put $\eta=10^{-12}$.

For a fixed $t$ and $q\ge l$, put $v=1/\max(l,t+1)+\eta$. The 58 smaller factors of $D$ have mass greater than $2-v-1/t$. Bound their product by concentrating mass between the first 58 primes and the largest 58 primes below $t$. Multiplying by $t/D_0$ gives an upper bound $r$ on $D/D_0$. The smaller root of $z+1/z=H_{58}+1/t+v$, rounded down and reduced by $\eta$, gives a lower bound $m$ on $\sigma(d)$.

With opposite tails, bound the product of the 15 mapped odd primes of $d$ using their required mass $m$, then multiply by $r$. These upper bounds round down to the integers displayed. [Exact rank and product calculations](../code/size61_tail_placements.py)

| Range of $q$ | Upper bound for $d$ |
|---|---:|
| 311–421 | 5,805,976,897,550,581,973,290,347,168 |
| 422–700 | 4,508,801,889,511,396,117,851,325,349 |
| 701–1,000 | 1,659,840,361,421,691,401,398,981,481 |
| All $q\ge1001$ | 1,036,322,510,098,945,173,867,806,918 |
| All $q>10^6$ | 455,195,776,908,689,333,622,651,066 |

Through 1,000 these three bounds are below $2^{93},2^{92},2^{91}$ respectively. The exact interval searches below exclude all three. For $1001\le q\le10^6$ the bound is below $2^{90}$, while every surviving core has $d>2^{91}$. Thus **opposite tails at $16+45$ require $q>10^6$**, where $d<2^{89}$. [Earlier interval certificates](size61-core-interval.md)

If both tails are on the short side, write $d=qa$ and fix the set $F$ of primes through 19 in $a$. The other $14-|F|$ mapped primes contribute mass greater than $m-1/\max(l,t+1)-\sigma(F)$. Their mass bound gives an upper bound $B$ on their product. In an interval ending at $h$, one has $d\le hr(\prod F)B$. If this fails to place $d$ below the target cap, fix each possible prime $q$ in the interval and recompute $v,r,m$ and $B$ with that exact $q$. Across 311–509, sixteen choices of $t,F$ required the refinement and all gave $d<2^{93}$. Across 510–1,000, 53 choices required it and all gave $d<2^{92}$. [Short-side calculation](../code/size61_fifteen_sixteen.py)

### Both largest primes on the sixteen-prime side above 1,000

Suppose $q>1000$ and $P$ consists of fourteen ordinary odd primes of product $a$, together with $x,q$. The rank comparison gives $a<6\cdot277^{14}$. Hence $x^2a>xqa>10^{61}$ implies $x>10^{12}$. Put $u=1/1001+10^{-12}$, and let $s$ be the smaller root of $s+1/s=H_{59}+u$. Then $0.942<s-u<\sigma(a)<1/s<1.060$. Bounding the mapped product of fourteen odd primes at mass $s-u$ and multiplying by 6 gives $a<10^{25}$, so $x>10^{18}$. Also $H_{58}+2/1588+10^{-18}<2$, which places $t$ below 1588.

For each $t$, the 58 primes smaller than $t$ have reciprocal sum greater than $2-1/t-1/\max(1001,t)-10^{-18}$. Exact rational enumeration gives **782,354** possible bases. The independent native enumeration starts from the first 59 primes, rounds every replacement cost down and the available budget up, and gives the identical count. [Rational enumeration and bound checks](../code/size61_fifteen_sixteen.py) · [Replacement enumeration](../code/size61_nine_same.cpp)

Let $F$ be the exact subset of the primes from 3 through 31 in $a$. Enumerate the remaining ordinary primes above 31 with the mass interval just proved. The complement $b=D/a$ is the complete 45-prime member. For each $p\mid a$, the two identities require $\sigma(b)\equiv p\pmod{p^2}$. Combine the congruences at the largest five primes of $F$, or all of $F$ when it has fewer, and look up the complementary residue across all bases. Then test the individual congruences at the remaining primes. The search recovered a planted 45-prime complement from its exact residues after exchanging 233 for 293 in the base. [Prime-square proof](local-witness-tests.md) · [Native search and planted control](../code/size61_eleven_high.hpp)

The search visited 154 nonempty small-prime assignments, 6,305,495,408 subset entries and 4,448,267,780 lookups. Of the **1,228,838** splits passing the combined congruence and base membership, 24 passed the next congruence and zero passed the following one. Together with the interval through 1,000, this excludes both largest primes on the sixteen-prime side at **every** height. For the opposite placement the bounded argument covers $q\le10^6$. The four triples below cover larger $q$.

### Opposite tails above one million

At $k=15,16$ with opposite tails, the rank comparison gives $a<6\cdot277^{k-1}$ for the $k-1$ ordinary primes on the shorter side. The member ratio gives $ax>(9/10)\Pi_{61-k}$, hence $x>10^{20}$. The mass bound $\sigma(D)>2-10^{-6}-10^{-20}$ leaves the same 50,108 bases as at thirteen. The ordinary short side has mass between 0.951 and 1.05. At sixteen it omits 2 by parity and must contain 3, since even the least fifteen primes starting at 5 have insufficient mass. Bounding the two members' masses for each three-prime prefix leaves only $(3,5,7)$, $(3,5,11)$, $(3,5,13)$ and $(3,7,11)$. [Exact prefix bounds](../code/size61_fifteen_sixteen.py) · [Tail equations and interval method](size61-high-short-sides.md#one-large-prime-on-each-side)

The same mass-window and exact-division search applies with fifteen ordinary primes. The fifteen floors in the mass change $s+1/s$ by less than $3/2^{60}$ since its derivative has absolute value below $1/5$ here. The error allowance of eight units still covers the rounding of $\sigma(D)$ and the deleted $1/x$ term.

| Size | First three primes | Mass and support matches | Exact divisions | Integral partner tails |
|---:|---|---:|---:|---:|
| 16 | $3,5,7$ | 1,092,211,735,825 | 7,167,079,638 | 0 |
| 16 | $3,5,11$ | 2,106,490,106 | 13,686,018 | 0 |
| 16 | $3,5,13$ | 9,933 | 68 | 0 |
| 16 | $3,7,11$ | 417,851 | 2,747 | 0 |
| 15 | $2,7,11$ | 291,660,189,198 | 1,911,433,808 | 0 |
| 15 | $2,7,13$ | 11,802,294,524 | 76,846,085 | 0 |
| 15 | $2,7,17$ | 18,433,096 | 118,618 | 0 |
| 15 | $2,7,19$ | 394 | 1 | 0 |
| 15 | $2,11,13$ | 31,651,306 | 204,873 | 0 |
| 15 | $2,11,17$ | 8 | 0 | 0 |

At sixteen the four rows cover every possible triple. Their 1,094,318,653,715 mass and support matches led to 7,180,768,471 exact divisions and zero integral partner tails above one million. Together with the bounded opposite placement and the same-side exclusion, **$16+45$ is excluded at every prime height**. The six fifteen-prime rows cover the joint omission of 3 and 5. Their 303,512,568,526 mass and support matches gave zero integral partner tails.

A second implementation enumerated 56,303 mass-eligible cores for $(3,5,13)$ and 1,327,858 for $(3,7,11)$. It reproduced the mass and division columns exactly in both rows. Within the $(3,5,7)$ row, four-prime and six-prime prefix enumerations agreed on the overlap with fourth prime at least 17. They found 309,265,150 subset entries, 2,299,757,141 mass and support matches and 14,908,194 exact divisions. The complete $(3,5,7)$ row used 192 six-prime prefixes and 30,538,357,237 entries. The complete $(2,7,11)$ row at fifteen used nine four-prime prefixes and 8,971,690,834 entries. [Independent enumeration](../code/size61_eleven.py) · [Native verifier](../code/size61_eleven_opposite.hpp)

### The third prime on the fifteen-prime side

Write $2,r,u$ for the three smallest primes on the short side. After the small-prime exclusions above, $r$ is 3 or 5. Apply the reciprocal-mass prefix bound to $u$ and test the following disjoint cases across all 50,108 bases. With both largest primes on this side the verifier checks four congruences and then two more. With one largest prime on each side it tests whether the partner prime is integral. [Prefix bounds](../code/size61_core_bound.py) · [Same-side verifier](../code/size61_eleven_high.hpp) · [Opposite-side verifier](../code/size61_eleven_opposite.hpp)

| Placement of $q$ | $r$ | Third primes $u$ tested | Matches after four congruences or the mass and support tests | Fifth congruence or exact divisions | Sixth congruence or integral partner tails |
|---|---:|---|---:|---:|---:|
| Short side | 3 | 7 | 20,279,596 | 241 | 0 |
| Short side | 3 | 11 | 259,271,744 | 2,998 | 0 |
| Short side | 3 | 13 | 274,664,048 | 3,734 | 0 |
| Short side | 3 | 17 | 164,352,884 | 2,186 | 0 |
| Short side | 3 | 19 | 88,756,606 | 1,196 | 0 |
| Short side | 3 | 23 | 36,891,081 | 487 | 0 |
| Short side | 3 | 29 | 13,557,042 | 183 | 0 |
| Short side | 3 | 31 | 6,442,894 | 99 | 0 |
| Short side | 3 | 37 | 2,107,804 | 33 | 0 |
| Short side | 3 | 41, 43, 47, 53, 59, 61, 67, 71 | 1,082,770 | 13 | 0 |
| Short side | 5 | 7 | 1,413,373,607 | 19,014 | 1 |
| Short side | 5 | 11 | 241,257,805 | 3,697 | 0 |
| Short side | 5 | 13, 17, 19, 23 | 34,773,881 | 610 | 0 |
| Long side | 3 | 7 | 984,512,796 | 6,727,615 | 0 |
| Long side | 3 | 29 | 1,317,834,783,563 | 8,629,729,846 | 0 |
| Long side | 3 | 31 | 632,134,059,389 | 4,125,067,717 | 0 |
| Long side | 3 | 37 | 191,820,326,272 | 1,246,091,021 | 0 |
| Long side | 3 | 41, 43, 47, 53, 59, 61, 67, 71, 73 | 71,084,674,411 | 459,349,692 | 0 |
| Long side | 5 | 13 | 436,085,316,400 | 2,855,810,198 | 0 |
| Long side | 5 | 17, 19, 23, 29 | 25,995,577,132 | 169,169,347 | 0 |

The eight final same-side runs, for $r=3$ and $u=7,11,13,17,19,23$ and for $r=5$ and $u=7,11$, visited 237 nonempty four-prime prefixes and 110,573,505,246 subset entries. Of 2,498,847,371 splits passing four congruences, 33,553 passed the fifth. The only split passing the sixth was in $(2,5,7)$ and failed the remaining prime-square tests. Zero passed all congruences. Together with the bounded-$q$ proof and the other triples in the table, **both largest primes on the fifteen-prime side are excluded at every height**.

With opposite tails the open triples are $(2,3,u)$ for $u\in\{11,13,17,19,23\}$ and $(2,5,7),(2,5,11)$. The same-side run at $(2,3,29)$ covered 16 nonempty prefixes and 7,456,896,291 entries. The same-side run at $(2,3,31)$ covered 14 nonempty prefixes and 4,921,022,657 entries. At $(2,3,37)$ the same-side run covered 12 nonempty prefixes and 2,473,595,521 subset entries. The opposite-side run covered 17 prefixes and 13,696,629,911 entries. The native prefix runs check all 50,108 original bases, including the 147 subsequently excluded by the independent mass test. [Bounded-height exclusion](size61-prefix-interval.md#results) · [Remaining ordinary bases](size61-prefix-interval.md#the-59-smaller-primes-must-already-have-reciprocal-sum-above-two)

For $(2,3,31)$ with opposite tails, fixing the fourth prime to be at least 53 left 15 prefixes. Of 16,930,622,386 mass and support matches, 109,024,152 reached exact division and zero gave an integral partner tail. A separate run of the subrange with fourth prime at least 71 gave 92,210,329 matches, 585,403 divisions and zero integral partner tails. The full run extended this to every fourth prime, including 37, 41, 43 and 47. Its 19 prefixes gave 23,444,671,678 table entries, 632,134,059,389 mass and support matches and **zero integral partner tails in 4,125,067,717 exact divisions**. Together with the same-side exclusion, this closes $(2,3,31)$. Reproduce the full run with `./size61 --high-opposite-prefix bases.txt 15 3 31` and the first subrange with `./size61 --high-opposite-prefix bases.txt 15 3 31 53`.

For $(2,3,7)$ the short-side reciprocal sum exceeds 1 in both placements. Beyond the initial triple it has at least ten ordinary primes. At most five can exceed 277, all are at most 787, and $41/42+5/277+5/787>1$. This fixes which side of 1 to search. For each base $D$, add to $41/42$ the reciprocals of its ten largest factors if $q$ joins $x$, or its eleven largest factors if $q$ lies opposite. Call this lower bound $s_0$. Since $s+1/s$ increases for $s>1$, a witness needs $s_0+1/s_0<\sigma(D)+10^{-6}+10^{-20}$. Of the 49,961 ordinary bases this leaves **28,601 with both tails on the short side and 18,411 with opposite tails** for this triple. [Exact counts](../code/size61_fifteen_sixteen.py)

### Searching by the fourth prime

With opposite tails write $2,r,u,v$ for the four smallest primes on the fifteen-prime side. The native command accepts inclusive lower and upper endpoints for $v$ after the triple. For example, the commands with $(r,u)=(5,11)$ and $37\le v\le43$ or $47\le v$ gave 14,979,893 and 14 subset entries. Their sum of 14,979,907 entries, 8,475,434 mass and support matches, and 54,047 exact divisions reproduce the single run for $v\ge37$. All gave zero integral partner tails.

At $(r,u)=(3,7)$ the range $v\le37$ gave 26,678 mass and support matches, 173 exact divisions and zero integral partner tails. The four fourth primes from 41 through 53 at $(3,7)$ added 5,868,736 matches, 40,264 exact divisions and zero integral partner tails. For $59\le v\le89$, 273,367,968 matches led to 1,873,686 divisions and zero integral partner tails. Together with the $v\ge97$ row below, this closes **every fourth prime at $(2,3,7)$**, with 6,727,615 exact divisions over the four disjoint ranges.

At $(3,11)$, $v=13$ gave 130,888 matches, 885 exact divisions and zero integral partner tails. At $(3,29)$, $v\ge61$ gave 2,613,839,025 matches and zero integral partner tails in 16,742,530 exact divisions. For $31\le v\le59$ the seven remaining prefixes gave 31,417,066,871 table entries and 1,315,220,944,538 mass and support matches. All 8,612,987,316 exact divisions failed, closing **every fourth prime at $(2,3,29)$**. Reproduce the two ranges with `./size61 --high-opposite-prefix bases.txt 15 3 29 31 59` and `./size61 --high-opposite-prefix bases.txt 15 3 29 61`. At $(5,11)$ the full range $v\ge23$ gave 43,531,565,386 matches and 283,063,644 exact divisions. No partner tail was integral. Only $v=13,17,19$ remain there. At $(5,7)$ the range $v\ge53$ gave 126,569,566 matches and 805,982 exact divisions with zero integral partner tails. For $r=5$ and $u\ge7$, $v\ge79$ is impossible by mass alone. Even $1/2+1/5+1/7$ plus the eleven largest available reciprocals from 79 onward is below $0.952$, whereas the fourteen ordinary primes have mass greater than $20/21-10^{-20}$.

Consequently the fourth prime on the fifteen-prime side is **at most 89**. For $(2,3,u)$ with $u=7,11,13,17,19,23$, testing $v\ge97$ visited 3,013,903,077 subset entries and gave 64,844,159,812 mass and support matches. All 423,184,644 exact divisions failed to give a partner prime. The ranges already checked for $u=29,31$ cover $v\ge97$, and the mass bound above covers $r=5$. The table gives the six disjoint high ranges.

| Third prime with $(2,3)$ | Mass and support matches | Exact divisions | Integral partner tails |
|---:|---:|---:|---:|
| 7 | 705,249,414 | 4,813,492 | 0 |
| 11 | 49,017,636,191 | 320,622,918 | 0 |
| 13 | 14,544,079,641 | 94,071,052 | 0 |
| 17 | 495,037,248 | 3,156,342 | 0 |
| 19 | 80,168,269 | 508,205 | 0 |
| 23 | 1,989,049 | 12,635 | 0 |

At $(r,u)=(3,23)$ the fourth primes 79, 83 and 89 gave 473,057,181 table entries and 169,086,407 mass and support matches. All 1,076,582 exact divisions failed. Reproduce this range with `./size61 --high-opposite-prefix bases.txt 15 3 23 79 89`. With fourth prime 73, a separate run gave 453,363,111 table entries, 453,641,530 mass and support matches and zero integral partner tails in 2,894,019 divisions. Its command ends in `15 3 23 73 73`. The fourth primes 67 and 71 gave 1,683,362,769 table entries and 4,780,969,303 mass and support matches. All 30,677,368 exact divisions failed. Reproduce this last range with `./size61 --high-opposite-prefix bases.txt 15 3 23 67 71`.

At $(r,u)=(5,7)$ the fourth primes 43 and 47 gave 1,946,366,814 table entries and 5,746,763,540 mass and support matches. All 36,991,418 exact divisions failed. Reproduce this range with `./size61 --high-opposite-prefix bases.txt 15 5 7 43 47`. At fourth prime 41, 2,407,964,977 table entries gave 17,914,939,394 mass and support matches. All 115,866,303 divisions failed. Its command ends in `15 5 7 41 41`.

Seven triples and the following 89 four-prime prefixes cover the remaining opposite-tail searches. Endpoints are inclusive. A row covers the full height range $10^6<q<10^{40}$ subject to the existing exclusions for small ordinary products.

| Second prime $r$ | Third prime $u$ | Fourth prime $v$ | Number of prefixes |
|---:|---:|---:|---:|
| 3 | 11 | 17–89 | 18 |
| 3 | 13 | 17–89 | 18 |
| 3 | 17 | 19–89 | 17 |
| 3 | 19 | 23–89 | 16 |
| 3 | 23 | 29–61 | 9 |
| 5 | 7 | 11–37 | 8 |
| 5 | 11 | 13–19 | 3 |
| | | **Total** | **89** |

## Reproduction

The general interval program screens every partition at the indicated denominator cap. Reconstruct every residual using exact rational arithmetic. Overlapping rows certify different caps and should be reported separately. [Interval proof and build command](size61-core-interval.md#coverage-and-reproduction)

| $q$ interval | Cap exponent | Supports screened | Residuals for exact reconstruction |
|---|---:|---:|---:|
| 311–421 | 93 | 75,345,199 | 18,556,862 |
| 422–700 | 92 | 215,899,827 | 4,913,643 |
| 701–1,000 | 91 | 56,229,809 | 49,145 |
| 422–509 | 93 | 114,017,433 | 30,963,296 |
| 701–1,000 | 92 | 56,229,809 | 703,119 |

Every residual in each row returned zero witnesses. Thus at **every side size**, $d>2^{93}$ for $311\le q\le509$ and $d>2^{92}$ for $510\le q\le1000$. In particular **both placements at $16+45$ are excluded through $q=1000$**.

~~~sh
python code/size61_tail_placements.py
python code/size61_fifteen_sixteen.py
./size61 --sixteen-same
./size61 --high-same-prefix 15 7 11
./size61 --high-same-prefix 15 5 17
python code/size61_eleven.py --write-high-bases bases.txt
python code/size61_eleven.py --verify-high-sectors
python code/size61_eleven.py --tail-ceiling 15
./size61 --high-opposite-prefix bases.txt 16 5 7
./size61 --high-opposite-prefix bases.txt 15 7 11
./size61 --high-opposite-prefix bases.txt 15 5 17
./size61 --high-opposite-prefix bases.txt 15 5 11 37 43
./size61 --high-opposite-prefix bases.txt 15 3 7 0 37
./size61 --screen-large-core 311 421 residuals.txt 93
python code/size61_nine_opposite.py --large-core 93 --screen residuals.txt --workers 8
~~~

Repeat the prefix command with the size, second prime and third prime from each prefix row. Repeat the last two commands with each interval and its cap.

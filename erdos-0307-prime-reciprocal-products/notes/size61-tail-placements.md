# Locating the largest prime at size 61

Let $x>q$ be the two largest primes of the union, let $D$ be the product of the remaining 59, and let $t$ be their largest prime. Write $\Pi_j,H_j$ for the product and reciprocal sum of the first $j$ primes. Write $\sigma$ for the sum of the reciprocals of a prime set or of the prime divisors of an integer. Let $P$ be the shorter side and $Q$ the longer side. Every size-61 witness satisfies

$$
D<5.77\Pi_{59},\qquad t\le1597,\qquad xq>190{,}000{,}000.
$$

Consequently every prime through **103** occurs. Indeed $x>\sqrt{190{,}000{,}000}>13{,}784$. Omitting a prime $p\le103$ would put the reciprocal mass of the union at most $H_{61}-1/103+1/13{,}784<2$. [Exact comparisons](../code/size61_tail_placements.py)

Each member has reciprocal mass above $0.928$, by the total mass bound below. For a member omitting a prescribed set, take the least eligible primes to maximize its mass at a given cardinality. A member omitting both 2 and 3 needs at least 20 primes. Omitting $2,3,7$ requires at least 35, omitting $2,5,7$ requires at least 20, and omitting $2,3,11$ requires at least 28. In particular the eighteen-prime side at $18+43$ contains 3 and at least one of 5 and 7. [Exact comparisons](../code/size61_tail_placements.py) · [Parity](size61-short-sides.md)

## Bounding the product of the 59 smaller primes

Both member products exceed $10^{61}$, so $Dxq>10^{122}$. The starting bounds are $D<15\Pi_{59}$, $t\le2381$ and $q\ge311$. [Member products](member-height.md) · [Initial bound on $D$](two-tail-height.md) · [Minimum second-largest prime](largest-prime.md)

Given $xq>C$, put $z=\max(311,t)$. For the values of $C$ used here $z^2<C$. If $z\le q\le\sqrt C$, the function $1/q+q/C$ decreases. If $q>\sqrt C$, the sum $1/x+1/q$ is at most $2/\sqrt C$. Both cases give $1/x+1/q\le1/z+z/C$. For each prime $t$ from 277 through 2381, the other 58 primes must therefore have reciprocal sum greater than

$$
2-1/z-z/C-1/t.
$$

Use the first 58 primes as their coordinatewise lower bounds and the greatest 58 primes below $t$ as their upper bounds. The reciprocal-mass product bound gives an upper bound for their product. Start with $C=\lfloor10^{122}/(15\Pi_{59})\rfloor$. The largest resulting bound for $D$ is below $6\Pi_{59}$. This proves $xq>190{,}000{,}000$. Repeating the calculation at that value gives $D<5.77\Pi_{59}$ and the last feasible $t$ is 1597. [Product bound and its proof](size61-core-interval.md#applying-the-bound-to-short-sides)

## Testing which side can contain $x$

Suppose $x$ is on $Q$. If $q$ belongs to $P$, put $a=M(P)/q$. Then $x/q=\sigma(P)a^2/D$, where $\sigma(P)=\sum_{p\in P}1/p=M(Q)/M(P)$. If $q$ belongs to $Q$, put $a=M(P)$ instead. In this case $xq=\sigma(P)a^2/D$.

Map each prime of $a$ to the prime in the same position among the first 59 primes as its position in the ordered factors of $D$, and call the product $a_0$. Every factor decreases or stays equal. Thus $\sigma(a_0)\ge\sigma(a)$ and $a/a_0\le D/\Pi_{59}$. In particular

$$
\frac{a^2}{D}\le\frac{D}{\Pi_{59}}\frac{a_0^2}{\Pi_{59}}.
$$

The mass bound $\sigma(P)+1/\sigma(P)\le H_{59}+1/311+311/190{,}000{,}000$ gives $\sigma(P)>0.928$. With opposite tails, bound $a_0$ using $|P|-1$ primes and mass greater than $0.928-1/311$. With both tails on $Q$, use $|P|$ primes and mass greater than $0.928$. In either case parity fixes whether 2 belongs to $a_0$. Multiplying the resulting bound for $a^2/D$ by $10/9$ bounds $x/q$ or $xq$ respectively. At sizes 15 through 26 and at size 28, the first bound is less than one. The second is below $190{,}000{,}000$ at all sizes 15 through 28. At size 27 the first bound gives $x/q<11$.

For $27+34$ with $x$ on the longer side and $q$ on the shorter, $xq>190{,}000{,}000$ and $x/q<11$ imply $q>4{,}000$. Thus $\sigma(D)>2-2/4000$, leaving 207,779 bases. For each, the roots of $s+1/s=\sigma(D)+2/4000$ enclose $\sigma(P)$. Subtract $1/4000$ from the lower endpoint to bound the required mass of the 26 primes of $a$ in that actual base. If $B$ is their resulting product bound and $h$ the upper endpoint, then $x/q\le hB^2/D=R$. Only 15 bases gave $R\ge1$. For each of those, $Dxq>10^{122}$ gives $q>\lfloor\sqrt{10^{122}/(DR)}\rfloor$. Repeating the same products and mass bounds at this new cutoff gave $x/q<0.742$ in all fifteen cases.

Together with the short-side exclusions, **the largest prime lies on the shorter side whenever that side has at most 28 primes**. Both $29+32$ and $30+31$ can still place it on either side under these bounds. [Shorter cases](size61-high-short-sides.md)

## Every prime through 113 is forced

Let $H_{60}$ be the reciprocal sum of the first 60 primes. If a prime $r\le167$ is absent, the 59 ordinary primes have mass at most $H_{60}-1/r$. From $xq>190{,}000{,}000$ and $x>q\ge311$, the last two primes contribute less than

$$v(q)=\frac1q+\min\left(\frac1q,\frac{q}{190{,}000{,}000}\right).$$

This upper bound decreases for $q\ge311$. Since $H_{60}-1/109+v(311)<2$, every prime through 109 occurs. For $r=113$ the same inequality at $q=347$ leaves only $q=311,313,317,331,337$. Enumerate all 59 ordinary primes below $q$, omitting 113, with mass at least $2-v(q)$. The five counts are 9, 8, 7, 3 and 2.

An independent count starts with the first 60 primes except 113. Replacing even its three largest primes, $271,277,281$, with the three smallest available primes, $283,293,307$, reduces the total ordinary mass plus $v(311)$ below 1.999622. Thus at most two primes can be replaced. Enumerating zero, one and two swaps reproduces all five counts.

For each support $U=Dq$ of the 60 smaller primes let $A=U'$. The parity test fixes $x\equiv(5-U)A\bmod8$ and requires the full union to contain $2\bmod4$ primes congruent to 1 modulo 4. This excludes 23 of the 29 supports. For the other six the square identity $U+(A\pm2U)x=(M(P)\pm M(Q))^2$ fails modulo the listed odd divisor of its slope because $(U\mid v)=-1$ as a Jacobi symbol. These certificates apply to every $x$. [Parity test](largest-prime.md) · [Slope obstruction](prime-tail-congruences.md) · [Exact enumeration and six divisibility checks](../code/size61_tail_placements.py)

| $q$ | Omitted from the first 60 primes | Inserted above 281, including $q$ | Sign in $A\pm2U$ | Divisor $v$ |
|---:|---|---|:---:|---:|
| 311 | 113, 281 | 283, 311 | $+$ | 14,867 |
| 311 | 113, 277 | 283, 311 | $-$ | 33,377 |
| 311 | 113, 277, 281 | 283, 293, 311 | $-$ | 20,219 |
| 311 | 113, 269 | 283, 311 | $+$ | 17,371,094,981 |
| 331 | 113, 281 | 283, 331 | $+$ | 5,197 |
| 331 | 113, 277 | 283, 331 | $+$ | 54,733,831 |

Thus **every size-61 witness contains every prime through 113**. At larger $q$ the same mass inequality already forces more. Since $\lfloor2/(2-H_{60}+1/167)\rfloor=25{,}267$, every prime through 167 occurs whenever $q>25{,}267$, for every split.

## Every prime through 127 is forced

It remains to test the omission of 127 after the exclusion through 113 above. The inequality $H_{60}-1/127+v(521)<2$ leaves $311\le q\le509$. At each prime $q$ in that interval enumerate the 59 ordinary primes below $q$ with 127 absent and mass at least $2-v(q)$. An independent enumeration starts with the first 60 primes except 127. Even the least costly five replacements give mass below $2-v(311)$, so zero through four replacements suffice. The two enumerations agree separately at every $q$, giving **3,690** possible sets of 60 smaller primes in total.

For each set let $U=Dq$ and $A=U'$. The existing inequalities $x>q$, $xq>190{,}000{,}000$ and $Ux>10^{122}$ give a strict lower bound for $x$. For an upper bound take the smaller of $(U-1)/2$ and $9.18\cdot10^{63}$. Deleting $x$ from its member gives the first bound because the remaining product $d\ge2$ satisfies $x=(U/d-d)/d'$. If $A<2U$, the total mass also gives $x<U/(2U-A)$. [Product bounds](member-height.md) · [Upper bound for bounded $q$](size61-core-interval.md)

| First test excluding the 60-prime set | Sets excluded |
|---|---:|
| Required residue of $x$ modulo 8 and the count modulo 4 | 2,337 |
| Empty interval for $x$ | 6 |
| Nonsquare Jacobi symbol at an odd divisor of $A+2U$ or $A-2U$ | 1,008 |
| Complete modular square roots and the second square test | 170 |
| Direct square tests for the allowed integers $x$ | 1 |
| Cubic reconstruction of the possible divisors $d$ | 168 |

The modular test uses $U+(A\pm2U)x=(M(P)\pm M(Q))^2$. Partial factors are used only when an exact divisor has Jacobi symbol $-1$. Enumerating roots requires a complete product of certified primes for the chosen positive slope. At $q=509$ one set with $A<2U$ remains after these tests. Checking its 119,094 possible integers in the required residue class modulo 8 excludes them all. The last row reconstructs every possible split in the remaining interval by the cubic congruences for $d$. A lattice elimination must supply its exact integer certificate. No square-root lift from the 170 factored slopes entered its allowed interval. The cubic test verified 358,512 lattice reductions and found zero witnesses. These tests cover every allocation of the primes between the two sides. Thus **every size-61 witness contains every prime through 127**. [Verifier, including the independent support count](../code/size61_missing_127.py) · [Cubic congruences and coverage proof](single-tail-decoding.md)

Run from the problem folder with Python and python-flint.

~~~sh
python code/size61_missing_127.py --workers 8
~~~

## How many bases can contain a proposed ordinary side?

Choose either side of any size-61 split and propose its ordinary primes, meaning its primes other than $x,q$. Let $s$ be their reciprocal sum. Let $\alpha$ be the contribution of $x,q$ on the chosen side, $\beta$ their contribution on the other side, and $S=\sigma(D)$. The identity $(s+\alpha)(S-s+\beta)=1$ gives

$$s+1/s-S=\beta+\frac{\alpha}{s(s+\alpha)}.$$

For $q>4000$, the bound $H_{59}+2/4000$ on the full mass gives $s+\alpha>0.945$. Also $\alpha+\beta<2/q$, so $s>0.945-2/4000$ and $s(s+\alpha)>8/9$. Consequently **every placement** satisfies

$$s+1/s-\frac{9}{4q}< S<s+1/s.$$

For $q>T$ retain the bases with $S>2-2/T$. Sort $\lfloor 2^{96}S\rfloor$ once. Any proposed $s$ can use only the entries in an integer interval of width $\lceil9\cdot2^{96}/(4T)\rceil$ ending at $\lfloor2^{96}(s+1/s)\rfloor$. Allow both endpoints. To obtain a uniform bound, take each actual entry in turn as the rightmost entry and count all entries within that width.

| Lower bound $T$ on $q$ | Bases in the outward search | At most this many bases per proposed ordinary side |
|---:|---:|---:|
| $4{,}000$ | 207,779 | 166,306 |
| $10^4$ | 89,485 | 43,093 |
| $10^5$ | 52,976 | 3,426 |
| $10^6$ | 50,254 | 374 |
| $10^7$ | 49,995 | 54 |
| $10^8$ | 49,963 | 12 |
| $10^9$ | 49,961 | 5 |
| $10^{10}$ | 49,961 | 3 |
| $10^{11}$ | 49,961 | 2 |
| $750{,}000{,}000{,}000$ | 49,961 | 1 |

Above the last threshold the ordinary primes of **either** side determine at most one full 59-prime base, across every size-61 split. For each mass match, require that the base contain the proposed primes, then test the two tail equations for the specified placement. [Exact verifier](../code/size61_tail_placements.py) · [Tail equations for each placement](proof-checklist.md#next-search-at-61-primes)

## Bases when both largest primes exceed one million

Whatever the split, $q>10^6$ gives $\sigma(D)>2-2/10^6$. Its largest factor is at most $\lfloor1/(2-2/10^6-H_{58})\rfloor=794$. Enumerating the 59-prime sets under these two bounds gives **50,254 bases**, of which 293 have $\sigma(D)<2$ and 49,961 have $\sigma(D)>2$. The 50,108 bases for $13+48$ use its stronger lower bound on $x$. [Thirteen-prime proof](size61-high-short-sides.md)

For a fixed base put $T=\sigma(D)+2/10^6$. The two roots of $s+1/s=T$ bound $\sigma(P)$. An integer square root gives outward rational endpoints. If both largest primes are on $Q$, the lower endpoint bounds the required mass of $a$ and the upper endpoint bounds the factor $\sigma(P)$ in $xq=\sigma(P)a^2/D$. Here the product calculation uses the actual primes of $D$. For $29+32$ this gives $xq\le18{,}862{,}664{,}752{,}860$. For $30+31$ the upper bound is $308{,}458{,}574{,}487$, contradicting $xq>10^{12}$.

### When deleting the largest prime leaves mass below two

Throughout this calculation $q>10^6$. For each of the 293 bases with $\Delta=2D-D'>0$, the full mass condition gives $q<2D/\Delta$. The largest integer allowed over all bases is 227,397,336. **At every size-61 split, $q>227{,}397{,}336$ forces the 59 smaller primes to have reciprocal sum above 2.**

Suppose also that deleting $x$ leaves $\sigma(D)+1/q<2$. Equality is impossible because a nonempty squarefree support has its full product as reduced denominator. Put $q_0$ equal to the least prime exceeding $\max(10^6,\lfloor D/\Delta\rfloor)$ and $g=\Delta q_0-D>0$. Then $q\ge q_0$ and the full mass condition gives

$$x<\frac{Dq}{\Delta q-D}\le\frac{Dq_0}{g},\qquad
\frac{x}{q}<\frac{D}{g},\qquad xq<\frac{Dq_0^2}{g}.$$

For the last bound, $q^2/(\Delta q-D)$ is decreasing until $q=2D/\Delta$. The first bound gives the uniform integer ceiling $x\le1{,}630{,}603{,}062{,}970{,}741$.

Take a shorter side of size $k$ containing $x$. With one tail there, its ordinary product $a$ satisfies $x/q=\sigma(Q)D/a^2$. With both tails there, $xq=\sigma(Q)D/a^2$. The full mass is below $2+1/q_0$. Its smaller quadratic root gives a lower bound $m$ for each member's mass. With $j=1,2$ tails on the short side its ordinary mass exceeds $m-j/q_0$, giving an upper bound $C$ on $a$ using the available factors of $D$. The respective necessary conditions are $C^2>mg$ and $(q_0 C)^2>mg$. [Exact rank bounds and base counts](../code/size61_tail_placements.py)

| Short-side size $k$ | Bases passing with one tail on the short side | Bases passing with both there |
|---|---:|---:|
| 17 through 24, each | 0 | 0 |
| 25 | 0 | 147 |
| 26 | 0 | 74 |
| 27 | 148 | 293 |
| 28 | 147 | 293 |

Thus for $17\le k\le24$, removing $x$ must still leave mass above 2. The same holds at $k=25,26$ with opposite tails. A positive table count identifies bases that still require exact partition and tail checks.

### The largest prime exceeds one million at every split

Assume $x\le10^6$. The 30 odd primes through 127 divide $D$. At each of them $D'\equiv D/p\bmod p$. Hence the sign vector of $D'$ must equal the bitwise exclusive-or of the vectors for $q,x$. For each pair of primes $311\le q<x\le10^6$ with $qx>190{,}000{,}000$, look up all ordinary bases with that vector. The exact square that any match must produce is

$$ (m-n)^2=(D'-2D)qx+D(q+x). $$

For $q\le2{,}000$, use the 18,358,233 bases from the member-gap calculation. First mark the sign vectors attained by at least one candidate pair. This leaves 241,704 bases to index. For a band starting at $l>2{,}000$, every ordinary base has mass at least $2-1/l-\min(1/l,l/190{,}000{,}000)$. This follows from $x>q$ and the lower bound for $qx$. The upper bound on the tail mass decreases with $q$ on either side of $\sqrt{190{,}000{,}000}$. Enumerate all bases meeting this mass bound among the primes through 1,597. Store every base with each sign vector so that coinciding vectors retain all cases.

| Range of $q$ | Ordinary bases before sign lookup | Ordered pairs $q<x$ | Matching choices of base and pair | Positive squares |
|---|---:|---:|---:|---:|
| 311 through 2,000 | 18,358,233 | 14,205,593 | 243,211 | 0 |
| 2,001 through 10,000 | 213,661 | 68,909,412 | 13,862 | 0 |
| 10,001 through 100,000 | 78,075 | 611,050,868 | 44,023 | 0 |
| 100,001 through 1,000,000 | 52,976 | 2,373,983,965 | 116,736 | 0 |

Thus the **3,068,149,838** tail pairs give 417,832 matches and no positive square, even allowing extra base and pair combinations before the square test. This covers all partitions at total size 61. Run `python code/size61_tail_signs.py` from the problem folder. [Exact verifier](../code/size61_tail_signs.py) · [Ordinary-base enumeration](member-height.md#separation-between-the-two-member-products-at-size-61)

### The ordinary mass exceeds two from 120 million onward

At every size-61 split, $q\ge120{,}000{,}000$ forces $\sigma(D)>2$. Of the 293 bases below two at $q>10^6$, only two allow $2D/(2D-D')>120{,}000{,}000$. Write $C=2D-D'$. Both have $Cq>D$ at the lower endpoint. Positivity of the union excess and $x>q$ give $q<2D/C$ and $x<Dq/(Cq-D)$. The latter upper bound decreases with $q$.

For each odd prime $p\mid D$, the identities require $R'=m^2+n^2\equiv(D/p)qx\bmod p$, a nonzero square since exactly one member contains $p$. Encode a nonsquare modulo $p$ by 1 and a nonzero square by 0. Over the 58 odd primes of this base, the bitwise exclusive-or of the signs for $q$ and $x$ must equal the signs of $D/p$. Enumerate the primes $q$ in the indicated interval, store the required signs for $x$, and scan every prime $x$ from $120{,}000{,}001$ to the upper bound at the common lower endpoint. This rectangle includes every ordered pair allowed by the original inequalities.

| Largest ordinary prime | Largest integer $q$ | Largest integer $x$ in rectangle | Primes $q$ | Primes $x$ | Matching sign vectors |
|---:|---:|---:|---:|---:|---:|
| 347 | 227,397,336 | 2,165,231,189 | 5,665,835 | 99,081,665 | 0 |
| 367 | 120,668,993 | 121,345,488 | 35,923 | 72,259 | 0 |

Run `python code/size61_tail_signs.py`. The prime sieve uses consecutive segments. The tests compare the packed signs against Euler's criterion individually and recover a prescribed pair of primes. [Verifier](../code/size61_tail_signs.py) · [Independent sign checks](../code/test_size61_member_gap.py)

### Excluding both large primes on the longer side of 29 against 32

Assume $q>10^6$, so $xq>10^{12}$. Write $D_0=\Pi_{59}$. In every one of the 50,254 bases, the first 32 primes are exactly the primes through 131 and $D<3D_0$. Also $0.952<\sigma(P)<1.05$ from $H_{59}+2/10^6$. Parity puts 2 on $P$. Suppose 3 is absent there. Map $P$ to the ranks it occupies in $D_0$, as above. Bound the product of its 29 mapped primes by $B$ using mass at least $0.952$, with 3 omitted and 2 fixed. Exact arithmetic gives $1.05\cdot3 B^2/D_0<10^{12}$. Hence 3 belongs to $P$.

If $P$ further contained any of $5,7,11,13,17,19$, its mapped product would be at most $2\cdot3\cdot19$ times the product of the largest 26 primes of $D_0$. Substituting this upper bound for $B$ again gives $xq<10^{12}$. Thus all six primes belong to $Q$. Let $c$ be their product. The prime-square conditions combine to give $\sigma(P)\equiv c/c'\pmod{c^2}$, since $c/c'\equiv p\pmod{p^2}$ for each $p\mid c$. [Prime-square conditions](local-witness-tests.md)

Let $J$ consist of 2, 3 and the 27 largest primes of $D$. Every possible $P$ replaces a set $H$ of these 27 primes with an equal-sized set $L$ of primes from 23 through 131. The product of $J$ is the product of its counterpart in $D_0$ times $D/D_0$, since the first 32 primes are fixed. Substituting into $xq=\sigma(P)a^2/D$ gives $(\prod H)/(\prod L)<6$. Seven swaps already violate this inequality, even with the seven smallest upper primes and seven largest middle primes. Each further swap increases the ratio.

Index $\sigma(J)-c/c'$ modulo $c^2$ across all 50,254 bases. A witness requires an entry equal to $\sigma(H)-\sigma(L)$. For each $L$, enumerate **all** equal-sized $H$ above 131 with $\prod H\le6\prod L$, allowing even primes absent from the base. For zero through six swaps the respective counts are 1, 1,259, 45,662, 220,858, 189,476, 24,381 and 145. **None of the 481,782 pairs matches any base residue.** As a control the same enumeration recovers the residue from a specified pair of swaps in a base containing a prime above 277. [Exact enumeration](../code/size61_tail_placements.py)

### Lowering the cutoff to 100,000 for both long-side cases

Set $T=100{,}000$ and suppose $x>q>T$ both belong to $Q$. Only $29+32$ and $30+31$ need checking. Exact enumeration of $\sigma(D)>2-2/T$ gives **52,976** bases. In each one, $D<3D_0$ and the first 38 factors are the primes through 163. The inequalities $\sigma(P)+1/\sigma(P)<H_{59}+2/T$ give $0.952<\sigma(P)<1.05$.

Fix the exact set $F$ of primes through 31 belonging to $P$. Its parity assignment is forced at 2. Let $z=|P|-|F|$ and let $J_D$ consist of $F$ and the $z$ largest primes of $D$. First apply the reciprocal-mass product bound to the baseline $D_0$, requiring mass at least $0.952-\sigma(F)$ from $z$ primes above 31. If $B$ bounds the resulting whole product, the rank comparison gives $xq<3(1.05)B^2/D_0$. Discard an assignment if this is at most $T^2$. One additional assignment at size 30 is excluded by repeating the bound on each actual base with the two endpoints obtained from $\sigma(D)+2/T$. [Product bound](size61-core-interval.md#applying-the-bound-to-short-sides)

In the remaining assignments, $59-z\le38$. Thus $M(J_D)=M(J_{D_0})D/D_0$. Write $P=(J_D\setminus H)\cup L$, where $H$ contains upper primes and $L$ the same number of primes above 31 in the first $59-z$ positions. From $xq=\sigma(P)M(P)^2/D>T^2$ we obtain

$$
\frac{M(H)}{M(L)}< C,\qquad
C=1+\left\lfloor\sqrt{\frac{3(1.05)M(J_{D_0})^2}{D_0T^2}}\right\rfloor.
$$

Every prime through 31 outside $F$ is on $Q$. A middle prime $p$ also lies on $Q$ if $Cp$ is smaller than the least upper prime of $D_0$. Including $p$ in $L$ would already violate the product ratio because every other swap increases it. Take $c$ to be the product of these forced primes on $Q$. Index the possible residues $\sigma(J_D)-c/c'$ modulo $c^2$. For every $L$, enumerate every equal-sized $H$ satisfying $M(H)\le C M(L)$ and look up $\sigma(H)-\sigma(L)$. For each match retain only bases actually containing $H$, reconstruct $P$ and check its unique possible partner.

| Split | Small-prime assignments passing the first bound | Excluded by the per-base bound | Replacement pairs tested | Compatible matches | Squarefree forced partners | Both identities hold |
|---|---:|---:|---:|---:|---:|---:|
| $29+32$ | 32 | 0 | 2,805,124,445 | 0 | 0 | 0 |
| $30+31$ | 37 | 1 | 409,439,809 | 2 | 2 | 0 |

The two forced partners had 13 and 11 primes, respectively. Both passed $A(P)=M(Q)$ and failed $A(Q)=M(P)$. There is also a small check on their support. Both proposed sets $P$ omit 37, but their $A(P)$ values are 14 and 32 modulo 37, so their partners also omit this required prime. The verifier prints both full pairs and the four integers for each. Consequently **every size-61 witness with second-largest prime above 100,000 has at least one of its two largest primes on the shorter side**. [Exact verifier](../code/size61_long_side.py) · [Partner checker](../code/check_witness.py)

An independent enumeration starts from the first 59 primes and counts replacements with outward-rounded costs. Its upper counts at the three cutoffs are 207,779, 52,976 and 50,254, exactly the numbers of distinct bases from the rational enumeration. Run the verifiers from the problem folder. [Native enumeration and build command](size61-core-interval.md#coverage-and-reproduction)

~~~sh
python code/size61_tail_placements.py
python code/size61_long_side.py
./size61 --count-tail-bases 4000
./size61 --count-tail-bases 100000
./size61 --count-tail-bases 1000000
~~~

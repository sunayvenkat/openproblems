# Seven- and eight-prime members at total size 61

A size-61 witness cannot split **eight against 53**. For **seven against 54**, the seven-prime side must contain **both 2 and 3** and its second-largest prime is at most **1,600**. The eight-prime argument also excludes an odd eight-prime member against 54 primes. Combined with Bonfioli’s exclusion through total size 60, an odd eight-prime member requires at least 55 partner primes. [Bonfioli, “Level 60 is empty”](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)

Write $H_j$ for the sum of the first $j$ prime reciprocals. At totals 61 and 62, $H_{N+1}-1/2<2$, so every witness contains 2. The product of its odd side has even cofactor sum, so that side has even cardinality. This forces the eight-prime side to be odd at total 61. At total 62 the orientation in which the eight-prime side contains 2 remains possible under these tests.

## An odd side of size eight

Let $x$ be its last prime, $s$ its reciprocal sum, and $h=N-8$ the partner size. The product of the first $h$ primes exceeds $8(10^8)^7$, and the partner product equals the eight-term cofactor sum, at most $8x^7$. Consequently $x>10^8$. Removing $x$ gives $s+1/s\le H_{N-1}+10^{-8}$. For both rows in the table the right side is strictly below $B+1/B$ with $B<1$, so $s>B$.

Write $d$ for the product of the seven smaller odd primes and $u=d'$. Their reciprocal sum exceeds $B-10^{-8}$. The six smallest odd primes maximize the mass of their first six entries. Subtracting those six reciprocals gives the upper bound on the seventh prime below. Enumerating the increasing seven-prime sets that reach the required mass gives 10 and 67 cases respectively.

| Total $N$ | $B$ | Seventh prime at most | Cores | Forced divisor excludes | Partner mass excludes | Partner equation excludes |
|---:|---:|---:|---:|---:|---:|---:|
| 61 | 0.926 | 43 | 10 | 4 | 2 | 4 |
| 62 | 0.9074 | 219 | 67 | 23 | 8 | 36 |

A prime $p$ among the first $N$ is forced into the union if $H_{N+1}-1/p\le2$, since a witness has total mass strictly above 2. The partner product $e=d+ux$ is coprime to $du$. A forced prime dividing $u$ therefore excludes a core. For every other core let $E_h$ be the product of the first $h$ primes coprime to $du$ and $S_j$ the reciprocal sum of the first $j$ such primes. Then
$$
S_h\ge e'/e=(d/u)(1-d/e)\ge L=(d/u)(1-d/E_h).
$$
When the upper mass passes, $L>S_{h-2}$ for every remaining core. The second-largest partner prime is bounded by $\lfloor2/(L-S_{h-2})\rfloor$. The partner recursion enumerates these primes and determines the final prime from a linear equation, with no prespecified bound on it. At total 61 the product congruence discards four branches before a terminal division is needed. At total 62 it discards 45,785 branches and all 224,583 terminal divisions fail. [Recursion and product bound](size61-progressions.md#exhaustion-of-the-other-28)

## Seven against 54 with two large primes on the seven-prime side

Write $y<x$ for the last two primes on this side. The product of the first 54 primes exceeds $7(10^9)^6$, giving $x>10^9$. If $y>1600$, delete $x,y$ and write $D$ for the product of the remaining 59 primes. Its reciprocal sum is greater than $T=2-1/1600-10^{-9}$. The largest prime factor of $D$ is at most $\lfloor1/(T-H_{58})\rfloor=1574$. Taking the smallest available primes at every prefix bounds the remaining mass from above and gives exactly **292,066** possible bases at the nonstrict threshold.

Write $D=ab$, with $a$ the five-prime product on the seven-prime side containing 2, and $b$ the 54-prime partner. Removing $x$ from the union bounds $s+1/s$ by $H_{60}+10^{-9}$, where $s$ is the full seven-prime reciprocal sum. Comparing at 0.926 and 1.08 gives
$$
0.926-1/1600-10^{-9}<a'/a<1.08.
$$
Write $a=crt$, where $c=2pq$ collects its three smallest primes. Maximizing the two remaining reciprocals with the next two primes leaves ten possibilities for $(p,q)$. They are $(3,q)$ with $q=5,7,11,13,17,19,23,29$ and $(5,q)$ with $q=7,11$.

For each prime $w\mid c$, the opposite reciprocal sum $b'/b$ must be $w\bmod w^2$. Also $c/c'\equiv w\bmod w^2$. Combining the three conditions gives $b'/b\equiv c/c'\bmod c^2$. Enumerate $r<t$ once per $c$, keeping $a'/a$ in the interval above. Index those pairs by $1/r+1/t\bmod c^2$. For a base divisible by $c$, look up only pairs with
$$
1/r+1/t\equiv \sigma(D/c)-c/c'\pmod{c^2},
$$
then check $a\mid D$. This is equivalent to the three local tests on all admissible splits. [Local congruences from the exact identities](local-witness-tests.md)

Finally the two identities give $xy=b'/a$ and $x+y=(b-a'xy)/a$. Both must be positive integers, and $(x+y)^2-4xy$ must be a square.

| Stage | Count |
|---|---:|
| Bases meeting the mass bound | 292,066 |
| Base and five-prime splits passing the three local tests | 1,545,850 |
| Integral $xy$ | 224 |
| Also positive integral $x+y$ | 1 |
| Square discriminant | 0 |

The sole integral pair of coefficients comes from $a=50,694=2\cdot3\cdot7\cdot17\cdot71$. It gives $x+y\equiv7\bmod8$ and $xy\equiv5\bmod8$. The two primes would both be odd, and the discriminant is 5 modulo 8. Either check eliminates the candidate and finishes the case $y>1600$.

## The seven-prime side must also contain 3

It remains to consider $y\le1600$. Suppose the seven-prime member omits 3. If it also omits 5, its six smaller primes have reciprocal sum at most that of $\{2,7,11,13,17,19\}$, below $0.926-10^{-9}$. Thus 5 is required. Write $d=10a$ for the six-prime core, where $a$ has four prime factors between 7 and 1,600. The bound $d'/d>0.926-10^{-9}$ leaves 42,187 cores.

As above, write $u=d'$, take $S_j$ over primes coprime to $du$, and take $L=(d/u)(1-d/E_{54})$. A prime outside the core through 73 is forced into the partner. If any such prime divides $u$, this excludes the core. For the remaining cases use $S_{54}\ge L$. Let $w$ be the second-largest partner prime. Removing the two largest partner primes leaves 52 partner primes, so $L\le S_{52}+2/w$. Those 52 primes and the six core primes are also 58 distinct primes, giving $L+u/d\le H_{58}+2/w$. The larger of the two lower bounds on $2/w$ is positive in every case sent to the partner recursion.

| Exclusion | Six-prime cores |
|---|---:|
| Forced divisor | 24,249 |
| Partner mass | 13,367 |
| Exact partner equation | 4,571 |

Over the last 4,571 cores the product congruence discarded 5,974,444 branches and 29,520,363 terminal divisions gave no integer completion. The case containing $\{2,3\}$ with $y\le1600$ is now also excluded. [Completion of seven against 54](size61-seven.md)

Run the certificates from the problem folder with Python 3.8 or later.

~~~sh
python code/size61_short_sides.py
~~~

The calculation uses exact integers and fractions. An integer completion at a terminal division or a square discriminant stops the verifier and reports the corresponding candidate. An independent regression selects cores in decreasing order and checks the two ranges where the last partner prime is at most 10,000 or above 10,000. It covers the odd eight-prime members and the 42,187 seven-prime cores omitting 3. [Enumeration and count checks](../code/size61_short_sides.py) · [Independent regression](../code/test_size61_progressions.py)

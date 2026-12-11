# Recovering a bounded core at total size 61

Let $x$ be the largest prime, $q$ the second-largest and $D$ the product of the 59 smaller primes. Write the two members as $dx$ and $e$, so $U=de=Dq$. The checker below searches for a witness at every side size satisfying its stated bound on $d$. It allows $q$ on either side. Put $A=U'$, $S=A/U$, $s=d'/d$ and $t=\max(s,1/s)$. Write $\Pi_j$ for the product of the first $j$ primes and $H_j$ for their reciprocal sum.

The later calculation with the same verifier raises the lower bound to $d>2^{93}$ through $q=509$ and $d>2^{92}$ for $510\le q\le1000$. [Support counts and exact reconstruction](size61-fifteen-sixteen.md#reproduction)

## An interval for every possible core

Suppose $311\le q\le10^6$ and $d\le B$, where $B$ is one of $2^{88},2^{91},2^{94}$. We have $\Pi_{60}>B^4$ and $x>(9/10)U/B^2>10^{40}$ by the ratio of the two members. Removing $x$ gives $s>0.9$ and puts the largest prime of $D$ below 1,588. The identities $e=d+d'x$ and $e'=dx$ give

$$
s(S-s)=1-d^2/U,\qquad S-2=((s-1)^2-d^2/U)/s .
$$

Since $s$ has reduced denominator $d>1$, $|s-1|\ge1/d$ and $S>2$. Thus the existing enumeration of all 59-prime bases with $\sigma(D)+1/q>2$ covers every such core. Its interval counts have a separate verifier. [Rank and ratio bounds](size61-nine.md) · [Independent domain count](size61-nine.md#remaining-branches)

The reduced denominator of $t$ is at most $B$. Set $v=t-1$ and $W=2^{224}$. For a search whose least allowed $q$ is $l$, compute

$$
H=\sum_{p\mid U}\lfloor W/p\rfloor-2W,\qquad
L=60+\left\lceil\frac{10WB^2}{9\Pi_{59}l}\right\rceil .
$$

Then $H\le Wv^2/(1+v)<H+L$. Indeed $v^2/(1+v)=S-2+d^2/(sU)$. Values with $H\le0$ go to the exact reconstruction. For $0<H<W$, let $J=\lfloor\sqrt{H(H+4W)}\rfloor$, $Z=H+J$, and denote bit length by $\ell$. The positive root formula and its decreasing derivative give

$$
Z\le2Wv<Z+E,\qquad
E=2^{\ell(L)+3+\max(0,225-\ell(J))}.
$$

In fact the change in the unrounded expression is at most $L(1+(H+2W)/J)$, and flooring $J$ costs less than one. Any exceptional interval is passed on.

To exclude an interval, choose an integer $c>0$ and compute the exact distance $r$ from $cZ$ to the nearest multiple $n(2W)$. If $cE<r<W/B$, a candidate $v=a/b$ with $b\le B$ would satisfy $|ca-bn|\le b(r+cE)/(2W)<1$. It would therefore equal $n/c$, which lies outside the interval because $r>cE$. The program proposes $c$ by running short Euclidean steps on the leading bits and recomputes the residual modulo $2W$ using GMP. Rounding a proposed quotient can only leave more work for the exact check. Planted rational targets with denominators up to the chosen cap exercise the exclusion at both ends of the allowed mass error. [Native interval test](../code/size61_core_interval.hpp) · [GMP integer square root](https://gmplib.org/manual/Low_002dlevel-Functions)

The independent Python calculation uses the exact $U,A$. Write $G=A^2-4U^2$ and $w=(2A+\lfloor2\sqrt G\rfloor)/(4U)$. The larger root of $z^2-Sz+1$ lies between $w$ and $w+1/(4U)$. Evaluating that polynomial at $t$ gives at most $d^2/(Us^2)$ when $s<1$, and exactly $d^2/U$ otherwise. The distance from $t$ to the larger root is less than $2B^2/\sqrt G$, since the two roots are $\sqrt G/U$ apart. When $8B^4<\lfloor\sqrt G\rfloor$, the nearest fraction to $w$ of denominator at most $B$ is the only possible $t$. Otherwise the verifier visits every such fraction from $w$ through $w+1/(4U)+2B^2/\lfloor\sqrt G\rfloor$ by taking consecutive Farey fractions. For each $t=u/v$ it tests both orientations of

$$
U(u^2+v^2)-Auv=d^4,\qquad d\in\{u,v\},\qquad d\mid U.
$$

A surviving split gives $x=(e-d)/d'$. The original checker verifies primality, distinctness, both integer identities and the exact product of reciprocal sums. [Exact reconstruction](../code/size61_nine_opposite.py) · [Witness checker](../code/check_witness.py)

## Coverage and reproduction

| Second-largest prime | Supports | Exact checks at $B=2^{88}$ | Larger cap | Exact checks at larger cap |
|---|---:|---:|---:|---:|
| 311–389 | 36,522,996 | 2,704 | | |
| 390–1,000 | 310,951,839 | 23,330 | | |
| 1,001–10,000 | 139,517,467 | 10,283 | $2^{91}$ | 69,396 |
| 10,001–100,000 | 452,581,869 | 33,153 | $2^{91}$ | 59,235 |
| 100,001–1,000,000 | 3,469,740,919 | 257,825 | $2^{94}$ | 92,986,137 |

The $2^{88}$ calculation covered 4,409,315,090 supports and found zero witnesses among its 327,295 residuals. At the largest cap in each row the exact checker tested $2{,}704+23{,}330+69{,}396+59{,}235+92{,}986{,}137=93{,}140{,}802$ residuals and found zero witnesses. A single process and a separate ten-process run agreed on all 92,986,137 residuals in the highest interval. Direct enumeration of all 16,003 supports at $q=311$ and 57,289 at $q=313$ independently gave zero.

Thus $d>2^{88}$ through $q=1{,}000$, $d>2^{91}$ for $1{,}000<q\le100{,}000$, and $d>2^{94}$ for $100{,}000<q\le10^6$, at every side size. The member ratio gives $x<(10/9)Dq/d^2$. Substituting $D<5.77\Pi_{59}$, the upper endpoint of each interval and its lower bound for $d$ gives **$x<9.18\cdot10^{63}$** throughout $q\le10^6$. [Bound on the 59-prime product](size61-tail-placements.md)

Build with a 64-bit GMP development library. Run each interval with its displayed endpoints. Pass the same exponent to both programs and check that their residual counts agree. The optional Python argument `--workers 10` divides a large residual file into disjoint ranges of whole rows.

~~~sh
c++ -O3 -std=c++17 -pthread -DERDOS307_GMP code/size61_nine_same.cpp -lgmp -o size61
./size61 --screen-large-core 1001 10000 residuals.txt 91
python code/size61_nine_opposite.py --large-core 91 --screen residuals.txt
python code/size61_nine_opposite.py --large-core 88 --low 311 --high 313
python code/size61_core_bound.py
~~~

## Applying the bound to short sides

Suppose the short side has $k=11,12,13$ or $14$ primes and $q\le10^6$. Its largest prime exceeds $10^6$ because $\Pi_{61-k}>k(10^6)^{k-1}$. It is therefore $x$. The 59 primes other than $x,q$ are each below 1,600 by the reciprocal-mass bound after deleting $x$. The member ratio now gives $x>(9/10)\Pi_{61-k}/(10^6\,1600^{k-2})>10^9$. Put $\eta=10^{-9}$.

In an interval $l\le q\le h$, the $j$-th largest prime of $D$ satisfies both $t_j\le(j+1)/(2-H_{59-j}-\eta)$ and, when its denominator is positive, $t_j\le j/(2-H_{59-j}-\eta-1/l)$. This follows by retaining the $j$ largest primes of $D$ in the mass inequality and bounding $1/q$ by $1/t_j$ or $1/l$. Together with $q\le h$ this bounds each individual prime in $d$. For their lower endpoints use the first $k-1$ primes for odd $k$, and the first $k-1$ odd primes for even $k$, since the side of odd cardinality contains 2. From $\sigma(P)+1/\sigma(P)\le H_{59}+1/l+\eta$, the smaller root supplies a lower bound for $\sigma(P)$, and subtracting $\eta$ gives one for $\sigma(d)$.

The product bound uses the whole reciprocal sum. Start with each prime at its upper endpoint. Add the required reciprocal mass to the smallest prime first, stopping at its permitted maximum reciprocal and proceeding in order. This bounds the product from above. To see this, take a feasible decreasing vector of reciprocals and lower its sum to the required level, respecting the lower endpoints. Moving mass from a later coordinate to an earlier one decreases their product. Filling the first coordinate with available room from the last coordinate with available mass respects decreasing order. Continuing attains the stated vector. The reciprocal of its product bounds $d$. If the starting vector already reaches the required mass, its prime product is the bound. [Exact endpoint and product calculations](../code/size61_core_bound.py)

| Second-largest prime $q$ | Greatest upper bound for $d$ over $11\le k\le14$, rounded down | Every witness requires |
|---|---:|---:|
| 311–1,000 | 115,504,841,564,558,402,475,674,919 | $d>2^{88}$ |
| 1,001–10,000 | 635,737,448,559,419,993,991,793,366 | $d>2^{91}$ |
| 10,001–100,000 | 1,836,524,177,298,587,971,020,179,867 | $d>2^{91}$ |
| 100,001–1,000,000 | 16,091,645,792,707,570,531,166,686,450 | $d>2^{94}$ |

Every upper bound is attained by the estimate for $k=13$ and is smaller than the cap checked in its row. This excludes all four splits $11+50$, $12+49$, $13+48$ and $14+47$ when $q\le10^6$. Combined with the earlier short-side exclusions, a size-61 witness in that interval requires at least **fifteen primes on each side**. [Cases through ten primes](size61-ten.md) · [Results above one million](size61-high-short-sides.md)

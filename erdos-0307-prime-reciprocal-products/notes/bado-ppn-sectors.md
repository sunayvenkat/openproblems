# Two primary pseudoperfect cores

In the sector $d=2\,214\,502\,422=2\cdot3\cdot11\cdot23\cdot31\cdot47059$, the partner $e$ needs at least **74 prime factors**. A witness with this core therefore needs at least **81 primes in total**. At $d=42=2\cdot3\cdot7$, the partner needs at least **68 primes**, giving **72 in total**. Both exclusions allow the largest primes to grow without limit.

Bado gives the terminal-prime equation and derives a bound of 64 at $d=42$. Bonfioli’s later manuscript excludes 64 partner primes there and 70 at $d=2\,214\,502\,422$. Its table lists the cases with 66 and 72 partner primes respectively as the next steps in those sectors. [Bado, *Primary-Pseudoperfect Sectors*, Theorems 1.1 and 6.1](https://www.researchgate.net/publication/413850184_Primary-Pseudoperfect_Sectors_in_Two-Cycles_of_the_Arithmetic_Derivative) · [Bonfioli’s sector table](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex#L1561)

## Reducing to two possible cardinalities

For either core, $u=d'=d-1$, $e=d+ux$ and $e'=dx$. The possible largest prime $x$ exceeds every prime in $d$. All primes of $e$ are coprime to $du$. Since $e$ is odd and $e'$ is even, the number of primes in $e$ is even.

Let $S_j$ and $E_j$ be the reciprocal sum and product of the first $j$ eligible primes. For $k=\omega(e)$,

$$
S_k\ge e'/e=(d/u)(1-d/e)\ge L_k=(d/u)(1-d/E_k).
$$

Write $h=64$ at $d=42$ and $h=72$ at the larger core. With $p$ the largest core prime, the inequality $S_{20}<dp/(d+up)$ forces $k\ge21$. Thus $e\ge E_{21}$. In both cases the exact inequality $S_{h-3}<(d/u)(1-d/E_{21})$ gives $k>h-3$. The only cardinalities left to exclude through $h$ are $h-2$ and $h$.

For $k=h-2$, removing the largest eligible prime $r$ gives $L_k\le S_{h-3}+1/r$. This bounds $r$ by 408 and 651 respectively. Selecting the subsets that reach $L_k$ gives 157 and 13,375 products. None satisfies $ue'=d(e-d)$.

## Two unrestricted final primes

For $k=h$, removing the three largest partner primes bounds the third-largest one by $G=\lfloor3/(L_h-S_{h-3})\rfloor$. Write $r$ for the largest and $y$ for the second largest. To cover all $r$, choose the split point $B$ in the table.

| $d$ | $h$ | $G$ | $B$ | Prefix congruences excluding the finite range | Prefixes in the upper range | Largest upper bound on $r$ in that range |
|---:|---:|---:|---:|---:|---:|---:|
| 42 | 64 | 1,225 | $10^{12}$ | 240 | 1,398,934 | 976,379,265,616 |
| 2,214,502,422 | 72 | 1,955 | $10^{18}$ | 554 | 53,741,757 | 51,835,779,296,980,027 |

For a selected prefix with product $f$, let $K=df-uf'$ and $T=uf$. The remaining product $v=e/f$ must satisfy $Kv-Tv'=d^2$. Thus $K>0$, and appending a prime $p$ replaces $(K,T)$ by $(pK-T,pT)$. Also $\gcd(K,T)=1$, since $f$ is squarefree and coprime to $du$.

- If $r\le B$ and $j\ge2$ primes remain, their product is at most $B^2G^{j-2}$. It must also be $d^2K^{-1}\bmod T$. The least residue exceeds the product bound on every branch left by the reciprocal-sum test, before reaching the final two primes.
- If $r>B$, its reciprocal is less than $1/B$. Enumerate the $h-2$ smallest partner primes through $G$. Discard a prefix when choosing the smallest eligible primes for every remaining slot except $r$, and allowing $1/B$ for $r$, still falls short of $L_h$. At a terminal prefix $e=fyr$ and $(Ky-T)r=Ty+d^2$. If $p$ is the next eligible prime, put $y_0=\max(p,\lfloor T/K\rfloor+1)$. The quotient $(Ty+d^2)/(Ky-T)$ decreases for $y>T/K$. Thus $r\le\lfloor(Ty_0+d^2)/(Ky_0-T)\rfloor$. Every bound in this range is smaller than $B$.

The enumeration rounds each available reciprocal upward in units of $2^{-96}$ and rounds the required sum downward. This allows extra prefixes. The terminal bounds and congruences use exact integers.

## Independent check

A second verifier uses an Eratosthenes sieve, a binary include-or-skip search and different split points $B=2^{44},2^{61}$. For the finite range it stops at prefix lengths 48 and 54. Modulo $f$, the remaining product must be $-d^2(uf')^{-1}$. All 1,136 and 3,406 surviving prefixes have a least residue above the maximum product of the remaining primes.

In the other range the verifier uses only a necessary interval for the reciprocal sum of the first $h-1$ primes. If $r>B$, that sum is strictly below $d/u$ and at least $(d/u)(1-d/3^h)-1/B$. After fixing the first $h-2$ primes, the smallest possible positive deficit after appending $y$ is at least $K/T-1/y_0$. On every candidate prefix even this deficit exceeds $d^2/(u3^h)+1/B$.

Run from the problem folder with Python 3.8 or later.

~~~
python code/bado_ppn_sectors.py
python -m unittest discover -s code -p test_bado_ppn_sectors.py -v
~~~

[Enumeration](../code/bado_ppn_sectors.py) · [Independent verifier](../code/test_bado_ppn_sectors.py)

## The 66-prime case at 42

There is no 66-prime partner for $d=42$. Write $p_1<\cdots<p_{66}$ for its hypothetical prime divisors. We first prove the necessary bounds

$$
p_{62}\le2042,\qquad p_{63}\le2\,598\,770,\qquad p_{64}\le3\cdot10^{12},
\qquad 10^{20}<p_{65}<10^{30}.
$$

An exact product congruence excludes the middle interval for $p_{65}$. Run `python code/bado_42_66.py` to reproduce all four ranges. [Exact enumeration](../code/bado_42_66.py)

| Range for $y=p_{65}$ and $r=p_{66}$ | Prefixes excluded by a congruence or rational approximation | Terminal choices of $p_{63}$ checked | Two-prime tails reaching the product test |
|---|---:|---:|---:|
| $r\le10^{12}$ | 120,386 | 0 | 0 |
| $r>10^{12}$, $y\le10^{20}$ | 6,762,641 | 0 | 0 |
| $10^{20}<y\le10^{30}$ | 14,200,577 | 105,525,773 | 156 |
| $y>10^{30}$ | 11,134,816 | 104,861,606 | 0 |

**Bounds on the first 64 primes.** Write $a=42/41$ and $L=L_{66}$. Removing the five largest gives $p_{62}\le\lfloor5/(L-S_{61})\rfloor=2042$. Every proper subset of a solution has reciprocal sum strictly less than $a$. Among 62 eligible primes, to come within $10^{-5}$ below $a$ the largest can be at most $\lfloor1/(a-10^{-5}-S_{61})\rfloor=410$. Of 165 sets reaching that threshold, eight are below $a$. The smallest positive deficit is between $1.53918\cdot10^{-6}$ and $1.53920\cdot10^{-6}$. Denote its exact rational value by $h$. Then $p_{63}\le\lfloor4/(h-(a-L))\rfloor$.

For 63 primes to come within $10^{-12}$ below $a$, their second-largest must be at most $\lfloor2/(a-10^{-12}-S_{61})\rfloor=817$. Select the first 62 by their maximum attainable mass. For each selected product $f$, use $K=42f-41f'$, $T=41f$. Any last prime $z$ must exceed $T/K$. If $z_0$ is the larger of the next eligible prime and $\lfloor T/K\rfloor+1$, every such set has deficit at least $(Kz_0-T)/(Tz_0)$. This exceeds $10^{-12}$ on every retained prefix. Hence $p_{64}\le\lfloor3/(10^{-12}-(a-L))\rfloor$.

**Bounding an unrestricted last prime.** Suppose the remaining partner product is $gr$ with $r$ prime and $g\le V$. The exact equation is

$$
\frac KT-\frac{g'}g=\frac{1+42^2/(Tg)}r .
$$

Take a closest rational $s/b$ to $K/T$ among denominators at most $V$. With $T>V$, coprimality gives $\delta=|Kb-Ts|>0$. Since $g'/g$ is one of the allowed fractions, its error is at least $\delta/(Tb)$. Consequently $r\le\lfloor(T+42^2)b/\delta\rfloor$. This argument works on either side of the closest rational. The implementation uses the standard library's exact `Fraction.limit_denominator`.

**Excluding the two ranges for the second-largest prime.**

- If $p_{66}\le10^{12}$, at most four unknown primes can exceed 2042. The product bound $10^{48}\cdot2042^{j-4}$ for $j\ge4$ remaining primes conflicts with the required residue $42^2K^{-1}\bmod T$ on every eligible branch.
- Suppose $p_{66}>10^{12}$ and $p_{65}\le10^{20}$. The first 65 primes have reciprocal sum at least $L-10^{-12}$. Use the preceding bounds on $p_{65},p_{64},p_{63},p_{62}$ to bound the remaining product $g$ of these primes. At a prefix, one may further bound its $j$-th largest remaining prime by removing it and the $j-1$ larger ones, as in the [size-61 progression proof](size61-progressions.md#exhaustion-of-the-other-28). Apply the closest-rational estimate to get a bound on $p_{66}$. Either this bound is at most $10^{12}$ or the least cofactor residue exceeds the resulting bound on $g p_{66}$. Every retained branch is excluded.
- Suppose $y=p_{65}>Y=10^{30}$ and $r=p_{66}>y$. Now $g$ denotes the remaining part of the first 64 primes. Its sum must satisfy $0<K/T-g'/g=1/y+1/r+42^2/(Tgyr)<3/Y$. The same closest-rational estimate excludes a prefix whenever $\delta Y>3Tb$. If two primes $w<z$ remain in $g$, the inequalities force $T/K<w\le2TY/(KY-3T)$ as well as $w\le2\,598\,770$. After selecting $w$, put $k=Kw-T$, $t=Tw$ and $z_0=\max(w+1,\lfloor t/k\rfloor+1)$. The entire tail is impossible if $z_0>3\cdot10^{12}$ or $Y(kz_0-t)>3tz_0$. All terminal choices meet one of these tests. The endpoint $10^{30}$ itself is composite.

**The middle interval.** Put $Y=10^{20}$ and suppose $Y<y=p_{65}\le10^{30}$, $r=p_{66}>y$. As in the upper range, the first 64 primes must have total reciprocal mass at least $L-2/Y$. If their remaining product at a prefix is $g\le V$, a closest approximation $s/b$ with denominator at most $V$ gives $y\le(2T+42^2)b/\delta$, since $K/T-g'/g\le(2+42^2/T)/y$. These bounds give $gy\le V\min(10^{30},(2T+42^2)b/\delta)$. Applying the unrestricted last-prime estimate to $gy$ excludes the prefix if it forces $r\le Y$ or bounds $gyr$ below its least residue modulo $T$.

At a retained 62-prime prefix, take $w=p_{63}$ in the interval established above with this $Y$. After appending $w$, let $k=Kw-T$, $t=Tw$. For $z=p_{64}$ we must have $0<k/t-1/z<3/Y$. This gives $z\ge\max(w+1,\lfloor t/k\rfloor+1)$ and, when $kY>3t$, the upper bound $z\le\lfloor tY/(kY-3t)\rfloor$, in addition to $z\le3\cdot10^{12}$. The enumeration allows every integer $z$ here. It discards $\gcd(kz-t,tz)>1$, which is impossible for an eligible prime.

After appending $z$, use $K,T$ for the updated coefficients. The last two primes satisfy

$$
(Ky-T)r=Ty+42^2,\qquad Ky^2\le2Ty+42^2,\qquad yr\equiv42^2K^{-1}\pmod T.
$$

Set $y_0=\max(z+1,Y+1,\lfloor T/K\rfloor+1)$. The product $y(Ty+42^2)/(Ky-T)$ decreases on the interval $y>T/K$, $Ky^2\le2Ty+42^2$, since its derivative has the sign of $Ky^2-2Ty-42^2$. Thus $yr$ is at most $\lfloor y_0(Ty_0+42^2)/(Ky_0-T)\rfloor$. On every one of the 156 two-prime tails, the least positive residue for $yr$ exceeds this upper bound. Therefore $\omega(e)\ge68$ by parity, and $1+\omega(42)+\omega(e)\ge72$.

In all four ranges, the scaled reciprocal sums round outward. Skipping a closest-rational or rank test at an early prefix leaves that prefix in the enumeration. Four positive controls with the primality condition on $x=e'/d$ relaxed to $x=1$ pass the cofactor congruence and largest-prime bound on every applicable prefix. The two-prime product and sum tests recover the actual final pair in each control. [Positive controls](../code/test_bado_ppn_sectors.py)

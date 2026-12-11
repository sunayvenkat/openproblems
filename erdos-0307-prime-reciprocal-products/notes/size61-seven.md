# Completing seven against 54 at size 61

**There is no size-61 witness with seven primes on one side.** An earlier certificate shows that such a side must contain both 2 and 3, that its largest prime $x$ exceeds $10^9$, and that its sixth prime is at most 1,600. The calculation below covers all remaining cores, including every possible value of $x$ and of the largest partner prime. With the eight-against-53 exclusion, a size-61 witness must now have **at least nine primes on each side**. [Earlier seven- and eight-prime exclusions](size61-short-sides.md)

## Enumerating the six smaller primes

Write $H_j$ for the sum of the first $j$ prime reciprocals, $d$ for the product of the six smaller primes, $u=d'$, and $e$ for the 54-prime partner product. The identities imply
$$
e=d+ux,\qquad e'=dx,\qquad
\sigma(e)=\frac{e'}e=\frac d u\left(1-\frac d e\right).
$$
For the seven-prime reciprocal sum $s=u/d+1/x$ one has $s+1/s\le H_{60}+10^{-9}$. Exact comparison at $0.926$ and $1.08$ gives $0.926<s<1.08$. Thus
$$
0.926-10^{-9}<u/d<1.08 .
$$
Besides 2 and 3, write the four primes in the core as $p<q<r<y\le1600$. If $p\ge41$ their reciprocals are bounded by those of $41,43,47,53$, which would miss the lower bound. For fixed $p,q,r$ the interval on $u/d$ bounds $1/y$ directly. Taking both ends closed gives 7,926,969 cores.

After removing $x$, a prime $w$ among the first 60 is forced into the union whenever $H_{61}-1/w+10^{-9}\le2$. This forces every prime through 103. The partner is coprime to $du$, since $\gcd(d,u)=1$ and $e\equiv d\bmod u$. A forced prime dividing $u$ excludes a core. For the others, use the 54 smallest primes coprime to $du$ to bound the partner mass. The implementation rounds each reciprocal up in units of $2^{-55}$ and takes the threshold $\lfloor2^{55}d/u\rfloor-1$. This rounds outward because $e$ exceeds $2^{55}d^2/u$, as follows by comparing the first 54 primes' product with $2^{55}(6\cdot1600^4)^2$. Exactly 882,838 cores reach the partner search.

| Third prime $p$ | Cores in the closed mass interval | Cores searched | Terminal divisions |
|---:|---:|---:|---:|
| 5 | 2,337,776 | 195,555 | 530 |
| 7 | 2,474,542 | 513,670 | 7,502,460 |
| 11 | 2,450,968 | 109,127 | 2,016,127 |
| 13 | 473,081 | 47,181 | 840,934 |
| 17 | 133,330 | 12,157 | 114,751 |
| 19 | 50,861 | 4,231 | 9,789 |
| 23 | 5,790 | 794 | 103 |
| 29 | 568 | 107 | 0 |
| 31 | 51 | 14 | 0 |
| 37 | 2 | 2 | 0 |
| **Total** | **7,926,969** | **882,838** | **10,484,694** |

## Covering the largest partner prime

Let $z_j$ be the $j$-th largest partner prime. Removing $x$ and the $j$ largest partner primes gives
$$
2<H_{60-j}+j/z_j+10^{-9}.
$$
For $2\le j\le54$ the number $2-H_{60-j}-10^{-9}$ is positive. Thus each $z_j$ has an explicit integer upper bound $V_j=\lfloor j/(2-H_{60-j}-10^{-9})\rfloor$, and $V_2=1587$.

Set $B=100000$. For the range $z_1\le B$, put $V_1=B$. If a chosen increasing prefix has product $f$ and $h$ partner primes remain, their product $v$ is at most $\prod_{j=1}^h V_j$. Put $K=df-uf'$ and $T=uf$. The exact equation requires
$$
Kv-Tv'=d^2,\qquad K>0,\qquad v\equiv d^2 K^{-1}\pmod T .
$$
The inverse exists because the selected primes avoid $du$ and $\gcd(f,f')=1$. Whenever the least residue exceeds the product bound, the whole branch is excluded. This removes 1,245,496 branches. [Derivation of the partner recursion](size61-progressions.md#exhaustion-of-the-other-28)

For $z_1>B$ its reciprocal contributes less than $1/B$. The largest possible additional mass when $h$ primes remain is bounded by the sum for the next $h-1$ eligible primes plus $1/B$. In this range all primes $w$ with $H_{60}-1/w+1/B+10^{-9}\le2$ are forced, by removing both $x$ and $z_1$. In either range the search includes an initial prime immediately when even the maximum possible mass after omitting it would miss the threshold. Subsequent prefixes are discarded only by the displayed mass, positivity and product tests.

With two primes $z<r$ left, $z\le1600$ and $(Kz-T)r=Tz+d^2$. Thus $z>T/K$ and the exact value of $r$ is determined by division. When $r\le B$, one needs
$$
\frac{BT+d^2}{BK-T}\le z\le\frac{T+\sqrt{T^2+Kd^2}}K.
$$
When $r>B$, the first inequality becomes $z<(BT+d^2)/(BK-T)$. The denominator is positive for a candidate because $T/K<z\le1600<B$. Testing the indicated primes accounts for all 10,484,694 terminal divisions. **None gave an integral $r>z$ in the corresponding range.** [Exact enumeration](../code/size61_seven.py)

## Independent check

A second implementation uses Eratosthenes' sieve and divides the four variable primes into two ordered pairs. For each last pair it locates the first pair by its rounded reciprocal sum, then checks the original mass interval by integer multiplication. It reproduces every entry in the first count column. For the partner it uses the weaker bound $e\ge2^{54}$ and rounds outward at $2^{-48}$. This leaves **882,965** cores, including 127 additional searches.

This enumeration splits the largest partner prime at 10,000. It includes or omits each small eligible prime in turn, tests the residue $v\equiv-d^2(uf')^{-1}\bmod f$ when the largest prime is bounded, and solves directly for the final prime in both ranges. The product bounds use just four rank cutoffs, $z_2\le1600$, $z_3\le700$, $z_6\le500$ and $z_{15}\le300$. Every core was excluded. [Independent verifier](../code/verify_size61_seven.py)

Run from the problem folder with Python 3.8 or later.

~~~sh
python code/size61_seven.py
python code/verify_size61_seven.py
~~~

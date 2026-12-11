# Recovering the fifteen-prime side from a bounded second-largest prime

Let $x>q$ be the two largest primes of a size-61 witness, with $x$ on its fifteen-prime side $P$. Write $D$ for the product of the 59 smaller primes, $U=Dq=de$ for the support after deleting $x$, and $M(P)=dx$. Put $A=U'$, $S=A/U$, $s=d'/d$. The partner has product $e$ and the two identities imply

$$s(S-s)=1-d^2/U,\qquad (2Us-A)^2=A^2-4U^2+4Ud^2.$$

Here $x>10^{20}$, $P$ contains 2 and exactly one of 3 and 5, and the largest prime of $D$ is below 1,588. The last assertion follows from $2<H_{58}+2/t+10^{-20}$ for $t= P^+(D)$. Thus $S>2-10^{-20}$ suffices as an enumeration cutoff, including supports on either side of 2. [Short-side bounds](size61-fifteen-sixteen.md#where-3-and-5-can-go-at-fifteen) · [Core identity](size61-core-interval.md#an-interval-for-every-possible-core)

## Product bounds

If $q$ is on the long side and $q\le100{,}000$, the short side contains 3. Let $a=d$ in that case. If $q$ is on the short side, put $a=d/q$. The following bounds hold for each indicated ordinary product.

| Range of $q$ | $a$ with opposite tails and 3 | $a$ with both tails and 3 | $a$ with both tails and 5 |
|---|---:|---:|---:|
| 311–509 | $<2^{97}$ | $<2^{89}$ | $<2^{85}$ |
| 510–1,000 | $<2^{97}$ | $<2^{89}$ | $<2^{85}$ |
| 1,001–10,000 | $<2^{97}$ | $<2^{88}$ | $<2^{84}$ |
| 10,001–100,000 | $<2^{97}$ | $<2^{87}$ | $<2^{83}$ |
| 100,001–1,000,000 | Already excluded | $<2^{87}$ | $<2^{83}$ |

For an interval starting at $l$, fix $t$ and set $q_0=\max(l,t+1)$. The rank comparison gives an upper bound $R$ for $D/\Pi_{59}$ and a lower bound $m$ for $s$. Fix the exact subset $F$ of the primes through 19 in $a$. They all occur in $D$, so mapping its ordered primes to the first 59 preserves $F$. With opposite tails the free mapped factors must supply reciprocal mass at least $m-\sigma(F)$. With both tails on $P$ they must supply at least $m-\sigma(F)-1/q_0$. Bound the product at this mass by filling the smallest eligible reciprocals first, multiply by $R\prod F$, and take the largest bound over $t,F$. A set with $\sigma(F)\ge1/m$ is impossible because the upper root for the full short-side mass is smaller than $1/m$. [Rank and product argument](size61-core-interval.md#applying-the-bound-to-short-sides) · [Exact maxima](../code/size61_fifteen_sixteen.py)

## Recovering a divisor from a short interval

For opposite tails set $f=6$, $v=d/f$ and $k=f$. For both tails on $P$ set $f=2$, $v=d/(2q)$ and $k=2q$. In both cases $d=kv$. For $p\mid f$, the opposite reciprocal sum satisfies $\sigma(e)\equiv p\pmod{p^2}$. Let $c=f/f'\pmod{f^2}$ and choose $h\equiv c-\sigma(U/k)\pmod{f^2}$. As $U/k=ve$ and $\sigma(kv)=\sigma(k)+v'/v$, the number

$$z=\frac{s-\sigma(k)+h}{f^2}=\frac{(v'+hv)/f^2}{v}$$

has reduced denominator **exactly $v$**. The numerator is integral by the prime-square congruences. It is coprime to $v$ because $\gcd(v',v)=\gcd(v,f)=1$. The denominator therefore divides $U/k$. [Prime-square congruences](local-witness-tests.md#why-the-selected-congruences-suffice)

If $a<B$, then $v\le V=\lfloor B/f\rfloor$. The quadratic identity gives two intervals for $s$. With $G=A^2-4U^2$, their endpoints use the inner square root $\sqrt{\max(0,G)}$ and the outer square root $\sqrt{G+4U(kV)^2}$. A negative outer radicand rules out the support. Translate both intervals by the formula for $z$, visit all reduced fractions of denominator at most $V$ in them, and recover $d$ from the denominator. For each remaining core, compute $x=e'/d$ by exact division. Check $e=d+d'x$, primality, and the original two prime lists. [Exact reconstruction](../code/size61_prefix_interval.py) · [Witness checker](../code/check_witness.py)

The same recovery applies at **any cardinality** with an arbitrary known squarefree divisor $f=k$ of $d$. If $G>0$, the distance from $s$ to the nearer root of $s^2-Ss+1$ is $2d^2/(\sqrt{G+4Ud^2}+\sqrt G)$. After translation and division by $f^2$ the distance is at most $v^2/\sqrt G$. Thus when $4V^4<\sqrt G$, approximating each transformed root to within $1/(4V^2)$ and taking its nearest rational of denominator at most $V$ gives at most two cores to test. Distinct such rationals differ by at least $1/V^2$. For $G\le0$ the single center $S/2$ instead gives transformed distance at most $v/(f\sqrt U)$, so $4V^3<f\sqrt U$ suffices. These tests bound the *unknown* product $v=d/f$ after any choice of known core primes.

The native screen uses $W=2^{224}$ and $M=\sum_{p\mid U}\lfloor W/p\rfloor$, so $M\le WS<M+60$. Put $H=M-2W$ and choose an integer $L\ge60+Wd^2/U$. If $H>0$, the true square root in units of $W/U$ is bounded by the square roots of $H(H+4W)$ and $(H+L)(H+L+4W)$. For the upper bound, increasing $H+60$ by $Wd^2/U$ increases the radicand by at least $4W^2d^2/U$. The screen rounds the translated intervals outwards. Cases with $H\le0$ or an exceptional arithmetic step pass to the exact reconstruction.

Euclidean quotients give the two fractions of Farey order $V$ bracketing each interval center. For adjacent denominators $d_0,b$, the next denominator going outwards is $\lfloor(V+d_0)/b\rfloor b-d_0$. Their signed residuals from the center obey the same linear recurrence. This visits every fraction in the interval and can stop on each side as soon as its relative distance exceeds the radius. The screen retains a support if any visited denominator divides the available product, or if the calculation needs exact reconstruction. The native verifier checks its Farey traversal against direct enumeration in 27 small windows and recovers planted denominators at both roots and both rounding endpoints. [Native interval verifier](../code/size61_prefix_interval.hpp)

## Results

| Placement of $q$ | Range of $q$ | Upper exponent for $a$ | Supports screened | Exact reconstructions | Recovered cores |
|---|---|---:|---:|---:|---:|
| Long side | 311–509 | 97 | 189,362,632 | 1,717 | 0 |
| Long side | 510–100,000 | 97 | 750,211,539 | 6,915 | 0 |
| Short side | 311–1,000 | 89 | 347,474,835 | 2,953 | 0 |
| Short side | 1,001–10,000 | 88 | 139,517,467 | 1,132 | 0 |
| Short side | 10,001–100,000 | 87 | 452,581,869 | 3,733 | 0 |
| Short side | 100,001–1,000,000 | 87 | 3,469,740,919 | 28,716 | 0 |

The two long-side rows cover 939,574,171 supports. The earlier calculation covers the other 66,273 possible cores for $100{,}001\le q\le10^6$. With $q$ on the short side the four disjoint rows cover all 4,409,315,090 supports, and all 36,534 exact reconstructions returned zero cores. Thus **every $15+46$ witness has $q>10^6$ in either placement**. Direct enumeration at $q=311,313$ independently checked all 73,292 supports in both placements and found zero reconstructed cores. [Higher bounded interval](size61-fifteen-sixteen.md#fifteen-against-46) · [Independent support counts](size61-nine.md#remaining-branches)

Consequently $\sigma(D)>2-10^{-6}-10^{-20}$. This leaves 50,108 choices for the 59 smaller primes. All include every prime through 167. Their largest prime is at most 787, also following directly from $t<1/(2-H_{58}-10^{-6}-10^{-20})<795$. Here $H_{58}$ is the reciprocal sum of the first 58 primes. [Exact base enumeration](../code/size61_eleven.py)

Build the GMP version as in the [bounded-core verifier](size61-core-interval.md#coverage-and-reproduction). Use the corresponding row's interval and exponent in each pair of commands.

~~~sh
python code/size61_fifteen_sixteen.py
./size61 --screen-prefix 311 509 residuals.txt 97 3
python code/size61_prefix_interval.py --screen residuals.txt --core-bits 97 --r 3
./size61 --screen-same-prefix 311 1000 same.txt 89
python code/size61_prefix_interval.py --same --core-bits 89 --screen same.txt
python code/size61_prefix_interval.py --direct 311 313
python code/size61_prefix_interval.py --same --core-bits 89 --direct 311 313
~~~

## Upper bounds when the two largest primes are on opposite sides

Let $r\in\{3,5\}$ be the second prime on the shorter side. For $q>10^6$, reuse the rank and mass bounds with $q_0=1{,}000{,}001$ and $t\le787$. With opposite tails write $M(P)=ax$, $M(Q)=bq$ and $D=ab$. With both tails on $P$ write $M(P)=axq$, $M(Q)=b$. The resulting upper bounds for the ordinary product $a$ are integers.

| $r$ | Opposite tails, 14 ordinary primes | Both tails on $P$, 13 ordinary primes | Threshold $T$ tested for opposite tails |
|---:|---:|---:|---:|
| 3 | 34,470,941,141,345,873,629,402,239,710 | 146,187,000,387,754,411,927,940,212 | $10^{54}$ |
| 5 | 1,899,940,177,260,416,785,208,971,577 | 7,761,763,513,799,670,554,967,537 | $10^{51}$ |

Each member has mass strictly between $20/21$ and $21/20$. Thus in the opposite placement $x/q=\sigma(Q)D/a^2>(20/21)\Pi_{59}/a^2$. This gives $x/q>7.03\cdot10^{55}$ with 3 and $x/q>2.31\cdot10^{58}$ with 5. In the same placement $x^2>xq=\sigma(Q)D/a^2$ gives $x>1.97\cdot10^{30}$ with 3 and $x>3.72\cdot10^{31}$ with 5. [Ordinary-product bounds](../code/size61_fifteen_sixteen.py)

For the opposite placement put $A=D'$, $S=A/D$, $s=a'/a$ and $K=D-a'b'$. Write $C$ for the upper bound on $a$ in the table. The exact tail equation gives $Kq=a^2+Ds$. If $q\ge T$, then

$$1\le K\le K_{\max}=\left\lfloor\frac{C^2+\lfloor21D/20\rfloor}{T}\right\rfloor,\qquad
(2Ds-A)^2=A^2-4D^2+4DK.$$

For each of the 147 bases with $S<2$, the mass bound $q<2/(2-S)$ is already below both thresholds. For each of the other 49,961 bases the displayed inequality gives two closed intervals for $s$, rounding the integer $2Ds-A$ by square roots. Subtract the mass of each possible three-prime prefix $F=(2,r,u)$. The reduced denominator of the remainder is exactly $a/\prod F$, at most $\lfloor C/\prod F\rfloor$. Visit every fraction in each interval up to this denominator, retain the denominators giving a divisor $a$ of $D$, and check its fourteen factors, prefix and exact sum. **Zero ordinary cores were recovered for either $r$**. This proves $q<10^{54}$ with 3 and $q<10^{51}$ with 5. [Exact interval search](../code/size61_prefix_interval.py) · [Integer-window control](../code/test_size61_prefix_interval.py)

These exclusions give a rounding test for every remaining opposite placement. From $K=D s(s+1/s-S)$,

$$0<q-\frac{1}{s+1/s-S}=\frac{a^2}{K}
=\frac{q a^2}{Ds+a^2}<\frac{T C^2}{0.951\,\Pi_{59}}.$$

With 3 the right-hand side is below $1/70$ and $x>70q^2$. With 5 it is below $1/23{,}000{,}000$ and $x>23{,}000{,}000q^2$. The nearest integer to $1/(s+1/s-S)$ must therefore be the prime $q$. With the later all-split bound $q<10^{40}$, the two error bounds improve to $1/(7\cdot10^{15})$ and $1/(2.3\cdot10^{18})$, respectively, by the same formula. The bounds on $x/q$ above now give $x>7\cdot10^{15}q^2$ with 3 and $x>2.3\cdot10^{18}q^2$ with 5. Check the rounded integer by exact division and both original identities. [All-split height certificate](size61-mass-lattice.md)

~~~sh
python code/size61_prefix_interval.py --high-opposite --r 3
python code/size61_prefix_interval.py --high-opposite --r 5
~~~

## The 59 smaller primes must already have reciprocal sum above two

Of the 50,108 ordinary bases allowed by $q>10^6$, exactly 147 have $A=D'<2D$. For such a base set $\Delta=2D-A>0$ and $L=\lfloor D/\Delta\rfloor$. If $q\ge L+1$, the full reciprocal sum exceeding 2 requires

$$x<\frac{D(L+1)}{\Delta(L+1)-D}.$$

On each of the 147 bases this upper bound is below $10^{20}$, contradicting the known lower bound on $x$. Thus $q\le L$ and the largest $L$ is 113,698,668. A segmented prime sieve counts all allowed pairs $(D,q)$ by summing $\pi(L)-\pi(10^6)$ across these bases. [Exact bounds and independent prime count](../code/size61_fifteen_sixteen.py)

Here the full reciprocal sum is below $2+10^{-6}+10^{-20}$. Its smaller quadratic root bounds each member's mass from below, and the reciprocal of that bound bounds it from above. On each actual base, fix the exact set of primes through 31 in the short ordinary core $a$. Discard a set if even the largest remaining primes would exceed the upper mass bound. Apply the product bound to the remaining factors at the required lower mass, subtracting $1/x$ and also $1/q$ if $q$ is on the short side. The resulting bounds on $a$ are $2^{92}$ and $2^{88}$ with opposite tails and $r=3,5$, and $2^{84}$ and $2^{80}$ with both tails on the short side. All four are strict.

Use the interval reconstruction above with $f=2r$, taking $k=f$ with opposite tails and $k=fq$ with both tails on the short side. The native screen and the independent prime sieve give the same support count in every row. The last four columns give the counts sent to exact rational reconstruction.

| Range of $q$ | Distinct $(D,q)$ | Opposite, $r=3$ | Same, $r=3$ | Opposite, $r=5$ | Same, $r=5$ |
|---|---:|---:|---:|---:|---:|
| 1,000,001–4,000,000 | 14,022,623 | 90 | 63 | 71 | 62 |
| 4,000,001–16,000,000 | 15,387,681 | 92 | 94 | 86 | 73 |
| 16,000,001–50,000,000 | 9,495,826 | 40 | 849 | 38 | 39 |
| 50,000,001–113,698,668 | 4,081,242 | 21 | 8,920 | 15 | 23 |

All 10,576 exact reconstructions returned zero cores. These four placements exhaust the 42,987,372 distinct $(D,q)$. Thus **only the 49,961 bases with $\sigma(D)>2$ remain in either placement**. For these bases, exact comparison gives $\sigma(D)-2>7.14\cdot10^{-9}$. In particular the two member products $m,n$ must satisfy $|m-n|>8.4\cdot10^{-5}\sqrt{mn}$, since $(m-n)^2/(mn)=\sigma(P)+\sigma(Q)-2>\sigma(D)-2$. [Independent exact reconstruction](../code/size61_prefix_interval.py) · [Positive controls for both placements](../code/test_size61_prefix_interval.py)

~~~sh
./size61 --screen-below-two 1000001 4000000 residuals.txt 92 3
python code/size61_prefix_interval.py --screen residuals.txt --core-bits 92 --r 3
./size61 --screen-below-two 1000001 4000000 residuals.txt 84 3 --same
python code/size61_prefix_interval.py --screen residuals.txt --core-bits 84 --r 3 --same
~~~

Repeat for each displayed range and for $r=5$ with the corresponding exponents. When a large continued-fraction quotient would cross the denominator cap, the below-two screen compares its exact remainder to the last allowed multiple before constructing the two bounding Farey fractions.

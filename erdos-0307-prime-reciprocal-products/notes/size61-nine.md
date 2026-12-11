# Nine primes against 52

Write the nine-prime side as $P$, its two largest primes as $x>y$, and the largest of the 52 primes in $Q$ as $q$. Write $H_j$ for the sum of the first $j$ prime reciprocals and $\sigma(S)=\sum_{p\in S}1/p$. For the product $d$ of a squarefree set, use $d'=d\sigma(d)$. The parity argument puts 2 in $P$. [Parity at size 61](size61-short-sides.md)

## The location of the largest prime

The largest prime in the union is $x$, and $x>10^{40}$. Every prime through 103 occurs. The second-largest prime of the union is $z=\max(y,q)$. Whenever $z=q$, one also has $x>10^{76}q$. [Integer checks](../code/size61_nine.py)

To see this, $M(Q)=M(P)'\le 9x^8$. The product of the first 52 odd primes exceeds $9\cdot10^{96}$, so $x>10^{12}$. Delete $x$ and let $r_j$ be the $j$-th largest of the remaining 60 primes. Their total mass before deletion was greater than 2. Hence $2<H_{60-j}+j/r_j+10^{-12}$. For $j=2,\dots,8$ this gives the respective upper bounds $1587,606,461,400,366,344,326$. Removing a prime $w$ from the first 61 primes gives the mass bound $H_{61}-1/w+10^{-12}$ if $w$ is absent from the 60-prime remainder. This forces every prime through 103.

The ratio $M(P)/M(Q)$ lies between $9/10$ and $10/9$, since $H_{61}<9/10+10/9$. The seven smaller primes of $P$ have product at most $2\prod_{j=2}^7 r_j$, as $y$ exceeds all of them. Consequently $x^2> (9/10)M(Q)/(2\prod_{j=2}^7 r_j)>10^{80}$. If $q>y$, the eight primes of $P$ besides $x$ have product at most $2\prod_{j=2}^8 r_j$. Thus $x/q>(9/10)(M(Q)/q)/(2\prod_{j=2}^8 r_j)>10^{76}$ by the product of the first 51 odd primes. If $y>q$, $x$ is already larger than $q$.

## At least one of 3 and 5 belongs to the nine-prime side

Suppose $3,5\notin P$. Put $s=\sigma(P)$. Then $s+1/s\le H_{60}+10^{-12}$. Comparing at $0.926$ and $1.08$ gives $0.926<s<1.08$.

If $y>1600$, every prime besides $x,y$ is at most 1587. Removing $x,y$ leaves seven primes of $P$ with product $a$ and mass greater than $0.926-1/1600-10^{-12}$. Choosing 2 and six increasing primes from 7 through 1600 yields 82 possible seven-prime sets. For each such $a$, the 52 partner primes have mass at least $1/(a'/a+1/1600+10^{-12})$. Even the 52 smallest eligible primes miss this threshold for 76 sets. For the other six, enumerating partners in increasing order gives 9,753 products $b$. **Every one fails $a\mid b'$**, required by $b'=axy$.

If $y\le1600$, put $d=M(P)/x$ and $u=d'$. The 22,305 eight-prime sets reaching $u/d>0.926-10^{-12}$ consist of 2 and seven increasing primes from 7 through 1600. The two identities give $e=M(Q)=d+ux$, $e'=dx$, and $\gcd(e,du)=1$. A divisor of $u$ among the forced primes eliminates 15,454 sets. With $E$ the product of the first 52 eligible primes, the partner must have mass at least $L=(d/u)(1-d/E)$. Their maximum mass eliminates 4,812 more sets. For the remaining 2,039 sets the partner recursion made 384,098 product exclusions and 1,588,294 terminal divisions. None gave an integer completion. The recursion bounds the second-largest partner prime using $2/q_{51}\ge\max(L-S_{50},L+u/d-H_{58})$, where $S_{50}$ is the mass of the first 50 eligible primes. It determines the last prime by exact division. This covers either placement of $z$. [Recursion and proof](size61-progressions.md#exhaustion-of-the-other-28) · [Enumeration](../code/size61_nine.py)

## Checking both placements of a large second prime

Delete $x,z$, and let $D$ be the product of the remaining 59 primes, with $S=D'/D$. If $z>T$, then $S>2-1/T-10^{-40}$. The largest prime in $D$ is at most $\lfloor(2-1/T-10^{-40}-H_{58})^{-1}\rfloor$ when that denominator is positive. The existing increasing-prime enumeration lists all 59-prime sets at or above the mass threshold.

Write $D=ab$ with $a$ on the nine-prime side, and $s=a'/a$. There are seven primes in $a$ if both deleted primes belong to $P$, and eight if they belong to opposite sides. In both placements

$$
0<1-s(S-s)<\epsilon=\frac9{8T}.
$$

Indeed, adding back the primes increases the product by at most $(10/9)(1/T+10^{-40})+10^{-40}/T$, which is less than $\epsilon$ for the cutoff used here. The inequality bounds $(2s-S)^2$ between $S^2-4$ and $S^2-4+4\epsilon$. Taking integer square roots with outward rounding gives intervals for the sum of $\lfloor 2^{60}/p\rfloor$ over $p\mid a$. Rounding the eight possible summands can lose fewer than eight units.

The first 59 primes end at 277. For each $D$, enumerate every subset of its factors above 277 assigned to $a$. Index the subsets of the first 59 primes by cardinality and rounded reciprocal sum, requiring 2. Exact interval lookups and a membership check retrieve all compatible seven- and eight-prime sets. This includes either possible order of the two sides' reciprocal sums.

There is an additional integer test before the final divisions. Put $t=\sigma(b)$ when $z$ belongs to $P$ and $t=s$ when $z$ belongs to $Q$. In the first case $g=t+1/t-S=1/z+1/x$. In the second $g=1/z+(1/x)/(s(s+1/x))$. At scale $B=2^{60}$, use $V$ for the rounded estimate of $Bt$ and $U=\lfloor BS\rfloor$. Then $|V/B-t|\le8/B$. Both $t$ and $V/B$ are between $8/9$ and $9/8$, using the bounds on the full side masses. The derivative of $t+1/t$ has absolute value less than $1/3$ there. It follows that

$$
\left|\frac{C}{BV}-\frac1z\right|<\frac8B,
\qquad C=(V-B)^2-(U-2B)V.
$$

If $C>8V$, this gives $z\le BV/(C-8V)$. The distance from $BV$ to the nearest multiple of $C$ must therefore be at most $8V\cdot BV/(C-8V)$. The verifier makes this comparison by integer multiplication.

For two primes on $P$, require integral $xz=b'/a$ and $x+z=(b-a'xz)/a$, followed by a square discriminant. For opposite sides use $K=ab-a'b'>0$ and require $x=(b^2+ab')/K$, $z=(a^2+ba')/K$ to be integers. Any prime completion is sent to the witness checker and tested again by multiplying exact fractions. [Two-prime equations](size61-height.md) · [Enumeration](../code/size61_nine_large_tails.py)

At $T=10^6$ there are 50,108 possible sets of 59 primes. With both deleted primes on $P$, 43,341,195 splits meet the rounded mass and support tests, and 285,767 pass the integer interval test. All fail $a\mid b'$. With one deleted prime on each side, 461,108,972 splits meet the mass and support tests and 3,041,218 pass the integer interval test. None gives two integral tails. Thus **the second-largest prime in a $9+52$ witness is at most one million**.

## Excluding small values of the eighth prime

For a fixed eight-prime product $d$ put $u=d'$. All factors of $e=M(Q)$ avoid $du$ and all primes through 103 outside $d$ divide $e$. Write $e=fv$ for a chosen increasing prefix $f$ of its factors. Then

$$
K v-T_f v'=d^2,\qquad K=df-u f',\quad T_f=uf .
$$

Here $K>0$ and $K$ is coprime to $T_f$. Thus $v$ has one residue modulo $T_f$. The known bound $q\le10^7$ and the rank bounds on the other partner primes give an upper bound on $v$ by multiplying the appropriate rank cutoffs. Independently $de=Dz<15\Pi_{59}\,10^7$, where $\Pi_{59}$ is the product of the first 59 primes. If either bound makes $v<T_f$, only its least nonnegative residue can work. Test its factors through 1,587. At most one further prime can occur, and that prime must be at most $10^7$. Check the resulting cofactor sum in the displayed equation. If more than one residue representative is possible, extend the increasing prefix, or determine the last prime by $(T_f+d^2)/K$. [Bound on the 59-prime product](two-tail-height.md#the-59-smaller-primes) · [Finite search](../code/size61_nine.py)

The partner mass threshold is rounded down to $\lfloor 2^{54}d/u\rfloor-1$ and each prime contribution up to $\lceil 2^{54}/p\rceil$. This is outward because $e$ exceeds the product lower bound needed for $2^{54}d^2/(ue)<1$, as checked in the program. If the sum of the 53 largest eligible weights minus a prime's weight is below the threshold, that prime is compulsory. These forced initial primes and those through 103 initialize the recursion.

For the eighth prime through 223, 5,353,944 of the 62,891,499 eight-prime sets reach the core mass interval. Forced divisors eliminate 3,188,683 and the partner mass eliminates 112,267. The exact recursion on the remaining 2,052,994 sets gives 8,632,843 branches with a unique residue. Only 47,523 residues lie within the product bound. These and the 11,793 separate final-prime divisions give zero completions. Therefore **at least two primes of the nine-prime side are at least 227**.

This also bounds $x$ itself. With $d=M(P)/x$ we have $d\ge227\Pi_7$, $de<15\Pi_{59}\,10^6$ and $dx/e<10/9$. Hence $x<(150/9)\Pi_{59}\,10^6/(227\Pi_7)^2<1.1\cdot10^{104}$.

## If the nine-prime side omits 3, it contains both 5 and 7

It remains to exclude $3,7\notin P$, since the earlier calculation excludes $3,5\notin P$. For $y\le1600$, enumerate the eight smaller primes of $P$ as above with 3 and 7 omitted. Of 4,866,808 sets in the core mass interval, a forced divisor eliminates 2,912,533 and the partner mass eliminates 1,704,182. On the remaining 250,093 sets, 599 in-range cofactor residues and 7,989 final-prime divisions give zero completions.

For $y>1600$ remove $x,y$ and call the product of the other 59 primes $D=ab$, where $a$ contains the seven remaining primes of $P$. Put $L=0.926-1/1600-10^{-12}$. The largest seven-prime mass available without 3, 5 and 7 is below $L$. With 2 and 5 fixed, taking $17,19,23,29,31$ also misses $L$. Thus the first three primes in $a$ have product $c=2\cdot5\cdot p$, with $p=11$ or 13. The mass bound $\sigma(D)>2-1/1600-10^{-12}$ puts every prime in $D$ through 1,574. There are 47,473 possible seven-prime sets in the allowed mass interval and 292,065 possible sets for $D$.

In a witness $\sigma(b)=1/\sigma(P)\equiv c/c'\pmod{c^2}$, since the reciprocal sum of the other primes in $P$ has denominator coprime to $c$. As $\sigma(b)=\sigma(D/c)-\sigma(a/c)$, indexing the seven-prime sets by $\sigma(a/c)\bmod c^2$ finds every compatible split. After checking $a\mid D$, 239,140 splits pass. Every one fails $a\mid b'$, which $b'=axy$ requires. [Local congruence](local-witness-tests.md) · [Enumeration](../code/size61_nine.py)

## Both largest primes on the nine-prime side are excluded

Suppose $x>y>q$ and write $a$ for the product of the seven smaller primes of $P$, $b=M(Q)$ and $D=ab$. Then $b'=axy$ and $b=a'xy+a(x+y)$. For any divisor $c>1$ of $a$ we can write $\sigma(P)=c'/c+u/v$ with $\gcd(c,v)=1$. The fraction $cv/(c'v+cu)$ therefore gives

$$
\sigma(b)=1/\sigma(P)\equiv c(c')^{-1}\pmod{c^2}.
$$

Here $c'$ is invertible modulo $c^2$ by squarefreeness. In particular $\sigma(b)\equiv p\bmod p^2$ for each $p\mid a$. These are necessary tests independent of the sizes of $x$ and $y$.

Every prime in $D$ is at most 1,587 and $\sigma(D)>2-1/\max(311,\max\{p:p\mid D\})-10^{-40}$. Start with the first 59 primes through 277. Omit a set $O$ and insert an equally large set $I$ of primes above 277. The reciprocal mass lost is exactly

$$
\sum_{p\in O}(1/p-1/277)+\sum_{p\in I}(1/277-1/p).
$$

Both sums have nonnegative terms. The verifier rounds each loss down in units of $2^{-48}$ and the available budget up. A partial choice can be discarded when even its cheapest possible completion costs too much. Sorting the omissions by cost gives an initial segment for each insertion. For $|I|=0,\ldots,8$ the numbers of retained sets are respectively 1, 2,440, 173,190, 2,229,836, 7,302,561, 6,787,508, 1,703,110, 85,300 and 274. Nine replacements already exceed the budget.

Take $c$ to be the product of the four smallest primes of $a$ and $g$ its remaining triple. The first two are 2 and either 3 or 5. If the second is 5, the third is 7. The fourth is below 450 since $H_{55}+4/450+1/311+10^{-40}<2$. The verifier indexes the triples by $\sigma(g)\bmod c^2$. For a base containing $c$ the lookup uses $\sigma(D/c)-c(c')^{-1}\bmod c^2$, then checks that $g$ divides $D/c$. This is precisely the required congruence on $b=D/(cg)$.

Two bounds shorten the triple list. With $Y=\max(311,\max\{p:p\mid g\})$, the full nine-prime mass is between $\sigma(a)$ and $\sigma(a)+1/Y+10^{-40}$ and must be in $(0.926,1.08)$. The largest possible partner mass is at most $H_{59}$ minus the mass of the baseline primes in $a$ and minus the sum of the $h$ smallest baseline reciprocals, where $h$ counts primes of $a$ above 277. Indeed the 52 smallest primes available outside $a$ are among the first 59. Multiply this upper bound by the upper bound on $\sigma(P)$ and discard results below one. The verifier uses integer weights at scale $2^{26}$ with outward rounding for both tests.

| Stage | Count |
|---|---:|
| Retained 59-prime bases | 18,284,220 |
| Splits satisfying the four-prime congruence and membership | 15,209,871 |
| Also satisfying the congruence at the largest prime of $g$ | 433 |
| Also satisfying it at the middle prime of $g$ | 0 |

This excludes every $x>y>q$ in the $9+52$ split. The verifier also recovers a planted seven-prime set $\{2,3,11,29,71,193,293\}$ after replacing 233 with 293 in the baseline. That control computes the target residues directly from the 52 complementary primes and exercises all seven modular checks. [C++17 verifier](../code/size61_nine_same.cpp)

## Recovering the eight smaller primes when the largest primes are on opposite sides

Write $d$ for the product of the eight smaller primes of $P$, $e=M(Q)$, $U=de$, $S=U'/U$, and $s=d'/d$. From $e=d+d'x$ and $e'=dx$ we get

$$
s(S-s)=1-d^2/U,\qquad S-2=\frac{(s-1)^2-d^2/U}{s}.
$$

The first three primes of $d$ have product at most $2\cdot3\cdot61$. When 3 is absent they are $2,5,7$. When 3 is present, a third prime of at least 67 would give $\sigma(P)\le1/2+1/3+6/67+10^{-40}<0.926$. The five remaining factors are bounded by the first five rank bounds after removing $x,q$. Hence

$$
d\le B=366\cdot1587\cdot606\cdot461\cdot400\cdot366
=23{,}755{,}962{,}903{,}580{,}800,\qquad U\ge\Pi_{60}>16B^6.
$$

Here $\Pi_{60}$ is the product of the first 60 primes. Since $s$ has reduced denominator $d>1$, $|s-1|\ge1/d$. The preceding equations imply **$S>2$**. Given the largest remaining prime $q$, it suffices to enumerate 59 smaller primes at most 1,587 with mass above $2-1/q$. Then adjoin $q$ to obtain $U$.

Each such $U$ has **at most one candidate for the eight-prime core**. Let $\lambda>1$ be the larger root of $t^2-St+1=0$. For $t=\max(s,1/s)$, the smaller root is $1/\lambda$ and

$$
(t-\lambda)(t-1/\lambda)=
\begin{cases}
d^2/U,&t=s,\\
d^2/(Us^2),&t=1/s.
\end{cases}
$$

Since $s>0.9$ and $t>1$, we have $0<t-\lambda<(10/9)B/\sqrt U$. The reduced denominator of $t$ is at most $d$ in either orientation. Put $A=U'$ and approximate $\lambda$ from below by

$$
w=\frac{2A+\lfloor\sqrt{4(A^2-4U^2)}\rfloor}{4U}.
$$

The rounding costs less than $1/(4U)$, so $|w-t|<2B/\sqrt U<1/(2B^2)$. Distinct reduced fractions of denominator at most $B$ differ by at least $1/B^2$. Thus the nearest such fraction to $w$ must be $t$. If it is $u/v$, $d$ must be the even entry of $u,v$ because $2\mid d$ and $\gcd(d,d')=1$. Test $d\mid U/q$ and the necessary integer equality

$$
U(u^2+v^2)-Auv=d^4.
$$

Then recover the eight primes from $d$ and $x=(e-d)/d'$, and apply the original witness checker. The implementation uses integer square roots and rational arithmetic throughout. [Exact verifier for an interval of $q$](../code/size61_nine_opposite.py) · [Related continued-fraction argument](single-tail-decoding.md#certifying-the-divisor-intervals)

## Checking all opposite-side supports

For each 60-prime support put $V=2^{63}$, $W=V^2$, and $H=\sum_{p\mid U}\lfloor W/p\rfloor-2W$. Keep an interval crossing zero for exact checking. For the other supports under consideration $H\ge0$. The earlier identity gives, with $v=t-1$,

$$
H\le W\,\frac{v^2}{1+v}< H+61,
$$

since $Wd^2/(sU)<1$ by the explicit bounds on $d,s,U$. The reduced denominator of $v$ is at most $C=\min(B,366\prod_{j=1}^5 t_j)$, where $t_1,\ldots,t_5$ are the five largest of the 59 primes besides $q$.

Construct a dyadic center $z=R/V+L/W$, with $0<R<V/8$ and $0\le L<V$. Floating point chooses $R,L$. The certificate uses integers to bound the error for any such center. Write $H=hV+l$. Compute

$$
A=R^2+\lfloor2RL/V\rfloor,\quad
D=H+hR+\lfloor lR/V\rfloor+\lfloor hL/V\rfloor .
$$

Then $A\le Wz^2<A+2$ and $D\le H(1+z)<D+3$. For $T=v^2/(1+v)$ this gives $W|z^2-T(1+z)|<|A-D|+80$, including the 61-unit uncertainty above. Since $v-T>0$, factoring the quadratic gives $|z-v|(|z+v-T|)\ge |z-v|R/V$. Take $E=(|A-D|+80)2^k$ with the least $k$ such that $2^kR\ge V$. Thus $|z-v|\le E/W$.

Run the Euclidean algorithm on $W,Wz$ until a convergent $n/c$ gives $r=|cWz-nW|<\lfloor W/(2C)\rfloor$. If $r+cE<2\lfloor W/(2C)\rfloor$, a possible reduced $v=a/b$ with $b\le C$ must satisfy $|ca-bn|\le b(r+cE)/W<1$. Consequently $a/b=n/c$. This excludes the support whenever $c>C$ or $r>cE$. Bounds that fail to certify an exclusion go to the exact Python reconstruction. Synthetic rational inputs with known denominators test that the filter retains a true target at multiple positions within the rounding interval. [Integer exclusion test](../code/size61_nine_farey.hpp) · [Independent exact reconstruction](../code/size61_nine_opposite.py)

## Remaining branches

Write $y$ for the eighth prime of $P$ and $q$ for the largest prime of $Q$. In each row $2\in P$, and either $3\in P$ or $\{5,7\}\subset P$. Also $y\ge227$, $10^{40}<x<1.1\cdot10^{104}$, and every prime through 103 belongs to the union. The earlier all-size exclusions give $\max(y,q)\ge311$ and a second-largest prime in $Q$ of at least 163. [Union bound](largest-prime.md) · [Partner bound](../code/penultimate_157.py)

Two simple bounds shorten the first assignments. When 3 and 5 both lie in $P$, its fourth prime is at least 29. A fourth prime through 23 would give mass at least $1/2+1/3+1/5+1/23+1/1587+1/606+1/461>1.08$. When 3 is absent, the first three primes are $2,5,7$ and the fourth is at most 47. Taking the next five as $53,59,61,67,71$ would leave the full mass below $0.926$ even after adding $10^{-12}$ for $1/x$.

| Placement | Coverage |
|---|---|
| Both largest on $P$ | Excluded for the whole range by the seven-prime congruences above. |
| Largest on $P$, second-largest on $Q$ | Excluded for every $311\le q\le10^6$ by support enumeration and exact rational reconstruction. The earlier large-tail search covers $q>10^6$. |

For a reproducible count, take each 59-prime base and write $L=\sum\lfloor 2^{60}/p\rfloor$ over its primes. With $q$ prime, larger than every base prime and in $[311,10^6]$, count it when $\sigma(D)+1/q>2$. Using $L/2^{60}\le\sigma(D)<(L+59)/2^{60}$ gives lower and upper cutoffs for $q$. Both cutoffs selected the same primes for every base. This count uses the mass condition alone. The witness search independently enumerates the 59 smaller primes in increasing order for each $q$.

| Second-largest prime $q$ | Supports meeting the mass condition | Sent to exact reconstruction by the interval test | Witnesses |
|---|---:|---:|---:|
| 311–389 | 36,522,996 | 2,785 | 0 |
| 390–1,000 | 310,951,839 | 37,825 | 0 |
| 1,001–10,000 | 139,517,467 | 11,317 | 0 |
| 10,001–100,000 | 452,581,869 | 29,627 | 0 |
| 100,001–1,000,000 | 3,469,740,919 | 227,599 | 0 |
| **Total** | **4,409,315,090** | **309,153** | **0** |

The independent direct search through 389 reconstructed all 36,522,996 supports in that interval. **There is no $9+52$ witness.** Every size-61 witness would require at least ten primes on each side.

An extended search gives a consequence for **every size-61 partition with second-largest prime $q\le10^6$**. Delete the largest prime $x$, write its member as $dx$, and let $D$ be the product of the other 59 primes after deleting $q$ as well. Write $T$ for the product of the five largest primes of $D$ and $T_0=1587\cdot606\cdot461\cdot400\cdot366$. Then

$$
d>3100\min(T,T_0),\qquad d>4{,}231{,}086{,}514{,}538{,}300,\qquad x<8.17\cdot10^{88}.
$$

Indeed the tested bound $C=3100\min(T,T_0)$ is below $10^{18}$. If $d\le C$, then $x>(9/10)\Pi_{60}/(10^{18})^2>10^{40}$ by the member ratio. The rank and mass bounds therefore generate this support at every side size, force $s=d'/d>0.9$, and imply $T\le T_0$ for such a candidate. Both precision checks still hold with $B=10^{18}$. Use the same determinant filter with this $C$. When it forces one fraction $n/c$ for $t-1$, put $a=n+c$, $b=c$, and check $U(a^2+b^2)-U'ab$ against $a^4$ and $b^4$ modulo 65,521. This excludes a candidate only if both residues differ. In the exact reconstruction try both entries of the fraction for $t$ as $d$, allow $q$ on either side, and allow any number of prime factors. The five ranges in the table sent respectively 2,036, 46,095, 9,403, 18,975 and 137,401 supports to exact reconstruction. **All 213,910 failed.** The uniform lower bound uses the five largest primes of the first 59. For the upper bound use $U=Dq<15\Pi_{59}10^6$ and $x<(10/9)U/d^2$. [Bound on $D$](two-tail-height.md#the-59-smaller-primes)

Run the earlier certificates from the problem folder with `python code/size61_nine_large_tails.py` and `python code/size61_nine.py`. The native verifier uses C++17 with unsigned 128-bit arithmetic, available in 64-bit GCC, Clang, or MSVC with the 128-bit integer header.

~~~sh
c++ -O3 -std=c++17 -pthread code/size61_nine_same.cpp -o size61_nine_same
./size61_nine_same
./size61_nine_same --count-opposite
python code/size61_nine_opposite.py --low 311 --high 389
./size61_nine_same --screen-opposite 390 1000 residuals.txt
python code/size61_nine_opposite.py --screen residuals.txt
~~~

Repeat the last two commands for each interval in the table. The residual count printed by the Python verifier must agree with the native search.
For the all-partition bound, replace `--screen-opposite` with `--screen-all` and add `--all-splits` to the Python residual check.

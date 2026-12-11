# How close the 335 progressions come to equality

For each of the 335 saved classes of the fifth prime $x$, and for **every** $\epsilon>0$, some disjoint prime lists on that progression have reciprocal product in $(1-\epsilon,1)$ and others in $(1,1+\epsilon)$. In each interval the examples have positive limiting density among prime $x$ in the class. Their forward identity is exact. At any size, checking equality therefore requires more than a fixed numerical tolerance. [The progressions and the size-61 exclusions](size61-progressions.md) · [Exact checker](../code/check_witness.py)

## Two finite examples

For both examples the five-prime side is $P=\{2,3,5,13,x\}$ and its partner $Q$ has 64 primes. The two lists use 69 distinct primes in each example. The largest partner prime has 251 decimal digits and $x$ has 486. Writing $J=(\sum_{p\in P}1/p)(\sum_{q\in Q}1/q)$, the exact checks give the following results. The displayed decimals are rounded. [Full prime lists in decimal](../results/size69-near-matches.json) · [Exact verification](../code/bado_progression_mass.py)

| Example | $A(P)=M(Q)$ | $A(Q)=M(P)$ | $J-1$ |
|---|---|---|---:|
| First | Pass | Fail | $-2.26473\cdot10^{-117}$ |
| Second | Pass | Fail | $+6.01746\cdot10^{-118}$ |

For each pair the verifier proves primality, checks the two integer identities, and independently computes $J$ with rational arithmetic. Both have $0<|J-1|<3\cdot10^{-117}$. Since $J=A(Q)/M(P)$, the signed error times $M(P)$ is the integer $A(Q)-M(P)$. Its absolute value has 372 decimal digits in the first example and 371 in the second. Put $\Delta=A(P)A(Q)-M(P)M(Q)$. Each of the **smallest 67 primes** in the union satisfies $p^2\mid\Delta$. The two largest fail this divisibility test. Each $x$ also meets its recorded progression modulo $8D_0^2$ and the cardinality condition for 64 partner primes. [Prime-square criterion](local-witness-tests.md) · [Cardinality condition](cardinality-residues.md)

To reproduce the construction, let $d=390$, $u=d'=433$, and let $B$ be the product of all primes through 283 outside the core together with $673,47791,318057683,16293364496580371,5724633556188872644412482652477$. This gives 62 partner primes. Set $K=dB-uB'$, $T=uB$, and $L=\lfloor T/K\rfloor$. Take $y=L+617$ for the first pair and $y=L-163$ for the second, and set $F=By$. The two linear congruences for the last partner prime $v$ are

$$
 (dF-uF')v\equiv uF+d^2\pmod{d^2 F},\qquad
 Fv\equiv d+5u\pmod{8u}.
$$

Use the least nonnegative CRT solution and add, respectively, 9,110 or 10,229 periods. The result is the recorded $v$, and $x=(Fv-d)/u$. Indeed $e=Fv=d+ux$, and $u(e'-dx)=uF+d^2-(dF-uF')v$. The first congruence gives $d^2F\mid e'-dx$ and hence $(dF)^2\mid\Delta=e(e'-dx)$.

**Every choice of the last two primes fails for this common prefix.** An exact completion with $y<z$ would have $(Ky-T)z=Ty+d^2$ and $yz\equiv r=d^2 K^{-1}\pmod T$. The product $y(Ty+d^2)/(Ky-T)$ decreases where $y\le z$ and $y>T/K$. Its value at $y_0=L+1$ bounds $yz$ from above by $U$. Exact integer divisions give $\lfloor10^6 U/T\rfloor=87118$ and $\lfloor10^6r/T\rfloor=239297$ for the least positive residue $r$. Hence $U<r$. There is no upper cutoff on either prime.

## Replacing primes in the saved 69-prime pairs

At fixed sizes $5+64$, turning either saved pair into a witness requires **at least four prime replacements across the two lists**. Keeping the five-prime list forces its original partner, which fails the reverse identity. Keeping the 64-prime list $Q$ fixes the other product at $m=A(Q)$. If $r\mid m$ is prime, any squarefree witness with that product must satisfy $m/r\equiv M(Q)\pmod r$. Each saved pair fails this test, so keeping either full list also fails when the other list may have arbitrary size.

| Saved pair | Prime divisor $r$ of $A(Q)$ | $(A(Q)/r)\bmod r$ | $M(Q)\bmod r$ |
|---|---:|---:|---:|
| Below 1 | 73,124,693 | 14,517,027 | 43,675,865 |
| Above 1 | 1,021 | 29 | 816 |

If both lists change in at most three places, remove two entries from one list and one from the other, allowing a removed prime to be reused. Write $M,N$ for the retained products on those sides. For proposed new primes $y\le z$ on the first side and $q$ on the second, the identities for $Myz,Nq$ give

$$
 G yz-c(y+z)=N^2,\qquad G=MN-M'N',\quad c=MN'.
$$

In every case $G>0$ and $\gcd(G,c)=1$. Test $y_0=\max(2,\lfloor c/G\rfloor+1)$ by direct division of $cy_0+N^2$ by $Gy_0-c$. For larger $y$, the product $yz=y(cy+N^2)/(Gy-c)$ decreases as long as $y\le z$, since the sign of its derivative is that of $Gy^2-2cy-N^2$. Its value at $y_0+1$ gives an upper bound, when $G(y_0+1)^2\le2c(y_0+1)+N^2$. If this inequality fails, no larger $y$ works. Enumerate products $w\equiv N^2G^{-1}\pmod c$ through this bound. For each, test the discriminant of the quadratic with product $w$ and sum $(Gw-N^2)/c$. There was no integral pair in the required range.

| Pair | Side with two removals | Choices of three entries | Products tested after the first $y$ |
|---|---|---:|---:|
| Below 1 | 64-prime side | 10,080 | 252 |
| Below 1 | Five-prime side | 640 | 23 |
| Above 1 | 64-prime side | 10,080 | 252 |
| Above 1 | Five-prime side | 640 | 47 |

These 21,440 choices cover all three-replacement patterns that change both lists, with no height cutoff on any replacement. [Verifier](../code/size69_replacements.py) · [Bonfioli’s bilinear identity](https://raw.githubusercontent.com/ElVec1o/erdos307/v1.76.2/paper/erdos307.tex)

### The single remaining choice of four entries

For both saved pairs the only four-replacement case still open removes the largest prime of the five-prime list and the three largest of the 64-prime list. The retained primes are identical in the two examples. All other choices of four entries are excluded for replacements of arbitrary height.

Remove $i$ short-side and $j=4-i$ long-side entries, retaining respective products $M,N$. Let $z$ be the smallest replacement. The full reciprocal product is at most $(M'/M+i/z)(N'/N+j/z)$. Consequently

$$
 (MN-M'N')z^2\le(jM'N+iMN')z+ijMN.
$$

The quadratic coefficient is positive in every case. If the short side loses two or three primes, or loses just one of $2,3,5,13$, the exact bound on $z$ is at most 58. The saved union already contains every prime through 283. So $z$ must transfer from the opposite list to count as a replacement. Fixing $z$ leaves the preceding two-plus-one calculation, or one completely known side. If $N$ is complete and the other product is $Mw$ with three new primes, then $w=N'/M$ and $w'=(N-M'w)/M$. Its smallest prime $y$ satisfies $w/w'<y\le3w/w'$. For each divisor in this range the remaining two primes have product $w/y$ and sum $(w'-w/y)/y$, which gives an exact square test.

| Removed from the short side | Choices per seed | Maximum $z$ | Possible transfers per seed | Products tested after the first $y$, below / above 1 |
|---|---:|---:|---:|---:|
| One of $2,3,5,13$ | 166,656 | 58 | 185,352 | 0 / 0 |
| Two primes | 20,160 | 56 | 28,500 | 5,844,687 / 5,844,694 |
| Three primes | 640 | 14 | 1,141 | 0 / 0 |

When only the largest short-side prime is removed, write $d=390$, $u=d'=433$ and $F$ for the 61 retained long-side primes' product. The three new long-side primes have product $V$. Put $G=dF-uF'$ and $c=uF$. Both identities require

$$
 GV-cV'=d^2,\qquad V\equiv d^2G^{-1}\pmod c .
$$

Here $d^2<c$ and all three new primes exceed 283. Given $\beta=G/c=V'/V+d^2/(cV)$, the product bound for free primes compares $V$ with its least positive residue. This excludes 41,659 of the $\binom{64}{3}=41{,}664$ choices per seed. In four more choices $\lfloor1/\beta\rfloor+1$ equals a removed long-side prime. Omitting that possible first value closes all four because an exact four-replacement repair must change it. [Product bound and its rational gap test](odd-support-certificates.md#an-omitted-eligible-prime-in-every-remaining-branch)

In the one remaining case $F$ contains every prime through 283 outside $\{2,3,5,13\}$ together with $673,47791,318057683,16293364496580371$. Write $h=5724633556188872644412482652477$. The smallest new long-side prime $r$ satisfies **$h<r<2h$**. Indeed $\lfloor1/\beta\rfloor+1=h-59$, and the only prime in $[h-59,h]$ is the removed prime $h$. Applying the product bound with lower endpoint $2h$ excludes all larger values.

For each such $r$ put $A=Gr-c$ and $B=cr$. The two remaining primes must satisfy $(As-B)(At-B)=Ad^2+B^2$. There is a two-test alternative to factoring this integer. First test $s_0=\lfloor B/A\rfloor+1$ by division. For $s\ge s_0+1$ the product $st$ is strictly below $B$, so only the least positive residue of $d^2A^{-1}\bmod B$ is possible. Check the quadratic with this product and sum $(Ast-d^2)/B$. If the inverse fails to exist there is no solution, since any common factor of $A,B$ would have to divide $d^2$ while $\gcd(B,d)=1$ for eligible $r$. For either test verify $r<s<t$, the recovered prime $x=(Frst-d)/u$, distinctness, and both original identities.

For the uniform bound put $r_0=h+1$, $A_0=Gr_0-c$, $B_0=cr_0$ and $S=\lfloor B_0/A_0\rfloor+2$. As $r$ increases, $B/A$ decreases and $A,B$ increase. Hence $s_0+1\le S$ and $A(s_0+1)-B\ge A$. The decreasing-product formula above gives $st\le U=\lfloor S(B_0S+d^2)/A_0\rfloor$. Exact division gives $\lfloor10^9 U/B_0\rfloor=21{,}378{,}093$, hence $U<B_0\le B$. Testing the first million integers above $h$ found 14,219 primes. Each failed the first division and the second test had no admissible product. This leaves $h+10^6<r<2h$ before the upper interval and the second test are reduced below. Run `python code/size69_replacements.py` from the problem folder to reproduce these results. [Exact verifier](../code/size69_replacements.py)

### Checking the forced partners

The same retained primes give a search with the partner size unrestricted. Let $P=\{2,3,5,13,x\}$ and require the prime factors of $F$ above to lie in $Q$. A witness has $M(Q)=FV=d+ux$ with $V$ squarefree and coprime to $F$. Write $U=V'$. From $(FV)'=dx$ one gets $GV-cU=d^2$. With $R$ the least positive representative of $d^2G^{-1}\bmod c$, every possibility therefore has

$$
 V=R+ck,\qquad U=(GR-d^2)/c+Gk,\qquad
 x=(FR-d)/u+F^2 k,\qquad k\ge0 .
$$

The three constant terms are integers and $U>1$. All factors of $V$ exceed $c/G$ because $U/V<G/c$. The partner is odd and so is $U$, since $G,c$ are odd and $d$ is even. An odd squarefree $V$ has $U\equiv\omega(V)\pmod2$. For $j=\omega(V)$, the arithmetic and geometric means of its $j$ prime reciprocals give $V>(jc/G)^j$. For $0\le k\le14{,}884{,}040$ one has $V\le(5c/G)^5$. Thus $j$ must be one or three throughout this range, and $U>1$ excludes a single prime.

For the first 14,884,041 indices, enumerate triples of units $r,s,t$ modulo each of $64,81,5,13$, allowing repeated residues. Keep $k$ only if $rst\equiv V$ and $rs+rt+st\equiv U$ for some triple at every modulus. This leaves 244,882 indices. The factor-count congruence modulo 8 leaves 66,785. Fermat's necessary test $2^{x-1}\equiv1\pmod x$ leaves 986. For 634, $V$ has a common factor with the product of primes through $10^7$. Another 242 have an exhibited divisor $\ell$ with $1<\ell<c/G$. In 25 more $V$ is provably prime. These tests leave 85 composite values of $V$ for exact reconstruction. [Factor-count identity](bado-fixed-divisors.md#a-factor-count-test-at-every-size) · [Divisor certificates indexed by $k$](../results/size69-tail-divisors.json) · [Verifier](../code/size69_tail_window.py)

For the 85 composite values, the two ranges below cover 10,834 residue classes in 21,668 certified polynomial calculations. They give zero compatible divisors. Thus **every $k$ from zero through $14{,}884{,}040$ is excluded**. Run `python code/size69_tail_window.py` to reproduce the sieve and the exhaustive reconstruction. As a direct check on a completely factored partner, $k=111310$ gives five primes against 62. The original checker passes the forward identity and rejects the reverse, whose shortfall has 272 decimal digits.

#### Recovering a three-prime product from its derivative

Suppose $V=rst$ and $U=rs+rt+st$ for primes $r<s<t$. Let $L=\lfloor V/U\rfloor+1$, $H=\lfloor3V/U\rfloor$ and split at $S=\lfloor V/U\rfloor+2\cdot10^{14}$. Then $L\le r\le H$. Two ranges suffice.

- For $L\le r\le S$, use $w=V/r$. The integer $w$ divides $V$ and $w-U$ is divisible by $r=V/w$. For any integer center $C$, $r|w-C|=|V-Cr|$ has its upper bound at one of $L,S$.
- For $S<r\le H$, use $w=rs$. Again $w\mid V$ and $V/w=t$ divides $w-U$. Since $1/s+1/t=U/V-1/r$ and $t>s$, one has $rs\le2Vr^2/(Ur-V)$. This rational function decreases up to $2V/U$ and then increases. Its maximum on $[S+1,H]$ occurs at an endpoint.

In both cases $w$ is a product of two of the three primes. Choose a modulus $M$ coprime to $V$ from the small prime powers in the verifier. For each prime power $m\mid M$ used in the product, enumerate units $a,b\bmod m$ and compute $z=V/(ab)\bmod m$. Keep the class $ab\bmod m$ exactly when $ab+z(a+b)\equiv U\bmod m$. Combine the allowed classes modulo $M$. Each choice of pair from an actual triple appears.

In each class take a center $C$ in that class and write $w=C+Mj$. The two linear polynomials $j+CM^{-1}$ and $j+(C-U)M^{-1}$ vanish modulo $w$ and $V/w$, respectively. Here $M^{-1}$ is computed modulo $V$. In the first range, the endpoint inequalities bound $r|j|$ and give $L\le r\le S$. In the second range the upper bound on $w$ gives a bound on $|j|$. Apply the repository's weighted polynomial method in the first range and equal multiplicities for the two factors in the second. Its integer matrix identity, divisibility and strict coefficient bound certify that every admissible $j$ is an integer root of the recovered polynomial. The verifier fails explicitly if no polynomial certifies a range. The controls with $V=385,U=167$ recover $77=7\cdot11$ and $35=5\cdot7$ in the respective calculations. [Divisibility and norm proof](two-tail-height.md) · [Polynomial verifier](../code/size61_tail_lattice.py)

A proper divisor $a$ of $V$ also decides this three-prime case directly. One of $a,V/a$ must be a prime $\ell$. The other two primes have product $w=V/\ell$ and sum $z=(U-w)/\ell$. Require integral $z$ and a nonnegative square $z^2-4w$. Test both roots $(z\pm\sqrt{z^2-4w})/2$ for primality and distinctness, append them with $\ell$ to the retained factors, and pass both full lists to the witness checker. [Exact checker](../code/check_witness.py)

#### A 71-prime candidate

At $k=14{,}893{,}056$ the short-side prime and the factor-count congruence give a candidate requiring five factors of $V$. A divisor excludes it.

Run `python code/size69_tail_window.py --candidate 14893056` to print the full five-prime side $P$, the 158-digit $V$, and its required derivative $U$. The short-side prime $x$ has 303 digits and passes exact primality. The partner, if valid, consists of the 61 primes in $F$ and the five prime factors of $V$.

Each of the five factors $p$ must lie in the inclusive interval

$$
 27752660288878535599489109209123\ \le p\le\
 29535284131192413060261675112539 .
$$

Indeed the other four reciprocals have sum $U/V-1/p$ and product $p/V$. Their arithmetic and geometric means give $Up>V$ and $(Up-V)^4\ge256V^3p^5$. The function $(Uz-V)^4/z^5$ increases up to $5V/U$ and decreases thereafter. Exact substitution at the two endpoints and their outer neighbors proves the interval.

Exact division gives $\ell=2943005402223680356270972127\mid V$. This prime is below the lower endpoint. It also fails the derivative condition, since $(V/\ell-U)\bmod\ell=1158374008723375964976252894$. Either calculation excludes this candidate. The command above verifies the divisor directly. [Candidate generator and interval certificate](../code/size69_tail_window.py)

#### Remaining candidates through index 15084040

In the inclusive interval $14{,}884{,}041\le k\le15{,}084{,}040$, the mean bound excludes seven or more factors of $V$. The parity and factor-count tests leave three or five as the only possible counts. For each modulus $64,81,5,13$, start with the pair $(1,0)$. Appending a unit $p$ sends a product and cofactor sum $(a,b)$ to $(ap,bp+a)$ modulo that modulus. Retain an index only if $(V,U)$ is reachable at its required count for all four moduli. This test allows every ordering and repeated residues.

Of the 200,000 indices, 13,210 pass these local conditions, oddness, coprimality with $d$ and the factor-count test. Of these, 188 pass the base-2 Fermat test for $x$. A factor through $10^7$ excludes 128, a prime $V$ excludes five, and 42 further indices have a recorded divisor $1<\ell<c/G$. The remaining 13 indices all require five factors and have a proven prime $x$. [Exact divisors by index](../results/size69-tail-divisors.json) · [Verifier](../code/size69_tail_window.py)

~~~text
14908272  14944816  14949112  14960200  14965600  15003912  15015408
15018736  15023016  15023472  15029352  15034200  15067152
~~~

Run `python code/size69_tail_window.py --candidate 14908272` from the problem folder, substituting any listed index. Factor $V$. Each prime factor $p$ must occur once, satisfy $V/p\equiv U\pmod p$, and pass the mean inequality above with this candidate's own $V,U$. If five distinct primes remain with cofactor sum $U$, append them to the 61 retained primes of $F$ and run the exact checker on the full lists. The first unresolved index for these retained primes is **14,908,272**. [Exact checker](../code/check_witness.py)

### Bounds for the smallest replacement prime

For an actual four-replacement repair, the excluded progression indices give $V\ge V_{\min}=R+14{,}893{,}056c$ and $x=(FV-d)/u>1.32\cdot10^{302}$. For $r\ge L=h+3\cdot10^{19}$ the only possible second prime is **$s=\lfloor cr/(Gr-c)\rfloor+1$**. Indeed the preceding product bound at $L$ gives $S=\lfloor cL/(GL-c)\rfloor+2$ and $st\le S(cL S+d^2)/(GL-c)$ for every larger $r$ and $s\ge s_0+1$. Exact division gives $2h\lfloor S(cL S+d^2)/(GL-c)\rfloor<V_{\min}$, contradicting $V=rst$.

The entire interval **$2h-10^{19}\le r<2h$** is also excluded. For $r\in[L,H]$ let $K=Grs-c(r+s)>0$, so $Kt=crs+d^2$. Since $s<t$ and $s>d^2$, one has $(Gr-c)s\le2cr$. Consequently $rs\le W=H\lfloor2cL/(GL-c)\rfloor$ and $K\le K_0=\lfloor(cW+d^2)W/V_{\min}\rfloor$. The function $\phi(z)=z+cz/(Gz-c)$ is convex on $z>c/G$ and attains its minimum $4c/G$ at $z=2c/G$. Every even sum $T=r+s=\phi(r)+K/(Gr-c)$ therefore satisfies

$$
 4c/G<T\le \max(\phi(L),\phi(H))+K_0/(GL-c).
$$

For each $T$ put $D=T(GT-4c)$ and $j=(s-r)/2$. Check all positive integer squares with $D-4K_0\le4Gj^2<D$. Such a gap gives $r=T/2-j,s=T/2+j$ and a single division recovers $t$. With $L=2h-10^{19}$ and $H=2h-1$, all 8,734,184 even sums have empty square intervals. The verifier also recovers the planted triple $(5,7,11)$ for $G=131,c=302,d^2=1$. In the original four-replacement case the remaining range is **$h+10^6<r<2h-10^{19}$**, with at most two tests per prime below $h+3\cdot10^{19}$ and one at or above it. [Exact verifier](../code/size69_tail_window.py)

## Extending a one-way match

Let $a,b$ be the products of a disjoint one-way match with $a'=b$. The reciprocal product is $b'/a$. A seed above 1 permits no extension by adding primes, since both reciprocal sums increase weakly. For a seed below 1 put $\gamma=a-b'>0$. Write $u,v$ for the products of the primes added to its two sides. The original identities for $au,bv$ are equivalent to

$$
 h=u'/b\in\mathbb Z,\qquad v=u+ah,\qquad b v'=\gamma v-a^2h.
$$

Thus a proposed squarefree $u>1$ determines $v$ before factorization. Verify the new prime sets are disjoint from each other and from the seed, then test the last identity. If $u=1$, the forward identity forces $v=1$. For $u>1$ the equations give two exact necessary conditions

$$
 \gcd(b^2,u')=b\gcd(b,\gamma),\qquad \gcd(a^2,v')=\gcd(a^2,\gamma).
$$

Indeed $ab'h\equiv\gamma u\bmod b$ and $ab'u$ is coprime to $b$. Also $b v'\equiv\gamma v\bmod a^2$, with $b,v$ units there. A single new prime on the $a$ side is impossible because its derivative is 1. When adding two primes $r<s$ on that side, $u'=r+s$ and the first congruence gives

$$ s\equiv-r-b\gamma r^2(ab')^{-1}\pmod{b^2}. $$

In the first 69-prime example, $\gcd(a^2,\gamma)=390^2$ and $\gcd(b,\gamma)=b/\max Q$. Every extension therefore needs **at least two new primes on each side**. Positivity of the two new reciprocal sums implies that every new prime on the $a$ side exceeds $ab'/(b\gamma)>3.97\cdot10^{116}$ and every new prime on the $b$ side exceeds $b/\gamma>4.90\cdot10^{116}$. With precisely two new primes $r<s$ on the $a$ side, their sum is even and divisible by the odd integer $b\gcd(b,\gamma)$. Hence **$s>b\gcd(b,\gamma)>9.90\cdot10^{725}$**, allowing any number of new primes on the other side.

If two new primes $t<z$ are added to the $b$ side as well, then $tz=v>u=rs$ gives $z>r$. Set $t_0=\lfloor b/\gamma\rfloor+1$. Since $\sigma(v)<\gamma/b$, we have $t\ge t_0$. The last extension identity yields

$$
 0<\gamma/b-1/t_0
 \le\gamma/b-1/t
 =\frac{a^2(r+s)}{b^2 v}+\frac1z
 <\frac{1+2(a/b)^2}{r}.
$$

For this seed, **$r<10^{234}$**. For a fixed $r$, put $d=ar$, $d'=br+a$, $K=bd-b'd'$ and $T=bd'$. Eliminating $s$ gives $(Kt-T)z=Tt+d^2$. For $t\le z$, the upper bound on $tz$ and its least residue $d^2K^{-1}\bmod T$ are obtained by the same calculation as for the common prefix above. The first 65,536 consecutive integers strictly above $ab'/(b\gamma)$ give 59,142 sharing a prime with the seed. At every one of the other 6,394, the product upper bound is below its required residue. This excludes every completion in that interval with the three other new primes unrestricted. [Seed lists](../results/size69-near-matches.json) · [Exact certificate](../code/bado_progression_mass.py)

### All four new primes

For the saved seed below 1, no extension by exactly two primes on each side exists at any height. Write $u=rs$, $v=tz$, with $r<s$, $t<z$, and put $G=\gcd(b,\gamma)$, $M=bG$, $h=b\gamma$. We have $s>M$ and $r<10^{234}$ by the bounds above. Define

$$ \alpha=b/\gamma,\quad \beta=ab'/h,\quad C=a^2/\gamma^2,\quad
   K=h r t-b^2r-ab't-ab . $$

The opposite-tail equations for the two members $ar$ and $bt$ give
$K>0$ and $Ks=(bt)^2+ar(b't+b)$. Also
$(r-\beta)(t-\alpha)=C+K/h$. Write $i=r-\lfloor\beta\rfloor$ and $j=t-\lfloor\alpha\rfloor$. Both are positive integers.

To obtain an initial bound $K<h$, write $k_r=h(r-\beta)$ and $T_r=b(br+a)$. Then $(k_r t-T_r)z=T_r t+(ar)^2$ and $z\ge t$, so
$t\le2T_r/k_r+ar/\sqrt{k_r}$. The ratio $T_r/k_r=\alpha+C/(r-\beta)$ decreases with $r$. At $r_0=\lfloor\beta\rfloor+1$ the certificate checks $2T_{r_0}/k_{r_0}<10^{235}$ and $(a10^{234})^2<10^{588}k_{r_0}$. Hence $t<10^{295}$. Substituting this, $r<10^{234}$ and $s>M$ in $Ks$ gives $K<h$.

For $1\le i\le10^{47}$ there is a stronger lower bound on $s$. Set $\ell=b/G$ and $\theta=-(\gamma/G)(ab')^{-1}\pmod\ell$. The congruence for $s$ above gives $w=(r+s)/M\equiv\theta r^2\bmod\ell$. Write $m=\lfloor\beta\rfloor$. An integer linear combination excludes the entire box
$1\le i\le10^{47}$, $1\le y\le10^{94}$, $1\le w\le10^{100}$ from the congruence
$w\equiv\theta(m^2+2mi+y)\pmod\ell$. This includes $y=i^2$. Thus $s>M10^{100}-10^{234}$ in this range.

For each interval $I\le i\le J$ starting at 1, double its lower endpoint to produce the next interval, splitting also at $10^{47}$ and the upper bound on $r$. Since $0<K<h$, the hyperbola identity confines $j$ between the outward integer endpoints obtained from $\alpha+C/(m+J-\beta)$ and $\alpha+(C+1)/(m+I-\beta)$ after subtracting $n=\lfloor\alpha\rfloor$. Intersect with $j\ge1$. Using the upper endpoints for $r,t$ in $Ks$ and the applicable lower bound for $s$ gives $K\le K_0$. Two intervals are already empty. In the other **777 intervals**, put $F=b^2-hn$, $E=ab'-hm$ and $D=ab+b^2m+ab'n-hmn$. A necessary congruence is

$$ K\equiv -Fi-Ej-D\pmod h,\qquad 1\le K\le K_0. $$

Every one of the 777 boxes admits a separating integer linear combination. In general, for $z\equiv A x+B y+C_0\pmod N$, choose integers $p,q,w$ with $p+wA\equiv q+wB\equiv0\pmod N$. The form $px+qy+w(z-C_0)$ must be a multiple of $N$. Its exact minimum and maximum on an integer box come from the endpoints of the three intervals. In each box the verifier finds a form whose interval contains **no** multiple of $N$. It finds short forms by reducing the rows $(N,0,0),(0,N,0),(-A,-B,1)$ after scaling the columns by their box widths. It independently checks the divisibility of the row coefficients and both integer endpoints. A box containing a prescribed solution to the first congruence checks the offset. [Verifier](../code/bado_progression_mass.py)

Consequently an extension of this 69-prime seed needs at least **74 primes in total**. At 74 primes the only remaining extension has three new primes on the five-prime side and two on its partner. The partner remains odd, so its final cardinality is even.

### A finite search for the 74-prime extension

Write $r<s<w$ for the three added primes on the five-prime side and $t<z$ for the two on its partner. The first two choices suffice to reconstruct all the others. For this seed they satisfy

$ \frac{ab'}{b\gamma}<r<1.31\cdot10^{234},\qquad
   \max\left(r,\frac{ab'r}{b\gamma r-ab'}\right)<s<10^{715}. $

For each such pair of fresh primes put $d=ars$, $u=d'=brs+a(r+s)$, $H=bd-b'u$ and $T=bu$. The remaining identities are $d+uw=btz$ and $dw=b'tz+b(t+z)$. Eliminating $w$ gives $Htz=T(t+z)+d^2$, so $H>0$, which gives the second lower bound for $s$. Both $Ht-T$ and $Hz-T$ are positive. Enumerate the positive divisors $\lambda\le\sqrt{N}$ of $N=T^2+Hd^2$. From each factor pair recover

$ t=(T+\lambda)/H,\qquad z=(T+N/\lambda)/H,\qquad w=(btz-d)/u. $

Keep only exact integer divisions, $t<z$, $s<w$ and distinct new primes disjoint from the seed. The factorization $(Ht-T)(Hz-T)=N$ covers every possible completion for fixed $r,s$. Pass any result to the witness checker. The ranges for $r,s$ remain open. [Seed lists](../results/size69-near-matches.json) · [Checker](../code/check_witness.py)

For the upper endpoints, $tz>rsw$ implies $z>s$. Let $L$ be the reciprocal sum already on the five-prime side, $g=1/L-b'/b$, and let the $k$ remaining primes on that side start at $p$. Their reciprocal sum $S$ is at most $k/p$. A completion gives $g=1/t+1/z+S/[L(L+S)]$. With $t_*=\lfloor1/g\rfloor+1\le t$ and $z>p$ this gives

$ 0<g-1/t_*\le g-1/t<(1+k(a/b)^2)/p. $

For $L=b/a$, $k=3$ this gives the displayed bound for $r$. After fixing $r$ take $L=(br+a)/(ar)$, $k=2$, $p=s$, $k_r=b\gamma r-ab'$ and $T_r=b(br+a)$. Then $g=k_r/T_r>0$ and $t_*=\lfloor\alpha+C/(r-\beta)\rfloor+1$, with $\alpha,\beta,C$ defined above. If $s\ge10^{715}$, the positive integer $E=k_rt_*-T_r$ satisfies $E\le(1+2(a/b)^2)T_rt_*/10^{715}$. Its polynomial in $r,t_*$ is exactly the earlier polynomial $K$ in $r,t$.

On each dyadic interval for $r-\lfloor\beta\rfloor$ use the largest $r$ and the smallest $r$ to bound $T_r$ and $t_*$ above, respectively. The resulting integer upper bound $E_0$ is always below $h=b\gamma$. The identity $(r-\beta)(t_*-\alpha)=C+E/h$ bounds the interval for $t_*$. Two intervals are empty. In each of the other 776, a checked integer linear form excludes $1\le E\le E_0$ by the same congruence as in the four-prime proof. [Exact bound checks](../code/bado_progression_mass.py)

## Distribution along the saved progressions

For each row, let $d$ be the product of its four core primes, $u=d'$, and $D_0$ the product of the other 17 primes through 73. Let $b$ be its recorded class modulo $W=8D_0^2$. Select primes $x\le X$ with $x\equiv b\bmod W$ and put $e=d+ux$. Each $p\mid D_0$ divides $e$ exactly once, as the records verify. Also $e$ is odd, $\gcd(e,u)=1$, and $\gcd(e,d)=1$ for $x>\max_{p\mid d}p$. The factor $x$ is coprime to $e$ then. For squarefree $e$, all its factors are smaller than $x$ for sufficiently large $x$, since $D_0>u$ and each factor outside $D_0$ is at most $e/D_0$. Thus these products give prime lists of the required ordering with $A(P)=M(Q)$. [All 335 records](../results/size61-progressions.jsonl)

Write $\sigma(e)=\sum_{p\mid e}1/p$. Among these prime $x$, the limiting proportion for which $e$ is squarefree is the positive product

$$
 \prod_{p\nmid Wdu}\left(1-\frac{1}{p(p-1)}\right).
$$

Conditioned on squarefree $e$, the limiting distribution of $\sigma(e)$ is that of

$$
 \sigma(D_0)+\sum_{p\nmid Wdu}\frac{B_p}{p},\qquad
 \Pr(B_p=1)=\lambda_p=\frac{p-1}{p(p-1)-1},
$$

where the $B_p$ are independent Bernoulli variables. For any fixed finite list of eligible primes, the prime number theorem for arithmetic progressions and the Chinese remainder theorem give independence of their residue classes. Among units modulo $p^2$, one class has $p^2\mid e$ and $p-1$ classes have $p\parallel e$. Thus the unconditioned probabilities are $1/[p(p-1)]$ and $1/p$, respectively. Removing the square-divisible class gives $\lambda_p$.

For completeness, passage to all primes requires two tail bounds. With $W,d,u$ fixed, divide the counts by $\pi(X;W,b)\sim X/(\varphi(W)\log X)$. For $H<p\le X^{1/8}$, Brun–Titchmarsh modulo $Wp^2$ bounds the relative count for $p^2\mid e$ by $O(1/[p(p-1)])$. For $X^{1/8}<p\le\sqrt{d+uX}$, even counting integers gives $O_{d,u,W}(X^{7/8}+\sqrt X)$ in total by summing $X/(Wp^2)+1$. For the reciprocal mass use Brun–Titchmarsh modulo $Wp$ up to $X^{1/4}$. The expected contribution from $H<p\le X^{1/4}$ is $O(\sum_{p>H}1/[p(p-1)])$. Each $e\le d+uX$ has at most four factors above $X^{1/4}$ for sufficiently large $X$, so their contribution tends to zero uniformly. Taking $X\to\infty$ and then $H\to\infty$ gives the squarefree density and the conditional limit. The infinite random sum converges since its expectation is finite. [Rudnick, prime number theorem for progressions and Theorem 2.1](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/BrunTitchmarsh.pdf)

The limiting distribution has no atoms. Distinct finite subsets of eligible primes have distinct reciprocal sums, as multiplication by their common squarefree denominator shows modulo each prime. Even after fixing the tail, the largest possible probability of a specified value is at most $\prod_{p\le H,\ p\nmid Wdu}(1-\lambda_p)$. This tends to zero by divergence of the prime reciprocal sum. The support is the full interval $[\sigma(D_0),\infty)$. The eligible reciprocals tend to zero and have divergent sum, so a finite subset can put its mass inside any prescribed open interval of positive extra mass. Take $H$ large, prescribe these inclusions and all other exclusions through $H$, and use Markov’s inequality on the independent remaining tail. There is positive probability of staying inside the chosen interval.

Across the 335 cores the gap $\delta=d/u-\sigma(D_0)$ ranges from approximately $0.243435$ at $\{2,3,7,41\}$ to $0.617589$ at $\{2,59,61,71\}$. At squarefree $e$ one has

$$
 \frac{e'-dx}{e}=\sigma(e)-\frac d u+\frac{d^2}{ue},
 \qquad J-1=\left(\frac ud+\frac1x\right)\frac{e'-dx}{e}.
$$

The target lies inside the support and all interval boundaries have zero mass. This proves the positive densities on both sides of equality. The exact equalities have limiting density zero. No size-61 case remains among the 335 rows. At unrestricted partner cardinality these arguments leave the existence question open on each row. The distribution permits the partner's cardinality to vary, while the explicit examples both have 64 partner primes.

One can also prescribe arbitrarily many additional partner primes and impose their local prime-square checks. Choose distinct $p\nmid Wdu$ large enough that their total reciprocal mass stays below $\delta$. Impose $x\equiv-d(u-pd)^{-1}\bmod p^2$ at each. Then $e/p\equiv dx\not\equiv0\bmod p$, and for squarefree $e$ this gives $p^2\mid e(e'-dx)$. Apply the same argument to the enlarged fixed modulus. The residual gap is positive, so both one-sided conclusions still hold.

## Which cores can approach equality at arbitrary sizes

Fix **any** squarefree $d>1$, let $u=d'$, and let $P$ consist of the primes of $d$ and an additional prime $x$. Put $e=d+ux$ and require that $e$ be squarefree, with prime divisors $Q$, and that $x$ be the largest prime in the two lists. These hypotheses give the forward identity automatically. Define $a=1/2$ when both $d$ and $u$ are odd, and $a=0$ otherwise. The set of limiting values of the reciprocal product $J$ as $x\to\infty$ is exactly

$$
 \left[\,\frac ud\,a,\ \infty\,\right).
$$

Every open subinterval of its interior occurs with positive limiting density among prime $x$. Consequently both one-sided approximations to 1 exist for every core except those with **$d,u$ odd and $u>2d$**. For each exceptional core the entire prime progression is excluded at all sizes. In fact $e$ must be even, and $J\ge (u/d+1/x)/2>u/(2d)>1$. Equality $u=2d$ is impossible since $\gcd(d,u)=1$. An example of the excluded class is the product of the first 1,413 odd primes. Its derivative is odd and the sum of those prime reciprocals exceeds 2. [Exact odd-prime mass bounds](odd-support-certificates.md)

To obtain the limit, for odd $x$ the prime 2 is absent from $e$ whenever $du$ is even. If $du$ is odd, squarefreeness at 2 selects the single odd class of $x\bmod4$ giving $e\equiv2\bmod4$. For every odd $p\nmid du$ the same counting and tail bounds as above apply with this fixed modulus of 2 or 4. Thus the squarefree density among primes is $(1-a)\prod_{p>2,\ p\nmid du}(1-1/[p(p-1)])>0$. Conditional on squarefreeness, the mass has the non-atomic limiting law $a+\sum_{p>2,\ p\nmid du}B_p/p$ and support $[a,\infty)$. Multiplication by $u/d+1/x$ gives the asserted support for $J$.

The ordering of $x$ changes a set of relative density zero. Indeed, for every fixed $k$, the proportion of squarefree partners with at most $k$ factors tends to zero. The independent Bernoulli count through $H$ has divergent mean as $H\to\infty$, and variance at most its mean. Apply Chebyshev’s inequality to this finite count and then let $H$ grow. If $q\mid e$ and $q\ge x>d$, the integer $e/q$ is at most $u$, which forces $\omega(e)\le 1+\log_2 u$. Thus almost every squarefree partner has all factors below $x$. Distinctness and coprimality also hold for $x$ exceeding the primes of $d$.

The primes in *both* lists can also exceed any prescribed $Y$, and both lists can exceed any prescribed cardinality. Choose $d$ with sufficiently many distinct odd prime factors above $Y$, taking an even number so that $u$ is even and $e$ is odd. For each odd $p\le Y$ coprime to $du$, take a nonzero class of $x\bmod p$ different from $-d/u$. There is at least one such class for every $p\ge3$. The other primes through $Y$ already cannot divide $e$ for large $x$. The combined progression has positive prime density, the remaining Bernoulli sum has full support $[0,\infty)$, and bounded partner cardinality has density zero. On this progression both one-sided intervals occur with the forward identity exact. Bado's Theorem 11.2 gives the unrestricted approximation above 1 with all primes exceeding $Y$. [Bado, Section 11](https://www.researchgate.net/publication/404719794_STRUCTURAL_CONSTRAINTS_FOR_AN_ERDOS_UNIT-FRACTION_PROBLEM_OVER_PRIMES)

## Upper bounds for near equality

Let $X\to\infty$. Conditional on $e$ squarefree, the limiting proportion with $(e'-dx)/e\ge-10^{-3}$ is **less than $10^{-76}$** on every progression. At $\{2,59,61,71\}$ it is **less than $10^{-1548}$**. The proportion includes every exact witness on its progression. These bounds quantify how rare close approaches are in a sample of prime $x$.

For $s>0$, the exponential Markov inequality bounds the log probability by

$$
 -s(\delta-10^{-3})+
 \sum_{p\nmid Wdu}\log\!\left(1+\lambda_p(\exp(s/p)-1)\right).
$$

For an upper bound, include every prime $p>73$. With $H=10^5$ and $s\le28000$, the tail over $p>H$ is at most $4s/H$, since $\lambda_p\le2/p$, $\exp(s/p)-1\le2s/p$, and $\sum_{n>H}n^{-2}\le1/H$. Use the smallest $\delta$ and $s=1600$ for the uniform result, and the largest $\delta$ and $s=28000$ for the second. The upper bounds on the base-10 logarithms are less than $-76.1067$ and $-1548.9007$ respectively, using outward-rounded interval arithmetic. [Numerical certificate and example verification](../code/bado_progression_mass.py)

Run from the problem folder with Python and python-flint.

~~~sh
python code/bado_progression_mass.py
~~~

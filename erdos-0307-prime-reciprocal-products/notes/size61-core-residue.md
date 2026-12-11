# Recovering the 59-prime base from the shorter side

This is an independent check on four families in the completed $13+48$ search. Write the members as $ax$ and $bq$, with $x>q>10^6$ and $D=ab$. In these families the twelve factors of $a$ start with 2, 3 and one of $7,11,13,17$. The 50,108 possible products $D$ come from the first 59 primes by replacing at most five. Write $D=D_0I/O$, where $D_0=\Pi_{59}$, $I$ is the product of the inserted primes and $O$ the product of the omitted primes. Empty products are 1. [Complete split and fourth-prime checks](size61-high-short-sides.md#completing-thirteen-against-48)

The common divisor of all the bases is $H=\Pi_{39}$, the product of the primes through 167. Let $J=H/\gcd(H,a)$, so $J\mid b$. For each $p\mid J$, reduce the equation $(D-a'b')q=a^2+ba'$ modulo $p$. Since $D'=a'b+ab'$, this gives

$$q a' D'\equiv -a^3\pmod p.$$

Also $D'\equiv D/p\equiv (D_0/p)I/O\equiv D_0'I/O\pmod p$. Thus $a'$ is coprime to $J$. It is already coprime to $a$ by squarefreeness, so $\gcd(a',H)=1$ is necessary. The single residue

$$r\equiv -a^3(a'D_0')^{-1}\pmod J,\qquad 0\le r<J,$$

satisfies $rO\equiv qI\pmod J$. The short core determines $r$ before a base is chosen.

## Up to $q=4\cdot10^{19}$

Across all bases, $I\le I_{\max}=2{,}739{,}665{,}401{,}859$ and $O\le O_{\max}=1{,}364{,}866{,}617{,}593$. Set $T=4\cdot10^{19}$ and $N=T I_{\max}$. The shared part of $a$ is at most $2\cdot3\cdot17$ times the product of the nine largest primes through 167. Exact multiplication gives $2NO_{\max}<J$ uniformly.

If $q\le T$, let $k=(rO-qI)/J$. The numerator $qI$ and denominator $O$ are coprime, so $k/O$ is reduced. Its distance from $r/J$ is $qI/(JO)<1/(2O O_{\max})$. Every other reduced fraction with denominator at most $O_{\max}$ is at distance at least $1/(O O_{\max})$ from $k/O$. Hence the nearest such fraction to $r/J$ recovers $O$ and $qI=rO-kJ$ exactly. Taking the gcd of $qI$ with the product of the eligible primes above 277 gives $I$, because $q$ exceeds every one of them. This recovers at most one $D,q$ per proposed short core.

## All larger $q$

Write $s=a'/a$ and $S=D'/D$. The original identities imply

$$0<s+1/s-S=1/q+1/(x s(s+1/x))<3/q,$$

since $s>0.951$ and $x>q$. For $q>T$ the only possible bases have $S$ within $3/T$ below $s+1/s$. Sort $\lfloor 2^{96} S\rfloor$ over all bases once. Search from $\lfloor 2^{96}(s+1/s)\rfloor-\lceil3\cdot2^{96}/T\rceil$ through $\lfloor 2^{96}(s+1/s)\rfloor$, including both endpoints. Both methods send any recovered base containing $a$ to the two original exact tail divisions and the forced-partner witness checker.

The enumeration rounds reciprocal bounds outwards. For each four-prime prefix it visits all choices of eight larger ordinary primes up to the requested limit. A sum of twelve floored weights loses fewer than twelve units. Products, derivatives and the final mass inequalities are exact. Three planted reduced fractions check the reconstruction, including the maximum permitted numerator and denominator. [Verifier](../code/size61_core_residue.py)

| Third prime | Twelve-prime cores with largest at most 167 | Passing mass and coprimality | Bases recovered through $T$ | Mass matches above $T$ |
|---:|---:|---:|---:|---:|
| 7 | 70,439,500 | 205 | 0 | 0 |
| 11 | 52,157,326 | 3,223,217 | 0 | 0 |
| 13 | 37,749,910 | 5,113,220 | 0 | 0 |
| 17 | 26,005,825 | 6,900,838 | 0 | 0 |

Thus the twelve ordinary primes on a thirteen-prime side must include a prime **at least 173**. The row for 7 also checks a sector that the whole-prefix search independently excluded. Direct enumeration on twelve small prime pools reproduced all 79,133 products and derivatives retained by the mass recursion.

~~~sh
python code/size61_core_residue.py --through 167
~~~

The optional `--third 7`, `--third 11`, `--third 13` and `--third 17` arguments divide the search into disjoint families.

## At most two bases for each fourteen-prime core

At $15+46$ with the largest primes on opposite sides, write the products as $ax$ and $bq$ with $x>q>10^6$. The fourteen primes in $a$ include 2 and exactly one of 3 and 5. The 59 ordinary primes have product $D=ab$ and reciprocal sum $S=D'/D>2$. There are 49,961 such bases. Their common divisor is still $H=\Pi_{39}$ and the same $I_{\max},O_{\max}$ above apply. In both cases the ordinary product satisfies $a\le C=34{,}470{,}941{,}141{,}345{,}873{,}629{,}402{,}239{,}710$. [Product bounds](size61-prefix-interval.md#upper-bounds-when-the-two-largest-primes-are-on-opposite-sides) · [Ordinary-mass proof](size61-prefix-interval.md#the-59-smaller-primes-must-already-have-reciprocal-sum-above-two)

Set $T=10^{12}$. As above, discard $a$ if $\gcd(a',H)>1$. Otherwise $J=H/\gcd(H,a)\ge H/C$, so $2TI_{\max}O_{\max}C<H$ gives $2TI_{\max}O_{\max}<J$. When $q\le T$, nearest-fraction reconstruction of $r/J$ therefore returns at most one pair $(qI,O)$ and hence at most one base. This uses the same congruence $rO\equiv qI\bmod J$ as for the twelve-prime core.

When $q>T$, set $s=a'/a$. The identity above gives $s+1/s-3/T<S<s+1/s$. Sort the 49,961 integers $\lfloor2^{96}S\rfloor$. The verifier checks that **every adjacent difference exceeds** $\lceil3\cdot2^{96}/T\rceil$. Thus even the outward-rounded search interval contains at most one base. Combining both ranges leaves **at most two bases per proposed fourteen-prime core at every height**. For either candidate, require $a\mid D$, perform the two exact tail divisions, and check the resulting prime sets against both original identities.

| Second short-side prime | Fourteen-prime cores with largest at most 127 | Passing mass, product and coprimality | Bases recovered through $T$ | Mass matches above $T$ | Witnesses |
|---:|---:|---:|---:|---:|---:|
| 3 | 30,421,755 | 424,459 | 0 | 36 | 0 |
| 5 | 30,127,825 | 4,419,273 | 0 | 681 | 0 |

The counts cover all admissible third primes. Consequently, with opposite tails the largest ordinary prime of the fifteen-prime side is **at least 131**. For the starting triple $(2,3,37)$ alone, extending the limit to 149 checked 1,352,078 cores. Of the 517,758 passing the initial tests, none recovered a base through $T$. The 153 mass matches above $T$ gave zero witnesses. The later full-height search closes this triple in both placements. [Complete prefix counts](size61-fifteen-sixteen.md#the-third-prime-on-the-fifteen-prime-side) · [Exact verifier](../code/size61_core_residue.py) · [Direct subset check](../code/test_size61_prefix_interval.py)

~~~sh
python code/size61_core_residue.py --fifteen 3 --through 127
python code/size61_core_residue.py --fifteen 5 --through 127
python code/size61_core_residue.py --fifteen 3 --third 37 --through 149
~~~

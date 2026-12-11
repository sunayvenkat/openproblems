# A large prime on each side

At every cardinality, **each member of an Erdős #307 witness contains a prime at least 223**. The calculation excludes every member supported on the 47 primes through 211. The other member may contain arbitrarily large primes. The inputs to the calculation are the lower bounds of 61 primes in the union and $10^{61}$ for each member product. [Cardinality result](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex) · [Product bound](member-height.md) · [Exact verifier](../code/smooth_member.py)

Write $\sigma(m)=m'/m=\sum_{p\mid m}1/p$ for squarefree $m$, with $\sigma(1)=0$. If the product on one side is $m$, the opposite product must be $n=m'$. It remains to decide whether $n$ is squarefree and $n'=m$.

In Bado’s equation $d'e'=d(e-d)$, an admissible largest prime $x=e'/d$ would give the two members $dx$ and $e$. Thus the result excludes every such pair in which all prime factors of $e$ are at most 211, irrespective of $d$ and $x$. [Bado’s reduction](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

## Covering every choice on one side

Assume all primes of $m$ are at most $y$. Assign each prime through 23 to $m$, to $n$, or to neither. Denote the first two assigned products by $a,b$. Let $M$ be the primes in $(23,y]$, let $U=\prod_{p\in M}p$, and put $S=\sigma(a)+\sigma(U)$. Suppose $r$ middle primes belong to $n$, and let $F_r$ be the product of the first $r$ primes of $M$. Then
$$
 m\le aU/F_r,\qquad
 \prod_{\substack{q\mid n\\q>y}}q
 \le \frac{aUS}{bF_r^2}.
$$
Indeed, each of those $r$ middle primes is unavailable to $m$ and divides $n$. Also $n=m\sigma(m)\le m S$.

Take the longest initial list of primes above $y$ whose product fits the last bound. Its length $k$ and reciprocal sum $C$ bound the count and mass of the outside primes. The union can have at most $\omega(a)+\omega(b)+|M|+k$ elements. If the $r$ middle primes of $n$ have reciprocal sum $f$, then
$$
 1=\sigma(m)\sigma(n)\le (S-f)(\sigma(b)+C+f).
$$
The sums of the $r$ smallest and $r$ largest reciprocals in $M$ bracket $f$. Maximizing this quadratic on that interval and checking the two height and count bounds decides which assignments need further examination. All reciprocals in this step use a common integer denominator.

For a surviving assignment write $m=aU/w$, where $w$ is the product of the middle primes omitted from $m$. A witness with $b\mid n$ has $\sigma(m)\equiv b/b'\pmod{b^2}$. For $b=1$ the congruence is vacuous. For $b>1$, writing $n=bt$ gives $\sigma(m)=b/(b'+b\sigma(t))$, and $b'$ is a unit at every prime of $b$. Thus the omitted primes must satisfy
$$
 \sum_{p\mid w}U/p \equiv U\bigl(\sigma(a)+\sigma(U)-b/b'\bigr)\pmod{b^2},
 \qquad w\le\left\lfloor\frac{aU}{10^{61}+1}\right\rfloor .
$$
Split $M$ into two halves, tabulate their subset products and sums, and match the two required residues. This enumerates every possible $m$ for the assignment. Different assignments can test the same member.

## Deciding the reverse identity

For each enumerated $m$, compute $n=m'$ exactly. Let $G$ be the product of all primes through 997 and $g=\gcd(n,G)$. A squarefree $n$ with $n'=m$ must satisfy
$$
                 (G/g)m\equiv (n/g)G'\pmod g .
$$
In fact $m\equiv(n/g)g'\pmod g$ and $G'\equiv(G/g)g'\pmod g$. These tests include every prime of $g$ at once. If a prime of $g$ is repeated in $n$, the displayed congruence fails there because $m$ is coprime to $n=m'$.

Put $t=n/g$. Every remaining prime of a squarefree $n$ exceeds 997. It has at most $j=\lfloor\lfloor\log_2 t\rfloor/9\rfloor$ remaining factors because $997>2^9$. Their mass is at most $j/997$. Thus a necessary condition is
$$
 m/n\le g'/g+j/997 .
$$
The same count gives an upper bound on the union cardinality. The table counts matches before these final product, congruence, cardinality and mass tests.

| Upper limit $y$ on the primes of one side | Small-prime assignments | Modular matches | Remaining after the reverse tests |
|---:|---:|---:|---:|
| 167 | 92 | 3 | 0 |
| 191 | 231 | 98,620 | 0 |
| 193 | 256 | 1,068,885 | 0 |
| 199 | 335 | 36,526,829 | 0 |
| 211 | 379 | 155,681,664 | 0 |

A second count at 211 used exact fractions for the mass bounds and combined the individual residues $q\bmod q^2$ for the primes of $b$ by the Chinese remainder theorem. It split the middle primes into contiguous halves, recorded the reciprocals of the selected primes, and counted product pairs by binary search. It reproduced all **379** assignments and **155,681,664** modular matches.

An independent direct enumeration through 173 removed primes from the full product one at a time. It examined all **174,207** products exceeding $10^{61}$. Trial division through 997 and the reciprocal sum of the smallest possible remaining primes excluded every partner. A separate small test compares the two-half search against direct enumeration, including nonempty sets that pass the modular conditions. [Tests](../code/test_smooth_member.py)

Run from the problem folder with `python code/smooth_member.py 211`. The computations in the table finish using Python's standard library.

## Recovering an unknown part from opposite primes

There is a size-independent completion test behind the residue calculation. Suppose $a$ is a known subproduct of $m$, $b>1$ is a known subproduct of its partner, and $J$ is a squarefree product of optional primes coprime to $ab$. Write $m=afv$, where $f\mid J$ and $\gcd(v,abJ)=1$. Let $V$ be an upper bound for $v$ and $h$ an upper bound for $\sigma(v)$. Denote by $c$ the least nonnegative residue of $J(b/b'-\sigma(a))$ modulo $b^2$. Every completion gives
$$
 J(\sigma(f)+\sigma(v))=t/v,\qquad
 t\equiv cv\pmod{b^2},\qquad 0\le t/v\le H=J'+Jh.
$$
The displayed fraction is in lowest terms. Modulo each prime of $v$, only its own cofactor term in $t$ survives. Similarly, among the primes of $J$ precisely those in $f$ fail to divide $t$. Hence $f=J/\gcd(J,t)$.

The reduced fraction $(cv-t)/(b^2v)$ has denominator $v$ and belongs to the interval $[c/b^2-H/b^2,c/b^2]$. Two distinct reduced fractions of denominators at most $V$ are at least $1/V^2$ apart. Consequently at most $1+\lfloor HV^2/b^2\rfloor$ members can pass. This bound holds for every pair of cardinalities. If $2HV^2<b^2$, the closest fraction to $c/b^2$ with denominator at most $V$ recovers any completion. For a recovered $k/v$, take $t=cv-b^2 k$, obtain $f$ by the gcd, and check both original identities. If $V=1$, it suffices to try the integers in $[0,J']$ congruent to $c$ modulo $b^2$.

For example, take $a=1,b=41,J=7,V=6$. Every squarefree $v\le6$ has $\sigma(v)\le5/6$, giving $H=41/6$ and $2HV^2=492<1681$. The closest fraction to $287/1681$ is $1/6$. This gives $t=41$, $f=7$, and the unique local candidate $m=42$. Its forward partner is the prime 41, whose derivative is 1, so the exact checker rejects it.

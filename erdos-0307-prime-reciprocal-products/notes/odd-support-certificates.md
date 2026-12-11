# Prime factors modulo four and exact exclusions for odd supports

Every Erdős #307 witness contains at least two primes congruent to $1\bmod4$. If its union omits 2, it contains at least **1,414 primes**. The forced primes at the 1,412-prime level give a single contradiction for every possible choice of the other 238 primes and every partition.

For Bado’s $d=2$ reduction, the branch with defect 3 needs at least **40,267 inner primes**. The branch with defect 1 needs at least **1,417**. Both bounds allow arbitrarily large primes. [Six open branches](#what-remains-at-d2)

## A residue-class count at every size

Let $m,n$ be the products of the two prime sets, $R=mn$, and $V$ the product of the odd primes in $R$. Let $g,h$ count the prime factors of $V$ congruent to $1,3\bmod4$, respectively. The two identities $m'=n,\ n'=m$ give $R'=m^2+n^2$. At each odd prime $\ell\mid R$, reduction gives $R/\ell\equiv R'\pmod\ell$, a nonzero square. In particular the Legendre symbol $(R/\ell\mid\ell)$ is $+1$. Multiplying these symbols pairs up all odd prime factors by quadratic reciprocity. [Local square condition and its reciprocity product](https://github.com/umaia1234/agentic-conjectures/tree/main/problems/erdos-307)

If $R$ is odd, this product is $(-1)^{\binom h2}$, so $h\equiv0$ or $1\bmod4$. Also $R'\equiv2\bmod4$ and $R'/R\equiv g-h\bmod4$ since odd denominators are units. It follows that $g\equiv h+2\bmod4$. The possible pairs $(h,g)$ modulo 4 are $(0,2)$ and $(1,3)$.

If $R=2V$, the product instead gives $(2\mid V)=(-1)^{\binom h2}$, where the left side is a Jacobi symbol. Also $V\equiv(-1)^h\bmod4$. For $h=0,1,2,3\bmod4$ these two signs give $V=1,7,5,3\bmod8$, respectively, so $V\equiv1-2h\bmod8$. Exactly one of $m,n$ is twice an odd integer. Hence

$$
V+2V'=R'=m^2+n^2\equiv5\pmod8,\qquad V'\equiv 2+h\pmod4.
$$

Since $V'/V\equiv g-h\bmod4$, this gives $g\equiv h+(-1)^h(2+h)\equiv2\bmod4$. In particular, if $2\mid de$ in Bado’s reduction, the number of $1\bmod4$ primes in $de$ must be $1\bmod4$ when the proposed largest prime $x$ is $1\bmod4$, and $2\bmod4$ when $x$ is $3\bmod4$.

There is also an all-size exclusion depending on $d$ alone. If $d$ is odd with an odd number of prime factors and $d'/d\ge2$, then $d'$ is odd. A prime $x$ larger than the factors of $de$ would be odd, making $e=d+d'x$ even. The prime 2 contributes $1/2$ to $e'/e$, whereas $e'=dx$ gives $e'/e<d/d'\le1/2$. This excludes infinitely many cores. For example, take the first 1,413 odd primes and append any even number of additional odd primes.

## All-odd unions of 1,412 primes

Write $S_j$ for the reciprocal sum of the first $j$ eligible primes in increasing order. If a $k$-element support has mass strictly above $L$ and $S_{k-1}<L$, then its largest prime is at most $\lfloor1/(L-S_{k-1})\rfloor$. A prime $p$ among the first $k$ is forced when $S_{k+1}-1/p\le L$. The first bound omits the largest prime. The second uses the largest possible mass after omitting $p$. Bonfioli gives these bounds and the eligible pool for the all-odd case. [Bonfioli, Proposition “The level-minimal structure at any $c$” and the following all-odd calculation](https://github.com/ElVec1o/erdos307/blob/main/paper/erdos307.tex)

Take the odd primes as eligible. A witness has union mass $m/n+n/m>2$, since the products of disjoint nonempty prime sets differ. The first 1,411 odd primes fall short. At $k=1412$, take $L=2$. The forced product $F$ contains the first 1,174 odd primes, through 9,479. The upper bound is 15,592, leaving 643 optional primes. Write $R=F\prod_{q\in E}q$ for a subset $E$ of that pool.

For every $\ell\mid F$ the local square condition reads

$$
\left(\frac{F/\ell}{\ell}\right)\prod_{q\in E}\left(\frac q\ell\right)=1.
$$

The verifier records a subset $I$ of 326 forced primes. Multiplying the rows in $I$ gives $-1$ from the fixed factors and $+1$ from **each** of the 643 possible optional primes. This gives $-1=1$ for every $E$. The subset was found by writing a minus sign as a 1 and eliminating rows over $\mathbb F_2$. Verification only requires squaring residues modulo the selected primes. Finally, both $m$ and $n$ have odd numbers of prime factors because their derivatives are odd sums of odd cofactors. Their total is even, so the next possible size is 1,414. [Certificate and exact verifier](../code/odd_support_bounds.py)

At size 1,414 the same local tests admit infinitely many supports. Let $D$ be the product of the first 1,413 odd primes. It already has mass above 2, $D\equiv1\bmod8$, the sum of its prime factors is $5\bmod8$, and their $3\bmod4$ count is $0\bmod4$. Prescribe $q\equiv5\bmod8$ and $q\equiv(D/p)^{-1}\bmod p$ for every $p\mid D$. The Chinese remainder theorem and Dirichlet’s theorem give infinitely many primes $q>\max_{p\mid D}p$ in this class. For $R=Dq$, every old prime has $R/p\equiv1\bmod p$. At the new prime, quadratic reciprocity gives $(D\mid q)=(q\mid D)=(-1)^{\binom h2}=1$. Also $R\equiv5\bmod8$ and $R'=R\sum_{p\mid R}1/p\equiv5(5+5)\equiv2\bmod8$. Thus the mass, parity and every selected-prime square test hold simultaneously at the next size.

The entire displayed progression fails the exact identities. To see the upper bound for any fixed base $D$, write the member containing the largest prime as $dq$ and its partner as $e$, so $D=de$. Then $(dq)'=d+qd'=e$ gives

$$
q=\frac{D-d^2}{dd'}<\frac{D}{dd'}.
$$

The case $d=1$ would give $e=1$. For the odd base above, $d\ge3$ and $d'\ge1$, so $q<D/3$. On the other hand $D'\equiv D/p\pmod p$ for every $p\mid D$, so the prescribed class is $q\equiv(D')^{-1}\pmod D$. Its least positive residue $r$ has $\lfloor65536r/D\rfloor=29955$, giving $r>D/3$. Even the least candidate exceeds the upper bound. This argument leaves other residue classes for the same base open. [Exact residue calculation](../code/odd_support_bounds.py)

## Inner blocks at $d=2$

Bado’s inner block $N$ is odd and squarefree and satisfies $N'=2N-c$ for $1\le c\le4$. Thus $\sum_{p\mid N}1/p=2-c/N$. Bado proves $\omega(N)\ge1412$ in these branches, and $3\nmid N$ when $c=3$. In particular $c/N<2^{-96}$. For $c=2,4$ use all odd primes as eligible. For $c=3$ start at 5. [Bado, Propositions 6.4 and 6.14 and Theorem 6.13](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

Use $L=2-2^{-96}$ in the two reciprocal bounds. If $F$ is the forced product and $N=Fw$, reduction of $F'w+Fw'=2Fw-c$ modulo $F$ gives

$$
w\equiv -c(F')^{-1}\pmod F.
$$

The inverse exists because $F$ is squarefree. If $B$ bounds the largest prime, then $w\le B^{k-\omega(F)}$. The table compares the least nonnegative residue with this upper bound. Bit lengths are for positive integers, so unequal lengths decide the comparisons exactly.

| Defect $c$ | Inner size $k$ | Forced primes | Largest allowed $B$ | Residue bits | Upper-bound bits |
|---:|---:|---:|---:|---:|---:|
| 2 | 1,412 | 1,174 | 15,592 | 13,561 | 3,315 |
| 4 | 1,412 | 1,174 | 15,592 | 13,560 | 3,315 |
| 3 | 40,259 | 24,770 | 1,613,398 | 409,190 | 319,410 |

An independent calculation recovers the location of each residue using only inverses modulo the individual primes. For each $p\mid F$, take $0\le t_p<p$ with $t_p\equiv-c(F/p)^{-2}\bmod p$. Then $\sum t_p(F/p)$ reduces to the required residue at every $p$, so $r/F$ is the fractional part of $\sum t_p/p$. Rounding each summand down in units of $2^{-64}$ makes the total error at most $\omega(F)2^{-64}$. In table order this certifies $\lfloor65536r/F\rfloor=53085,40634,30490$.

For the last row $S_{40258}<L$ rules out every smaller size. To determine the next admissible size, substitute $N'=2N-c$ into the odd squarefree factor-count formula. With the Jacobi symbol in parentheses, this gives

$$
k=\omega(N)\equiv 3-(c+1)N+2\left(1-\left(\frac{-c}{N}\right)\right)\pmod8.
$$

For $c=1$ this gives $k\equiv1\bmod8$, hence $k\ge1417$ from the mass bound alone. For $c=2$ it gives $k\equiv0\bmod8$ if $N\equiv1\bmod4$, and $k\equiv2\bmod8$ if $N\equiv3\bmod4$. For $c=4$ it gives $k\equiv N-3\bmod8$. In the defect-3 branch $3t=N+4$ for an exterior prime $t$, so $N\equiv2\bmod3$. Quadratic reciprocity gives $(-3/N)=(N/3)=-1$, and therefore $k\equiv3\bmod8$. The table excludes 40,259, so $k\ge40{,}267$. [Factor-count identity](bado-fixed-divisors.md#a-factor-count-test-at-every-size) · [Bado, Theorem 6.13](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

## Defect 1 with an unrestricted largest prime

Suppose $c=1$ and $k=1413$. Write $N=F w q$ with $q$ the largest prime. When $q\ge A$, the other 1,412 primes have mass strictly above $L_A=2-2^{-96}-1/A$. Among them, the eligible primes with $S_{1413}-1/p\le L_A$ are forced. Take their product $F$. In every range $F'wq\equiv-1\bmod F$.

* **$11801\le q\le16500$.** Let $J$ be the product of all odd primes up to 16,500 and $H=J/N$. The product rule gives $J'=N'H+NH'\equiv-H\bmod F$. So $H$ is at least the least residue of $-J'\bmod F$. Exactly 498 primes from the pool are missing, bounding $H$ by the product of its 498 largest primes. The residue exceeds that bound.
* **$16500\le q\le10^9$.** For the $j$-th largest prime $r_j$ of $w$, $L_A<S_{1412-j}+j/r_j$, since all the forced primes precede the factors of $w$. If $L_A>S_{1412-j}$, this bounds $r_j$ by $\lfloor j/(L_A-S_{1412-j})\rfloor$. In every case $r_j\le10^9$. Multiply these bounds and the bound on $q$. The least residue of $-(F')^{-1}\bmod F$ exceeds the resulting upper bound on $wq$.
* **$q\ge10^9$.** Here $F$ has 1,174 factors, every prime in $w$ is at most 15,592, and $w\le W=15592^{238}$. Put $\beta=2-F'/F$. The verifier finds a reduced fraction $a/b$ and checks $b>W$ and $|\beta-a/b|\le1/(2bW)$. Thus $a/b\ne w'/w$, and integer cross-multiplication gives $|a/b-w'/w|\ge1/(bW)$. But the exact equation gives

$$
0<\beta-\frac{w'}w=\frac{1+1/(Fw)}q\le\frac2q.
$$

Together these inequalities give $q\le4bW$ and $wq\le4bW^2$. The same least residue exceeds this bound. The upper limit on $q$ follows from the equation.

| Range for $q$ | Forced primes | Quantity compared | Least-residue bits | Upper-bound bits |
|---|---:|---|---:|---:|
| 11,801 through 16,500 | 696 | $H$ | 7,430 | 6,862 |
| 16,500 through $10^9$ | 784 | $wq$ | 8,526 | 8,400 |
| $10^9$ and above | 1,174 | $wq$ | 13,560 | 9,950 |

These ranges cover every largest prime since the 1,413th odd prime is 11,801. The rank calculations in the script round reciprocal upper bounds up and required mass down in units of $2^{-96}$. The fraction in the last range is checked by integer multiplication. The congruence $k\equiv1\bmod4$ at $c=1$ now gives $k\ge1417$.

## What remains at $d=2$

Bado writes $e=NT$ where $T$ is the product of the exterior primes. The full witness has $\omega(N)+\omega(T)+2$ primes, including 2 and the proposed largest prime $x=e-2$. The six sequences below remain after the [all-size exclusion of $(4,3,2,1)$](bado-fixed-divisors.md#a-branch-with-a-composite-largest-prime).

| Defect sequence | Lower bound for $\omega(N)$ | Lower bound for total primes |
|---|---:|---:|
| $(4,1)$ | 1,417 | 1,420 |
| $(4,1,2)$ | 1,416 | 1,420 |
| $(4,3,2)$ | 40,266 | 40,270 |
| $(4,3)$ | 40,267 | 40,270 |
| $(4)$ | 1,414 | 1,416 |
| $(4,1,4)$ | 1,416 | 1,420 |

For $(4,1,2)$ the exterior prime $(N+1)/2$ is odd, forcing $N\equiv1\bmod4$ and $k\equiv0\bmod8$. For $(4,3,2)$, Bado gives $3\nmid N$ and the odd exterior prime $(N+3)/2$ forces $N\equiv3\bmod4$, so $k\equiv2\bmod8$. Here $S_{40258}<L$ on the primes starting at 5. For $(4,1,4)$ the odd exterior prime $(N+1)/4$ gives $N\equiv3\bmod8$ and $k\equiv0\bmod8$. The direct $(4)$ branch requires even $k$. [Bado, Propositions 6.10 and 6.12 and Theorem 6.24](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

Run the certificates from the Erdős #307 folder with Python 3.8 or later.

```sh
python code/odd_support_bounds.py
```

## An omitted eligible prime in every remaining branch

In each of the two defect-4 branches, at least one eligible prime below the **ninth-largest** prime of $N$ is missing. In the other four branches at least one below the **eleventh-largest** is missing. The eligible primes start at 5 for $(4,3,2)$ and $(4,3)$, and at 3 for the others. These exclusions allow the largest primes to have arbitrary height.

To verify this, suppose the smallest $n$ factors form a consecutive prefix of the eligible primes. Write $N=FV$ with $F$ its prefix and $V$ the product of the remaining $j$ primes. Let $M$ be the least index whose eligible reciprocal sum exceeds 2. The exact sums give $M=1412$ starting at 3 and $M=40259$ starting at 5, with $S_{M-1}<2-2^{-96}$ in both cases. Since $2-2^{-96}<N'/N<2$, only $M-j\le n<M$ needs testing. The lower bounds and the residues for $n+j\bmod8$ narrow this further.

Use the product $F_0$ of the first $M-j$ eligible primes as a common modulus. Reducing $(2F-F')V-FV'=c$ modulo $F_0$ gives

$$
V\equiv -c\big(F_0'(F/F_0)\big)^{-1}\pmod{F_0}.
$$

Put $\delta=2-F'/F=V'/V+c/(FV)$. After fixing a partial product $W$ of the free primes, the next prime is at most $(j-\omega(W)+1)/(\delta-W'/W)$, since $c/F<1$. For an interval with first prime at least $\ell$, the remaining gap is at least $\delta-\omega(W)/\ell$. When this bound is nonpositive, bound $W'/W$ by the greatest rational strictly below $\delta$ with denominator at most the current product bound. Repeating the prime bound puts an upper bound on $V$. An interval closes when this upper bound falls below the least positive residue modulo $F_0$. Otherwise bisect the first-prime interval. For a surviving prime $p$, append it to $F$, multiply the residue by $p^{-1}$ modulo $F_0$, and apply the same calculation to the remaining primes.

| Defect $c$ | First eligible prime | Free primes $j$ | Prefix lengths tested | First primes fixed for a second pass | Intervals closed by the product bound |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 10 | 1 | 69 | 77 |
| 2 | 3 | 10 | 1 | 0 | 1 |
| 4 | 3 | 8 | 3 | 181 | 196 |
| 2 | 5 | 10 | 1 | 0 | 1 |
| 3 | 5 | 10 | 1 | 0 | 1 |

Every row closed. For a search in one of these branches, allow at least one omission among the smaller eligible primes. Run `python code/odd_inner_prefix.py` with python-flint to reproduce the counts. [Exact verifier](../code/odd_inner_prefix.py)

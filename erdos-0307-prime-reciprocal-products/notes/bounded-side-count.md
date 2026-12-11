# A power saving when one member has boundedly many primes

Let $C_k(X)$ count integers $m\le X$ belonging to an Erdős #307 witness and having at most $k$ prime factors. The other member $n=m'$ may have any number of prime factors. For fixed $k\ge3$, put

$$
\eta_k=\frac1{\max(2^{k-1},3(k-1))}.
$$

For every $\epsilon>0$ one has $C_k(X)\ll_{k,\epsilon}X^{1-\eta_k+\epsilon}$. In particular, the bound for a member of at most five primes is $O_\epsilon(X^{15/16+\epsilon})$, with all the primes on both sides allowed to vary. For $k=2$ the stronger exponent $1/2+o(1)$ holds.

In fact the same power saving bounds **every** coprime squarefree pair $d,e>1$ satisfying $d'e'=d(e-d)$ with $e\le X$ and $\omega(d)\le k-1$, including composite $x=e'/d$ and $x=1$. Different cores for the same $e$ are counted separately. This count leaves individual pairs open.

## A divisor on the opposite side

Fix $0<\eta<\eta_k$ and $Y\le m\le2Y$. Put $L=Y^\eta$ and let $p$ be the largest prime of $m$. For all sufficiently large $Y$, the opposite member $n$ has a divisor

$$
L\le f\le p/L .
$$

Write $s_1<\cdots<s_h=p$ for the factors of $m$, with $2\le h\le k$. A prime member would have derivative 1. Since $n=m'\le kY$, both $\omega(n)$ and $\sigma(n)=n'/n$ are $O_k(\log(2Y))$. The equation $\sigma(m)\sigma(n)=1$ and $\sigma(m)\le k/s_1$ give $s_1\le k\sigma(n)\ll_k\log(2Y)$. Thus $m\le s_1p^{k-1}$ and $p\ge L^3$ for sufficiently large $Y$.

Suppose no such $f$ exists. Set $U=p/L\ge L^2$, and let $F$ be the product of the prime factors of $n$ at most $U$. Then $F<L$. Otherwise, either one of those primes is in $[L,U]$, or multiplying primes smaller than $L$ until first reaching $L$ gives a divisor smaller than $L^2$.

Let $t$ count the primes of $m$ at most $U$. For large $Y$ one has $1\le t<h$. Put $M_j=s_1\cdots s_j$ for $1\le j\le t$, and use $\sigma(1)=0$. The positive rational $1-\sigma(M_j)\sigma(F)$ has denominator dividing $M_j F$. Expanding the omitted terms using the full equality gives

$$
\frac1{M_jF}
\le \bigl(\sigma(m)-\sigma(M_j)\bigr)\sigma(n)
     +\sigma(M_j)\bigl(\sigma(n)-\sigma(F)\bigr)
\ll_k \log(2Y)\left(\frac1{s_{j+1}}+\frac1U\right).
$$

Consequently $\min(s_{j+1},U)\le Z F M_j$ for some $Z=O_k(\log(2Y))$. At $j<t$ this gives $M_{j+1}\le Z L M_j^2$. At $j=t$ it gives $p=LU\le ZL^2 M_t$. Starting with the bound on $s_1$ and iterating yields

$$
M_t\le(\log(2Y))^{O_k(1)}L^{2^{t-1}-1},\qquad
p\le(\log(2Y))^{O_k(1)}L^{2^{t-1}+1}.
$$

For $r=h-t\ge1$, the exponent of $L$ in the resulting bound for $m\le M_t p^r$ is $(r+1)2^{t-1}+r-1\le2^{h-1}$, since $2r\le2^r$. This contradicts $m\ge Y$ because $2^{k-1}\eta<1$. The divisor therefore exists regardless of the partner cardinality.

## Counting all cores together

Remove $p$ from $m$, writing $d=m/p$, $u=d'$. We have $n=d+up$ and $n'=dp$. For squarefree $f\mid n$, writing $n=fw$ gives $uf'w\equiv-d^2\bmod f$. All of $u,f',d$ are units modulo $f$. This fixes $w\bmod f$, then $n\bmod f^2$, and finally $p\bmod f^2$. The derivation uses only that $p$ belongs to $m$ and works even when the largest prime of $n$ exceeds $p$. [Fixed-divisor congruence](bado-fixed-divisors.md#both-identities-at-a-fixed-set-of-primes)

For fixed $d,f$, there are at most $1+2Y/(df^2)$ possible $p\le2Y/d$. By the preceding result $L\le f\le2Y/(dL)$. Summing the term 1 first over $f$ and then over $d$ gives $O(Y\log(2Y)/L)$. The terms $2Y/(df^2)$ give the same bound since $\sum_{f\ge L}f^{-2}\ll1/L$. Thus the count on this interval is $O_k(Y^{1-\eta}\log(2Y))$. Sum over dyadic intervals and take $\eta$ arbitrarily close to $\eta_k$.

## Including composite values and counting multiplicities

For a general Bado pair, $\gcd(d,d')=1$ gives the integer $x=e'/d=(e-d)/d'\ge1$. Also $\gcd(x,d)=\gcd(x,e)=1$. Form the list of prime factors of $d$ together with the distinguished entry $x$. For any list write $D$ for its product, $u=\sum_sD/s$ for its cofactor sum, and use $\sigma=u/D$. The full list of product $m=dx$ has cofactor sum $e$, and the prime list of $n=e$ has cofactor sum $m$. Thus the two masses again multiply to 1. The divisor proof above applies to these lists verbatim with the upper bound $n\le2kY$, since the entry 1 is now possible. The proof needs only the number and order of the entries on the $m$ side, their positive reciprocal masses and their integer products.

Remove the largest entry $p$ of the $m$ list. For its remaining list with product $D$ and cofactor sum $u$, direct expansion gives $n=D+up$ and $n'=Dp$. Pairwise coprimality of the entries gives $\gcd(D,u)=1$, including a remaining singleton 1, so again $p$ is fixed modulo $f^2$. For given $D$ there is one representation in which $p$ was distinguished. In the others, specifying the distinguished divisor $x\mid D$ determines the remaining prime entries, and hence $u$. Each representation and choice of $p$ specifies the original $d,e$. The earlier sum acquires at most the factor $1+\tau(D)$ at each $D$. Since $\sum_{D\le2Y}\tau(D)/D\le(1+\log(2Y))^2$, this costs only a logarithm. Finally $e\le X$ gives $m=e'\le X\log_2(X)/2$, which also costs only a logarithmic factor. [List representation for the general equation](bado-global-count.md#counting-every-solution-of-bados-equation)

## Two prime factors

With $m=aq$ for primes $a<q$, $n=a+q$ and $q$ is the largest prime of the union. As $m\le X$, the [height bound for all odd prime cores](two-prime-members.md#every-larger-prime-core) gives $a=O(\log\log\log X)$ for large $X$, also allowing the fixed primes 2 and 3. The [short-interval count](bado-prime-sieve.md#a-stronger-bound-from-the-exact-equality) for the core $a$ and $q\le X/a$ is at most $4\sqrt{(X/a)(a^2+k(a+\lfloor X/a\rfloor))}$, where $k(y)\ll\log y/\log\log y$ bounds the number of distinct primes in any product up to $y$. The implied constants in this divisor count are absolute. Summing $a^{-1/2}$ up to $O(\log\log\log X)$ gives

$$
C_2(X)\ll \sqrt{\frac{X\log X\,\log\log\log X}{\log\log X}}.
$$

The exponent $1/2+o(1)$ also bounds all Bado pairs with prime $d$ and $e\le X$. Sort the two entries $d,x$ as $a\le q$, including $a=1$ if necessary. Now $e=a+q$, $e'=aq$ and $a/2\le\sigma(e)$. Splitting the sum for $\sigma(e)$ at $(\log X)^2$ gives $\sigma(e)\ll\log\log\log X$ by the prime reciprocal estimate, since at most $\log_2 X$ factors exceed the cutoff. For fixed $a$, the same short-interval proof applies with $u=1$ to $e=a+q$, $e'=aq$ even if $a$ is composite: its only uses of the core were the two equalities and $\gcd(a,u)=1$. Take $q\le X$, sum over $O(\log\log\log X)$ integers $a$, and allow both choices of the distinguished entry. [Prime reciprocal estimate, Dusart's Theorem 5.6](https://doi.org/10.1007/s11139-016-9839-4)

# Counting two-cycle members and solutions of Bado’s equation

A later argument gives a bound in terms of the proposed largest prime, proves convergence after weighting each reciprocal by a positive power of that prime, and raises the constant in the exponential estimate to every fixed $c<\sqrt{2/3}$. [Large-prime counting proof](large-prime-count.md)

Let $C(X)$ count integers $m\le X$ that belong to an Erdős #307 witness. Thus $m$ and $n=m'$ are coprime squarefree integers with $n'=m$. For every sufficiently large $X$,

$$
C(X)\ \le\ X\exp\!\left(-\tfrac14\sqrt{\log X\,\log\log X}\right).
$$

The same bound holds for the number of pairs in Bado’s reduction with $e\le X$ and $x=e'/d$ prime above every prime divisor of $de$. Here $d$ ranges over all squarefree integers. In particular, the sum of the reciprocals of **all** possible two-cycle members converges. The estimate leaves existence open. [Bado’s reduction, Theorem 3.1](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

In fact the bound counts **every** coprime squarefree pair $d,e>1$ satisfying $d'e'=d(e-d)$ with $e\le X$, including composite $x$, $x=1$ and all ranks of $x$. It counts different $d$ for the same $e$ separately. [Extension to the full Diophantine equation](#counting-every-solution-of-bados-equation)

## A small-prime divisor on one side

First count unordered witness pairs with both members at most $X$. Write $P,Q$ for their prime sets and $k=\log X/\log 2$, so each side has at most $k$ primes. Choose thresholds $2<y<z$. If all primes are at most $y$, both members have no prime factor above $z$.

Otherwise let $a,b$ be the products of the primes at most $y$ in $P,Q$ respectively, with an empty product equal to 1 and $1'=0$. The terms omitted from the rectangular sum $\sum_{p\in P,q\in Q}1/(pq)=1$ are positive. Each is at most $1/(2y)$, and there are at most $k^2$ of them. Their sum has positive integer numerator over $ab$. Hence

$$
\frac1{ab}\ \le\ 1-\frac{a'b'}{ab}\ \le\ \frac{k^2}{2y}.
$$

Set $U=\sqrt y/k$ and take $X,y$ large enough that $U>1$. At least one of $a,b$ exceeds $U$. The corresponding member, now called $e$, has a divisor $U\le f\le y$. Indeed, choose a prime in this range if there is one. Otherwise multiply its primes below $U$ until their product first reaches $U$. The resulting product is less than $U^2\le y$.

## Counting the opposite member

Let $m$ be the other member. If its largest prime is at most $z$, there are at most $\Psi(X,z)$ choices for $m$, where $\Psi$ counts integers up to $X$ having no prime factor above $z$. Each such $m$ determines $e=m'$. This also counts the case in which both supports are below $y$.

Otherwise write $m=dp$ with $p>z$ prime, so $d\le X/z$. A one-prime member would have derivative 1, hence $d>1$. Set $u=d'$. We have $e=d+up$, $e'=dp$, and $ue'=d(e-d)$. These identities hold regardless of which member contains the largest prime of the union. For $f\mid e$ write $e=fw$. Reduction modulo $f$ gives

$$
uf'w\equiv-d^2\pmod f .
$$

Here $\gcd(f,u)=1$ because $\gcd(d,u)=1$ and $e\equiv d\pmod u$. Also $\gcd(f',f)=1$ by squarefreeness. For fixed $d,f$, this fixes $w\bmod f$, hence $e\bmod f^2$ and $p\bmod f^2$. There are at most $1+X/(d f^2)$ integers $p\le X/d$ in the required class. Summing over all $d\le X/z$ and $U\le f\le y$ bounds the number of unordered pairs by

$$
\Psi(X,z)+\frac{Xy}{z}+\frac{2X(1+\log X)}{U}.
$$

We used $\sum_{f\ge\lceil U\rceil} f^{-2}\le 2/U$. Overcounting different choices of $f$ preserves the upper bound.

## Choosing the thresholds

Use natural logarithms and put $L=\log X$, $S=\sqrt{L\log L}$, $z=\exp(S)$ and $y=z^{2/3}$. Then $y/z=\exp(-S/3)$ and $1/U=k\exp(-S/3)$.

For completeness, the smooth-number estimate at this threshold follows from an Euler product. Put $\delta=(\log L)/(3S)$ and $\sigma=1-\delta$. For large $X$ we have $\sigma\ge3/4$ and

$$
\Psi(X,z)\le X^\sigma\prod_{\ell\le z\ {\rm prime}}(1-\ell^{-\sigma})^{-1}.
$$

The logarithm of the product is $O(1)+\sum_{\ell\le z}\ell^{-\sigma}$. The terms of degree at least two have bounded sum because $2\sigma\ge3/2$. For the linear terms, $\ell^\delta\le z^\delta=L^{1/3}$ and $\sum_{\ell\le z}1/\ell\ll\log\log z$. The latter bound follows directly by setting $s=1+1/\log z$, since $\sum_{\ell\le z}1/\ell\le\exp(1)\log\zeta(s)$ and $\zeta(s)\le1+1/(s-1)$. The logarithm of the product is therefore $O(L^{1/3}\log L)=o(S)$. As $\delta L=S/3$, the whole bound for pairs is $X\exp(-(1/3-o(1))S)$.

For a member $m\le X$, its partner satisfies $m'\le X\log X/(2\log 2)$. Applying the pair bound at that larger height and counting at most two members per pair gives the displayed exponent $1/4$ for all sufficiently large $X$. The same reasoning applies to a Bado pair with $e\le X$. A witness pair determines its Bado representation uniquely by removing its largest prime. Finally, sum the bound on $C(2^{j+1})/2^j$ over $j$ to obtain convergence of the reciprocal sum.

## Counting every solution of Bado’s equation

Let $B(X)$ count the coprime squarefree pairs $d,e>1$ with $e\le X$ and $d'e'=d(e-d)$. For each fixed $c<1/3$, and all sufficiently large $X$,

$$
B(X)\le X\exp\!\left(-c\sqrt{\log X\,\log\log X}\right).
$$

In particular, $\sum_{(d,e)}1/e$ converges, with multiplicity in $d$.

**Two lists of coprime denominators.** Since $\gcd(d,d')=1$, we have an integer $x=e'/d\ge1$ and $e=d+d'x$. Also $\gcd(x,d)=\gcd(x,e)=1$. Take one list consisting of the primes of $d$ together with the single integer $x$, and the other consisting of the primes of $e$. For any such list with product $F$ use its cofactor sum $A=\sum F/s$ over its entries $s$. The products of the two lists are $M=dx$ and $e$, and their cofactor sums are $e$ and $M$ respectively. This follows by direct expansion even when $x$ is composite or equals 1. Each cofactor sum is a unit modulo its product, since any prime dividing the product divides exactly one entry. The product $F$ fixes a list made entirely of primes. In a list with a distinguished entry, specifying that divisor of $F$ determines all the remaining entries. There are at most $1+\tau(F)$ representations, where $\tau$ counts positive divisors.

**Counting distinct product pairs.** First assume both products are at most $H$, and use the same $L,S,z,y$ as above with $H$ in place of $X$. Each list has at most $k=1+\log H/\log 2$ entries. If some entry exceeds $y$, the omitted terms in the rectangular sum have total at most $k^2/y$, allowing for the entry 1. The positive integer numerator of the defect again gives a product $f$ of selected entries on one side with $U=\sqrt y/k\le f\le y$.

If every entry of the opposite list is at most $z$, its product $h$ is $z$-smooth. Each representation gives a unique opposite product by its cofactor sum. This also covers the case where all entries are at most $y$. Otherwise remove an entry $b>z$ from the opposite list. Let $D\le H/z$ be the product of the other entries and $u_0$ their cofactor sum. The first list then has product $E=D+u_0 b$ and cofactor sum $Db$. The lists each have at least two entries, since $d>1$ and $e'=dx>1$. Thus $u_0\ge1$, including when only the entry 1 remains. Writing $E=fw$ and $v_0$ for the cofactor sum of the selected entries of $f$, direct expansion gives

$$
u_0 v_0 w\equiv -D^2\pmod f.
$$

As before, $u_0$ and $v_0$ are units modulo $f$. Fixing $D,f,u_0,v_0$ therefore fixes $b\bmod f^2$. Each $b$ determines both products. Summing over the possible cofactor sums bounds the number of distinct ordered product pairs $(M,e)$, up to an absolute factor, by

$$
\sum_{h\le H,\ h\ z\text{-smooth}} (1+\tau(h))+
\sum_{D\le H/z}(1+\tau(D))\sum_{U\le f\le y}(1+\tau(f))
\left(1+\frac{H}{Df^2}\right).
$$

Squaring the earlier Euler product gives the weight $\tau$ and preserves the exponent in the smooth-number bound. The two remaining terms are $O(H(y/z+1/U)(1+\log H)^3)$. Indeed, $\sum_{n\le t}\tau(n)\le t(1+\log t)$ by counting products $ij\le t$, $\sum_{n\le t}\tau(n)/n\le(1+\log t)^2$, and dyadic summation gives $\sum_{n\ge U}\tau(n)/n^2\ll(1+\log U)/U$. The number of product pairs is therefore at most $H\exp(-(1/3-o(1))S)$.

**Counting the different cores.** Write $\mathcal P$ for these ordered product pairs. For fixed $M$ there are at most $\tau(M)$ choices of $x$, each determining both $d=M/x$ and $e=d+d'x$. For an integer $j>1$, Hölder's inequality gives

$$
\sum_{(M,e)\in\mathcal P}\tau(M)
\le |\mathcal P|^{1-1/j}
\left(\sum_{M\le H}\tau(M)^{j+1}\right)^{1/j}.
$$

The last moment is $O_j(H(1+\log H)^{2^{j+1}-1})$. For an elementary proof, $t$ divisors of an integer $M$ can be encoded in an ordered factorization of $M$ into $2^t$ slots indexed by subsets of $\{1,\ldots,t\}$. For a prime of exponent $a$ in $M$, place its $i$-th copy in the slot indexed by the divisors containing that prime to exponent at least $i$, for $1\le i\le a$. Multiplying the slots whose indices contain a given divisor's label recovers that divisor. Summing the number of $r$-slot factorizations through $H$ gives at most $H(1+\log H)^{r-1}$ by the harmonic sum.

The pair count with multiplicities is bounded by $H\exp(-((1-1/j)/3-o(1))S)$. Finally $e\le X$ implies $M=e'\le X\log X/(2\log 2)$. This enlarges the height by only a logarithmic factor. Taking $j$ fixed and large enough for the requested $c$, then summing over dyadic intervals for the reciprocal claim, proves the result.

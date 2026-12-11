# Counting Bado pairs by the size of the largest entry

Let $B(X,Y)$ count all coprime squarefree pairs $d,e>1$ with $d'e'=d(e-d)$, $e\le X$ and $x=e'/d\ge Y$. Different $d$ for the same $e$ count separately. No restriction on cardinality or primality of $x$ is needed. The following estimates hold.

- For $2\le Y\le X$ and any fixed $\epsilon>0$, one has $B(X,Y)\ll_\epsilon X^{1+\epsilon}Y^{-1/4}$. If $x$ is prime and larger than every prime factor of $de$, the bound is $O(X(\log(2X))^{5/2}Y^{-1/4})$. In particular, for fixed $0<\theta<1$ the number with $x\ge e^\theta$ is $O_\epsilon(X^{1-\theta/4+\epsilon})$, with both $d$ and $e$ varying.
- Writing $B(X)$ for the count with $x\ge1$, for every fixed $c<\sqrt{2/3}$ and all sufficiently large $X$,
  $B(X)\le X\exp(-c\sqrt{\log X\log\log X})$.
- For each $0\le\eta<1/4$ the sum $\sum_{(d,e)} x^\eta/e$ converges. This includes every possible largest-prime witness.

The proof uses the two exact cofactor identities to choose which side supplies a large entry. It also counts smooth cofactors at the scale of that entry. The earlier bound allowed any constant below $1/3$ in the second estimate and gave convergence at $\eta=0$. [Earlier counting argument](bado-global-count.md) · [Bado's reduction, Theorem 3.1](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

## A divisor on the other side

Use two lists. One consists of the primes dividing $d$ and the distinguished entry $x$. The other consists of the primes dividing $e$. We have $e=d+d'x$ because $\gcd(d,d')=1$, and $x$ is coprime to $de$. Let $M=dx$. The product of each list is the cofactor sum of the other. Here the cofactor sum of a list with product $F$ is $F\sum_{s}1/s$. This remains true for a composite distinguished entry and for $x=1$. Within a list the entries are pairwise coprime, so its cofactor sum is coprime to its product. In particular, its reciprocal sum has that product as its reduced denominator, including the empty list with product 1.

Temporarily bound both products by $H$. Each list has at most $K=1+\lfloor\log_2 H\rfloor$ entries. Write $p$ for the largest entry of either list, and $q$ for the largest on the other side. A divisor below means a product of whole entries on the given side. Suppose $L>1$ and $p> K^2 L^4$. At least one of the following holds.

1. There is a divisor of the opposite list in $[L,p/L]$.
2. There is a divisor of the list containing $p$ in $[L,q/L]$, and $q>p/L$.

Indeed, if the first interval is empty, the product $b$ of entries at most $p/L$ on the opposite side is smaller than $L$. Otherwise there is either an individual entry in the interval or a product of entries smaller than $L$ which first reaches $L$ below $L^2\le p/L$. The full opposite product is at least $p/K$ because its cofactor sum is the product on the side of $p$. Thus $q>p/L$. If the second interval is empty as well, the product $a$ of entries on the first side up to $q/L$ is smaller than $L$ by the same argument, since $q/L>L^2$.

Write $\sigma(a),\sigma(b)$ for the sums over those partial lists. The omitted terms of the rectangular sum $\sum_{s,t}1/(st)=1$ give
$$
  \frac1{ab}\le 1-\sigma(a)\sigma(b)\le \frac{K^2 L}{q}.
$$
The left side follows from a positive integer numerator. On the right every omitted term has a denominator entry larger than $q/L$. But $ab<L^2$ and $q>p/L>K^2L^3$, a contradiction.

## Counting an entry from a known divisor

Let $s$ denote the selected largest entry of one side, $D$ the product of the other entries on that side, and $u$ their cofactor sum. Both lists have at least two entries. The opposite product is $E=D+us$. If the selected divisor on the opposite side is $f$ with cofactor sum $v$, write $E=fw$. Its cofactor sum is $Ds$, which reduces to $vw$ modulo $f$. Consequently
$$
   uvw\equiv-D^2\pmod f.
$$
Here $v$ and $u$ are both units modulo $f$. For $u$ this follows from $\gcd(D,u)=1$ and $f\mid D+us$. Thus specifying $D,u,f,v$ fixes $w\bmod f$, then $E\bmod f^2$, and finally $s\bmod f^2$. This uses the same congruence as the fixed-core argument. [Divisor congruence](bado-prime-sieve.md#a-stronger-bound-from-the-exact-equality)

For prime lists, $D$ and $f$ determine $u$ and $v$. In an interval $P\le s<2P$, with $L\le f\le2P/L$, the number of choices per $D$ is at most
$$
 \sum_{L\le f\le 2P/L}(1+2P/f^2)\ll P/L .
$$
Each gives the two products, and unique prime factorization gives their prime lists. There are at most $H/P$ choices for $D$. Sum over $O(\log H)$ dyadic intervals for $P$. For $p\ge Y$, take $L=(Y/(2K^2))^{1/4}$. This gives $O(H(\log(2H))^{3/2}Y^{-1/4})$ witness product pairs. If $L\le1$ the same bound follows from counting the integer members up to $H$, each determining its partner. For $e\le X$ we can take $H=X(1+\log_2 X)$ since $M=e'$. This proves the claimed prime bound. A witness has only one choice of its largest prime.

For general Bado pairs, a partial product $j$ has at most $1+\tau(j)$ list representations. One either has only primes, or specifies the distinguished divisor and factors the remainder into primes. Weight the sum over $f$ and the count of $D$ accordingly. The inequalities $\sum_{j\le t}(1+\tau(j))\ll t(1+\log(2t))$ and $\sum_{j\ge t}(1+\tau(j))/j^2\ll(1+\log(2t))/t$ cost at most two powers of $\log(2H)$. A fixed pair of ordered products $(M,e)$ has at most $\tau(M)$ choices of the distinguished entry. The elementary bound $\tau(M)\ll_\epsilon H^\epsilon$ now gives $B(X,Y)\ll_\epsilon X^{1+\epsilon}Y^{-1/4}$. The bound for $x\ge e^\theta$ follows by summing over dyadic intervals for $e$.

## Using a shorter divisor recovered by continued fractions

A stronger count at the scale of the selected entry is possible. Allow $p>(8K)^{12}$ and put $L_s=(s/(8K^2))^{1/3}$ for $s=p$ or $q$. On at least one side, with largest entry $s\ge p^{2/3}$, one can use either

- an opposite divisor $f$ in $[L_s,s/L_s]$, or
- an opposite divisor $f$ in $[\sqrt{L_s},L_s)$ whose reduced reciprocal sum $v/f$ occurs among the continued-fraction convergents of $D/u$.

To prove this, first take $s=p$. In the absence of a divisor in $[L_s,s/L_s]$, the product $f$ of all opposite entries at most $s/L_s$ is smaller than $L_s$, since $L_s^2\le s/L_s$. The opposite maximum $q$ exceeds $p/L_p>p^{2/3}$, as above. The mass of the entire list on the side of $s$ is $u/D+1/s\ge1/K$, so $u/D\ge1/(2K)$ for $s>2K$. The mass on the opposite side is its reciprocal. It follows that
$$
 0<D/u-v/f
 \le 2K^2/s + K L_s/s
 \le 3K^2 L_s/s
 <1/(2f^2).
$$
The first term bounds the change from removing $1/s$. The second bounds every remaining reciprocal on the opposite side. Legendre's criterion supplies the convergent, and its reduced denominator is exactly $f$. Thus if this side provides neither alternative, $f<\sqrt{L_s}$.

Apply the same argument with $s=q$. If both sides fail, the two small products $a,b$ satisfy $ab<\sqrt{L_pL_q}\le(pq)^{1/6}$. The smallest omitted entry exceeds $q^{2/3}$. The rectangular deficit then requires $q^{2/3}<K^2(pq)^{1/6}$. This implies $q^{1/2}<K^2p^{1/6}$, inconsistent with $q>p^{2/3}$ and $p>(8K)^{12}$. [Legendre's continued-fraction criterion](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html)

In the second alternative only $O(\log(2H))$ convergents are tested per $D,u$. The numerator of each convergent gives $v$ directly. Since $f^2\ge L_s$, each permits $O(1+P/L_s)$ values of $s$ in $[P,2P)$. For the first alternative use the divisor sum as before, with $L_s$ within a constant factor of $(P/(8K^2))^{1/3}$. In either case the number of distinct product pairs in that interval is at most
$$
  P^{2/3}(\log(2H))^{O(1)}
  \sum_{\substack{D\le H/P\\\text{all prime factors of }D\le 2P}}(1+\tau(D)).
$$
The smoothness condition holds because $s$ is the largest entry on the selected side. This remains valid when a remaining entry is composite.

## Summing the smooth cofactors

Use natural logarithms. Put $h=\log H$ and $S=\sqrt{h\log h}$. If $p\le\exp(S/4)$, count one smooth list product together with its possible representations. Its cofactor sum fixes the other product. For $p>\exp(S/4)$, the preceding argument selects $P$ with $\log(2P)\ge S/6$ for all sufficiently large $H$.

For a smoothness bound $z$ equal to $\exp(S/4)$ or $2P$, fix $0<\delta<1/2$ and set $\lambda=(1/2-\delta)\log h/\log z$. Uniformly in these ranges $\lambda=o(1)$. For any $V\le H$ the weighted smooth count satisfies
$$
 \sum_{\substack{D\le V\\P^+(D)\le z}}(1+\tau(D))
 \le 2V^{1-\lambda}\prod_{\ell\le z,\ \ell\ {\rm prime}}
       (1-\ell^{-1+\lambda})^{-2}.
$$
The product has logarithm $o(S)$ uniformly. Its terms of degree two and higher have bounded sum when $\lambda\le1/4$. For the linear terms use $\ell^\lambda\le h^{1/2-\delta}$ and $\sum_{\ell\le z}1/\ell=O(\log h)$. The latter follows from the Euler product for $\zeta(1+1/\log z)$ and the integral bound for that series. For $z=\exp(S/4)$ the count of distinct product pairs is at most $H\exp(-(2-4\delta-o(1))S)$.

For $z=2P$ and $V=H/P$, the saving in the logarithm of the interval count, compared with $\log H$, is at least
$$
 \frac{\log P}{3}+
   \frac{(1/2-\delta)S^2}{\log(2P)}-o(S)
 \ \ge\ 2\sqrt{(1/2-\delta)/3}\,S-o(S).
$$
Here $\lambda\log P=O(\log h)=o(S)$, and the final inequality is AM–GM after replacing $\log P$ with $\log(2P)-\log2$. Summing the dyadic intervals costs $O(\log h)$ in the logarithm. Sending $\delta$ down to zero gives every constant $c<\sqrt{2/3}$ for distinct product pairs.

To count cores with multiplicity, let $\mathcal P$ be the set of ordered product pairs under consideration. For a fixed $M$ there are at most $\tau(M)$ possible $e$, since $x\mid M$ determines $d=M/x$ and $e=d+d'x$. Thus for each fixed integer $j>1$,
$$
 \sum_{(M,e)\in\mathcal P}\tau(M)
 \le |\mathcal P|^{1-1/j}
       \left(\sum_{M\le H}\tau(M)^{j+1}\right)^{1/j}.
$$
The moment is $H(\log(2H))^{O_j(1)}$ by the elementary ordered-factorization bound. Taking $j$ sufficiently large retains any prescribed $c<\sqrt{2/3}$. Replacing $H$ by $X(1+\log_2 X)$ absorbs only logarithmic factors and $o(S)$ in the exponent. [Divisor-moment proof](bado-global-count.md#counting-every-solution-of-bados-equation)

## An exact bounded-height search

For genuine prime lists, the proof also gives a deterministic algorithm listing every witness with both members at most $H$. For every fixed $c<\sqrt{2/3}$ it takes at most
$$
 H\exp(-c\sqrt{\log H\log\log H})
$$
bit operations for all sufficiently large $H$.

Below the smoothness cutoff enumerate products of increasing primes and update the cofactor sum as each factor is appended. Above it enumerate $D$ in the displayed smooth-cofactor sum, using only primes up to $\min(2P,H/P)\le\sqrt{2H}$. Trying the next prime in increasing order costs one successful visit per extension and at most one failed comparison per node. A sieve through $O(H^{2/3}(\log(2H))^{2/3})$ supplies squarefree $f$ and their cofactor sums for all ordinary divisor intervals. Its cost is smaller than the claimed running time. For the shorter divisors use the convergents of $D/u$. All interval endpoints and comparisons can be rounded conservatively with integer arithmetic, with constant factors of slack in the cutoffs.

For each case with $\gcd(uv,f)=1$ compute $w_0=-D^2(uv)^{-1}\bmod f$. Try all integers $s$ in the interval with
$$
 s\equiv(fw_0-D)u^{-1}\pmod{f^2}.
$$
Store $s$ and $E=D+us$ when both products are within the height bound. The number of attempted cases, including divisors with no representative, obeys the interval estimate. Over the smooth part store $E$ directly. To verify the output, factor all stored integers in a batch by trial division by all primes through $\sqrt H$. These primes and the candidate integers together have bit length at most $(\sqrt H+T)(\log(2H))^{O(1)}$ for $T$ candidate records. Batch trial division costs this quantity times a power of $\log(2H)$. After these primes are removed, a residual factor greater than 1 is prime. Reject repeated prime factors, enforce disjointness, and check both original integer identities. Sorting removes duplicates. This verifies the output within the same bound and accounts for the cost of factoring the opposite member. [Bernstein, batch factorization bounds](https://cr.yp.to/factorization/smoothparts-20040510.pdf) · [Batch trial division algorithm](https://facthacks.cr.yp.to/batchtrial.html)

For a finite positive control one can admit a single entry 1 on one side. Stijn Cambie's lists $(1,3,11,331)$ and $(2,5,1559)$ have products 10,923 and 15,590 and satisfy both cofactor identities. Removing 331 gives $D=33$, $u=47$. The convergent $7/10$ of $33/47$ recovers the opposite block $(2,5)$ and the displayed congruence gives $331\equiv31\bmod100$. The bounded check compares the divisor search with evaluating both derivatives at every member through 50,000. [Cambie's example](https://www.erdosproblems.com/forum/thread/307) · [Finite check](../code/test_large_prime_count.py)

## Replacing the entry 1 in Cambie’s example

Keep Cambie’s six primes, replace 1 by a prime $p$, and add a squarefree product $v$ of new primes to the opposite side. With $d=10923$, $u=d'=4667$ and $e=15590$, the seed has $e=d+u$ and $e'=d$. The products $dp,ev$ give a witness exactly when their factors are disjoint primes and, for some positive integer $h$,

$$
 p=1+e^2 h,\qquad v=1+ueh,\qquad v'=d^2h .
$$

Indeed the forward identity says $u(p-1)=e(v-1)$, so $p=1+ek$, $v=1+uk$ by coprimality. The reverse identity gives $ev'=d(p-v)=d^2k$. Thus $e\mid k$ and $h=k/e$. Substitution proves the converse. Because $\gcd(d,ue)=1$, a proposed $v$ determines $h=\gcd(v',v-1)$, providing a search in either direction.

This construction needs at least **47,750 added primes**, hence **47,757 primes in total**. All factors of $v$ are coprime to $due$, excluding $2,3,5,11,13,331,359,1559$. Since $h\ge1$,

$$
 \frac{v'}v=\frac{d^2h}{1+ueh}\ge\frac{d^2}{1+ue}
 =\frac{119311929}{72758531}.
$$

For the first 47,748 eligible primes, ending at 582,203, summing $\lceil2^{64}/r\rceil$ gives 30,249,571,261,168,630,820. After division by $2^{64}$ this upper bound is strictly below the required mass. At exactly 47,749 factors, the same lower bound on mass caps the largest prime at 596,286 and forces the first 46,716 eligible primes. Indeed, omitting any prime through 568,792 leaves too little mass even after taking the first 47,750 eligible primes and deleting just that prime.

Write $v=Fw$ with $F$ the product of those 46,716 forced primes. The identity $uev'=d^2(v-1)$ gives $ueF'w\equiv-d^2\pmod F$. Reduce this congruence modulo the product of the first 2,000 forced primes. The least positive residue for $w$ has 24,927 bits, while $596286^{47749-46716}$ has only 19,819. This excludes that size for every $p$. [Reproducible bounds and residue test](../code/test_large_prime_count.py)

## A convergent sum weighted by the proposed prime

For any fixed $\beta<1/4$ with $\beta>0$, apply the same moment bound to the first divisor argument. Choosing $j$ with $(1-1/j)/4\ge\beta$ gives
$$
 B(X,Y)\ll_\beta X(\log(2X))^{O_\beta(1)}Y^{-\beta}.
$$
Fix $0\le\eta<\beta$ and divide $e$ into intervals $X/2<e\le X$, with $X$ a power of two. Write $S_X=\sqrt{\log X\log\log X}$. Within an interval the pairs with $x\le\exp(aS_X)$ contribute $O(\exp(-(c-a\eta)S_X))$ to the weighted reciprocal sum, for any fixed $0<c<\sqrt{2/3}$. Choose $a>0$ with $a\eta<c$. For larger $x$, divide into dyadic intervals starting at $\exp(aS_X)$. The displayed tail bound gives a geometric sum of size at most $(\log(2X))^{O_\beta(1)}\exp(-a(\beta-\eta)S_X)$. Both bounds are summable over dyadic $X$. The weighted result restricts how frequently large values of $e'/d$ can occur and permits an individual prime witness.

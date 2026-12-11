# Recovering a partner after removing one prime

Fix a squarefree core $d>1$ and write $u=d'$. Suppose $e=d+ux$ is squarefree, coprime to $d$, and satisfies $e'=dx$. For a prime $q\mid e$, put $F=e/q$ and $h=dF-uF'$. Bado's determinant identities give

$$
hq=uF+d^2,\qquad hx=F^2+dF',\qquad hq^2=d^2q+ue.
$$

In particular $h>0$. The first two identities also follow by substituting $e=qF$ and $e'=qF'+F$. The results below allow any number of prime factors of $e$. [Bado, Sections 4 and 5](https://www.researchgate.net/publication/413848342_PRIME_RECIPROCAL_SUMS_AND_ARITHMETIC-DERIVATIVE_TWO-CYCLES)

## Restrictions for each of the 335 progressions

Write $d=2abc$ for a recorded core and $D$ for the product of the 17 primes through 73 outside the core. The progression imposes $D\mid e$. Choose any partner prime $q>73$, so that $D\mid F$. Such a prime always exists since $e$ has at least 60 prime factors. We have $\gcd(h,duF)=1$. Indeed $d$ and $F$ are coprime to $u$, and $F$ is coprime to $F'$ by squarefreeness. Reduction of $h=dF-uF'$ at the primes of $uF$ and of $hq=uF+d^2$ at the primes of $d$ gives the assertion. Thus **$h=1$ or $h\ge79$**. [Recorded progressions](../results/size61-progressions.jsonl) · [Cardinality certificates](bado-partner-support.md)

For each $p\in\{a,b,c\}$ the identity $hx\equiv F^2\pmod p$ gives $(h\mid p)=(x\mid p)$, where the parentheses denote the Legendre symbol. Also $u^2x=hq^2-d^2q-du$. The odd squares $q^2,u^2$ equal 1 modulo 8, and $d^2q\equiv4\pmod8$. Hence

$$
h\equiv x+du+4\pmod8.
$$

Among the reduced classes modulo $8abcD^2$ lifting each recorded class modulo $D^2$, these tests give 32 groups of equal size. The moduli $8,a,b,c,D^2$ are pairwise coprime, there are four odd classes modulo 8, and half the nonzero residues modulo each odd core prime are squares. Only one of the 32 groups permits $h=1$. For each group, enumerate positive odd $h$ coprime to $duD$ until the first one with the specified signs and class modulo 8. This gives lower bounds for $h$.

| Lower bound for $h$ | Groups meeting the bound out of $335\cdot32$ |
| ---: | ---: |
| 79 | 10,385 |
| 200 | 4,265 |
| 500 | 605 |
| 1,000 | 18 |
| 1,500 | 1 |

The largest lower bound is 1,693. It occurs at $d=2\cdot19\cdot43\cdot73$ for $x\equiv3\bmod8$ and Legendre signs $(-,+,-)$ in that order. A lower bound $h\ge m$ gives the exact upper bound $m q^2\le d^2q+u(d+ux)$ for every $q>73$ in that partner. These class counts apply to the original 17 congruences with unrestricted partner size. A specified cardinality can restrict the class modulo 8 further. [Exact calculation](../code/partner_prime_defects.py) · [Cardinality residues](cardinality-residues.md)

## Reconstructing an unknown defect

Let $J$ be any squarefree reference product coprime to $du$. Put $f=\gcd(F,J)$, $M=J/f$, and define $0\le c<uJ$ by

$$
c\equiv-(uJ')^{-1}\pmod J,\qquad dJc\equiv1\pmod u .
$$

For $p\mid f$, the equation for $F$ gives $uF/p\equiv-h\pmod p$, and $uJ'c\equiv-1\pmod p$. Hence $F\equiv hcJ\pmod{p^2}$. The same congruence holds modulo $u$, since $dF\equiv h\pmod u$. For some integer $n$ this gives

$$
F=hcJ-unf^2,\qquad
\frac{c}{uJ}-\frac{n}{hM^2}=\frac{F}{huJ^2}.
$$

The fraction $n/(hM^2)$ is reduced. A prime dividing $h$ divides neither $F$ nor $uf$, so cannot divide $n$. A prime dividing $M$ divides $J$ and divides neither $F$ nor $uf$, so again cannot divide $n$. From the reduced denominator $b$ one therefore recovers **both** $M=\gcd(b,J)$ and $h=b/M^2$. This works even if $M$ and $h$ share primes.

Suppose $F\le Y$, $h\le L$ and $2YL M^4<uJ^2$. Let $R=\lfloor\sqrt{(uJ^2-1)/(2YL)}\rfloor$ and $B=LR$. Then $M^2\le R$ and $b=hM^2\le B$. The approximation error is less than $1/(2bB)$ because $2F M^2B\le2YL R^2<uJ^2$. Any different fraction of denominator at most $B$ is at least $1/(bB)$ from $n/b$. Hence **one nearest fraction of denominator at most $B$ recovers the only possible pair $(F,h)$**. When $J\mid F$, take $M=1$ and $B=L$ under $2YL<uJ^2$.

For example, with coefficients $d=u=1$, the product $F=2\cdot3\cdot7\cdot47=1974$ has $F-F'=5$. Use $J=3\cdot5\cdot7\cdot47$, $Y=2000$, $L=5$. Its reduced denominator is $125$, so $M=5$ and $h=5$. Direct enumeration with $F\le2000$, $6\mid F$, an even count of at least four distinct primes and $1\le F-F'\le8$ gives exactly $(1806,1)$ and $(1974,5)$. The search recovers both. [Regression tests](../code/test_partner_prime_defects.py)

With $J=D$ we also get a single progression for $q$ at fixed $h$. Set $C=Dc$. Then $F\equiv h C\pmod{uD^2}$ and $hq=uF+d^2$ give

$$
q\equiv u C+d^2 h^{-1}\pmod{(uD)^2}.
$$

The same reduction speeds up the finite search. If $J$ divides a larger reference $P$ and $c_P$ is its residue, then $P c_P$ solves all the congruences for $Jc_J$. Consequently $c_J\equiv(P/J)c_P\pmod{uJ}$. This lets each prefix supply the residues for all its subsets.

## A bounded exclusion at every cardinality

For **all 335 progressions**, if $q>73$ and $h\le10^6$, then $F>10^{143}$. Thus $hx=F^2+dF'>10^{286}$, giving **$x>10^{280}$** throughout this sector and **$x>10^{286}$** when $h=1$. For $x\le10^{280}$ this also gives $10^6q^2<d^2q+u(d+ux)$ for every partner prime $q>73$. These statements allow composite $x$.

For each core let $s$ be the saved lower bound for the even count of primes of $e$. Then $F$ has an odd count of at least $s-1$ eligible primes. Write $V$ for the product of the first $s-1$ eligible primes. On 255 rows $V>10^{143}$ already. For example, at $\{2,59,61,71\}$ the inequality $hx\ge V^2>10^{3277}$ holds at every defect. [Cardinality ledger](../results/core-partner-bounds.csv)

On the other 80 rows set $Y=10^{143}$ and $L=10^6$. A possible $F$ has reciprocal sum at least $(dV-L)/(uV)$. Start with the 17 compulsory primes and apply the [rank search](partner-reconstruction.md#applying-the-test-to-the-original-335-progressions) with that lower bound and the odd cardinality. Given a reference $J$ and a lower bound $G$ on the shared product at a candidate rank, $uG^4>2YLJ^2$ guarantees joint recovery of $F,h$. For a known divisor $f$ use $uf^2>2YL$ instead. At any actual complete product this latter test applies since $uV^2>2YL$ on every searched row. The reciprocal-sum comparisons round upwards for prime contributions and downwards for the required mass.

The search visited 1,903,132 prefixes, including 412,888 handled at a known divisor, and checked 14,546,532 reference sets. Across these checks 86 reconstructed pairs reached the required progression and size range. **Every one failed the integer division $h\mid uF+d^2$.** Counts of checks can include repeats. [Certificate program](../code/partner_prime_defects.py)

A second run used the direct CRT calculation at each reference and enumerated the individual convergents through denominator $\lfloor\sqrt{LuJ^2/(2Y)}\rfloor$, with the additional bound $b\le L$ at a known divisor. It retained 439 pairs. Of these, 318 failed the division for $q$, 105 failed at a prime divisor of $F$, and 16 failed the reciprocal-sum bound.

## Removing the bounds on both unknowns

For an individual product $F$ and defect $h$, suppose $2hFM^4<uJ^2$. The fraction $n/b$ above then has error less than $1/(2b^2)$, so Legendre's criterion makes it a continued-fraction convergent of $c/(uJ)$. For a convergent below that rational put $\delta=cb-uJn$. The equations give

$$
\delta=M(F/f),\qquad F=(J/M)(\delta/M),\qquad h=b/M^2 .
$$

Thus a finite continued fraction covers **all** products and defects satisfying the individual inequality. For a prime $q$ removed from an actual partner, let $t=(J/f)(F/f)$ be the product of the primes in exactly one of $F,J$. Substitution of $hq=uF+d^2$ shows that the individual inequality is precisely

$$
q>2t^2\left(1+\frac{d^2}{uF}\right).
$$

Along the Euclidean algorithm the absolute errors $\lvert cb-uJn\rvert$ decrease. Once $J\delta<V$, every subsequent product is too small. The verifier retains positive errors with $2b\delta<uJ$, $M^2\mid b$, and $b$ coprime to $duD$. It checks $F\ge V$, $\gcd(\delta/M,J)=1$, the division for $q$, the prime-divisor conditions on $F$, and its required reciprocal sum. [Continued-fraction criterion](https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/DiophantineApproximation/Basic.html)

Take $J$ to be each initial segment of the eligible primes, from 17 through $s+16$ primes inclusive. Across all 335 cores these are 61,238 references. The calculation checked 1,175,431 pairs in the progression. Of these, 1,158,904 gave a nonintegral $q$, 11,504 failed at a prime divisor, and 5,016 failed the reciprocal-sum bound. For the last seven, a base-2 Fermat test proved the proposed $q$ composite. Consequently every partner and every one of these references satisfies

$$
q\le2t^2\left(1+\frac{d^2}{uF}\right).
$$

All seven final pairs also fail independently on reciprocal mass. Trial division of their $F$ through 16,000,000 found just one additional prime divisor beyond a million, namely 7,878,569 at $d=353722$. In ascending order of $d=94202,97838,168838,276086,353722,390074,419018$, the remaining cofactors have at most 119, 87, 149, 193, 206, 223 and 221 prime factors, respectively, by the bit-length bound. On each pair the known reciprocals plus this many copies of the largest possible remaining reciprocal fall below $(dF-h)/(uF)$. All seven have $h=1$.

This restriction applies to every prime $q>73$ of $e$, without an upper bound on the cardinality, $q$, $x$, $F$ or $h$. Partners farther from the reference products remain possible.

To reproduce the finite calculations from the problem folder, run

~~~sh
python code/partner_prime_defects.py
python -m unittest discover -s code -p test_partner_prime_defects.py
~~~

## Counting partners with a large prime factor

For fixed $d$, $1/3<\alpha\le1/2$ and fixed $\lambda>0$, the number of partners $e\le X$ with some prime factor $q\ge\lambda e^\alpha$ satisfies

$$
\#\{e\}\ll_{d,\alpha,\lambda}
X^{1-3\alpha/2}\sqrt{\log X/\log\log X}.
$$

At the square-root scale the exponent is $1/4$. Both $x$ and the partner cardinality are unrestricted here. The general fixed-core bound without the large-factor hypothesis has exponent $1/2$. [General divisor bound](bado-prime-sieve.md#a-stronger-bound-from-the-exact-equality)

To prove the estimate, take $E<e\le2E$, $P\le q<2P$ and $Y=E/(2P)$. Thus $Y<F\le4Y$. From $hq=uF+d^2$ we have $h\ll_d Y/P$ for large $E$. The bound $q^2\le d^2q+ue$ ensures $P=O_d(\sqrt E)$ and hence $Y\to\infty$. Let $k$ be the maximum number of distinct primes in an integer at most $2E$ and put $T=2uk$. We have $k\ll\log E/\log\log E$ from $k!\le2E$. For the bins under consideration $P\gg_{\lambda} E^\alpha$, so $h\le Y/(4T)$ once $E$ is sufficiently large.

Fix $h$ and set $Z=\sqrt{YT/h}$, $A=Z/T$. In an increasing prime prefix of $F$ with product $G<Z$, the remaining product $v=F/G$ is at least $2h$. If $p$ is its least prime, then

$$
1\le dG-uG'=uG\,v'/v+h/v\le uGk/p+1/2,
$$

so $p\le TG$. Stop at the first prefix reaching $Z$, which exists since $F\ge Y\ge Z$. That prefix has a divisor $A\le f\le Z$. Indeed, for any prefix obeying $p\le TG$ at each step and any $1\le z$ up to its product, one finds a divisor between $z/T$ and $z$. Upon appending $p$ to $G$, use the preceding prefix for $z\le G$, use $G$ for $G<z<p$, and otherwise multiply a divisor found at $z/p$ by $p$. [Dense-divisor criterion](https://arxiv.org/abs/2101.11585)

For fixed $h,f$, the congruence $uf'(F/f)\equiv-h\pmod f$ fixes $F$ modulo $f^2$. The integrality of $q$ also requires $uF\equiv-d^2\pmod h$. Since $\gcd(h,uf)=1$, these give one class modulo $hf^2$. Summing $1+4Y/(hf^2)$ over integers $A\le f\le Z$ gives $O(\sqrt{YT/h})$ candidates for $F$. Each pair $(F,h)$ determines $q$. Summing over $h\ll_d Y/P$ bounds this bin by $O_d(E\sqrt T/P^{3/2})$. Geometric summation over the dyadic $P$ and then the dyadic $E$ proves the claim.

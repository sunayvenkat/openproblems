# Certifying both identities from congruences on part of the support

Let $P,Q$ be disjoint nonempty sets of primes. Write $m=\prod P$, $n=\prod Q$, $R=mn$, $\sigma(P)=m'/m$, and $J=\sigma(P)\sigma(Q)$. The primes in the union are $p_1<\cdots<p_k$. For each prime $p$, let $T_p$ be the set on the opposite side. Its reciprocal sum has denominator coprime to $p$.

**At every size, a pair is a witness if and only if**
$$
\sigma(T_p)\equiv p\pmod{p^2}
$$
**for the largest $\lceil k/2\rceil$ primes of the union.** Another sufficient and necessary selection is the square-modulus test at $p_k$ together with $\sigma(T_p)\equiv0\bmod p$ at every prime except $p_1,p_k$.

## Why the selected congruences suffice

Put $\Delta=m'n'-mn$. If $p\in P$, then $m'\equiv m/p\bmod p$, so $m'$ is a unit modulo $p^2$ and $m/m'\equiv p\bmod p^2$. Dividing $\Delta$ by the unit $m'n$ gives $\sigma(Q)-m/m'$. Consequently
$$
p^2\mid\Delta\iff \sigma(Q)\equiv p\pmod{p^2},
\qquad
p\mid\Delta\iff \sigma(Q)\equiv0\pmod p.
$$
The same argument with the sets exchanged works for $p\in Q$.

Let $F$ be the product of the largest $\lceil k/2\rceil$ primes. Pair the largest prime with the smallest, then continue pairing the extremes. Every ratio in $F/(R/F)$ is greater than one, and the unpaired middle prime for odd $k$ lies in $F$. In particular $F^2/R\ge p_k/p_1$. To bound the error, use Cauchy–Schwarz and the integral bound for the tail of $\sum j^{-2}$ to obtain
$$
4J\le\left(\sum_{p\mid R}p^{-1}\right)^2
\le k\sum_{j=p_1}^{\infty}j^{-2}<\frac{k}{p_1-1}.
$$
Since $k\le p_k$ and $p_1\ge2$, we have $0<J<p_k/p_1$. Also $p_k/p_1>1$, so
$$
|\Delta|=R|J-1|<R\,p_k/p_1\le F^2.
$$
The tests on the largest half force $F^2\mid\Delta$, giving $\Delta=0$. The second selection instead gives $R\,p_k/p_1\mid\Delta$, which also suffices. Each reciprocal sum is in lowest terms, so $\Delta=0$ gives both $m'=n$ and $n'=m$. Conversely a witness has $\Delta=0$ and passes every test. This proof also allows any other selection of the two kinds of congruences whose combined modulus exceeds $|\Delta|$.

If the total mass $S=\sum_{p\mid R}1/p$ is at least 2, **rounding the half down also works**. Any witness meets this mass condition. Only the odd case $k=2h+1$ needs a proof. Let $F$ now contain just the largest $h$ primes. Pair the $h$ primes above $p_{h+1}$ with $p_2,\ldots,p_{h+1}$. Each difference is at least $2h$ because these primes are odd. The sum of the reciprocals of the smaller entries of the pairs is at least $(S-1/p_1)/2$. Hence
$$
\frac{F^2}{R}
\ge \frac{1}{p_1}\prod_{i=2}^{h+1}(1+2h/p_i)
\ge \frac{1+h(S-1/p_1)}{p_1}
>\frac{k}{2p_1}.
$$
Here $k/(2p_1)>1$ because $2\le S<k/p_1$, and the preceding Cauchy–Schwarz bound gives $J<k/(2p_1)$. This again gives $|\Delta|<F^2$. For example, at size 61 the mass check and the square-modulus conditions on the largest 30 primes suffice.

## After the forward identity in Bado's reduction

Suppose $x=p_k$ is prime, $m=dx$, and $e=m'=d+d'x$ is squarefree and coprime to $m$. If $d\mid e'$, it suffices to check the single congruence $\sigma(e)\equiv x\bmod x^2$. Indeed, the forward identity makes $\Delta=e(e'-dx)$ divisible by $ed$. The square-modulus test at $x$ makes it divisible by $edx^2=Rx$, greater than $|\Delta|$. This gives $e'=dx$ exactly. The condition $d\mid e'$ can be checked by one integer remainder.

For the proposed sets $P=\{2,3,5\}$, $Q=\{31\}$, weak divisibility at 31 holds. The stronger test there gives $31/30\equiv-31\bmod31^2$, so the pair fails. Its two integer comparisons are $31=31$ and $1\ne30$. [Exact witness checker](../code/check_witness.py)

For any nonempty subset $C\subseteq P$, put $c=\prod C$ and $s=\sigma(P\setminus C)$, with $s=0$ for the empty set. A witness has $\sigma(Q)=c/(c'+cs)$, so
$$
\sigma(Q)-c/c'=-\frac{c^2s}{c'(c'+cs)}.
$$
At every $p\mid c$ the denominator is a unit and the difference is divisible by $p^2$. When $2\mid c$, expanding the same fraction modulo 8 yields $\sigma(Q)\equiv c/c'-4|P\setminus C|\bmod8$, since each omitted prime is odd and $c/c'$ has 2-adic valuation 1. This supplies one additional bit even when arbitrarily many primes are omitted.

## A cardinality range for first-power tests alone

Checking $\sigma(T_p)\equiv0\bmod p$ at every prime is equivalent to $R\mid m'n'$, or to mutual divisibility $m\mid n'$ and $n\mid m'$. This makes $J$ a positive integer. If $J\ge2$, the total reciprocal sum must be at least $2\sqrt2$. Among sets of $k$ primes that sum is maximized by the first $k$ primes. Their sum first exceeds $2\sqrt2$ at the **37,963rd prime, 453,329**. Thus at any total cardinality at most **37,962**, mutual divisibility already implies both identities.

The verifier sieves the primes through 453,329 and sums $\lfloor2^{80}/p\rfloor$. Through the preceding prime it adds one unit per term for an upper bound. Including 453,329 it uses a lower bound. Squaring verifies the two strict inequalities against $8(2^{80})^2$. The threshold is for this mass comparison. It gives no example of a false positive above the threshold. [Integer certificate](../code/cardinality_congruences.py)

# Which cube multipliers preserve a representation count?

Let $R(n)$ count ordered nonnegative pairs $(a,b)$ with $a^3+b^3=n$. Fix $N=dm_0^3>0$ with $d$ cube-free, and write $r=\operatorname{rank}F_d(\mathbb Q)$ for $F_d:x^3+y^3=d$. Two unconditional conclusions hold in every rank. The integers $m$ for which $R(Nm^3)=R(N)$ have positive natural density. One can also prescribe a set of allowed primes so that **every** multiplier built from them preserves the count, subject to a bound on exponents at primes $1\bmod3$.

## A set of allowed primes works for all its multipliers

If $r>0$, put $\alpha=r/2$ and $\theta=1/\alpha=2/r$. For each fixed $\epsilon>0$ there is a set $S$ of primes such that

$$
\lim_{x\to\infty}\frac{\#\{p\le x:p\notin S\}}{\pi(x)}=0,
\qquad \sum_{p\notin S}\frac1p<\infty .
$$

Every positive integer $m$ supported on $S$ satisfies $R(Nm^3)=R(N)$ as soon as each split prime $p\mid m$, meaning $p\equiv1\bmod3$, satisfies

$$
v_p(m)\le G(p):=
\frac{p^\theta}
 {(\log(2p))^{2+\theta}\,(\log\log(16p))^{1+\theta+\epsilon}}. \tag{1}
$$

The exponents at $3$ and at inert primes $p\equiv2\bmod3$ are unrestricted, and $S$ includes all but finitely many of those primes. In particular, for **each fixed** $\beta<2/r$ there is such a set $S_{N,\beta}$ allowing $v_p(m)\le p^\beta$ at every split prime. Indeed $p^\beta\le G(p)$ for all sufficiently large primes, so one removes finitely many more primes. Requiring the very same $S$ for every $\beta<\theta$ without these finite removals would amount to allowing every finite multiplier with $v_p(m)<p^\theta$ at its split primes. In rank zero a cofinite $S$ works with arbitrary exponents at every allowed prime. A separate argument using primitive divisors removes the exponent cap entirely at rank one. [Rank-one theorem for arbitrary prime powers](mixed-denominators.md)

For perspective on the critical exponent, the abstract integers $b_p=p^{\lfloor p^\theta/2\rfloor}$ indexed by all sufficiently large split primes satisfy both size bounds (2). Allowing strict critical exponents would require excluding every such prime. This example identifies a limitation of the counting argument for arbitrary denominator sets.

**Excess denominators.** For each positive rational point $P=(U/W,V/W)$ in primitive projective coordinates on $F_d$, put $b(P)=W/\gcd(W,m_0)$. Euclid's lemma gives $W\mid m_0m$ exactly when $b(P)\mid m$. Thus a new positive representation occurs exactly when some integer in $\mathcal B=\{b(P):b(P)>1\}$ divides $m$. The two axial pairs occur throughout the tower precisely when $d=1$. If $r=0$, Mordell–Weil makes $\mathcal B$ finite, so excluding one prime divisor of each of its members proves the rank-zero assertion.

For $r>0$, writing $H=\log b$, one has

$$
\#\{P:\log b(P)\le h\}\ll_{d,m_0}(1+h)^\alpha,\qquad
H\le\tfrac32\log b_+ +O_{d,m_0}(1), \tag{2}
$$

where $b_+$ is the part of $b$ on split primes. Indeed $W\le m_0 b$ and positivity gives $0<U,V\le d^{1/3}W$. On the fixed plane cubic the hyperplane divisor is equivalent to $3(O)$, so the canonical height is bounded by $(\log W)/3+O_d(1)$. The rational points form a lattice of rank $r$ modulo finite torsion in the square root of that height. A ball of radius $O_{d,m_0}(\sqrt{1+h})$ contains $O_{d,m_0}((1+h)^{r/2})$ points. For the second inequality, write $W=W_+W_0$ with $W_0$ supported on the other primes. For each $p\mid W$, both $U,V$ are units at $p$. In $(U+V)(U^2-UV+V^2)=dW^3$ the second factor is a unit at inert $p\mid W$ and has valuation one at $3\mid W$. Hence $W_0^3\mid 3(U+V)$. The identity $4dW^3=(U+V)((U+V)^2+3(U-V)^2)$ gives $W_0^2\le3(4d)^{1/3}W_+$. Now $b\le W$ and $W_+\le m_0 b_+$ yield (2). [Canonical heights on elliptic curves, Silverman, Chapter VIII](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) · [Denominator and height estimates](geometry.md)

**Large prime divisors.** For sufficiently large $H$ let

$$
T(H)=H^\alpha\log H\,(\log\log H)^{1+\alpha\epsilon/4}.
$$

Whenever a member of $\mathcal B$ has a split prime factor exceeding $T(H)$, exclude one such prime. Call the set of these primes $E_1$. In $2^j\le H<2^{j+1}$ their reciprocal sum, counting any repetitions, is $O_{d,m_0,r,\epsilon}(1/[j(\log j)^{1+\alpha\epsilon/4}])$ by (2). This is summable. Further, an excluded prime at most $x$ comes from $H$ with $T(H)<x$. Inverting this increasing bound in (2) gives $\#(E_1\cap[1,x])\ll x/[\log x\,(\log\log x)^{1+\alpha\epsilon/4}]=o(\pi(x))$.

**Small prime divisors.** Consider the remaining $b$ at large $H$ for which $v_p(b)\le G(p)$ at every split $p\mid b$. A $b$ exceeding the cap at a prime cannot divide any admissible $m$. For any split $p\mid b$, one has $p\le T(H)$, so

$$
v_p(b)\log p
 \ll \frac{H}{\log H\,(\log\log H)^{1+3\epsilon/4}}.
$$

This follows by substituting $T(H)$ into $G(p)\log p$, which is increasing for all sufficiently large $p$. By (2), the sum of these contributions is at least $H/2$ for large $H$. There are consequently $\gg\log H\,(\log\log H)^{1+3\epsilon/4}$ distinct split primes available in each such $b$.

Independently exclude each split prime $p$ with probability $\min\{1,(\log\log(16p))^{-1-\epsilon/4}\}$. Denote the excluded set by $E_2$. Its expected reciprocal sum is finite by partial summation from $\pi(x)\ll x/\log x$. Its relative prime density is zero almost surely. Indeed the expected fraction among the first $n$ primes tends to zero, and the variance of their excluded count is at most $n$. Chebyshev's inequality and Borel–Cantelli along $n=2^j$, followed by monotonicity, give the claimed density.

Every remaining $b$ at height $H$ is missed with probability at most $\exp[-c\log H\,(\log\log H)^{\epsilon/2}]$. This uses the lower bound for its number of available primes and the minimum exclusion probability below $T(H)$. By (2) these probabilities have a finite sum over $b$ on dyadic shells. The first Borel–Cantelli lemma gives only finitely many misses almost surely. Exclude one prime divisor of each of these and of each $b>1$ below the initial height cutoff. Removing the union with $E_1,E_2$ leaves the required $S$. The excluded primes obstruct every excess denominator compatible with (1), however many primes divide $m$.

## Every attained count has positive natural density

The size bound (2) gives $\sum_{b\in\mathcal B}1/b<\infty$ and also $\sum_{P}1/W(P)<\infty$ with points counted individually. In rank zero these are finite sums. The density of the integers $m$ avoiding all multiples of members of $\mathcal B$ exists and satisfies

$$
\operatorname{dens}\{m:R(Nm^3)=R(N)\}
 \ \ge\ \prod_{b\in\mathcal B}(1-1/b)>0. \tag{3}
$$

To see this, take a finite $\mathcal F\subset\mathcal B$. For an integer chosen uniformly modulo $\operatorname{lcm}(\mathcal F)$, its prime valuations truncated at the exponents of that modulus are independent by the Chinese remainder theorem. The events $b\nmid m$ are all coordinatewise decreasing, so their intersection has probability at least the product of their probabilities by Harris's inequality. In one coordinate the inequality follows by multiplying the differences of two monotone functions evaluated at independent copies. Conditioning gives the result over a product, and induction gives the many-event version. The density for each finite avoidance condition is its periodic probability. The fraction lost to omitted $b$ for $m\le X$ is at most $\sum_{b\notin\mathcal F}1/b$, uniformly in $X$. Passing to the limit proves (3). [Harris's correlation inequality](https://doi.org/10.1017/S0305004100034241)

In fact (3) admits a lower bound uniform in the baseline $m_0$ on each fixed twist. Exclude one prime of $W/\gcd(W,m_0)$ for every new denominator $W\le m_0^2$. There are at most $s=O_d((1+\log m_0)^{r/2})$ such primes. Multipliers avoiding them have density at least $\prod_{j\le s}(1-1/p_j)\gg1/\log(2+s)$ by Mertens' theorem, where $p_j$ is the $j$th prime. All larger denominators cost at most $m_0\sum_{P:W(P)>m_0^2}1/W(P)\ll_d(1+\log m_0)^{r/2}/m_0$ in upper density, by partial summation of (2) with baseline one. Absorbing finitely many small $m_0$ using (3) gives

$$
\operatorname{dens}\{t:R(d(m_0t)^3)=R(dm_0^3)\}
 \gg_d \frac{1}{\log(2+\log(2m_0))}.
$$

For fixed $d$, $R(dq^3)$ has a limiting probability distribution as $q$ ranges uniformly over $1,\ldots,X$ with $X\to\infty$. Restricting the count to points with $W\le L$ gives a periodic integer-valued function. The fraction where it differs from the full count is bounded by $\sum_{P:W(P)>L}1/W(P)$, uniformly in $X$. This proves convergence in total variation by finite approximation. If the value $k=R(dm_0^3)$ occurs, the progression $q=m_0m$ together with (3) gives it mass at least $m_0^{-1}\prod_{b\in\mathcal B}(1-1/b)>0$.

**Quantitative tails.** For every fixed positive-rank $d$, the density $D_d(k)=\operatorname{dens}\{q:R(dq^3)\ge k\}$ is $\ll_d\exp(-c_d k^{2/r})$. Indeed (2) gives fewer than $k-2$ points with $W\le\exp(c k^{2/r})$ for sufficiently small $c=c(d)>0$. The probability of a larger denominator dividing $q$ is at most its reciprocal sum, and partial summation gives $\sum_{P:W(P)>e^t}1/W(P)\ll_d(1+t)^{r/2}e^{-t}$.

There is a sharper description in terms of $m_d(k)$, the least multiplier giving at least $k$ unordered representations. At positive rank there are no rational axial or equal-coordinate points, so the event has density $D_d(2k)$. Write $\lambda_k=\log m_d(k)$. Whenever $\lambda_k/(k\log k)\to\infty$,

$$
-\log D_d(2k)=\lambda_k+O_d\!\big(k\log(2+\lambda_k)\big)
 \sim\lambda_k. \tag{4}
$$

All multiples of $m_d(k)$ give $D_d(2k)\ge e^{-\lambda_k}$. Conversely, each witnessing set of $k$ unordered pairs has a least common denominator $L\ge m_d(k)$ and occurs on a set of density $1/L$. In the shell $j\le\log L<j+1$ there are at most $(C_d(2+j)^{r/2})^k$ such sets by (2), since each denominator is at most $L$. The corresponding probability sum is at most $\sum_{j\ge\lfloor\lambda_k\rfloor}e^{-j}(C_d(2+j)^{r/2})^k$. This bound applies directly to each finite range $q\le X$ by counting multiples. Successive terms have ratio at most $e^{-1/2}$ for all large $k$ in the indicated range, which proves (4).

There is also an exact-count version. For each attained $k$ let $m_d^{\mathrm{exact}}(k)$ be the least multiplier with exactly $k$ unordered representations, and put $\lambda_k^{\mathrm{exact}}=\log m_d^{\mathrm{exact}}(k)$. On multiples of $m_d^{\mathrm{exact}}(k)$ the uniform preservation estimate gives the exact-count set density at least $c_d e^{-\lambda_k^{\mathrm{exact}}}/\log(2+\lambda_k^{\mathrm{exact}})$. Conversely, at any multiplier with exactly $k$ representations, the lcm of all $k$ denominators gives precisely those same representations. Hence the shell proof applies with $j\ge\lfloor\lambda_k^{\mathrm{exact}}\rfloor$. Whenever $\lambda_k^{\mathrm{exact}}/(k\log k)\to\infty$ along attained $k$, the negative logarithm of their exact-count density is asymptotic to $\lambda_k^{\mathrm{exact}}$. This includes all three ranks in the next paragraph.

The fixed-rank bounds imply $\lambda_k\gg_d k^3,(k/\log k)^2,k^{4/3}$ in ranks one, two, three respectively. Conversely a box of coefficient vectors of side length $J$ in a Mordell–Weil basis contains $\gg_d J^r$ positive points for every large $J$, by real equidistribution. Their denominators clear at one integer whose logarithm is $O_d(J^{r+2})$. Thus $\lambda_k\ll_d k^{1+2/r}$ in every positive rank. In particular (4) has additive error $O_d(k\log(2k))$ in ranks one through three. At rank one, a sharper calculation gives **$-\log D_d(2k)\sim 4Hk^3/(27\mathfrak b^2)$**, where $H=\widehat h(\phi P)$ for a Mordell–Weil generator $P$, $\phi(u,v)=(-uv,u^3)$, and $\mathfrak b>0$ is the absolute constant defined by the divisor-set optimization in the linked proof. [Fixed-rank bounds and the box construction](geometry.md) · [Rank-one leading constant and extremal multiplier](rank-one-extremal-constant.md)

As a finite check, exhaustive enumeration for $1\le m\le120$ and $N=19$ gives excess denominators $2,3,35$, each for two ordered points. The unordered reduced pairs are $(3,5)/2$, $(1,8)/3$, and $(33,92)/35$. At $N=19\cdot6^3$ the same check gives four base pairs and two new pairs at excess denominator $35$. These computations verify the divisibility description over the stated range. They also illustrate why preserving a particular count can require excluding small inert or ramified primes.

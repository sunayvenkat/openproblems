# Smooth parts in short intervals

## What does the catalog ask?

### Takeaway

Let $s_t(m)$ be the product of all prime-power factors of $m$ having prime base less than $t$. Let $f(n,t)$ count the distinct values in the list $s_t(n+1),\ldots,s_t(n+t)$. Does $f(n,t)\ge ct$ hold for one absolute $c>0$ at every shift and length? Erdős Problems AI lists this as open. [Conjectures.io target](https://conjectures.io/problems/erdos461-erdos-461) · [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/primes/E0461)

### Cited Findings

- Erdős and Graham record a lower bound of order $t/\log t$. The current wiki gives a finite-period reduction. [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/primes/E0461)
- A June 2026 forum argument by Pr_Huang already obtains $\inf_n f(n,t)\le(1-e^{-\gamma}+o(1))t$ from the exact one-point mass $V_t/u$ and a truncation upper bound. The argument below reuses this constant and calculation. [Erdős Problems forum, 16 June 2026](https://www.erdosproblems.com/forum/thread/461)
- We use Mertens' estimates for prime sums and products and McDiarmid's bounded-differences inequality. [Mertens](https://doi.org/10.1515/crll.1874.78.46) · [McDiarmid](https://doi.org/10.1017/CBO9781107359949.008)

### Inferences

If $p^{e_p}\ge t$ for every prime $p<t$, the number of distinct gcds of the interval elements with $M=\prod_{p<t}p^{e_p}$ equals $f(n,t)$. Every smooth part below $t$ agrees with its gcd. Every larger smooth part and its gcd both occur only at that position, since any repeated divisor divides a positive difference less than $t$. Natural density over shifts in the theorem below therefore means the exact proportion in a period. The Chinese remainder theorem makes the coordinate residues independent.

### Gaps

The period reduction supplies no lower estimate on the least value within a period. The cited forum argument gives the same constant as an upper bound on the minimum. The literature search did not establish priority for the concentration estimate below.

## What happens for a typical shift?

### Takeaway

For each fixed $\epsilon>0$, some $b_\epsilon,c_\epsilon>0$ give the following bound for all sufficiently large integer $t$. The natural density of shifts satisfying
\[
\left|f(n,t)/t-(1-e^{-\gamma})\right|>\epsilon
\]
is at most $2\exp(-c_\epsilon t^{b_\epsilon}\log t)$. Here $\gamma$ is Euler's constant, and the limiting proportion is approximately $0.4385405$.

### Cited Findings

- Mertens' formulas give $V_t=\prod_{p<t}(1-1/p)\sim e^{-\gamma}/\log t$ and $\sum_{p\le y}\log p/(p-1)=\log y+O(1)$. The second estimate also follows by adding a convergent series to Mertens' first estimate. [Mertens](https://doi.org/10.1515/crll.1874.78.46)
- A function of independent coordinates with coordinate oscillations at most $c_p$ has two-sided deviation probability at most $2\exp(-2z^2/\sum c_p^2)$ at distance $z$ from its mean. [McDiarmid](https://doi.org/10.1017/CBO9781107359949.008)

### Inferences

**Single-position distribution.** In natural density over $m$, the valuations $v_p(m)$ for $p<t$ are independent, and each has distribution $\Pr(v_p=k)=(1-1/p)p^{-k}$. Hence $\Pr(s_t(m)=j)=V_t/j$ for every $j$ having no prime factor at least $t$, with probability zero for all other $j$. For fixed $0<a\le1$ this gives
\[
\Pr(s_t<t^a)=V_t\sum_{j<t^a}1/j=a e^{-\gamma}+o(1).
\]
For fixed $a>1$ the same formula becomes the upper bound $\Pr(s_t<t^a)\le a e^{-\gamma}+o(1)$, since some $j$ can be ineligible. These estimates use natural density with $t$ fixed, followed by $t\to\infty$.

If $Z_S(u)$ counts the positions in an interval with smooth part at least $u$, then for $0<\eta<1/2$,
\[
Z_S(t)\le f(n,t)\le t^{1-\eta}+Z_S(t^{1-\eta}).
\]
The lower bound uses uniqueness of the large parts, and the upper bound counts each possible small value at most once. Averaging and letting $\eta$ decrease to zero already proves $\mathbb E f(n,t)/t\to1-e^{-\gamma}$.

**Uniform control of small primes.** Fix $0<\delta<\eta<1/2$, put $y=t^\delta$, and split $s_t(m)=B(m)L(m)$ into prime-power factors with prime bases $p\le y$ and $y<p<t$, respectively. Set $h_p=\lceil\log t/\log p\rceil$. On an arbitrary interval of length $t$, at most $\pi(y)$ positions are divisible by any $p^{h_p}$ with $p\le y$. On the other positions the aggregate $\log B(m)$ is at most
\[
\sum_{p\le y}\sum_{1\le a<h_p}\log p\,(t/p^a+1)
\le t(\log y+O(1))+\pi(y)\log t .
\]
It follows that at most $(\delta/\eta+o(1))t$ positions have $B(m)>t^\eta$, uniformly in the shift.

**Conditional expectations.** Sample $n$ uniformly modulo $M$ with $e_p=\lceil 2\log t/\log p\rceil$, large enough to decide all thresholds used below. Fix the residues for $p\le y$. Let $\mu$ be the conditional expectation of $f/t$ over the other coordinates. At any position, $L$ has the same threshold probabilities as for fully random prime valuations. In the following lower bound the second and subsequent probabilities can therefore be evaluated in the fully random model,
\[
\mu\ge \Pr(L\ge t)\ge\Pr(s_t\ge t^{1+\eta})-\Pr(B>t^\eta)
\ge 1-(1+\eta)e^{-\gamma}-\delta/\eta-o(1).
\]
The final term for $B$ follows by the preceding uniform positional bound and averaging. For the upper bound, a position with $s_t\ge t^{1-\eta}$ and $B\le t^\eta$ has $L\ge t^{1-2\eta}$. Apply the uniform positional bound inside each interval, giving
\[
\mu\le t^{-\eta}+\Pr(L\ge t^{1-2\eta})+\delta/\eta+o(1)
\le1-(1-2\eta)e^{-\gamma}+\delta/\eta+o(1).
\]
Taking $\eta$ sufficiently small in terms of $\epsilon$ and then $\delta$ sufficiently small in terms of $\eta\epsilon$ puts every conditional mean within $\epsilon/2$ of $1-e^{-\gamma}$ for large $t$.

**Concentration.** Resampling a coordinate $p>y$ can change only the two residue classes of positions divisible by $p$ before or after resampling. This affects at most $2\lceil t/p\rceil\le4t/p$ entries. Replacing one entry of a list changes its number of distinct entries by at most one. Consequently the sum of squared coordinate oscillations of $f$ is at most
\[
16t^2\sum_{p>y}p^{-2}\ll t^2/(y\log y),
\]
using dyadic intervals and the elementary prime-counting upper bound. McDiarmid at distance $\epsilon t/2$ gives $2\exp(-c_\epsilon y\log y)$, uniformly over the fixed coordinates. Averaging over them proves the theorem with $b_\epsilon=\delta$.

### Gaps

The probability estimate permits exceptional shifts. The modulus has logarithm of order $t$, so multiplying the exceptional density bound by the period does not prove that the exceptional set is empty.

## What remains for a uniform bound?

### Takeaway

It would suffice to prove that a fixed positive proportion of each interval has smooth part exceeding $t/K$, with a fixed $K$.

### Cited Findings

- A common divisor of two distinct interval members is less than $t$. [Erdős Problems AI](https://erdosproblems.ai/wiki/problems/primes/E0461)

### Inferences

Every smooth part at least $t/K$ occurs at most $\lceil K\rceil$ times in a length-$t$ interval, whereas there are at most $t/K$ different integers below that threshold. These two observations give the equivalence in the takeaway upon adjusting the constants. Looking just for two prime factors exceeding $\sqrt{t}$ cannot give a uniform proof. When $n$ is divisible by sufficiently high powers of every prime below $t$, every $1\le i<t$ has truncated smooth part exactly $i$, and none can have two such prime factors.

### Gaps

The proof leaves the minimum of $f(n,t)/t$ over all shifts unresolved.

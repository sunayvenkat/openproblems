# The largest prime on one side and the smallest on the other

Every witness satisfies both inequalities
$$
\max P>33\min Q,\qquad \max Q>33\min P .
$$
If $L=\max P$ tends to infinity and $y=\min Q$, the separation grows. With $B_1$ the prime reciprocal constant and logarithms natural,
$$
 y\ll L^{\exp(-1/(\log\log L+B_1))}.
$$
In particular $\log(L/y)\ge(1-o(1))\log L/\log\log L$. The conclusions apply to every pair of cardinalities.

Write $m=\prod P$, $n=\prod Q$, $s=\sum_{p\in P}1/p$, $H(t)=\sum_{p\le t}1/p$ and $\vartheta(t)=\sum_{p\le t}\log p$. The two identities give $n=ms$ and $\sum_{q\in Q}1/q=1/s$. It suffices to bound $y$ in terms of $L$, since the sides can be interchanged. [Exact cofactor identities](../README.md#checking-a-candidate)

## Maxima through one million

Take any integer band $a\le L\le b$ and suppose $y\ge L/33$. Write $F$ for the product of primes of $Q$ through $b$, $T=n/F$ and $f=\sum_{q\mid F}1/q$. Empty products are 1. Let $\Pi_b$ be the product of all primes through $b$. Since $P,Q$ are disjoint, $mF\le\Pi_b$ and $s\le H(b)-f$. Consequently
$$
 F^2 T\le \Pi_b H(b),\qquad
 1\le (H(b)-f)(f+C)
$$
for any upper bound $C$ on $\sum_{q\mid T}1/q$.

Start with the lower bound $h=0$ on the number of prime factors of $F$. For every such lower bound, $F$ is at least the product of the first $h$ primes at or above $a/33$. This bounds $T$ from above. The number of its factors is at most the greatest $k$ for which the product of the first $k$ primes above $b$ fits that budget. The sum of those $k$ reciprocals is a valid $C$.

If $H(b)+C<2$ the quadratic inequality is impossible. Otherwise it requires
$$
 f\ge \frac{H(b)-C-\sqrt{(H(b)+C)^2-4}}{2}.
$$
Even the first $h$ eligible primes contribute only the sum of their reciprocals. Find the least count attaining the lower bound, or discard the band if every eligible prime through $b$ is insufficient. Repeat whenever the count grows. All **981** consecutive bands $[a,\min(10^6,\lfloor1.01a\rfloor)]$, starting at 2 and taking the next integer after each right endpoint, are discarded.

The certificate uses integer upper bounds $\lceil2^{48}/p\rceil$ for scaled reciprocals. Replacing $H(b)$ and $C$ by these upper sums preserves the quadratic inequality. Adding one to the floored square root gives an upper bound for the radical, yielding a lower bound for the smaller root. For product bounds, the bit length of $p^{32}$ minus one bounds $32\log_2p$ from below, and adding one bounds it from above. The program verifies $H(b)<4$, so $32\log_2 H(b)<64$. Its prime table extends past the first outside product exceeding each budget. Run `python code/opposite_prime_ranges.py` from the problem folder. [Exact finite certificate](../code/opposite_prime_ranges.py)

An independent enumeration used bands ending at $\min(10^6,a+\max(1,\lfloor a/137\rfloor))$, reciprocal units $10^{-16}$, and the bit lengths of $p^{16}$. In each band it tried every possible inside count $h$ until the minimum product exceeded the budget. If $A,C$ are upper bounds for $H(b)$ and the outside mass, and $M$ is an upper bound for the first $h$ eligible reciprocals, put $v=\min(M,\max(0,(A-C)/2))$. The maximum of $(A-f)(C+f)$ over $0\le f\le M$ equals $(A-v)(C+v)$. In **1,232 bands** all **6,164,524** such maxima were strictly below 1.

## Larger maxima

For $L\ge10^6$ put $t=L/33$, $w=\log t>10.3$ and $c=\log 33$. The reciprocal mass of the partner primes above $L$ is at most
$$
 \frac{\log n}{L\log L}\le
 \frac{\vartheta(L)+\log H(L)}{L\log L}
 < C,\qquad C=\frac{1.01}{\log L}.
$$
Here $\vartheta(L)<(1+1/36260)L$ and $\log H(L)\le\log L$. We also use $B_1<0.262$ and, for $u>10372$,
$$
 \left|H(u)-\log\log u-B_1\right|\le E(\log u),\qquad
 E(v)=\frac1{10v^2}+\frac4{15v^3}.
$$
[Dusart, *Estimates of some functions over primes without R.H.*, Proposition 5.1 and Theorem 6.10](https://arxiv.org/pdf/1002.0442) · [Independent bound on the constant](two-prime-members.md#every-larger-prime-core)

Suppose $y\ge t$ and write $S=\sum_{p<t}1/p>1$. Disjointness through $L$ gives $s+1/s\le H(L)+C$. Also $1/s\le H(L)-S+C$ because $Q$ has no primes below $t$. Together these imply
$$
 S+1/S\le H(L)+C.
$$
Indeed, if $s\ge S$, use monotonicity of $v+1/v$ for $v\ge1$. If $s<S$, use $1/S<1/s$ in the second inequality.

The prime sum estimates give $S\le\log w+0.264$ and
$$
 H(L)-S+C\ \le\ \log(1+c/w)+2E(w)+e^{-w}+\frac{1.01}{w+c}.
$$
The term $e^{-w}$ includes a possible prime at $t$. For $w\ge10.3$ one has $2E(w)+e^{-w}<0.03/w$. Also $\log(1+v)\le v/(1+v/3)$ for $0\le v\le3$, by comparing derivatives. Therefore
$$
 S(H(L)-S+C)
 \le(\log w+0.264)
 \left(\frac c{w+c/3}+\frac{0.03}{w}+\frac{1.01}{w+c}\right)<1.
$$
For the last strict bound, each $(\log w+0.264)/(w+d)$ decreases for $w\ge10.3$ and $0\le d\le c$. At $w=10.3$, $\log w+0.264<2.604$ and the three terms in parentheses are respectively less than $0.306$, $0.003$ and $0.074$. Their product bound is $2.604(0.383)<1$. This contradicts the necessary inequality and proves $L>33y$.

## Growth of the separation

The argument above gives $\sum_{q\in Q,\,q>L}1/q=O(1/\log L)$. Since $s\le H(L)$ and $y<L$, it follows that
$$
 \frac1{H(L)}\le\frac1s\le
 H(L)-\sum_{p<y}\frac1p+O(1/\log L).
$$
If $y\ge\sqrt L$, applying the displayed prime sum estimate at $L$ and $y$ gives
$$
 \log\log y\le \log\log L-\frac1{\log\log L+B_1}
                   +O(1/\log L).
$$
Exponentiating gives $\log y\le e^{-1/(\log\log L+B_1)}\log L+O(1)$, as claimed. If $y<\sqrt L$, this last bound already holds for large $L$. Expanding the exponential gives the stated lower bound on $\log(L/y)$.

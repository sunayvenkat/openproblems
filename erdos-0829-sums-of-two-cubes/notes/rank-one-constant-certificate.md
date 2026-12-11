# A numerical enclosure of the rank-one constant

The universal constant in the [rank-one maximum theorem](rank-one-extremal-constant.md) satisfies

\[
 \boxed{0.228190589688712\ \le b\le\ 0.228384533659428}.
\]

Consequently the coefficient \(6(b/2)^{2/3}\) of the maximum lies between \(1.41144\) and \(1.41225\), and the coefficient \(4/(27b^2)\) of the least-multiplier asymptotic lies between \(2.84029\) and \(2.84513\). These last two enclosures follow by cubing or by cross multiplication.

The [standalone Node verifier](../code/check_829_rank_one_constant.mjs) uses no packages. Run it with Node 24 as follows.

~~~text
node check_829_rank_one_constant.mjs
~~~

The default run took 4.8 seconds and printed the following bounds with outward rounding.

| Quantity | Lower bound | Upper bound |
| --- | ---: | ---: |
| Truncated double integral | 0.680644609784259 | 0.680644609784280 |
| Omitted part of the integral | 0 | 0.000067315226971 |
| Euler product, including the factor \(1/3\) | 0.335508346667279 | 0.335508348345231 |
| Relaxed constant \(b_3\) | 0.228361947696712 | 0.228384533659428 |
| Excess \(b_3-b\) | 0 | 0.000171358008000 |

## Integrating the relaxed problem

Keep the 95 integers \(s=2^i3^j\le65536\). Write \(I=(1/3,2/3)\). The indicator \(\mathbf1_I(\{st\})\) changes at \((3h+1)/(3s)\) and \((3h+2)/(3s)\). The common integer denominator \(3\cdot2^{16}\cdot3^{10}=11609505792\) gives 543,080 intervals on \(0<t<1/2\). Reflection supplies the other half.

For each interval and reward count \(r\), let \(C_r\) be the least cost \(\sum_{s\in D}J_2(s)\) of a divisor-closed subset \(D\) with that reward. Each row with fixed \(j\) is an initial segment in \(i\), and its length weakly decreases as \(j\) increases. The verifier obtains all \(C_r\) by dynamic programming over row lengths. It independently compares this procedure with exhaustive enumeration for every reward pattern at smooth cutoff six.

Take the upper concave hull of the points \((C_r,r)\) starting at \((0,0)\). For each consecutive increment \((\Delta C,\Delta r)\), the hull contributes \((\Delta r-\Delta Cx^2)_+\) to the upper envelope, since its slopes decrease. Its integral is \((2/3)\Delta r\sqrt{\Delta r/\Delta C}\). Only 1,860 distinct radicals occur. The verifier encloses each using integer square roots at scale \(10^{15}\). All breakpoints, costs and hull comparisons use exact integers.

Intersecting a full divisor-closed set with \(s\le65536\) preserves closure. The most the discarded terms can add is the sum of their individual positive parts. Each \(\{st\}\) is uniform in \(t\), so the omitted integral is at most \((2/9)\sum_{s>65536}J_2(s)^{-1/2}\) over these smooth integers. The complete sum is \((1+2/\sqrt3)(1+3/\sqrt{32})\) by two geometric series. For the prime prefactor the verifier multiplies the local factors through 10000. Beyond that cutoff their logarithms sum to at most \(\sum_{n>10000}n^{-3}\le 1/(2\cdot10000^2)\).

## Bounding the loss when full divisibility is restored

Use \(c=\sqrt{\zeta(2)}\) and \(z\) from (6) in the [variational proof](rank-one-extremal-constant.md). Let \(D\) maximize the problem with only the divisions by two and three required. A newly added divisor \(i\) lies below \(cz/5\). It divides a maximal element \(k i\in D\) with \(k\) divisible by a prime exceeding three. Every maximal element in \(D\) has reward one, since removing one of reward zero strictly improves the objective. Also \(ki\le cz\), because its cost \(J_2(ki)/z^2\) cannot exceed one.

Write \(i=ar\), with \(r\) smooth and \(\gcd(a,6)=1\). If a smooth \(s<z/i\) satisfied \(\{s i\alpha\}\in I\), adding \(si\) and its divisors within the \(a\)-block would have total normalized cost at most

\[
 \frac{J_2(a)}{z^2}\sum_{u\mid sr}J_2(u)=\frac{J_2(a)(sr)^2}{z^2}
 \le (si/z)^2<1 .
\]

Because \(i\) is missing, so is \(si\). The addition supplies at least one reward and contradicts optimality.

Put \(x=i/z\) and \(t=\{i\alpha\}\). Let \(S(x)\) be the largest smooth integer below \(1/x\) and \(T(x)\) the largest integer at most \(c/x\) divisible by some prime exceeding three. The absence of a rewarding smooth multiple implies \(\|t\|\le1/(3S(x))\). Indeed the test with \(s=1\) gives \(\|t\|<1/3\). Consecutive smooth numbers \(s_0,s_1\) have \(s_1/s_0\le2\), so \(s_1\|t\|<2/3\) after the preceding test and the next test reduces the bound to \(1/(3s_1)\). Rational boundary values of \(t\) cannot occur for positive \(i\). The existence of the rewarding non-smooth multiple \(ki\) gives \(\|t\|>1/(3T(x))\). We may enlarge \(c\) throughout to \(c'=1283/1000\).

Restoring \(i\) costs at most \(J_2(i)/z^2\). For any bounded Riemann-integrable weight on a compact \((x,t)\)-region, the normalized measure with mass \(z^{-3}J_2(i)\) at \((i/z,\{i\alpha\})\) tends to \(x^2\,dx\,dt/\zeta(3)\). This follows by expanding \(J_2(i)=\sum_{h\mid i}\mu(h)(i/h)^2\), applying irrational equidistribution to each fixed \(h\), and bounding the tail by a constant times \(\sum_{h>H}h^{-3}\). Consequently

\[
 b_3-b\le
 \frac{1}{\zeta(3)}\int_0^{c'/5}x^2\,\frac23
 \left(\frac1{S(x)}-\frac1{T'(x)}\right)_+ dx,
\]

where \(T'\) uses \(c'\). The verifier uses the full \(t\)-interval below \(x=1/1000\), and integrates the sharper bound exactly up to directed rounding on each remaining interval cut by \(1/s\) and \(c'/k\). Integral-test bounds for \(\zeta(2)\) and \(\zeta(3)\) certify \(c<c'\) and control the prefactor. This gives the last line of the table. The coarser repair argument charging every \(i\le cz/5\) would give \(0.004680221958781\).

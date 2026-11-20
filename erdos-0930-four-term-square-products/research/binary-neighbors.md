# Balancing indices near a power of two

**Theorem.** Let two disjoint positive blocks of four consecutive integers have square joint product, with odd and even Pell indices \(r\) and \(2h\). Write
\[
 (3+\sqrt8)^j=U_j+\sqrt8\,V_j,\qquad
 V_j=T_h(t),
\]
where \(t\ge2\) is the fundamental integral Pell coordinate of their common square class and \(T_n\) is the first-kind Chebyshev polynomial. If \(|j-2^k|\le7\) for any \(k\ge1\), the block starts are \(33,1680\). In particular every Mersenne balancing index and every Fermat balancing index except 5 are excluded. The exponent \(k\), both marked indices and both block starts have no imposed upper bound. The order of the blocks is unrestricted.

The finite congruence assertion proved below requires only \(\gcd(rh,30030)=1\). The existing single-block exclusions give this for two blocks because \(4\nmid 2h\) and neither marked index has a prime divisor among \(3,5,7,11,13\). The result applies also when \(h>1\). [Single-block exclusions](indices.md) · [Odd prime indices](prime-indices.md) · [Luca and Walsh, pp. 282–285](https://hrcak.srce.hr/file/27924#page=2)

## A common exponent in several finite fields

The mixed Pell equations imply \(4T_r(t)+5=y^2\), \(U_j^2=8V_j^2+1\), and the even-index block starts at \((U_j-3)/2\). Reduction of the first equation modulo 8 makes \(t\) odd since \(r\) is odd. Then \(T_h(t)=V_j\) is odd. The recurrence \(V_{j+2}=6V_{j+1}-V_j\), \(V_0=0,V_1=1\), gives \(j\) odd. Thus the offsets to test are \(b=j-2^k\in\{-7,-5,-3,-1,1,3,5,7\}\). [Pell reduction](odd-pairs.md) · [Original simultaneous equations](https://hrcak.srce.hr/file/27924#page=3)

Fix an odd prime \(\ell\), put \(v=V_j\bmod\ell\), and omit \(v=\pm1\). The roots of \(z+z^{-1}=2v\) have the same order \(d\) in the cyclic group of order
\[
 G=\ell-\left(\frac{v^2-1}{\ell}\right).
\]
Use this field only when all the prime divisors of \(G\) belong to \(S=\{2,3,5,7,11,13\}\). If \(a+a^{-1}=2t\), then \(a^h\) is one of the two roots for \(v\). The element \(a\) lies in the same group. Indeed \(a\) is split or has norm one over \(\mathbb F_\ell\). Moving from one group to the other on taking the \(h\)-th power would put \(a^h\) in their intersection \(\{\pm1\}\). As \(h\) is coprime to \(G\), \(a\) and \(a^h\) have the same order \(d\). Consequently a genuine mark must satisfy
\[
          5+4T_e(v)\ \text{is a square or zero modulo }\ell,
          \qquad e\equiv rh^{-1}\pmod d .
          \tag{1}
\]
For several fields, the same unit \(e\) modulo the least common multiple of their orders satisfies every test. Interchanging the two roots replaces \(a\) by \(a^{-1}\) and preserves every half-trace. The order \(d\) is the smallest divisor \(d\mid G\) with \(T_d(v)=1\), since \(z^d+z^{-d}=2\) exactly when \(z^d=1\).

## Reducing infinitely many powers to 79 exponents

In each auxiliary field the certificate verifies
\[
          (3+\sqrt8)^{\,2^{20}(2^{60}-1)}=1
          \quad\text{in }\mathbb F_\ell[X]/(X^2-8),\quad \sqrt8=X.
          \tag{2}
\]
For \(k\ge20\), the difference \(2^{k+60}-2^k\) is a multiple of this exponent. Hence every local condition at \(j=2^k+b\) repeats after 60 steps in \(k\). The range \(1\le k\le79\) includes the full periodic part and the initial segment. Representatives with \(j<1\) have \(k<20\). The three representations of \(j=1\) and three of \(j=5\) likewise lie strictly before the periodic part. Thus preserving either exceptional integer preserves only these individual exponents.

First take all 209 odd primes \(\ell\le10\,000\) satisfying (2) and put \(L=55\,440\). Every prime dividing \(L\) belongs to \(S\), so \(rh^{-1}\bmod L\) is a unit. For each representative intersect the restrictions (1) with \(d\mid L\) on those units. Taking one element from each pair \(\{e,-e\}\) gives the same test. Of the 621 representatives with \(j>1,\ j\ne5\), precisely seven survive. For each survivor the checker gives an additional list of primes satisfying (2). Starting with the single class modulo 1, lift the current residues from \(M\) to \(\operatorname{lcm}(M,d)\) for the next prime and retain each unit satisfying (1). This induction enumerates every possible common exponent. The greatest prime used is 898,561. [Self-contained Python certificate](binary-neighbors.py)

| \(b\) | \(k\) | Additional fields | Final exponent modulus | Largest surviving set after a field | Final count |
|---:|---:|---:|---:|---:|---:|
| −7 | 63 | 16 | 1,478,400 | 4,096 | 0 |
| −5 | 62 | 25 | 461,260,800 | 1,848 | 0 |
| −3 | 61 | 16 | 838,656 | 504 | 0 |
| −3 | 62 | 16 | 1,153,152 | 1,134 | 0 |
| −1 | 25 | 16 | 200,200 | 1,344 | 0 |
| −1 | 61 | 22 | 345,945,600 | 1,200 | 0 |
| 7 | 54 | 12 | 109,200 | 384 | 0 |

The checker verifies primality by trial division, uses exact arithmetic for (1) and (2), and retains vanishing square tests. It recovers \(e=1\) in all six representations of \(j=1,5\). A separate calculation using the pre-existing modular Pell and Chebyshev implementations reproduced the surviving representatives and empty final intersections. Running the linked file with Python 3.9 or later reproduces the table.

## The boundary and the remaining problem

At \(j=1\) the even-index block would start at zero. At \(j=5\) one has \(U_5=3363,\ V_5=1189\). The roughness of \(h\) forces \(h=1\), since \(h>1\) would give \(h\ge17\) and \(T_h(t)\ge T_6(2)=1351>1189\). Thus the even start is 1680 and \(4\cdot1189+5=69^2\) yields the odd start 33. Their square class is \(d=39270\), as \(1189^2-1=36d\). Every odd mark in this square class gives \(3\mid y\), since \(1189\equiv1\bmod3\). In their simultaneous system \(X=y\), and Luca and Walsh prove at most one positive solution in the \(3\mid X\) case. Thus the indicated partner is unique. [Luca and Walsh, pp. 284–285](https://hrcak.srce.hr/file/27924#page=4) · [Bauer and Bennett, §4](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf#page=4)

The earlier result for \(j=2^k\pm1\) assumed \(37\mid rh\). The calculation here removes that condition and covers the next three odd neighbors on each side as well. The primary papers above do not give this exclusion. Global uniqueness for balancing indices farther from powers of two, and the unconditional density-zero question for all admissible balancing indices, remain open. [Earlier degree-37 congruence](class37-local.md) · [Conditional density theorem](earlier-starts-sophie-primes.md) · [Catalog entry for the broader Erdős problem](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0930)

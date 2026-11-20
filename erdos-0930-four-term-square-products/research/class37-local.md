# A congruence for the first remaining prime index in the four-term problem

The subsequent class-number certificate eliminates the prime 37 from every marked Pell index at every height. The local descent and congruence computations below form part of that proof. [Complete degree-37 exclusion](class37.md)

Let \(B(n)=n(n+1)(n+2)(n+3)\) and \((3+\sqrt8)^j=U_j+\sqrt8 V_j\). For two disjoint positive blocks with square joint product, write \(t\) for the fundamental integral Pell coordinate of their common squarefree part. Write \(r\) and \(2h\) for their odd and even indices. The earlier reductions give an odd \(j\ge3\), an integer \(t\ge2\), and
\[
 V_j=T_h(t),\qquad 4T_r(t)+5=Y^2,\qquad
 4T_{2h}(t)+5=U_j^2 .
\]
Here \(T_k\) is the first-kind Chebyshev polynomial. The even block starts at \((U_j-3)/2\). All prime divisors of \(r\) and \(h\) are at least 37. The order of the two blocks is unrestricted. [Pell reduction](odd-pairs.md) · [Excluded prime indices](prime-indices.md) · [Luca and Walsh](https://hrcak.srce.hr/file/27924)

**Theorem.** If \(37\mid rh\), then
\[
       j\equiv 1\ \text{or}\ -1\pmod {32\,057\,588\,742\,379\,200}.
       \tag{1}
\]
If \(37\mid h\) or \(r=37\), the same assertion holds with the 67-digit modulus
\[
 N=1256998794820406054006136619592131842330822730761557868022702142400 .
 \tag{2}
\]
Thus (1) rules out every \(2\le j<32\,057\,588\,742\,379\,199\) for that whole family, including arbitrary powers and cofactors of 37 in \(r\). Its modulus factors as
\[
 2^6\,3^4\,5^2\,7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31\cdot37 .
\]
One and the same neighbor of \(j\) must therefore be divisible by every prime through 37. In particular the entire families \(j=2^a\pm1\), \(a\ge1\), are excluded for positive blocks in this branch. For \(a\ge2\) the neighbor other than \(2^a\) has 2-adic valuation one, and \(2^a\) lacks the required odd factors. A prime \(j\equiv3,5\bmod8\) also rules out 37 in either index at every height.

The underlying single-block result is independent of the Pell recurrence. For every integer \(2\le v\le 10^{167}\), \(4T_{37}(v)+5\) is a nonsquare. A positive solution \(v\ge2\) at any height would give a nontrivial unramified quadratic extension of \(\mathbb Q(2^{1/37})\) in which every prime over each of 39 specified rational primes splits. All assertions use individually verified ideal generators. [Certificate checker](class37-local.py) · [514 generators](class37-local.jsonl.gz)

## Splitting at principal primes

Suppose \(4T_{37}(v)+5=y^2\) for \(v\ge2\). Reduction modulo 8 forces \(v\) odd. Put \(\theta=2^{1/37}\), \(K=\mathbb Q(\theta)\), \(c=1+2v\theta+\theta^2\), and \(\gamma=2(\theta+\theta^{-1})\). We have \(4v+\gamma=\theta^{36}c\). The norm of \(c\) is \(y^2\), from \(2T_{37}((z+z^{-1})/2)=z^{37}+z^{-37}\). The ordinary Hilbert class field contains \(K(\sqrt c)\). Here this statement also allows a trivial extension. [Details of the descent](prime-indices.md) · [Milne, *Class Field Theory*, chapter V](https://www.jmilne.org/math/CourseNotes/CFT.pdf)

For completeness, outside \(2,3,37\) the conjugates of \(\gamma\) have distinct reductions. For distinct 37th roots of unity \(\zeta^i,\zeta^k\), their difference factors as \(2\theta(\zeta^i-\zeta^k)(1-\theta^{-2}\zeta^{-i-k})\). Vanishing of the final factor would give \(4\equiv1\). Thus a prime dividing \(4v+\gamma\) over such a rational prime is unique and has residue degree one. The square norm gives even valuation. At 3 a root of \(X^{37}-2\) different from \(-1\) has order 74, whereas \(\theta+\theta^{-1}\in\mathbb F_3\) would put it in \(\mathbb F_9^\times\). Only the degree-one root \(-1\) can contribute, again with even valuation. At 37 the shift \((X+2)^{37}-2\) is Eisenstein. At 2 the difference \(c-(1+\theta)^2=2(v-1)\theta\) has valuation at least \(75>2v_\theta(2)=74\), so \(c\) is a local square. It is positive at the real place. These facts give the required unramifiedness and real splitting.

Every principal prime ideal of \(K\) consequently splits in \(K(\sqrt c)\). At its odd residue field the reduction of \(c\) must be a square, with zero allowed. For each certificate row let \(q\) be its rational prime, \(f\) its monic irreducible factor of \(X^{37}-2\bmod q\), and \(g\) the integer polynomial specified by its 37 coefficients. The checker verifies
\[
              f\mid g\bmod q,\qquad |N_{K/\mathbb Q}(g(\theta))|=q^{\deg f}.
\]
The discriminant of \(X^{37}-2\) is a unit at the selected primes, so these two tests prove that \(g(\theta)\) generates the particular prime associated to \(f\). To check irreducibility, if \(q\not\equiv1\bmod37\) the binomial has one linear root and its other irreducible factors all have degree \(\operatorname{ord}_{37}(q)\). This follows by letting Frobenius act on the translates of the linear root by 37th roots of unity. Hence a divisor of that degree greater than one is irreducible. At \(q\equiv1\bmod37\) only linear factors are used.

In a finite extension of \(\mathbb F_q\), the quadratic character is the character of the norm to \(\mathbb F_q\). Thus for each certified factor we test
\[
 \operatorname{Res}_X(f(X),X^2+2vX+1)\in\{s^2:s\in\mathbb F_q\}.
\]
For example, reducing \(f\) modulo the quadratic to \(aX+b\) makes the resultant \(b^2-2vab+a^2\). Exact enumeration gives the same two surviving residues, \(v=1,-1\bmod q\), at every one of the 39 primes. Conversely both always pass, as \(c\equiv(1\pm\theta)^2\). At these primes \(1\pm\theta\) are units, so every prime over \(q\) splits even when only some of its ideals supplied witnesses. [Exact norms by integer determinants](prime-class-check.py) · [Finite-field and CRT computation](class37-local.py)

## The lower bound for the coordinate

Put \(P=\prod q\) over the 39 rational primes. Modulo \(2P\) the admissible odd coordinates have \(2^{39}\) residue classes. Starting at 1, a switch of the sign at \(q\) adds
\[
             -2(2P/q)\bigl((2P/q)^{-1}\bmod q\bigr) \pmod {2P}.
\]
Split the primes into groups of 19 and 20 and enumerate the subset sums within each. For each sum \(a\) on the first side, including the initial 1, the least possible cyclic sum at least 2 is found by binary search in the sorted second list starting at \(2-a\bmod 2P\). This accounts for every class. The least resulting odd integer above 1 is
\[
\begin{split}
&150581199944210281189917907035577411843755709896264247010348516384164311935041113942\\[-2pt]
&\hphantom{0}065184616885639940195070896398321447864330154902060824759907270896882662860961597191 .
\end{split}
\]
The two lines are consecutive digit strings. This 168-digit integer itself is \(3\bmod7\), where \(4T_{37}(3)+5\equiv3\) is a nonsquare. Hence the coordinate bound also holds through this endpoint. A second calculation assigned alternating primes to coprime moduli \(A,B\), with the factor 2 in \(A\). For each root \(x\bmod A\), it minimized \(x+A((y-x)A^{-1}\bmod B)\) above 1 over the roots \(y\bmod B\), using the sorted residues of \(yA^{-1}\). This gave the same minimum across all \(549\,755\,813\,888\) sign choices.

The remaining possibility always requires a nontrivial class-field extension. For if \(c\) were a square in \(K\), so would \(4v+\gamma\) be. For the \(2^{18}-1\) mixed trace sign patterns the nearest-integer distances in the prime-index trace argument are all greater than \(10^{-6}\), verified by rational interval isolation. At \(v>34\cdot37^2\cdot10^6/4\) its trace error is smaller than this distance. In the all-equal sign case the same estimate forces \(v\) to be a square, and subtraction of \(2\sqrt v\) from the field square root gives a nonzero algebraic integer of absolute norm below one. The two height ranges overlap. An unconditional proof that the ordinary class number of \(K\) is odd would therefore eliminate 37 at all heights. [Trace inequality and equal-sign argument](prime-indices.md) · [Rational sign intervals](odd-index-traces.py)

## Transferring the congruences to both block indices

Let \(D_q\) be the order of \(\beta^2\) in the split or nonsplit torus at \(q\), for \(\beta=3+\sqrt8\). It is the first positive \(d\) with \(V_d=0\bmod q\). The norm equation \(U_j^2=1+8V_j^2\) gives
\[
 V_j\equiv0\bmod q\ \Longleftrightarrow\ j\equiv0\bmod D_q,\qquad
 V_j\equiv\pm1\bmod q\ \Longleftrightarrow\ j\equiv\pm1\bmod D_q .
\]
Indeed the latter case gives \(U_j=\pm3\), hence \(\beta^j\in\{\pm\beta,\pm\beta^{-1}\}\). Conversely these four values all give \(V_j=\pm1\).

If \(37\mid r\), write \(b=r/37\) and \(v=T_b(t)\). Since \(v\equiv\pm1\bmod q\), composition gives \(T_b(V_j)=T_h(v)\equiv\pm1\bmod q\). The two eigenvalues of a trace \(x\) solve \(z+z^{-1}=2x\) and lie in a group of order \(q-1\) or \(q+1\). The displayed condition on \(V_j\) implies that the order of its eigenvalue divides \(2b\). For a positive integer \(s\) let \(R(s)\) be the product of all its prime powers at primes greater than 31. Every prime divisor of \(b\) exceeds 31, so at least one of
\[
              T_{R(q-1)}(V_j),\qquad T_{R(q+1)}(V_j)
\]
is \(1\) or \(-1\bmod q\). This remains valid at either repeated eigenvalue \(z=\pm1\).

The table counts the classes modulo \(D_q\) passing this necessary condition and the oddness of \(j\), before comparison to previous rows. If a previous modulus \(m\) already requires \(j\equiv\pm1\bmod m\), a candidate \(k\bmod D_q\) must satisfy \(k\equiv\pm1\bmod\gcd(m,D_q)\). At each row these tests leave exactly \(1,-1\bmod D_q\). For moduli with gcd greater than two the signs have to agree, so they combine into a single sign modulo their lcm.

| \(q\) | \(D_q\) | Classes before comparison |
|---:|---:|---:|
| 6733 | 481 | 2 |
| 2267 | 162 | 2 |
| 191 | 95 | 2 |
| 3329 | 832 | 4 |
| 103231 | 51615 | 892 |
| 11311 | 5655 | 56 |
| 47 | 23 | 2 |
| 3541 | 1771 | 28 |
| 101 | 51 | 2 |
| 401 | 100 | 16 |
| 2801 | 700 | 56 |

The resulting modulus is exactly that of (1). If \(r=37\), then \(b=1\), so directly \(V_j\equiv\pm1\bmod q\) at all 39 primes.

If \(37\mid h\), put \(v=T_{2h/37}(t)\). Then \(4T_{37}(v)+5=U_j^2\), and thus
\[
           2V_j^2-1=T_{37}(v)\equiv\pm1\bmod q.
\]
This allows the three residue classes \(0,\pm1\bmod D_q\). Start at \(q=13099\), whose period is 6550. The oddness of \(j\) excludes zero there. If another period has gcd greater than two with the current modulus, only the same sign can survive, and again zero is impossible. Taking lcm until no further extension is possible yields (2), a multiple of (1). This calculation also applies to \(r=37\). It uses the same certificates in either chronological order of the blocks.

## Scope and literature check

Bauer and Bennett exhibit \((33,1680)\) and prove infinitude for three or more blocks of width four. Luca and Walsh study the quartic with fixed squarefree part and give its Pell description. The signed-trace inequality and the exclusions up to 31 are inputs from the earlier notes. The calculations above isolate 37 by splitting at principal ideals, including primes of residue degree greater than one. The records checked give no independent priority or peer-review confirmation for the resulting moduli. The classes \(j\equiv\pm1\) contain arbitrarily large integers, and primes other than 37 are still possible factors of the marked indices. [Bauer and Bennett, §§2 and 4](https://www.math.ubc.ca/~bennett/Erdos-Graham.pdf) · [Luca and Walsh](https://hrcak.srce.hr/file/27924) · [Status of the broader Erdős problem](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0930)

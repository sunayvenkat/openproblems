# A polynomial upper bound for every block length

## Which upper bound answers the 1977 question?

### Takeaway

For every fixed \(k\ge3\), the least \(m>n\) for which \(A(n,k)\mid A(m,k)\) satisfies \(f(n,k)\ll_k n^{k-1}\) for all \(n\ge1\). In particular each fixed \(k>5\) satisfies the all-starts alternative of the upper-bound question of Erdős and Straus, with any fixed \(0<\delta<1\) in \(f(n,k)<n^{k-\delta}\) for all sufficiently large \(n\).

### Cited findings

- Erdős and Straus asked on p. 64 whether some power saving over \(n^k\) holds for every or almost every large start at lengths \(k>5\). Their paper already gives quadratic upper bounds at lengths \(3,4,5\). [Original paper, p. 64](https://www.renyi.hu/~p_erdos/1977-18.pdf#page=2)

### Inferences

Fix \(k\ge6\), write \(B(X)=\prod_{i=1}^k(X+i)\), and put
\[
D_i=(i-1)!(k-i)!,\qquad C_i=\binom{k-1}{i-1},\qquad
L_i(X)=\frac{(-1)^{i-1}}{D_i}\prod_{s\ne i}(X+s).
\]
These cardinal polynomials satisfy \(L_i(-j)=\boldsymbol 1_{i=j}\), and at every positive integer \(n\),
\[
L_i(n)=(-1)^{i-1}\binom{n+i-1}{i-1}\binom{n+k}{k-i}\in\mathbb Z.
\]
Any polynomial \(F\) of degree at most \(k-1\) constructed below is an integer linear combination of \(1,L_1,\ldots,L_k\) and maps each \(-i\) to \(\{-1,\ldots,-k\}\). Consequently \(B(F(X))/B(X)\) is a polynomial with coefficients in \(\mathbb Z[1/(k-1)!]\). Indeed the monic divisor \(B(X)\) divides the numerator over \(\mathbb Q[X]\) since it has \(k\) distinct roots there. Monic polynomial division preserves the coefficient ring. At any positive input \(n\), every prime \(p>k-1\) therefore has \(v_p(B(F(n)))\ge v_p(B(n))\), whenever the numerator is nonzero.

For \(1\le j\le k\) define the positive integer
\[
K_j(n)=\prod_{p\le k-1}p^{\max(0,v_p(B(n))-v_p(D_j))}.
\]
The product of the \(j-1\) block terms preceding \(F(n)+j\) is a multiple of \((j-1)!\), and the product of the \(k-j\) terms following it is a multiple of \((k-j)!\). These divisibilities hold for consecutive integers of either sign. Thus \(K_j(n)\mid F(n)+j\) suffices at every small prime. Together with monic division this proves \(B(n)\mid B(F(n))\).

For each prime \(p\le k-1\), freeze one position \(b_p\) that maximizes \(v_p(n+b_p)\) in the earlier block. For any other index \(i\),
\[
 v_p(n+i)\le v_p(|i-b_p|),
\tag{1}
\]
since \(p^{v_p(n+i)}\) divides both terms. Let \(I\) be the unfrozen indices. Where two frozen indices are required, add an arbitrary second one if the original choices all coincide.

### Gaps

The argument gives a uniform exponent and a constant that may depend on the width. It leaves the least attainable growth exponent for each width open.

## Why do many interpolation choices force a return?

### Takeaway

A pigeonhole argument controls all small-prime valuations simultaneously. The necessary coefficient inequality holds for every \(k\ge22\).

### Cited findings

- For \(22\le k\le63\) the inequalities are verified by direct integer arithmetic in the accompanying finite certificate. [Verification program](verify_upper_widths.py)

### Inferences

Set \(j=\lfloor(k+1)/2\rfloor\) and \(a=\min(j-1,k-j)=j-1\). Freeze at least two positions as described above. Define
\[
G=\gcd\bigl(K_j(n),\,L_i(n)\ (i\in I)\bigr),\qquad
M=\operatorname{lcm}(1,\ldots,k-1).
\]
Then
\[
K_j(n)/G\mid M C_j.
\tag{2}
\]
Indeed \(D_i\mid(k-1)!\) and, for all \(i\in I\), (1) gives \(v_p(n+i)\le v_p(M)\). When \(v_p(K_j)>0\), the identity
\[
v_p(K_j)-v_p(L_i(n))=v_p(n+i)+v_p(D_i)-v_p(D_j)
\]
shows that its positive part is at most \(v_p(M)+v_p(C_j)\). For \(v_p(K_j)=0\) the claim is immediate. Taking the maximum over \(i\in I\) proves (2).

If \(j^{|I|}>MC_j\), form \(\sum_{i\in I} e_iL_i(n)\) with \(0\le e_i\le a\). These \(j^{|I|}\) choices occupy at most \(K_j/G\) residue classes modulo \(K_j\), since all are multiples of \(G\). Two distinct choices have the same residue. Their difference \(d_i\) satisfies \(|d_i|\le a\), some \(d_i\ne0\), and \(K_j\mid H(n)\), where \(H(X)=\sum_{i\in I}d_iL_i(X)\). Each frozen node is a zero of \(H\), and some other node is a nonzero value, hence \(2\le\deg H\le k-1\). The two maps \(F_\pm=-j\pm H\) send all earlier nodes into the target interval and satisfy \(K_j\mid F_\pm(n)+j\). The finite set of possible polynomials \(H\) depends only on \(k\). Uniformly over this set, \(|H(n)|-j>n\) for all sufficiently large \(n\). Choose the positive witness \(m=|H(n)|-j\). It satisfies \(m\ll_k n^{k-1}\).

Here \(|I|\ge k-\max(2,\pi(k-1))\). The lcm bound \(\operatorname{lcm}(1,\ldots,s)\le4^s\) follows by induction. Write \(\Lambda(s)\) for that lcm. The quotient \(\Lambda(2b)/\Lambda(b)\) divides \(\binom{2b}{b}\); the quotient \(\Lambda(2b+1)/\Lambda(b+1)\) divides \(\binom{2b+1}{b}\). Each new prime power lies above the corresponding half-interval, contributes its prime once to the quotient, and supplies a carry in the binomial valuation. Use \(\binom{2b}{b}\le 2^{2b}\) and \(\binom{2b+1}{b}\le 2^{2b}\), the second because its equal twin coefficient already accounts for the other half of the available sum.

For \(k\ge64\), counting residues \(1,5\bmod6\) and the primes 2 and 3 gives \(\pi(k-1)\le k/3+2\), hence \(|I|\ge3k/5\). Since \(j\ge32\),
\[
j^{|I|}\ge 32^{3k/5}=8^k>4^{k-1}2^{k-1}\ge MC_j .
\]
For \(22\le k\le63\), the minima of
\(\lfloor j^{k-\pi(k-1)}/(MC_j)\rfloor\) on \(22\ldots31,\ 32\ldots47,\ 48\ldots63\) are respectively \(2,891,493598409194\). This finishes all widths from 22 onward.

**Extra degree saving at large widths.** Given \(0<\varepsilon<1\) and all sufficiently large \(k\) in terms of \(\varepsilon\), the same construction gives
\[
 f(n,k)\ll_k n^{k-1-\lfloor(1-\varepsilon)\log_2 k\rfloor}.
\]
Put \(t=\lfloor(1-\varepsilon)\log_2 k\rfloor\). Alongside the residue class of \(\sum e_i L_i(n)\bmod K_j\), retain the \(t\) integer moments \(\sum_{i\in I}e_i(-1)^{i-1}C_i i^r\), for \(0\le r<t\). The number of choices for the \(r\)th moment is at most \(1+2k^{r+1}2^{k-1}\), since \(|e_i|\le k\) and \(\sum C_i=2^{k-1}\). The logarithm of the total number of possible data is bounded by
\[
 O(k)+t k\log2+O(t^2\log k)
 \le(1-\varepsilon)k\log k+o(k\log k).
\]
The logarithm of the number of inputs is \(|I|\log j=(1+o(1))k\log k\), using the elementary prime-counting bound \(\pi(k)=o(k)\). The same pigeonhole argument gives a nonzero \(H\) with two fixed zeros whose first \(t\) coefficient moments vanish. The coefficient of \(X^{k-1-r}\) in \(\prod_{s\ne i}(X+s)\) is the elementary symmetric polynomial of order \(r\) in \(\{1,\ldots,k\}\setminus\{i\}\). As a function of \(i\), it is a polynomial of degree \(r\), by the generating function \(\prod_{s=1}^k(1+s z)/(1+iz)\). Since \(1/D_i=C_i/(k-1)!\), the top \(t\) coefficients of \(H\) therefore all vanish. The divisibility and positivity arguments are unchanged.

### Gaps

The argument constructs a polynomial from a finite set for each input \(n\). It makes no assertion that a single polynomial works at every input.

## How do the remaining sixteen lengths follow?

### Takeaway

For \(6\le k\le21\), one cardinal polynomial suffices for every input. A product estimate guarantees a coefficient between 1 and \(k-1\).

### Cited findings

- The displayed integer bounds and the two exceptional comparisons are recomputed from their definitions by a standalone certificate using only Python's standard library. [Verification program](verify_upper_widths.py)

### Inferences

Retain the original frozen positions, with no extra frozen index required. For \(i\in I\) let
\[
s_i=\prod_{p\le k-1}p^{\max(0,v_p(|i-b_p|)-v_p(C_i))}.
\]
With \(j=1\), the formulas \(D_1/D_i=C_i\), \(v_p(L_i(n))=v_p(B(n))-v_p(n+i)-v_p(D_i)\), and (1) imply \(K_1(n)\mid s_iL_i(n)\). If \(s_i\le k-1\), then \(F=-1-s_iL_i\) takes the two allowable values \(-1,-1-s_i\) at all \(k\) nodes. We obtain \(B(n)\mid B(F(n))\). Reflection \(F\mapsto-k-1-F\) preserves \(B(F(n))\) up to sign. Choose the orientation with positive leading coefficient. Since \(1\le s_i\le k-1\), there are finitely many choices and all have degree \(k-1\ge2\). For sufficiently large \(n\) this gives the required return.

Put
\[
 E_p(k)=\max_{1\le b\le k}\sum_{i\ne b}
     \max(0,v_p(|i-b|)-v_p(C_i)),\qquad
 M_k=\prod_{p\le k-1}p^{E_p(k)},\qquad h=k-\pi(k-1).
\]
Then \(\prod_{i\in I}s_i\) divides \(M_k\), since the sum defining each exponent includes all the unfrozen indices. As \(|I|\ge h\), it suffices that \(M_k<k^h\). Direct evaluation gives:

| \(k\) | \(h\) | \(M_k\) | \(k\) | \(h\) | \(M_k\) |
|---:|---:|---:|---:|---:|---:|
|6|3|60|14|8|259459200|
|7|4|720|15|9|29059430400|
|8|4|5040|16|10|1307674368000|
|9|5|5040|17|11|40864824000|
|10|6|5040|18|11|694702008000|
|11|7|100800|19|12|308756448000|
|12|7|1108800|20|12|5866372512000|
|13|8|19958400|21|13|234654900480000|

Only \(k=8,16\) fail the strict numerical test. At \(k=8\), if every \(s_i\ge8\), select four of them. Because \(8^2 9^2>5040\), at least three equal 8. Their product cannot divide \(5040=7!\), since \(v_2(7!)=4<9\). At \(k=16\) select ten. Because \(16^7 17^3>15!\), at least eight equal 16, whereas \(v_2(15!)=11<32\). This settles the last two widths. The finite initial starts are absorbed in the constant using \(f(n,k)\le n+B(n)\).

### Gaps

The polynomial degree \(k-1\) has not been proved optimal. Absolute priority for the interpolation construction and the resulting upper bound is unverified.

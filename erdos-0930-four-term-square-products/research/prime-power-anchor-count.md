# Counting prime-power indices from the four individual factors

Let \(T_s\) be the Chebyshev polynomial of the first kind and \(H(n)=n^2+3n+1\). For every \(\epsilon>0\),
\[
 \#\{2\le v\le X:\ 4T_{p^a}(v)+5\text{ is a square for some odd prime }p,\ a\ge1\}
 \ll_\epsilon X^{3/4+\epsilon}.                                      \tag{1}
\]
The bound also holds for every odd index that is prime or powerful. An integer is powerful if each prime dividing it occurs at least twice. In particular the bases of the powers in the indices can be composite. The estimate counts integral bases and does not yield uniqueness on the exponentially sparse subsequence of balancing bases. The independent estimate for unrestricted odd indices, including 1, covers a broader set. [General odd-index count](cyclotomic-base-count.md) · [Luca and Walsh's original Pell-index question](https://hrcak.srce.hr/file/27924#page=2)

## Factoring the four terms

Suppose \(Y^2=4T_s(v)+5\), \(Y>0\), \(v\ge2\), and \(s=p^a\) with \(p\ge5\). Write \(o=(Y-3)/2\), \(h_i=o+i\) for \(0\le i\le3\). The pairs of indices are \(\{0,3\}\) and \(\{1,2\}\). Denote the partner of \(i\) by \(i'\), and put
\[
 A_i=\gcd(h_i,v-1)\quad(i=0,3),\qquad
 A_i=\gcd(h_i,v+1)\quad(i=1,2),\qquad G=24p .
\]
Then
\[
 h_i=A_i b_i^2,\quad A_0A_3=v-1,\quad A_1A_2=v+1,
 \qquad A_i-i\equiv o\pmod G.                                      \tag{2}
\]

Indeed set \(\alpha=v+\sqrt{v^2-1}\). The integers
\[
 L_\pm=\alpha^{-(s-1)/2}\frac{\alpha^s\pm1}{\alpha\pm1}
\]
are odd, by pairing inverse powers in the geometric sums. We have \(h_0h_3=(v-1)L_-^2\), \(h_1h_2=(v+1)L_+^2\). For a prime \(\ell\ne 2,p\) dividing \(L_\pm\), reduce \(\alpha\) in \(\mathbb F_{\ell^2}\). At \(\alpha=\pm1\) the sums take values among \(\pm1,\pm s\), so the root is distinct from \(\pm1\). Its order is \(p^b\) or \(2p^b\) with \(1\le b\le a\). Frobenius fixes or inverts it, whence \(\ell\equiv\pm1\bmod p\). In particular \(3\nmid L_+L_-\). In characteristic \(p\) the geometric sums are powers \((\alpha\pm1)^{s-1}\) up to the invertible prefactor. Thus \(p\mid L_\pm\) forces \(p\mid v\pm1\).

The inner terms are coprime and the outer terms have gcd dividing 3. Each prime power from \(L_\pm\) can therefore be assigned wholly to its unique individual term. Of these primes only \(p\) can also divide the corresponding \(v\pm1\). If it does, exactly one term in that pair is divisible by \(p\), and this term receives the whole \(p\)-part of \(v\pm1\). These valuation statements give precisely the gcds in (2), including at 3 where the multiplier is a unit. Every \(b_i\) is prime to 6, so \(b_i^2\equiv1\bmod24\). Also \(b_i^2\equiv1\bmod p\) unless \(p\mid b_i\), in which case \(p\mid A_i\). This proves (2). The index 3 is excluded for all bases by the integral points on \(Y^2=X^3-12X+20\), and composition then excludes its powers. [Earlier divisor test](prime-power-divisors.md) · [Cubic calculation](indices.md)

The identity for either pair is
\[
 v-H(A_i-i)=A_i\{A_{i'}-A_i-(i'-i)\}.                              \tag{3}
\]
In particular \(G A_i\) divides its left side. If \(A_i-i=A_k-k\), the multiple is divisible by \(G\operatorname{lcm}(A_i,A_k)\), including when \(p\) divides an anchor. If the two indices are partners, (3) would give \(v=H(A_i-i)\). At any integral \(t\) with \(H(t)\ge2\), either \(t\ge1\) or \(-t-3\ge1\), and these produce the same \(H\). Any positive block representing \(v\) and the block representing \(T_s(v)\) have distinct indices of the same parity. These are excluded by the even- and odd-index results. For (1) alone one can instead discard all such bases once at a cost \(O(\sqrt X)\). [Luca and Walsh, even-index result](https://hrcak.srce.hr/file/27924#page=3) · [Odd-index result](odd-pairs.md)

## The regulator for two terms from different pairs

Write \(A_i,A_k\) for anchors in different pairs, \(l=|k-i|\in\{1,2\}\), and \(u=o+\min(i,k)\). Let \(D\) be the squarefree part of \(u(u+l)\). Then \(1<D\le A_iA_k\), since \(u(u+l)\) lies strictly between consecutive squares for \(l=1,2\). Put
\[
 z=(v+\sqrt{v^2-1})^{1/2},\qquad
 \eta=\frac{2u+l+2\sqrt{u(u+l)}}l .
\]
The latter is an algebraic integer for either \(l\), with norm 1 and positive conjugates. Let \(R=\log\eta_D\), where \(\eta_D>1\) generates the totally positive units of the maximal order of \(\mathbb Q(\sqrt D)\). Write \(\eta=\eta_D^b\), \(b\ge1\). The exact identity \(Y^2=2z^{2s}+5+2z^{-2s}\), together with \(\eta=2Y/l+O(1)\), gives
\[
 0<\left|b\log\eta_D-s\log z-\log(\sqrt8/l)\right|\ll Y^{-1}.
\]
Nonvanishing follows by taking absolute norms in a common field, since \(z,\eta_D\) are units and \(\sqrt8/l\) has normalized absolute norm greater than 1. Apply the weighted three-logarithm estimate with distinguished last base \(\eta_D\). The degree is at most 16, the product of the modified heights is \(O(R\log(2v))\), \(bR\ll s\log(2v)\), and the weighted coefficient bound is \(O(3+s\log(2v)/R)\). Comparing with \(\log Y=s\log z+O(1)\) gives
\[
 \frac{s}{R}\ll\log\!\left(3+\frac{s}{R}\log(2v)\right).
\]
Thus \(s\ll R\log\log(4v)\). The real quadratic class-number formula gives \(R\ll\sqrt D\log(2D)\). In particular
\[
 s\ll\sqrt{A_iA_k}\,L(v),\qquad L(v)=\log(2v)\log\log(4v).          \tag{4}
\]
The constants are absolute. Selecting the smaller anchor from each pair gives \(s\ll\sqrt v\,L(v)\). [Bugeaud, (1.4)](https://arxiv.org/pdf/2209.00275#page=2) · [Quadratic regulator and a genus refinement](kernel-height.md)

## Counting the anchors for large primes

Fix \(X\le v\le2X\), discard bases with \(4v+5\) square, and take the smaller anchors from the two pairs. Denote them by \(x=A_i< A_k\); the two cannot be equal by (2). Set \(d=k-i,\ e=k'-i,\ f=i'-i\). Both \(|d|,|e|\) are at most 2, and \(d+e=f\). Write
\[
 A_k=x+Gn+d,\quad A_{k'}=x+Gm+e .
\]
We have \(0\le n<m\). Equality of \(n,m\) would align the two shifts of the same pair and give the discarded quadratic base. Since \(A_kA_{k'}-xA_{i'}=de\), expansion and (2) give
\[
                       x\mid Gnm+ne+md.                             \tag{5}
\]

If \(n\ge1\), both factors \(A_k,A_{k'}\) are respectively at least \(Gn-1,Gm-1\). Hence \(nm\ll X/p^2\), and the positive integer in (5) is \(O(X/p)\). For each of the \(O((X/p^2)\log(2X))\) choices of \(n,m\), its divisor count is \(O_\epsilon(X^\epsilon)\). The choice of \(x\) and the two positions determines \(v\). A range with no positive \(nm\) contributes zero.

If \(n=0\), then \(A_k=x+d\) with \(d=1\) or 2, and (5) says \(x\mid md\). Since \(A_kA_{k'}\le2X+1\), we have \(m\ll X/(p x)\). The number of positive multiples of \(x/\gcd(x,d)\) in this range is \(O(X/(p x^2))\), with no additive constant. From (4), \(p\ll(x+2)L(2X)\), hence \(x\gg p/L(2X)\) whenever \(p\) exceeds a sufficiently large multiple of \(L(2X)\). Summing \(x^{-2}\) from this lower bound, or from 1 for smaller \(p\), gives \(O(XL(2X)/p^2)\) choices. In both cases the estimates include every exponent \(a\) simultaneously. Consequently, for every \(P\ge5\),
\[
 \#\{(v,p):X\le v\le2X,\ 4v+5\text{ nonsquare},\ p\ge P,\
             4T_{p^a}(v)+5\text{ square for some }a\}
                         \ll_\epsilon X^{1+\epsilon}/P .            \tag{6}
\]

## Sieving the smaller primes

Set \(Q=\lfloor\sqrt X\rfloor\). For \(5\le p\le X^{1/4}\), a positive absolute proportion of all primes \(\ell\le Q\) have \(p\nmid\ell^2-1\). Indeed for \(p\ge17\) the two bad progressions contain at most \(4Q/((p-1)\log(Q/p))\) primes altogether, at most \((1/2+o(1))Q/\log Q\). The finitely many smaller moduli follow from the prime number theorem in arithmetic progressions. Omit \(\ell=2\).

At each such \(\ell\), \(T_{p^a}\) permutes \(\mathbb F_\ell\) for every \(a\). Parametrize by \(2v=w+w^{-1}\), where \(w\in\mathbb F_{\ell^2}^{\times}\) satisfies \(w^\ell=w\) or \(w^\ell=w^{-1}\). Raising \(w\) to \(p^a\) permutes both groups and commutes with inversion. Thus exactly \((\ell+1)/2\) classes of \(v\) modulo \(\ell\) pass the square test for a fixed exponent.

Let \(S\) be the qualifying bases in \([X,2X]\) at this exponent. Orthogonality and Cauchy–Schwarz show that the sum of the squares of the nontrivial exponential sums of \(S\) modulo \(\ell\) is at least \(|S|^2(\ell-1)/(\ell+1)\). The additive large sieve sums these quantities over \(\ell\le Q\) with upper bound \((X+Q^2+O(1))|S|\). Consequently \(|S|\ll \sqrt X\log X\), uniformly in \(p,a\). By (4), only \(O(\log X)\) exponents \(a\) per prime are possible. Sum this estimate for \(p\le X^{1/4}\) and apply (6) above that threshold. Summing the resulting dyadic estimates proves (1). [Montgomery and Vaughan, Theorems 1 and 2](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf)

## Composite indices and a uniform estimate for each exponent

For every fixed \(C>0\) and every integer \(1\le r\le X^C\) we in fact have
\[
 \#\{X\le v\le2X:\ 4T_r(v)+5\text{ square}\}\ll_C\sqrt X\log(2X). \tag{8}
\]
This needs neither the degree bound in the ordinary character sum for the polynomial \(T_r\) nor a primality condition. Take primes \(Q/2<\ell\le Q=\lfloor\sqrt X\rfloor\). Apart from \(O_C(Q^{3/4+o(1)})\) of them, both \(d_-=\gcd(r,\ell-1)\) and \(d_+=\gcd(r,\ell+1)\) are at most \(Q^{1/4}\). Indeed each exception gives a divisor \(D>Q^{1/4}\) of \(r\) with \(\ell\equiv\pm1\bmod D\), and there are at most \(2(Q/D+1)\) such integers per divisor. The usual divisor bound gives \(\tau(r)=Q^{o(1)}\) uniformly in this range.

Let \(G_-,G_+\) be the split and nonsplit multiplicative tori, of orders \(\ell-1,\ell+1\), and \(\chi\) the quadratic character extended by zero. On either group the \(r\)-th power map has the same image and multiplicities as the \(d_\pm\)-th power map. For \(F(w)=5+2(w+w^{-1})\), the sum of \(\chi(F(w^d))\) on the relevant torus is \(O(d\sqrt\ell)\). Indeed the smooth compactification of the torus has genus zero. The double cover defined by \(F(w^d)\) is geometrically connected because its \(2d\) nonzero geometric zeros are simple for \(\ell>3\): the roots of \(F\) are \(-2,-1/2\), and \(\ell\nmid d\). With at most two additional branch points its genus is at most \(d\). Hasse–Weil and at most two omitted boundary fibers give the estimate. The rational function descends on the nonsplit torus because it is invariant under inversion. [Torus character-sum calculation and references](diagonal-prime-indices.md) · [Hasse–Weil bound](https://math.mit.edu/~poonen/papers/Qpoints.pdf)

Together the two tori represent every \(v\) twice via \(2v=w+w^{-1}\), including \(v=\pm1\), each represented once on each torus. On summing the character and separately counting its at most \(d_-+d_+\) zeros on the \(v\)-line, the number of allowed residues is therefore
\[
   \ell/2+O\bigl((d_-+d_+)\sqrt\ell\bigr).
\]
For the good primes this is at most \(3\ell/4\) when \(X\) is large. The same additive large-sieve proof gives (8).

The bound \(r\ll\sqrt v\,L(v)\) also applies to *every* odd square mark. With \(a_i=\operatorname{sf}(o+i)\), the factorization into \(v\pm1\) times squares gives \(a_0a_3\le9(v-1)\) and \(a_1a_2\le v+1\) because the two gcds divide 3 and 1, respectively. Use the smaller \(a_i\) of each pair in the proof of (4), where \(D\le a_i a_k\).

Consequently, for each fixed \(k\ge2\), the bases admitting any odd \(k\)-full index \(r>1\) number \(O_{k,\epsilon}(X^{1/2+1/(2k)+\epsilon})\). Here \(k\)-full means that every nonzero prime valuation is at least \(k\). There are \(O_k(Z^{1/k})\) such indices up to \(Z\). Indeed each admits a representation \(u^k\prod_{j=k+1}^{2k-1}u_j^j\), and summing the choices for \(u\) leaves the convergent product \(\prod_{j=k+1}^{2k-1}\zeta(j/k)\). Apply (8) with \(Z\ll\sqrt X L(2X)\). At \(k=2\) this gives the asserted extension of (1) to all powerful indices. More generally (8) can be summed over any sufficiently sparse specified set of exponents.

## Pointwise size and the limit of the congruence argument

The same proof gives an effective bound for individual marks. In the aligned case \(n=0\), (3), its nonzero left side and \(\gcd(x,x+d)\le2\) yield \(p x(x+d)\ll v\). By (4), \(p^3\ll vL(v)^2\). In the other case \(1\le n<m\) implies
\[
             v+1\ \ge\ (x+G-2)(x+2G-2).
\]
If \(p\) is comparable to \(\sqrt v\), then (4) and \(A_k\le\sqrt{v+1}\) give \(x\gg\sqrt v/L(v)^2\). Expanding the last product and treating smaller \(p\) separately proves, for an absolute effective \(c>0\) and sufficiently large \(v\),
\[
                 p\le\frac{\sqrt v}{24\sqrt2}
                         -c\,\frac{\sqrt v}{L(v)^2}.                \tag{7}
\]

The leading coefficient comes from a realizable formal pattern. Let \(q\to\infty\) range over primes \(q\equiv1\bmod42\); choose arbitrarily large primes \(p\equiv-1/12\bmod q\), \(p\equiv2\bmod7\), and \(\gcd(12p+1,2q+3)=1\). These congruences are compatible by CRT and Dirichlet, because no prime dividing \(2q+3\) is \(2,3,7,q\). With \(G=24p,\ x=(2G+4)/q\), put
\[
 (A_0,A_1,A_2,A_3)
   =(x,\ x+G+1,\ x+2G+2,\ x+(q+3)G+3),\qquad v=A_1A_2-1 .
\]
Direct multiplication gives \(A_1A_2-A_0A_3=2\) and \(v/G^2\to2\). The inner anchors are coprime: a common prime would divide \(G+1,x\) and hence 2, whereas \(A_1\) is odd. A common outer prime would be odd and divide \(12p+1,2q+3\), which was excluded. Cross gcds divide 2 by the product difference. Modulo 7, \(v\equiv3\), so \(4v+5\) is nonsquare. This family satisfies the congruences, product equations and gcd tests. It does not produce the square multipliers of an actual block. Thus a smaller leading coefficient in (7) would have to exploit further arithmetic.

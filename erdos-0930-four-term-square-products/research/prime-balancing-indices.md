# Prime balancing indices in the four-term square-product problem

## What does the balancing index itself divide?

### Takeaway

Suppose \(q\ge5\) is a prime balancing index. Write \(\beta=3+\sqrt8\), \(\beta^j=U_j+V_j\sqrt8\), and \(B(x)=x(x+1)(x+2)(x+3)\). The even block starts at \(e=(U_q-3)/2\). Put \(\epsilon=(2/q)\) and \(w_q=v_q(V_{q-\epsilon})\). Then
\[
v_q(B(e))=v_q(e)=v_q(V_q-\epsilon)=w_q\ge1.                 \tag{1}
\]
Every possible odd partner \(o\) with index \(r\) satisfies
\[
                          v_q(B(o))=w_q+2v_q(r).             \tag{2}
\]
In particular, for \(w_q=1\), the exponent of \(q\) in the odd block determines \(v_q(r)\) exactly. For the whole ray \(j=q^a\), \(a\ge1\), the even-block start has the same nonzero leading \(q\)-adic digit, and the formula for the odd block becomes \(v_q(B(o))=w_q+2v_q(r)-2v_q(h)\). These statements include every possible imprimitive even half-index \(h\).

### Cited findings

The mixed reduction gives integers \(t\ge2\), \(h,r\) odd, with \(T_h(t)=V_q\) and \((2o+3)^2=4T_r(t)+5\). The fundamental case has \(h=1\). Here \(T_d\) is the first-kind Chebyshev polynomial. [Luca–Walsh, pp. 282–283](https://hrcak.srce.hr/file/27924#page=2) · [Detailed even-index reduction](evenindex.md)

### Inferences

In the quadratic algebra over \(\mathbb F_q\), Frobenius gives \(\beta^q=\beta^\epsilon\). Thus \(U_q\equiv3\) and \(V_q\equiv\epsilon\bmod q\). Since \(U_q+3\equiv6\), the identity \((U_q-3)(U_q+3)=8(V_q^2-1)\) identifies the valuations of \(e\) and \(V_q-\epsilon\). The Binet formula gives \(V_q^2-1=V_{q-1}V_{q+1}\), and \(V_{q+\epsilon}\equiv V_{2\epsilon}=6\epsilon\bmod q\). These facts prove (1), since \(q\ge5\) divides just the first factor of the even block.

The oddness of \(V_q,h\) makes \(t\) odd, so \(t\ge3\). Consequently \(T_q(t)\ge T_q(3)=U_q>V_q=T_h(t)\), giving \(h<q\). For any odd prime \(\ell\), the least positive \(n\) with \(\ell\mid V_n\) is the order of \(\beta^2\) in the split multiplicative group or nonsplit norm-one group of order \(\ell-(2/\ell)\). Indeed the Binet formula gives \(\ell\mid V_n\) precisely when \(\beta^{2n}=1\bmod\ell\). This order exceeds one since \(V_1=1\). Every prime divisor of \(V_q\) therefore is \(\pm1\bmod q\). The odd polynomial \(T_h(X)\) is divisible by \(X\), so \(t\mid V_q\). Thus \(t\equiv\pm1\bmod q\); its sign must be \(\epsilon\) since \(T_h(\pm1)=\pm1\).

For \(x>1\), \(x\equiv\epsilon\bmod q\) and \(d\) odd one has
\[
             v_q(T_d(x)-\epsilon)=v_q(x-\epsilon)+2v_q(d).
\]
For \(q\nmid d\) this follows from \(T'_d(\epsilon)=d^2\). For \(d=q\), use \(T_q(X)-1=(X-1)C_q(X)^2\) with \(C_q=S_{(q-1)/2}+S_{(q-3)/2}\), where \(S_i\) is the second-kind Chebyshev polynomial, \(C_q(1)=q\) and \(C_q'(1)=q(q^2-1)/12\). The identity follows by substituting \(X=\cos\theta\) and using the half-angle formula, and differentiating twice at 1 gives the asserted derivative. Thus \(C_q(x)\equiv q\bmod q^2\) for \(x\equiv1\bmod q\). Oddness gives the negative-sign case, and Chebyshev composition proves the formula for general \(d\). Applying it at \(d=h,r\), with \(q\nmid h\), yields (2) because
\[
              16 B(o)=((2o+3)^2-1)((2o+3)^2-9).
\]
The one factor divisible by \(q\) is \(4(T_r(t)-\epsilon)\). If \(\epsilon=1\), the unique divisible term in the odd block is \(o\) or \(o+3\), whereas \(\epsilon=-1\) gives \(o+1\) or \(o+2\).

For the prime-power ray set \(j=q^a\), \(E=\epsilon^a\), \(d=V_{q-\epsilon}\), and \(N=(q^a-E)/(q-\epsilon)\). The finite geometric sum gives \(N\equiv\epsilon^{a-1}\bmod q\). Since \(U_{q-\epsilon}\equiv1\bmod q\), its Pell equation gives \(U_{q-\epsilon}\equiv1\bmod q^{2w_q}\). In the integral quadratic ring,
\[
 \beta^j
 =\beta^E\big(\beta^{q-\epsilon}\big)^N
 \equiv(3+E\sqrt8)(1+Nd\sqrt8)\pmod {q^{w_q+1}}.
\]
Consequently \(v_q(V_j-E)=w_q\) and
\[
 (U_j-3)/2\equiv4ENd\equiv4\epsilon d
             \equiv (U_q-3)/2\pmod {q^{w_q+1}}.
\]
At \(j=q^a\), each prime divisor of \(V_j\) has appearance rank \(q^b\) for some \(1\le b\le a\), so again every prime dividing \(t\) is \(\pm1\bmod q\). Because \(T_h(t)=V_j\equiv E\bmod q\), oddness selects \(t\equiv E\bmod q\). The valuation formula gives \(w_q=v_q(t-E)+2v_q(h)\ge1+2v_q(h)\) and, for every \(w_q\) and \(h\),
\[
           v_q(B(o))=w_q+2v_q(r)-2v_q(h).
\]
The first-or-last versus middle-term distinction uses \(E\) on this ray. The common-exponent theorem proves \(q\nmid h\) on the entire ray. In consequence \(v_q(B(o))=w_q+2v_q(r)\) unconditionally for every \(a,h\). The elementary calculation alone suffices whenever \(w_q\le2\). [Independent common-exponent bound](common-pell-exponents.md)

### A finite necessary divisor test for an entire ray

Set \(w=w_q,\ W=V_{q^w}\), and define the nonzero class \(C=\epsilon(V_q-\epsilon)/q^w\bmod q\). For a divisor \(d\mid W\), let \(\sigma(d)\) denote the sign making \(\sigma(d)d\equiv1\bmod q\). Every mixed pair on the ray \(j=q^a\) requires a divisor \(d\mid W\), supported on primes split in \(\mathbb Q(\sqrt5)\), such that
\[
   v_q(\sigma(d)d-1)=w,\qquad
   h^2\frac{\sigma(d)d-1}{q^w}\equiv C\bmod q.                 \tag{6}
\]
Thus one factorization decides this necessary test simultaneously for every \(a\) and every \(h,r\). Even without knowing \(h\), the normalized digit in (6) must have the quadratic character of \(C\). For \(w=1\) the required divisor belongs to the original \(V_q\), and one obtains \(\gcd(t,V_q)>1\) at every power of the prime.

Indeed take \(d=\gcd(t,W)\). Every prime \(\ell\mid t\) gives a square root of 5 modulo \(\ell\) by the odd partner's equation. The ramified prime 5 has appearance rank 3, since \(V_1=1,\ V_2=6,\ V_3=35\), so it never occurs when \(j=q^a,\ q\ge5\). If \(a\le w\), then \(V_j\mid W\) and \(t=d\). If \(a>w\), a prime \(\ell\mid W\) has the same valuation in \(V_j\) as in \(W\): raising \(\beta^{q^w}\) to \(q^{a-w}\) and dividing its \(\sqrt8\) coefficient by \(W\) gives \(q^{a-w} U_{q^w}^{q^{a-w}-1}\bmod\ell\), a unit. Here \(\ell\ne q\). Thus the primes of \(t/d\) have rank at least \(q^{w+1}\) and are \(\pm1\bmod q^{w+1}\). From \(t\equiv E\bmod q\) it follows that \(Et\equiv\sigma(d)d\bmod q^{w+1}\). The expansion for \(\beta^j\) above gives \(E(V_j-E)/q^w\equiv C\bmod q\). Since \(q\nmid h\) and \(v_q(t-E)=w\), Taylor expansion of \(T_h\) at \(E\) now yields (6). More generally, before applying the common-exponent bound one may replace \(w\) on the divisor side by \(w-2v_q(h)\), and \(h\) there by \(h/q^{v_q(h)}\). This uses \(C_q(x)/q\equiv1\bmod q\) at \(x\equiv1\bmod q\), established above.

For example, \(q=149\) has \(w=1,\ C=132\). Its six distinct prime factors in \(V_{149}\) are
\[
\begin{gathered}
33377,\quad214561,\quad13980671,\quad15258494974757,\\
5395367362970895011424838643126561090423,\quad
25033433662289323209446285522381470904942857.
\end{gathered}
\]
Only 214561 and 13980671 split in \(\mathbb Q(\sqrt5)\). Their digits are 99 and 109 modulo 149, so the nonzero digits of split-supported divisors are \(99,109,59\). Multiplication by 132 gives \(105,84,40\bmod149\), all nonsquares. Equation (6) excludes every \(j=149^a\). This illustrates the divisor criterion; the same prime has a stronger independent exclusion for **all** multiples. The factor \(\ell=5395367362970895011424838643126561090423\) is \(23\bmod40\) and
\[
 \ell+1=2^3\,3^2\cdot57279971063323193\cdot1308234910527426711919.
\]
The last two factors are primes exceeding \(2\cdot10^{14}\). If \(149\mid j\), then \(\ell\mid V_j\). At \(\ell\) the half-trace \(T_h(t)=0\) means that the \(h\)-th power of an eigenvalue has order four. As \(\ell\equiv3\bmod4\), this eigenvalue lies in the norm-one group of order \(\ell+1\). The facts \((h,6)=1,\ h<2\cdot10^{14}\) force \(h\) to be a unit modulo \(\ell+1\), so the eigenvalue itself has order four. Its odd \(r\)-th power therefore also has half-trace zero, and the odd block would give a square congruent to 5 modulo the inert prime \(\ell\). Thus \(149\nmid j\) for any pair. [Half-index bound and reduction](imprimitive-even.md) · [Earlier group-order test](mixed-density.md)

Here is a short Pocklington certificate for the large numerical primes in both computations. Each row gives \(n\) and the prime factors whose product is a divisor \(F\mid n-1\) with \(F>\sqrt n\). Every row uses the witness 2: \(2^{n-1}\equiv1\bmod n\) and \(\gcd(2^{(n-1)/p}-1,n)=1\) for each listed \(p\mid F\). Entries at most \(10^6\) can be checked by trial division. The factorization of \(V_{149}\) can be verified by \(V_{n+2}=6V_{n+1}-V_n\), \(V_0=0,V_1=1\).

| \(n\) | Prime factors used in \(F\) |
|---:|:---|
| 3363667 | 6299 |
| 8373941 | 1429, 293 |
| 13980671 | 853, 149 |
| 20502341 | 1283, 47 |
| 40407163 | 4457, 1511 |
| 72320432213 | 593, 251, 67 |
| 354613262489 | 40407163 |
| 526049065379 | 20502341 |
| 15258494974757 | 3363667, 787 |
| 278217128087603 | 10651, 3221 |
| 42382947304866097 | 151717, 39521 |
| 57279971063323193 | 354613262489 |
| 1308234910527426711919 | 72320432213 |
| 68169202126404881132956951 | 526049065379, 8373941 |
| 681692021264048811329569511 | 68169202126404881132956951 |
| 5395367362970895011424838643126561090423 | 42382947304866097, 278217128087603 |
| 25033433662289323209446285522381470904942857 | 681692021264048811329569511 |

### Gaps

At \(h=1\), \(4T_r(V_q)+5\equiv4\epsilon+5\bmod q\), one of the unit squares \(1,9\). Hensel's lemma therefore gives a square in \(\mathbb Z_q\) for every odd \(r\), regardless of a global solution. Formula (2) constrains a partner but gives no exclusion of an entire prime index on its own.

In particular, if \(V_q\) has only split prime divisors, then at \(j=q\) the divisor \(d=V_q\) meets (6) with \(h=1\). Thus the signed divisor test addresses the additional freedom in an imprimitive representation. It leaves the fundamental mark to be checked by other means at precisely these prime indices.

## How large can the least possible splitting witness be?

### Takeaway

Let \(L(q)\) be the least rational prime in the two classes \(\pm1\bmod q\). Write \(\log_i\) for the \(i\)-fold logarithm. For every fixed reduced class \(q_0\bmod M\), infinitely many primes \(q\equiv q_0\bmod M\) satisfy
\[
 P^-(V_q)\ \ge L(q)\ \gg_M\
 q\,\frac{\log q\,\log_2q\,\log_4q}{\log_3q}.               \tag{3}
\]
There is also a typical bound. Uniformly for \(1\le A\le\log Q\),
\[
 \#\{Q<q\le2Q:q\ \mathrm{prime},\ L(q)\le Aq\}
                 \ll (A+1)Q/(\log Q)^2.                     \tag{4}
\]
In each fixed reduced progression, for any function \(w(q)\to\infty\), a relative-density-one set of primes satisfies \(P^-(V_q)>q\log q/w(q)\).

### Cited findings

The interval-sieving result of Ford, Maynard and Tao supplies residue classes leaving a small set of survivors distributed over an interval of length \(c x\log x\log_3x/\log_2x\). Linnik's theorem bounds the least prime in every reduced progression by a fixed power of the modulus. The earlier work of Granville and Pomerance studies large least primes in arithmetic progressions and discusses predecessors. [Ford–Maynard–Tao, Theorem 2, pp. 5–6](https://www.ford126.web.illinois.edu/wwwpapers/primegaps_chains.pdf#page=5) · [Xylouris on Linnik's theorem](https://arxiv.org/abs/0906.2749) · [Granville–Pomerance](https://math.dartmouth.edu/~carlp/least.pdf)

For fixed residue, Pomerance describes the older Prachar–Schinzel bound with \((\log_3q)^2\) in the denominator and credits Wagstaff's prime-modulus version. Li, Pratt and Shakan obtain the single-\(\log_3q\) scale for a maximum over reduced residues. Formula (3) concerns a minimum over the two prescribed residues at prime moduli in a prescribed progression. This proof does not establish historical priority for that precise formulation. [Pomerance, p. 218](https://math.dartmouth.edu/~carlp/PDF/paper24.pdf) · [Wagstaff, 1978](https://doi.org/10.1515/crll.1978.301.114) · [Li–Pratt–Shakan, pp. 1–2](https://arxiv.org/pdf/1607.02543#page=2)

### Inferences

For every prime \(\ell\mid V_q\), \(\ell\) is odd and \(\operatorname{ord}(\beta^2)=q\) in the split multiplicative group or nonsplit norm-one group at \(\ell\). Indeed this order divides \(q\), and order one would give \(\ell\mid V_1=1\). The group has order \(\ell-(2/\ell)\), so \(\ell\equiv\pm1\bmod q\). This proves \(P^-(V_q)\ge L(q)\). At \(h=1\) the condition on the marked square also forces every such \(\ell\) to split or ramify in \(\mathbb Q(\sqrt5)\), since the mark reduces to 5 modulo \(\ell\).

For (3), apply Theorem 2 of Ford–Maynard–Tao with \(A=2\), \(B_0=1\), and sufficiently small fixed \(\eta>0\). Put \(Y=c x\log x\log_3x/\log_2x\). Their classes \(\alpha_p\bmod p\) for \(p\le x\) leave a set \(T\subset(x,Y]\) with \(\#T\asymp x/\log x\). Every interval \([aY,bY]\) contains \(O((b-a+\eta)x/\log x)\) survivors, with absolute constants here. Choose small fixed \(\delta,\eta>0\) so the two end intervals together contain fewer than half of \(T\). Choose a survivor \(u\in[\delta Y,(1-\delta)Y]\). For each remaining \(v\in T\setminus\{u\}\), choose its own distinct new prime \(x<p<Kx\), with \(p\nmid v-u\), and set \(\alpha_p=v\bmod p\). There are enough primes for fixed sufficiently large \(K\) by the prime number theorem, and at most one prime \(p>x\) divides \(v-u\) since \(0<|v-u|<Y<x^2\). All of \((x,Y]\setminus\{u\}\) is now covered, while \(u\) avoids every class.

For large \(x\), all prime divisors of \(M\) occur among the original covering primes. Choose \(1\le b\le\operatorname{rad}(M)\) to satisfy \(b\equiv q_0(u-\alpha_p)\bmod p\) for every \(p\mid M\), using \(b=1\) for \(M=1\). Then \((b,M)=1\). Impose \(q\equiv q_0\bmod M\), and at each covering prime \(p\nmid b\) impose \(q\equiv b/(u-\alpha_p)\bmod p\). The conditions are compatible and reduced. A discarded prime \(p\mid b\) covers no number \(u+bk\). Hence for every nonzero signed \(k\) with \(|k|\le\delta Y/(2b)\), the covered integer \(u+bk\in(x,Y]\) gives \(kq\equiv-1\bmod p\) for a covering prime \(p\). The two signs cover both \(|k|q+1\) and \(|k|q-1\).

Impose also \(q\equiv-1\bmod P\) with an extra prime \(2Kx<P<4Kx\). Then \(q\ge P-1>Kx+1\), so the divisors found are proper. The logarithm of the combined modulus is \(O_M(x)\). Linnik yields a prime \(q\) satisfying all the conditions with \(\log q\ll_M x\), while the extra congruence ensures \(q\to\infty\). The monotonicity of \(x\log x\log_3x/\log_2x\) for large \(x\) now gives (3).

For (4), a witness has the form \(kq\pm1\) with \(k\le A+1\). Odd \(k\) cannot occur for large \(Q\). For even \(k\) the two-dimensional upper-bound sieve for \(n,kn\pm1\) gives
\[
 \#\{Q<n\le2Q:n,\ kn\pm1\ {\rm prime}\}
 \ll \frac{k}{\varphi(k)}\,\frac{Q}{(\log Q)^2},\qquad k\le2\log Q.
\]
Indeed the number of excluded classes modulo \(p\) is one for \(p\mid k\) and two otherwise. Use sieving limit \(Q^{1/100}\), level \(Q^{1/2}\), and the interval remainder \(O(2^{\omega(d)})\) on squarefree \(d\). The total remainder, even after standard divisor weights, is \(Q^{1/2+o(1)}\). The sieve product is bounded by a constant times \((\log Q)^{-2}\prod_{p\mid k,\,p>2}(p-1)/(p-2)\), which is \(O((k/\varphi(k))/(\log Q)^2)\) by the convergent product of \((p-1)^2/(p(p-2))\) over \(p>2\). Finally \(\sum_{k\le A+1} k/\varphi(k)\ll A+1\), by expanding \(k/\varphi(k)=\sum_{d\mid k}\mu^2(d)/\varphi(d)\). This gives (4) and its relative-density consequence by the prime number theorem in fixed progressions. [Friedlander–Iwaniec, *Opera de Cribro*](https://bookstore.ams.org/view?ProductCode=COLL/57)

### Gaps

The primes furnished by (3) can lie in any prescribed reduced progression. Thus testing for inert factors through any fixed multiple of \(q\log q\) cannot exclude every prime index, even within such a progression. The prime factors above the threshold could still include an inert prime for each of the constructed indices. No assertion on that question follows.

## Can growing collections of small-prime square tests exclude all prime indices?

### Takeaway

Infinitely many prime indices \(q\) have a simultaneous local square
\[
     4T_r(V_q)+5\in(\mathbb Z_\ell)^2
     \quad\text{for all }r\ge1\text{ and every prime }
     \ell\le c\,\frac{\log q\,\log_2q}{\log_3q}.              \tag{5}
\]
The primes in (5) may differ from those constructed in (3).

### Cited findings

The two inputs are the usual upper-bound sieve for two linear forms used in (4) and Linnik's prime bound. [Friedlander–Iwaniec](https://bookstore.ams.org/view?ProductCode=COLL/57) · [Xylouris](https://arxiv.org/abs/0906.2749)

### Inferences

For \(z\) large let \(D_z\) be the lcm of 2, the order of \(\beta\) in the unit group modulo 27 of \((\mathbb Z/27)[\sqrt8]\), and all \(\ell-(2/\ell)\) for odd primes \(\ell\le z\). Then
\[
                 \log D_z\ll z\log_2z/\log z.
\]
In fact the contributions of prime powers of exponent at least two to the logarithm of any lcm of integers up to \(z+1\) are \(O(\sqrt z\log^2z)\). Primes up to \(z/\log z\) contribute \(O(z/\log z)\) by Chebyshev. If a larger prime \(s\) occurs, some prime \(\ell=ks\pm1\le z\) has \(k\le2\log z\). For each such even \(k\), the two-linear-form sieve counts at most \(O((k/\varphi(k))(z/k)/\log^2z)\) possibilities. Here one may sieve the whole interval \([1,(z+1)/k]\), adding \(O(z^{1/100})\) for any small prime removed by the sieve. These small errors sum to \(o(z/\log^2z)\). Multiplication by \(\log z\) and summation give the claim since \(\sum_{k\le2\log z}1/\varphi(k)\ll\log_2z\), by partial summation of the same average used in (4).

Choose a prime \(2z<P<4z\). Linnik produces \(q\equiv1\bmod D_z,\ q\equiv-1\bmod P\) with \(\log q\ll z\log_2z/\log z\). These primes tend to infinity. At every odd \(\ell\le z\), the norm-one group at \(\ell\) has order \(\ell-(2/\ell)\), so \(\beta^q\equiv\beta\), giving \(V_q\equiv1\bmod\ell\). Likewise \(V_q\equiv1\bmod27\). The mark is thus congruent to 9 modulo every \(\ell\ge5\) through \(z\), a nonzero square. At 3 it is 9 modulo 27 and becomes a square after dividing by 9 and lifting a square root of the unit modulo 3. At 2, \(T_r(V_q)\) is odd, so the mark is 1 modulo 8. This proves (5) on inverting the bound on \(\log q\).

The two obstructions can also be imposed together at smaller scales. Given fixed \(0<\eta<1\), put \(z=c_\eta\log_2x\,\log_3x/\log_4x\) with \(c_\eta>0\) sufficiently small that \(D_z\le(\log x)^\eta\). In the proof of (3), take \(M=D_z,\ q_0=1\). The only loss in the covered width is the factor \(b\le D_z\), and the modulus still has logarithm \(O(x)\) with absolute implied constant. Thus infinitely many primes satisfy both
\[
 P^-(V_q)\gg_\eta q\log q\,(\log_2q)^{1-\eta}\frac{\log_4q}{\log_3q}
 \quad\hbox{and}\quad
 4T_r(V_q)+5\in(\mathbb Z_\ell)^2
 \quad\Bigl(r\ge1,\ \ell\le c'_\eta\frac{\log_3q\,\log_4q}{\log_5q}\Bigr).
\]

### Gaps

Neither (3) nor (5) supplies a global square or rules one out for all prime indices. The unresolved issue is to produce a required global obstruction as \(q\) and \(r\) both vary.

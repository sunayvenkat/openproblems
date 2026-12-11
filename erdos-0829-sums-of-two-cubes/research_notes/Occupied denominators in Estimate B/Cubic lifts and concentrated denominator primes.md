# Cubic lifts and concentrated denominator primes

Fix a cube-free \(d>1\). A primitive positive point is a coprime pair \(a,b>0\) with \(a^3+b^3=dq^3\). A split prime above \(p\mid d\) has letter zero if \(p\mid a+b\), and one of two signed letters otherwise, according to which conjugate divides \(a+\omega b\). Fix this entire oriented core word. Call the primes dividing the norm \(a^2-ab+b^2\), other than three, active. Put
\[
 A=\log d,\qquad c=\sum_{\substack{p\mid d\\p\ {\rm not\ active}}}v_p(d)\log p,
 \qquad b_*(P)=\prod_{p\ {\rm active}}p^{v_p(q)} .
\]
Include three in the sum defining \(c\) if it divides \(d\). For a set \(T\) write \(x_T=\prod_{p\in T}p^{v_p(x)}\).

**Theorem 1.** Fix \(0<\eta<2/3\) and a finite set \(T\) of \(h\) primes. Over all positive denominators, the number of primitive positive pairs on the fixed word satisfying
\[
                \log (b_*)_T\ \ge\ (1/3+\eta)\log b_*
\]
is at most
\[
             C_\eta^{\,1+h}\left(1+\frac{\log(2d)}{1+c}\right).       \tag{1}
\]
In particular, for \(q\mid m\) one may take all the split primes of \(m\) for \(T\). Polynomially many allowed core words and \(O(\log\log(3dm^3))\) split primes of \(m\) suffice for Estimate B, with arbitrary inert support and arbitrary exponents. The fractional condition permits further split primes outside \(T\).

## A fixed cubic for each core word

Put \(K=\mathbb Q(\omega)\), \(s=a+b,\ \alpha=a+\omega b\) and \(\tau=\mathbf1_{3\mid dq^3}\). Fix the additional choices of \(\tau\) and an Eisenstein unit (at most twelve cases). Unique factorization gives
\[
 s=C u^3,\quad \alpha=A_0Z^3,\quad C=e^c/3^\tau,\quad
 u=q/b_*,\quad {\rm N}(Z)=b_* .
\]
Here \(A_0\) is the fixed unit times \((1-\omega)^\tau\) times the product of the active core generators with exponents \(v_p(d)\) and orientations given by the word. Choose generators consistently, including those outside the core when forming \(Z\). Primitivity forces the valuation of \(\alpha\) above three to be exactly \(\tau\). These formulas include \(3\mid q,\ 3\nmid d\). [Eisenstein factorization at three and the split primes](../../notes/neutral-thue-mahler.md)

Take \(\theta^3=-C/(\omega A_0)\), \(\rho^3=\omega\bar A_0/A_0\) and \(L=K(\theta,\rho)\), of degree at most 18. The points
\[
 R=[Y:U:1]=[\theta u/Z:\rho\bar Z/Z:1]
 \quad\text{satisfy}\quad Y^3-U^3=1 .
\]
Indeed \(s+\omega\alpha+\omega^2\bar\alpha=0\). The ratio \(s/\alpha\) recovers \(a/b\), so this map is injective on primitive pairs. Write \(B=\log b_*\). On this fixed plane cubic
\[
                   h_{\rm pl}(R)=(A-c+3B)/6+O(1).                  \tag{2}
\]
At an active \(p\) put \(e=v_p(d)+3v_p(q)\). Over the oriented prime dividing \(\alpha\), \(Y,U\) both have valuation \(-e/3\) with \(v(p)=1\). Over the conjugate prime \(Y\) is a unit and \(v(U)=e/3\). The first set of places accounts for half the local degree. At a neutral \(p\ne3\) we have \(v(Y)=e/3\) and \(U\) is a unit. At three there is no pole since \(v(s)\ge v(\alpha)\) and \(v(\alpha)=v(\bar\alpha)\). At infinity \(|U|=1\) and \(|Y|^3=s/|\alpha|\le2\). This proves (2).

At an active place the point consequently approaches an infinity flex or a flex with \(U=0\) to depth \(e/3\). At a neutral place it approaches a flex with \(Y=0\) to the same depth. The equation of the cubic shows that the other unit coordinate in the corresponding chart reduces to one of three simple roots and agrees with it to at least that depth for \(p\ne3\). On a fixed core word each place over \(p\mid d,\ p\ne3\) has three possible target flexes.

As an exact arithmetic check, all 6,858 coprime pairs \(1\le b\le a\le150\) satisfied \({\rm N}(Z)=b_*\), \(\alpha/Z^3\in\mathbb Z[\omega]\), \({\rm N}(\alpha/Z^3)=3^\tau\exp(A-c)\), and \(3^\tau s=e^c u^3\). The enumeration peeled off the oriented split generators individually and checked the trace identity in the basis \(1,\omega\). It included 46 pairs with \(b_*>1\) and 399 with \(3\mid q,\ 3\nmid d\).

## Counting the bounded range of active factors

Consider a cell of size \(M\), and put \(B_{\max}=\max B\), \(\bar B=\mathbb E B\) for uniform sampling. At selected active primes in \(T\), record the orientation and the target flex at every place. Record inactivity separately. This costs at most \(C^h\) cells. Put \(g=\sum_{p\in T}\min_{\rm cell}v_p(b_*)\log p\). Independent draws agree at each core place with probability at least \(1/3\). The common core depth \(v_p(d)/3\) and the recorded common multiplier depth add when both occur. For distinct draws that agree, the local height of their difference is at least the common depth times \(\log p\), by the formal group on the fixed cubic. At the remaining places the total loss is \(O(1)\), by good reduction outside \(\{2,3\}\) and boundedness below of the fixed local heights there and at infinity. Dropping the core contributions at 2 and 3 costs \(O(1)\). On the diagonal the formal depth score is at most \(A/3+B_{\max}\).

For any flex origin the canonical height for its point divisor is \(h_{\rm pl}/3+O(1)\). The variance bound \(\mathbb E\widehat h(R_i-R_j)\le2\mathbb E\widehat h(R_i)\) and (2) therefore give
\[
             M\big(c/9+g-\bar B/3-O(1)\big)\ll 1+A+B_{\max}.       \tag{3}
\]
In particular all \(B\le c/10\) can be treated in a single cell with \(g=0\) by omitting all multiplier records. This gives (1) for that range when \(c\) exceeds an absolute constant.

On \(S\le B<2S\), \(h>0\), record also
\(\lfloor h\,v_p(b_*)\log p/(\delta S)\rfloor\) for each \(p\in T\), with \(\delta=\eta/2\). The entries have sum at most \(2h/\delta\), so stars and bars costs at most \(C_\eta^h\). In each cell \(g\ge\mathbb E\log (b_*)_T-\delta S\), giving a margin at least \(c/9+\eta S/2-O(1)\) in (3). Bounded \(B=O_\eta(1)\) gives \(O_\eta(1)\) pairs since there are only boundedly many Eisenstein integers \(Z\) of bounded norm and \(\alpha=A_0Z^3\) determines the pair. This also handles \(h=0\). Outside the small range take dyadic shells starting at \(\max(c/10,C_\eta)\) and ending at \(C'_\eta(1+A)\). Summing \(O_\eta(1+A/(c+S))\) per cell gives (1), since the sum of the inverse shell sizes is \(O_\eta(1/(1+c))\), and the number of shells is \(O_\eta(1+A/(1+c))\).

## A uniform approximation bound on a fixed cubic

Let \(F\) be a fixed smooth plane cubic over a number field, with a fixed finite set \(\mathcal B\) of algebraic target points. Let \(L\) contain the data, \([L:\mathbb Q]\le D\). At each place \(w\) above a prime in \(T\), a point \(R\in F(L)\) may choose any target \(B_w\) in the set. Write \(\lambda_w(R,B_w)\) for minus the logarithm of their projective chordal distance, with \(|p|_w=p^{-1}\), and \(d_w=[L_w:\mathbb Q_p]/[L:\mathbb Q]\). For fixed \(\epsilon>0\), the number of \(R\) satisfying
\[
 \sum_{p\in T}\sum_{w\mid p}d_w\lambda_w(R,B_w)
          \ \ge\ (2/3+\epsilon)h_{\rm pl}(R)-O_\epsilon(1)         \tag{4}
\]
is \(C^{1+h}\), as an upper bound, uniformly in \(T,L\). The constant can depend on the fixed height error, \(D,\epsilon,F,\mathcal B\).

Choose \(k\) large in terms of \(\epsilon\). The complete linear series \(kH\), where \(H\) cuts a line on \(F\), has \(J=3k\) sections in a basis. At each target take a basis adapted to order of vanishing. Its orders sum to at least \(J(J-1)/2\), since each successive jet imposes at most one linear condition. Each basis gives independent linear forms in the new projective coordinates. The divisor of a section of order \(j\) at \(B_w\) dominates \(j(B_w)\). Its normalized local linear-form proximity is thus at least \(j\lambda_w(R,B_w)\) up to constants whose weighted sum is bounded in terms of the fixed data and \(k\). This follows from additivity and boundedness below for effective-divisor local heights. There are finitely many choices of bases, all integral with good reduction outside a fixed finite set. Use a fixed independent system at infinity. The height in this embedding is \(k h_{\rm pl}(R)+O_k(1)\).

Since \(2k/(3k-1)\) decreases to \(2/3\), (4) gives the Subspace Theorem inequality with exponent \(J+\delta\), for some \(\delta>0\), above a fixed height cutoff. The determinant factors and the bounded changes of archimedean norms are absorbed by shrinking \(\delta\). For each assignment of targets, Evertse's quantitative theorem covers the points above this cutoff by \(C^{1+h}\) proper subspaces: the degrees, heights and number of distinct systems of forms are bounded, and the number of places is at most \(D(h+1)\). Each subspace meets this nondegenerately embedded curve in at most \(3k\) points. Vanishing linear forms are covered by their own hyperplanes. There are at most \(|\mathcal B|^{Dh}\) target assignments, and Northcott finiteness uniformly handles bounded height and degree. [Evertse, Theorem (i), pp. 227–228](https://numdam.org/item/CM_1996__101_3_225_0.pdf#page=5)

For \(B>C'_\eta(1+A)\), tracked active primes provide proximity at least \((1/3+\eta)B\), across all places over those primes. At other tracked places choose any target, with nonnegative chordal proximity. Formula (2) yields (4) for a fixed \(\epsilon>0\) depending only on \(\eta\), if \(C'_\eta\) is sufficiently large. The nine flexes and cubic are fixed independently of the core. This completes (1).

## Variable denominators in a genuine rational division class

**Theorem 2.** Fix \(n\ge2\) and \(\gamma>2/(3(n^2-2))\). In one rational coset of \(nF_d(\mathbb Q)\) there are at most \(C_{n,\gamma}^{\,1+h}\) primitive positive points over all denominators with \(\log q_T\ge\gamma\log q\). This requires no common core word. In particular, for \(n=18\) the threshold is \(1/483\).

Write \(a_0=(\log d)/3\). On \(F_d\) use \(H=3\widehat h\). All nonzero rational points on a positive-rank twist have \(H\ge a_0-O(1)\), while positive pairs have \(H=a_0+\log q+O(1)\). The small torsion twists contribute boundedly many pairs. [Height bounds for signed and positive points](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md)

Choose \(0<\kappa<n^2/2-1\) so close to its upper endpoint that \(\gamma>(2/(3n^2))(1+1/\kappa)\). For the \(M\) points with \(\log q\le\kappa a_0\), distinct differences are nonzero rational \(n\)-multiples. The variance inequality gives
\[
       (1-1/M)n^2(a_0-O(1))\ \le\ 2(1+\kappa)a_0+O(1).
\]
This bounds \(M\) for large \(a_0\), and bounded \(a_0\) leaves only bounded \(d,q\) in this range.

For \(\log q>\kappa a_0\), transport to \(X^3+Y^3=Z^3\) and lift every point in the coset by \(n\) inside one field of bounded degree. The plane height of the lift is \((a_0+\log q)/n^2+O_n(1)\). At every place above \(p\mid q\) it is close to one of the preimages of the infinity flexes to depth at least \(v_p(q)-O_{n,p}(1)\), with zero loss for \(p\nmid3n\). The construction and local estimates are given in the fixed-denominator proof. The tracked depth sum is at least \(\gamma\log q-O_n(1)\), which satisfies (4) by the choice of \(\kappa\). This proves the claim. [Lifts to a common field and local heights](../Coupling%20constraints%20for%20Estimate%20A/Spherical%20collisions%20after%20rational%20division.md)

Neither theorem bounds the number of occupied core words or rational division classes for general \(d,m\). In Theorem 2, the case of a tracked single prime that can vary from point to point costs at most an additional \(\omega(m)\) when \(q\mid m\).

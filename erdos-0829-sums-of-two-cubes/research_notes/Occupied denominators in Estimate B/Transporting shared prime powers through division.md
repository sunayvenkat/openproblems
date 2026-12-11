# Transporting shared prime powers through division

Let \(F_d:X^3+Y^3=dZ^3\) have its rational infinity flex as origin. Write \(q(P)\) for the reduced denominator and \(G=F_d(\mathbb Q)\). We count distinct occupied \(q\mid m\). The first theorem also bounds points of a fixed rational division class, even when different denominators have different prime supports. The division level is allowed to grow with the input. All logarithms are natural.

## A bound from the exponents of the finite reduction groups

Write \(L=\log m\). For \(d\ge3\) cube-free set
\[
 A=\tfrac13\log d-\tfrac14\log3>0,\qquad
 U=\tfrac13\log d+\tfrac1{12}\log(27/16).
\]
In the normalization \(H=3\widehat h_{F_d}\), every nonzero rational point on a positive-rank twist has \(H(P)\ge A+\log q(P)\) and each positive point has \(H(P)\le U+\log q(P)\). The small torsion cases can be counted separately. These are pointwise height bounds for signed and positive points, respectively. [Exact height interval and denominator subgroup](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md)

Use the quotient \(E'_d:y^2-dy=x^3\) and the isogeny \(\phi:F_d\to E'_d\) with infinity-flex kernel. The square root of the denominator of \(x(\phi P)\) is \(q(P)\). Fix \(n\ge 2\). At each \(p\mid m,\ p\nmid 6dn\) choose a divisor \(t\mid n\) divisible by
\(\gcd(n,\exp E'_d(\mathbb F_p))\). The group order can replace its exponent. The choice \(t=n\) is always allowed, including at primes excluded above. At \(p\mid d,\ p\nmid 6n\) one may take \(t=1\): the image of a rational Fermat point has smooth reduction or is formal, and the smooth special-fiber group has order \(p\). Put
\[
 L_t=\sum_{p\ {\rm assigned\ to}\ t} v_p(m)\log p,\qquad
 W=\sum_{t\mid n}t\sqrt{L_t}.
 \tag{1}
\]
Prime powers of arbitrary size are allowed.

**Theorem.** Let \(M\ge2\) positive points in a single coset of \(nG\) have denominators dividing \(m\), and write \(\bar H\) for their average height. Then
\[
 \bar H\ge(1-M^{-1})n^2A/2,\qquad
 \sqrt{\bar H}-U/\sqrt{\bar H}
       \le {\sqrt2\,W\over n}+\sqrt{L/M}.                         \tag{2}
\]
In particular for \(n\ge8\),
\[
 W\le {n^2\sqrt A\over 6\sqrt2}
 \quad\Longrightarrow\quad
 M\le \max\{1,36L/(n^2 A)\}.                                      \tag{3}
\]
This counts the whole coset in the fiber without fixing an exponent vector, a common gcd, or the primes dividing each individual denominator. For example, if all primes are assigned to \(t=1\), (3) applies up to \(L\le n^4 A/72\). The direct separation of rational \(n\)-multiples without local information uses a range of order \(n^2\log d\).

**Proof.** Take distinct \(P_i,P_j\) in the coset, and \(S=(P_i-P_j)/n\in G\). At a shared level \(p^a\mid\gcd(q_i,q_j)\), \(\phi(nS)\) belongs to the formal subgroup of depth \(a\). At a good \(p\nmid n\) in the block for \(t\), the reduction of \(\phi S\) is killed by \(n\). Its order divides \(t\). Thus \(\phi(tS)\) is formal, and multiplication there by \(n/t\), a \(p\)-adic unit, preserves the entire depth. This also proves the claim for the smooth reduction at \(p\mid d\) just described. For the unrestricted block \(t=n\), use only that the points passing a prescribed denominator level form a subgroup together with the origin. It follows that
\[
 H(P_i-P_j)\ \ge\
 (n/t)^2\{A+\log\gcd(q_i,q_j)_t\}                                  \tag{4}
\]
for each block, where the subscript retains just its primes. The same difference has height at least \(n^2A\).

Draw two indices independently with replacement. The mean height of their difference is at most \(2\bar H\) by the quadratic-height variance identity. Write \(b_t=\mathbb E\log(q_i)_t\), \(I_t=\mathbb E\log\gcd(q_i,q_j)_t\), \(b=\sum b_t\). At level \(p^a\) the intersection frequency is the square of the occupancy frequency, whence \(b_t^2\le L_t I_t\). Dropping the positive constant \(A\) from (4) gives \(I_t\le 2(t/n)^2\bar H+b_t/M\), with the last term restoring the diagonal. Taking square roots and summing gives
\[
 b\le \sqrt{2\bar H}\,W/n+\sqrt{Lb/M}.
\]
Now \(b\le\bar H\le U+b\). Using the lower bound \(n^2A\) off the diagonal proves (2). For (3), \(\bar H\ge n^2A/4\), \(U/A<4.5\) for \(d\ge3\), and \(1-U/\bar H\ge2/3\) for \(n\ge8\). The left side of the second inequality in (2) is at least \(n\sqrt A/3\). Subtract the \(W\) term and square.

**Local check.** On \(F_7\) take \(G_0=[2:-1:1]\), with \(\phi G_0=(2,8)\). For \(5\le p<104,\ p\ne7\) prime and \(n=8,9,11,18\) prime to \(p\), use \(t=\gcd(n,\#E'_7(\mathbb F_p))<n\). For indices \(1\le j<i\le360,\ n\mid i-j\), evaluate the division polynomials at \((2,8)\) modulo \(p^4\). At all 8,747 shared-prime occurrences, the denominator of the multiple with index \(t(i-j)/n\) retained at least the smaller depth, truncated at four. The check included 1,072 unequal depths and 86 shared depths of at least two. For \(p=5,n=8,i=150,j=30\), the two depths are three and two and the transported depth is two.

## A choice of auxiliary prime for small prime factors

Suppose \(m\ge2\), and let
\[
 J=\sum_{p\mid m}v_p(m)\log p\,\log(2p).
\]
There is a prime level \(\ell\) of order
\[
             1+(L/A)^{1/4}+(J/A)^{1/3}                              \tag{5}
\]
with an absolute implied constant, for which (3) holds in **every** rational \(\ell\)-class, including for arbitrary powers of 2 and 3 in \(m\).

Indeed at a good \(p\) mark the integer \(p\,\#E'_d(\mathbb F_p)\), and at a core prime \(p\ge5\) mark \(p\). At 2 and 3 one can mark a fixed absolute integer divisible by \(6\) and by every order of \(E'_d(\mathbb Q_p)/E'_1(\mathbb Q_p)\) at that prime. Such an integer exists: \(\mathbb Q_p^\times/\mathbb Q_p^{\times3}\) is finite, and cube-free coefficients in the same local cube class have the same valuation and differ by a unit cube. The unit change of coordinates identifies their displayed integral models and formal groups. The quotient of the compact local group by the open formal subgroup is finite. At any unmarked auxiliary prime the local transport proof with \(t=1\) now works at 2 and 3 as well.

The logarithm of each marked integer is \(O(\log(2p))\) by Hasse's bound and the fixed choices at 2 and 3. It has \(O(\log(2p)/\log Y)\) distinct prime divisors in \([Y,2Y]\), which contains \(\gg Y/\log Y\) primes for large \(Y\). Averaging with weights \(v_p(m)\log p\) selects an \(\ell\) for which the total weight \(L_\ell\) of offending primes is \(O(J/Y)\). All others may be assigned to \(t=1\), so \(W\le\sqrt L+\ell\sqrt{O(J/Y)}\). Take \(Y\) a sufficiently large absolute constant times (5). This proves (3). In particular for \(p\mid m\) all at most \((\log(3dm^3))^K\), one can take \(\ell\ll_K 1+(L/A)^{1/4}+(L\log\log(3dm^3)/A)^{1/3}\). This is a bound on the level needed to separate a fiber into polynomially bounded classes; the number of occupied classes can still grow.

## Counting denominators across localized classes

Let \(X=\log(3dm^3)\) and use any \(n\) and assignment satisfying (3). For a class \(c\) of the rational \(n\)-Selmer group (the Selmer group over \(\mathbb Q\), including classes without a rational point), delete \(p\mid m,\ p\nmid6dn\) from the support of \(m\) if its localization in \(F_d(\mathbb F_p)/nF_d(\mathbb F_p)\) is outside the image of the rational infinity flexes. Let \(m_c\) retain the other prime powers in full. Each rational point of class \(c\) has \(q\mid m_c\), by reduction of \([a:b:q]\). Genuine rational cosets inject into the Selmer group. For any \(B>0\), with \(K_B=\#\{c:m_c>X^B\}\),
\[
 D_d(m)\ \le\ \lfloor X^B\rfloor+
           K_B\max\{1,36L/(n^2A)\}.                                \tag{6}
\]
All classes with small \(m_c\) together contribute at most \(\lfloor X^B\rfloor\) **distinct denominators**, independently of their number. For individual large classes one may recompute (1) using \(m_c\) and apply (3) there; in this version only the large classes need to satisfy the numerical test. Neither (5) nor (6) bounds \(K_B\) for arbitrary inputs.

## Adding many split primes while preserving the exact occupied denominators

**Theorem.** Fix a positive-rank twist \(d\) of rank \(r\) and **any** initial multiplier \(m_0\). For every sufficiently large \(k\), with \(n=5^k\), there exists a square-free \(M\) coprime to \(6dm_0\), all of whose primes are \(7\bmod15\), such that
\[
\begin{split}
 \{q\mid m_0 M:q\text{ occupied}\}
      &=\{q\mid m_0:q\text{ occupied}\},\\
 X=\log(3d(m_0M)^3)&\asymp_d n^4,\qquad
 \log\tau(M)\asymp X/\log X.
\end{split}                                                        \tag{9}
\]
At this same input (3) applies, yet **every** genuine rational \(n\)-class retains all primes of \(M\) in its allowed multiplier. For every fixed \(B\), \(K_B\ge n^r\) for large \(k\). This holds with a nonempty prescribed initial fiber, for example by taking \(m_0\) to be the denominator of one positive point.

**Preserving the fiber.** Put \(y=c A n^4\) with a sufficiently small fixed absolute \(c>0\). Start with all primes \(7\bmod15\) in \([y,2y]\) away from \(6dm_0\); their count is \(\asymp y/\log y\) by the prime number theorem in this fixed progression. The argument in this paragraph works for any pool of \(\gg y/\log y\) primes in the interval. The full product times \(m_0\) has logarithm \(O_{m_0}(y)\). On a fixed twist the number of positive points with \(\log q\le Z\) is \(O_d((1+Z)^{r/2})\), by the positive height upper bound and counting the Mordell–Weil lattice in a ball.

Take a constant \(b>(r/2+2)/\log 2\). Any new divisor \(q\) using between one and \(b\log y\) pool primes has \(\log q\le\log m_0+b\log y\log(2y)\). Remove from the pool every prime used by any **occupied** divisor in this range. There are \(O_{d,m_0,b}((\log y)^{r+1})\) removals, by the preceding point count and the support bound. Independently retain each remaining prime with probability \(1/2\). There are only \(O_{d,m_0}(y^{r/2})\) occupied denominators dividing the original full product times \(m_0\). Each using more than \(b\log y\) pool primes survives with probability at most \(2^{-b\log y}\). Their expected number tends to zero. With probability tending to one at least one third of the remaining pool survives, by the variance bound for independent Bernoulli variables. Hence one choice gives (9). This is an existence argument; enumerating the initial short list is unnecessary for it.

**The local signatures.** At each chosen prime \(p\), complex multiplication by \(\omega\) is defined over \(\mathbb F_p\). Since \(\mathbb Z[\omega]/5=\mathbb F_{25}\), any nonzero rational 5-torsion point would generate the full geometric 5-torsion. The Weil pairing would put the fifth roots of unity in \(\mathbb F_p\), whereas \(p\equiv2\bmod5\). Thus \(5\nmid\#F_d(\mathbb F_p)=\#E'_d(\mathbb F_p)\), and the entire local \(5^k\)-quotient vanishes. This proves both that the added primes have \(t=1\) in (1) and that none can be removed from any \(m_c\) by the test in (6). Assigning all original primes to \(t=n\) gives \(W\le\sqrt{\log M}+n\sqrt{\log m_0}\). The absolute upper bound \(\log M=O(y)\), small choice of \(c\), and sufficiently large \(k\) give (3). Finally \(G/nG\) has at least \(n^r\) elements, all represented in the Selmer group.

Consequently a uniform bound \(K_B\ll X^C\) for these specified levels and inputs would force \(r\le4C\) on **every** positive-rank cube-free twist, by taking \(k\to\infty\) at each fixed \(d\). This implication concerns counting masks by their classes. It does not follow for \(D_d(m)\): in (9) the occupied set is literally constant. Formula (9) also rules out closing the argument merely by requiring every newly added prime to split in the Eisenstein field.

For a finite example of exact preservation take \(d=7,\ m_0=3,\ M=97\cdot127\cdot157\). All three added primes are \(7\bmod15\). Checking the 16 divisors of \(m_0M=5{,}802{,}249\) gives just \(q=3\), with \(4^3+5^3=7\cdot3^3\). For verification enumerate \(s\mid 7q^3\) with \(7q^3<s^3\le28q^3\) and test \((28q^3/s-s^2)/3\) for a square with the required parity and primitive positive numerators. There are 25 candidate sums across the 16 divisors.

## The class-count obstruction survives taking the least occupied multiplier

In (9) the added primes can all be discarded. A different construction forces the obstruction even when **every prime power of the multiplier occurs in an actual positive denominator**. For each fixed positive-rank \(d\) there are arbitrarily large such \(m\) and levels \(n=5^k\asymp_d\sqrt X\) for which

- each rational \(n\)-class contains at most one oriented positive point of denominator dividing \(m\);
- every genuine rational \(n\)-class has \(m_c\ge\exp(\gg_d X^{1/5})\);
- the multiplier is the lcm of denominators of positive multiples of a *single* rational point, and is also the lcm of its entire occupied fiber.

In particular, \(K_B\ge n^r\gg_d X^{r/2}\) for each fixed \(B\). A bound \(K_B\ll X^C\) at these separating levels even just on least occupied multipliers would imply \(r\le2C\) for all twists.

To prove this, fix a nontorsion \(G_0\) and its irrational real period coordinate \(\alpha\in\mathbb R/\mathbb Z\). Positive points are the arc \((1/3,2/3)\) in this coordinate. Take arbitrarily large convergent denominators \(Q\), with \(|\alpha-a/Q|<1/Q^2\), and set \(y=Q/10\). For each prime \(p\equiv7\bmod15\) in \([y,2y]\) away from \(6d\), let \(t_p\) be the order of \(\phi G_0\) in \(E'_d(\mathbb F_p)\). By Hasse, \(t_p<Q/2\) for large \(Q\). As \(a,Q\) are coprime,
\[
                  \|t_p\alpha\|\ \ge\ 1/Q-t_p/Q^2\ \ge\ 1/(2Q).
\]
If this distance is at least \(1/3\), the multiple with index \(t_p\) is positive. Otherwise multiplying by \(\lceil1/(3\|t_p\alpha\|)\rceil\) puts it on the positive arc, by symmetry under negation. The endpoints are torsion and are never hit. Thus there is a positive multiple with index \(j_p\ll Q^2\) divisible by \(t_p\). Its denominator is divisible by \(p\), because \(\phi(j_pG_0)\) reduces to the origin.

Take \(m=\operatorname{lcm}_p q(j_pG_0)\). Then \(\log m\gg y\) from its prescribed prime divisors, and \(\log m\ll_{d,G_0} y^5\) by summing \(O(y)\) individual log denominators of size \(O_{d,G_0}(j_p^2)\). This proves both the lcm assertion and \(y\gg_{d,G_0} X^{1/5}\). Take the least power of five with \(n^2A>4(U+\log m)\). Two different points in one class would have difference of height at least \(n^2 A\), yet the triangle inequality for the square root of the canonical height bounds it by \(4(U+\log m)\). Finally all the prescribed primes retain trivial local \(5^k\)-quotient. Their total log weight is \(\gg y\) in every \(m_c\), proving the assertions. Here \(G_0\) is fixed once for the twist. This construction leaves open how many *different denominators* can arise among all the occupied classes of this least multiplier.

**A stronger covering of the split primes.** For every fixed \(\epsilon>0\), all but \(o(y/\log y)\) of these primes can be captured by positive indices \(j_p\ll y^{1+\epsilon}\) on the same sequence of \(y\)'s. Their lcm in the preceding proof therefore gives \(m_c\ge\exp(\gg_{d,\delta}X^{1/3-\delta})\) for any fixed \(0<\delta<1/3\), after choosing \(\epsilon\) sufficiently small.

At a good split prime, the Eisenstein Frobenius \(\pi\) of \(E'_d\) has norm \(p\) and \(\#E'_d(\mathbb F_p)={\rm N}(1-\pi)\). Indeed the reduction is ordinary, its endomorphism algebra contains the CM field and equals it, and the original maximal order identifies the integral endomorphisms with \(\mathbb Z[\omega]\). The degree of \(1-\pi\) counts all rational points since this map is separable. For a fixed \(t\le3y\), \(t\mid{\rm N}(1-\pi)\) puts \(1-\pi\) in one of at most \(\tau(t)\) ideals of norm at least \(t\). At a split rational prime distribute its exponent in \(t\) between the two prime ideals. At an inert prime take half the exponent rounded up, and at the ramified prime take the full exponent. Each ideal is principal. Its possible elements \(1-\pi\) in the disk of radius \(1+\sqrt{2y}\) number \(O(1+y/t)\), by the spacing of a scaled Eisenstein lattice. Thus at most \(O(\tau(t)(1+y/t))\) of the primes in the interval can have \(t_p=t\). [CM Frobenius and torsion modules](https://www.jmilne.org/math/CourseNotes/CM.pdf)

For \(T\le t<2T\), call an index bad if \(\|t\alpha\|<T/y^{1+\epsilon}\). Distinct \(t\)'s up to \(3y\) give phases spaced by at least \(1/(2Q)\), by the same convergent argument applied to their differences. Each individual phase also has this distance from zero. Consequently the number of bad \(t\)'s in this block is \(O(T/y^\epsilon)\), including when the interval is too small to hold any. The divisor bound \(\tau(t)\ll_\epsilon y^{\epsilon/2}\) now limits the number of associated primes to \(O_\epsilon(y^{1-\epsilon/2})\) per block. Summing over \(O(\log y)\) dyadic blocks loses \(o(y/\log y)\) primes. At every remaining prime the real-arc construction gives \(j_p\ll y^{1+\epsilon}\). The log of the new lcm is \(O_{d,G_0,\epsilon}(y^{3+2\epsilon})\), while its retained local weight is still \(\gg y\).

One may even take the lcm of **all** positive multiples through \(T_0=\lceil C y^{1+\epsilon}\rceil\), with \(C\) the absolute constant in the index bound. Its log is \(O_{d,G_0}(T_0^3)\) by the quadratic height law. Positive indices have density \(1/3\) by irrational rotation. Two distinct positive indices on this line give different denominators, by the fixed-denominator independence theorem. Consequently the same one-point-per-class conclusion and mask lower bound \(\exp(\gg_{d,\delta}X^{1/3-\delta})\) coexist with **at least \(\gg_d X^{1/3}\) genuinely occupied denominators**. [Independence of distinct unsigned pairs at a fixed denominator](../../notes/Four%20primitive%20points%20and%20their%20signed%20halves.md)

## Half the height on completely splitting primes of mixed multiples

For \(n=2^b3^a,\ b\ge1,\ a\ge0\), there is a complementary single-point restriction with constants independent of \(a,b\). Write \(P=nS=2R\) on a nontorsion rational line, \(R=[u:v:w]\) in primitive signed coordinates, and set
\[
 B_R=u^2+uv+v^2,\qquad b_R=B_R/3^{v_3(B_R)}.
\]
Then \(b_R\mid q(P)\), all its prime divisors split completely in \(\mathbb Q(\omega,F_d[n(1-\omega)])\), and
\[
                         \log b_R=H(P)/2+O(1) .                      \tag{7}
\]
The implied constant is absolute and the identity also holds for signed \(P\). The support and divisibility follow from the duplication formula: \(B_R\) is odd, \(v_3(B_R)\le1\), and for \(p\ge5\) dividing it, \(u/v\) is a nontrivial cube root of unity and \(p\nmid dw\). The reduction of \(R\) has Eisenstein annihilator \((2(1-\omega))\). Since \(R=(n/2)S\), the annihilator of the reduction of \(S\) is \((n(1-\omega))\). At this split prime its Eisenstein multiples are rational and exhaust the torsion module. [Duplication and mixed-level splitting proof](Modular%20descent.md#which-multiplier-primes-survive-simultaneous-binary-and-cubic-division)

For the size assertion transport \(R\) to \([u:v:\sqrt[3]d\,w]\) on \(F_1\). Its absolute plane height is \(\log\max(|u|,|v|,\sqrt[3]d\,w)\). There are no common finite factors since \(u,v\) are coprime. The third entry has size at most \(2^{1/3}\max(|u|,|v|)\), even for signed numerators. The positive definite \(B_R\) is between \(\frac12\max(|u|,|v|)^2\) and \(3\max(|u|,|v|)^2\). On the fixed cubic the plane height differs from \(3\widehat h(R)=H(R)\) by an absolute constant, by its hyperplane divisor \(3(O)\). Therefore \(\log b_R=2H(R)+O(1)=H(P)/2+O(1)\).

Here is a counting consequence that permits arbitrarily many untracked split primes. Let \(T\) be any fixed \(h\) primes and \(m_{\rm out}\) the part of \(m\) on good completely splitting primes outside \(T\) in the field in (7). For fixed \(0<\epsilon<1/3\) there are at most \(C_\epsilon^{1+h}\) positive \(P\in nG\) with \(q(P)\mid m\) and
\[
                    \log m_{\rm out}\le(1/3-\epsilon)H(P).         \tag{8}
\]
This includes the whole \(nG\) fiber if \(\log m_{\rm out}\le(1/3-\epsilon)n^2A\). Indeed (7) places at least \((1/6+\epsilon)H(P)-O(1)\) of \(\log b_R\) on \(T\). Over each such prime the transported half approaches a point above a nonidentity infinity flex under doubling to depth at least \(v_p(b_R)\). To see the full depth, the doubled denominator contains \(b_R\), the local parameter at its infinity flex has depth \(v_p(q(P))\), and doubling is étale at these good primes. The fixed cubic, its division targets and the degree of the field of the transported half are independent of \(n,d\); one may adjoin the fixed targets. The half has plane height \(H(P)/4+O(1)\). The tracked proximity thus exceeds \((2/3+4\epsilon)h_{\rm pl}(R)-O(1)\). Apply the quantitative approximation bound on the fixed plane cubic. Each half determines its double. [Approximation bound and its constants](Cubic%20lifts%20and%20concentrated%20denominator%20primes.md#a-uniform-approximation-bound-on-a-fixed-cubic) · [Evertse, quantitative Subspace Theorem](https://numdam.org/item/CM_1996__101_3_225_0.pdf#page=5)

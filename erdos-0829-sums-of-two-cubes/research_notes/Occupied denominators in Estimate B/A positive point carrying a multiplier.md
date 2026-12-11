# When one positive denominator can carry a multiplier

Write \(D_d(m)\) for the number of occupied divisors of \(m\) on \(F_d:x^3+y^3=d\), with \(d>0\) cube-free. A positive rational point \(R\) whose reduced denominator \(W(R)\) is divisible by \(m\) gives \(D_d(m)\le D_d(W(R))\). For this replacement to preserve a bound by a power of \(H=\max(2,\log(2dm^3))\), one needs \(\log(2dW(R)^3)\le H^{O(1)}\).

There is a quantitative obstruction to finding such a point. On **every rational point in a height ball**, one character of the finite local reduction group must approximate the real elliptic logarithm. This assertion is uniform in the twist and its rank. The obstruction actually occurs on occupied multipliers. On a rank-one twist the maximal order at a single occupied denominator is strictly smaller than the maximal order at unrestricted multipliers, and the constant for the former can be computed exactly.

## A finite character or a positive common multiple

Use \(h(P)=3\widehat h(P)=\widehat h(\phi P)\), where \(\phi(x,y)=(-xy,x^3)\) maps to \(E'_d:Y^2-dY=X^3\). Let \(\alpha:F_d(\mathbb R)\to\mathbb R/\mathbb Z\) be a circle isomorphism with the infinity flex as origin. The two axial flexes have order three, so the positive arc is \(I=(1/3,2/3)\) in either orientation. Write \(\|v\|_{\mathbb T}\) for distance to the nearest integer. For \(m\ge1\) put
\[
 K_m=\{O\}\cup\{P:m\mid W(P)\},\qquad
 A_m=F_d(\mathbb Q)/K_m,\qquad \rho_m:F_d(\mathbb Q)\to A_m .
\]
Assume positive rank, so the rational group is torsion-free. Rank zero has bounded \(D_d(m)\). Each level \(p^j\mid m\) is a subgroup condition by pullback from the formal group of \(E'_d\). The index \(J=|A_m|\) satisfies \(J\le4^{\omega(m)}m\). Indeed the displayed model has discriminant \(-27d^4\) with every valuation below twelve, so it is minimal everywhere. At good primes the index of the first formal subgroup is at most \(p+1+2\sqrt p\le4p\). Bad reduction is additive since \(j(E'_d)=0\), with nonsingular group of size \(p\) and component group of order at most four. Each subsequent local depth costs a factor \(p\). Multiply the local bounds and restrict to the rational isogeny image. [Formal subgroup and height comparison](../../notes/Occupied%20denominators%20in%20growing%20rank.md#the-facts-used) · [Silverman, VII.6.1 and the reduction filtration](https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=216) · [The real positive arc](../../notes/rank-one-extremal-constant.md#denominators-and-the-positive-real-arc)

For \(U\ge2\) define
\[
 \Delta_m(U)=\min_{\chi\in\operatorname{Hom}(A_m,\mathbb R/\mathbb Z)}
     \max_{P\in F_d(\mathbb Q),\ h(P)\le U}
       \|\alpha(P)-\chi(\rho_m P)\|_{\mathbb T}.
\]
If \(0<\eta\le1/4\) and \(\Delta_m(U)>\eta\), there exists a positive \(R\in K_m\) with
\[
 h(R)\ll U\,[r\log(2+rU)]^4 [\log(2J)]^2\,\eta^{-2},       \tag{1}
\]
where \(r=\operatorname{rank}F_d(\mathbb Q)\). Conversely any positive \(R\in K_m\) of height at most \(U\) gives \(\Delta_m(U)\ge1/3\).

**A small set generating the ball by signed sums.** Choose a maximal subset \(T_1,\ldots,T_b\) of the height ball with all its subset sums distinct. Every point of the ball is a sum of these with coefficients in \(\{-1,0,1\}\), since otherwise adjoining it preserves distinctness. The \(2^b\) sums lie in a ball of radius \(b\sqrt U\) in the height norm. Distinct sums have distance at least an absolute constant by the twist height gap. Comparing volumes gives \(2^b\le(1+Cb\sqrt U)^r\), hence \(b\ll r\log(2+rU)\). For the last implication put \(v=b/r\), take logarithms and absorb \(\log(1+v)\) into \(v\log(2)/2+O(1)\). An empty generating set gives \(\Delta_m(U)=0\).

**A finite Fourier calculation.** Put \(t=\lceil\log(2J)\rceil\), \(B=\lceil2b/\eta\rceil\), and \(e(v)=\exp(2\pi i v)\). Form two independent random sums, each using \(t\) independent coefficients uniform in \(\{0,\ldots,B-1\}\) on each \(T_i\). Their difference \(S\) has \(h(S)\le U(btB)^2\). If some realization in \(K_m\) has \(\|\alpha(S)\|_{\mathbb T}\ge1/6\), one of \(S,2S,3S\) is positive: starting with distance in \([1/6,1/3]\), step until crossing \(1/3\); distance already in \((1/3,1/2]\) needs one step. Nonzero rational points here have irrational circle coordinates. This proves (1) in that case.

Otherwise \(\operatorname{Re} e(\alpha(S))\ge1/2\) on \(\rho_m S=0\). Write \(f_B(v)=B^{-1}\sum_{j=0}^{B-1}e(jv)\). Character orthogonality, applied to the two independent sums, gives
\[
 \sum_{\chi}\prod_{i=1}^b
   |f_B(\alpha(T_i)-\chi(\rho_m T_i))|^{2t}
 \ \ge\ \tfrac12\sum_{\chi}\prod_{i=1}^b
   |f_B(\chi(\rho_m T_i))|^{2t} \ \ge\ \tfrac12 .
\]
The two sides before the last inequality are \(J\) times the restricted expectation and half the probability of the conditioning event, respectively. For one of the \(J\) characters each individual factor before taking the power is at least \((2J)^{-1/(2t)}>1/2\), since all are at most one. The geometric sum gives \(|f_B(v)|\le 1/(2B\|v\|_{\mathbb T})\) for nonintegral \(v\). Thus this single \(\chi\) approximates every \(\alpha(T_i)\) within \(1/B\). Signed addition proves \(\Delta_m(U)\le b/B\le\eta\), proving the implication. The converse evaluates any character at the zero reduction of \(R\).

**Consequence for Estimate B.** A sequence on which \(D_d(m)\) exceeds every fixed power of \(H\) has a subsequence of one of the following two types.

1. Single **occupied** multipliers \(W(R)\) still violate every logarithmic power. This happens when positive common multiples have \(h(R)\le H^C\) infinitely often for one fixed \(C\). Positivity gives \(\log W(R)=h(R)-(\log d)/3+O(1)\).
2. For every fixed \(a,b>0\), eventually one character of \(A_m\) approximates \(\alpha\) on **all** points of height at most \(H^a\) with uniform error at most \(H^{-b}\). Indeed otherwise (1), \(r\ll H\) and \(\log(2J)\ll H\) give the first alternative. The character may depend on the ball and the accuracy. On the ball containing the occupied witnesses its normalized values must in particular lie within \(H^{-b}\) of the positive arc on every positive witness.

Conversely either type still requires a superpolynomial count to violate B. Fine character approximation alone is possible in rank one. This separates the missing arithmetic from the unrestricted geometric count.

There is a direct signed consequence in large rank. Given \(s\) independent points of height at most \(U\) and an integer \(B\ge1\), at least
\[
       \max(0,\lceil s-\log J/\log(B+1)\rceil)
\]
independent points of \(K_m\) have height at most \(s^2B^2U\). Map the coefficient grid \(\{0,\ldots,B\}^s\) to \(A_m\). Some fiber has at least \((B+1)^s/J\) elements. A \(k\)-dimensional affine flat meets this grid in at most \((B+1)^k\) points, by projection onto independent coordinate axes. Take differences in the fiber and use the height triangle inequality. In particular \(s\ge cH/\log H\) independent occupied witnesses give at least \(s/2\) independent signed common multiples at height polynomial in \(H\), by taking \(B=\lceil H^{C/c}\rceil\) for a sufficiently large absolute \(C\). In the second alternative all of these points must approach the real infinity flex faster than every inverse power of \(H\). In primitive coordinates \((A,B')/q\) this means \((A+B')/(d^{1/3}q)\ll_N H^{-N}\) for every fixed \(N>0\). On scaling the curve to \(F_1\), the sum of the two affine coordinates has a zero of order two at the infinity origin, since its reciprocal is a constant multiple of the Weierstrass abscissa.

For a small example, \(d=19,m=6\) has occupied divisors \(2,3\), with positive points \((3,5)/2,(1,8)/3\). A positive common multiple is \((9613,27323)/10386\), where \(10386=2\cdot3^2\cdot577\). The occupied divisors of this new multiplier are exactly \(2,3,10386\). This can be checked by enumerating \(s\mid19q^3\) in the real interval and testing \(3(a-b)^2=4(19q^3)/s-s^2\).

## How much one occupied multiplier can carry in rank one

Fix any positive rank-one cube-free twist and a generator \(G\). Put \(W_j=W(jG)\), \(\alpha_0=\alpha(G)\), and \(H_j=\log(2dW_j^3)\). Distinct positive indices give distinct denominators, even when points of either sign are admitted. At every \(j>1\) a primitive prime first occurs in \(W_j\); its indices of occurrence form exactly \(j\mathbb Z\) by the subgroup law. Also \(W_1\mid W_k\) for every \(k\). Thus \(W_j\mid W_k\) exactly when \(j\mid k\). More generally a finite nonempty set of indices \(S\) satisfies
\[
 W_j\mid\operatorname{lcm}_{k\in S}W_k
       \quad\Longleftrightarrow\quad j\mid k\text{ for at least one }k\in S .
                                                               \tag{2}
\]
For \(j>1\), a primitive prime must occur in some term of that lcm. Keeping the positive \(jG\)'s gives the exact occupied count. This implication uses that **all** rational points are on the same line. [Everest, Ingram and Stevens, Theorem 1.1](https://arxiv.org/html/math/0703553#S1.T1)

The sharp maximal order on the occupied multipliers themselves is
\[
 \limsup_{\substack{k\to\infty\\ \{k\alpha_0\}\in I}}
  \frac{\log D_d(W_k)\,\log\log H_k}{\log H_k}
       =\frac{\log2}{2}.                                      \tag{3}
\]
By (2) the exact count is \(\#\{j\mid k:\{j\alpha_0\}\in I\}\). For the upper bound use the maximal order of \(\tau(k)\) and \(H_k=3h(G)k^2+O_d(1)\) for positive \(kG\). The upper divisor estimate also follows by splitting prime factors at \(\log k/(\log\log k)^2\), as in the divisor-entropy proof. [Divisor estimate](Denominator%20moments.md#a-cap-bound-using-occupied-prime-power-levels)

For the matching lower bound, the following construction works for **every irrational** \(\alpha_0\). It ensures positivity of the index and exponentially many of its divisors simultaneously. Take arbitrarily large reduced rational approximants \(a_0/Q\) with \(|\alpha_0-a_0/Q|<Q^{-2}\), and let \(y=\lfloor Q/4\rfloor\), \(P=\prod_{p\le y}p\). For \(1\le v\le y\) one has \(\|v\alpha_0\|_{\mathbb T}\ge 3/(4Q)\).

First find \(K\mid P\), \(P/K\le y^2\), such that \(\|lK\alpha_0\|_{\mathbb T}\ge y^{-4}\) for every \(1\le l\le y\). Take \(K=P\) if it works. Otherwise let \(b\le y\) be the smallest offending multiplier and \(a\) the nearest integer to \(bP\alpha_0\), so \((a,b)=1\). For \(g=(a,P)\), one must have \(bP/g>y\), since the distance of \((bP/g)\alpha_0\) to the integer \(a/g\) is less than \(y^{-4}/g\). Multiply distinct prime factors of \(P/g\) until their product \(D\) first gives \(bD>y\). Then \(bD\le y^2\) and \((a,bD)=1\). For \(K=P/D\), the phase \(K\alpha_0\) differs from \(a/(bD)\) by less than \(y^{-4}/(bD)\). Its first \(y\) multiples therefore have distance at least \(1/(2y^2)\) from zero.

For every \(d_0\mid K\), choose \(d_1=d_0\) if \(\|d_0\alpha_0\|_{\mathbb T}\ge1/(2y)\). Otherwise let \(n_0\) be the nearest integer to \(d_0\alpha_0\). For large \(y\), \(d_0\nmid n_0\), since \(\|\alpha_0\|_{\mathbb T}>0\) is fixed. By square-freeness some \(p\mid d_0\) does not divide \(n_0\). Then \(d_1=d_0/p\) has \(\|d_1\alpha_0\|_{\mathbb T}>1/(2y)\), by comparison with \(n_0/p\). For an irrational phase at distance \(z\) from zero its first visit to \(I\) occurs at index \(\lfloor1/(3z)\rfloor+1\) when \(z<1/3\), and at index one otherwise. Thus some \(l\le y\) gives \(ld_1\alpha_0\in I\bmod1\). For one common \(l\), at least \(\tau(K)/[y(1+\pi(y))]\) distinct positive indices \(ld_1\) divide \(lK\). The multiplicity accounts for the one prime that may have been deleted. By the choice of \(K\), a further \(c\ll y^4\) makes \(k=clK\) positive while retaining all these divisors. Now \(\log k\sim y\) and \(\log\tau(K)=(\log2+o(1))y/\log y\), by the prime number theorem and \(P/K\le y^2\). This proves (3).

## The cost of carrying every positive index through \(T\)

On the same twist let \(M_T=\operatorname{lcm}\{W_j:1\le j\le T,\ jG\text{ positive}\}\) and \(L_T=\operatorname{lcm}\{j:1\le j\le T,\ jG\text{ positive}\}\). Then \(K_{M_T}=L_T\mathbb ZG\), by (2) for single-term divisibility in both directions. In particular
\[
 \lim_{T\to\infty}\frac{\log L_T}{T}
       =\frac53-\frac{\pi^2}{9}=\kappa .                       \tag{4}
\]
To see this, the contribution of proper prime powers to \(\log L_T\) is \(O(\sqrt T\log^2 T)\). In the band \(T/(b+1)<p\le T/b\), a prime occurs precisely if one of the first \(b\) multiples of \(p\alpha_0\) hits \(I\). This test has circle measure \(1-2/(3b)\) by the first-visit formula. Prime multiples of an irrational are equidistributed, also with \(\log p\) weights by partial summation. The fixed bands therefore contribute the sum of \((1-2/(3b))/(b(b+1))\) to the limiting coefficient. Primes below \(T/(B+1)\) contribute \(O(T/(B+1))\), allowing \(B\to\infty\). The series evaluates to (4) since \(\sum_{b\ge1}1/(b^2(b+1))=\zeta(2)-1\). [Green and Tao, Theorem 7.1, applied to an irrational circle rotation](https://annals.math.princeton.edu/wp-content/uploads/annals-v175-n2-p03-p.pdf#page=20)

There is also an exact constant for the input size:
\[
 \lim_{T\to\infty}\frac{\log M_T}{h(G)T^3}
  =\frac{1-\tfrac23(\zeta(4)+\zeta(3)+\zeta(2)-3)}{3\zeta(3)} .
                                                               \tag{5}
\]
The logarithmic weight of the levels first occurring at index \(j\) is \(h(G)J_2(j)+o_d(j^2)\), where \(J_2(j)=\sum_{a\mid j}\mu(a)(j/a)^2\). Count each first level once using the same first-visit condition on the band for \(j\). For every fixed finite union \(U\) of intervals,
\[
 \sum_{j\le Z} J_2(j)\mathbf1_{\{j\alpha_0\}\in U}
   \sim |U|\, Z^3/(3\zeta(3)) \quad (|U|>0).
\]
Expand \(J_2\), apply equidistribution with squared weights to the multiples of each fixed \(a\), and bound the tail beyond \(a>A\) by \(O(Z^3\sum_{a>A}a^{-3})\). The small-index bands then cost \(O(T^3/B^3)\); the accumulated \(o_d(j^2)\) is \(o_d(T^3)\). This gives \((3\zeta(3))^{-1}\sum_b (b^{-3}-(b+1)^{-3})(1-2/(3b))\), which telescopes to (5). [First-level weights and Möbius inversion, equation (5)](../../notes/rank-one-extremal-constant.md#denominators-and-the-positive-real-arc)

These multipliers support exactly the positive indices through \(T\) by (2), hence \(D_d(M_T)=(1/3+o(1))T\). The minimum number of their occupied divisors needed to generate \(M_T\) **exactly** is \((53/216+o(1))T\), or a fraction \(53/72+o(1)\) of the occupied set. Indeed every maximal positive index under divisibility is required by its primitive prime, and these maximal indices suffice. For \(z=\|j\alpha_0\|_{\mathbb T}\in(1/3,1/2)\) the first integer \(k>1\) with \(kjG\) positive is \(4,6,3\) on the three consecutive intervals with endpoints \(1/3,5/12,4/9,1/2\). This follows by reducing \(2z,3z,4z,5z,6z\) modulo one. After reflection the corresponding circle lengths are \(1/6,1/18,1/9\). A positive index in the class for \(k\) is maximal precisely when \(j>T/k\). Equidistribution gives the coefficient \((1/6)(3/4)+(1/18)(5/6)+(1/9)(2/3)=53/216\). Even to retain a fixed positive fraction of the occupations, (2) and the divisor bound require \(T^{1-o(1)}\) original generators.

The least nonzero **signed** point in \(K_{M_T}\) has height \(h(G)L_T^2=\exp((2\kappa+o(1))T)\). The second alternative of the general reduction is visible explicitly: take the character of \(\mathbb Z/L_T\) with value at \(G\) nearest to \(\alpha_0\). On \(h(jG)\le U\) its error is at most \(\sqrt{U/h(G)}/(2L_T)\). It is smaller than every inverse power of \(\log M_T\) on any fixed polynomial height ball. Rank one still satisfies Estimate B. What remains is a bound for occupied single denominators in growing rank, and a bound on the number of occupations compatible with this character approximation when the rank grows.

**Numerical check on \(F_9\).** The integral point \(G=(1,2)\) generates up to sign: the rational rank is one, and a higher multiple of a generator cannot have denominator one by the primitive divisor theorem. Integrating \(dx/y^2\) along the positive arc gives
\[
 \alpha_0=\tfrac13+\frac{B_{1/9}(1/3,1/3)}{6B_{1/2}(1/3,1/3)} .
\]
In the increasing-\(x\) orientation, \(10^{24}\alpha_0\) lies between the consecutive integers \(425817630922476509308832\) and \(425817630922476509308833\). To check the enclosure, expand \(B_z(1/3,1/3)/z^{1/3}\) through degree 94. Its degree-\(n\) coefficient is \((2/3)_n/[n!(n+1/3)]\), and the omitted positive tail is at most \(z^{95}/[(95+1/3)(1-z)]\). Bound \((2/9)^{1/3}\) by cubing consecutive endpoints on the \(10^{-24}\) grid. The two angle endpoints give identical floors of \(3j\alpha_0\) for every \(1\le j\le500000\). There are exactly **166667** positive indices and **122688** divisibility-maximal ones. Enumerating the prime powers and Jordan weights gives \(\log L_T/T=0.5687640\) and normalized Jordan mass \(0.1055024\), against the respective limits \(0.5700440\) and \(0.1055017\). The Jordan mass checks the integer sum in the proof of (5); it does not numerically evaluate elliptic denominators of these sizes. [Rank data for the minimal model of \(F_9\)](https://www.lmfdb.org/EllipticCurve/Q/243/a/1)

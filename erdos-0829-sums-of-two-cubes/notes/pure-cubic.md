# The norm-one elements of a pure cubic field

Let \(D>1\) be positive and cube-free, let \(\theta^3=D\), and let \(K=\mathbb Q(\theta)\). For a positive representation \(x^3+y^3=n=Db^3\), the element

\[
 \alpha(x,y)=\frac{\sqrt[3]{n}-x}{y}\in K^\times
\]

has norm one. The ordinary units of \(K\) have rank one. The proposition below quantifies how many independent elements occur outside even the larger group of units supported over the prime divisors of \(n\).

## A fixed field with many independent denominator primes

**Proposition.** Suppose \(C_D:u^3+v^3=D\) has an infinite-order rational point \(P\). For infinitely many \(n=Db^3\), the images of the elements \(\alpha(x,y)\) attached to its positive ordered representations generate a subgroup of rank \(\gg_{D,P}(\log n)^{1/3}\) in

\[
 K^\times/\mathcal O_{K,S(n)}^\times,\qquad
 S(n)=\{\mathfrak p:\mathfrak p\mid p,\ p\mid n\}.
\]

Write \(jP=(U_j:V_j:W_j)\) in primitive integral coordinates with \(W_j>0\). Cube-freeness gives \(\gcd(U_j,V_j)=1\), and the equation gives pairwise coprimality of \(U_j,V_j,W_j\). In addition \(\gcd(V_j,D)=1\). For positive \(D>1\) cube-free, the rational curve points with \(u=0\) or \(v=0\) are absent because \(D\) is not a rational cube.

For each \(j\), put \(\alpha_j=(W_j\theta-U_j)/V_j\). This generates \(K\), and its monic minimal polynomial equals

\[
 T^3+\frac{3U_j}{V_j}T^2+\frac{3U_j^2}{V_j^2}T-1 .
\]

Consequently \(\alpha_j\) is an algebraic integer, and hence an ordinary unit, exactly when \(|V_j|=1\). At every rational prime \(p\mid V_j\), the linear coefficient has negative valuation since \(2v_p(V_j)>v_p(3)\). Some place over \(p\) therefore gives \(\alpha_j\) negative valuation. At each \(p\nmid V_j\) its polynomial and that of its inverse are \(p\)-integral, so all its valuations over \(p\) vanish.

For \(p\nmid 3D\) dividing \(V_j\), the ideal factorization can also be written explicitly. The reduction of \(\theta\) must equal \(U_j/W_j\) at each prime dividing \(W_j\theta-U_j\). This is a simple linear factor of \(X^3-D\bmod p\), and \(p\) does not divide the discriminant of the order \(\mathbb Z[\theta]\). Hence it selects a unique degree-one prime \(\mathfrak p_j\). The \(p\)-part of the ideal \((\alpha_j)\) equals \(\mathfrak p_j^{3e}/(p)^e\), where \(e=v_p(V_j)\), by taking the norm of \(W_j\theta-U_j\).

On \(E_D:Y^2-DY=X^3\), put \(Q=\phi(P)\) for \(\phi(u,v)=(-uv,u^3)\). This is a degree-three isogeny. The point \(T=(0,0)\) has order three because \(Y=0\) meets the cubic three times there. For \((u,v)\) on \(C_D\), the line from \(T\) to \(\phi(u,v)\) has slope \(-u^2/v\). The addition formula yields

\[
 X(\phi(u,v)+T)=\frac{u^4}{v^2}+uv=\frac{Du}{v^2},
 \qquad
 X(jQ+T)=\frac{D U_jW_j}{V_j^2}.
\]

The last fraction is reduced. Verzobio's Theorem 1.3 applied to \(Q\) and the prime-order \(T\) therefore gives, for every sufficiently large \(j\), a prime \(p_j\) dividing \(V_j\) and none of \(V_1,\ldots,V_{j-1}\). Distinct indices have distinct \(p_j\). Exclude the finitely many indices where a chosen \(p_j\) divides \(3D\). The remaining primes are primes of good reduction for \(E_D\). [Verzobio, Theorem 1.3](https://arxiv.org/html/1906.00632) · [Published article](https://doi.org/10.1016/j.jnt.2019.09.003)

Write \(d_j\) for the order of the reduction of \(Q\) modulo \(p_j\). At this prime \(j\overline Q=-\overline T\), of order three. By primitivity of \(p_j\), \(j\) is the least positive index with that value. Hence \(d_j>j\) and \(d_j\mid 3j\), giving \(d_j\in\{3j/2,3j\}\).

Take \(b_J=\operatorname{lcm}(W_1,\ldots,W_J)\) and \(n_J=D b_J^3\). If \(2J/3<j\le J\), then \(d_j>J\). Since \(X(kQ)=-U_k V_k/W_k^2\) is reduced, the prime \(p_j\) divides \(W_k\) exactly when \(d_j\mid k\). Thus \(p_j\nmid n_J\).

The real elliptic group \(C_D(\mathbb R)\) is a circle, as \(y^2=x^3-432D^2\) has one real root. Its multiples of \(P\) are equidistributed. The positive arc contains \(\gg_P J\) members \(jP\) with \(2J/3<j\le J\). Clearing by \(b_J\) gives distinct positive representations of \(n_J\), each with

\[
 \frac{\sqrt[3]{n_J}-b_J U_j/W_j}{b_J V_j/W_j}
 =\alpha_j .
\]

For any multiplicative relation of these elements modulo \(\mathcal O_{K,S(n_J)}^\times\), take the largest index having a nonzero exponent. At a place over \(p_j\), its valuation is nonzero, every preceding factor is a unit, and the right side is a unit since \(p_j\nmid n_J\). This contradicts the relation. The indicated classes are independent.

Finally \(\log W_k\ll_{D,P} k^2\) by the fixed-curve comparison with the canonical height of \(kQ\), whence \(\log n_J\ll_{D,P} J^3\). The integers \(n_J\) tend to infinity, since the positive arc contains infinitely many distinct points of bounded real coordinates and their denominators cannot stay bounded. This proves the proposition. [Silverman's denominator-clearing construction for positive cubes, pp. 336–337](https://sites.math.rutgers.edu/~tunnell/courses/574/574-S19/taxi.pdf)

## Exact check on \(u^3+v^3=9\)

With \(P=(1,2)\), the first five primitive triples are \((1,2,1)\), \((20,-17,7)\), \((-271,919,438)\), \((188479,-36520,90391)\), and \((-152542262,169748279,53023559)\). All 80 indices \(1\le j\le80\) had a prime in \(|V_j|\) absent from the earlier \(|V_i|\), as verified by repeatedly dividing out gcds with \(\prod_{i<j}|V_i|\) until the remaining cofactor was coprime. There were 27 positive points.

For \(J=36\), \(b_J\) has 4,402 decimal digits and \(n_J\) has 13,207. Every one of \(j=25,\ldots,36\) had a fresh prime outside \(n_J\). The positive indices were \(25,27,29,32,34\). After removing all prime factors shared with \(n_J\prod_{i<j}|V_i|\), their remaining cofactors had, respectively, 198, 241, 278, 317, and 380 digits. Each cofactor exceeding one certifies a fresh outside prime by integer gcds alone. These finite computations illustrate the proposition. They do not give a bound for general representations. The chord and tangent routines used to generate the multiples are given in the accompanying file. [Exact group law and denominator checks](../code/check_829.mjs)

## Effect on the split-prime field count

The independent Eisenstein descent gives a small refinement to the field count in the earlier split-prime bound. Write \(x=ga,\ y=gb\) with \(\gcd(a,b)=1\), \(z=a+\omega b\), and \(\omega^2+\omega+1=0\). Then \(a+b=-\omega z-\omega^2\overline z\), and

\[
 \frac{a+b}{-\omega z}=\frac{-\omega^2n}{(gz)^3}\,\frac{z}{\overline z}.
\]

Only split primes \(p\) can affect the valuations of \(z/\overline z\). If \(p\) divides \(z\overline z\), it divides just one conjugate prime factor of \(z\), and \(p\nmid a+b\). Its exponent in the norm is \(v_p(n)-3v_p(g)\). Thus a split \(p\) with \(3\mid v_p(n)\) contributes a cube to \(z/\overline z\). Let \(h_0\) count split primes in the cube-free part of \(n\). The possible classes of \(z/\overline z\) modulo cubes number at most \(3^{h_0+1}\), allowing three classes from the Eisenstein units. Consequently this step needs at most \(3^{h_0+1}\) fields of degree at most six. The unit-equation factor continues to depend on all split primes of \(n\).

## How far can a sieve of the divisor discriminants reach?

For positive \(n\) and a divisor \(s\), put \(\Delta_s=(4n/s-s^2)/3\). An ordered nonnegative representation with \(x+y=s\) requires \(\Delta_s=(x-y)^2\), \(s^3\in[n,4n]\), and the correct parity. The following construction gives many false positives even when the square test is performed at every prime dividing \(n\) and every prime up to a growing cutoff.

**Theorem.** There exist absolute \(c_1,c_2>0\) and infinitely many square-free \(n\) composed entirely of primes congruent to \(1\bmod 24\) such that \(R(n)=0\) and at least

\[
 \exp\!\big(c_1(\log\log n)^2\big)
\]

distinct divisors \(s\) satisfy \(n^{1/3}\le s\le1.1n^{1/3}\). For each of them \(\Delta_s\) is a positive integer, \(\Delta_s\le s^2\), \(\Delta_s\equiv1\bmod8\), and \(\Delta_s\) is a square in \(\mathbb Z_p^\times\) at every \(p\mid n\) and every

\[
 p\le c_2\,\frac{\log n}{(\log\log n)^2}.
\]

**Proof.** Let \(h=3t\to\infty\), \(y=e^{\sqrt h}\), \(M=72\prod_{p\le y}p\), and \(X=M^{12}\). By the prime number theorem for the fixed progression \(1\bmod24\), the interval \([X,1.1X]\) contains \(\gg X/\log X\) primes in that progression. Some residue class \(a\bmod M\) contains a pool of

\[
 L\gg\frac{X}{M\log X}\ge X^{0.90}
\]

such primes for all large \(h\). The residue \(a\) is a unit modulo \(M\). [Fixed-modulus prime number theorem, §5.4](https://kskedlaya.org/ant/chapter-5.html)

Color each unordered pair of pool primes \(p,q\) by the Legendre symbol \((p/q)\in\{1,-1\}\). Quadratic reciprocity makes the color symmetric. Every set of \(4^h\) vertices contains a monochromatic \(h\)-clique by \(R(h,h)\le\binom{2h-2}{h-1}\). The latter follows from \(R(a,b)\le R(a-1,b)+R(a,b-1)\). Counting all \(4^h\)-subsets and their monochromatic \(h\)-subsets proves that there are at least

\[
 \frac{\binom Lh}{\binom{4^h}h}
 \ge (L/4^h)^h\ge X^{3h/4}
\]

monochromatic \(h\)-subsets for large \(h\), since \(\log X\asymp y\gg h\). Each gives a distinct square-free product \(n\le(1.1X)^h\). The number of integers \(m\le(1.1X)^h\) with a nonnegative two-cube representation is at most \((1+(1.1X)^{h/3})^2\). This is \(o(X^{3h/4})\), so we can choose a product \(n\) with \(R(n)=0\). [Erdős and Szekeres, *A combinatorial problem in geometry*](https://www.numdam.org/item/CM_1935__2__463_0/)

Sort the \(h\) factors and partition them into \(t\) consecutive triples. Choose one factor from each triple to form \(s\). There are \(3^t\) distinct products. The absolute value of \(\log(s/n^{1/3})\) is at most the sum, over the disjoint triples, of \(\log(\max/\min)\). The latter telescopes to at most \(\log(1.1)\). Simultaneously cycling the chosen position in every triple partitions the choices into orbits of three, and the three products in each orbit multiply to \(n\). At least \(3^{t-1}\) choices therefore satisfy \(n^{1/3}\le s\le1.1n^{1/3}\). For those choices \(0<\Delta_s\le s^2\).

Set \(q=n/s\). All primes chosen for \(s\) and \(q\) equal \(a\) modulo \(M\), so

\[
 s\equiv a^t,\qquad q\equiv a^{2t},\qquad
 \Delta_s\equiv a^{2t}\pmod {M/3}.
\]

Consequently \(\Delta_s\) is an integer and is a unit square at every odd prime at most \(y\), by Hensel lifting. At two it is \(1\bmod8\). For a prime \(p\mid s\), \((3/p)=1\) and the \(2t\) prime factors of \(q\) all have the same Legendre symbol at \(p\). Thus \((q/p)=1\), and \(\Delta_s\equiv4q/3\bmod p\) is a unit square. At \(p\mid q\), \((-3/p)=1\) since \(p\equiv1\bmod3\). Hence \(\Delta_s\equiv-s^2/3\bmod p\) is again a unit square. This proves every asserted local square condition.

The prime number theorem gives \(\log M\asymp y\). All factors of \(n\) belong to \([X,1.1X]\), so \(\log n\asymp h y\) and \(\log\log n=\sqrt h+\log h+O(1)\). It follows that \(y\gg\log n/(\log\log n)^2\) and \(3^{t-1}\ge\exp(c_1(\log\log n)^2)\) for some absolute \(c_1>0\). The values of \(n\) tend to infinity.

**Finite example.** Take the twelve primes

\[
\begin{gathered}
10001521,\ 10013401,\ 10031761,\ 10119601,\ 10156681,\ 10196281,\\
10298521,\ 10410121,\ 10512721,\ 10562401,\ 10656361,\ 10908721 .
\end{gathered}
\]

All are \(1\bmod360\). Every unordered pair has Legendre symbol \(-1\). Of the 4,096 divisors of their product, exactly 240 satisfy \(n\le s^3\le4n\). All 240 have \(\Delta_s\) a unit square at \(2,3,5\) and at the twelve support primes. Integer square-root testing on all 240 gives \(R(n)=0\). For example, choosing one prime in each adjacent triple gives

\[
 s=11337079555793416837817606401,\qquad
 \Delta_s=128517312929488476170704499350673019898019015960373138241 .
\]

The theorem rules out counting these local survivors as an upper-bound strategy. The global square test or further information is needed to estimate \(R(n)\).

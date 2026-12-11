# Four primitive representations as a sum of two positive cubes

**Theorem.** There is a constant $c>0$ such that, for every sufficiently large $B$, at least $c(\log B)^3$ distinct integers $N\le B$ have four distinct unordered representations
$$
N=a_i^3+b_i^3,\qquad a_i,b_i>0,\qquad \gcd(a_i,b_i)=1\quad(1\le i\le4).
$$
The four pairs can be ordered so that their points on $F_N:x^3+y^3=N$ generate a subgroup of rank three and satisfy $P_1+P_2=P_3+P_4\ne O$. At least $c'(\log B)^{3/2}$ distinct integers up to $B$ have the additional property that a fifth representation uses coprime integers of opposite signs. Even among the integers with the fifth signed pair, at least $c''\sqrt{\log B}/(\log\log B)^{5/6}$ different cube-free parts occur. All three constants are positive and independent of $B$.

A 2004 paper modeled the positive coprime representations of each integer as independent and predicted only finitely many quadruples. Its authors themselves questioned the independence assumption. The construction below produces infinitely many quadruples linked by one elliptic relation. Erdős problem 829 asks for an upper bound $R(n)\ll(\log n)^C$ on the total number of representations of each $n$. That upper bound remains open. [Bloms et al., *Integer Points on Cubic Twists of Elliptic Curves*, §§2–4, pp. 516–518](https://www.pme-math.org/journal/issues/PMEJ.Vol.11.No10.pdf) · [Erdős problem 829](https://conjectures.io/problems/erdos829-erdos-829)

The least reported integer with four individually coprime positive pairs is $1\,801\,049\,058\,342\,701\,083$, found independently by Gascoigne and Moore in 2003. Boyer records additional examples. Our search of the primary literature found these numerical results and no earlier proof of infinitude under the same positivity and coprimality conditions. [Gascoigne's entry](https://oeis.org/A080642) · [Boyer, §8.2](https://cs.uwaterloo.ca/journals/JIS/VOL11/Boyer/boyer.pdf) · [Silverman and Tate, §5.2](https://doi.org/10.1007/978-3-319-18588-0)

## A common third point

Start from the square-free integer
$$
N_0=2\,724\,248\,230\,569\,896\,697\,541
 =7\cdot19\cdot61\cdot73\cdot109\cdot139\cdot409\cdot547\cdot661\cdot2053.
$$
The four positive pairs are in Uwe Hollerbach's table. Hollerbach credits Christian Boyer with the additional signed pair $R=(-41\,039\,550,41\,571\,781)$. The following organization of the five pairs gives the construction. [Hollerbach, *Taxi, Taxi!*](https://oeis.org/A003825/a003825.html)

| First endpoint | Second endpoint | Line through both and $R$ |
| --- | --- | --- |
| $P_1=(10\,230\,894,11\,824\,693)$ | $P_2=(8\,518\,752,12\,818\,077)$ | $756x+1303y=23\,142\,130\,843$ |
| $P_3=(3\,515\,718,13\,891\,669)$ | $P_4=(13\,039\,368,7\,975\,069)$ | $228x+367y=5\,899\,826\,227$ |

Substitution verifies all five cube sums and all five coordinate gcds. With $O=[1:-1:0]$ as origin on the projective cubic, three collinear points sum to $O$. Hence the two sums in the theorem both equal $-R$.

## The elliptic curve of parameters

Keep the two directions $(s,-t)$, with $(s,t)=(1303,756),(367,228)$, and vary the common point $(X,Y)$. The line through that point has coordinates $(X+sz,Y-tz)$. Subtracting $X^3+Y^3$ from its cube sum and removing the root $z=0$ gives
$$
Fz^2+3(Xs^2+Yt^2)z+3(X^2s-Y^2t)=0,\qquad F=s^3-t^3 .
$$
The two remaining intersections are rational when the binary quadratic
$$
Q_{s,t}(X,Y)=9(Xs^2+Yt^2)^2-12F(X^2s-Y^2t)
$$
is a square. Denote the two forms by $Q_1,Q_2$. The intersection
$$
C:\quad Z_1^2=Q_1(X,Y),\qquad Z_2^2=Q_2(X,Y)
\qquad\text{in }\mathbb P^3
$$
maps to $[X:Y]$ with degree four. The table gives the coefficients of $X^2,XY,Y^2$ and the point counts of the reductions.

| $p$ | $Q_1\bmod p$ | $Q_2\bmod p$ | $\#C(\mathbb F_p)$ |
| --- | --- | --- | --- |
| $5$ | $(3,2,1)$ | $(0,3,0)$ | $6$ |
| $23$ | $(10,18,19)$ | $(1,3,22)$ | $16$ |

At each prime the two binary discriminants and their resultant are nonzero. Thus each double cover has two simple geometric branch points, and the two branch sets are disjoint. This verifies smooth reduction at both primes and the same separability in characteristic zero. Valuation at a zero of each form shows that the two square classes are independent geometrically. Riemann–Hurwitz for the degree-four cover gives $2g(C)-2=-8+4\cdot2=0$. The point counts come from multiplying the two square-root counts above each of the $p+1$ projective points. [Exact arithmetic verifier](../code/check_829.mjs)

Above $R$ the two roots are $\pm2\,339\,135\,379\,054$ and $\pm975\,162\,360\,450$. Their signs give four distinct rational points on $C$. Take one as the origin $A$. Good reduction injects prime-to-$p$ torsion into $C(\mathbb F_p)$. Reduction at 23 excludes 5-torsion and reduction at 5 excludes 23-torsion. Rational torsion therefore has order dividing $\gcd(6,16)=2$. In particular $C(\mathbb Q)$ contains a point of infinite order. [Silverman, *The Arithmetic of Elliptic Curves*, Ch. VII, Prop. 3.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf)

There is a second numerical witness. The following coprime coordinates specify a 182-digit positive integer $N=X^3+Y^3$.

$$
\begin{aligned}
X&=-9524666759060982104751204927373678696953828168744415327001550,\\
Y&=\phantom{-}9661198775685992533055619482447300449945852278565569909028921.
\end{aligned}
$$

The two residual quadratic formulas give four distinct positive integral pairs with coordinate gcd one. Here $v_7(N)=3$, and $N/343$ is square-free. The four displayed by the construction exhaust its positive representations. Of the $134\,217\,728$ divisors, $202\,700$ satisfy $N\le s^3\le4N$. Testing whether $(4N/s-s^2)/3$ is the square of an integer congruent to $s$ modulo two gives exactly four unordered pairs. The primes $67,73,97$ supply the rank-three certificate for this witness. [Exact verification of this witness](../code/check_829.mjs)

## Keeping every pair positive and coprime

For each rational parameter take $(X,Y)$ coprime with $Y>0$ near the seed, and scale $Z_1,Z_2$ accordingly. A rational square root of an integer is integral. Each residual coordinate parameter
$$
z=\frac{-3(Xs^2+Yt^2)\pm Z_i}{2F}
$$
is therefore integral locally outside the fixed primes dividing $2F$. At any such prime $p$, if both coordinates of an endpoint vanished modulo $p$, then $(X,Y)\equiv-z(s,-t)\pmod p$. Primitivity of $(X,Y)$ forces $z$ to be a unit. The cube equation now gives $0\equiv X^3+Y^3\equiv-z^3F\bmod p$, a contradiction.

It remains to impose local conditions at the primes dividing $2F_1F_2$. At the seed all four endpoint pairs are integral and have at least one unit coordinate at each prime. These are open conditions on $C(\mathbb Q_p)$. To see that the normalization causes no difficulty, use a chart on which a unit coordinate of $(X,Y)$ equals one. The normalized expressions are continuous there, and any primitive representative differs by a $p$-adic unit. We may further require that the seed's congruences at $7,19,61$ persist, as used below.

A small real interval about $A$ keeps the four pairs positive and distinct up to exchange, $R=(X,Y)$ of mixed sign, and $X^3+Y^3>0$. At each designated prime choose an open subgroup whose translate by $A$ lies in the prescribed neighborhood. These subgroups have finite index by compactness. A common multiple $T$ of a nontorsion rational point belongs to all of them and to the identity component over $\mathbb R$. The multiples $A+jT$ satisfy every finite condition. On the real component the group law is addition on a circle, and translation by $T$ is an irrational rotation. A positive proportion of the positive indices $j$ visit the real interval. They all give four integral primitive positive pairs and their primitive signed common point.

## Counting integers and cube-free parts

Let $\pi:C\to\mathbb P^1$ denote $[X:Y]$. Shrink the real interval so its closure avoids $X^3+Y^3=0$ and $Y=0$. For its hitting indices,
$$
\log N_j=3h(\pi(A+jT))+O(1),\qquad
h([X:Y])=\log\max(|X|,|Y|).
$$
Indeed $X^3+Y^3$ is bounded above and below by positive constants times $\max(|X|,|Y|)^3$ on that interval. The rational divisor $\pi^*(\infty)$ of degree four is linearly equivalent to $3(A)+(V)$ for a fixed $V\in C(\mathbb Q)$. Additivity and functoriality of heights, with canonical height normalized for $(A)$, give
$$
h(\pi(U))=3\widehat h(U)+\widehat h(U-V)+O(1).
$$
On a single cyclic subgroup this gives a quadratic polynomial in $j$ with positive leading coefficient $12\widehat h(T)$ up to bounded error. Consecutive polynomial values eventually differ by more than twice that error, giving $\gg\sqrt{\log B}$ distinct integers already on that subgroup. Three independent parameter directions on this pencil give the sharp order $(\log B)^{3/2}$ within the resulting rank-three subgroup. To see why, let $Z$ be the twelve geometric points over $(X/Y)^3+1=0$. At any prime power dividing two integer values, both parameters approach members of $Z$. Their difference approaches the difference of those members to the same local depth. Summing local heights bounds the logarithm of the common divisor by $O(1+\widehat h(U-U'))$, away from finitely many exceptional differences. A coefficient box of side $\eta R$ at distance $R$ has $\gg R^3$ admissible parameters with $\log N\asymp R^2$. With $\eta$ sufficiently small, two parameters in it cannot give the same integer. [Rank certificate and gcd proof](../notes/counting%20the%20four-pair%20parameters.md)

Regrouping the original pairs into the two chords $(P_1,-P_3)$ and $(P_4,-P_2)$ gives directions $(1153,-2617)$ and $(313,-769)$. Their common point is $(42662376973/1608,-40478042125/1608)$. The new parameter curve has six independent rational directions, certified by a seven-by-seven matrix of quadratic characters. Divide the residual endpoints by the fixed factor $1608$ and keep their integrality and primitivity in finite-prime neighborhoods of the seed. The same argument now gives $\gg R^6$ distinct integers and yields the bound $c(\log B)^3$. The mixed common point has denominator $1608$ on this pencil. [Second curve, exact points and local normalization](../notes/counting%20the%20four-pair%20parameters.md#regrouping-the-four-representations-gives-six-parameter-directions)

Fix a cube-free part $d$. On $u=X/Y$, the condition $N=dm^3$ gives a rational lift to $dw^3=u^3+1$, with $w=m/Y$. None of the three zeros of $u^3+1$ branches in $\pi$. Indeed, for $\zeta^3=1$,
$$
Q_{s,t}(-\zeta,1)=-3\zeta^2(s-t\zeta)^4\ne0.
$$
The cubic cover of either parameter curve is geometrically connected by the existence of a simple zero. It is totally ramified over the twelve points above these three values, and every pole has order divisible by three. Its genus is $1+12=13$. Faltings's theorem gives finitely many rational parameters at each fixed cube-free part. A quantitative count starts with a simple zero over $\mathbb Q(\sqrt{-3})$ whose double is rational. At each sufficiently large prime index, some prime of reduction detects that index and occurs to an exponent nonzero modulo three. Combining these primes over square-free indices with positive real parameters gives $\gg\sqrt{\log B}/(\log\log B)^{5/6}$ different cube-free parts in each pencil. An independent argument comparing values at $U$ and $U+V$ uses a genus-25 curve whenever their branch sets are disjoint. Descent on its Jacobian and the uniform Mordell theorem bound the number of pairs with the same cube-free part at that displacement. The ensuing count gives exponents $3/2$ and $3$ on $\log\log B\,\log\log\log B$ for the two parameter subgroups. The seed itself is square-free. [Faltings, Theorem 7](https://pazuki.perso.math.cnrs.fr/index_fichiers/Faltings83b.pdf) · [Quantitative cube-free-part proof](../notes/cube-free%20parts%20of%20the%20four-pair%20family.md)

## Why the four points generate rank three

The chord relation gives the upper bound three. For a direct lower bound keep $v_p(N)=1$ at $p=7,19,61$ and the endpoint residue ratios of the seed. These open conditions were allowed above. At any of these primes every rational point $[a:b:w]$ of $a^3+b^3=Nw^3$, taken in primitive local coordinates, has $a,b$ units. If both vanished modulo $p$, $w$ would be a unit and the valuations of the two sides would disagree. Thus $\rho_p=-a/b\bmod p$ lies in $\mu_3(\mathbb F_p)$.

This is a group homomorphism. The reduced cubic is the union of three lines $a+\rho b=0$. For a rational chord or tangent, if the reduced line is a component, all three of its rational intersections have that component's label, since no rational point specializes to the concurrence point. Otherwise its three intersections specialize one to each component. Indeed a noncomponent line through the concurrence point could contain no reduction of a rational point, and every other noncomponent line intersects the components in three distinct simple points. In both cases the three labels multiply to one. The origin has label one and exchanging $a,b$ inverts the label, proving the assertion.

With generators $2,7,13$ of the three groups $\mu_3$, the label exponents of $P_1,P_2,P_3$ at the seed, with primes indexing rows, have matrix
$$
\begin{pmatrix}1&2&2\\2&0&2\\0&1&0\end{pmatrix}
\quad\text{of determinant }2\bmod3.
$$
The imposed neighborhoods preserve this matrix, including the chosen order of the two roots of each residual quadratic. There is no rational 3-torsion. A point killed by three is a flex of the smooth plane cubic, whose Hessian gives $abw=0$. The only rational flex at infinity is $O$, and a rational affine flex would require $N$ to be a cube, excluded by $v_7(N)=1$. The subgroup generated by the first three points maps onto $\mathbb F_3^3$ and has no 3-torsion, so its rank is at least three. This finishes the proof.

For the original two directions one can also determine the rank over the **function field** $\mathbb Q(C)$. A section of $a^3+b^3=u^3+1$ induces a map from the genus-thirteen cover to the fixed Fermat elliptic curve. Reduction modulo $31$ bounds the number of independent such maps by three. The computation uses six matrices of size at most three; the three sections independent at the seed attain this bound. In any selected fiber, a fifth **positive primitive** representation would force the rational rank of the fiber to be at least four, by the projective cap bound for the modular cube-root characters. [Function-field rank calculation](../notes/secants.md#the-generic-mordellweil-rank-is-exactly-three) · [Projective cap proof](../notes/crt-lifts.md)

## Prime factors when the common point is primitive

There is an exact arithmetic constraint on any rational line with three primitive integer points $(a_i,b_i)$ on $x^3+y^3=N>0$. Write its direction in lowest terms as $(s,-t)$, and suppose $F=s^3-t^3\ne0$. Then $|F|$ is a **unitary divisor** of $N$, meaning $|F|\mid N$ and $\gcd(|F|,N/|F|)=1$. Every prime of $N/|F|$ is $1\bmod3$.

For any cube root of unity $\rho$ one has the exact identity

$$
\prod_{i=1}^3(a_i+\rho b_i)=N\frac{(s-\rho t)^3}{F}.
$$

Indeed write the line as $(X+sz,Y-tz)$ and factor its cubic intersection polynomial as $F\prod_i(z-z_i)$. At $z=-(X+\rho Y)/(s-\rho t)$ the sum of the two cubes vanishes. Evaluating the polynomial there gives the identity.

Fix $p\ne3$, put $k=v_p(N)$ and $e=v_p(F)$, and work in the unramified extension of $\mathbb Q_p$ containing the cube roots of unity. If $k>0$, both coordinates of each primitive pair are units. Among its three factors $a_i+\rho b_i$ exactly one has valuation $k$ and the other two are units. For $k=0$ all three are units. When $e>0$ choose a $\rho$ for which $s-\rho t$ is a unit. The displayed product has valuation $k-e$, a nonnegative multiple of $k$ if $k>0$, and zero if $k=0$. It follows that $k=e$. If $k>0$ and $e=0$, the product has valuation $k$ for **each** $\rho$, so each of the three residue classes $-a_i/b_i$ occurs exactly once. Since these ratios belong to $\mathbb F_p$, this requires $p\equiv1\bmod3$.

At $p=3$ normalize $v_3(3)=1$ in $\mathbb Q_3(\zeta)$ for a primitive cube root $\zeta$. When $k>0$, $3\mid a_i+b_i$ and each $v_3(a_i+\zeta b_i)=1/2$. When $e>0$, $3\mid s-t$ and $v_3(s-\zeta t)=1/2$. Comparing valuations in the product with $\rho=\zeta$ gives $k=e$ if both are positive. If exactly one is positive, the identity would require that positive integer to equal $3/2$. This proves the constraint at every prime.

For the original directions, $|F_1|=73\cdot109\cdot409\cdot547$ and $|F_2|=139\cdot409\cdot661$. Consequently every integer in the family with the primitive mixed common point is divisible **exactly once** by each of $73,109,139,409,547,661$, and every other prime divisor is $1\bmod3$. There is also an exact formula for the denominator when the third point is rational and the other two remain primitive integral points. [General chord-denominator formula](../notes/crt-lifts.md#the-exact-chord-denominator-from-the-modular-roots)

The [research report](Counting%20sums%20of%20two%20cubes.md) treats upper bounds for Erdős problem 829 and documents the repository audit. The [exact verifier](../code/check_829.mjs) checks the numerical witnesses, both smooth reductions and point counts, and the rank-detecting matrices.

# Parity, additive energy and primitive sums of two cubes

Let \(A\) contain one orientation from each of any \(M\ge1\) distinct unordered coprime positive representations of \(N=dq^3>2\), viewed as points on \(F_d:x^3+y^3=d\). Let \(\Gamma\) be the group they generate and let \(C\) be their image in the binary vector space \(\Gamma/2\Gamma\). Reorienting a pair negates its point and preserves its image in \(C\).

For \(S=A\cup(-A)\) we obtain \(M^2+M+1\le |S+S|\le 2M^2+1\). Given two different unordered pairs, at least one of their signed elliptic sums uniquely determines its two endpoints among **all** positive primitive points at \(N\). [Proof by the product coordinates of a chord](#a-signed-sum-that-uniquely-determines-the-two-pairs)

**Theorem.** Every affine three-dimensional space contains at most six points of \(C\). If \(E(A)\) is the number of ordered quadruples in \(A^4\) satisfying \(P_1+P_2=P_3+P_4\) in the elliptic group, then

\[
   E(A)\le E(C)\le 7^{1/3} M^{8/3},\qquad
   |A+A|,\ |A-A|\ \ge\ 7^{-1/3}M^{4/3}.                         \tag{1}
\]

For the elliptic points themselves \(E(A)\le3^{1/3}M^{8/3}\), so \(J=M^3/E(A)\) gives \(M\le3J^3\). For the binary signatures \(J_2=|C+C|/M\) gives \(M\le7J_2^3\). A fixed logarithmic power for either ratio would prove a fixed logarithmic power for the primitive count. Bounding either ratio on unrestricted inputs remains open. [Elliptic parallelogram proof](Four%20primitive%20points%20and%20their%20signed%20halves.md#a-positive-parallelogram-determines-its-translate)

## Why seven vertices are impossible

The arithmetic input is the exact height formula on the isogenous curve \(Y^2-dY=X^3\), together with reduction at two. It proves that every rationally independent set of at most four represented points stays independent modulo two in \(G_q\), hence also in its subgroup \(\Gamma\). Conversely, binary independence always implies rational independence because an integral relation with relatively prime coefficients has an odd coefficient. There are no zero signatures, repetitions, or dependent triples in \(C\). For the last assertion, any rank-two subcollection of pairs has size at most two, and independent triples stay independent modulo two. The same proof bounds every rank-four subcollection by six, through the nonrepresentability of the dual Fano matroid in characteristic zero. [Exact height interval, reduction at two and rank-four theorem](Four%20primitive%20points%20and%20their%20signed%20halves.md) · [Rank-two bound](primitive%20pairs%20and%20the%20height%20regulator.md)

Suppose an affine three-dimensional binary space contained seven signatures. If it contains zero it is a linear space of order eight. Seven elements cannot avoid zero and all triples \(x,y,x+y\). Otherwise, by choosing coordinates in that affine space, take the seven signatures to be \(a,a+u,a+v,a+w,a+u+v,a+u+w,a+v+w\). The first four are linearly independent since \(a\notin\langle u,v,w\rangle\). For each of the other three, its signature and three of the first four form a dependent binary quadruple. Therefore its elliptic point lies in the rational span of those three points. All seven represented points have rational rank four, contradicting the bound of six. This argument applies inside a fiber of arbitrarily large rank.

## Counting cubes gives an energy exponent

For a finite binary set \(C\), let \(Q_k(C)\) count ordered tuples \((x,h_1,\ldots,h_k)\) for which \(x+\sum_{i\in I}h_i\in C\) for every subset \(I\). Thus \(Q_2(C)=E(C)\), its additive energy in the binary group. Since \(C\) contains no affine three-space, each cube counted by \(Q_3\) has a nonzero linear dependence among its three directions. There are seven possible nonzero coefficient vectors. For each, a change of basis on the cube makes the dependence \(h_3=0\), leaving exactly \(E(C)\) choices. Hence \(Q_3(C)\le7E(C)\). In fact the exact identity is
\[
                       Q_3(C)=7E(C)-14M^2+8M.
\]
To see this, count cubes of direction rank zero, one and two. Per occupied affine flat of the indicated rank, the numbers of ordered two-cubes are respectively \(1,6,24\), and of ordered three-cubes are \(1,14,168\). The number of occupied lines is \(\binom M2\).

The unnormalized cube inequality \(Q_3(C)\ge E(C)^4/M^8\) now gives (1). Elliptic equalities project to binary equalities and \(|C|=M\). The sumset and difference-set bounds follow by Cauchy–Schwarz from \(E(A)\), or directly by reducing to \(C+C\). For comparison, the earlier proof through ternary caps and the Balog–Szemerédi–Gowers theorem gave an absolute power saving with a smaller exponent. [Kerr, Shkredov, Shparlinski and Zaharescu, Lemma 6.2](https://arxiv.org/pdf/2103.09405#page=31) · [Ternary energy argument](crt-lifts.md#an-absolute-power-saving-for-primitive-additive-energy)

For one orientation per unordered pair the exact elliptic cube count is \(Q_3(A)=3E(A)-3M^2+M\). A cube with three nonzero directions would put a parallelogram and its negative inside \(A\). Substituting this count into the same inequality proves the factor \(3^{1/3}\) above. [Fixed directions and the count of elliptic cubes](Four%20primitive%20points%20and%20their%20signed%20halves.md#a-positive-parallelogram-determines-its-translate)

For a collection of \(M\) unordered positive representations of one \(dm^3\), choose one orientation per pair and let \(t\) count its distinct reduced denominators. The triangle inequality for the fourth norm of the character sum, applied to its \(t\) denominator classes, gives \(E(A)^{1/4}\le3^{1/12}\sum_q |A_q|^{2/3}\le3^{1/12} t^{1/3}M^{2/3}\). Thus \(M\le3t^4J^3\) for \(J=M^3/E(A)\). Rank-zero torsion cases \(d=1,2\) have at most one unordered positive pair and obey the same inequality. [Transfer between denominator classes](crt-lifts.md#an-absolute-power-saving-for-primitive-additive-energy)

## How many signatures can lie in a small binary subspace?

For any binary linear subspace \(W\) of dimension \(s=1,\ldots,7\), even if the ambient rank is larger, the following upper bounds hold.

| \(s\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(|C\cap W|\), at most | 1 | 2 | 4 | 6 | 10 | 18 | 34 |

Sum-freeness gives the first three bounds by disjoint translation. In dimension four, a nonempty sum-free spanning subset either lies in an affine hyperplane or contains an odd circuit. Indeed, if all circuits have even size, assigning the value one to every selected vector defines a linear functional. An odd circuit must have size five, equivalent to \(e_1,e_2,e_3,e_4,e_1+e_2+e_3+e_4\). Each of the ten remaining nonzero vectors is the sum of two of those five, so none can be added. In the affine-hyperplane case the seven-vertex exclusion gives at most six. A set of smaller span already satisfies the preceding bounds.

For higher dimensions count the linear hyperplanes in \(W\). If a chosen \(m\)-element subset of \(C\cap W\) has \(i\) points in a given hyperplane, then over all \(2^s-1\) hyperplanes,
\[
 \sum 1=2^s-1,\quad
 \sum i=(2^{s-1}-1)m,\quad
 \sum(i)_2=(2^{s-2}-1)(m)_2,\quad
 \sum(i)_3=(2^{s-3}-1)(m)_3.
\]
Here \((x)_j=x(x-1)\cdots(x-j+1)\). All ordered pairs and triples of distinct selected vectors are linearly independent, which proves each identity by counting the hyperplanes that contain them.

* For \(s=5\), suppose \(m=11\). Each hyperplane contains \(i\le6\). If \(i=0\), the eleven signatures occupy eleven vertices of an affine four-space. Its five omitted points have four in an affine hyperplane, so the opposite half contains at least seven selected points, impossible. If \(i>0\), translation by any selected point in the hyperplane pairs the sixteen points outside it. Sum-freeness gives \(m-i\le8\). Hence \(3\le i\le6\) for all hyperplanes. The polynomial \((i-3)(i-5)(i-6)\) is nonnegative on those four integers, yet its sum by the displayed identities is \(-40\).
* For \(s=6\), suppose \(m=19\). Then \(i\le10\) everywhere. The polynomial \((i-6)^2(i-10)\) is nonpositive, yet its sum is \(63\).
* For \(s=7\), suppose \(m=35\). Then \(i\le18\) everywhere. The polynomial \((i-12)(i-13)(i-18)\) is nonpositive at every integer in this range, yet its sum is \(454\).

Taking subsets of the stated sizes rules out all larger counts. In dimension five, ten is attained by an abstract binary configuration. Take the ten columns \((1,v_i+v_j)\), \(1\le i<j\le5\), where \(v_1,\ldots,v_4\) are the standard basis of \(\mathbb F_2^4\) and \(v_5=0\). Their first coordinate makes them sum-free. Any linear hyperplane meeting them cuts the five indices into parts of sizes \(r,5-r\) for \(1\le r\le4\). It contains either \(r(5-r)\) or \(10-r(5-r)\) of the columns, both at most six. The remaining hyperplane, defined by a zero first coordinate, contains none. Whether ten unordered primitive pairs can occur in rank five remains open.

The density calculation over cube-free \(d\) can use the table in place of \(2^{s-1}\) for \(4\le s\le7\). With \(B(d)=\sup_{q\ge1}P_d(q)\) the new limsup upper bounds on its mean and second moment are \(0.926405\) and \(1.558897\). The lower relative densities for \(B(d)\le6\) and \(B(d)\le10\) are at least \(0.99999032\) and \(0.99999996\), respectively. These follow by summing the published modified Selmer-rank frequencies through ranks four and five. The earlier \(2.48\)-moment bound justifies summing the full distribution against the improved rank majorant. [Frequency formula, tail control and original moment calculation](secants.md#how-often-can-a-cube-free-part-have-two-primitive-pairs-at-any-denominator) · [Koymans and Smith, Theorem 1.5](https://arxiv.org/html/2405.09311v1#S1)

There is also a bound on the index of five actual independent points \(P_1,\ldots,P_5\). Let \(\Lambda_0\) be their integer span and let \(\Lambda\) be its saturation in \(G_q\). For every \(N\), \([\Lambda:\Lambda_0]\le2\). Every odd prime is excluded by the five-point theorem. The elements of order dividing two in the quotient correspond to binary half-sums of the five basis vectors. Four-point saturation forces any nonzero such sum to use all five. The quotient is therefore cyclic of two-power order. If it contained an element of order four, multiplying a representative by four would give coefficients all odd, since its double represents the unique element of order two. Subtracting integral multiples of the five points gives \(4R=\sum_i\epsilon_iP_i\) with all signs of magnitude one. Watson's identity, with denominator four and coefficient sum five, forces \(3L\le5D\). In this application \(L\ge(\log9)/3-(\log3)/4\) and \(D=\log(27/16)/12\), which contradicts that inequality. [Watson identity and five-point theorem](Four%20primitive%20points%20and%20their%20signed%20halves.md#larger-supports-and-the-rank-four-count)

In fact \(\Lambda=\Lambda_0\) whenever \(N\) is even or \(N\equiv\pm2\bmod9\). For even \(N\), the order-two quotient at the prime two in the four-point proof takes every represented point to the same nonzero element. Hence a sum of five represented points cannot be a double. For \(N\equiv\pm2\bmod9\), all five images \(Q_i=\phi(P_i)\) have singular reduction at three and \(2Q_i\) lies in the formal subgroup \(E_1(\mathbb Q_3)\). Multiplication by two is an automorphism of that subgroup. Each \(Q_i\) therefore differs from a nonzero point of order two by an element of \(E_1\). There is only one such point of order two over \(\mathbb Q_3\), since its \(X\)-coordinate solves \(X^3=-d^2/4\) and \(\mathbb Q_3\) contains no primitive cube root of unity. All five points lie in the same singular coset. Their sum stays in that coset, while the double of every rational image under \(\phi\) has nonsingular reduction at three. The full-support half-sum is again impossible. [Local height and reduction at three](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

## A signed sum that uniquely determines the two pairs

Let \(S=A\cup(-A)\), let \(H=\widehat h_{E'_d}\circ\phi\) for the degree-three isogeny to \(Y^2-dY=X^3\), and put \(L=(\log N)/3-\delta_0(\log3)/4\), with \(\delta_0=1\) for \(N\equiv\pm2\bmod9\) and zero otherwise. Every represented point has \(H(P)\ge L>0\). We prove that every \(T\in S+S\) with \(H(T)\ge2L\) has exactly one unordered decomposition into positive primitive points at \(N\), including when that decomposition is a tangent. Uniqueness holds even if the original \(M\) pairs formed a proper subset of the fiber. [Exact lower height bound](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval)

Scale to \(F_N:x^3+y^3=N\), so represented points are integral. The third point on a secant of sum \(T\) is \(-T=(u/D,v/D)\), with \(D>0\) and \(\gcd(u,v)=1\). Indeed \(T\) belongs to \(G_q\), so its denominator on \(F_d\) is \(qD\); scaling leaves both coprime numerators intact. Write \(X=\max(|u|,|v|)\). Since \(H(T)=3\widehat h_{F_d}(T)\), the slope-height comparison gives
\[
 H(T)\le\log X+\tfrac13\log3,\qquad
 X\ge N^{2/3}/3^{\,1/3+\delta_0/2}.
\]
The upper comparison also follows directly by iterating the slope doubling formula of degree four, whose unreduced outputs have absolute values at most \(3X^4\). [Slope height proof, equation (2)](primitive%20pairs%20and%20the%20height%20regulator.md)

For each decomposition \(\{(a,b),(c,e)\}\), its product vector lies on one integer line:
\[
                   u(ac)+v(be)=ND,\qquad 0<ac,be<N^{2/3}.
\]
For a secant this follows by polarizing \(x^3+y^3-Nz^3\) at its three collinear intersections. The restriction to the line is a binary cubic with those three roots, whose associated trilinear form vanishes on the three root vectors. The tangent case also follows directly from the tangent equation \(a^2x+b^2y=N\). Each vector determines its unordered pair, since \(a^3,c^3\) have product \((ac)^3\) and sum \(\bigl(N^2+(ac)^3-(be)^3\bigr)/N\). Positivity recovers the other coordinate from the first. Any two product vectors differ by an integer multiple of \((v,-u)\). [Vieta proof of the chord identity](secants.md#when-can-an-elliptic-sum-have-two-different-primitive-chords)

For a *fixed* \(T\), both product coordinates have fixed parity. At even \(N\) each primitive summand is odd. At odd \(N\) one has \(q,d\) odd and good reduction of \(E'_d\) at two. The image of \((a,b)\) modulo two is \((0,a\bmod2)\), so its two possible nonidentity reductions distinguish the two possible coordinate parities. The group has order three. The three unordered pairs of nonidentity elements, allowing a repeated element, have three different group sums. Hence \(T\bmod2\) determines the unordered pair of input parities, and consequently \(ac\) and \(be\bmod2\). In the case \(\delta_0=1\), all input coordinates are also congruent to the same nonzero residue modulo three because their two cubes sum to the fixed residue \(2\) or \(7\bmod9\). Then \(ac\equiv be\equiv1\bmod3\) for every decomposition.

Thus the integer step multiplier is divisible by two in every case, and by six when \(\delta_0=1\), since \(\gcd(u,v)=1\). Two different vectors would have to differ in some coordinate by at least \(2X\) when \(\delta_0=0\), or \(6X\) when \(\delta_0=1\). Both exceed \(N^{2/3}\), as \(2>3^{1/3}\) and \(6>3^{5/6}\). This contradicts the open coordinate intervals above and proves uniqueness.

For different unsigned pairs \(P,Q\), the parallelogram identity gives \(H(P+Q)+H(P-Q)=2H(P)+2H(Q)\ge4L\). Choose a sum of height at least \(2L\), and also count its negative. Its unique endpoints recover the original two unsigned pairs. The \(2M\) doubles of the signed inputs are also unique, since \(H(2P)\ge4L\). The origin is one more sum. Conversely the \(2M\) signed points have \(\binom{2M+1}{2}\) unordered sums with repetitions, of which the \(M\) inverse-pair sums all give the origin. This proves
\[
                  M^2+M+1\ \le\ |S+S|\ \le\ 2M^2+1.
\]
In particular, for \(M\ge1\) the ratio \(|S+S|/|S|\) lies between \((M^2+M+1)/(2M)\) and \((2M^2+1)/(2M)\). A polylogarithmic upper bound on this ratio is equivalent, with the same exponent, to the open primitive estimate.

For **every** individual choice of orientations \(A\), both \(|A+A|\) and \(|A-A|\) are \(\gg M^{3/2}\). Indeed \(|S+S|\le 2|A+A|+|A-A|\). If \(|A+A|=K M\), the sum-difference inequality gives \(|A-A|\le K^2 M\). If \(|A-A|=K M\), apply Plünnecke with the second set \(-A\) to obtain \(|A+A|\le K^2 M\). In either case the quadratic lower bound gives \(K\gg\sqrt M\). There is also a choice of orientations giving \(|A+A|\ge M+\tfrac12\binom M2\): choose each sign independently, so that every unordered pair has probability at least one half of producing a unique sum. All \(M\) doubles are unique for every choice. [Petridis, Theorems 1.1 and 1.2](https://arxiv.org/pdf/1101.3507#page=1)

As a check on realized inputs, exact PARI group addition at \(1729,\ 149389,\ 1801049058342701083,\ 2724248230569896697541\) gives \(9,9,33,27\) signed sums from the specified \(2,2,4,4\) unordered pairs. In the last example several sums have multiple unordered decompositions. Computation with 60-digit canonical heights placed each of those sums strictly below \(2L\). A separate integer verifier checks numerator spacing, unique decompositions, and the sumset bounds on seven specified inputs and on all 79 integers through \(10^8\) that have at least two unordered primitive pairs. The examples include reduced denominators divisible by two and three. [Integer verifier](../code/check_829_primitive_heights.mjs) · [Coordinates of the first three examples](secants.md#when-can-an-elliptic-sum-have-two-different-primitive-chords) · [Four-pair coordinates at the last example](Frey%20curves%20on%20one%20cubic%20twist.md#a-five-curve-example-and-a-finite-audit)

The direct extension to three-term multisets fails on that last example. There are four distinct unordered primitive pairs with orientations satisfying \(P+Q=R+V=T_0\ne O\). Both \(T_0+P\) and \(T_0+Q\) have two different three-term decompositions, by adjoining the same summand to the original two. Their average height is \(2H(T_0)+(H(P)+H(Q))/2\ge3L\). Thus even a triple sum of height at least \(3L\) can have more than one decomposition. This example explains why the two-term uniqueness argument does not iterate directly. [Positive primitive parallelogram and exact relation](secants.md#infinitely-many-genuine-parallelograms-with-four-positive-coprime-pairs)

## Exactly which sums agree after reduction modulo two

Put \(S=A\cup(-A)\), with \(C\) the \(M\) signatures in \(\Gamma/2\Gamma\). For \(h\ne0\) in \(C+C\), let \(e_h\) count the unordered pairs of distinct signatures with sum \(h\). Two different pairs in this class have four distinct endpoints, since one common endpoint would determine the other. Write \([T]=\{T,-T\}\). For any such endpoint pair \(i,j\) the two possibilities
\[
                 [P_i+P_j],\qquad [P_i-P_j]
\]
are nonzero and distinct, since the group is torsion-free. At least one of the two determines the pair uniquely by the height and chord calculation above. On the other hand, any two endpoint pairs over the same \(h\) have a signed elliptic sum in common. Indeed the four signatures add to zero, and [four-point saturation](Four%20primitive%20points%20and%20their%20signed%20halves.md) lifts this dependence to an integral relation with each coefficient equal to \(1\) or \(-1\). To see the last assertion, the four points have rank three and each triple is an integral basis of their common saturated span. The four signed maximal minors are therefore all units.

If \(e_h\ge2\), fix one endpoint pair and discard its unique sum. Every other pair must contain its remaining sum, and its own second sum determines it uniquely. Thus all \(e_h\) endpoint pairs share **one** signed sum up to negation, and each has one further private sum. For \(e_h=1\) there are again \(e_h+1\) classes. Since the zero signature contains just the origin and the \(2M\) doubles, it follows that
\[
 \boxed{\ |S+S|=M^2+M-1+2|C+C|,\qquad
          E(S)=6M^2-2M+2E(C).\ }
\]
Here \(E(X)\) counts ordered quadruples in \(X^4\) with equal pair sums in its group. For the first identity use \(\sum_{h\ne0}e_h=\binom M2\). For the second, the origin has \(2M\) ordered decompositions and each double has one. Above \(h\ne0\), the common sum has \(2e_h\) ordered decompositions for each sign, and the \(e_h\) private sums each have two for each sign. Squaring the counts and using \(E(C)=M^2+4\sum_{h\ne0}e_h^2\) gives the stated result. In particular the lower bound in (1) yields \(|S+S|\ge M^2+M-1+2\cdot7^{-1/3}M^{4/3}\).

The same count determines the effect of choosing one orientation per pair. The number of four-element subsets of \(C\) summing to zero is \(F=(E(C)-3M^2+2M)/24\). Each has a unique elliptic sign relation up to simultaneous reversal, again by rank three. If \(F_2\) of these relations have two plus and two minus signs for the chosen orientations, then \(E(A)=2M^2-M+8F_2\). A three-element relation \(P+Q=2R\) with \(P\ne Q\) is excluded by the distinct signatures. Independent random orientations give \(\mathbb E F_2=3F/8\). For odd \(N\), orient all points to have the same nonidentity image in \(E'_d(\mathbb F_2)\), a group of order three. The sum of the four signs in a relation must be divisible by three, and the only allowable value is zero. Thus \(F_2=F\) for this choice and
\[
                         E(A)=M^2-\tfrac13 M+\tfrac13 E(C).
\]

Every choice of orientations also satisfies \(|A+A|\ge M/2+M^2/(2(s+1))\), where \(s=\operatorname{rank}\Gamma\). Join two points when \(H(P_i+P_j)<2L\). Every edge has strictly negative height inner product because \(H(P_i),H(P_j)\ge L\). A clique has size at most \(s+1\). Otherwise an affine dependence in \(\mathbb R^s\) gives two positive weighted sums on disjoint vertex sets equal to one vector. Their inner product would be strictly negative although it is that vector's squared length. Turán's theorem therefore gives at least \(M^2/(2(s+1))-M/2\) nonedges. Each gives a different elliptic sum by the height threshold. The \(M\) doubles give \(M\) more.

## How often can one elliptic sum repeat?

Let \(S\) include both orientations of the \(M\) selected pairs. Use the isogenous height \(H(P)=\widehat h_{E'_d}(\phi P)\) and write \(L=(\log N)/3-\delta_0(\log3)/4\), \(D=\log(27/16)/12\), with \(\delta_0=1\) for \(N\equiv\pm2\bmod9\) and zero otherwise. For \(T\in S+S\) define
\[
  k_T=\#\{P\in S:T-P\in S\}.
\]
For every such \(T\), with an absolute error,
\[
 \log k_T\le L-\frac{H(T)}2+\frac{L}{k_T}+O(1).                  \tag{2}
\]
Consequently every \(T\) with \(H(T)\ge2L\) has \(k_T\le(1+o(1))\log N/(3\log\log N)\), uniformly as \(N\to\infty\). Each pair of distinct unordered representations has at least one of its two signed sums in this range. In particular,
\[
 |S+S|\ \gg\ M^2\,\frac{\log\log(9N)}{\log(2N)}.                \tag{3}
\]
The lattice-line proof above gives the stronger quadratic estimate. The following argument also controls decompositions below the uniqueness threshold and applies to complete rectangular arrays of sums.

Here is the denominator estimate behind (2). For any \(k\) distinct \(Z_1,\ldots,Z_k\in G_q\), let \(w_{ij}\) be the reduced denominator of \(Z_i-Z_j\) for \(i\ne j\). Then
\[
 \frac1{k^2}\sum_{i\ne j}\log(w_{ij}/q)\ \ge\ \log k-O(1).       \tag{4}
\]
At every rational prime \(p\ne3\) there is a group homomorphism on the points in question into a group of order at most \(p+1+2\sqrt p\), such that two equal residues force \(p\mid w_{ij}/q\). On \(E'_d\), if \(p\mid q\), use the formal group at depth \(v_p(q)\) modulo the next depth, of order \(p\). At \(p\mid d,\ p\nmid q\), all rational images have nonsingular reduction and the smooth group of the cuspidal cubic has order \(p\). In all other cases use good reduction and Hasse's theorem. The reduced square-root denominator of \(X(\phi R)\) equals the Fermat denominator of \(R\). This includes primes dividing \(N\), so their full contribution is available in (4). For the class sizes at \(p\), Cauchy–Schwarz bounds the fraction of ordered unequal pairs of indices with equal residues, divided by \(k^2\), below by \(1/(p+1+2\sqrt p)-1/k\). Sum over \(p\le k,\ p\ne3\), with weight \(\log p\). The estimates \(\sum_{p\le k}(\log p)/p=\log k+O(1)\), \(\sum_{p\le k}\log p=O(k)\), and \(\sum_p(\log p)p^{-3/2}<\infty\) give (4). [Denominators on the isogenous curve](Four%20primitive%20points%20and%20their%20signed%20halves.md#an-exact-height-interval) · [Hasse's theorem, Silverman, V.1.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf) · [Mertens' prime-sum estimate](https://doi.org/10.1515/crll.1874.78.46)

Apply (4) to the \(k=k_T\) endpoints \(P\) whose partner \(T-P\) also belongs to \(S\). Their centroid in the real height space is \(T/2\). The Euclidean variance identity gives the exact equality
\[
 \frac1k\sum_i H(P_i)=\frac{H(T)}4+
                       \frac1{2k^2}\sum_{i,j}H(P_i-P_j).
\]
Each input has \(H(P_i)\le L+D\). Every nonzero difference has \(H(P_i-P_j)\ge L+\log(w_{ij}/q)\), by the exact height interval. Substitution proves (2). If \(H(T)\ge2L\), it gives \(k(\log k-O(1))\le L\), proving the asserted asymptotic by monotonicity. For \(P,Q\) from distinct unordered pairs, \(H(P+Q)+H(P-Q)=2H(P)+2H(Q)\ge4L\). Choose a sum of height at least \(2L\) from each of the \(\binom M2\) unsigned pairs. Negation is an allowed orientation and each chosen sum has at most \(k_T\) decompositions. This proves (3), including small \(M,N\) by an absolute adjustment.

The argument also treats complete grids of primitive elliptic sums. Suppose \(X_i+Y_j\) is represented with denominator exactly \(q\) for all \(1\le i\le a,\ 1\le j\le b\), where the \(X_i\) are distinct, as are the \(Y_j\). Rational differences and one rational entry suffice, since translating the two lists by opposite amounts then puts both in \(G_q\). With \(\mu=2/(a^{-1}+b^{-1})\),
\[
                         2\mu\log\mu\ \le\ L+O(\mu).                \tag{5}
\]
To prove this, use the same reductions as in (4). For each prime, the residue sets of the \(X_i\) and \(-Y_j\) are disjoint because no represented grid entry lands in the kernel. If the two sets have sizes \(u,v\), then \(1/u+1/v\ge4/(u+v)\ge4/(p+1+2\sqrt p)\). In the variance formula for the whole grid, the average of \(H(X_i+Y_j)\) is the sum of the nonnegative squared norm of its centroid and one half of each of the two mean squared distances within the respective lists. The constant \(L\) in the two mean distances contributes \(L(1-1/\mu)\). The logarithmic denominators contribute at least \(\sum_{p\le\mu,p\ne3}(2/(p+1+2\sqrt p)-1/\mu)\log p\ge2\log\mu-O(1)\). Comparison with \(L+D\) proves (5).

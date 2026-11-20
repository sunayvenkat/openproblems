# Fixed multiplicities in Erdős problem 931

**Theorem.** Fix integers \(k\ge\ell\ge3\), positive integer vectors \(A=(A_1,\ldots,A_k)\), \(B=(B_1,\ldots,B_\ell)\), and \(c\in\mathbb Q_{>0}\). There are only finitely many pairs of integers \(x\ge0,\ y\ge x+k\) satisfying
\[
 \prod_{i=1}^{k}(x+i)^{A_i}
   =c\prod_{j=1}^{\ell}(y+j)^{B_j}. \tag{1}
\]

The catalog asks for finiteness assuming only that the two blocks have the same prime divisors. Equation (1) requires a fixed equality of multiplicities after assigning weights to the terms. The last section gives a criterion for such weights to exist on a proposed algebraic family. [Conjectures.io statement](https://conjectures.io/problems/erdos931-erdos-931) · [Erdős Problems AI status](https://erdosproblems.ai/wiki/problems/diophantine_problems/E0931)

### A polynomial with several fibres on one arithmetic progression

**Lemma.** Let \(P\) be a nonconstant complex polynomial. If the full inverse image of a finite set \(T\) of at least two values is an arithmetic progression, then \(\deg P\le2\). Inverse images here consist of distinct points.

An affine change of input makes the progression a block of consecutive integers. At any \(t\in T\), the monic polynomial obtained by dividing \(P-t\) by its leading coefficient has only real roots. Making this affine change also in the output gives a real polynomial whose target values are all real.

Put \(d=\deg P\). Rolle's theorem and the multiplicities of the roots of one real-rooted fibre account for all \(d-1\) derivative roots. Between consecutive distinct roots there is exactly one derivative root, of multiplicity one. A multiple derivative root must therefore be a root of that fibre. Applying this to two disjoint fibres shows that every critical point is simple. The resulting \(d\) monotone branches each attain each marked value. Indeed, a root at a critical endpoint counts on both adjacent branches, and the \(d\) roots counted with multiplicity must occupy all \(d\) branches.

Choose adjacent targets \(a<b\) in sorted order. On each branch their preimages are adjacent grid points \(i_j,i_j+1\). An intervening integer would have image strictly between \(a\) and \(b\). The lower sites \(i_1<\cdots<i_d\) are strictly increasing, and the orientation alternates over the branches. For odd \(d\ge3\), the first power sums of these two fibres thus differ by an alternating sum of \(d\) ones, which is nonzero. For even \(d\ge4\), their second power sums differ, up to sign, by
\[
 (2i_2+1)-(2i_1+1)+\cdots+(2i_d+1)-(2i_{d-1}+1)>0.
\]
Newton's identities give equal power sums of all orders below \(d\), because the two monic fibre polynomials differ only by a constant. This proves the lemma.

### Which Chebyshev fibres are progressions?

Write \(T_n(\cos\theta)=\cos(n\theta)\). Suppose the complete real-rooted fibre \(T_n^{-1}(w)\) is a progression of at least three distinct points. Then \(n\ge3\), \(w\) is real, and \(|w|\le1\), since a real level outside that interval has at most two real preimages.

For \(-1<w<1\) all \(n\) roots are simple and their mean is zero. For \(n\ge5\) their second and fourth moments are \(1/2\) and \(3/8\). For instance, write \(w=\cos\theta\) and list the roots as \(\cos((\theta+2\pi j)/n)\), \(0\le j<n\). Averaging the double- and quadruple-angle formulas gives those moments. The ratio of the fourth moment to the square of the second for a centered progression of \(n\) points is \(3(3n^2-7)/(5(n^2-1))\), by summing second and fourth powers. Equality with \(3/2\) would give \(n^2=9\). For \(n=3\) the middle point is zero, so \(w=0\). For \(n=4\) the roots have the form \(-3h,-h,h,3h\). Their mean square gives \(h^2=1/10\), hence \(w=T_4(h)=7/25\).

For \(w=\pm1\), the distinct roots in decreasing order are cosines of angles in \([0,\pi]\) with common difference \(2\pi/n\). Three consecutive such cosines have zero second difference only when the middle cosine is zero. Thus a progression of at least three points has exactly three, including zero. Since \(T_n(0)=0\) for odd \(n\), the critical level requires even \(n\). This parity statement suffices below.

### Proof of the theorem

If \(d\) is the greatest common divisor of all the entries of \(A,B\), any solution makes \(c\) a \(d\)-th power in \(\mathbb Q_{>0}\). Taking positive \(d\)-th roots reduces to the case \(d=1\). Write \(F(X)=\prod(X+i)^{A_i}\) and \(G(Y)=c\prod(Y+j)^{B_j}\) after this reduction. An infinite set of solutions contains a sequence on which both coordinates tend to infinity, since each fixed value of either coordinate gives finitely many solutions of (1).

By the Bilu–Tichy theorem over \(\mathbb Q\), an infinite sequence of integral solutions entails a decomposition \(F=\phi\circ U,\ G=\phi\circ W\). Here \(U=U_0\circ L_1,\ W=W_0\circ L_2\) for invertible rational affine maps \(L_i\), and \((U_0,W_0)\), up to order, is one of their five standard pairs. All these polynomials have rational coefficients. [Bilu and Tichy, Theorem 1.1 and the table of standard pairs](https://matwbn.icm.edu.pl/ksiazki/aa/aa95/aa9534.pdf)

**At least two distinct zeros of \(\phi\).** The inverse images of its full zero set under \(U,W\) are exactly \(\{-k,\ldots,-1\}\) and \(\{-\ell,\ldots,-1\}\), respectively. The progression lemma gives \(\deg U,\deg W\le2\). At an integer solution the rational numbers \(u=U(x),w=W(y)\) have a fixed common denominator bound. Write \(m=\deg\phi\) and let \(a_m,a_{m-1}\) be its two highest coefficients. On either real tail \(\phi\) is strictly monotone. Thus large \(u,w\) of the same sign with \(\phi(u)=\phi(w)\) are equal. For opposite signs, \(m\) must be even. Translating the input by \(a_{m-1}/(m a_m)\) removes the term of degree \(m-1\). Equality of the centered polynomial values first gives \(|w|/|u|\to1\), then, by factoring the difference of the \(m\)-th powers of their absolute values, gives
\[
 u+w=-2a_{m-1}/(m a_m)+O(1/|u|).
\]
On a lattice of bounded denominator this forces eventual equality with the constant. The original solutions therefore lie, up to finitely many, on at most two fixed conics \(U(x)=W(y)\) or \(U(x)+W(y)=-2a_{m-1}/(m a_m)\). This step also follows from a published refinement. [Bilu, Fuchs, Luca and Pintér, Proposition 3](https://real.mtak.hu/10012/1/dectcf50305.pdf)

At primes outside the finite set dividing the numerator or denominator of \(c\), (1) implies that the two interval products have the same prime divisors. The fixed-conic finiteness proof applies with precisely this extension. On a normalized component, points can reduce at an unmatched marked preimage only at one of the finitely many excluded primes or primes of bad reduction. Enlarging this finite set by the primes of \(c\) leaves the application of Siegel's theorem intact. The rest of that proof concerns the marked places and the real order \(y\ge x+k\). Each conic therefore contributes finitely many solutions. [Fixed-conic proof, §§1–4](Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md)

**One distinct zero of \(\phi\).** In this case \(\phi(Z)=a(Z-b)^m\). Every root multiplicity of both \(F\) and \(G\) is divisible by \(m\). Their joint gcd is one, so \(m=1\). Thus \(U(x)=W(y)\) at every solution, and both standard polynomials must have their entire fibre over the same real value \(b\) on a real arithmetic progression of at least three distinct points. The affine input changes preserve this property.

* The first standard kind contains a monomial, and the second contains a quadratic. A real monomial takes a prescribed value at at most two real points. A quadratic has at most two distinct preimages.
* The fifth kind contains \((aZ^2-1)^3\). Its zero fibre has at most two distinct points. Every other real fibre contains a nonreal point, since a nonreal cube root of the level has preimages under the quadratic but cannot be attained at a real input.
* In the third kind the pair is \(D_p(Z,a^q),D_q(Z,a^p)\), with \(\gcd(p,q)=1\) and \(a\ne0\). For a Dickson polynomial to have a complete real fibre of at least three points its parameter must be positive. Indeed, \(D_n(Z,s)=2s^{n/2}T_n(Z/(2\sqrt{s}))\), so for \(s<0\) its derivative has a nonreal root when \(n\ge3\). The derivative of a real-rooted fibre polynomial has only real roots. Positivity of both parameters and coprimality imply \(a>0\). Both Chebyshev fibres therefore have the same normalized level \(b/(2a^{pq/2})\). At an interior level the computation above permits only degree 3 at zero or degree 4 at \(7/25\). The degrees would have to agree, contrary to coprimality. An endpoint level would make both degrees even.
* The fourth kind is \(a^{-p/2}D_p(Z,a),-b_0^{-q/2}D_q(Z,b_0)\) with \(\gcd(p,q)=2\). Again both parameters must be positive, and both degrees are even. The leading coefficients consequently have opposite signs. This persists under the real affine input changes, so the two polynomials cannot take equal values along a sequence with both inputs tending to positive infinity.

This exhausts the possibilities and proves (1) has finitely many ordered solutions. The closest comparison found treats polynomials with simple rational roots. The proof above allows arbitrary prescribed positive multiplicities on both consecutive blocks. [Hajdu and Tijdeman, *The Diophantine equation \(f(x)=g(y)\) for polynomials with simple rational roots*](https://doi.org/10.1112/jlms.12746)

### A necessary condition on the prime exponents of integer examples

Fix a positive integer \(M\). Consider ordered pairs of blocks with equal prime supports in which no individual term is divisible by a prime to exponent greater than \(M\). For each common prime \(s>k\), draw an edge between the positions \(i,j\) that it divides, and label it with \(\nu_s(y+j)/\nu_s(x+i)\). Each position is unique on its side because the block lengths are at most \(k<s\).

Only finitely many such pairs admit positive vertex weights with \(A_i/B_j\) equal to the label on every edge. In particular, only finitely many have a graph with no cycles, allowing parallel edges to form two-edge cycles. To prove this, the labels range over the finite set \(\{u/v:1\le u,v\le M\}\). On each component choose weight one at a vertex and propagate along a spanning tree. All the resulting rational weights belong to a fixed finite set because each tree path has at most \(k+\ell-1\) edges. Clear denominators. Whenever the labels are consistent, the quotient of the resulting weighted products is supported only on primes at most \(k\). Their exponents are bounded because both the weights and all the term valuations are bounded. Thus there are only finitely many possible \(A,B,c\), and (1) gives finiteness. Consequently, an infinite sequence with uniformly bounded prime exponents must eventually display incompatible ratios around a cycle.

The obstruction occurs in a known genuine example. Jud McCranie's triples beginning at \(2650\) and \(58563\) have shared support \(\{2,3,5,11,13,17,53,241\}\). The terms \(2650=2\cdot5^2\cdot53\) and \(58565=5\cdot13\cdot17\cdot53\) give two edges between the same positions. The prime \(5\) requires \(2A_1=B_3\), while \(53\) requires \(A_1=B_3\). Thus any equality of the form (1) with positive weights must introduce at least one of these two primes into \(c\). [McCranie's example, recorded in Prime Puzzle 86](https://www.primepuzzles.net/puzzles/puzz_086.htm)

An exhaustive computation with both first terms at most \(5{,}000{,}000\) and \(3\le\ell\le k\le12\) found 257 ordered pairs of blocks, including 16 pairs of triples. For each first term and length, the program sums fixed 64-bit labels of the distinct primes in the interval, sorts these sums, and compares the exact prime sets within each group. Equal prime sets always receive the same sum. Hash collisions between different sets can add comparisons but cannot change the answer. The program also checks its result against a direct all-pairs search on a small range. The 16 pairs of triples reproduce the published list. The largest later first term in the full computation is \(893024\), paired with the seven-term block beginning at \(172\). [Census program](../research_notes/Open%20Erdos%20problem%20candidates/block_census.py) · [All 257 pairs, in the order length, length, first term, first term](../research_notes/Open%20Erdos%20problem%20candidates/block_census_5m.txt) · [Published triple list](https://www.primepuzzles.net/puzzles/puzz_086.htm)

### Why two of the triple pairs fit the same formula

The square \(58564=242^2\) sits at the center of McCranie's later triple, and \(242=2\cdot11^2\). Its earlier center is \(2651=11(242-1)\). These identities suggest the centers
\[
 u=s(2s^2-1),\qquad v=4s^4,\qquad s\ge2.
\]
**Exactly two pairs of triples in this entire family have equal prime support.** Their first terms are \((13,63)\) and \((2650,58563)\).

Indeed \(v-1=(2s^2-1)(2s^2+1)\), while Sophie Germain's factorization gives
\[
 u^2-1=(s^2-1)(2s^2-2s+1)(2s^2+2s+1)
       =(s^2-1)(4s^4+1).
\]
Every prime dividing \(2s^2+1\) must therefore divide \(s(2s^2-1)(s^2-1)(4s^4+1)\). Such a prime is odd, divides neither \(s\) nor \(2s^2-1\), and cannot divide \(4s^4+1\), which is congruent to 2 modulo the prime. It must divide \(s^2-1\), hence it is 3. Thus \(2s^2+1=3^m\). The case \(m=2\) gives \(s=2\). For \(m>2\), Ljunggren's theorem on square repunits applied to \((3^m-1)/(3-1)=s^2\) gives \(m=5,\ s=11\). Direct factorization verifies equal supports for both pairs. This classifies the proposed family at every scale. [Ljunggren's square-repunit theorem, stated as Lemma 4](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/INTEGERS/papers/m34/m34.pdf)

### Five ordered examples from one cubic identity

The largest pair in the computation has a seven-term block centered at \(t=175\). Its later triple has center \(s=893025=(t^3-7t)/6\). For any integer \(t\ge4\), this formula makes \(s\) integral and gives
\[
 6(s-1)=(t-3)(t+1)(t+2),\qquad
 6(s+1)=(t-2)(t-1)(t+3).
\]
The seven-term block centered at \(t\) and the triple centered at \(s\) have equal prime support exactly when every prime factor of \(t^2-7\) belongs to \(\{2,3,7\}\). Indeed, each prime greater than three in the earlier six outer terms appears in the later outer terms, and every such prime dividing \(t\) divides \(s\). The sole possible additional primes on the later side divide \(t^2-7\). If such a prime divides an earlier term \(t+i\), \(|i|\le3\), it divides \(i^2-7\), whose possible absolute values are \(7,6,3,2\). Conversely 2 and 3 occur in both blocks, and if \(7\mid t^2-7\) then \(7\mid t\).

This criterion can be solved completely. The valuation at 2 of \(t^2-7\) is one for odd \(t\) and zero otherwise. Its valuation at 7 is one if \(7\mid t\), zero otherwise. We therefore need \(t^2=7+2^a7^c3^b\), with \(a,c\in\{0,1\}\). Write \(b=3j+r\), \(0\le r\le2\), and set \(C=2^a7^c3^r\). The integers \(X=C3^j,\ Y=Ct\) satisfy \(Y^2=X^3+7C^2\), with \(0<7C^2\le111132\). Bennett and Ghadermarzi solved all Mordell equations with nonzero constant of absolute value at most \(10^7\). Their Table 6 gives \(X<10^{16}\) throughout that range. As \(3^{34}>10^{16}\), it is enough to test \(0\le b\le101\). [Bennett and Ghadermarzi, *Mordell's equation: a classical approach*, §5.3, Table 6](https://personal.math.ubc.ca/~bennett/BeGh-LMSJCM-2015.pdf)

Taking the integer square root of each of the \(4\cdot102\) values \(7+2^a7^c3^b\) and squaring it back gives precisely \(t=4,5,7,13,14,175\) for \(t\ge4\). The respective exponent triples \((a,b,c)\) are
\[
(0,2,0),\quad(1,2,0),\quad(1,1,1),\quad(1,4,0),\quad(0,3,1),\quad(1,7,1).
\]
The blocks overlap for \(t=4\). Thus the complete list of disjoint first-term pairs for this family is
\[
 (2,14),\quad (4,48),\quad (10,350),\quad
 (11,440),\quad (172,893024).
\]

### What the theorem excludes on a proposed parameter curve

Suppose a smooth geometrically integral curve over \(\mathbb Q\) has rational coordinate functions \(f,g\), both nonconstant. Suppose their poles form a single Galois orbit, common to both maps, and that their marked finite preimages agree exactly,
\[
 E=f^{-1}(\{-k,\ldots,-1\})=g^{-1}(\{-\ell,\ldots,-1\}).
\]
At any \(t\in E\) write \(e_f(t),e_g(t)\) for the local ramification indices. If positive integer weights can be chosen so that
\[
 A_i e_f(t)=B_j e_g(t)
 \quad\text{whenever } f(t)=-i,\quad g(t)=-j, \tag{2}
\]
then the quotient of the two weighted products in (1), evaluated at \(f,g\) and omitting \(c\), has zeros and poles only on the common pole orbit. The quotient is rational over \(\mathbb Q\), so its valuations there are equal. A principal divisor has degree zero, hence they all vanish. The quotient is a rational constant, positive if the curve contains an ordered nonnegative integral pair. The theorem now gives finiteness on this curve.

This applies in particular if \(P(f)=Q(g)\) for any nonconstant rational functions \(P,Q\) over \(\mathbb C\). Set \(A_i=e_P(-i)\), \(B_j=e_Q(-j)\). Multiplicativity of ramification indices gives (2), including at poles of the outer maps. It also applies whenever the bipartite multigraph with vertices \(-i,-j\) and one edge per \(t\in E\) is a forest. To see the general criterion, choose a positive weight at one vertex of each connected component and propagate the forced ratios along its edges. Consistent propagation is equivalent to product one around every cycle, including two-edge cycles formed by parallel edges. Clearing denominators gives (2). This is the ramification-label criterion for polynomial common composites in the setting of Beals, Wetherell and Zieve. Their example with two incompatible indices illustrates why equality of supports alone does not supply these weights. [Beals, Wetherell and Zieve, §7 and Example 8.1](https://arxiv.org/abs/0707.1552)

As one application, let \(f,g\in\mathbb Q[t]\) be nonconstant polynomials of degrees \(m,n\) with the exact marked-preimage equality above. Pakovich's theorem supplies a common composite if \(|E|\ge\operatorname{lcm}(m,n)\). Since the total finite ramification of a polynomial of degree \(m\) is \(m-1\), we have \(|E|\ge(k-1)m+1\) and also \(|E|\ge(\ell-1)n+1\). An infinite ordered family of this type would therefore require, simultaneously,
\[
 k\le n/\gcd(m,n),\qquad \ell\le m/\gcd(m,n),
 \qquad |E|<\operatorname{lcm}(m,n).
\]
Even in this range it must have a cycle on which the index ratios are inconsistent. The argument permits no conclusion about an arbitrary admissible pair whose multiplicities vary independently, or about a curve with a single unmatched marked point. [Pakovich, Theorem 1](https://arxiv.org/html/math/0603452#S1)

### A two-pole criterion from averaging over fibres

Consider a rational curve over \(\mathbb Q\) with two distinct real conjugate coordinate poles. Suppose \(f\) has order \(d\) at each pole, \(g\) has order \(e\) at each, and the finite preimages \(E\) above agree exactly. Put
\[
 h=\gcd(d,e),\qquad p=e/h,\qquad q=d/h.
\]
If \(\ell\ge2q+1\), the curve contains only finitely many ordered integer solutions. In particular this excludes every such family with \(e\) an integer multiple of \(d\), including all equal-order families. Here the coordinate functions can have arbitrary lower-order terms.

Let \(S\) send a polynomial \(U\) in the second coordinate to its average \(U(g(t))\) over \(f(t)=x\), with ramification multiplicities and normalization factor \(1/(2d)\). Let \(T\) be the reverse average over \(g(t)=y\), with normalization factor \(1/(2e)\). These traces are polynomials, since their only possible pole is at infinity. Define the nonzero real numbers \(r_+,r_-\) to be the limits of \(g^q/f^p\) at the two poles. For each \(j\ge1\), the trace of \(g^{qj}\) has degree at most \(pj\), with coefficient of \(x^{pj}\) equal to \((r_+^j+r_-^j)/2\). Exactly half of the sheets approach each pole, and \(g^{qj}/x^{pj}\to r_\pm^j\) on these sheets. Lower powers give strictly lower degree by the local pole orders. The reversed assertion gives coefficient \((r_+^{-j}+r_-^{-j})/2\) for the trace of \(f^{pj}\).

On the marked grids \(V,H\), \(S,T\) are stochastic averages. Every point over a marked value contributes a positive weight in each direction. By Riemann–Hurwitz the total ramification of \(g\) away from the two poles is \(2e\). Therefore \(|E|\ge2e(\ell-1)\), while \(|E|\le2dk\), giving \(k\ge2p\). If \(k=2p\), apply \(T\) to \(\prod_{v\in V}(X-v)\). Its trace vanishes at every \(y\in H\) but is of degree \(2q\) with positive leading coefficient \((r_+^{-2}+r_-^{-2})/2\). It cannot vanish at the \(\ell\ge2q+1\) distinct points of \(H\).

Now \(k\ge2p+1\). Restrictions to \(V\) retain all coefficients of polynomials of degree at most \(2p\). The two-step averaging operator \(M=ST\) preserves this polynomial space and its subspace of degrees below \(2p\). On their one-dimensional quotient its eigenvalue is
\[
 \lambda=\frac{(r_+^2+r_-^2)(r_+^{-2}+r_-^{-2})}{4}.
\]
A stochastic matrix has all eigenvalues of modulus at most one, while Cauchy–Schwarz gives \(\lambda\ge1\). Hence \(r_+^2=r_-^2\). There is a monic polynomial \(U\) of degree \(2p\) fixed by \(M\) on \(V\). Indeed, take a convergent subsequence of the Cesàro averages of \(M^j X^{2p}\) on the finite grid. All values are bounded, the leading coefficient remains one, and the difference between an average and its image under \(M\) tends to zero.

The support of the two-step chain is symmetric inside each connected component of the grid incidence graph. The maximum principle for finite stochastic matrices makes \(U\) constant on each component. The polynomial \(W=TU\) thus takes that same value on its vertices in \(H\), giving \(U(f(t))=W(g(t))\) at every \(t\in E\). The leading coefficient of \(W\) is \(1/r_+^2=1/r_-^2\), so the leading terms cancel at both poles. The difference has total pole order at most \(4pd-2\). On the other hand \(|E|\ge2d(k-1)\ge4pd\), by Riemann–Hurwitz applied to \(f\). A nonzero rational function has equal total zero and pole orders, so \(U(f)=W(g)\) identically. The common-composite criterion and the fixed-weight theorem now apply.

### Every fixed equation in separated variables

**Theorem.** Let \(P,Q\in\mathbb Q(Z)\) be any two nonconstant rational functions. Among ordered pairs with equal prime support in problem 931, only finitely many satisfy
\[
 P(x)=Q(y).
\]
Here one can allow the common value to be infinity. In particular an infinite family must eventually leave every prescribed finite collection of such equations.

Suppose a geometrically irreducible component contains infinitely many admissible points. It is defined over \(\mathbb Q\), since otherwise a distinct conjugate would intersect it infinitely often. Denote its coordinate functions on the normalization by \(f,g\). The integral-point argument for fixed curves gives genus zero. There is one rational coordinate pole or a pair of real quadratic conjugate poles. In the two-pole case, each coordinate has poles at both, and the finite preimages of the two marked grids agree exactly. In the one-pole case their symmetric difference contains at most one geometric point. These statements follow by good reduction and Siegel's theorem as in the fixed-conic proof. With two poles, or with exact agreement and one pole, the relation \(P(f)=Q(g)\) gives the fixed-weight criterion above. [Fixed-curve reduction, §1](Erdos%20931%20-%20polynomial%20graphs%20and%20conics.md) · [Alvanos, Bilu and Poulakis](https://arxiv.org/abs/0907.2097)

There remains one pole and exactly one unmatched point. Choose a rational parameter \(t\) with its pole there. The functions \(f,g\) are rational-coefficient polynomials of degrees \(m,n\), and \(\mathbb C(f,g)=\mathbb C(t)\) by birationality. An unbounded ordered sequence gives \(m\le n\). Their rational function fields intersect nontrivially since they contain \(P(f)=Q(g)\). In characteristic zero the common-composite theorems supply a common polynomial composite of degree \(\operatorname{lcm}(m,n)\) and a common right polynomial factor of degree \(\gcd(m,n)\). Birationality forces \(\gcd(m,n)=1\). We may therefore write
\[
 U(f)=W(g),\qquad \deg U=n,\quad\deg W=m
\]
with polynomials \(U,W\) over \(\mathbb C\). The image is the entire curve \(U(X)=W(Y)\). Indeed its irreducible equation has \(X\)-degree \(n\) and \(Y\)-degree \(m\), the degrees of the opposite coordinate projections. It divides \(U(X)-W(Y)\), so the quotient is constant. Properness of the normalization now shows that for every finite \(w\), every pair in \(U^{-1}(w)\times W^{-1}(w)\) occurs at some parameter. [Beals, Wetherell and Zieve, Theorems 3.1, 4.1 and 4.5](https://dept.math.lsa.umich.edu/~zieve/papers/common_composites.pdf)

Write \(V=\{-k,\ldots,-1\}\) and \(H=\{-\ell,\ldots,-1\}\). Call a pair in this Cartesian product mismatched if exactly one coordinate is marked. There can be just one such pair over all \(w\), since each one requires a different unmatched parameter. Suppose first that its \(x\)-coordinate is marked and its \(y\)-coordinate is unmarked, and let \(w_0\) be their common image. There is exactly one marked \(x\) and exactly one unmarked \(y\) above \(w_0\). At all other \(w\) where any marked value occurs, both complete fibres are marked.

If there is a marked \(y\) above \(w_0\), every \(x\) above it must be marked. Hence \(U^{-1}(w_0)\) is a singleton and \(V=U^{-1}(U(V))\). Since \(|V|\ge3\), there are at least two levels in \(U(V)\), and the progression lemma gives \(n\le2\). If there is no marked \(y\) above \(w_0\), then \(W^{-1}(w_0)\) is a singleton and \(H=W^{-1}(W(H))\). A polynomial with a singleton fibre is an affine change of a monomial. Any other single fibre with three or more points is a regular polygon, so it cannot be precisely the collinear set \(H\). Thus \(W(H)\) contains at least two levels and the progression lemma gives \(m\le2\). Interchanging sides treats a mismatched pair of the opposite kind. In all cases \(\min(m,n)\le2\), hence \(m\le2\).

For \(m=1\) the image is a polynomial graph, already excluded. For \(m=2\), coprimality makes \(n\) odd and the ordering gives \(n\ge3\). Translate \(t\) so that \(f=at^2+c_0\) with \(a,c_0\) real. Since \(W\) is quadratic, \(W(g(-t))=W(g(t))\) implies either \(g(-t)=g(t)\) or \(g(-t)=2b-g(t)\). The first alternative conflicts with birationality. In the second, \(b=g(0)\) is real and \(g(t)=b+tR(t^2)\) with \(R\) a real polynomial.

The set \(E=f^{-1}(V)\) is invariant under \(t\mapsto-t\). The set \(D=g^{-1}(H)\) thus differs from its reflection by at most two points. If \(H\ne2b-H\), the two different reflected target sets each contain an extra level, and their two disjoint full \(g\)-fibres would together have at most two points. This would give two different singleton finite fibres of \(g\), impossible since its total finite ramification is \(n-1\). Thus \(H=2b-H\), \(D\) is reflection-invariant too, and its single discrepancy with \(E\) is the fixed point \(t=0\).

Put \(z=t^2\), \(J(z)=zR(z)^2\) of odd degree \(n\), and \(T=\{(h-b)^2:h\in H\}\). The set \(T\) has at least two values. The entire preimage \(J^{-1}(T)\) differs from the real arithmetic progression \(V'=(V-c_0)/a\) precisely at zero. If \(0\in V'\setminus J^{-1}(T)\), all marked targets of \(J\) are positive. All their preimages are real since they belong to \(V'\), and are positive since \(J(z)\le0\) for real \(z\le0\). Removing zero therefore removes an endpoint of \(V'\). The remaining full progression contradicts the progression lemma.

Finally suppose \(J^{-1}(T)=V'\cup\{0\}\) with \(0\notin V'\). Then \(0\in T\). All preimages of a positive marked value are real and positive, so every critical point is positive by Rolle's theorem with multiplicities. Every zero of \(J\) other than \(0\) is a root of \(R\), hence a critical point. Thus the sorted preimage set consists of zero followed by the progression \(V'\) of positive points. Apply the monotone-branch argument in the progression lemma to the targets zero and the least positive member of \(T\). Each branch joins consecutive points in this sorted set. The first gap has some length \(d_0>0\) and all remaining branch gaps have the common lattice step. The orientations alternate. Because the degree \(n\) is odd, the last \(n-1\) signed gaps cancel in pairs. The first power sums of the two fibres differ by \(\pm d_0\), contradicting Newton's identity. This exhausts the one-pole case and proves the theorem.

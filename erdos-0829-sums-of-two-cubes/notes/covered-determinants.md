# A uniform bound from weighted coverings of the local cubic branches

## How many primitive representations can one weighted ball contain?

### Takeaway

Let \(P(N)\) count ordered nonnegative pairs \((x,y)\) with \(x^3+y^3=N\) and \(\gcd(x,y)=1\), and let \(h(N)\) count the primes \(p\equiv1\pmod3\) dividing \(N\). Put

\[
\delta_0=\frac23(1-2^{-1/2}),\qquad H(t)=-t\log t-(1-t)\log(1-t),\qquad
\kappa=\log3-H(\delta_0)-\delta_0\log2=0.4695030882\ldots .
\]

For every \(\epsilon>0\), \(P(N)\ll_\epsilon\exp((\kappa+\epsilon)h(N))\). The determinant argument uses a whole ball of ternary words at once. [Bombieri–Pila determinant method](https://people.maths.ox.ac.uk/pila/Ovals.pdf) · [Stewart’s selected-divisor theorem for binary Thue equations](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf)

### Cited Findings

- Stewart obtains bounds for primitive solutions which are exponential in the number of prime divisors of a selected factor of the right-hand side. His Theorem 1 applies to binary forms of nonzero discriminant, including reducible ones. [Stewart, Theorem 1, pp. 795–796](https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0894-0347-1991-1119199-x_0.pdf)

### Inferences

#### Prime labels and weights

At each \(p^e\Vert N\), write \(w_p=e\log p\). For \(p\ne3\), primitivity implies \(p\nmid y\), since otherwise \(p\mid x\). Thus \(x/y\) reduces modulo \(p^e\) to a root of \(T^3+1\). The roots are simple and lift uniquely to \(\mathbb Z_p\). At \(p\equiv1\pmod3\) this gives three possible labels. At \(p\equiv2\pmod3\) the only label is \(-1\). At \(p=3\) the identity \(N=(x+y)((x+y)^2-3xy)\) and primitivity imply that \(v_3(x+y)=e-1\) whenever \(3\mid N\), with \(e\ge2\). Exponent one cannot occur. Fix any ternary word labelling the \(h=h(N)\) split primes. A primitive representation belongs to its radius-\(\delta\) ball when the sum of the weights at the mismatching positions is at most \(\delta W_s\), where \(W_s\) is the sum of the weights of the split primes. For \(h=0\) there is a single class.

#### A minor need not match every point at a given prime

Fix \(0<\delta<\delta_0\), choose an integer \(b\ge2\), and set \(r=3b\). From one ball take any \(r\) distinct points. Form the square evaluation matrix in the polynomials \(x^iy^j\), \(0\le i\le2, i+j\le b\), and let its integer determinant be \(\Delta\). This standard basis for the polynomials of degree at most \(b\) modulo \(x^3+y^3-N\) has total degree \(3b(b+1)/2-1\).

At \(p\ne3\), let \(\zeta\) denote the center label and \(g=x-\zeta y\). The equation becomes \(g^3+3\zeta g^2y+3\zeta^2gy^2-N=0\). Its leading monomial for the lexicographic order \(y>g\) is \(gy^2\) with a unit coefficient. Division preserves the degree bound. The following is another basis over \(\mathbb Z_p\):

\[
\{1,y,\ldots,y^b\}\ \cup\ \{g^a:1\le a\le b\}\ \cup\ \{yg^a:1\le a<b\}.
\]

If \(s_p\) of the rows match the center at \(p\), each of these rows satisfies \(p^e\mid g\). A term in the determinant uses distinct columns at the matching rows. The list of powers of \(g\) consists of \(b+1\) zeros, two copies of \(1,\ldots,b-1\), and a single \(b\). The sum of its \(s\) smallest elements is exactly

\[
m_b(s)=\left\lfloor\frac{((s-b)_+)^2}{4}\right\rfloor.
\]

A unit change of basis leaves the determinant valuation unchanged, hence \(v_p(\Delta)\ge e m_b(s_p)\). With \(f_p=s_p/(3b)\) and \(F(u)=((3u-1)_+)^2/4\), this gives \(e m_b(s_p)\ge e(b^2 F(f_p)-1)\).

At \(p=3\), take \(\zeta=-1\) and all rows as matching. In the translated list the sum of the column exponents is \(b^2\), and \(g=x+y\) is a multiple of \(3^{e-1}\). The change from the standard to the translated list has determinant of 3-adic valuation \((b-1)(b-2)/2\). To see this, pass to the associated graded ring, using the homogeneous relation \(x^3+y^3=0\). In each degree \(j\ge2\), set \(y=1\) and evaluate the old basis \(1,t,t^2\) and the new basis \(1,(t-\zeta)^j,(t-\zeta)^{j-1}\) at the three roots \(\zeta,\zeta_2,\zeta_3\) of \(t^3+1\) in a splitting field. The determinant ratio is, up to sign, \(((\zeta_2-\zeta)(\zeta_3-\zeta))^{j-2}=(3\zeta^2)^{j-2}\). Degrees zero and one have unit determinant. Multiplying the graded determinants proves the asserted valuation. Consequently \(v_3(\Delta)\ge(e-1)b^2-(b-1)(b-2)/2\).

#### Comparison with real size

Suppose \(N>1\) and \(\Delta\ne0\). The weight of all primes dividing \(N\) is \(\log N\). Average the ball condition over the \(r\) rows. Since all inert and ramified positions match, \(\sum_{p\mid N}w_p f_p\ge(1-\delta)\log N\). The convex, increasing function \(F\) therefore satisfies

\[
\log|\Delta|\ge [b^2F(1-\delta)-1]\log N-\tfrac32 b^2\log3.
\]

On the real side \(0\le x,y\le N^{1/3}\), so Hadamard's inequality gives

\[
\log|\Delta|\le [b(b+1)/2-1/3]\log N+\tfrac32 b\log(3b).
\]

Here \(F(1-\delta)=(1-3\delta/2)^2>1/2\). Choose \(b=b(\delta)\) large enough that the coefficient of \(\log N\) in the lower bound exceeds that in the upper bound. All such determinants must vanish once \(N\) exceeds a constant depending only on \(\delta\). If there are at least \(r\) points in the ball, the vanishing of every maximal minor gives a nonzero polynomial of degree at most \(b\) in the standard basis that vanishes on every point there. It has no factor \(x^3+y^3-N\) by the basis construction. The projective cubic is smooth and geometrically irreducible for \(N\ne0\), so Bézout bounds the ball by \(3b\) points. The finitely many smaller \(N\) are absorbed in a uniform bound depending on \(\delta\).

#### Covering arbitrary positive coordinate weights

Choose \(0<\delta'<\delta\) and \(j=\lfloor\delta'h\rfloor\). For a uniformly chosen \(j\)-subset of coordinate positions, the expected total weight is \((j/h)W_s\le\delta'W_s\). By Markov at least the fraction \(1-\delta'/\delta\) of such subsets have weight at most \(\delta W_s\). Either of two wrong labels is available at each chosen position. Every ball therefore contains at least \(V=(1-\delta'/\delta)\binom hj 2^j\) words. Uniform random centers cover all \(3^h\) words with at most \(\lceil (3^h/V)(1+h\log3)\rceil\) balls for some choice of the centers. Indeed, the expected count of uncovered words is at most \(3^h\exp(-MV/3^h)<1\) for that number \(M\). This uses the same ball volume at every center, which holds for coordinatewise ternary Hamming distance.

Stirling's formula gives exponential rate at most \(\log3-H(\delta')-\delta'\log2\). Taking \(\delta'\) and \(\delta\) sufficiently close to \(\delta_0\), the polynomial factors and the ball occupancy are absorbed into a constant and \(e^{\epsilon h}\). This proves the bound for \(P(N)\).

### Gaps

This theorem still allows exponential growth in the number of split primes. Its proof does not imply a fixed-power logarithmic bound on every primitive fiber, and no claim of literature priority is made here.

## How does this bound extend to every integer and to moments?

### Takeaway

For the full ordered count \(R(n)\), including all common coordinate factors, the preceding proof yields

\[
\limsup_{n\to\infty}\frac{\log\max(1,R(n))\,\log\log n}{\log n}\le\kappa.
\]

It also gives a multiplicative majorant which extends the uniform first-term moment asymptotic to \(k\le b\log\log X\) for every \(b<1/(2\kappa)=1.06495\ldots\). [Heath-Brown’s input for the moments](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf)

### Cited Findings

- Every positive integer \(n\) represented as a sum of two cubes has a divisor \(x+y\), and the two roots of the resulting quadratic recover the ordered pair up to exchange. This also gives the classical divisor-function majorant. [Existing formal contribution](https://github.com/conjectures-io/conjectures-contribution/blob/main/contributions/erdos-829/9ee7db6b1010dc7616d1c18fb00a0a420f1e3f422eb3a2c566adda89f156fe7a/script.lean)

### Inferences

Write \(B=e^{\kappa+\epsilon}\); in particular \(B>3/2\). By the unique extraction of \(g=\gcd(x,y)\),

\[
R(n)=\sum_{g^3\mid n}P(n/g^3)\ll_\epsilon\prod_{p^e\Vert n}c_p(e).
\]

For a split prime and \(e=3u\), \(c_p(e)=uB+1\). For a split prime and \(e=3u+1\) or \(3u+2\), \(c_p(e)=(u+1)B\). For each other prime \(c_p(e)=u+1\). These are the exact factors in the majorant \(\sum_{g^3\mid n}B^{h(n/g^3)}\). In all cases

\[
c_p(e)\le1+(B-1)e\le B^e,
\]

where the first inequality uses \(3(B-1)\ge B\), and the second follows from the binomial theorem. Define

\[
F_B(n)=\prod_{p^e\Vert n}(1+(B-1)e)=\sum_{d\mid n}(B-1)^{\omega(d)}.
\]

This is submultiplicative even for inputs sharing prime factors, since \(1+c(e+f)\le(1+ce)(1+cf)\) for \(c\ge0\). We have \(R(n)\ll_\epsilon F_B(n)\). Set \(L=\log n\), \(l=\log L\), \(Y=L/l^3\). The logarithms of the local factors for \(p\le Y\) contribute at most \(O_B(Y\log L)=O_B(L/l^2)\), since \(e\le L/\log2\). The remaining factors contribute at most \((\log B)\sum_{p>Y}e\le(\log B)L/\log Y\). Taking the limsup and then letting \(\epsilon\downarrow0\) proves the asserted constant. [Full growing-moment calculation](moments.md)

### Gaps

The exponential \(\exp((\kappa+o(1))\log n/\log\log n)\) still grows faster than any fixed power of \(\log n\). The estimate is a pointwise partial result.

## Can time-sharing improve this covering constant?

### Takeaway

For equal coordinate weights the optimal convexification of the entropy cost of this bound agrees with \(\kappa\) at the required gain \(1/2\). Mixing classes with different error rates gives no improvement at this threshold. This conclusion concerns the entropy and determinant inequalities used above.

### Cited Findings

- The exact ball volume uses the ordinary ternary counting formula \(\binom hj 2^j\). The proof above derives its exponent directly and permits nonuniform prime weights through Markov’s inequality.

### Inferences

For one coordinate with center frequency \(u\in[1/3,1]\) and the two other symbols equally likely, the relative entropy against a uniform ternary symbol is \(I(u)=u\log(3u)+(1-u)\log(3(1-u)/2)\). Its certified determinant gain is \(F(u)=(3u-1)^2/4\). The slope of \(I\) as a function of \(F\) first decreases and then increases. Indeed, its second-derivative sign equals the sign of

\[
S(u)=\frac{u-1/3}{u(1-u)}-\log\frac{2u}{1-u},\qquad
S'(u)=\frac{(u-1/3)(2u-1)}{u^2(1-u)^2}.
\]

The function \(S\) vanishes at \(1/3\), is negative immediately to the right, and is positive at \(2/3\). At \(u=2/3\), the secant slope from the origin and the tangent slope coincide at \(4\log2/3\). Consequently the lower convex envelope is the straight segment of slope \(4\log2/3\) for \(0\le F\le1/4\), followed by the original curve. The slope at \(F=0\) of the original curve is one. The one change of curvature, the tangency and the equal endpoints show that the graph lies above that segment. Since \(1/2>1/4\), the convex envelope at \(1/2\) is exactly \(I((1+\sqrt2)/3)=\kappa\).

One may strengthen the local minor argument to certify the sum of the gains \(G=\sum_{i=1}^3F(f_i)\) for the three branch frequencies. Expand the determinant along the three sets of rows. For any row block of size \(s_i\), every \(s_i\)-column minor of the standard basis is divisible by \(p^{e m_b(s_i)}\), by expanding its columns in the basis adapted to that block and applying the preceding calculation. The block exponents add in each term of the Laplace expansion. When only one frequency exceeds \(1/3\), entropy is minimized at equal remaining frequencies. When two exceed \(1/3\), write their sum as \(2/3+a\). Then \(G\le(9/4)a^2\le1/4\). Merging those two symbols bounds the relative entropy below by the Bernoulli divergence \(D(2/3+a\,\|\,2/3)\). Its second derivative in \(a\) is at least \(9/2\), so that divergence is at least \((9/4)a^2\ge G\). It therefore lies above the same lower convex envelope. The result also covers the boundary cases by continuity.

### Gaps

This optimization rules out an improvement by averaging these particular single-coordinate entropy/gain profiles for the equal-weight setting. A stronger arithmetic dependency across primes, or a different determinant space, could change the profiles.
